from pathlib import Path
import base64
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title='Affori Fashion', layout='wide', initial_sidebar_state='collapsed')
st.markdown('''<style>header[data-testid="stHeader"]{display:none} .block-container{padding:0!important;max-width:100%!important} iframe{display:block;border:0!important;height:100vh!important} [data-testid="stMainBlockContainer"]{padding:0!important}</style>''', unsafe_allow_html=True)
root = Path(__file__).resolve().parent
html = (root / 'index.html').read_text(encoding='utf-8')
logo = base64.b64encode((root / 'logo.png').read_bytes()).decode('ascii')
html = html.replace('src="logo.png"', 'src="data:image/png;base64,' + logo + '"')
components.html(html, height=900, scrolling=True)
