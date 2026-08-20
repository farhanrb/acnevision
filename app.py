import streamlit as st
from utils.ui_components import inject_custom_css, render_hero, render_feature_card, render_divider

# ==============================
# Konfigurasi Halaman
# ==============================
st.set_page_config(
    page_title="AcneVision — Klasifikasi Jerawat",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inject CSS Modern
inject_custom_css()
st.logo("logo.svg", icon_image="icon.svg")

# ==============================
# Sidebar
# ==============================
with st.sidebar:
    st.markdown("## 🔬 AcneVision")
    st.markdown(
        '<p style="color:#94A3B8; font-size:0.85rem;">'
        "Sistem Klasifikasi Jerawat Berbasis Deep Learning"
        "</p>",
        unsafe_allow_html=True,
    )
    render_divider()
    st.markdown(
        """
        <div style="background:rgba(124,58,237,0.1); border-radius:12px; padding:1rem; border:1px solid rgba(124,58,237,0.2);">
            <p style="color:#C4B5FD; font-size:0.85rem; margin:0;">
                <strong>📌 Navigasi</strong><br>
                Gunakan menu di atas untuk berpindah halaman.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_divider()
    st.markdown(
        '<p style="color:#64748B; font-size:0.75rem; text-align:center;">'
        "© 2026 Farhan — Skripsi Project"
        "</p>",
        unsafe_allow_html=True,
    )

# ==============================
# Hero Section
# ==============================
render_hero(
    title="🔬 AcneVision",
    subtitle=(
        "Sistem klasifikasi jenis jerawat menggunakan dua model Deep Learning — "
        "MobileNetV3 dan ResNet50 — untuk memberikan analisis akurat dan perbandingan "
        "performa secara real-time."
    ),
)

# ==============================
# Fitur Unggulan
# ==============================
st.markdown("### ✨ Fitur Unggulan")
st.markdown("")

col1, col2 = st.columns(2)

with col1:
    render_feature_card(
        icon="📤",
        title="Upload Gambar",
        description="Unggah foto jerawat dari galeri perangkat Anda untuk dianalisis oleh kedua model AI.",
    )

with col2:
    render_feature_card(
        icon="⚡",
        title="Komparasi Model",
        description="Bandingkan kecepatan dan akurasi antara MobileNetV3 dan ResNet50 secara side-by-side.",
    )

render_divider()

# ==============================
# Informasi Model
# ==============================
st.markdown("### 🧠 Tentang Model yang Digunakan")
st.markdown("")

col_m, col_r = st.columns(2)

with col_m:
    st.markdown(
        """
        <div class="glass-card">
            <h3 style="color:#059669;">MobileNetV3</h3>
            <p style="color:#4B5563; line-height:1.7;">
                Arsitektur ringan yang dioptimalkan untuk perangkat mobile.
                MobileNetV3 menggunakan mekanisme <em>squeeze-and-excitation</em>
                dan <em>hard-swish activation</em> untuk menyeimbangkan antara
                kecepatan dan akurasi.
            </p>
            <div class="metric-card" style="margin-top:1rem;">
                <div class="metric-value">⚡</div>
                <div class="metric-label">Cepat & Ringan</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col_r:
    st.markdown(
        """
        <div class="glass-card">
            <h3 style="color:#0284C7;">ResNet50</h3>
            <p style="color:#4B5563; line-height:1.7;">
                Arsitektur deep residual network dengan 50 layer.
                ResNet50 menggunakan <em>skip connections</em> yang memungkinkan
                pelatihan jaringan yang sangat dalam tanpa masalah
                <em>vanishing gradient</em>.
            </p>
            <div class="metric-card" style="margin-top:1rem;">
                <div class="metric-value">🎯</div>
                <div class="metric-label">Akurat & Handal</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

render_divider()

# ==============================
# Kelas Jerawat
# ==============================
st.markdown("### 🏷️ 5 Kelas Jerawat yang Dideteksi")
st.markdown("")

acne_classes = [
    ("⚫", "Blackheads", "Komedo terbuka berwarna gelap akibat oksidasi sebum pada pori-pori kulit."),
    ("🔴", "Cyst", "Jerawat kistik yang besar, berisi nanah, dan terletak jauh di bawah kulit."),
    ("🟠", "Papules", "Benjolan kecil berwarna merah yang terasa nyeri saat disentuh."),
    ("🟡", "Pustules", "Benjolan merah dengan ujung putih/kuning berisi nanah di permukaannya."),
    ("⚪", "Whitehead", "Komedo tertutup yang terbentuk saat pori-pori tersumbat sepenuhnya."),
]

cols = st.columns(5)
for i, (icon, name, desc) in enumerate(acne_classes):
    with cols[i]:
        render_feature_card(icon=icon, title=name, description=desc)

render_divider()

# ==============================
# Cara Penggunaan
# ==============================
st.markdown("### 📖 Cara Menggunakan Aplikasi")
st.markdown("")

st.markdown(
    """
    <div class="glass-card">
        <ol style="color:#1F2937; line-height:2.2; font-size:1rem;">
            <li>Pilih halaman <strong style="color:#059669;">📤 Upload Gambar</strong> dari menu navigasi.</li>
            <li>Masukkan gambar jerawat melalui <em>upload file</em>.</li>
            <li>Klik tombol <strong style="color:#059669;">🔍 Mulai Klasifikasi</strong>
                untuk memulai proses analisis.</li>
            <li>Sistem akan memproses gambar menggunakan <strong>MobileNetV3</strong>
                dan <strong>ResNet50</strong> secara berurutan.</li>
            <li>Lihat hasil klasifikasi, perbandingan kecepatan, grafik distribusi probabilitas,
                dan kesimpulan analisis.</li>
        </ol>
    </div>
    """,
    unsafe_allow_html=True,
)
