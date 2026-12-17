import streamlit as st
import os
import base64

# Konfigurasi Halaman
st.set_page_config(
    page_title="Emil Muhaemil, SE, M.Ak, CRMP | Executive Profile",
    page_icon="💼",
    layout="wide"
)

# Custom CSS untuk tampilan modern & kartu profil
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1E3A8A;
        margin-bottom: 0px;
    }
    .sub-title {
        font-size: 1.15rem;
        color: #4B5563;
        margin-top: 0px;
        margin-bottom: 15px;
    }
    .badge {
        display: inline-block;
        padding: 4px 10px;
        margin: 2px;
        border-radius: 6px;
        background-color: #EFF6FF;
        color: #1D4ED8;
        font-size: 0.85rem;
        font-weight: 500;
        border: 1px solid #BFDBFE;
    }
    .profile-img {
        width: 100%;
        max-width: 250px;
        border-radius: 12px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        display: block;
        margin: auto;
    }
</style>
""", unsafe_allow_html=True)

# Fungsi render foto tanpa library Pillow (Bypass Application Control)
def render_profile_picture():
    if os.path.exists("profile.jpg"):
        with open("profile.jpg", "rb") as img_file:
            b64_encoded = base64.b64encode(img_file.read()).decode("utf-8")
        img_src = f"data:image/jpeg;base64,{b64_encoded}"
    else:
        img_src = "https://via.placeholder.com/300x300.png?text=Foto+Profil"
    
    st.markdown(f'<img src="{img_src}" class="profile-img">', unsafe_allow_html=True)

# --- HEADER SECTION ---
col_foto, col_info = st.columns([1, 3], gap="medium")

with col_foto:
    render_profile_picture()

with col_info:
    st.markdown('<div class="main-title">EMIL MUHAEMIL, SE, M.Ak, CRMP </div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Internal Audit | Risk & Anti-Fraud | Compliance  | Data Analytics (Python)</div>', unsafe_allow_html=True)
    
    st.write("""
    Praktisi Internal Audit dan Manajemen Risiko dengan 15+ tahun pengalaman di sektor jasa keuangan 
    (multifinance, pergadaian), properti/BUMD, dan energi. Berpengalaman dalam Risk-Based Internal Audit, 
    investigasi fraud forensik, evaluasi pengendalian internal, dan kepatuhan regulasi (OJK, BI, PPATK). 
    Mahir memanfaatkan Python untuk audit automation, continuous monitoring, dan deteksi anomali transaksi.
    """)
    
    col_contact1, col_contact2, col_contact3 = st.columns(3)
    with col_contact1:
        st.markdown("📍 **Lokasi:** Jakarta Utara, Indonesia")
    with col_contact2:
        st.markdown("✉️ **Email:** [emil.muhaemil@gmail.com](mailto:emil.muhaemil@gmail.com)")
    with col_contact3:
        st.markdown("🔗 **LinkedIn:** [Profil LinkedIn](https://www.linkedin.com/in/emil-muhaemil-548b5892/)")

st.divider()

# --- TABS SECTION ---
tab_exp, tab_skills, tab_edu, tab_cert = st.tabs([
    "🏢 Pengalaman Kerja", 
    "🛠️ Keahlian & Analytics", 
    "🎓 Pendidikan", 
    "📜 Sertifikasi & Organisasi"
])

# --- TAB 1: PENGALAMAN KERJA ---
with tab_exp:
    st.subheader("Riwayat Profesional")
    
    with st.expander("**PT Maju Aman Sejahtera (Gadai Mas – Serba Mulia Group)** | Des 2023 – Sekarang", expanded=True):
        st.caption("Internal Audit - Quality Assurance Head (Sec.Head) | Jakarta")
        st.markdown("""
        * Merumuskan Audit Plan, mengelola fungsi Audit Internal (Kantor Pusat & Area)
        * Mengawasi jaminan kualitas audit internal pada jaringan **250+ Kantor Cabang Pembantu (KCP)** secara nasional[cite: 5, 6].
        * Mengembangkan skrip otomasi data dengan **Python** untuk *continuous monitoring* dan deteksi anomali transaksi berisiko / fraud[cite: 5, 6].
        """)

    with st.expander("**PT Pulomas Jaya (Jakarta Propertindo / JAKPRO Group)** | Mar 2022 – Sep 2023"):
        st.caption("Internal Audit Manager / Assistant Vice President (AVP) | Jakarta")
        st.markdown("""
        * Memimpin fungsi audit internal korporasi sektor properti dan pengelolaan aset  sesuai standar tata kelola BUMD[cite: 5, 6].
        * Menyusun dan mengeksekusi **Program Kerja Audit Tahunan (PKAT)** berbasis risiko serta membut pelaporan ke pihak terkait[cite: 5, 6].
        * Mengetatkan pengawasan pengendalian internal pada proses pengadaan barang/jasa (*procurement*) dan manajemen proyek[cite: 5, 6].
        """)

    with st.expander("**PT Hasjrat Multifinance (Hasjrat Group)** | Mei 2021 – Mar 2022"):
        st.caption("Head of Internal Audit & Anti-Fraud (Department Head / Manager) | Jakarta")
        st.markdown("""
        * Memimpin audit internal kantor pusat & cabang berbasis ERM serta menganalisis laporan keuangan untuk mendeteksi *red flags*[cite: 5, 6].
        * Melaksanakan audit investigatif atas indikasi fraud, menyusun *Fraud Risk Assessment* (FRA), dan menegakkan 4 pilar strategi anti-fraud[cite: 5, 6].
        * Memastikan seluruh kepatuhan operasional dan pelaporan eksternal selaras dengan regulasi OJK IKNB[cite: 5, 6].
        """)

    with st.expander("**PT HEXA Finance Indonesia (ITOCHU Group)** | Nov 2017 – Mei 2021"):
        st.caption("Internal Audit, Risk Management & Compliance Section Head (Acting Manager) | Jakarta")
        st.markdown("""
        * Mengelola fungsi audit internal, manajemen risiko, investigasi fraud, dan kepatuhan regulasi di bawah standar GCG Jepang[cite: 5, 6].
        * Menyusun Risk Register korporasi, melakukan *gap analysis* regulasi OJK/PPATK, dan mengoordinasikan pembaruan SOP[cite: 5, 6].
        * Memastikan ketepatan waktu pelaporan wajib regulator (profil risiko, GCG, APU-PPT, SIPESAT, laporan bulanan)[cite: 5, 6].
        """)

    with st.expander("**PT CIMB Niaga Auto Finance (CIMB Group)** | Jul 2012 – Nov 2017"):
        st.caption("Risk Quality Control Officer & Internal Audit Officer (DCO) | Jakarta")
        st.markdown("""
        * Melakukan audit kepatuhan risiko operasional & verifikasi kredit di 10 cabang DKI Jakarta & Banten[cite: 5, 6].
        * Menjalankan audit investigasi fraud dan verifikasi *on-the-spot* debitur berisiko tinggi bersama divisi legal/litigasi[cite: 5, 6].
        * Lulusan jalur akselerasi *CNAF Development Program (2012)* spesialisasi Internal Audit & Compliance[cite: 5, 6].
        """)

    with st.expander("**PT Sulhaj Maros** | Jan 2009 – Jul 2012"):
        st.caption("Finance Manager | Sulawesi Selatan")
        st.markdown("""
        * Mengendalikan fungsi akuntansi, arus kas, perpajakan, dan anggaran perusahaan distribusi migas guna menjamin keandalan laporan keuangan[cite: 5, 6].
        """)

# --- TAB 2: KEAHLIAN ---
with tab_skills:
    st.subheader("Kompetensi & Keahlian Inti")
    col_s1, col_s2 = st.columns(2)
    with col_s1:
        st.markdown("#### 🔍 Audit, Risiko & Regulasi")
        skills_audit = [
            "Risk-Based Auditing (RBA)", "Fraud Risk Assessment (FRA)", 
            "Investigative & Forensic Audit", "Anti-Fraud Strategy (4 Pilar)", 
            "Evaluasi Kontrol Internal", "Quality Assurance",
            "Kepatuhan Regulasi OJK & BI", "UU P2SK", "Tata Kelola (GCG/GRC)",
            "Penyusunan SOP & Kebijakan"
        ]
        for skill in skills_audit:
            st.markdown(f'<span class="badge">{skill}</span>', unsafe_allow_html=True)
            
    with col_s2:
        st.markdown("#### 💻 Teknis & Analytics")
        skills_tech = [
            "Python for Audit Automation", "Continuous Monitoring Scripting", 
            "Transaction Anomaly Detection", "Financial Statement Analysis", 
            "Advanced Excel", "Audit Management Systems",
            "Pelaporan APU-PPT & SIPESAT", "Strategic PKAT Planning"
        ]
        for skill in skills_tech:
            st.markdown(f'<span class="badge">{skill}</span>', unsafe_allow_html=True)

# --- TAB 3: PENDIDIKAN ---
with tab_edu:
    st.subheader("Latar Belakang Pendidikan")
    st.markdown("""
    * 🎓 **Universitas Indonesia (UI)**  
      **Magister Akuntansi (S2 / M.Ak)** &bull; *Konsentrasi Audit & Manajemen Risiko*[cite: 5, 6]  
      *IPK: 3.14/4.00 (Lulus 2021)*[cite: 5, 6]  
      *Tesis: Implementasi Strategi Anti-Fraud pada Perusahaan Multifinance*[cite: 2, 4]

    * 🎓 **Universitas Muslim Indonesia (UMI)**  
      **Sarjana Ekonomi (S1 / SE)** &bull; *Konsentrasi Manajemen Keuangan*[cite: 5, 6]  
      *IPK: 3.72/4.00 (Lulus 2009)*[cite: 5, 6]  
      *Skripsi: Analisis Pembiayaan Syariah terhadap Profitabilitas pada Bank Syariah di Makassar*[cite: 2, 4]
    """)

# --- TAB 4: SERTIFIKASI & ORGANISASI ---
with tab_cert:
    col_c1, col_c2 = st.columns(2)
    with col_c1:
        st.markdown("#### 📜 Sertifikasi & Pelatihan")
        st.markdown("""
        * **CRMP** – Certified Risk Management Professional *(BNSP, 2026)*[cite: 5, 6]
        * **CIAPS** – Certified Internal Audit Professional Specialist *(Revolution Mind Indonesia, 2025)*[cite: 5, 6]
        * **CIA Review** – Certified Internal Auditor *(PPA Universitas Indonesia, 2022–2023)*[cite: 5, 6]
        * **Anti-Fraud Awareness Certification** *(LPPI & APPI, 2019)*[cite: 5, 6]
        * **Brevet Pajak A & B** *(IAI Jakarta, 2013)*[cite: 5, 6]
        * **Audit Investigatif** *(CIMB Niaga AF & KPK, 2013)*[cite: 5, 6]
        * **Risk-Based Auditing** *(IIA Indonesia, 2020)*[cite: 5, 6]
        """)
        
    with col_c2:
        st.markdown("#### 🏛️ Asosiasi Profesi")
        st.markdown("""
        * **Institute of Internal Auditors (IIA) Indonesia**  
          *Anggota (Member ID: 3132267)* &bull; 2021 – Sekarang[cite: 5, 6]
        """)

# --- FOOTER ---
st.divider()
st.markdown("<p style='text-align: center; color: #9CA3AF; font-size: 0.85rem;'>© Emil Muhaemil, SE, M.Ak — Professional Profile Website</p>", unsafe_allow_html=True)
