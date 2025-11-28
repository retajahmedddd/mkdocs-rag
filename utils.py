import re
from typing import List, Tuple, Dict
import tiktoken

def clean_markdown(text: str) -> str:
    # Remove YAML front matter
    text = re.sub(r'^---[\s\S]*?---\n', '', text)
    # Normalize whitespace
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()

def split_tokens_into_chunks(text: str, chunk_tokens: int=500, overlap: int=100, model_name: str='gpt2') -> List[Dict]:
    """Split text into token-based chunks with overlap. Returns list of dicts with 'text' and 'meta'."""
    enc = tiktoken.get_encoding(model_name)
    tokens = enc.encode(text)
    chunks = []
    start = 0
    N = len(tokens)
    while start < N:
        end = min(start + chunk_tokens, N)
        chunk_tokens_list = tokens[start:end]
        chunk_text = enc.decode(chunk_tokens_list)
        chunks.append({'text': chunk_text, 'start_token': start, 'end_token': end})
        start = end - overlap
        if start < 0:
            start = 0
    return chunks
