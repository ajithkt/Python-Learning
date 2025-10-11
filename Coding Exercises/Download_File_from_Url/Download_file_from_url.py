import requests

url = ("https://i.pinimg.com/1200x/c5/03/d0/c503d000e864a1d5977c5f7a58cdc5b7.jpg")
response = requests.get(url)

print(response.content)

with open("image.jpg", "wb") as file:
    file.write(response.content)