import os
import sys
import google.generativeai as genai
import chromadb

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from chatbot.prompt import RAG_SYSTEM_PROMPT
from chatbot.guardrails import check_query_safety, estimate_confidence

def get_query_embedding(text, api_key):
    genai.configure(api_key=api_key)
    try:
        response = genai.embed_content(
            model=config.EMBEDDING_MODEL,
            contents=text,
            task_type="retrieval_query"
        )
        return response['embedding']
    except Exception as e:
        print(f"Error embedding query: {e}")
        return None

def retrieve_context(query: str, api_key: str, n_results: int = 3):
    """
    Queries ChromaDB and returns raw documents and their metadata.
    """
    if not api_key:
        return "", []
        
    try:
        chroma_client = chromadb.PersistentClient(path=config.CHROMA_DB_DIR)
        collection = chroma_client.get_collection(name=config.CHROMA_COLLECTION_NAME)
    except Exception as e:
        print(f"Error connecting to ChromaDB collection: {e}")
        return "", []
        
    query_emb = get_query_embedding(query, api_key)
    if query_emb is None:
        return "", []
        
    try:
        results = collection.query(
            query_embeddings=[query_emb],
            n_results=n_results
        )
        
        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        
        # Compile context string
        context_parts = []
        sources = []
        seen_programs = set()
        
        for doc, meta in zip(documents, metadatas):
            context_parts.append(doc)
            prog_name = meta.get("program_name", "Bantuan Pemerintah")
            link = meta.get("official_link", "")
            source_file = meta.get("source", "")
            
            # Record unique sources
            source_key = (prog_name, link)
            if source_key not in seen_programs:
                seen_programs.add(source_key)
                sources.append({
                    "program": prog_name,
                    "link": link,
                    "file": source_file
                })
                
        context = "\n\n---\n\n".join(context_parts)
        return context, sources
        
    except Exception as e:
        print(f"Error querying database: {e}")
        return "", []

def generate_rag_response(query: str, api_key: str) -> dict:
    """
    Coordinates safety, retrieval, confidence assessment, and generation.
    """
    # 1. Safety Check
    if not check_query_safety(query):
        return {
            "answer": "Pertanyaan Anda terdeteksi mengandung konten yang tidak pantas, melanggar kebijakan keamanan, atau terindikasi spam. Silakan tanyakan hal lain yang berkaitan dengan bantuan sosial pemerintah secara bijak.",
            "confidence": "RENDAH",
            "score": 0.0,
            "sources": [],
            "safe": False
        }
        
    # 2. Context Retrieval
    context, sources = retrieve_context(query, api_key)
    
    # 3. Confidence Check
    conf_evaluation = estimate_confidence(query, context, api_key)
    confidence = conf_evaluation.get("confidence", "RENDAH")
    score = conf_evaluation.get("score", 0.0)
    
    # 4. Content Generation
    if not api_key:
        return {
            "answer": "Mohon maaf, API Key Gemini belum dikonfigurasi. Harap masukkan API Key Gemini di sidebar untuk berinteraksi dengan AI.",
            "confidence": "RENDAH",
            "score": 0.0,
            "sources": [],
            "safe": True
        }
        
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(config.GENERATIVE_MODEL)
    
    # Format system prompt and create generation
    system_prompt = RAG_SYSTEM_PROMPT.format(context=context)
    
    try:
        # Use system instructions if supported, or include in prompt
        # gemini-2.5-flash supports system_instruction
        chat = model.start_chat(history=[])
        response = model.generate_content(
            f"{system_prompt}\n\nPertanyaan Pengguna: {query}",
            generation_config={"temperature": 0.2}
        )
        answer = response.text
        
        # If low confidence, we append a helpful guide
        if confidence == "RENDAH":
            answer += "\n\n*(Catatan: Informasi yang Anda cari tidak ditemukan secara spesifik di database resmi bantuan kami. Silakan cek ulang kata kunci atau gunakan fitur **Hubungi Petugas** di panel untuk bantuan lebih lanjut.)*"
            
        return {
            "answer": answer,
            "confidence": confidence,
            "score": score,
            "sources": sources,
            "safe": True
        }
    except Exception as e:
        print(f"Error in RAG generation: {e}")
        return {
            "answer": f"Terjadi kesalahan saat memproses jawaban dari AI. Detail kesalahan: {str(e)}",
            "confidence": "RENDAH",
            "score": 0.0,
            "sources": [],
            "safe": True
        }
