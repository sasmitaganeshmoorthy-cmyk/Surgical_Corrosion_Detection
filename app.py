from io import BytesIO

import streamlit as st
from PIL import Image

from utils.image_processing import (
    calculate_average_grayscale_brightness,
    convert_rgb_to_grayscale,
    get_image_dimensions,
    get_image_file_size,
)

st.set_page_config(page_title="Surgical Instrument Inspection")
st.title("Surgical Instrument Corrosion Detection")

uploaded_file = st.file_uploader(
    "Upload a surgical instrument image",
    type=["jpg", "jpeg", "png"],
)

if uploaded_file is not None:
    image_bytes = uploaded_file.getvalue()
    original_image = Image.open(BytesIO(image_bytes)).convert("RGB")
    grayscale_image = convert_rgb_to_grayscale(original_image)

    original_column, grayscale_column = st.columns(2)
    with original_column:
        st.image(original_image, caption="Original image", use_container_width=True)
    with grayscale_column:
        st.image(grayscale_image, caption="Grayscale image", use_container_width=True)

    width, height = get_image_dimensions(original_image)
    st.write(f"Image width: {width} pixels")
    st.write(f"Image height: {height} pixels")
    st.write(f"File size: {get_image_file_size(image_bytes):,} bytes")
    brightness = calculate_average_grayscale_brightness(grayscale_image)
    st.write(f"Average grayscale brightness: {brightness:.2f}")

st.warning("AI classification is not yet connected.")
st.caption(
    "This is a research prototype, not a clinical inspection or safety "
    "certification tool."
)
