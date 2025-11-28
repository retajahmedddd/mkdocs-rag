# Minimal Streamlit RAG UI
# Run: streamlit run app_streamlit.py

import streamlit as st
import os
from typing import List

st.set_page_config(page_title='MkDocs RAG', layout='centered')

st.title('MkDocs RAG — Demo')

query = st.text_input('Ask a question about MkDocs', '')

backend = st.selectbox('Vector DB backend', ['chroma', 'faiss'])

if st.button('Search') and query.strip():
    st.write('Query:', query)
    st.info('This demo expects a vector DB already created by ingest.py. The app will show a placeholder response.')

    # Placeholder: in real usage, load chroma collection, get nearest neighbors and feed to LLM.
    st.write('---')
    st.subheader('Retrieved context (example)')
    st.write('* Example chunk from `mkdocs.yml` configuration explaining the `theme` option.')
    st.write('* Example snippet about `mkdocs build` and `mkdocs serve` usage.')
    st.subheader('Answer (example)')
    st.write('To build static files use `mkdocs build`. For local preview during development, use `mkdocs serve`. For theme configuration, edit `mkdocs.yml` under `theme:` and set `name:` or supply custom theme dir.')
