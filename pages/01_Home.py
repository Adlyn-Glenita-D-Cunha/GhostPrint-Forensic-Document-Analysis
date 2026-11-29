import streamlit as st


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="GhostPrint | Forensic Document Analysis",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# GLOBAL DARK NAVY / CYAN GLOW THEME
# ============================================================

st.html(
    """
    <style>

    /* ========================================================
       GLOBAL APPLICATION
    ======================================================== */

    .stApp {
        background:
            radial-gradient(
                circle at 82% 8%,
                rgba(0, 153, 255, 0.14),
                transparent 30%
            ),
            radial-gradient(
                circle at 8% 45%,
                rgba(0, 100, 200, 0.10),
                transparent 35%
            ),
            radial-gradient(
                circle at 55% 100%,
                rgba(0, 70, 160, 0.07),
                transparent 38%
            ),
            #06111f !important;

        color: #f4f8ff !important;
    }


    .main {
        background: transparent !important;
    }


    .block-container {
        max-width: 1450px !important;
        padding-top: 2rem !important;
        padding-bottom: 4rem !important;
    }


    /* ========================================================
       GLOBAL TEXT
    ======================================================== */

    p {
        color: #b8cadd !important;
        font-size: 1rem !important;
        line-height: 1.75 !important;
    }


    h1,
    h2,
    h3,
    h4,
    h5,
    h6 {
        color: #f5f9ff !important;

        text-shadow:
            0 0 18px rgba(50, 180, 255, 0.05);
    }


    h1 {
        font-size: 3.2rem !important;
    }


    h2 {
        font-size: 2rem !important;
    }


    h3 {
        font-size: 1.35rem !important;
    }


    /* ========================================================
       SIDEBAR
       Navigation is supplied by app.py only.
    ======================================================== */

    section[data-testid="stSidebar"] {
        background:
            linear-gradient(
                180deg,
                #071525 0%,
                #081827 48%,
                #06111f 100%
            ) !important;

        border-right:
            1px solid rgba(42, 176, 255, 0.32) !important;

        box-shadow:
            8px 0 35px rgba(0, 90, 180, 0.06);
    }


    section[data-testid="stSidebar"] * {
        color: #dbeeff !important;
    }


    section[data-testid="stSidebar"] hr {
        border-color:
            rgba(50, 180, 255, 0.22) !important;
    }


    section[data-testid="stSidebar"] h2 {
        color: #f5fbff !important;

        text-shadow:
            0 0 20px rgba(40, 190, 255, 0.18);
    }


    section[data-testid="stSidebar"] .stCaption {
        color: #91a9be !important;
        font-size: 0.9rem !important;
    }


    /* ========================================================
       SINGLE SIDEBAR NAVIGATION
    ======================================================== */

    [data-testid="stSidebarNav"] {
        padding-top: 0.4rem;
    }


    [data-testid="stSidebarNav"] span {
        font-size: 0.95rem !important;
        font-weight: 600 !important;
    }


    [data-testid="stSidebarNav"] a {
        border-radius: 9px !important;

        transition:
            background 0.2s ease,
            color 0.2s ease,
            box-shadow 0.2s ease !important;
    }


    [data-testid="stSidebarNav"] a:hover {
        background:
            rgba(25, 150, 220, 0.15) !important;

        color: #38c8ff !important;

        box-shadow:
            0 0 18px rgba(0, 160, 255, 0.08);
    }


    /* ========================================================
       DARK BORDERED CARDS
    ======================================================== */

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background:
            linear-gradient(
                145deg,
                rgba(8, 34, 57, 0.98),
                rgba(5, 21, 37, 0.99)
            ) !important;

        border:
            1px solid rgba(54, 190, 250, 0.40) !important;

        border-radius: 20px !important;

        box-shadow:
            0 0 24px rgba(0, 130, 255, 0.055),
            inset 0 1px 0 rgba(255, 255, 255, 0.025);

        transition:
            transform 0.22s ease,
            border-color 0.22s ease,
            box-shadow 0.22s ease !important;
    }


    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        transform: translateY(-3px) !important;

        border-color:
            rgba(60, 205, 255, 0.85) !important;

        box-shadow:
            0 0 35px rgba(0, 155, 255, 0.15),
            0 14px 38px rgba(0, 80, 160, 0.12) !important;
    }


    /* ========================================================
       CENTER CONTENT INSIDE CARDS
    ======================================================== */

    div[data-testid="stVerticalBlockBorderWrapper"]
    div[data-testid="stVerticalBlock"] {
        text-align: center !important;
    }


    div[data-testid="stVerticalBlockBorderWrapper"] p {
        text-align: center !important;
    }


    div[data-testid="stVerticalBlockBorderWrapper"]
    .stCaption {
        text-align: center !important;
    }


    /* ========================================================
       HERO
    ======================================================== */

    .hero-title {
        font-size: 4.4rem !important;
        line-height: 1 !important;
        font-weight: 900 !important;
        color: #f7fbff !important;

        margin-top: 0.2rem;
        margin-bottom: 0.8rem;

        text-shadow:
            0 0 30px rgba(40, 190, 255, 0.12);
    }


    .hero-accent {
        color: #32c5ff !important;

        text-shadow:
            0 0 25px rgba(30, 195, 255, 0.42);
    }


    .hero-subtitle {
        color: #d9edff !important;

        font-size: 1.25rem !important;
        font-weight: 700 !important;
        line-height: 1.5 !important;

        margin-bottom: 1rem;
    }


    .hero-description {
        color: #aec1d4 !important;

        font-size: 1.05rem !important;
        line-height: 1.8 !important;
    }


    /* ========================================================
       SECTION LABEL
    ======================================================== */

    .section-label {
        color: #38c8ff !important;

        font-size: 0.78rem !important;
        font-weight: 900 !important;

        letter-spacing: 0.20em !important;
        text-transform: uppercase;

        margin-top: 2.8rem;
        margin-bottom: 0.55rem;

        text-shadow:
            0 0 15px rgba(40, 190, 255, 0.25);
    }


    .section-description {
        color: #a9bdd0 !important;

        font-size: 1rem !important;
        line-height: 1.75 !important;

        margin-bottom: 1.3rem;
    }


    /* ========================================================
       LARGE DOCUMENT VISUAL
    ======================================================== */

    .document-icon {
        font-size: 6.8rem !important;

        line-height: 1 !important;

        text-align: center !important;

        margin-top: 0.3rem;
        margin-bottom: 0.6rem;

        filter:
            drop-shadow(
                0 0 25px rgba(145, 220, 255, 0.35)
            );
    }


    .document-label {
        color: #38c8ff !important;

        font-size: 0.82rem !important;
        font-weight: 900 !important;

        letter-spacing: 0.14em !important;

        text-align: center !important;

        text-shadow:
            0 0 14px rgba(40, 190, 255, 0.25);
    }


    .document-description {
        color: #a8bbce !important;

        font-size: 0.95rem !important;
        line-height: 1.65 !important;

        text-align: center !important;

        margin-top: 0.6rem;
    }


    /* ========================================================
       METRIC CARDS
    ======================================================== */

    div[data-testid="stMetric"] {
        background:
            linear-gradient(
                145deg,
                #0b2943,
                #091d31
            ) !important;

        border:
            1px solid rgba(40, 181, 240, 0.36) !important;

        border-radius: 18px !important;

        padding: 1.35rem !important;

        min-height: 150px !important;

        box-shadow:
            0 0 20px rgba(0, 130, 255, 0.045);

        transition:
            transform 0.22s ease,
            border-color 0.22s ease,
            box-shadow 0.22s ease !important;
    }


    div[data-testid="stMetric"]:hover {
        transform: translateY(-4px) !important;

        border-color:
            rgba(55, 205, 255, 0.82) !important;

        box-shadow:
            0 0 30px rgba(0, 155, 255, 0.14),
            0 12px 30px rgba(0, 100, 200, 0.10) !important;
    }


    div[data-testid="stMetricLabel"] {
        color: #8fb0c8 !important;

        font-size: 0.78rem !important;
        font-weight: 800 !important;

        text-align: center !important;
    }


    div[data-testid="stMetricValue"] {
        color: #f4f9ff !important;

        font-size: 2.05rem !important;
        font-weight: 900 !important;

        text-shadow:
            0 0 16px rgba(50, 190, 255, 0.08);

        text-align: center !important;
    }


    /* ========================================================
       METRIC OVALS
       
       THIS IS THE ONLY PART CHANGED FROM YOUR VERSION.
       
       The white Streamlit oval is replaced with:
       - same dark-blue background
       - cyan border
       - readable light text
    ======================================================== */

    div[data-testid="stMetricDelta"] {

        background:
            #0b2943 !important;

        border:
            1px solid rgba(55, 200, 255, 0.55) !important;

        border-radius:
            999px !important;

        padding:
            0.32rem 0.75rem !important;

        margin:
            0.50rem auto 0 auto !important;

        width:
            fit-content !important;

        min-height:
            0 !important;

        display:
            flex !important;

        align-items:
            center !important;

        justify-content:
            center !important;

        color:
            #d9f4ff !important;

        font-size:
            0.95rem !important;

        font-weight:
            700 !important;

        line-height:
            1.3 !important;
    }


    /* Force the actual text INSIDE the oval */

    div[data-testid="stMetricDelta"] * {

        background:
            transparent !important;

        color:
            #d9f4ff !important;

        font-size:
            0.95rem !important;

        font-weight:
            700 !important;
    }


    /* Remove Streamlit's default delta arrow */

    div[data-testid="stMetricDelta"] svg {
        display: none !important;
    }


    /* ========================================================
       SMALL TEXT
    ======================================================== */

    .stCaption {
        color: #91a9be !important;

        font-size: 0.90rem !important;
    }


    /* ========================================================
       WORKFLOW
    ======================================================== */

    .workflow-number {
        color: #38c8ff !important;

        font-size: 1.55rem !important;
        font-weight: 900 !important;

        text-shadow:
            0 0 18px rgba(40, 190, 255, 0.30);
    }


    .workflow-title {
        color: #f3f8ff !important;

        font-size: 1.05rem !important;
        font-weight: 800 !important;

        margin-top: 0.25rem;
    }


    .workflow-description {
        color: #a8bbce !important;

        font-size: 0.94rem !important;
        line-height: 1.65 !important;

        margin-top: 0.35rem;
    }


    /* ========================================================
       MODEL CARD TEXT
    ======================================================== */

    .model-tag {
        color: #38c8ff !important;

        font-size: 0.78rem !important;
        font-weight: 900 !important;

        letter-spacing: 0.15em !important;
    }


    .model-description {
        color: #aec1d4 !important;

        font-size: 0.98rem !important;
        line-height: 1.75 !important;
    }


    .model-objective {
        color: #d9f4ff !important;

        font-size: 0.95rem !important;
        font-weight: 700 !important;

        background:
            rgba(20, 120, 170, 0.14);

        border:
            1px solid rgba(50, 190, 240, 0.30);

        border-radius: 10px;

        padding: 0.65rem 0.8rem;

        margin-top: 0.8rem;
    }


    /* ========================================================
       FORENSIC NOTE
    ======================================================== */

    .forensic-note {
        background:
            linear-gradient(
                135deg,
                rgba(50, 80, 20, 0.20),
                rgba(20, 40, 15, 0.30)
            );

        border:
            1px solid rgba(255, 190, 70, 0.45);

        border-radius: 15px;

        padding: 1.2rem 1.4rem;

        color: #e9f2fa !important;

        font-size: 0.98rem;

        line-height: 1.75;

        text-align: center;

        box-shadow:
            0 0 25px rgba(255, 170, 50, 0.04);
    }


    /* ========================================================
       CTA
    ======================================================== */

    .cta-title {
        color: #f4f9ff !important;

        font-size: 1.35rem !important;
        font-weight: 800 !important;
    }


    .cta-description {
        color: #aec1d4 !important;

        font-size: 1rem !important;
        line-height: 1.7 !important;
    }


    /* ========================================================
       BUTTON
    ======================================================== */

    .stButton > button {
        background:
            linear-gradient(
                135deg,
                #0b6ea8,
                #087fc4
            ) !important;

        color: #ffffff !important;

        border:
            1px solid rgba(65, 205, 255, 0.70) !important;

        border-radius: 11px !important;

        font-size: 0.95rem !important;
        font-weight: 800 !important;

        min-height: 46px !important;

        transition:
            transform 0.2s ease,
            box-shadow 0.2s ease,
            background 0.2s ease !important;
    }


    .stButton > button:hover {
        background:
            linear-gradient(
                135deg,
                #0d8ed0,
                #0aa4ee
            ) !important;

        transform: translateY(-2px) !important;

        box-shadow:
            0 0 28px rgba(0, 175, 255, 0.28),
            0 10px 28px rgba(0, 150, 255, 0.18) !important;
    }


    /* ========================================================
       DIVIDERS
    ======================================================== */

    hr {
        border-color:
            rgba(69, 145, 184, 0.22) !important;
    }


    /* ========================================================
       REMOVE STREAMLIT WHITE ALERT SURFACES
    ======================================================== */

    div[data-testid="stAlert"] {
        background: transparent !important;

        border: none !important;

        box-shadow: none !important;
    }


    </style>
    """
)


# ============================================================
# SIDEBAR BRANDING
#
# Navigation comes ONLY from app.py.
# ============================================================

with st.sidebar:

    st.markdown("## GhostPrint")

    st.caption("Forensic Document Analysis")

    st.divider()

    st.caption("PHASE 4")

    st.caption("Deployment & Demonstration")


# ============================================================
# HERO SECTION
# ============================================================

hero_left, hero_right = st.columns(
    [1.5, 0.85],
    gap="large"
)


# ============================================================
# HERO LEFT
# ============================================================

with hero_left:

    with st.container(border=True):

        st.caption(
            "AI-ASSISTED DOCUMENT FORENSICS"
        )

        st.markdown(
            """
            <div class="hero-title">
                Ghost<span class="hero-accent">Print</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="hero-subtitle">
                Structure-Aware VAE-Based Forensic Document Analysis
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="hero-description">
                GhostPrint investigates whether reconstruction-based
                deep learning can provide useful forensic signals for
                detecting subtle digital document manipulation.
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write("")

        st.markdown(
            """
            <div style="
                background: rgba(15, 85, 125, 0.28);
                border: 1px solid rgba(55, 190, 245, 0.42);
                border-radius: 10px;
                padding: 0.75rem 1rem;
                color: #d9f4ff;
                font-size: 0.95rem;
                font-weight: 700;
                text-align: center;
                box-shadow: 0 0 18px rgba(0, 150, 255, 0.06);
            ">
                Phase 4 · Deployment & Demonstration
            </div>
            """,
            unsafe_allow_html=True,
        )


# ============================================================
# HERO RIGHT
# ============================================================

with hero_right:

    with st.container(border=True):

        st.markdown(
            """
            <div class="document-icon">
                📄
            </div>

            <div class="document-label">
                DOCUMENT FORENSICS
            </div>

            <div class="document-description">
                Reconstruction-based analysis of subtle
                document manipulation.
            </div>
            """,
            unsafe_allow_html=True,
        )


# ============================================================
# PROJECT SNAPSHOT
# ============================================================

st.markdown(
    '<div class="section-label">PROJECT SNAPSHOT</div>',
    unsafe_allow_html=True,
)

st.header(
    "What GhostPrint investigates"
)

st.markdown(
    """
    <div class="section-description">
        Reconstruction behaviour is used as a forensic signal rather
        than treating model output as definitive proof of manipulation.
    </div>
    """,
    unsafe_allow_html=True,
)


c1, c2, c3, c4 = st.columns(
    4,
    gap="medium"
)


with c1:

    st.metric(
        label="MODEL FAMILY",
        value="VAE",
        delta="Reconstruction based",
    )


with c2:

    st.metric(
        label="LATENT DIMENSION",
        value="128",
        delta="Compact representation",
    )


with c3:

    st.metric(
        label="INPUT RESOLUTION",
        value="256²",
        delta="Document image",
    )


with c4:

    st.metric(
        label="TRAINABLE PARAMETERS",
        value="18.19M",
        delta="Shared backbone",
    )


# ============================================================
# MODEL STRATEGIES
# ============================================================

st.markdown(
    '<div class="section-label">FROM BASELINE TO PROPOSED MODEL</div>',
    unsafe_allow_html=True,
)

st.header(
    "Two reconstruction strategies"
)

st.markdown(
    """
    <div class="section-description">
        GhostPrint extends the baseline VAE objective with
        structure- and edge-aware reconstruction signals.
    </div>
    """,
    unsafe_allow_html=True,
)


model1, model2 = st.columns(
    2,
    gap="large"
)


# ============================================================
# VANILLA VAE
# ============================================================

with model1:

    with st.container(border=True):

        st.markdown(
            '<div class="model-tag">01 · BASELINE</div>',
            unsafe_allow_html=True,
        )

        st.subheader(
            "Vanilla VAE"
        )

        st.caption(
            "Standard variational autoencoder"
        )

        st.markdown(
            """
            <div class="model-description">
                Learns to encode document images into a compact
                latent representation and reconstruct them using
                pixel-level reconstruction together with KL
                regularisation.
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="model-objective">
                PIXEL + KL
            </div>
            """,
            unsafe_allow_html=True,
        )


# ============================================================
# GHOSTPRINT VAE
# ============================================================

with model2:

    with st.container(border=True):

        st.markdown(
            '<div class="model-tag">02 · PROPOSED</div>',
            unsafe_allow_html=True,
        )

        st.subheader(
            "GhostPrint-VAE"
        )

        st.caption(
            "Structure-aware variational autoencoder"
        )

        st.markdown(
            """
            <div class="model-description">
                Extends the VAE reconstruction objective by combining
                pixel loss with structural similarity and edge-aware
                reconstruction signals.
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="model-objective">
                PIXEL + STRUCTURE + EDGE + KL
            </div>
            """,
            unsafe_allow_html=True,
        )


# ============================================================
# FORENSIC WORKFLOW
# ============================================================

st.markdown(
    '<div class="section-label">FORENSIC ANALYSIS WORKFLOW</div>',
    unsafe_allow_html=True,
)

st.header(
    "From document to forensic signal"
)

st.markdown(
    """
    <div class="section-description">
        The live analysis page applies the trained models to an
        uploaded document image.
    </div>
    """,
    unsafe_allow_html=True,
)


workflow = [
    (
        "01",
        "Upload",
        "Select a document image for analysis.",
    ),
    (
        "02",
        "Preprocess",
        "Resize and normalise the image to 256 × 256.",
    ),
    (
        "03",
        "Reconstruct",
        "Run the Vanilla VAE and GhostPrint-VAE.",
    ),
    (
        "04",
        "Residual",
        "Compare the input with the reconstruction.",
    ),
    (
        "05",
        "Forensic Signal",
        "Generate an AI-assisted forensic indication.",
    ),
]


workflow_cols = st.columns(
    5,
    gap="small"
)


for col, (number, title, description) in zip(
    workflow_cols,
    workflow,
):

    with col:

        with st.container(border=True):

            st.markdown(
                f"""
                <div class="workflow-number">
                    {number}
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown(
                f"""
                <div class="workflow-title">
                    {title}
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown(
                f"""
                <div class="workflow-description">
                    {description}
                </div>
                """,
                unsafe_allow_html=True,
            )


# ============================================================
# PHASE 3 RESULTS
# ============================================================

st.markdown(
    '<div class="section-label">PHASE 3 EVALUATION</div>',
    unsafe_allow_html=True,
)

st.header(
    "What the experiments showed"
)

st.markdown(
    """
    <div class="section-description">
        Selected results from the completed implementation and
        forensic evaluation.
    </div>
    """,
    unsafe_allow_html=True,
)


r1, r2, r3 = st.columns(
    3,
    gap="medium"
)


with r1:

    st.metric(
        label="GHOSTPRINT RECALL",
        value="0.8597",
        delta="Higher than Vanilla VAE",
    )


with r2:

    st.metric(
        label="GHOSTPRINT F1",
        value="0.6311",
        delta="Detection balance",
    )


with r3:

    st.metric(
        label="MEAN DICE",
        value="0.0338",
        delta="Localization remains limited",
        delta_color="off",
    )


# ============================================================
# FORENSIC INTERPRETATION
# ============================================================

st.markdown(
    '<div class="section-label">FORENSIC INTERPRETATION</div>',
    unsafe_allow_html=True,
)


with st.container(border=True):

    st.subheader(
        "Important forensic interpretation"
    )

    st.markdown(
        "GhostPrint showed a substantial improvement in recall "
        "and F1-score at the evaluated threshold. However, the "
        "test ROC-AUC remained close to 0.5, and absolute "
        "localization scores remained low."
    )

    st.markdown(
        "Therefore, the system should be presented as an "
        "**AI-assisted forensic indication**, not as definitive "
        "proof that a document has been forged."
    )


# ============================================================
# LIVE DEMONSTRATION
# ============================================================

st.markdown(
    '<div class="section-label">LIVE DEMONSTRATION</div>',
    unsafe_allow_html=True,
)


with st.container(border=True):

    cta_left, cta_right = st.columns(
        [3, 1],
        gap="large",
    )


    with cta_left:

        st.markdown(
            """
            <div class="cta-title">
                Ready to inspect a document?
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="cta-description">
                Upload an image on the Forensic Analysis page to run
                both reconstruction models side by side and inspect
                their reconstruction behaviour and residual signals.
            </div>
            """,
            unsafe_allow_html=True,
        )


    with cta_right:

        st.write("")

        if st.button(
            "Open Forensic Analysis",
            use_container_width=True,
        ):

            st.switch_page(
                "pages/02_Forensic_Analysis.py"
            )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#7892aa;
        font-size:0.88rem;
        padding:0.8rem;
    ">
        GhostPrint · Phase 4 Deployment · AI-Assisted Forensic Analysis
    </div>
    """,
    unsafe_allow_html=True,
)