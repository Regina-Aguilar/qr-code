import streamlit as st
import qrcode
from PIL import Image

st.title("QR Code Generator")

data = st.text_input("Enter text or URL", "Python is fun")

if data:
    img = qrcode.make(data)
    img.save("MyQRCode1.jpg")
    img = Image.open("MyQRCode1.jpg")
    st.image(img, caption="Generated QR Code")
