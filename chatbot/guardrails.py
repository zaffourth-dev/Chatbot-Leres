import json
import google.generativeai as genai
import sys
import os

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from chatbot.prompt import CONFIDENCE_CLASSIFIER_PROMPT, HOAX_VERIFICATION_PROMPT

def clean_json_string(text):
    """
    Cleans markdown formatting and retrieves pure JSON string.
    """
    text = text.strip()
    if text.startswith("```json"):
        text = text[7:]
    if text.endswith("```"):
        text = text[:-3]
    return text.strip()

def check_query_safety(query: str) -> bool:
    """
    Simple rule-based check for inappropriate/harmful content.
    Returns True if query is safe, False otherwise.
    """
    inappropriate_keywords = [
        "hacker", "hack", "bobol", "menipu", "cara menipu",
        "hoax maker", "buat hoaks", "kata kotor", "sara", "porn", "judi online"
    ]
    query_lower = query.lower()
    for kw in inappropriate_keywords:
        if kw in query_lower:
            return False
    return True

def estimate_confidence(query: str, context: str, api_key: str) -> dict:
    """
    Uses Gemini to evaluate how well the retrieved context answers the query.
    Returns a dictionary with 'confidence', 'score', and 'alasan'.
    """
    if not context.strip():
        return {
            "confidence": "RENDAH",
            "score": 0.0,
            "alasan": "Tidak ada dokumen referensi yang ditemukan di database."
        }
        
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(config.GENERATIVE_MODEL)
    
    formatted_prompt = CONFIDENCE_CLASSIFIER_PROMPT.format(query=query, context=context)
    
    try:
        response = model.generate_content(
            formatted_prompt,
            generation_config={"response_mime_type": "application/json"}
        )
        cleaned_text = clean_json_string(response.text)
        return json.loads(cleaned_text)
    except Exception as e:
        print(f"Error classifying confidence: {e}")
        # Manual fallback heuristic
        # If words from query overlap with context, assign medium, otherwise low
        query_words = set(query.lower().split())
        context_words = set(context.lower().split())
        overlap = len(query_words.intersection(context_words))
        
        if overlap > 3:
            return {"confidence": "TINGGI", "score": 0.8, "alasan": "Fallback overlap check."}
        elif overlap > 0:
            return {"confidence": "SEDANG", "score": 0.5, "alasan": "Fallback overlap check."}
        else:
            return {"confidence": "RENDAH", "score": 0.1, "alasan": "Fallback overlap check."}

def verify_hoax(query: str, context: str, api_key: str) -> dict:
    """
    Compares user rumors with official knowledge base to determine validity.
    Returns structured JSON with analysis, safety advice, status.
    """
    if not api_key:
        return {
            "status": "PERLU VERIFIKASI",
            "confidence_score": 0.5,
            "analisis": "Tidak dapat terhubung ke API Key Gemini untuk verifikasi.",
            "saran_keamanan": "Silakan cek langsung ke situs resmi kementerian terkait.",
            "sumber_resmi": "Situs resmi pemerintah"
        }
        
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(config.GENERATIVE_MODEL)
    
    formatted_prompt = HOAX_VERIFICATION_PROMPT.format(query=query, context=context)
    
    try:
        response = model.generate_content(
            formatted_prompt,
            generation_config={"response_mime_type": "application/json"}
        )
        cleaned_text = clean_json_string(response.text)
        return json.loads(cleaned_text)
    except Exception as e:
        print(f"Error verifying hoax: {e}")
        return {
            "status": "PERLU VERIFIKASI",
            "confidence_score": 0.3,
            "analisis": f"Gagal menganalisis pesan secara otomatis. Error: {str(e)}",
            "saran_keamanan": "Jangan membagikan informasi yang belum jelas kebenarannya, dan jangan klik tautan dari sumber tidak resmi.",
            "sumber_resmi": "Kementerian Sosial / Cek Bansos"
        }
