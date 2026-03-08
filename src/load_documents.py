import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "dataset", "20_newsgroups")

def load_documents():
    docs = []
    categories = []

    for category in os.listdir(DATA_DIR):
        category_path = os.path.join(DATA_DIR, category)
        if os.path.isdir(category_path):
            for file in os.listdir(category_path):
                file_path = os.path.join(category_path, file)
                with open(file_path, "r", encoding="utf-8") as f:
                    docs.append(f.read())
                    categories.append(category)

    return docs, categories