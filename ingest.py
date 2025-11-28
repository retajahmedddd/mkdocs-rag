# ingest.py
# Usage examples:
# python ingest.py --repo https://github.com/mkdocs/mkdocs --use-chroma --embedding sbert

import os
import argparse
import tempfile
import shutil
import glob
import json
from pathlib import Path
import requests
from markdown2 import markdown
from utils import clean_markdown, split_tokens_into_chunks

def download_repo_as_zip(repo_url: str, target_dir: str):
    # Convert github url to zip download
    if repo_url.endswith('/'):
        repo_url = repo_url[:-1]
    if repo_url.startswith('https://github.com/'):
        parts = repo_url.replace('https://github.com/', '').split('/')
        user, repo = parts[0], parts[1]
        branch = parts[3] if len(parts) > 3 else 'master'
        zip_url = f'https://github.com/{user}/{repo}/archive/refs/heads/{branch}.zip'
        print('Downloading', zip_url)
        r = requests.get(zip_url, stream=True)
        tmp = tempfile.mkdtemp()
        zip_path = os.path.join(tmp, 'repo.zip')
        with open(zip_path, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
        shutil.unpack_archive(zip_path, target_dir)
        print('Unpacked to', target_dir)
    else:
        raise ValueError('Only github repos supported by this simple downloader.')

def gather_markdown_files(root_dir: str):
    md_files = []
    for ext in ('*.md', '*.markdown'):
        md_files.extend(Path(root_dir).rglob(ext))
    return md_files

def simple_embed_texts(texts, method='sbert', openai_api_key=None):
    if method == 'sbert':
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer('all-MiniLM-L6-v2')
        embs = model.encode(texts, show_progress_bar=True, convert_to_numpy=True)
        return embs
    elif method == 'openai':
        import openai
        openai.api_key = openai_api_key or os.environ.get('OPENAI_API_KEY')
        embs = []
        batch = []
        for t in texts:
            resp = openai.Embedding.create(model='text-embedding-3-small', input=t)
            embs.append(resp['data'][0]['embedding'])
        return embs
    else:
        raise ValueError('Unknown embedding method')

def persist_with_chroma(documents, embeddings, persist_dir='./chroma_db'):
    import chromadb
    client = chromadb.Client()
    collection = client.create_collection(name='mkdocs_docs')
    # store metadata and embeddings
    for i, doc in enumerate(documents):
        collection.add(documents=[doc['text']], embeddings=[embeddings[i].tolist() if hasattr(embeddings[i], 'tolist') else embeddings[i]], metadatas=[doc.get('meta', {})], ids=[str(i)])
    # Optionally, set persist options if using chroma server or local persistence
    print('Persisted', len(documents), 'documents to Chroma')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True)
    parser.add_argument('--use-chroma', action='store_true')
    parser.add_argument('--embedding', default='sbert', choices=['sbert', 'openai'])
    parser.add_argument('--chunk-tokens', type=int, default=500)
    parser.add_argument('--overlap', type=int, default=100)
    parser.add_argument('--persist-dir', default='./chroma_db')
    args = parser.parse_args()

    target = tempfile.mkdtemp()
    download_repo_as_zip(args.repo, target)
    # find top-level folder created after unpacking
    entries = list(Path(target).iterdir())
    if len(entries) == 1 and entries[0].is_dir():
        repo_root = entries[0]
    else:
        repo_root = Path(target)

    md_files = gather_markdown_files(repo_root)
    print('Found', len(md_files), 'markdown files (searching recursively).')

    documents = []
    for p in md_files:
        try:
            t = p.read_text(encoding='utf-8')
        except Exception:
            t = p.read_text(encoding='latin-1')
        cleaned = clean_markdown(t)
        chunks = split_tokens_into_chunks(cleaned, chunk_tokens=args.chunk_tokens, overlap=args.overlap)
        for i,c in enumerate(chunks):
            documents.append({'text': c['text'], 'meta': {'source': str(p), 'chunk_index': i}})
    print('Created', len(documents), 'chunks.')

    # embeddings
    texts = [d['text'] for d in documents]
    embeddings = simple_embed_texts(texts, method=args.embedding)

    # persistence
    if args.use_chroma:
        persist_with_chroma(documents, embeddings, persist_dir=args.persist_dir)
    else:
        print('No persistence backend chosen. You can choose --use-chroma.')

if __name__ == '__main__':
    main()
