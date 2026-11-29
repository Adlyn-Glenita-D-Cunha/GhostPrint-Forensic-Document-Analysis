import streamlit as st


# ============================================================
# GLOBAL THEME
# ============================================================

def load_theme():

    st.markdown(
        """
        <style>

        /* ====================================================
           GLOBAL
        ==================================================== */

        .stApp {
            background:
                radial-gradient(
                    circle at top right,
                    rgba(15, 76, 110, 0.22),
                    transparent 32%
                ),
                linear-gradient(
                    135deg,
                    #040b14 0%,
                    #071725 52%,
                    #050d17 100%
                );
        }

        .main .block-container {
            max-width: 1450px;
            padding-top: 38px;
            padding-bottom: 70px;
        }

        html,
        body,
        [class*="css"] {
            font-family:
                Inter,
                "Segoe UI",
                Arial,
                sans-serif;
        }

        /* ====================================================
           TEXT
        ==================================================== */

        p,
        li {
            color: #c8d8e5 !important;
        }

        h1 {
            color: #f8fafc !important;
            font-size: 42px !important;
            font-weight: 800 !important;
            letter-spacing: -0.8px !important;
        }

        h2 {
            color: #f8fafc !important;
            font-weight: 750 !important;
        }

        h3 {
            color: #f8fafc !important;
            font-weight: 700 !important;
        }

        label {
            color: #c8d8e5 !important;
        }

        /* ====================================================
           CAPTIONS
        ==================================================== */

        [data-testid="stCaptionContainer"] {
            color: #7793a8 !important;
        }

        /* ====================================================
           SIDEBAR
        ==================================================== */

        [data-testid="stSidebar"] {
            background:
                linear-gradient(
                    180deg,
                    #06111e 0%,
                    #071827 100%
                );

            border-right:
                1px solid #12364e;
        }

        [data-testid="stSidebar"] p {
            color: #a9c0d0 !important;
        }

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            color: #f8fafc !important;
        }

        /* ====================================================
           NAVIGATION
        ==================================================== */

        [data-testid="stSidebarNav"] {
            padding-top: 20px;
        }

        [data-testid="stSidebarNav"] span {
            color: #a9c0d0 !important;
            font-weight: 600 !important;
        }

        [data-testid="stSidebarNav"] li {
            margin-bottom: 6px;
        }

        [data-testid="stSidebarNav"] a {
            border-radius: 10px !important;
            transition:
                background 0.18s ease,
                border 0.18s ease,
                transform 0.18s ease;
        }

        [data-testid="stSidebarNav"] a:hover {
            background: #0b263b !important;
            transform: translateX(2px);
        }

        [data-testid="stSidebarNav"] a[aria-current="page"] {
            background:
                linear-gradient(
                    90deg,
                    #0c3149,
                    #0b2437
                ) !important;

            border-left:
                3px solid #38bdf8 !important;
        }

        [data-testid="stSidebarNav"] a[aria-current="page"] span {
            color: #f8fafc !important;
        }

        /* ====================================================
           CONTAINERS / CARDS
        ==================================================== */

        div[data-testid="stVerticalBlockBorderWrapper"] {

            background:
                linear-gradient(
                    145deg,
                    rgba(9, 28, 45, 0.98),
                    rgba(6, 19, 32, 0.98)
                );

            border:
                1px solid #174966 !important;

            border-radius:
                18px !important;

            box-shadow:
                0 8px 28px rgba(0, 0, 0, 0.18);

            transition:
                transform 0.18s ease,
                border-color 0.18s ease,
                box-shadow 0.18s ease;
        }

        div[data-testid="stVerticalBlockBorderWrapper"]:hover {

            border-color:
                #258bb8 !important;

            transform:
                translateY(-2px);

            box-shadow:
                0 14px 35px rgba(
                    25,
                    145,
                    195,
                    0.12
                );
        }

        /* ====================================================
           METRICS
        ==================================================== */

        [data-testid="stMetric"] {

            background:
                linear-gradient(
                    145deg,
                    #091c2d,
                    #071522
                );

            border:
                1px solid #174966;

            border-radius:
                14px;

            padding:
                16px;
        }

        [data-testid="stMetricLabel"] {
            color: #829daf !important;
        }

        [data-testid="stMetricValue"] {
            color: #67e8f9 !important;
            font-weight: 800 !important;
        }

        /* ====================================================
           BUTTONS
        ==================================================== */

        .stButton > button {

            background:
                linear-gradient(
                    135deg,
                    #0b6f9e,
                    #084e73
                ) !important;

            color:
                #ffffff !important;

            border:
                1px solid #27a9df !important;

            border-radius:
                10px !important;

            font-weight:
                700 !important;

            min-height:
                44px;

            transition:
                transform 0.15s ease,
                box-shadow 0.15s ease,
                background 0.15s ease;
        }

        .stButton > button:hover {

            background:
                linear-gradient(
                    135deg,
                    #1187b8,
                    #096087
                ) !important;

            transform:
                translateY(-2px);

            box-shadow:
                0 9px 25px rgba(
                    39,
                    169,
                    223,
                    0.25
                );
        }

        /* ====================================================
           FILE UPLOADER
        ==================================================== */

        [data-testid="stFileUploader"] {

            background:
                #081827;

            border:
                1px solid #174966;

            border-radius:
                15px;

            padding:
                10px;
        }

        [data-testid="stFileUploaderDropzone"] {

            background:
                #0a2033 !important;

            border:
                1px dashed #2583aa !important;

            border-radius:
                12px !important;
        }

        [data-testid="stFileUploaderDropzone"] span {

            color:
                #c8ddeb !important;
        }

        /* ====================================================
           ALERTS
        ==================================================== */

        [data-testid="stAlert"] {
            border-radius: 12px !important;
        }

        /* ====================================================
           EXPANDERS
        ==================================================== */

        [data-testid="stExpander"] {

            background:
                #081827 !important;

            border:
                1px solid #174966 !important;

            border-radius:
                14px !important;
        }

        /* ====================================================
           TABLE
        ==================================================== */

        [data-testid="stTable"] {

            background:
                #081827 !important;

            border:
                1px solid #174966 !important;

            border-radius:
                14px !important;

            overflow:
                hidden !important;
        }

        [data-testid="stTable"] table {

            background:
                #081827 !important;

            border-collapse:
                collapse !important;
        }

        [data-testid="stTable"] th {

            background:
                #0d2a41 !important;

            color:
                #f8fafc !important;

            border:
                1px solid #1a4965 !important;

            padding:
                14px !important;

            font-weight:
                700 !important;
        }

        [data-testid="stTable"] td {

            background:
                #081827 !important;

            color:
                #cfe0ed !important;

            border:
                1px solid #173b52 !important;

            padding:
                13px !important;
        }

        [data-testid="stTable"] tbody tr:hover td {

            background:
                #0d263b !important;

            color:
                #ffffff !important;
        }

        /* ====================================================
           DIVIDER
        ==================================================== */

        hr {
            border-color:
                #17384e !important;
        }

        /* ====================================================
           TOP HEADER
        ==================================================== */

        header[data-testid="stHeader"] {
            background:
                rgba(4, 11, 20, 0.88) !important;
        }

        /* ====================================================
           SCROLLBAR
        ==================================================== */

        ::-webkit-scrollbar {
            width: 8px;
        }

        ::-webkit-scrollbar-track {
            background: #050c15;
        }

        ::-webkit-scrollbar-thumb {
            background: #174966;
            border-radius: 10px;
        }

        ::-webkit-scrollbar-thumb:hover {
            background: #258bb8;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# PAGE HEADER
# ============================================================

def page_header(
    eyebrow,
    title,
    description="",
):

    st.caption(eyebrow)

    st.title(title)

    if description:
        st.write(description)

    st.write("")


# ============================================================
# SECTION TITLE
# ============================================================

def section_title(
    title,
    description="",
):

    st.subheader(title)

    if description:
        st.caption(description)


# ============================================================
# CARD
# ============================================================

def card(
    title,
    text="",
    eyebrow="",
):

    with st.container(border=True):

        if eyebrow:
            st.caption(eyebrow)

        st.markdown(f"### {title}")

        if text:
            st.write(text)


# ============================================================
# FEATURE CARD
# ============================================================

def feature(
    number,
    title,
    text,
):

    with st.container(border=True):

        st.caption(number)

        st.markdown(f"### {title}")

        st.write(text)


# ============================================================
# STAT CARD
# ============================================================

def stat(
    label,
    value,
    description="",
    accent=False,
):

    with st.container(border=True):

        st.caption(label)

        if accent:

            st.markdown(
                f"""
                <div style="
                    color:#67e8f9;
                    font-size:32px;
                    font-weight:800;
                    margin:4px 0 6px 0;
                ">
                    {value}
                </div>
                """,
                unsafe_allow_html=True,
            )

        else:

            st.markdown(
                f"""
                <div style="
                    color:#dbeafe;
                    font-size:32px;
                    font-weight:800;
                    margin:4px 0 6px 0;
                ">
                    {value}
                </div>
                """,
                unsafe_allow_html=True,
            )

        if description:
            st.caption(description)


# ============================================================
# NOTICE
# ============================================================

def notice(text):

    with st.container(border=True):

        st.markdown(
            "### Interpretation"
        )

        st.write(text)


# ============================================================
# INFORMATION CARD
# ============================================================

def info_card(
    title,
    text,
):

    with st.container(border=True):

        st.markdown(f"### {title}")

        st.write(text)


# ============================================================
# STATUS CARD
# ============================================================

def status_card(
    title,
    description,
    status="Ready",
):

    with st.container(border=True):

        st.markdown(f"### {title}")

        st.caption(description)

        if status == "Ready":

            st.success("Ready for inference")

        elif status == "Warning":

            st.warning("Attention required")

        else:

            st.error("Unavailable")


# ============================================================
# FOOTER
# ============================================================

def footer():

    st.write("")

    st.divider()

    st.caption(
        "GhostPrint • Phase 4 Deployment • "
        "AI-Assisted Forensic Document Analysis"
    )