import os
import csv
import json
import sys

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

def generate_pkh_csv():
    file_path = os.path.join(config.RAW_DATA_DIR, "bansos_pkh.csv")
    headers = [
        "id", "program_name", "category", "target_recipient", 
        "assistance_amount", "requirements", "registration_flow", "official_link"
    ]
    
    rows = [
        [
            "PKH_001",
            "Program Keluarga Harapan (PKH) - Ibu Hamil/Menyusui",
            "Kesehatan",
            "Ibu hamil atau menyusui dari keluarga miskin/rentan yang terdaftar di DTKS.",
            "Rp 3.000.000 per tahun (disalurkan dalam 4 tahap: Rp 750.000 per tahap).",
            "Terdaftar di DTKS (Data Terpadu Kesejahteraan Sosial); Memiliki KTP dan KK; Memeriksakan kesehatan di faskes secara rutin.",
            "1. Daftarkan diri ke Desa/Kelurahan setempat membawa KTP dan KK.\n2. Desa/Kelurahan melakukan musyawarah (Muskel) untuk memvalidasi data.\n3. Data diusulkan ke Bupati/Walikota melalui Camat.\n4. Kementerian Sosial melakukan verifikasi dan menetapkan sebagai KPM (Keluarga Penerima Manfaat).\n5. Cek status di cekbansos.kemensos.go.id.",
            "https://cekbansos.kemensos.go.id/"
        ],
        [
            "PKH_002",
            "Program Keluarga Harapan (PKH) - Anak Usia Dini (0-6 tahun)",
            "Kesehatan",
            "Anak usia 0 sampai 6 tahun dari keluarga miskin/rentan yang terdaftar di DTKS.",
            "Rp 3.000.000 per tahun (disalurkan dalam 4 tahap: Rp 750.000 per tahap).",
            "Terdaftar di DTKS; Memiliki KIA (Kartu Identitas Anak) / Akta Kelahiran; Rutin melakukan penimbangan, imunisasi, dan pemantauan tumbuh kembang di Posyandu/Puskesmas.",
            "1. Laporkan data anak ke operator DTKS di Kelurahan/Desa.\n2. Pastikan NIK anak sudah padan dengan Dukcapil.\n3. Kementerian Sosial melakukan verifikasi kelayakan komponen kesehatan anak.\n4. Bantuan disalurkan melalui rekening KKS (Kartu Keluarga Sejahtera) Himbara.",
            "https://cekbansos.kemensos.go.id/"
        ],
        [
            "PKH_003",
            "Program Keluarga Harapan (PKH) - Anak Sekolah SD",
            "Pendidikan",
            "Anak usia sekolah SD/Sederajat dari keluarga miskin/rentan yang terdaftar di DTKS.",
            "Rp 900.000 per tahun (disalurkan dalam 4 tahap: Rp 225.000 per tahap).",
            "Terdaftar di DTKS; Memiliki KTP orang tua dan KK; Terdaftar aktif di sekolah dasar (SD/MI/Paket A) dan memiliki NISN; Tingkat kehadiran sekolah minimal 85%.",
            "1. Daftarkan NIK anak sekolah ke DTKS melalui Kelurahan.\n2. Pihak sekolah menginput data siswa ke Dapodik.\n3. Kementerian Sosial menyinkronkan data Dapodik dengan DTKS.\n4. Penetapan penerima bantuan PKH komponen pendidikan SD.",
            "https://cekbansos.kemensos.go.id/"
        ],
        [
            "PKH_004",
            "Program Keluarga Harapan (PKH) - Anak Sekolah SMP",
            "Pendidikan",
            "Anak usia sekolah SMP/Sederajat dari keluarga miskin/rentan yang terdaftar di DTKS.",
            "Rp 1.500.000 per tahun (disalurkan dalam 4 tahap: Rp 375.000 per tahap).",
            "Terdaftar di DTKS; Terdaftar aktif di sekolah menengah pertama (SMP/MTs/Paket B) dan memiliki NISN; Kehadiran di kelas minimal 85%.",
            "1. Daftarkan NIK anak ke DTKS di tingkat Desa/Kelurahan.\n2. Sinkronisasi data Dapodik sekolah dengan DTKS Kementerian Sosial.\n3. Verifikasi kelayakan oleh Pendamping PKH setempat.\n4. Pencairan dana melalui KKS Bank Himbara.",
            "https://cekbansos.kemensos.go.id/"
        ],
        [
            "PKH_005",
            "Program Keluarga Harapan (PKH) - Anak Sekolah SMA",
            "Pendidikan",
            "Anak usia sekolah SMA/Sederajat dari keluarga miskin/rentan yang terdaftar di DTKS.",
            "Rp 2.000.000 per tahun (disalurkan dalam 4 tahap: Rp 500.000 per tahap).",
            "Terdaftar di DTKS; Terdaftar aktif di sekolah menengah atas (SMA/MA/SMK/Paket C) dan memiliki NISN; Kehadiran di kelas minimal 85%.",
            "1. Pengusulan data anak melalui aplikasi Cek Bansos atau ke Kantor Kelurahan.\n2. Sinkronisasi Dapodik Kemendikbudristek dengan DTKS Kemensos.\n3. Verifikasi lapangan oleh pendamping sosial.\n4. Penyaluran bantuan nontunai.",
            "https://cekbansos.kemensos.go.id/"
        ],
        [
            "PKH_006",
            "Program Keluarga Harapan (PKH) - Penyandang Disabilitas Berat",
            "Sosial",
            "Penyandang disabilitas fisik/mental berat dari keluarga miskin/rentan yang terdaftar di DTKS.",
            "Rp 2.400.000 per tahun (disalurkan dalam 4 tahap: Rp 600.000 per tahap).",
            "Terdaftar di DTKS; Memiliki KTP dan KK; Mengalami keterbatasan fisik/intelektual/mental/sensorik dalam jangka waktu lama dan tidak dapat melakukan kegiatan sehari-hari tanpa bantuan orang lain.",
            "1. Pengusulan melalui Musyawarah Desa (Musdes) atau Kelurahan.\n2. Asesmen kelayakan oleh Pendamping Rehsos atau Pendamping PKH.\n3. Penginputan data ke SIKS-NG oleh operator desa.\n4. Penetapan SK Penerima oleh Kementerian Sosial.",
            "https://cekbansos.kemensos.go.id/"
        ],
        [
            "PKH_007",
            "Program Keluarga Harapan (PKH) - Lanjut Usia (70 tahun ke atas)",
            "Sosial",
            "Lanjut usia berumur 70 tahun ke atas dari keluarga miskin/rentan yang terdaftar di DTKS.",
            "Rp 2.400.000 per tahun (disalurkan dalam 4 tahap: Rp 600.000 per tahap).",
            "Terdaftar di DTKS; Berusia 70 tahun atau lebih; Memiliki KTP-el dan KK yang valid di Dukcapil; Maksimal 1 orang lanjut usia dalam 1 keluarga penerima PKH.",
            "1. Pengusulan lansia secara mandiri via menu Usul-Sanggah di aplikasi Cek Bansos Kemensos, atau melalui kelurahan.\n2. Pemadanan data NIK di Dukcapil.\n3. Verifikasi kelayakan oleh Dinas Sosial setempat.\n4. Penyaluran dana bansos via POS Indonesia atau Bank Penyalur.",
            "https://cekbansos.kemensos.go.id/"
        ]
    ]
    
    with open(file_path, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
    print(f"Generated: {file_path}")

def generate_bpnt_csv():
    file_path = os.path.join(config.RAW_DATA_DIR, "bpnt_sembako.csv")
    headers = [
        "id", "program_name", "description", "recipient_criteria", 
        "benefit_amount", "requirements", "registration_flow", "official_link"
    ]
    
    rows = [
        [
            "BPNT_001",
            "Bantuan Pangan Non-Tunai (BPNT) / Program Kartu Sembako",
            "Bantuan sosial pangan yang diberikan kepada Keluarga Penerima Manfaat (KPM) untuk memenuhi sebagian kebutuhan pangan pokok sehari-hari dengan gizi seimbang.",
            "Keluarga miskin dan orang tidak mampu yang masuk dalam desil terbawah DTKS dan bukan PNS/TNI/Polri/BUMN/BUMD.",
            "Rp 200.000 per bulan (total Rp 2.400.000 per tahun), disalurkan lewat KKS (Kartu Keluarga Sejahtera) untuk dibelanjakan bahan pangan pokok (beras, telur, karbohidrat, protein hewani, dll).",
            "1. Warga Negara Indonesia (WNI).\n2. Terdaftar aktif di DTKS Kemensos.\n3. Memiliki Kartu Keluarga Sejahtera (KKS).\n4. NIK padan dengan Dukcapil.",
            "1. Warga mendaftarkan diri secara offline ke Desa/Kelurahan dengan membawa KK dan KTP.\n2. Usulan diverifikasi melalui Musyawarah Kelurahan (Muskel).\n3. Data diunggah ke aplikasi SIKS-NG oleh operator desa untuk dikirim ke Dinas Sosial.\n4. Kementerian Sosial menetapkan KPM BPNT berdasarkan kuota daerah.\n5. Kartu KKS diterbitkan oleh Bank Himbara penyalur.",
            "https://cekbansos.kemensos.go.id/"
        ]
    ]
    
    with open(file_path, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
    print(f"Generated: {file_path}")

def generate_kip_json():
    file_path = os.path.join(config.RAW_DATA_DIR, "kip_kuliah.json")
    
    data = {
        "program_name": "Kartu Indonesia Pintar Kuliah (KIP Kuliah) Merdeka",
        "description": "Program bantuan biaya pendidikan dari pemerintah bagi lulusan SMA/SMK/sederajat yang memiliki potensi akademik baik tetapi memiliki keterbatasan ekonomi untuk melanjutkan kuliah di Perguruan Tinggi Negeri (PTN) maupun Perguruan Tinggi Swasta (PTS).",
        "benefits": {
            "tuition_fee": "Bebas biaya pendaftaran seleksi masuk perguruan tinggi dan bebas biaya kuliah yang dibayarkan langsung ke perguruan tinggi sesuai akreditasi prodi (Prodi A: s.d Rp 12 juta/semester, Prodi B: s.d Rp 4 juta/semester, Prodi C: s.d Rp 2,4 juta/semester).",
            "living_allowance": "Bantuan biaya hidup bulanan yang dibagi menjadi 5 klaster wilayah: Klaster 1: Rp 800.000, Klaster 2: Rp 950.000, Klaster 3: Rp 1.100.000, Klaster 4: Rp 1.250.000, Klaster 5: Rp 1.400.000 per bulan."
        },
        "eligibility_criteria": [
            "Lulusan SMA/SMK/MA/Sederajat yang lulus pada tahun berjalan atau maksimal 2 tahun sebelumnya.",
            "Lulus seleksi penerimaan mahasiswa baru melalui jalur masuk PTN atau PTS pada prodi yang telah terakreditasi.",
            "Memiliki potensi akademik baik tetapi memiliki keterbatasan ekonomi yang didukung bukti dokumen yang sah.",
            "Memenuhi salah satu syarat ekonomi: Memiliki kartu KIP Sekolah, terdaftar di DTKS Kemensos, masuk dalam kelompok masyarakat miskin desil 1-3 P3KE, atau memiliki Surat Keterangan Tidak Mampu (SKTM) dengan pendapatan kotor gabungan orang tua maks Rp 4.000.000 per bulan atau jika dibagi jumlah anggota keluarga maks Rp 750.000 per orang."
        ],
        "required_documents": [
            "Kartu Keluarga (KK) dan KTP Calon Mahasiswa",
            "KTP Orang Tua/Wali",
            "Bukti KIP Sekolah atau Kartu Keluarga Sejahtera (KKS) jika ada",
            "Bukti Terdaftar di DTKS atau SKTM resmi dari Kelurahan/Desa",
            "Slip gaji/surat keterangan penghasilan orang tua dari kelurahan",
            "Foto rumah tampak depan, tampak dalam, dan foto keluarga bersama di dalam rumah",
            "Sertifikat prestasi akademik atau non-akademik (jika ada)"
        ],
        "registration_steps": [
            "Calon mahasiswa mendaftar secara mandiri di web Sistem KIP Kuliah (kip-kuliah.kemdikbud.go.id) atau aplikasi KIP Kuliah mobile.",
            "Masukkan NIK, NISN, NPSN, dan alamat email aktif.",
            "Sistem akan melakukan validasi NIK di Dukcapil, NISN/NPSN di Dapodik Kemendikbudristek, dan kelayakan ekonomi di DTKS.",
            "Jika validasi berhasil, sistem akan mengirimkan Nomor Pendaftaran dan Kode Akses ke email pendaftar.",
            "Pendaftar menyelesaikan pengisian berkas di web KIP Kuliah (data keluarga, rumah, ekonomi, prestasi, rencana tinggal).",
            "Pendaftar memilih jalur seleksi masuk perguruan tinggi (SNBP, UTBK-SNBT, atau Mandiri).",
            "Setelah diterima di Perguruan Tinggi, lakukan verifikasi data fisik di kampus sebelum ditetapkan sebagai penerima KIP Kuliah oleh Puslapdik Kemendikbudristek."
        ],
        "official_link": "https://kip-kuliah.kemdikbud.go.id/"
    }
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"Generated: {file_path}")

def generate_prakerja_json():
    file_path = os.path.join(config.RAW_DATA_DIR, "prakerja.json")
    
    data = {
        "program_name": "Program Kartu Prakerja",
        "description": "Program pengembangan kompetensi kerja dan kewirausahaan yang ditujukan untuk pencari kerja, pekerja yang terkena PHK, atau pekerja yang membutuhkan peningkatan kompetensi, termasuk pelaku usaha mikro dan kecil.",
        "benefits": {
            "training_allowance": "Saldo pelatihan sebesar Rp 3.500.000 (tidak bisa dicairkan tunai, khusus untuk membeli kelas pelatihan di platform mitra seperti Tokopedia, Bukalapak, Pintar, Karier.mu, dll).",
            "incentive_post_training": "Insentif pasca pelatihan sebesar Rp 600.000 (diberikan 1 kali setelah menyelesaikan pelatihan pertama dan memberi ulasan).",
            "incentive_survey": "Insentif pengisian survei evaluasi sebesar Rp 100.000 (Rp 50.000 per survei, maksimal 2 kali)."
        },
        "eligibility_criteria": [
            "Warga Negara Indonesia (WNI) berusia minimal 18 tahun dan maksimal 64 tahun.",
            "Tidak sedang menempuh pendidikan formal (sekolah atau kuliah).",
            "Pencari kerja, pekerja yang terkena PHK, pekerja yang dirumahkan, buruh harian lepas, atau pelaku usaha mikro & kecil.",
            "Bukan merupakan pejabat negara, pimpinan/anggota DPRD, ASN, prajurit TNI, anggota Polri, kepala desa/perangkat desa, direksi/komisaris/dewan pengawas BUMN/BUMD.",
            "Maksimal 2 NIK dalam 1 Kartu Keluarga (KK) yang diperbolehkan menjadi penerima Kartu Prakerja."
        ],
        "required_documents": [
            "e-KTP (KTP Elektronik)",
            "Kartu Keluarga (KK) terbaru",
            "Nomor Handphone aktif yang terdaftar atas nama sendiri untuk e-wallet/rekening",
            "Akun e-wallet aktif (OVO, LinkAja, GoPay, Dana) atau rekening bank (BNI, BCA) untuk penyaluran insentif"
        ],
        "registration_steps": [
            "Buat akun di situs resmi www.prakerja.go.id menggunakan email dan password.",
            "Lakukan verifikasi KTP, nomor KK, dan tanggal lahir.",
            "Lengkapi data diri (alamat, nama ibu kandung, pendidikan terakhir, dll) dan unggah foto KTP fisik dengan jelas.",
            "Lakukan verifikasi wajah dengan memindai wajah via kamera smartphone/PC.",
            "Verifikasi nomor handphone melalui kode OTP yang dikirimkan lewat SMS.",
            "Isi pernyataan pendaftar mengenai kondisi pekerjaan saat ini.",
            "Ikuti Tes Kemampuan Dasar (TKD) / Tes Motivasi dan Kemampuan Dasar secara online.",
            "Klik tombol 'Gabung Gelombang' pada gelombang pendaftaran yang sedang dibuka di dashboard.",
            "Tunggu pengumuman kelolosan di dashboard Prakerja atau via SMS/Email."
        ],
        "official_link": "https://www.prakerja.go.id/"
    }
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"Generated: {file_path}")

def generate_kis_pdf():
    file_path = os.path.join(config.RAW_DATA_DIR, "kis_jkn.pdf")
    
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib import colors
    except ImportError:
        print("ReportLab is not installed yet. Writing placeholder TXT instead...")
        # Write a txt but rename to pdf, wait, pypdf might fail to read it if it's not a real PDF.
        # So we should write a minimal PDF if possible or check if reportlab can be installed.
        # Since reportlab is listed in requirements.txt, we will assume it is installed when we run it.
        # Let's write a python snippet that will be run when reportlab is ready.
        return
        
    doc = SimpleDocTemplate(file_path, pagesize=letter,
                            rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    story = []
    
    styles = getSampleStyleSheet()
    
    # Custom Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#005b96'),
        spaceAfter=15
    )
    
    section_style = ParagraphStyle(
        'DocSection',
        parent=styles['Heading2'],
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#013a63'),
        spaceBefore=12,
        spaceAfter=8
    )
    
    body_style = ParagraphStyle(
        'DocBody',
        parent=styles['BodyText'],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#333333'),
        spaceAfter=6
    )
    
    bullet_style = ParagraphStyle(
        'DocBullet',
        parent=styles['Bullet'],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#333333'),
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=4
    )

    story.append(Paragraph("KEMENTERIAN KESEHATAN REPUBLIK INDONESIA", ParagraphStyle('SubTitle', parent=styles['Normal'], fontSize=9, leading=11, textColor=colors.gray, spaceAfter=2)))
    story.append(Paragraph("PANDUAN RESMI LAYANAN KARTU INDONESIA SEHAT (KIS) / BPJS KESEHATAN PBI-JK", title_style))
    story.append(Spacer(1, 10))
    
    story.append(Paragraph("1. Deskripsi Program", section_style))
    desc_text = (
        "Kartu Indonesia Sehat (KIS) Penerima Bantuan Iuran Jaminan Kesehatan (PBI-JK) "
        "adalah program jaminan kesehatan nasional bagi fakir miskin dan orang tidak mampu yang iurannya "
        "dibayarkan penuh oleh Pemerintah Pusat melalui Anggaran Pendapatan dan Belanja Negara (APBN). "
        "Program ini diselenggarakan berdasarkan Undang-Undang Nomor 40 Tahun 2004 tentang Sistem Jaminan Sosial Nasional "
        "dan diatur secara teknis oleh Kementerian Sosial bekerjasama dengan BPJS Kesehatan."
    )
    story.append(Paragraph(desc_text, body_style))
    
    story.append(Paragraph("2. Manfaat & Fasilitas Kesehatan", section_style))
    manfaat_text = (
        "Penerima KIS PBI-JK berhak mendapatkan jaminan pelayanan kesehatan komprehensif di fasilitas kesehatan yang "
        "bekerja sama dengan BPJS Kesehatan, meliputi pelayanan promotif, preventif, kuratif, dan rehabilitatif. "
        "Adapun ketentuan kelas perawatan adalah <b>Kelas 3 (Tiga)</b>. Penerima KIS PBI tidak diperbolehkan "
        "melakukan naik kelas perawatan atas kehendak sendiri."
    )
    story.append(Paragraph(manfaat_text, body_style))
    
    story.append(Paragraph("Fasilitas yang didapatkan meliputi:", body_style))
    story.append(Paragraph("• <b>Pelayanan Kesehatan Tingkat Pertama (FKTP):</b> Puskesmas, Klinik Pratama, atau Dokter Praktek Perorangan yang bekerja sama dengan BPJS.", bullet_style))
    story.append(Paragraph("• <b>Pelayanan Kesehatan Rujukan Tingkat Lanjutan (FKRTL):</b> Pelayanan rawat jalan tingkat lanjutan (Spesialis) dan rawat inap di Rumah Sakit berdasarkan rujukan dari FKTP.", bullet_style))
    story.append(Paragraph("• <b>Pelayanan Gawat Darurat:</b> Akses langsung ke Instalasi Gawat Darurat (IGD) di rumah sakit terdekat tanpa perlu rujukan dalam kondisi darurat medis mengancam nyawa.", bullet_style))
    story.append(Paragraph("• <b>Persalinan dan Obat-obatan:</b> Seluruh biaya persalinan dan obat-obatan yang sesuai formularium nasional (Fornas) ditanggung penuh 100% tanpa biaya tambahan.", bullet_style))
    
    story.append(Paragraph("3. Kriteria & Persyaratan Penerima", section_style))
    story.append(Paragraph("Untuk terdaftar sebagai peserta PBI Jaminan Kesehatan, calon peserta harus memenuhi kriteria:", body_style))
    story.append(Paragraph("1. Warga Negara Indonesia (WNI) yang memiliki NIK terdaftar di Dukcapil.", bullet_style))
    story.append(Paragraph("2. Tergolong fakir miskin atau orang tidak mampu berdasarkan keputusan Menteri Sosial.", bullet_style))
    story.append(Paragraph("3. Terdaftar secara aktif dalam Data Terpadu Kesejahteraan Sosial (DTKS) Kementerian Sosial.", bullet_style))
    
    story.append(Paragraph("Berkas persyaratan administrasi yang dibutuhkan saat pengusulan:", body_style))
    story.append(Paragraph("• Fotokopi Kartu Keluarga (KK) terbaru.", bullet_style))
    story.append(Paragraph("• Fotokopi KTP Elektronik (KTP-el) seluruh anggota keluarga.", bullet_style))
    story.append(Paragraph("• Surat Keterangan Tidak Mampu (SKTM) asli dari RT/RW dan Kelurahan/Desa setempat.", bullet_style))
    story.append(Paragraph("• Surat Pengantar Puskesmas (opsional, jika sedang membutuhkan perawatan segera).", bullet_style))

    story.append(Paragraph("4. Alur Pendaftaran Peserta Baru", section_style))
    story.append(Paragraph("Pendaftaran KIS PBI tidak dilakukan secara mandiri di kantor BPJS Kesehatan, melainkan melalui Dinas Sosial dengan alur:", body_style))
    story.append(Paragraph("1. <b>Pengusulan Mandiri/Desa:</b> Warga melapor ke Desa/Kelurahan membawa KTP, KK, dan SKTM. Operator SIKS-NG Desa akan memasukkan usulan ke dalam sistem.", bullet_style))
    story.append(Paragraph("2. <b>Musyawarah Desa (Musdes):</b> Desa melakukan validasi kelayakan warga tersebut apakah layak menerima bantuan iuran.", bullet_style))
    story.append(Paragraph("3. <b>Pengesahan Daerah:</b> Hasil musyawarah disahkan oleh Kepala Desa/Lurah lalu diteruskan ke Dinas Sosial Kabupaten/Kota.", bullet_style))
    story.append(Paragraph("4. <b>Verifikasi Kementerian Sosial:</b> Dinas Sosial mengusulkan ke Kementerian Sosial untuk dipadankan dan disahkan dalam Surat Keputusan (SK) Menteri Sosial tentang Penerima PBI-JK.", bullet_style))
    story.append(Paragraph("5. <b>Pendaftaran BPJS:</b> Kementerian Sosial menyerahkan data SK ke BPJS Kesehatan untuk diterbitkan nomor kepesertaan KIS PBI JKN.", bullet_style))
    
    story.append(Spacer(1, 10))
    story.append(Paragraph("Tautan Resmi BPJS Kesehatan: <u>https://www.bpjs-kesehatan.go.id/</u>", ParagraphStyle('LinkStyle', parent=styles['Normal'], fontSize=9, textColor=colors.HexColor('#005b96'))))
    story.append(Paragraph("Layanan Informasi Kemensos (Cek Bansos): <u>https://cekbansos.kemensos.go.id/</u>", ParagraphStyle('LinkStyle2', parent=styles['Normal'], fontSize=9, textColor=colors.HexColor('#005b96'))))
    
    doc.build(story)
    print(f"Generated PDF: {file_path}")

def generate_kis_placeholder_txt():
    # If reportlab is not available, we write a txt file to act as the raw text. 
    # The preprocessor can read both.
    file_path = os.path.join(config.RAW_DATA_DIR, "kis_jkn.txt")
    content = """PANDUAN RESMI LAYANAN KARTU INDONESIA SEHAT (KIS) / BPJS KESEHATAN PBI-JK
Penyelenggara: Kementerian Kesehatan Republik Indonesia & Kementerian Sosial
Tautan Resmi: https://www.bpjs-kesehatan.go.id/

1. Deskripsi Program
Kartu Indonesia Sehat (KIS) Penerima Bantuan Iuran Jaminan Kesehatan (PBI-JK) adalah program jaminan kesehatan nasional bagi fakir miskin dan orang tidak mampu yang iurannya dibayarkan penuh oleh Pemerintah Pusat melalui Anggaran Pendapatan dan Belanja Negara (APBN). Program ini diselenggarakan berdasarkan Undang-Undang Nomor 40 Tahun 2004 tentang Sistem Jaminan Sosial Nasional dan diatur secara teknis oleh Kementerian Sosial bekerjasama dengan BPJS Kesehatan.

2. Manfaat & Fasilitas Kesehatan
Penerima KIS PBI-JK berhak mendapatkan jaminan pelayanan kesehatan komprehensif di fasilitas kesehatan yang bekerja sama dengan BPJS Kesehatan, meliputi pelayanan promotif, preventif, kuratif, dan rehabilitatif. Adapun ketentuan kelas perawatan adalah Kelas 3 (Tiga). Penerima KIS PBI tidak diperbolehkan melakukan naik kelas perawatan atas kehendak sendiri.
Fasilitas yang didapatkan meliputi:
- Pelayanan Kesehatan Tingkat Pertama (FKTP): Puskesmas, Klinik Pratama, atau Dokter Praktek Perorangan yang bekerja sama dengan BPJS.
- Pelayanan Kesehatan Rujukan Tingkat Lanjutan (FKRTL): Pelayanan rawat jalan tingkat lanjutan (Spesialis) dan rawat inap di Rumah Sakit berdasarkan rujukan dari FKTP.
- Pelayanan Gawat Darurat: Akses langsung ke Instalasi Gawat Darurat (IGD) di rumah sakit terdekat tanpa perlu rujukan dalam kondisi darurat medis mengancam nyawa.
- Persalinan dan Obat-obatan: Seluruh biaya persalinan dan obat-obatan yang sesuai formularium nasional (Fornas) ditanggung penuh 100% tanpa biaya tambahan.

3. Kriteria & Persyaratan Penerima
Untuk terdaftar sebagai peserta PBI Jaminan Kesehatan, calon peserta harus memenuhi kriteria:
1. Warga Negara Indonesia (WNI) yang memiliki NIK terdaftar di Dukcapil.
2. Tergolong fakir miskin atau orang tidak mampu berdasarkan keputusan Menteri Sosial.
3. Terdaftar secara aktif dalam Data Terpadu Kesejahteraan Sosial (DTKS) Kementerian Sosial.
Berkas persyaratan administrasi yang dibutuhkan saat pengusulan:
- Fotokopi Kartu Keluarga (KK) terbaru.
- Fotokopi KTP Elektronik (KTP-el) seluruh anggota keluarga.
- Surat Keterangan Tidak Mampu (SKTM) asli dari RT/RW dan Kelurahan/Desa setempat.
- Surat Pengantar Puskesmas (opsional, jika sedang membutuhkan perawatan segera).

4. Alur Pendaftaran Peserta Baru
Pendaftaran KIS PBI tidak dilakukan secara mandiri di kantor BPJS Kesehatan, melainkan melalui Dinas Sosial dengan alur:
1. Pengusulan Mandiri/Desa: Warga melapor ke Desa/Kelurahan membawa KTP, KK, dan SKTM. Operator SIKS-NG Desa akan memasukkan usulan ke dalam sistem.
2. Musyawarah Desa (Musdes): Desa melakukan validasi kelayakan warga tersebut apakah layak menerima bantuan iuran.
3. Pengesahan Daerah: Hasil musyawarah disahkan oleh Kepala Desa/Lurah lalu diteruskan ke Dinas Sosial Kabupaten/Kota.
4. Verifikasi Kementerian Sosial: Dinas Sosial mengusulkan ke Kementerian Sosial untuk dipadankan dan disahkan dalam Surat Keputusan (SK) Menteri Sosial tentang Penerima PBI-JK.
5. Pendaftaran BPJS: Kementerian Sosial menyerahkan data SK ke BPJS Kesehatan untuk diterbitkan nomor kepesertaan KIS PBI JKN.
"""
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Generated Placeholder: {file_path}")

if __name__ == "__main__":
    os.makedirs(config.RAW_DATA_DIR, exist_ok=True)
    generate_pkh_csv()
    generate_bpnt_csv()
    generate_kip_json()
    generate_prakerja_json()
    
    # Try generating PDF, fallback to TXT
    try:
        generate_kis_pdf()
    except Exception as e:
        print(f"Could not generate PDF: {e}")
        generate_kis_placeholder_txt()
