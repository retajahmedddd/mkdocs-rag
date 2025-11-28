# Deliverables — Choices & Explanations

## 1) Selected chunking method and reason
**Method:** Token-based sliding window with overlap (e.g., 500 tokens chunk size, 100 tokens overlap).
**Reason:** Token-based chunking aligns with embedding model input limits and LLM tokenization behavior, preserves semantic coherence, and overlap ensures context continuity across chunk boundaries.

## 2) Chunks cleaning method
- Remove or normalize YAML front matter.
- Strip long code blocks if they are not needed for the specific retrieval purpose; alternatively keep code blocks but tag them as `code`.
- Remove binary or non-textual content and excessive whitespace.
- Normalize headings and record file path + heading as metadata for provenance.

## 3) Selected Embedding model
- **Primary (cloud)**: `text-embedding-3-small` or `text-embedding-3-large` (OpenAI) — good quality, broad coverage.
- **Local alternative**: Sentence-Transformers (e.g., `all-MiniLM-L6-v2`) for offline usage.
**Reason:** Balance between quality and cost. Provide code for both.

## 4) Used Vector DB
- **Primary**: ChromaDB (persistent, easy to run locally).
- **Optional**: FAISS (efficient for large-scale on-disk vectors).
**Reason:** Chroma integrates well and is easy for students to run. FAISS is presented as an alternative for more control.

## 5) Sample questions and provided context (examples)
- Q: "How do I install MkDocs and build documentation?"
  - Context returned: snippets from `installation` section and `mkdocs serve` usage.
- Q: "How do I configure the theme in mkdocs.yml?"
  - Context returned: heading sections from `configuration` and examples of `mkdocs.yml`.
- Q: "What command builds static files for deployment?"
  - Context returned: `mkdocs build` explanation, default `site_dir`, and deployment notes.

## Bonus
- Multimodal embedding: mention adding image alt text and captions to be embedded alongside text; tools such as OpenAI's multimodal embeddings can be plugged in if available.
- A Streamlit app is included to run queries locally.

