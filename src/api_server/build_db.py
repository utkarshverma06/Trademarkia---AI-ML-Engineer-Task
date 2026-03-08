import sys
import os
import pickle

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from load_documents import load_documents
from preprocess import clean_text
from embedding_model.embedder import Embedder
from vector_database.faiss_store import VectorStore

print("Loading documents...")
docs, categories = load_documents()

docs = [clean_text(d) for d in docs]

embedder = Embedder()
embeddings = embedder.embed_documents(docs)

dimension = len(embeddings[0])
vector_store = VectorStore(dimension)
vector_store.add(embeddings, docs)

with open("vector_db.pkl", "wb") as f:
    pickle.dump(vector_store, f)

print("Vector DB created!")