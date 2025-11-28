# MkDocs RAG — Assignment Solution

This repository contains a Retrieval-Augmented Generation (RAG) pipeline built to help users ask questions about **MkDocs** documentation (the public repo: https://github.com/mkdocs/mkdocs).

## What's included
- `deliverables.md` — detailed choices and reasoning (chunking, cleaning, embedding model, vector DB, sample Q&A).
- `utils.py` — chunking and cleaning utilities.
- `ingest.py` — script to download the MkDocs repo docs (or point to local docs), chunk, embed, and store vectors.
- `app_streamlit.py` — a simple Streamlit app that queries the vector DB and uses an LLM for answers (pluggable).
- `requirements.txt` — Python dependencies.
- `sample_questions.txt` — example user questions.
- `run_instructions.txt` — how to run locally / deploy.

## Notes
- The code is written to be flexible: supports OpenAI embeddings or local `sentence-transformers`.
- Vectorstores supported: Chroma (recommended) and FAISS (optional).
- The Streamlit app is minimal and intended as a starting point.
