
import faiss
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')
index = None
texts = []

def build_index(docs):
    global index, texts
    texts = docs
    embeddings = model.encode(docs)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)

def search(query, k=3):
    if index is None:
        return []
    q_emb = model.encode([query])
    D, I = index.search(q_emb, k)
    return [texts[i] for i in I[0] if i < len(texts)]
