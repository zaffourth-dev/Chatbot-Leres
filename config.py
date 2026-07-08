import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_DATA_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "processed")
CHROMA_DB_DIR = os.path.join(DATA_DIR, "chroma_db")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# Ensure directories exist
for directory in [RAW_DATA_DIR, PROCESSED_DATA_DIR, CHROMA_DB_DIR, ASSETS_DIR]:
    os.makedirs(directory, exist_ok=True)

# API Configurations
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# Model Configurations
GENERATIVE_MODEL = "gemini-3.5-flash"
EMBEDDING_MODEL = "models/text-embedding-004"

# ChromaDB Collection
CHROMA_COLLECTION_NAME = "nusa_ai_knowledge_base"
