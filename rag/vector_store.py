import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

# Load documents
def load_documents():
    with open("rag/documents.txt", "r", encoding="utf-8") as f:
        docs = f.read().split("\n")
    return [doc for doc in docs if doc.strip() != ""]


documents = load_documents()
embeddings = model.encode(documents)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))


def retrieve_context(query, top_k=3):
    query_embedding = model.encode([query])
    distances, indices = index.search(np.array(query_embedding), top_k)

    results = [documents[i] for i in indices[0]]
    return "\n".join(results)
