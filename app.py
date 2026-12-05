import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import base64
import mimetypes

st.set_page_config(
    page_title="Solo para vos",
    page_icon="♡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    header, footer, #MainMenu {
        display: none;
    }

    .stApp {
        background: #fff0f3;
    }

    .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }

    iframe {
        border: none;
        width: 100%;
        height: 100dvh;
    }
</style>
""", unsafe_allow_html=True)

carpeta = Path(__file__).resolve().parent

html = (carpeta / "index.html").read_text(
    encoding="utf-8-sig"
)

# Cargar todas las imagenes

imagenes = {}

for archivo in (carpeta / "bilder").iterdir():

    if archivo.suffix.lower() in [
        ".webp", ".jpg", ".jpeg", ".png"
    ]:

        tipo = mimetypes.guess_type(archivo.name)[0]

        datos = base64.b64encode(
            archivo.read_bytes()
        ).decode()

        imagen = f"data:{tipo};base64,{datos}"

        imagenes[archivo.name] = imagen

        html = html.replace(
            f"bilder/{archivo.name}",
            imagen
        )

# Cargar las fotos del slideshow

import json

html = html.replace(
    'img.src = `bilder/${numero}.webp`;',
    'img.src = imagenes[numero + ".webp"] || "";'
)

html = html.replace(
    'img.src = `bilder/${numero}.jpg`;',
    'img.src = imagenes[numero + ".jpg"] || "";'
)

html = html.replace(
    "<head>",
    "<head><script>const imagenes = "
    + json.dumps(imagenes)
    + ";</script>",
    1
)

components.html(
    html,
    height=1100,
    scrolling=True
)
