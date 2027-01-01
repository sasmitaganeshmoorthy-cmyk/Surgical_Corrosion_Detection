import cv2
import numpy as np
from PIL import Image


def convert_rgb_to_grayscale(rgb_image: Image.Image) -> np.ndarray:
    """Convert a PIL RGB image to a grayscale NumPy array."""
    image_array = np.array(rgb_image)
    return cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)


def get_image_dimensions(image: Image.Image) -> tuple[int, int]:
    """Return the image width and height in pixels."""
    return image.size


def calculate_average_grayscale_brightness(grayscale_image: np.ndarray) -> float:
    """Return the mean grayscale pixel value."""
    return float(np.mean(grayscale_image))


def get_image_file_size(image_bytes: bytes) -> int:
    """Return the size of image data in bytes."""
    return len(image_bytes)
