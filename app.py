from io import BytesIO

import streamlit as st
from PIL import Image, ImageOps, UnidentifiedImageError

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
    try:
        with Image.open(BytesIO(image_bytes)) as image:
            original_image = ImageOps.exif_transpose(image).convert("RGB")
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
        st.error("Could not read this image. Please upload a valid JPG or PNG.")
        st.stop()
    grayscale_image = convert_rgb_to_grayscale(original_image)

    original_column, grayscale_column = st.columns(2)
    with original_column:
        st.image(original_image, caption="Original image", width="stretch")
    with grayscale_column:
        st.image(grayscale_image, caption="Grayscale image", width="stretch")

    width, height = get_image_dimensions(original_image)
    brightness = calculate_average_grayscale_brightness(grayscale_image)
    png_buffer = BytesIO()
    Image.fromarray(grayscale_image).save(png_buffer, format="PNG")
    with st.container(border=True):
        st.subheader("Image summary")
        size_col, file_col = st.columns(2)
        size_col.metric("Dimensions", f"{width:,} x {height:,} px")
        file_col.metric("File size", f"{get_image_file_size(image_bytes):,} bytes")
        st.metric("Average grayscale brightness", f"{brightness:.2f} / 255")
        st.caption("Brightness describes the image only; it does not identify corrosion.")
        st.download_button("Download grayscale PNG", png_buffer.getvalue(), file_name="grayscale.png", mime="image/png")
st.divider()
st.subheader("Analysis status")
st.warning("AI classification is not yet connected. No corrosion prediction has been generated.")
st.caption(
    "This is a research prototype, not a clinical inspection or safety "
    "certification tool."
)
