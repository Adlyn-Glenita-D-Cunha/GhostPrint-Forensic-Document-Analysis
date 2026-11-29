import os
import io
import numpy as np
import torch
import streamlit as st
from PIL import Image


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="GhostPrint | Forensic Analysis",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# DARK NAVY / GLOWING THEME
# ============================================================

st.markdown(
    """
    <style>
    /* ======================================================
       GLOBAL
    ====================================================== */

    .stApp {
        background:
            radial-gradient(
                circle at 75% 15%,
                rgba(0, 132, 255, 0.10),
                transparent 30%
            ),
            radial-gradient(
                circle at 35% 55%,
                rgba(0, 210, 255, 0.05),
                transparent 35%
            ),
            #03111f;
        color: #f3f8ff;
    }

    .main {
        background: transparent;
    }

    [data-testid="stAppViewContainer"] {
        background: transparent;
    }

    [data-testid="stHeader"] {
        background: rgba(2, 12, 24, 0.85);
    }

    /* ======================================================
       SIDEBAR
       ====================================================== */

    [data-testid="stSidebar"] {
        background:
            linear-gradient(
                180deg,
                #061524 0%,
                #03101d 100%
            );
        border-right: 1px solid rgba(64, 180, 255, 0.35);
    }

    [data-testid="stSidebar"] * {
        color: #dcecff;
    }

    /* ======================================================
       MAIN WIDTH
       ====================================================== */

    .block-container {
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    /* ======================================================
       TYPOGRAPHY
       ====================================================== */

    h1 {
        color: #f7fbff !important;
        font-size: 3rem !important;
        font-weight: 800 !important;
        letter-spacing: -1px !important;
    }

    h2 {
        color: #f3f8ff !important;
        font-size: 1.8rem !important;
        font-weight: 750 !important;
    }

    h3 {
        color: #f3f8ff !important;
        font-size: 1.35rem !important;
        font-weight: 750 !important;
    }

    p {
        color: #b8c9da !important;
        font-size: 1rem !important;
        line-height: 1.65 !important;
    }

    .stCaption {
        color: #9db1c5 !important;
        font-size: 0.95rem !important;
    }

    /* ======================================================
       SECTION LABEL
       ====================================================== */

    .section-label {
        color: #29c7ff;
        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-top: 1.5rem;
        margin-bottom: 0.45rem;
    }

    /* ======================================================
       NATIVE STREAMLIT BORDERED CONTAINERS
       ====================================================== */

    [data-testid="stVerticalBlockBorderWrapper"] {
        background:
            linear-gradient(
                145deg,
                rgba(7, 29, 49, 0.96),
                rgba(3, 17, 31, 0.96)
            ) !important;

        border: 1px solid rgba(117, 189, 235, 0.48) !important;

        border-radius: 12px !important;

        box-shadow:
            0 0 0 rgba(0, 190, 255, 0),
            inset 0 0 30px rgba(0, 125, 255, 0.025);

        transition:
            border-color 0.25s ease,
            box-shadow 0.25s ease,
            transform 0.25s ease;
    }

    [data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: rgba(38, 199, 255, 0.95) !important;

        box-shadow:
            0 0 20px rgba(0, 185, 255, 0.16),
            inset 0 0 30px rgba(0, 130, 255, 0.05);

        transform: translateY(-1px);
    }

    /* ======================================================
       PIPELINE CARDS
       ====================================================== */

    .pipeline-number {
        color: #29c7ff !important;
        font-size: 0.82rem !important;
        font-weight: 800 !important;
        letter-spacing: 2px !important;
    }

    .pipeline-title {
        color: #f5faff !important;
        font-size: 1.35rem !important;
        font-weight: 800 !important;
        margin-top: 0.25rem !important;
    }

    .pipeline-description {
        color: #aebfd0 !important;
        font-size: 0.92rem !important;
        line-height: 1.5 !important;
    }

    /* ======================================================
       MODEL STATUS
       ====================================================== */

    .model-title {
        color: #f5faff !important;
        font-size: 1.35rem !important;
        font-weight: 800 !important;
    }

    .model-description {
        color: #9eb2c6 !important;
        font-size: 0.92rem !important;
    }

    /*
       IMPORTANT:
       These replace the old white "Ready for inference" boxes.
    */

    .status-box {
        background:
            linear-gradient(
                135deg,
                rgba(7, 36, 57, 0.95),
                rgba(5, 24, 41, 0.95)
            );

        border: 1px solid rgba(36, 190, 255, 0.60);

        border-radius: 9px;

        padding: 0.85rem 1rem;

        text-align: center;

        color: #eaf8ff;

        font-size: 1rem;

        font-weight: 700;

        box-shadow:
            inset 0 0 18px rgba(0, 170, 255, 0.035);

        transition:
            border-color 0.25s ease,
            box-shadow 0.25s ease;
    }

    .status-box:hover {
        border-color: #29c7ff;

        box-shadow:
            0 0 16px rgba(0, 190, 255, 0.20);
    }

    /* ======================================================
       UPLOAD AREA
       ====================================================== */

    [data-testid="stFileUploader"] {
        background:
            linear-gradient(
                145deg,
                rgba(7, 31, 51, 0.95),
                rgba(3, 18, 31, 0.95)
            );

        border: 1px solid rgba(32, 180, 255, 0.48);

        border-radius: 12px;

        padding: 0.5rem;

        transition:
            border-color 0.25s ease,
            box-shadow 0.25s ease;
    }

    [data-testid="stFileUploader"]:hover {
        border-color: #29c7ff;

        box-shadow:
            0 0 20px rgba(0, 185, 255, 0.15);
    }

    [data-testid="stFileUploader"] section {
        background: transparent !important;
    }

    [data-testid="stFileUploader"] button {
        background: #0b2940 !important;
        color: #eaf8ff !important;
        border: 1px solid #238ec4 !important;
    }

    [data-testid="stFileUploader"] button:hover {
        background: #0d3c5d !important;
        border-color: #29c7ff !important;
    }

    /* ======================================================
       BUTTONS
       ====================================================== */

    .stButton > button {
        background:
            linear-gradient(
                135deg,
                #087db5,
                #0b9ed8
            ) !important;

        color: #ffffff !important;

        border: 1px solid #35caff !important;

        border-radius: 8px !important;

        font-weight: 750 !important;

        min-height: 45px !important;

        transition:
            transform 0.2s ease,
            box-shadow 0.2s ease;
    }

    .stButton > button:hover {
        transform: translateY(-1px);

        box-shadow:
            0 0 20px rgba(0, 190, 255, 0.35) !important;
    }

    /* ======================================================
       FILE UPLOADER TEXT
       ====================================================== */

    [data-testid="stFileUploader"] label {
        color: #e9f5ff !important;
        font-size: 1rem !important;
        font-weight: 700 !important;
    }

    [data-testid="stFileUploaderDropzoneInstructions"] {
        color: #b9cad9 !important;
    }

    /* ======================================================
       IMAGES
       ====================================================== */

    [data-testid="stImage"] img {
        border-radius: 10px;
        border: 1px solid rgba(51, 190, 255, 0.35);
    }

    /* ======================================================
    SUCCESS / INFO / ALERT BOXES
    ====================================================== */

    /* Main alert container */
    [data-testid="stAlert"],
    [data-testid="stAlert"] > div,
    [data-testid="stAlert"] [role="alert"] {
        background: linear-gradient(
            135deg,
            #071f33 0%,
            #052238 100%
        ) !important;

        color: #f4fbff !important;

        border-radius: 10px !important;

        border: 1px solid rgba(41, 199, 255, 0.65) !important;

        box-shadow:
            0 0 18px rgba(0, 180, 255, 0.08) !important;
    }

    /* Text inside alerts */
    [data-testid="stAlert"] *,
    [data-testid="stAlert"] p,
    [data-testid="stAlert"] div,
    [data-testid="stAlert"] span {
        color: #f4fbff !important;
    }

    /* Success message */
    [data-testid="stAlert"][data-baseweb="notification"] {
        background: linear-gradient(
            135deg,
            #07263a 0%,
            #062d42 100%
        ) !important;
    }

    /* Make success/info icons visible */
    [data-testid="stAlert"] svg {
        color: #29c7ff !important;
        fill: #29c7ff !important;
    }

    /* ======================================================
       DIVIDER
       ====================================================== */

    hr {
        border-color: rgba(63, 157, 205, 0.25) !important;
    }

    /* ======================================================
       METRICS
       ====================================================== */

    [data-testid="stMetric"] {
        background:
            linear-gradient(
                145deg,
                rgba(7, 34, 55, 0.9),
                rgba(4, 20, 35, 0.9)
            );

        border: 1px solid rgba(42, 177, 235, 0.40);

        border-radius: 10px;

        padding: 1rem;

        text-align: center;
    }

    [data-testid="stMetricLabel"] {
        color: #9eb5c9 !important;
        font-size: 0.9rem !important;
    }

    [data-testid="stMetricValue"] {
        color: #f3f9ff !important;
        font-size: 1.6rem !important;
        font-weight: 800 !important;
    }

    /* ======================================================
       SCROLLBAR
       ====================================================== */

    ::-webkit-scrollbar {
        width: 8px;
    }

    ::-webkit-scrollbar-track {
        background: #020d18;
    }

    ::-webkit-scrollbar-thumb {
        background: #12425d;
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: #1c7099;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# PAGE HEADER
# ============================================================

st.markdown(
    '<div class="section-label">LIVE FORENSIC ANALYSIS</div>',
    unsafe_allow_html=True,
)

st.title("Forensic Analysis")

st.write(
    "Upload a document image and run both reconstruction models "
    "to inspect reconstruction behaviour, residual differences "
    "and AI-assisted forensic signals."
)


# ============================================================
# ANALYSIS PIPELINE
# ============================================================

st.markdown(
    '<div class="section-label">ANALYSIS WORKFLOW</div>',
    unsafe_allow_html=True,
)

st.header("Analysis Pipeline")

st.caption(
    "The uploaded image passes through the same inference workflow for both models."
)

pipeline = st.columns(5, gap="small")

pipeline_data = [
    ("01", "Upload", "Select a document image."),
    ("02", "Preprocess", "Resize to 256 × 256 and normalize."),
    ("03", "Reconstruct", "Run both trained VAE models."),
    ("04", "Residual", "Calculate reconstruction differences."),
    ("05", "Indicate", "Present AI-assisted forensic signals."),
]

for col, (number, title, description) in zip(pipeline, pipeline_data):

    with col:

        with st.container(border=True):

            st.markdown(
                f'<div class="pipeline-number">{number}</div>',
                unsafe_allow_html=True,
            )

            st.markdown(
                f'<div class="pipeline-title">{title}</div>',
                unsafe_allow_html=True,
            )

            st.markdown(
                f'<div class="pipeline-description">{description}</div>',
                unsafe_allow_html=True,
            )


# ============================================================
# MODEL STATUS
# ============================================================

st.markdown(
    '<div class="section-label">MODEL STATUS</div>',
    unsafe_allow_html=True,
)

st.header("Model Status")

st.caption(
    "Both trained checkpoints are loaded locally and are ready for CPU inference."
)

model_col1, model_col2 = st.columns(2, gap="large")


with model_col1:

    with st.container(border=True):

        st.markdown(
            '<div class="model-title">Vanilla VAE</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="model-description">'
            'Baseline reconstruction model'
            '</div>',
            unsafe_allow_html=True,
        )

        st.markdown("")

        st.markdown(
            '<div class="status-box">Ready for inference</div>',
            unsafe_allow_html=True,
        )


with model_col2:

    with st.container(border=True):

        st.markdown(
            '<div class="model-title">GhostPrint-VAE</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="model-description">'
            'Structure-aware reconstruction model'
            '</div>',
            unsafe_allow_html=True,
        )

        st.markdown("")

        st.markdown(
            '<div class="status-box">Ready for inference</div>',
            unsafe_allow_html=True,
        )


# ============================================================
# DOCUMENT INPUT
# ============================================================

st.markdown(
    '<div class="section-label">DOCUMENT INPUT</div>',
    unsafe_allow_html=True,
)

st.header("Document Input")

st.caption(
    "Supported formats: PNG, JPG, JPEG, BMP and WEBP."
)

uploaded_file = st.file_uploader(
    "Upload a document image",
    type=["png", "jpg", "jpeg", "bmp", "webp"],
    help="Upload a document image for forensic reconstruction analysis.",
)


# ============================================================
# INFERENCE
# ============================================================

if uploaded_file is not None:

    st.divider()

    st.markdown(
        '<div class="section-label">INPUT PREVIEW</div>',
        unsafe_allow_html=True,
    )

    image = Image.open(uploaded_file).convert("RGB")

    preview_col1, preview_col2 = st.columns([1, 1], gap="large")

    with preview_col1:

        with st.container(border=True):

            st.subheader("Uploaded Document")

            st.image(
                image,
                use_container_width=True,
            )

    with preview_col2:

        with st.container(border=True):

            st.subheader("Document Information")

            st.metric(
                "Width",
                f"{image.width}px",
            )

            st.metric(
                "Height",
                f"{image.height}px",
            )

            st.caption(
                f"File: {uploaded_file.name}"
            )

            st.caption(
                f"Format: {image.format or 'Image'}"
            )

    st.divider()

    st.markdown(
        '<div class="section-label">MODEL INFERENCE</div>',
        unsafe_allow_html=True,
    )

    st.header("Run Forensic Analysis")

    st.write(
        "Run both reconstruction models on the same uploaded document "
        "and compare their reconstruction behaviour."
    )

    run_analysis = st.button(
        "Run Both Models",
        use_container_width=True,
    )

    if run_analysis:

        with st.spinner("Running Vanilla VAE and GhostPrint-VAE inference..."):

            try:
                # ------------------------------------------------
                # Import your existing inference module here.
                # ------------------------------------------------

                from inference.inference import run_inference

                vanilla_result = run_inference(
                    image=image,
                    model_name="vanilla",
                )

                ghostprint_result = run_inference(
                    image=image,
                    model_name="ghostprint",
                )

                st.success(
                    "Both reconstruction models completed successfully."
                )

                # =================================================
                # RESULTS
                # =================================================

                st.markdown(
                    '<div class="section-label">RECONSTRUCTION RESULTS</div>',
                    unsafe_allow_html=True,
                )

                st.header("Reconstruction Comparison")

                result_col1, result_col2 = st.columns(
                    2,
                    gap="large",
                )

                with result_col1:

                    with st.container(border=True):

                        st.subheader("Vanilla VAE")

                        if isinstance(vanilla_result, dict):

                            if vanilla_result.get("reconstruction") is not None:

                                st.image(
                                    vanilla_result["reconstruction"],
                                    use_container_width=True,
                                )

                            if vanilla_result.get("anomaly_score") is not None:

                                vanilla_score = vanilla_result["anomaly_score"]

                                st.metric(
                                    "Anomaly Score",
                                    f"{vanilla_score:.6f}",
                                )

                                # Calibrated Phase 3 threshold
                                vanilla_threshold = 0.248205

                                if vanilla_score >= vanilla_threshold:

                                    st.warning(
                                        f"⚠ Potential Anomaly Detected\n\n"
                                        f"Anomaly score ({vanilla_score:.6f}) is above "
                                        f"the calibrated threshold ({vanilla_threshold:.6f}). "
                                        f"This indicates an elevated reconstruction-error "
                                        f"signal and a potential document anomaly."
                                    )

                                else:

                                    st.success(
                                        f"✓ No Elevated Anomaly Signal\n\n"
                                        f"Anomaly score ({vanilla_score:.6f}) is below "
                                        f"the calibrated threshold ({vanilla_threshold:.6f}). "
                                        f"No elevated reconstruction-error signal is observed "
                                        f"at this threshold."
                                    )

                with result_col2:

                    with st.container(border=True):

                        st.subheader("GhostPrint-VAE")

                        if isinstance(ghostprint_result, dict):

                            if ghostprint_result.get("reconstruction") is not None:

                                st.image(
                                    ghostprint_result["reconstruction"],
                                    use_container_width=True,
                                )

                            if ghostprint_result.get("anomaly_score") is not None:

                                ghostprint_score = ghostprint_result["anomaly_score"]

                                st.metric(
                                    "Anomaly Score",
                                    f"{ghostprint_score:.6f}",
                                )

                                # Calibrated Phase 3 threshold
                                ghostprint_threshold = 0.130231

                                if ghostprint_score >= ghostprint_threshold:

                                    st.warning(
                                        f"⚠ Potential Anomaly Detected\n\n"
                                        f"Anomaly score ({ghostprint_score:.6f}) is above "
                                        f"the calibrated threshold ({ghostprint_threshold:.6f}). "
                                        f"This indicates an elevated reconstruction-error "
                                        f"signal and a potential document anomaly."
                                    )

                                else:

                                    st.success(
                                        f"✓ No Elevated Anomaly Signal\n\n"
                                        f"Anomaly score ({ghostprint_score:.6f}) is below "
                                        f"the calibrated threshold ({ghostprint_threshold:.6f}). "
                                        f"No elevated reconstruction-error signal is observed "
                                        f"at this threshold."
                                    )

                # =================================================
                # FORENSIC INTERPRETATION
                # =================================================

                st.markdown(
                    '<div class="section-label">FORENSIC INTERPRETATION</div>',
                    unsafe_allow_html=True,
                )

                with st.container(border=True):

                    st.subheader("AI-Assisted Forensic Indication")

                    st.info(
                        "The reconstruction residuals and anomaly scores "
                        "should be interpreted as forensic signals. "
                        "They are not definitive proof that a document "
                        "has been forged."
                    )

            except ImportError:

                st.error(
                    "The inference module could not be imported. "
                    "Check that inference/inference.py exists and that "
                    "the run_inference() function is available."
                )

            except Exception as e:

                st.error(
                    f"Inference failed: {str(e)}"
                )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "GhostPrint • Phase 4 Deployment • AI-Assisted Forensic Document Analysis"
)