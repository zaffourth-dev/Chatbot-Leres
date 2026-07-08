import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import scripts.download_data as dd
import scripts.preprocess as pp
import scripts.embed as em

def main():
    print("==================================================")
    print("STARTING KNOWLEDGE BASE UPDATE PIPELINE")
    print("==================================================")
    
    # 1. Generate/Download data
    print("\n--- STEP 1: Generating Raw Datasets ---")
    dd.generate_pkh_csv()
    dd.generate_bpnt_csv()
    dd.generate_kip_json()
    dd.generate_prakerja_json()
    
    try:
        dd.generate_kis_pdf()
    except Exception as e:
        print(f"Could not generate PDF: {e}. Writing TXT fallback.")
        dd.generate_kis_placeholder_txt()
        
    # 2. Run Preprocessing
    print("\n--- STEP 2: Running Text Preprocessing & Chunking ---")
    pp.run_preprocessing()
    
    # 3. Run Embedding
    print("\n--- STEP 3: Creating Embeddings & Indexing to ChromaDB ---")
    try:
        em.run_embedding()
    except Exception as e:
        print(f"\nERROR in Step 3: {e}")
        print("Note: If this failed due to GEMINI_API_KEY, please make sure to set it in your .env file.")
        sys.exit(1)
        
    print("\n==================================================")
    print("KNOWLEDGE BASE UPDATED SUCCESSFULLY!")
    print("==================================================")

if __name__ == "__main__":
    main()
