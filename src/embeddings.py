
from sentence_transformers import SentenceTransformer
from src.preprocessing import documents

# Load a pre-trained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Convert FAQ documents into numerical vectors
embeddings = model.encode(documents)

# Display results
print("Total Documents:", len(documents))
print("Embedding Shape:", embeddings.shape)

print("\nFirst Document Embedding:")
print(embeddings[0])
