import os
import json
import sys
import google.generativeai as genai
import chromadb

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

def get_embedding(text, api_key):
    genai.configure(api_key=api_key)
    try:
        response = genai.embed_content(
            model=config.EMBEDDING_MODEL,
            contents=text,
            task_type="retrieval_document"
        )
        return response['embedding']
    except Exception as e:
        print(f"Error generating embedding for text snippet: {e}")
        return None

def run_embedding():
    print("Starting embedding process...")
    
    # Check for API Key
    api_key = config.GEMINI_API_KEY
    if not api_key:
        print("ERROR: GEMINI_API_KEY not found in environment. Please set it in a .env file.")
        sys.exit(1)
        
    processed_path = os.path.join(config.PROCESSED_DATA_DIR, "knowledge_base_chunks.json")
    if not os.path.exists(processed_path):
        print(f"Processed chunks not found at {processed_path}. Run preprocess.py first.")
        sys.exit(1)
        
    with open(processed_path, 'r', encoding='utf-8') as f:
        chunks = json.load(f)
        
    if not chunks:
        print("No chunks found to embed.")
        return
        
    # Connect to ChromaDB
    print(f"Connecting to ChromaDB at {config.CHROMA_DB_DIR}...")
    chroma_client = chromadb.PersistentClient(path=config.CHROMA_DB_DIR)
    
    # Reset/delete existing collection if it exists to refresh database
    try:
        chroma_client.delete_collection(name=config.CHROMA_COLLECTION_NAME)
        print("Existing collection deleted to refresh database.")
    except Exception:
        pass
        
    collection = chroma_client.create_collection(name=config.CHROMA_COLLECTION_NAME)
    
    ids = []
    embeddings = []
    documents = []
    metadatas = []
    
    print(f"Embedding {len(chunks)} chunks using {config.EMBEDDING_MODEL}...")
    for idx, chunk in enumerate(chunks):
        text = chunk["text"]
        
        # Get embedding
        emb = get_embedding(text, api_key)
        if emb is None:
            print(f"Skipping chunk {idx} due to embedding failure.")
            continue
            
        chunk_id = f"chunk_{idx}"
        
        # Flatten metadata for ChromaDB (dict must only contain str, int, float, bool)
        metadata = {
            "source": chunk.get("source", ""),
            "program_name": chunk.get("program_name", ""),
            "official_link": chunk.get("official_link", "")
        }
        # Add internal chunk metadata
        if "metadata" in chunk:
            for k, v in chunk["metadata"].items():
                metadata[k] = str(v)
                
        ids.append(chunk_id)
        embeddings.append(emb)
        documents.append(text)
        metadatas.append(metadata)
        
        print(f"Embedded chunk {idx+1}/{len(chunks)}: {chunk['program_name']}")
        
    # Add to ChromaDB in batches
    batch_size = 100
    for i in range(0, len(ids), batch_size):
        end_idx = min(i + batch_size, len(ids))
        collection.add(
            ids=ids[i:end_idx],
            embeddings=embeddings[i:end_idx],
            documents=documents[i:end_idx],
            metadatas=metadatas[i:end_idx]
        )
        
    print(f"Successfully indexed {len(ids)} documents into ChromaDB!")

if __name__ == "__main__":
    run_embedding()
