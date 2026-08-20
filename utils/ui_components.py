import streamlit as st
import plotly.graph_objects as go


def inject_custom_css():
    """
    Menyuntikkan CSS kustom agar Streamlit tampak modern dan premium (Light/Green Theme).
    """
    st.markdown(
        """
        <style>
        /* ====== Import Google Font ====== */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

        /* ====== Global Styles ====== */
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif !important;
            color: #1F2937 !important;
        }

        /* ====== Sidebar Styling ====== */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #F8FAFC 0%, #F1F5F9 50%, #F8FAFC 100%);
            border-right: 1px solid rgba(16, 185, 129, 0.2);
        }

        section[data-testid="stSidebar"] .stMarkdown h1,
        section[data-testid="stSidebar"] .stMarkdown h2,
        section[data-testid="stSidebar"] .stMarkdown h3 {
            color: #064E3B !important;
        }
        
        section[data-testid="stSidebar"] * {
            color: #1F2937 !important;
        }

        /* ====== Main Content Area ====== */
        .main .block-container {
            padding-top: 2rem;
            max-width: 1200px;
        }

        /* ====== Card Container ====== */
        .glass-card {
            background: rgba(255, 255, 255, 0.8);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(16, 185, 129, 0.2);
            border-radius: 16px;
            padding: 1.5rem 2rem;
            margin-bottom: 1.5rem;
            box-shadow: 0 8px 32px rgba(16, 185, 129, 0.08);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .glass-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 12px 40px rgba(16, 185, 129, 0.15);
        }

        /* ====== Hero Section ====== */
        .hero-section {
            background: linear-gradient(135deg, #FFFFFF 0%, #F0FDF4 50%, #DCFCE7 100%);
            border-radius: 20px;
            padding: 3rem 2.5rem;
            margin-bottom: 2rem;
            border: 1px solid rgba(16, 185, 129, 0.3);
            box-shadow: 0 20px 60px rgba(16, 185, 129, 0.1);
            text-align: center;
        }
        .hero-section h1 {
            font-size: 2.8rem;
            font-weight: 800;
            background: linear-gradient(135deg, #064E3B 0%, #059669 50%, #10B981 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 0.5rem;
            letter-spacing: -0.02em;
        }
        .hero-section p {
            font-size: 1.15rem;
            color: #4B5563;
            line-height: 1.7;
            max-width: 700px;
            margin: 0 auto;
        }

        /* ====== Metric Card ====== */
        .metric-card {
            background: linear-gradient(135deg, rgba(16, 185, 129, 0.05) 0%, rgba(5, 150, 105, 0.02) 100%);
            border: 1px solid rgba(16, 185, 129, 0.2);
            border-radius: 14px;
            padding: 1.2rem 1.5rem;
            text-align: center;
            transition: all 0.3s ease;
        }
        .metric-card:hover {
            border-color: rgba(16, 185, 129, 0.5);
            box-shadow: 0 4px 20px rgba(16, 185, 129, 0.1);
        }
        .metric-card .metric-value {
            font-size: 2rem;
            font-weight: 700;
            color: #059669;
        }
        .metric-card .metric-label {
            font-size: 0.85rem;
            color: #64748B;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-top: 0.3rem;
        }

        /* ====== Result Badge ====== */
        .result-badge {
            display: inline-block;
            background: linear-gradient(135deg, #10B981 0%, #34D399 100%);
            color: white;
            padding: 0.5rem 1.5rem;
            border-radius: 50px;
            font-weight: 600;
            font-size: 1.1rem;
            letter-spacing: 0.02em;
            box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
        }

        /* ====== Summary Box ====== */
        .summary-box {
            background: linear-gradient(135deg, rgba(16, 185, 129, 0.05) 0%, rgba(5, 150, 105, 0.02) 100%);
            border: 1px solid rgba(16, 185, 129, 0.3);
            border-radius: 14px;
            padding: 1.5rem 2rem;
            margin-top: 1.5rem;
        }
        .summary-box h3 {
            color: #059669 !important;
            margin-bottom: 0.8rem;
        }

        /* ====== Warning Box ====== */
        .warning-box {
            background: linear-gradient(135deg, rgba(245, 158, 11, 0.05) 0%, rgba(217, 119, 6, 0.02) 100%);
            border: 1px solid rgba(245, 158, 11, 0.3);
            border-radius: 14px;
            padding: 1.5rem 2rem;
            margin-top: 1.5rem;
        }
        .warning-box h3 {
            color: #D97706 !important;
            margin-bottom: 0.8rem;
        }

        /* ====== Feature Card ====== */
        .feature-card {
            background: rgba(255, 255, 255, 0.7);
            border: 1px solid rgba(16, 185, 129, 0.2);
            border-radius: 14px;
            padding: 1.5rem;
            text-align: center;
            transition: all 0.3s ease;
            height: 100%;
        }
        .feature-card:hover {
            border-color: rgba(16, 185, 129, 0.5);
            transform: translateY(-4px);
            box-shadow: 0 8px 30px rgba(16, 185, 129, 0.1);
        }
        .feature-card .feature-icon {
            font-size: 2.5rem;
            margin-bottom: 0.8rem;
        }
        .feature-card h3 {
            color: #064E3B !important;
            font-size: 1.1rem;
            margin-bottom: 0.5rem;
        }
        .feature-card p {
            color: #4B5563;
            font-size: 0.9rem;
            line-height: 1.5;
        }

        /* ====== Upload Area ====== */
        section[data-testid="stFileUploader"] {
            border: 2px dashed rgba(16, 185, 129, 0.4) !important;
            border-radius: 16px !important;
            padding: 1rem !important;
            background-color: rgba(16, 185, 129, 0.02) !important;
        }

        /* ====== Camera Area ====== */
        .stCameraInput > div {
            border-radius: 16px !important;
            overflow: hidden;
            border: 2px solid rgba(16, 185, 129, 0.2);
        }

        /* ====== Buttons ====== */
        .stButton > button {
            background: linear-gradient(135deg, #10B981 0%, #059669 100%) !important;
            color: white !important;
            border: none !important;
            border-radius: 12px !important;
            padding: 0.6rem 2rem !important;
            font-weight: 600 !important;
            font-size: 1rem !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(16, 185, 129, 0.2) !important;
        }
        .stButton > button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(16, 185, 129, 0.4) !important;
        }

        /* ====== Divider ====== */
        .custom-divider {
            height: 2px;
            background: linear-gradient(90deg, transparent 0%, rgba(16, 185, 129, 0.3) 50%, transparent 100%);
            margin: 2rem 0;
            border: none;
        }

        /* ====== Image Preview ====== */
        .image-preview {
            border-radius: 16px;
            overflow: hidden;
            border: 2px solid rgba(16, 185, 129, 0.3);
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.05);
        }

        /* ====== Tabs ====== */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
        }
        .stTabs [data-baseweb="tab"] {
            border-radius: 10px;
            padding: 8px 20px;
            background-color: #F8FAFC;
            border: 1px solid rgba(16, 185, 129, 0.2);
        }
        .stTabs [aria-selected="true"] {
            background-color: rgba(16, 185, 129, 0.1) !important;
            border-color: rgba(16, 185, 129, 0.5) !important;
        }

        /* ====== Hide Streamlit Default ====== */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero(title: str, subtitle: str):
    """Menampilkan hero section dengan gradient."""
    st.markdown(
        f"""
        <div class="hero-section">
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_glass_card(content: str):
    """Menampilkan card dengan efek glassmorphism."""
    st.markdown(
        f'<div class="glass-card">{content}</div>',
        unsafe_allow_html=True,
    )


def render_metric_card(value: str, label: str):
    """Menampilkan metric card kecil."""
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_feature_card(icon: str, title: str, description: str):
    """Menampilkan feature card untuk landing page."""
    st.markdown(
        f"""
        <div class="feature-card">
            <div class="feature-icon">{icon}</div>
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_divider():
    """Menampilkan divider gradient."""
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)


def render_result_badge(label: str):
    """Menampilkan badge hasil prediksi."""
    st.markdown(
        f'<span class="result-badge">{label}</span>',
        unsafe_allow_html=True,
    )


def create_probability_chart(probabilities: dict, model_name: str, color: str):
    """
    Membuat grafik horizontal bar chart menggunakan Plotly
    untuk menampilkan probabilitas setiap kelas.
    """
    classes = list(probabilities.keys())
    values = list(probabilities.values())

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            y=classes,
            x=values,
            orientation="h",
            marker=dict(
                color=color,
                line=dict(color="rgba(0,0,0,0)", width=1),
            ),
            text=[f"{v:.1f}%" for v in values],
            textposition="auto",
            textfont=dict(color="#1F2937", size=13, family="Inter"),
        )
    )

    fig.update_layout(
        title=dict(
            text=f"📊 Distribusi Probabilitas — {model_name}",
            font=dict(size=16, color="#064E3B", family="Inter"),
        ),
        xaxis=dict(
            title="Probabilitas (%)",
            range=[0, 100],
            gridcolor="rgba(16, 185, 129, 0.1)",
            color="#64748B",
            tickfont=dict(family="Inter"),
        ),
        yaxis=dict(
            color="#1F2937",
            tickfont=dict(size=13, family="Inter"),
        ),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=50, b=40),
        height=300,
        font=dict(family="Inter"),
    )

    return fig


def render_results(results: dict, summary: str):
    """
    Menampilkan hasil inferensi kedua model secara side-by-side
    beserta grafik dan summary.
    """
    mob = results["mobilenet"]
    res = results["resnet"]

    # ---- Metrik Kecepatan ----
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    st.markdown("### ⚡ Perbandingan Kecepatan Inferensi")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        render_metric_card(f"{mob['inference_time_ms']:.1f} ms", "MobileNetV3 — Waktu")
    with col2:
        render_metric_card(f"{mob['confidence']:.1f}%", "MobileNetV3 — Akurasi")
    with col3:
        render_metric_card(f"{res['inference_time_ms']:.1f} ms", "ResNet50 — Waktu")
    with col4:
        render_metric_card(f"{res['confidence']:.1f}%", "ResNet50 — Akurasi")

    # ---- Hasil Prediksi ----
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    st.markdown("### 🔬 Hasil Klasifikasi")

    col_m, col_r = st.columns(2)

    with col_m:
        st.markdown(
            f"""
            <div class="glass-card" style="text-align:center;">
                <h3 style="color:#059669;">MobileNetV3</h3>
                <span class="result-badge">🏷️ {mob['predicted_class']}</span>
                <p style="margin-top:1rem; color:#4B5563;">
                    Kepercayaan: <strong style="color:#064E3B;">{mob['confidence']:.1f}%</strong>
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_r:
        st.markdown(
            f"""
            <div class="glass-card" style="text-align:center;">
                <h3 style="color:#0284C7;">ResNet50</h3>
                <span class="result-badge" style="background:linear-gradient(135deg, #38BDF8, #0284C7);">
                    🏷️ {res['predicted_class']}
                </span>
                <p style="margin-top:1rem; color:#4B5563;">
                    Kepercayaan: <strong style="color:#0369A1;">{res['confidence']:.1f}%</strong>
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ---- Grafik Probabilitas ----
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    st.markdown("### 📈 Distribusi Probabilitas per Kelas")

    col_chart_m, col_chart_r = st.columns(2)

    with col_chart_m:
        fig_mob = create_probability_chart(
            mob["probabilities"], "MobileNetV3", "rgba(16, 185, 129, 0.8)"
        )
        st.plotly_chart(fig_mob, use_container_width=True)

    with col_chart_r:
        fig_res = create_probability_chart(
            res["probabilities"], "ResNet50", "rgba(14, 165, 233, 0.8)"
        )
        st.plotly_chart(fig_res, use_container_width=True)

    # ---- Summary ----
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

    if mob["predicted_class"] == res["predicted_class"]:
        box_class = "summary-box"
    else:
        box_class = "warning-box"

    st.markdown(
        f"""
        <div class="{box_class}">
            <h3>📝 Kesimpulan Analisis</h3>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(summary)
