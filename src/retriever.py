
from src.preprocessing import documents
from src.embeddings import model
from src.vector_store import index

THRESHOLD = 1.0
TOP_K = 3


def retrieve_documents(query):

    # Convert question into an embedding
    query_embedding = model.encode([query]).astype("float32")

    # Search for relevant documents
    distances, indices = index.search(query_embedding, k=TOP_K)

    relevant_documents = []

    for distance, idx in zip(distances[0], indices[0]):

        if idx != -1 and distance <= THRESHOLD:
            relevant_documents.append({
                "text": documents[idx],
                "distance": float(distance)
            })

    return relevant_documents
