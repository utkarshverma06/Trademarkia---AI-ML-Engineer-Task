import sys
import os
import pickle
from flask import Flask, render_template, request

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from embedding_model.embedder import Embedder

app = Flask(__name__)

print("Loading vector database...")
with open("vector_db.pkl", "rb") as f:
    vector_store = pickle.load(f)

embedder = Embedder()

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    query = ""

    if request.method == "POST":
        query = request.form["query"]
        query_embedding = embedder.embed_documents([query])[0]
        results = vector_store.search(query_embedding, k=5)

    return render_template("index.html", results=results, query=query)

if __name__ == "__main__":
    app.run(debug=True)