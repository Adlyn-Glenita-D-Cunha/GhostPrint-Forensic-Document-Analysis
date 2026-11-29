import torch
import sys
from pathlib import Path
import numpy as np
from PIL import Image


# ============================================================
# PROJECT PATH
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.append(str(PROJECT_ROOT))


# ============================================================
# MODEL IMPORTS
# ============================================================

from model.model import VanillaVAE, GhostPrintVAE


# ============================================================
# DEVICE
# ============================================================

DEVICE = torch.device("cpu")


# ============================================================
# CHECKPOINT PATHS
# ============================================================

VANILLA_CHECKPOINT = (
    PROJECT_ROOT / "model" / "vanilla_vae_checkpoint.pt"
)

GHOSTPRINT_CHECKPOINT = (
    PROJECT_ROOT / "model" / "ghostprint_vae_checkpoint.pt"
)


# ============================================================
# LOAD VANILLA VAE
# ============================================================

def load_vanilla_model():

    checkpoint = torch.load(
        VANILLA_CHECKPOINT,
        map_location=DEVICE,
        weights_only=False
    )

    model = VanillaVAE(
        latent_dim=checkpoint["latent_dim"]
    )

    model.load_state_dict(
        checkpoint["model_state_dict"]
    )

    model.to(DEVICE)
    model.eval()

    return model


# ============================================================
# LOAD GHOSTPRINT VAE
# ============================================================

def load_ghostprint_model():

    checkpoint = torch.load(
        GHOSTPRINT_CHECKPOINT,
        map_location=DEVICE,
        weights_only=False
    )

    model = GhostPrintVAE(
        latent_dim=checkpoint["latent_dim"]
    )

    model.load_state_dict(
        checkpoint["model_state_dict"]
    )

    model.to(DEVICE)
    model.eval()

    return model


# ============================================================
# LOAD BOTH MODELS
# ============================================================

def load_models():

    vanilla_model = load_vanilla_model()
    ghostprint_model = load_ghostprint_model()

    return vanilla_model, ghostprint_model


# ============================================================
# IMAGE PREPROCESSING
# ============================================================

def preprocess_image(image):
    """
    Convert uploaded PIL image into the same basic
    tensor format expected by the trained VAE models.

    Input:
        PIL.Image

    Output:
        Tensor of shape [1, 3, 256, 256]
        normalized to [-1, 1]
    """

    # Make sure image is RGB
    image = image.convert("RGB")

    # Resize to training resolution
    image = image.resize(
        (256, 256),
        Image.Resampling.BILINEAR
    )

    # Convert PIL image to NumPy
    image_array = np.asarray(
        image,
        dtype=np.float32
    )

    # Convert [0, 255] -> [0, 1]
    image_array = image_array / 255.0

    # Convert [0, 1] -> [-1, 1]
    image_array = (
        image_array * 2.0
    ) - 1.0

    # HWC -> CHW
    image_array = np.transpose(
        image_array,
        (2, 0, 1)
    )

    # Add batch dimension
    image_tensor = torch.from_numpy(
        image_array
    ).unsqueeze(0)

    return image_tensor.to(DEVICE)


# ============================================================
# RECONSTRUCTION
# ============================================================

def reconstruct(model, image_tensor):

    with torch.no_grad():

        reconstruction, _, _ = model(
            image_tensor
        )

    return reconstruction


# ============================================================
# RESIDUAL
# ============================================================

def calculate_residual(
    original,
    reconstruction
):

    residual = torch.abs(
        original - reconstruction
    )

    return residual


# ============================================================
# ANOMALY SCORE
# ============================================================

def calculate_anomaly_score(residual):

    score = residual.mean().item()

    return score


# ============================================================
# TENSOR -> DISPLAY IMAGE
# ============================================================

def tensor_to_display_image(tensor):
    """
    Convert model output from [-1, 1] tensor
    to a displayable RGB NumPy image in [0, 1].
    """

    tensor = tensor.detach().cpu()

    # Remove batch dimension
    if tensor.dim() == 4:
        tensor = tensor.squeeze(0)

    # CHW -> HWC
    image = tensor.permute(
        1, 2, 0
    ).numpy()

    # [-1, 1] -> [0, 1]
    image = (
        image + 1.0
    ) / 2.0

    # Keep valid range
    image = np.clip(
        image,
        0.0,
        1.0
    )

    return image


# ============================================================
# RESIDUAL -> DISPLAY IMAGE
# ============================================================

def residual_to_image(residual):

    residual = residual.detach().cpu()

    if residual.dim() == 4:
        residual = residual.squeeze(0)

    # RGB -> grayscale
    residual = residual.mean(dim=0)

    # Normalize
    min_value = residual.min()
    max_value = residual.max()

    if max_value > min_value:

        residual = (
            residual - min_value
        ) / (
            max_value - min_value
        )

    residual = residual.clamp(
        0.0,
        1.0
    )

    return residual.numpy()


# ============================================================
# COMPLETE SINGLE-MODEL INFERENCE
# ============================================================

def run_inference(
    image=None,
    image_tensor=None,
    model_name=None
):
    """
    Run one selected VAE model on the uploaded image.

    Parameters
    ----------
    image:
        PIL Image uploaded from Streamlit.

    image_tensor:
        Optional already-preprocessed tensor.

    model_name:
        "vanilla" or "ghostprint"

    Returns
    -------
    dict
        {
            "reconstruction": display image,
            "residual": residual display image,
            "anomaly_score": float
        }
    """

    # --------------------------------------------------------
    # Validate model name
    # --------------------------------------------------------

    if model_name is None:
        raise ValueError(
            "model_name must be either 'vanilla' or 'ghostprint'."
        )

    model_name = model_name.lower().strip()

    if model_name not in [
        "vanilla",
        "ghostprint"
    ]:
        raise ValueError(
            f"Unknown model_name: {model_name}. "
            "Use 'vanilla' or 'ghostprint'."
        )

    # --------------------------------------------------------
    # Prepare input
    # --------------------------------------------------------

    if image_tensor is not None:

        input_tensor = image_tensor.to(
            DEVICE
        )

    elif image is not None:

        input_tensor = preprocess_image(
            image
        )

    else:

        raise ValueError(
            "No image or image_tensor was provided."
        )

    # --------------------------------------------------------
    # Load requested model only
    # --------------------------------------------------------

    if model_name == "vanilla":

        model = load_vanilla_model()

    else:

        model = load_ghostprint_model()

    # --------------------------------------------------------
    # Reconstruction
    # --------------------------------------------------------

    reconstruction = reconstruct(
        model,
        input_tensor
    )

    # --------------------------------------------------------
    # Residual
    # --------------------------------------------------------

    residual = calculate_residual(
        input_tensor,
        reconstruction
    )

    # --------------------------------------------------------
    # Anomaly score
    # --------------------------------------------------------

    anomaly_score = calculate_anomaly_score(
        residual
    )

    # --------------------------------------------------------
    # Convert outputs for Streamlit
    # --------------------------------------------------------

    reconstruction_image = tensor_to_display_image(
        reconstruction
    )

    residual_image = residual_to_image(
        residual
    )

    # --------------------------------------------------------
    # Return exactly what the Streamlit page expects
    # --------------------------------------------------------

    return {
        "reconstruction": reconstruction_image,
        "residual": residual_image,
        "anomaly_score": anomaly_score,
    }