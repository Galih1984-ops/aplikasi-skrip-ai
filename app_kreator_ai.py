import streamlit as st
from google import genai

st.set_page_config(page_title="AI Skrip Konten Viral", page_icon="🎬")

# --- MENGAMBIL KUNCI RAHASIA DARI BRANKAS SERVER (SECRETS) ---
API_KEY_AMAN = st.secrets["GEMINI_API_KEY"]
KODE_VIP_RAHASIA = st.secrets["KODE_VIP"]
BATAS_GRATIS = 2

if "jumlah_pakai" not in st.session_state:
    st.session_state.jumlah_pakai = 0

# --- LINK WHATSAPP ADMIN (082116631526) ---
LINK_WA_ADMIN = "https://wa.me"

# --- MENU SAMPING (SIDEBAR) UNTUK LOGIN VIP ---
with st.sidebar:
    st.header("🔑 Akses Member VIP")
    input_kode = st.text_input("Masukkan Kode VIP:", type="password")
    status_vip = (input_kode == KODE_VIP_RAHASIA)
    
    if status_vip:
        st.success("Status: MEMBER VIP (Tanpa Batas)")
    else:
        sisa = max(0, BATAS_GRATIS - st.session_state.jumlah_pakai)
        st.info(f"Status: Akun Gratis (Sisa kuota: {sisa}x)")
        st.write("Ingin akses tanpa batas? Klik tombol di bawah untuk membeli Kode VIP:")
        st.link_button("💬 Beli Kode VIP via WhatsApp", LINK_WA_ADMIN)

# --- HALAMAN UTAMA APLIKASI ---
st.title("🎬 AI Generator Skrip Konten & Affiliate")
st.write("Buat ide video, hook menarik, dan caption jualan dalam hitungan detik!")

client = genai.Client(api_key=API_KEY_AMAN)

produk_atau_topik = st.text_input("Nama Produk / Topik Video:", placeholder="Contoh: Baju tidur adem harga 100 ribuan")
target_penonton = st.selectbox("Target Penonton:", ["Anak Muda / Gen Z", "Ibu Rumah Tangga", "Pekerja / Profesional", "Umum"])
gaya_bahasa = st.selectbox("Gaya Bahasa:", ["Santai & Akrab", "Persuasif / Jualan Keras", "Edukasi & Informatif", "Lucu / Menghibur"])

if st.button("Buat Skrip Video Sekarang"):
    if not status_vip and st.session_state.jumlah_pakai >= BATAS_GRATIS:
        st.error("🔒 Kuota coba gratis Anda (2x) sudah habis! Silakan beli Kode VIP lewat tombol WhatsApp di bawah atau di menu sebelah kiri.")
        st.link_button("💬 Beli Kode VIP via WhatsApp (0821-1663-1526)", LINK_WA_ADMIN)
    elif not produk_atau_topik.strip():
        st.warning("Isi dulu nama produk atau topik videonya!")
    else:
        with st.spinner("Sedang meracik skrip viral..."):
            prompt_khusus = f"""
            Kamu adalah ahli strategi konten TikTok dan Instagram Reels.
            Buatkan paket konten lengkap untuk:
            - Produk/Topik: {produk_atau_topik}
            - Target Penonton: {target_penonton}
            - Gaya Bahasa: {gaya_bahasa}

            Berikan hasil dengan format rapi:
            1. 3 Pilihan Hook (3 detik pertama yang bikin orang berhenti scroll)
            2. Naskah Video Lengkap (Durasi 30-45 detik beserta arahan visual/adegan)
            3. Caption Menarik + Call to Action (Ajakan klik keranjang/komen)
            4. 5 Tagar (Hashtag) yang relevan
            """
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt_khusus,
            )
            st.session_state.jumlah_pakai += 1
            st.success("Skrip berhasil dibuat!")
            st.markdown(response.text)
