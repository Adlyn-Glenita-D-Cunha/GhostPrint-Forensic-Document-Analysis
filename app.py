import streamlit as st

from ui import load_theme


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="GhostPrint | Forensic Document Analysis",
    page_icon="G",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# GLOBAL THEME
# ============================================================

load_theme()


# ============================================================
# PAGE DEFINITIONS
# ============================================================

home = st.Page(
    "pages/01_Home.py",
    title="Home",
)

forensic = st.Page(
    "pages/02_Forensic_Analysis.py",
    title="Forensic Analysis",
)

analytics = st.Page(
    "pages/03_Analytics_Comparison.py",
    title="Analytics & Comparison",
)


# ============================================================
# HIDE STREAMLIT'S DEFAULT NAVIGATION
# ============================================================

pg = st.navigation(
    [
        home,
        forensic,
        analytics,
    ],
    position="hidden",
)


# ============================================================
# CUSTOM SIDEBAR DESIGN
# ============================================================

st.markdown(
    """
    <style>

    /* ======================================================
       SIDEBAR BACKGROUND
       ====================================================== */

    [data-testid="stSidebar"] {
        background:
            linear-gradient(
                180deg,
                #061525 0%,
                #071b2c 45%,
                #06131f 100%
            );

        border-right: 1px solid rgba(37, 199, 255, 0.35);
    }


    /* Sidebar internal padding */

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem;
        padding-left: 1.2rem;
        padding-right: 1.2rem;
    }


    /* ======================================================
       SIDEBAR TEXT
       ====================================================== */

    [data-testid="stSidebar"] p {
        color: #d9e9f7;
    }


    /* ======================================================
       GHOSTPRINT BRAND
       ====================================================== */

    .gp-brand {
        font-size: 1.75rem;
        font-weight: 800;
        letter-spacing: -0.5px;
        margin-top: 0.2rem;
        margin-bottom: 0.15rem;
        color: #f2f8ff;
    }

    .gp-brand-blue {
        color: #20c9ff;
    }

    .gp-tagline {
        font-size: 0.82rem;
        font-weight: 500;
        color: #8197aa;
        margin-bottom: 1.5rem;
    }


    /* ======================================================
       GLOWING DIVIDER
       ====================================================== */

    .gp-divider {
        height: 1px;
        width: 100%;
        margin: 1rem 0 1.3rem 0;

        background: linear-gradient(
            90deg,
            rgba(32, 201, 255, 0.65),
            rgba(32, 201, 255, 0.15),
            transparent
        );

        box-shadow:
            0 0 8px rgba(32, 201, 255, 0.18);
    }


    /* ======================================================
       SECTION LABEL
       ====================================================== */

    .gp-section {
        font-size: 0.68rem;
        font-weight: 800;
        letter-spacing: 2px;
        color: #20c9ff;
        margin-top: 0.8rem;
        margin-bottom: 0.7rem;
        text-transform: uppercase;
    }


    /* ======================================================
       PAGE LINKS
       ====================================================== */

    [data-testid="stSidebar"] a {
        border-radius: 9px !important;
        padding: 0.65rem 0.8rem !important;

        color: #c9dbea !important;

        font-size: 0.95rem !important;
        font-weight: 600 !important;

        transition:
            background 0.18s ease,
            color 0.18s ease,
            box-shadow 0.18s ease,
            transform 0.18s ease;
    }


    /* Hover */

    [data-testid="stSidebar"] a:hover {
        background: rgba(17, 83, 119, 0.55) !important;

        color: #ffffff !important;

        box-shadow:
            0 0 18px rgba(32, 201, 255, 0.16);

        transform: translateX(3px);
    }


    /* Active page */

    [data-testid="stSidebar"] a[aria-current="page"] {
        background:
            linear-gradient(
                90deg,
                rgba(16, 91, 132, 0.90),
                rgba(9, 48, 72, 0.85)
            ) !important;

        color: #ffffff !important;

        border-left: 3px solid #20c9ff !important;

        box-shadow:
            0 0 20px rgba(32, 201, 255, 0.20);
    }


    /* ======================================================
       PROJECT INFORMATION CARD
       ====================================================== */

    .gp-project {
        margin-top: 1.6rem;
        padding-top: 1.3rem;

        border-top: 1px solid rgba(32, 201, 255, 0.22);
    }

    .gp-project-name {
        font-size: 1.35rem;
        font-weight: 800;
        color: #dff4ff;
        margin-bottom: 0.25rem;
    }

    .gp-project-desc {
        font-size: 0.78rem;
        font-weight: 500;
        color: #7f96aa;
    }


    /* ======================================================
       PHASE INFORMATION
       ====================================================== */

    .gp-phase {
        margin-top: 1.5rem;
        padding-top: 1.25rem;

        border-top: 1px solid rgba(32, 201, 255, 0.18);
    }

    .gp-phase-title {
        font-size: 0.72rem;
        font-weight: 800;
        letter-spacing: 1.5px;
        color: #7890a5;
        margin-bottom: 0.7rem;
    }

    .gp-phase-text {
        font-size: 0.85rem;
        font-weight: 600;
        color: #9eb2c4;
    }


    /* ======================================================
       SIDEBAR COLLAPSE BUTTON
       ====================================================== */

    [data-testid="stSidebarCollapseButton"] button {
        color: #9fdfff !important;
    }

    [data-testid="stSidebarCollapseButton"] button:hover {
        color: #20c9ff !important;
        background: rgba(32, 201, 255, 0.08) !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# CUSTOM SIDEBAR CONTENT
# ============================================================

with st.sidebar:

    # --------------------------------------------------------
    # BRAND
    # --------------------------------------------------------

    st.markdown(
        """
        <div class="gp-brand">
            Ghost<span class="gp-brand-blue">Print</span>
        </div>

        <div class="gp-tagline">
            Forensic Document Analysis
        </div>
        """,
        unsafe_allow_html=True,
    )


    # --------------------------------------------------------
    # NAVIGATION
    # --------------------------------------------------------

    st.markdown(
        '<div class="gp-section">Navigation</div>',
        unsafe_allow_html=True,
    )


    # HOME
    st.page_link(
        home,
        label="Home",
        icon=":material/home:",
    )


    # FORENSIC ANALYSIS
    st.page_link(
        forensic,
        label="Forensic Analysis",
        icon=":material/search:",
    )


    # ANALYTICS
    st.page_link(
        analytics,
        label="Analytics & Comparison",
        icon=":material/analytics:",
    )


    # ========================================================
    # PROJECT INFORMATION CARD
    # ========================================================

    with st.container(border=True):

        st.markdown(
            """
            ### GhostPrint
            """
        )

        st.caption(
            "AI-Assisted Forensic Document Analysis"
        )


    # ========================================================
    # PHASE INFORMATION CARD
    # ========================================================

    with st.container(border=True):

        st.markdown(
            "##### PHASE 4"
        )

        st.caption(
            "Deployment & Demonstration"
        )


# ============================================================
# RUN SELECTED PAGE
# ============================================================

pg.run()