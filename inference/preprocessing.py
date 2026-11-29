from PIL import Image
import torch
from torchvision import transforms


IMAGE_SIZE = 256


preprocess = transforms.Compose([
    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.5, 0.5, 0.5],
        std=[0.5, 0.5, 0.5]
    )
])


def preprocess_image(image: Image.Image):
    """
    Convert an input image into the format expected
    by the GhostPrint VAE models.
    """

    # Convert to RGB
    image = image.convert("RGB")

    # Apply resize + normalization
    tensor = preprocess(image)

    # Add batch dimension
    tensor = tensor.unsqueeze(0)

    return tensor


def tensor_to_image(tensor: torch.Tensor):
    """
    Convert model output from [-1, 1] back to
    a displayable RGB image.
    """

    tensor = tensor.detach().cpu()

    # Remove batch dimension
    if tensor.dim() == 4:
        tensor = tensor.squeeze(0)

    # Convert [-1, 1] -> [0, 1]
    tensor = (tensor + 1.0) / 2.0

    # Keep values in valid image range
    tensor = tensor.clamp(0.0, 1.0)

    # Convert CHW -> HWC
    image = tensor.permute(1, 2, 0).numpy()

    return image