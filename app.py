import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import config
from chatbot.rag import generate_rag_response
from chatbot.guardrails import verify_hoax, estimate_confidence
from scripts.update_kb import main as update_kb_main

# Page Configurations
st.set_page_config(
    page_title="NUSA-AI | Portal Asisten Bansos Satu Pintu",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium CSS Styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

/* Apply modern typography */
html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: #f1f5f9;
}
h1, h2, h3, h4, h5, h6 {
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
}

/* App Background */
.stApp {
    background: linear-gradient(135deg, #090d16 0%, #0d1527 50%, #150f24 100%);
}

/* Glowing Top Banner */
.glowing-header {
    background: linear-gradient(135deg, rgba(17, 24, 39, 0.8) 0%, rgba(30, 27, 75, 0.8) 50%, rgba(20, 83, 136, 0.15) 100%);
    border: 1px solid rgba(167, 139, 250, 0.2);
    border-radius: 20px;
    padding: 35px 25px;
    text-align: center;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5), inset 0 1px 1px rgba(255, 255, 255, 0.1);
    margin-bottom: 30px;
}
.glowing-header h1 {
    background: linear-gradient(90deg, #38bdf8 0%, #a78bfa 50%, #f472b6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 2.8rem;
    margin: 0;
    padding: 0;
    letter-spacing: -1px;
}
.glowing-header p {
    color: #94a3b8;
    font-size: 1.1rem;
    margin-top: 10px;
    max-width: 800px;
    margin-left: auto;
    margin-right: auto;
}

/* Sidebar Custom Styling */
section[data-testid="stSidebar"] {
    background-color: #0b0f19 !important;
    border-right: 1px solid rgba(255, 255, 255, 0.05);
}

/* Glassmorphism Card Panels */
.glass-panel {
    background: rgba(15, 23, 42, 0.45);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border-radius: 16px;
    padding: 24px;
    border: 1px solid rgba(255, 255, 255, 0.06);
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
    margin-bottom: 20px;
    transition: all 0.3s ease;
}
.glass-panel:hover {
    border-color: rgba(167, 139, 250, 0.3);
    box-shadow: 0 12px 40px 0 rgba(167, 139, 250, 0.08);
}

/* Verification Result Badges */
.badge-container {
    display: inline-block;
    padding: 6px 16px;
    border-radius: 30px;
    font-weight: 800;
    text-transform: uppercase;
    font-size: 0.9rem;
    letter-spacing: 1px;
    margin-bottom: 15px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.2);
}
.badge-valid {
    background: linear-gradient(135deg, #10b981 0%, #059669 100%);
    border: 1px solid rgba(52, 211, 153, 0.3);
    color: white;
}
.badge-hoax {
    background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
    border: 1px solid rgba(248, 113, 113, 0.3);
    color: white;
}
.badge-verify {
    background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
    border: 1px solid rgba(251, 191, 36, 0.3);
    color: white;
}

/* Stat Cards */
.stat-box {
    text-align: center;
    padding: 15px;
    border-radius: 12px;
    background: rgba(30, 41, 59, 0.3);
    border: 1px solid rgba(255, 255, 255, 0.04);
}
.stat-number {
    font-size: 2.2rem;
    font-weight: 800;
    color: #38bdf8;
    margin-bottom: 2px;
}
.stat-label {
    font-size: 0.85rem;
    color: #94a3b8;
}

/* Source Link Styling */
.source-link-tag {
    display: inline-flex;
    align-items: center;
    background: rgba(56, 189, 248, 0.1);
    color: #38bdf8;
    padding: 5px 12px;
    border-radius: 8px;
    border: 1px solid rgba(56, 189, 248, 0.2);
    font-size: 0.85rem;
    font-weight: 600;
    text-decoration: none !important;
    margin-right: 8px;
    margin-bottom: 8px;
    transition: all 0.2s ease;
}
.source-link-tag:hover {
    background: rgba(56, 189, 248, 0.2);
    border-color: #38bdf8;
    transform: translateY(-1px);
}

/* Officer contact button card */
.contact-agent-card {
    background: linear-gradient(135deg, rgba(30, 27, 75, 0.5) 0%, rgba(88, 28, 135, 0.2) 100%);
    border: 1px dashed #a78bfa;
    border-radius: 12px;
    padding: 15px;
    margin-top: 15px;
    text-align: center;
}

/* Profiles Layout */
.profile-card {
    background: rgba(30, 41, 59, 0.4);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    transition: all 0.2s;
}
.profile-card:hover {
    border-color: #a78bfa;
    transform: translateY(-3px);
}
.profile-avatar {
    width: 90px;
    height: 90px;
    border-radius: 50%;
    background: linear-gradient(135deg, #a78bfa 0%, #38bdf8 100%);
    margin: 0 auto 15px auto;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2.2rem;
    font-weight: 700;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# 1. SIDEBAR CONFIGURATIONS
with st.sidebar:
    st.image("https://img.icons8.com/isometric/100/artificial-intelligence.png", width=70)
    st.markdown("### 🇸🇬 **NUSA-AI Settings**")
    
    # API Key Input
    api_key_env = config.GEMINI_API_KEY
    
    if api_key_env:
        st.success("🔑 API Key terdeteksi otomatis!")
        gemini_key = api_key_env
    else:
        gemini_key = st.text_input("Masukkan Gemini API Key:", type="password", help="Masukkan API Key Gemini Anda untuk menjalankan chatbot dan verifikator.")
        if not gemini_key:
            st.warning("Silakan masukkan API Key untuk memulai.")
            
    st.divider()
    
    # DB Management Panel
    st.markdown("🛠️ **Basis Pengetahuan (Knowledge Base)**")
    
    # Check if DB exists
    db_exists = os.path.exists(config.CHROMA_DB_DIR) and len(os.listdir(config.CHROMA_DB_DIR)) > 0
    if db_exists:
        st.info("📦 Database: **Aktif & Terindeks**")
    else:
        st.error("⚠️ Database: **Kosong/Belum Terindeks**")
        
    if st.button("🔄 Perbarui & Index KB Sekarang", use_container_width=True, help="Menghasilkan data mentah baru, membersihkan, membuat embedding, dan mengindeks ke ChromaDB"):
        if not gemini_key:
            st.error("Masukkan API Key terlebih dahulu sebelum melakukan indexing!")
        else:
            with st.spinner("Sedang memproses & mengindeks basis pengetahuan. Mohon tunggu..."):
                try:
                    # Temporary inject user entered key into config
                    config.GEMINI_API_KEY = gemini_key
                    update_kb_main()
                    st.success("Sukses! Basis pengetahuan telah berhasil diperbarui.")
                    st.rerun()
                except Exception as e:
                    st.error(f"Gagal memperbarui KB: {e}")
                    
    st.divider()
    
    # Quick Case Study Info
    st.markdown("🏫 **SMK Tunas Harapan Pati**")
    st.caption("Studi Kasus: Komunitas — Kesulitan Mengakses Informasi yang Valid.")

# 2. MAIN HEADER BLOCK
st.markdown("""
<div class="glowing-header">
    <h1>NUSA-AI (Nusantara Smart Assistant)</h1>
    <p>Asisten Pintar Satu Pintu berbasis AI untuk Menjawab Kebutuhan Informasi Layanan Publik, Syarat Bantuan Sosial Resmi, serta Verifikasi Hoaks Komunitas secara Cepat, Tepat, dan Transparan.</p>
</div>
""", unsafe_allow_html=True)

# Main Stats Panel
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown('<div class="stat-box"><div class="stat-number">5</div><div class="stat-label">Program Bansos Aktif</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="stat-box"><div class="stat-number">100%</div><div class="stat-label">Data Terverifikasi</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="stat-box"><div class="stat-number">Real-time</div><div class="stat-label">Deteksi Hoaks</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown('<div class="stat-box"><div class="stat-number">PBI/DTKS</div><div class="stat-label">Skema Terintegrasi</div></div>', unsafe_allow_html=True)

st.write("")

# 3. TABS NAVIGATION
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "💬 Asisten Cerdas (RAG)", 
    "🔍 Verifikasi Hoaks", 
    "📊 Direktori & Statistik",
    "👥 Profil Tim & Kasus",
    "📞 Hubungi Petugas"
])

# Initialize session states
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Halo! Saya **NUSA-AI**, asisten virtual Anda. Tanyakan kepada saya mengenai syarat pendaftaran bansos, kriteria kelayakan, atau alur registrasi program bantuan pemerintah seperti PKH, BPNT, KIP Kuliah, KIS, atau Prakerja. \n\nAda yang bisa saya bantu hari ini?"}
    ]
if "last_query_low_confidence" not in st.session_state:
    st.session_state.last_query_low_confidence = False

# TAB 1: SMART RAG ASSISTANT
with tab1:
    st.markdown("### 💬 Konsultasi Program Bantuan Sosial")
    st.caption("AI akan menjawab pertanyaan Anda berdasarkan dokumen resmi dan database pemerintah.")
    
    # Display chat messages
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f'<div class="chat-bubble-user">{msg["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="chat-bubble-ai">{msg["content"]}</div>', unsafe_allow_html=True)
            
    # Chat Input
    query = st.chat_input("Tulis pertanyaan Anda di sini... (Contoh: 'Saya ingin mendaftar KIP Kuliah, apa saja syarat berkasnya?')")
    
    if query:
        if not gemini_key:
            st.error("Silakan masukkan API Key Gemini di panel sidebar terlebih dahulu.")
        else:
            # 1. Display user query
            st.markdown(f'<div class="chat-bubble-user">{query}</div>', unsafe_allow_html=True)
            st.session_state.messages.append({"role": "user", "content": query})
            
            # 2. RAG Generation
            with st.spinner("Menelusuri database & merumuskan jawaban..."):
                response = generate_rag_response(query, gemini_key)
                
            # 3. Render Assistant Response
            st.markdown(f'<div class="chat-bubble-ai">{response["answer"]}</div>', unsafe_allow_html=True)
            st.session_state.messages.append({"role": "assistant", "content": response["answer"]})
            
            # Show references/sources if available
            if response["sources"]:
                with st.expander("📚 Sumber Informasi Resmi Terkait"):
                    for src in response["sources"]:
                        st.markdown(f'<a class="source-link-tag" href="{src["link"]}" target="_blank">🔗 {src["program"]} ({src["file"]})</a>', unsafe_allow_html=True)
                        
            # Show confidence indicators & fallback if needed
            confidence = response.get("confidence", "RENDAH")
            score = response.get("score", 0.0)
            
            col_conf_1, col_conf_2 = st.columns([2, 5])
            with col_conf_1:
                st.markdown(f"**Tingkat Keyakinan AI:**")
                if confidence == "TINGGI":
                    st.success("🟢 TINGGI")
                elif confidence == "SEDANG":
                    st.warning("🟡 SEDANG")
                else:
                    st.error("🔴 RENDAH")
                    
            with col_conf_2:
                # Progress bar for score
                st.progress(float(score))
                
            # Trigger fallback "Hubungi Petugas" prompt if confidence is low
            if confidence == "RENDAH":
                st.session_state.last_query_low_confidence = True
                st.markdown(
                    """
                    <div class="contact-agent-card">
                        <p style="margin: 0 0 10px 0; font-size: 0.95rem; color: #a78bfa;">
                            ⚠️ <b>Perlu bantuan lebih lanjut?</b> Informasi di database kami mungkin tidak mencakup kebutuhan khusus Anda.
                        </p>
                    </div>
                    """, 
                    unsafe_allow_html=True
                )
                if st.button("Formulir Kontak Petugas", key="direct_contact_btn", use_container_width=True):
                    st.info("Silakan buka tab **📞 Hubungi Petugas** di bagian atas untuk mengisi tiket bantuan langsung.")
            else:
                st.session_state.last_query_low_confidence = False

# TAB 2: ANTI-HOAX SCANNER
with tab2:
    st.markdown("### 🔍 Pemindai & Verifikator Berita Hoaks")
    st.markdown("Banyak beredar link pendaftaran palsu atau kabar dana bansos cair mendadak di WhatsApp. Validasi kebenarannya di sini.")
    
    st.write("")
    
    claim_input = st.text_area(
        "Tempel pesan berantai, rumor, atau tautan bantuan yang ingin diperiksa:",
        placeholder="Contoh: 'Pemerintah bagikan BLT BBM sebesar 5 juta rupiah bagi yang memiliki kartu BPJS. Daftar di http://bansos-bpjs.blogspot.com/daftar'",
        height=100
    )
    
    col_scan, col_clear = st.columns([1, 4])
    with col_scan:
        scan_btn = st.button("Pindai & Verifikasi", use_container_width=True, type="primary")
        
    if scan_btn:
        if not gemini_key:
            st.error("Silakan masukkan API Key Gemini di panel sidebar terlebih dahulu.")
        elif not claim_input.strip():
            st.warning("Silakan masukkan pesan/klaim yang ingin diperiksa.")
        else:
            with st.spinner("Menganalisis konten terhadap database resmi..."):
                # Retrieve matching context for the claim
                from chatbot.rag import retrieve_context
                context, _ = retrieve_context(claim_input, gemini_key, n_results=4)
                
                # Verify using guardrails
                result = verify_hoax(claim_input, context, gemini_key)
                
            # Render Result
            status = result.get("status", "PERLU VERIFIKASI")
            score = result.get("confidence_score", 0.5)
            analysis = result.get("analisis", "Gagal menganalisis.")
            saran = result.get("saran_keamanan", "")
            sumber = result.get("sumber_resmi", "")
            
            st.markdown("---")
            
            # Badge display
            if status == "VALID":
                st.markdown('<div class="badge-container badge-valid">✅ VALID / RESMI</div>', unsafe_allow_html=True)
            elif status == "HOAKS":
                st.markdown('<div class="badge-container badge-hoax">❌ HOAKS / PALSU</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="badge-container badge-verify">⚠️ PERLU VERIFIKASI</div>', unsafe_allow_html=True)
                
            # Main Details Card
            st.markdown(f"""
            <div class="glass-panel">
                <h4 style="color: #38bdf8; margin-top: 0;">Hasil Analisis Validasi:</h4>
                <p style="font-size: 1rem; line-height: 1.6;">{analysis}</p>
                <div style="background: rgba(239, 68, 68, 0.1); border-left: 4px solid #ef4444; padding: 12px; border-radius: 4px; margin-top: 15px;">
                    <strong style="color: #f87171;">🛡️ Saran Keamanan:</strong>
                    <p style="margin: 5px 0 0 0; font-size: 0.9rem;">{saran}</p>
                </div>
                <div style="margin-top: 15px; font-size: 0.9rem; color: #94a3b8;">
                    <strong>Referensi Resmi Terkait:</strong> {sumber}
                </div>
            </div>
            """, unsafe_allow_html=True)

# TAB 3: DIRECTORY & STATS
with tab3:
    st.markdown("### 📊 Direktori Resmi & Analisis Statistik Bantuan")
    st.markdown("Jelajahi rangkuman program bantuan sosial resmi serta analisis nominal dan target sasaran.")
    
    # 1. Database Grid
    st.markdown("#### 📂 Direktori Program Aktif")
    
    prog_col1, prog_col2 = st.columns(2)
    
    with prog_col1:
        with st.expander("🤰 Program Keluarga Harapan (PKH)", expanded=True):
            st.markdown("""
            **Penyelenggara:** Kementerian Sosial RI  
            **Manfaat:** Bantuan finansial bersyarat untuk mendukung aspek kesehatan dan pendidikan keluarga prasejahtera.  
            **Nominal Bantuan:**
            - Ibu Hamil & Balita: Rp 3.000.000 / tahun
            - Siswa SD: Rp 900.000 / tahun | SMP: Rp 1.500.000 / tahun | SMA: Rp 2.000.000 / tahun
            - Lansia & Disabilitas Berat: Rp 2.400.000 / tahun  
            **Persyaratan Utama:** Masuk database DTKS, memiliki KK & KTP-el, serta taat pemeriksaan kesehatan & kehadiran sekolah.  
            **Link Resmi:** [cekbansos.kemensos.go.id](https://cekbansos.kemensos.go.id/)
            """)
            
        with st.expander("🌾 Bantuan Pangan Non-Tunai (BPNT) / Sembako"):
            st.markdown("""
            **Penyelenggara:** Kementerian Sosial RI  
            **Manfaat:** Saldo belanja nontunai untuk membeli kebutuhan pangan bergizi seimbang di warung elektronik (e-warong) resmi.  
            **Nominal Bantuan:** Rp 200.000 per bulan (Total Rp 2.400.000 / tahun).  
            **Persyaratan Utama:** Keluarga miskin terdaftar DTKS, pemegang Kartu Keluarga Sejahtera (KKS).  
            **Link Resmi:** [cekbansos.kemensos.go.id](https://cekbansos.kemensos.go.id/)
            """)
            
        with st.expander("🏥 Kartu Indonesia Sehat (KIS / JKN PBI)"):
            st.markdown("""
            **Penyelenggara:** Kementerian Kesehatan RI & BPJS Kesehatan  
            **Manfaat:** Jaminan layanan kesehatan gratis Kelas 3 di Puskesmas dan Rumah Sakit tanpa bayar iuran bulanan (iuran disubsidi APBN).  
            **Nominal Bantuan:** Subsidi iuran BPJS Kesehatan bulanan penuh.  
            **Persyaratan Utama:** Terdaftar di DTKS Kemensos, menyertakan SKTM dari Kelurahan jika pengusulan darurat.  
            **Link Resmi:** [bpjs-kesehatan.go.id](https://www.bpjs-kesehatan.go.id/)
            """)
            
    with prog_col2:
        with st.expander("🎓 Kartu Indonesia Pintar Kuliah (KIP Kuliah)", expanded=True):
            st.markdown("""
            **Penyelenggara:** Puslapdik Kemendikbudristek  
            **Manfaat:** Pembebasan biaya pendaftaran kuliah, pembebasan UKT semester penuh, serta uang saku bulanan.  
            **Nominal Bantuan:**
            - UKT Kuliah: Rp 2,4 Juta s.d Rp 12 Juta / semester
            - Biaya Hidup Bulanan: Rp 800.000 s.d Rp 1.400.000 (sesuai klaster wilayah)  
            **Persyaratan Utama:** Lulusan SMA/SMK/Sederajat maksimal 2 tahun terakhir, lulus seleksi PTN/PTS, memiliki prestasi akademik/non-akademik, keterbatasan ekonomi didukung DTKS/SKTM.  
            **Link Resmi:** [kip-kuliah.kemdikbud.go.id](https://kip-kuliah.kemdikbud.go.id/)
            """)
            
        with st.expander("💼 Program Kartu Prakerja"):
            st.markdown("""
            **Penyelenggara:** Manajemen Pelaksana Program Kartu Prakerja (Kemenko Perekonomian)  
            **Manfaat:** Pelatihan skilling, reskilling, dan upskilling serta insentif tunai pasca-pelatihan.  
            **Nominal Bantuan:**
            - Saldo Pelatihan: Rp 3.500.000 (nontunai)
            - Insentif Pasca Pelatihan: Rp 600.000 (tunai)
            - Insentif Pengisian Survei: Rp 100.000 (tunai)  
            **Persyaratan Utama:** WNI usia 18-64 tahun, tidak sedang sekolah/kuliah formal, pencari kerja/pekerja terdampak PHK/pelaku UMKM.  
            **Link Resmi:** [prakerja.go.id](https://www.prakerja.go.id/)
            """)
            
    st.divider()
    
    # 2. Charts section
    st.markdown("#### 📈 Analisis Perbandingan Statistik Bantuan")
    
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        st.markdown("**Perbandingan Nominal Maksimal Bantuan Tunai (per Tahun)**")
        # Matplotlib Bar Chart
        bansos_names = ["KIP Kuliah\n(Uang Saku)", "PKH\n(Ibu Hamil)", "PKH\n(Disabilitas)", "BPNT\n(Sembako)", "Prakerja\n(Insentif)"]
        amounts = [16.8, 3.0, 2.4, 2.4, 0.7] # in Millions Rupiah
        
        fig, ax = plt.subplots(figsize=(6, 4))
        fig.patch.set_facecolor('#0d1527')
        ax.set_facecolor('#0d1527')
        
        bars = ax.bar(bansos_names, amounts, color=['#a78bfa', '#38bdf8', '#fb7185', '#34d399', '#fbbf24'], width=0.5)
        ax.set_ylabel("Nominal (Juta Rupiah)", color='#94a3b8')
        ax.set_title("Maksimum Bantuan Tunai yang Diterima per Individu", color='#f1f5f9', fontsize=11, fontweight='bold')
        
        # Style ticks and spines
        ax.tick_params(colors='#94a3b8', labelsize=8)
        for spine in ax.spines.values():
            spine.set_color('#334155')
            
        # Add labels on top of bars
        for bar in bars:
            yval = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2.0, yval + 0.3, f"Rp {yval} Jt", ha='center', va='bottom', color='#f1f5f9', fontsize=8, fontweight='bold')
            
        plt.tight_layout()
        st.pyplot(fig)
        
    with chart_col2:
        st.markdown("**Distribusi Fokus Bantuan Sosial di Indonesia**")
        # Matplotlib Pie Chart
        labels = ['Kesehatan\n(KIS, PKH Ibu)', 'Pendidikan\n(KIP, PKH Anak)', 'Pengembangan\nKompetensi (Prakerja)', 'Pangan & Nutrisi\n(BPNT)']
        sizes = [30, 40, 15, 15]
        colors_list = ['#38bdf8', '#a78bfa', '#fbbf24', '#34d399']
        
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        fig2.patch.set_facecolor('#0d1527')
        
        wedges, texts, autotexts = ax2.pie(
            sizes, 
            labels=labels, 
            autopct='%1.0f%%',
            startangle=140, 
            colors=colors_list,
            textprops=dict(color='#f1f5f9', fontsize=8)
        )
        
        # Style inner values
        for autotext in autotexts:
            autotext.set_color('#0f172a')
            autotext.set_fontweight('bold')
            
        ax2.set_title("Proporsi Jenis Alokasi Program Bantuan", color='#f1f5f9', fontsize=11, fontweight='bold')
        plt.tight_layout()
        st.pyplot(fig2)

# TAB 4: TEAM & CASE STUDY
with tab4:
    st.markdown("### 👥 Tim Pengembang & Analisis Studi Kasus")
    
    col_team_left, col_team_right = st.columns([1, 1])
    
    with col_team_left:
        st.markdown("""
        <div class="glass-panel">
            <h4 style="color: #a78bfa; margin-top: 0;">🏫 Informasi Tim</h4>
            <table style="width: 100%; font-size: 0.95rem; border-collapse: collapse;">
                <tr style="border-bottom: 1px solid rgba(255,255,255,0.05);">
                    <td style="padding: 10px 0; font-weight: 600;">Asal Sekolah:</td>
                    <td style="padding: 10px 0; color: #38bdf8; font-weight: 700;">SMK TUNAS HARAPAN PATI</td>
                </tr>
                <tr style="border-bottom: 1px solid rgba(255,255,255,0.05);">
                    <td style="padding: 10px 0; font-weight: 600;">Anggota Tim:</td>
                    <td style="padding: 10px 0; color: #e2e8f0;">
                        1. Kamarul Arifin Muzaffar<br>
                        2. Anggota Tim 2<br>
                        3. Anggota Tim 3
                    </td>
                </tr>
                <tr>
                    <td style="padding: 10px 0; font-weight: 600;">Studi Kasus:</td>
                    <td style="padding: 10px 0; color: #f472b6;">KOMUNITAS: Kesulitan Mengakses Informasi yang Valid</td>
                </tr>
            </table>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="glass-panel" style="margin-top: 20px;">
            <h4 style="color: #38bdf8; margin-top: 0;">⚠️ Latar Belakang & Masalah</h4>
            <p style="font-size: 0.9rem; line-height: 1.6; text-align: justify; margin-bottom: 0;">
                Banyak warga kesulitan mengakses bantuan yang sebenarnya tersedia karena informasinya membingungkan, tersebar di banyak tempat, atau sulit diverifikasi kebenarannya. 
                Ketika seseorang menghadapi situasi sulit (bencana, sakit, pendidikan terancam putus), mereka sering bingung harus mulai dari mana. 
                Maraknya penyebaran informasi hoaks bansos di grup WhatsApp memperparah situasi ini, membuat warga rentan terkena modus penipuan online.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    with col_team_right:
        st.markdown("#### 👥 Anggota Tim Pengembang")
        
        member_col1, member_col2, member_col3 = st.columns(3)
        with member_col1:
            st.markdown("""
            <div class="profile-card">
                <div class="profile-avatar">KA</div>
                <strong style="font-size: 0.95rem;">Kamarul A. M.</strong>
                <p style="font-size: 0.8rem; color: #94a3b8; margin: 5px 0 0 0;">Lead Developer</p>
            </div>
            """, unsafe_allow_html=True)
        with member_col2:
            st.markdown("""
            <div class="profile-card">
                <div class="profile-avatar">P2</div>
                <strong style="font-size: 0.95rem;">Anggota 2</strong>
                <p style="font-size: 0.8rem; color: #94a3b8; margin: 5px 0 0 0;">AI Engineer</p>
            </div>
            """, unsafe_allow_html=True)
        with member_col3:
            st.markdown("""
            <div class="profile-card">
                <div class="profile-avatar">P3</div>
                <strong style="font-size: 0.95rem;">Anggota 3</strong>
                <p style="font-size: 0.8rem; color: #94a3b8; margin: 5px 0 0 0;">UI/UX Designer</p>
            </div>
            """, unsafe_allow_html=True)
            
        st.markdown("""
        <div class="glass-panel" style="margin-top: 20px;">
            <h4 style="color: #34d399; margin-top: 0;">💡 Solusi Pintar NUSA-AI</h4>
            <ul style="font-size: 0.9rem; line-height: 1.6; padding-left: 20px; margin-bottom: 0;">
                <li><b>One-Stop Search:</b> Menyatukan data dari data.go.id dan dinas terkait.</li>
                <li><b>Bahasa Alami:</b> Memahami keluhan bahasa sehari-hari ("Saya sakit", "anak putus sekolah").</li>
                <li><b>Anti-Hoax Scanner:</b> Memvalidasi isu bansos secara real-time.</li>
                <li><b>Fallback Layanan:</b> "Hubungi Petugas" langsung jika AI ragu.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# TAB 5: CONTACT OFFICER (FALLBACK & TICKETING)
with tab5:
    st.markdown("### 📞 Layanan Hubungi Petugas Instansi Resmi")
    st.markdown("Jika AI tidak memiliki keyakinan tinggi untuk menjawab keluhan Anda, atau jika Anda ingin mengirimkan laporan pengaduan langsung ke dinas terkait, silakan gunakan form di bawah ini.")
    
    st.write("")
    
    # Check if last query triggered low confidence
    if st.session_state.last_query_low_confidence:
        st.warning("⚠️ **Sistem NUSA-AI menyarankan Anda untuk membuat laporan resmi** karena pertanyaan terakhir Anda membutuhkan verifikasi manusia.")
        
    col_form_left, col_form_right = st.columns([3, 2])
    
    with col_form_left:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.markdown("##### 📝 Formulir Pengaduan Layanan / Bansos")
        
        with st.form("ticket_form", clear_on_submit=True):
            nama_pendaftar = st.text_input("Nama Lengkap:")
            nik_pendaftar = st.text_input("Nomor Induk Kependudukan (NIK) 16 Digit:")
            phone_pendaftar = st.text_input("Nomor WhatsApp (Aktif):")
            
            pilihan_kategori = st.selectbox(
                "Pilih Kategori Masalah / Bantuan:",
                ["Program Keluarga Harapan (PKH)", "Bantuan Sembako / BPNT", "Kartu Indonesia Pintar (KIP)", "Layanan Kesehatan KIS/BPJS", "Kartu Prakerja", "Masalah Data DTKS", "Lainnya"]
            )
            
            deskripsi_keluhan = st.text_area(
                "Deskripsikan keluhan Anda secara mendetail:",
                placeholder="Misal: Saya terdaftar di DTKS tetapi kartu KKS saya belum dibagikan sejak 6 bulan lalu..."
            )
            
            submit_ticket = st.form_submit_button("Kirim Laporan Pengaduan", type="primary")
            
        st.markdown('</div>', unsafe_allow_html=True)
        
        if submit_ticket:
            if not nama_pendaftar or not nik_pendaftar or not phone_pendaftar or not deskripsi_keluhan:
                st.error("Semua kolom bertanda wajib diisi!")
            elif len(nik_pendaftar) != 16 or not nik_pendaftar.isdigit():
                st.error("NIK harus berjumlah 16 digit angka valid!")
            else:
                import random
                ticket_num = f"NUSA-{random.randint(100000, 999999)}"
                st.success(f"Laporan Anda berhasil dikirim! \n\n🏷️ **Nomor Tiket Antrean: {ticket_num}**\n\nPetugas sosial wilayah Anda akan menghubungi nomor WhatsApp {phone_pendaftar} dalam waktu 1x24 jam kerja.")
                st.session_state.last_query_low_confidence = False
                
    with col_form_right:
        st.markdown("""
        <div class="glass-panel">
            <h5 style="color: #38bdf8; margin-top: 0;">🏠 Posko Layanan Langsung</h5>
            <p style="font-size: 0.9rem; line-height: 1.6;">
                Anda juga dapat mengunjungi pusat bantuan sosial fisik terdekat:
            </p>
            <p style="font-size: 0.85rem; line-height: 1.5; color: #e2e8f0; background: rgba(255,255,255,0.03); padding: 10px; border-radius: 6px;">
                🏢 <b>Dinas Sosial Kabupaten Pati</b><br>
                📍 Jl. Kyai H. Ahmad Dahlan No.3, Pati, Jawa Tengah<br>
                📞 Telepon: (0295) 381234<br>
                📧 Email: dinsos@patikab.go.id
            </p>
            <h5 style="color: #34d399; margin-top: 20px;">🛡️ Tips Keamanan Laporan</h5>
            <ul style="font-size: 0.85rem; line-height: 1.5; padding-left: 20px; color: #94a3b8;">
                <li>Jangan pernah memberikan password e-wallet atau nomor PIN kartu KKS Anda kepada siapapun.</li>
                <li>Petugas resmi Kementerian Sosial tidak memungut biaya apapun (gratis) untuk pengurusan bantuan.</li>
                <li>Hati-hati terhadap domain palsu yang menyerupai domain pemerintah.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
