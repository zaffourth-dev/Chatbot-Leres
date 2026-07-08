import os
import csv
import json
import sys
from pypdf import PdfReader

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

def extract_from_csv(file_path):
    chunks = []
    filename = os.path.basename(file_path)
    
    with open(file_path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            program_name = row.get("program_name", "")
            official_link = row.get("official_link", "")
            
            # Format a detailed text block for this row
            text_parts = [f"Program: {program_name}"]
            for key, val in row.items():
                if key not in ["id", "program_name", "official_link"] and val:
                    # Replace underscores with spaces and capitalize
                    header = key.replace("_", " ").title()
                    text_parts.append(f"{header}:\n{val}")
            
            text_content = "\n\n".join(text_parts)
            
            chunks.append({
                "source": filename,
                "program_name": program_name,
                "official_link": official_link,
                "text": text_content,
                "metadata": {
                    "category": row.get("category", "Umum") if "category" in row else "Bansos",
                    "id": row.get("id", "")
                }
            })
    return chunks

def extract_from_json(file_path):
    chunks = []
    filename = os.path.basename(file_path)
    
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    program_name = data.get("program_name", "")
    official_link = data.get("official_link", "")
    
    # We will create chunks for different sections to maintain local context
    
    # 1. Description Chunk
    desc = data.get("description", "")
    if desc:
        chunks.append({
            "source": filename,
            "program_name": program_name,
            "official_link": official_link,
            "text": f"Program: {program_name}\n\nDeskripsi:\n{desc}",
            "metadata": {"section": "deskripsi"}
        })
        
    # 2. Benefits Chunk
    benefits = data.get("benefits", {})
    if benefits:
        benefit_text = f"Program: {program_name}\n\nManfaat & Bantuan yang Diberikan:\n"
        for k, v in benefits.items():
            key_name = k.replace("_", " ").title()
            benefit_text += f"- {key_name}: {v}\n"
        chunks.append({
            "source": filename,
            "program_name": program_name,
            "official_link": official_link,
            "text": benefit_text.strip(),
            "metadata": {"section": "manfaat"}
        })
        
    # 3. Eligibility Chunk
    eligibility = data.get("eligibility_criteria", [])
    if eligibility:
        eligibility_text = f"Program: {program_name}\n\nKriteria Penerima & Syarat Kelayakan:\n"
        for item in eligibility:
            eligibility_text += f"- {item}\n"
        chunks.append({
            "source": filename,
            "program_name": program_name,
            "official_link": official_link,
            "text": eligibility_text.strip(),
            "metadata": {"section": "kriteria"}
        })
        
    # 4. Required Documents Chunk
    docs = data.get("required_documents", [])
    if docs:
        docs_text = f"Program: {program_name}\n\nPersyaratan Dokumen Administrasi:\n"
        for item in docs:
            docs_text += f"- {item}\n"
        chunks.append({
            "source": filename,
            "program_name": program_name,
            "official_link": official_link,
            "text": docs_text.strip(),
            "metadata": {"section": "persyaratan_dokumen"}
        })
        
    # 5. Registration Steps Chunk
    steps = data.get("registration_steps", [])
    if steps:
        steps_text = f"Program: {program_name}\n\nAlur & Langkah-Langkah Pendaftaran:\n"
        for idx, item in enumerate(steps, 1):
            steps_text += f"{idx}. {item}\n"
        chunks.append({
            "source": filename,
            "program_name": program_name,
            "official_link": official_link,
            "text": steps_text.strip(),
            "metadata": {"section": "alur_pendaftaran"}
        })
        
    # 6. FAQ Chunk (if any)
    faq = data.get("faq", [])
    if faq:
        faq_text = f"Program: {program_name}\n\nTanya Jawab (FAQ):\n"
        for item in faq:
            faq_text += f"Tanya: {item.get('q','')}\nJawab: {item.get('a','')}\n\n"
        chunks.append({
            "source": filename,
            "program_name": program_name,
            "official_link": official_link,
            "text": faq_text.strip(),
            "metadata": {"section": "faq"}
        })
        
    return chunks

def extract_from_pdf(file_path):
    chunks = []
    filename = os.path.basename(file_path)
    
    reader = PdfReader(file_path)
    full_text = ""
    for page in reader.pages:
        full_text += page.extract_text() + "\n"
        
    # Let's extract sections manually or chunk by headings for BPJS KIS PDF
    # Since we know the structure of kis_jkn.pdf, we can split it by numbered sections:
    # "1. Deskripsi Program", "2. Manfaat & Fasilitas Kesehatan", "3. Kriteria & Persyaratan Penerima", "4. Alur Pendaftaran Peserta Baru"
    sections = [
        ("1. Deskripsi Program", "2. Manfaat & Fasilitas Kesehatan"),
        ("2. Manfaat & Fasilitas Kesehatan", "3. Kriteria & Persyaratan Penerima"),
        ("3. Kriteria & Persyaratan Penerima", "4. Alur Pendaftaran Peserta Baru"),
        ("4. Alur Pendaftaran Peserta Baru", "Tautan Resmi BPJS Kesehatan")
    ]
    
    program_name = "Kartu Indonesia Sehat (KIS) / BPJS Kesehatan PBI-JK"
    official_link = "https://www.bpjs-kesehatan.go.id/"
    
    for start_sec, end_sec in sections:
        try:
            start_idx = full_text.find(start_sec)
            end_idx = full_text.find(end_sec)
            
            if start_idx != -1:
                section_text = full_text[start_idx:end_idx].strip() if end_idx != -1 else full_text[start_idx:].strip()
                
                # Check metadata label based on section name
                sec_name = "umum"
                if "Deskripsi" in start_sec:
                    sec_name = "deskripsi"
                elif "Manfaat" in start_sec:
                    sec_name = "manfaat"
                elif "Kriteria" in start_sec:
                    sec_name = "kriteria"
                elif "Alur" in start_sec:
                    sec_name = "alur_pendaftaran"
                    
                chunks.append({
                    "source": filename,
                    "program_name": program_name,
                    "official_link": official_link,
                    "text": f"Program: {program_name}\n\n{section_text}",
                    "metadata": {"section": sec_name}
                })
        except Exception as e:
            print(f"Error sectioning PDF {start_sec}: {e}")
            
    # Fallback if no sections were successfully extracted
    if not chunks and full_text.strip():
        chunks.append({
            "source": filename,
            "program_name": program_name,
            "official_link": official_link,
            "text": f"Program: {program_name}\n\n{full_text.strip()}",
            "metadata": {"section": "full_document"}
        })
        
    return chunks

def extract_from_txt(file_path):
    chunks = []
    filename = os.path.basename(file_path)
    
    with open(file_path, 'r', encoding='utf-8') as f:
        full_text = f.read()
        
    # Same logical sections split for the text fallback
    sections = [
        ("1. Deskripsi Program", "2. Manfaat & Fasilitas Kesehatan"),
        ("2. Manfaat & Fasilitas Kesehatan", "3. Kriteria & Persyaratan Penerima"),
        ("3. Kriteria & Persyaratan Penerima", "4. Alur Pendaftaran Peserta Baru"),
        ("4. Alur Pendaftaran Peserta Baru", "Tautan Resmi BPJS Kesehatan")
    ]
    
    program_name = "Kartu Indonesia Sehat (KIS) / BPJS Kesehatan PBI-JK"
    official_link = "https://www.bpjs-kesehatan.go.id/"
    
    for start_sec, end_sec in sections:
        start_idx = full_text.find(start_sec)
        end_idx = full_text.find(end_sec)
        
        if start_idx != -1:
            section_text = full_text[start_idx:end_idx].strip() if end_idx != -1 else full_text[start_idx:].strip()
            
            sec_name = "umum"
            if "Deskripsi" in start_sec:
                sec_name = "deskripsi"
            elif "Manfaat" in start_sec:
                sec_name = "manfaat"
            elif "Kriteria" in start_sec:
                sec_name = "kriteria"
            elif "Alur" in start_sec:
                sec_name = "alur_pendaftaran"
                
            chunks.append({
                "source": filename,
                "program_name": program_name,
                "official_link": official_link,
                "text": f"Program: {program_name}\n\n{section_text}",
                "metadata": {"section": sec_name}
            })
            
    if not chunks and full_text.strip():
        chunks.append({
            "source": filename,
            "program_name": program_name,
            "official_link": official_link,
            "text": f"Program: {program_name}\n\n{full_text.strip()}",
            "metadata": {"section": "full_document"}
        })
        
    return chunks

def run_preprocessing():
    print("Starting preprocessing...")
    all_chunks = []
    
    if not os.path.exists(config.RAW_DATA_DIR):
        print(f"Raw data directory {config.RAW_DATA_DIR} does not exist. Run download_data.py first.")
        return
        
    files = os.listdir(config.RAW_DATA_DIR)
    for file in files:
        file_path = os.path.join(config.RAW_DATA_DIR, file)
        
        try:
            if file.endswith(".csv"):
                print(f"Parsing CSV: {file}")
                all_chunks.extend(extract_from_csv(file_path))
            elif file.endswith(".json"):
                print(f"Parsing JSON: {file}")
                all_chunks.extend(extract_from_json(file_path))
            elif file.endswith(".pdf"):
                print(f"Parsing PDF: {file}")
                all_chunks.extend(extract_from_pdf(file_path))
            elif file.endswith(".txt"):
                print(f"Parsing TXT: {file}")
                all_chunks.extend(extract_from_txt(file_path))
        except Exception as e:
            print(f"Error parsing file {file}: {e}")
            
    # Save processed chunks
    os.makedirs(config.PROCESSED_DATA_DIR, exist_ok=True)
    out_path = os.path.join(config.PROCESSED_DATA_DIR, "knowledge_base_chunks.json")
    
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(all_chunks, f, indent=4, ensure_ascii=False)
        
    print(f"Preprocessing completed! Total chunks extracted: {len(all_chunks)}")
    print(f"Saved to: {out_path}")

if __name__ == "__main__":
    run_preprocessing()
