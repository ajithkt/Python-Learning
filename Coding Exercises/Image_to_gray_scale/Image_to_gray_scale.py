import streamlit as st
from PIL import Image
from streamlit.runtime.uploaded_file_manager import UploadedFile

st.subheader("Color to Grayscale Converter")

uploaded_image = st.file_uploader("Upload Image")
# Expander Button in which camera is hidden
with st.expander("Start Camera"):
    # Start the camera and get the input
    camera_image = st.camera_input("Camera")

if uploaded_image:
    image_to_covert=uploaded_image
elif camera_image:
    image_to_covert = camera_image
else:
    image_to_covert = None

if image_to_covert:
    # Create Pillow Image Instance
    img = Image.open(image_to_covert)
    # Convert the Pillow Image  to gray scale
    gray_scale_img = img.convert("L")
    # Render the gray scale image on the web page.
    st.image(gray_scale_img)

