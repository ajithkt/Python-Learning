import streamlit as st
from PIL import Image
from streamlit.runtime.uploaded_file_manager import UploadedFile

# Expander Button in which camera is hidden
with st.expander("Start Camera"):
    # Start the camera and get the input
    camera_image = st.camera_input("Camera")

if camera_image:
    # Create Pillow Image Instance
    img = Image.open(camera_image)
    # Convert the Pillow Image  to gray scale
    gray_scale_img = img.convert("L")
    # Render the gray scale image on the web page.
    st.image(gray_scale_img)