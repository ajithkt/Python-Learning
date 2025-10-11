import streamlit as st
import requests

API_KEY = "gMTRLdR0pGeskcNRbYDmZxeYTV80kzJm3gPzIHFj"
response = requests.get(f"https://api.nasa.gov/planetary/apod?api_key={API_KEY}")

data = response.json()

print(data)

title = data['title']
image = data['hdurl']
description = data['explanation']

# Download Image if needed
image_response = requests.get(image)
with open("image.jpg", "wb") as file:
    file.write(image_response.content)

st.title(title + "\n")
st.image(image + "\n")
st.text(description)