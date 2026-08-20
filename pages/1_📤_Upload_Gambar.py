import streamlit as st
from PIL import Image
from utils.ui_components import (
    inject_custom_css,
    render_hero,
    render_divider,
    render_results,
)
from utils.model_loader import run_dual_inference, generate_summary

# ==============================
# Konfigurasi Halaman
# ==============================
st.set_page_config(
    page_title="Upload Gambar — AcneVision",
    page_icon="📤",
    layout="wide",
    initial_sidebar_state="expanded",
)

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
                <strong>📤 Upload Gambar</strong><br>
                Unggah foto jerawat dari perangkat Anda untuk dianalisis.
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
# Konten Utama
# ==============================
render_hero(
    title="📤 Upload Gambar",
    subtitle="Unggah foto jerawat dari galeri perangkat Anda. Sistem akan mengklasifikasikan "
    "jenis jerawat menggunakan MobileNetV3 dan ResNet50.",
)

# ---- Area Upload ----
st.markdown(
    """
    <div class="glass-card">
        <h3 style="color:#C4B5FD;">📁 Pilih Gambar</h3>
        <p style="color:#94A3B8;">Format yang didukung: JPG, JPEG, PNG — Maksimal 200 MB</p>
    </div>
    """,
    unsafe_allow_html=True,
)

uploaded_file = st.file_uploader(
    "Unggah gambar jerawat",
    type=["jpg", "jpeg", "png"],
    label_visibility="collapsed",
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    # Preview gambar
    st.markdown("### 🖼️ Preview Gambar")
    col_img, col_info = st.columns([2, 1])

    with col_img:
        st.image(image, use_container_width=True)

    with col_info:
        st.markdown(
            f"""
            <div class="glass-card">
                <h4 style="color:#C4B5FD;">📋 Info Gambar</h4>
                <p style="color:#CBD5E1;">
                    <strong>Nama:</strong> {uploaded_file.name}<br>
                    <strong>Ukuran:</strong> {uploaded_file.size / 1024:.1f} KB<br>
                    <strong>Dimensi:</strong> {image.size[0]} x {image.size[1]} px<br>
                    <strong>Mode:</strong> {image.mode}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    render_divider()

    # Tombol klasifikasi
    if st.button("🔍 Mulai Klasifikasi", use_container_width=True):
        with st.spinner("⏳ Memproses gambar dengan MobileNetV3 dan ResNet50..."):
            try:
                results = run_dual_inference(image)
                summary = generate_summary(results)
                render_results(results, summary)
            except Exception as e:
                st.error(
                    f"❌ Terjadi kesalahan saat memproses gambar: {str(e)}"
                )
                st.info(
                    "💡 Pastikan file model sudah ditempatkan di folder `models/` "
                    "dengan nama `best_mobilenet.keras` dan `best_resnet.keras`."
                )
else:
    st.markdown(
        """
        <div class="glass-card" style="text-align:center; padding:3rem;">
            <p style="font-size:3rem; margin-bottom:1rem;">📤</p>
            <h3 style="color:#C4B5FD;">Belum Ada Gambar</h3>
            <p style="color:#94A3B8;">
                Silakan unggah gambar jerawat menggunakan tombol di atas
                untuk memulai proses klasifikasi.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
