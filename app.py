import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Interactive Cube", layout="centered")

with open("interactive-cube.html", "r", encoding="utf-8") as f:
    cube_html = f.read()

components.html(cube_html, height=900, scrolling=False)
