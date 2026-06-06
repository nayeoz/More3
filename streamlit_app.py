# Tampilan nama website
if 'page' not in st.session_state:
st.session_state.page = 'home'
st.set_page_config(
page_title="O-Kimiaku",
page_icon=" ",
layout="wide",
initial_sidebar_state="expanded",
)
# tampilan beranda
def show_home():
st.title("Selamat Datang di O-KimiaKu ")
col1, col2 = st.columns([1, 3])
with col1:
st.image("logo_O-KimiaKu.jpg", width=120) # logo di kiri
with col2:
st.markdown("""
<p style='font-size:18px; margin-top:0;'>Aplikasi pembelajaran
interaktif kimia yang memberikan informasi penting tentang senyawa kimia.</p>
""", unsafe_allow_html=True)
st.markdown("""
**O-KimiaKu** adalah aplikasi pembelajaran interaktif kimia yang
memberikan informasi penting tentang senyawa kimia, seperti:
- Tatanama Senyawa
- Titik Didih dan Titik Leleh
- Deskripsi Singkat
- Kepolaran
- Rumus Kimia
Klik gambar senyawa untuk mengetahui detailnya lebih lanjut!
""")
