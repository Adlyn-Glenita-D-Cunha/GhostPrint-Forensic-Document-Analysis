import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from ui import (
    load_theme,
    page_header,
    section_title,
    stat,
    card,
    notice,
    footer,
)


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="GhostPrint | Analytics",
    layout="wide",
)

load_theme()


# ============================================================
# PAGE HEADER
# ============================================================

page_header(
    "MODEL EVALUATION",
    "Analytics & Comparison",
    (
        "Phase 3 evaluation results comparing the Vanilla VAE "
        "baseline with the GhostPrint-VAE model."
    ),
)


# ============================================================
# PERFORMANCE SUMMARY
# ============================================================

section_title(
    "Performance Summary",
    "Selected forensic detection metrics from the Phase 3 evaluation.",
)

p1, p2, p3, p4 = st.columns(
    4,
    gap="medium",
)

with p1:

    stat(
        "Vanilla VAE ROC-AUC",
        "0.5061",
    )


with p2:

    stat(
        "GhostPrint ROC-AUC",
        "0.5015",
    )


with p3:

    stat(
        "Vanilla VAE Recall",
        "0.3426",
    )


with p4:

    stat(
        "GhostPrint Recall",
        "0.8597",
        accent=True,
    )


# ============================================================
# CLASSIFICATION COMPARISON TABLE
# ============================================================

section_title(
    "Vanilla VAE vs GhostPrint-VAE",
    "Complete set of selected classification and localization metrics.",
)

comparison_df = pd.DataFrame(
    {
        "Metric": [
            "ROC-AUC",
            "Accuracy",
            "Precision",
            "Recall",
            "F1-score",
            "Mean IoU",
            "Mean Dice",
        ],

        "Vanilla VAE": [
            0.5061,
            0.5171,
            0.5263,
            0.3426,
            0.4150,
            0.0157,
            0.0302,
        ],

        "GhostPrint-VAE": [
            0.5015,
            0.4976,
            0.4986,
            0.8597,
            0.6311,
            0.0176,
            0.0338,
        ],
    }
)

st.table(
    comparison_df
)


# ============================================================
# DETECTION PERFORMANCE
# ============================================================

section_title(
    "Detection Performance",
    "Comparison of the main classification metrics.",
)

chart_metrics = [
    "Accuracy",
    "Precision",
    "Recall",
    "F1-score",
]

vanilla = [
    0.5171,
    0.5263,
    0.3426,
    0.4150,
]

ghostprint = [
    0.4976,
    0.4986,
    0.8597,
    0.6311,
]

fig = go.Figure()

fig.add_trace(
    go.Bar(
        name="Vanilla VAE",
        x=chart_metrics,
        y=vanilla,
        marker=dict(
            color="#3b82f6"
        ),
        hovertemplate=(
            "<b>Vanilla VAE</b><br>"
            "%{x}: %{y:.4f}"
            "<extra></extra>"
        ),
    )
)

fig.add_trace(
    go.Bar(
        name="GhostPrint-VAE",
        x=chart_metrics,
        y=ghostprint,
        marker=dict(
            color="#22d3ee"
        ),
        hovertemplate=(
            "<b>GhostPrint-VAE</b><br>"
            "%{x}: %{y:.4f}"
            "<extra></extra>"
        ),
    )
)

fig.update_layout(
    barmode="group",
    height=430,

    paper_bgcolor="#071522",
    plot_bgcolor="#071522",

    font=dict(
        color="#dbeafe",
        family="Inter, Arial",
    ),

    xaxis=dict(
        title=None,
        color="#9bb0c0",
        gridcolor="#153149",
        zeroline=False,
    ),

    yaxis=dict(
        title="Score",
        color="#9bb0c0",
        gridcolor="#153149",
        zeroline=False,
        range=[0, 1],
    ),

    legend=dict(
        bgcolor="rgba(0,0,0,0)",
        font=dict(
            color="#dbeafe"
        ),
    ),

    margin=dict(
        l=20,
        r=20,
        t=25,
        b=20,
    ),
)

st.plotly_chart(
    fig,
    use_container_width=True,
)


# ============================================================
# RECONSTRUCTION QUALITY
# ============================================================

section_title(
    "Reconstruction Quality",
    "Reconstruction metrics measured on the forensic evaluation set.",
)

reconstruction_df = pd.DataFrame(
    {
        "Metric": [
            "MAE",
            "MSE",
            "PSNR",
            "SSIM",
        ],

        "Vanilla VAE": [
            0.108905,
            0.022539,
            17.243593,
            0.544586,
        ],

        "GhostPrint-VAE": [
            0.104291,
            0.022265,
            17.303308,
            0.559245,
        ],
    }
)

st.table(
    reconstruction_df
)


# ============================================================
# LOCALIZATION
# ============================================================

section_title(
    "Localization Performance",
    "Pixel-level localization results for identifying manipulated regions.",
)

l1, l2, l3, l4 = st.columns(
    4,
    gap="medium",
)

with l1:

    stat(
        "Vanilla Mean IoU",
        "0.0157",
    )


with l2:

    stat(
        "GhostPrint Mean IoU",
        "0.0176",
        accent=True,
    )


with l3:

    stat(
        "Vanilla Mean Dice",
        "0.0302",
    )


with l4:

    stat(
        "GhostPrint Mean Dice",
        "0.0338",
        accent=True,
    )


# ============================================================
# LOCALIZATION CHART
# ============================================================

localization_fig = go.Figure()

localization_fig.add_trace(
    go.Bar(
        name="Vanilla VAE",
        x=[
            "Mean IoU",
            "Mean Dice",
        ],
        y=[
            0.0157,
            0.0302,
        ],
        marker=dict(
            color="#3b82f6"
        ),
        hovertemplate=(
            "<b>Vanilla VAE</b><br>"
            "%{x}: %{y:.4f}"
            "<extra></extra>"
        ),
    )
)

localization_fig.add_trace(
    go.Bar(
        name="GhostPrint-VAE",
        x=[
            "Mean IoU",
            "Mean Dice",
        ],
        y=[
            0.0176,
            0.0338,
        ],
        marker=dict(
            color="#22d3ee"
        ),
        hovertemplate=(
            "<b>GhostPrint-VAE</b><br>"
            "%{x}: %{y:.4f}"
            "<extra></extra>"
        ),
    )
)

localization_fig.update_layout(
    barmode="group",
    height=360,

    paper_bgcolor="#071522",
    plot_bgcolor="#071522",

    font=dict(
        color="#dbeafe",
        family="Inter, Arial",
    ),

    xaxis=dict(
        color="#9bb0c0",
        gridcolor="#153149",
    ),

    yaxis=dict(
        title="Score",
        color="#9bb0c0",
        gridcolor="#153149",
        range=[0, 0.04],
    ),

    legend=dict(
        bgcolor="rgba(0,0,0,0)",
        font=dict(
            color="#dbeafe"
        ),
    ),

    margin=dict(
        l=20,
        r=20,
        t=25,
        b=20,
    ),
)

st.plotly_chart(
    localization_fig,
    use_container_width=True,
)


# ============================================================
# KEY FINDINGS
# ============================================================

section_title(
    "Key Findings",
)

k1, k2 = st.columns(
    2,
    gap="large",
)

with k1:

    card(
        "Strongest Improvement",
        (
            "GhostPrint-VAE increased recall from 0.3426 to 0.8597 "
            "and F1-score from 0.4150 to 0.6311. This indicates "
            "that, at the evaluated calibrated threshold, the "
            "GhostPrint model identified a substantially larger "
            "proportion of forged samples."
        ),
        "OBSERVED IMPROVEMENT",
    )


with k2:

    card(
        "Important Limitation",
        (
            "ROC-AUC remained approximately 0.5 for both models. "
            "Therefore, the observed improvement in recall and F1 "
            "should not be interpreted as evidence of strong "
            "general forgery discrimination."
        ),
        "SCIENTIFIC CAUTION",
    )


# ============================================================
# SCIENTIFIC INTERPRETATION
# ============================================================

section_title(
    "Scientific Interpretation",
)

notice(
    (
        "GhostPrint-VAE showed improved reconstruction quality and "
        "higher recall and F1-score compared with the Vanilla VAE "
        "in the Phase 3 evaluation. However, absolute localization "
        "performance remained low, with Mean IoU and Mean Dice "
        "values close to zero. The evaluation therefore supports "
        "GhostPrint as an experimental structure-aware reconstruction "
        "approach, but not as a reliable standalone forensic decision system."
    )
)


# ============================================================
# METHODOLOGY LIMITATION
# ============================================================

with st.expander(
    "Evaluation methodology and limitation"
):

    st.write(
        (
            "The Phase 3 Vanilla VAE and GhostPrint-VAE runs did "
            "not use identical training-data protocols. The Vanilla "
            "VAE run used forged images while the GhostPrint-VAE "
            "run used authentic images."
        )
    )

    st.write(
        (
            "For this reason, the comparison should be considered "
            "an experimental benchmark rather than a fully controlled "
            "ablation study."
        )
    )

    st.write(
        (
            "The forensic indication generated by the deployed "
            "application should be interpreted as AI-assisted evidence "
            "and not as definitive proof that a document has been manipulated."
        )
    )


# ============================================================
# FOOTER
# ============================================================

footer()