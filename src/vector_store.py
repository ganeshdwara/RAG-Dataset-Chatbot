
import faiss
import numpy as np
from src.embeddings import embeddings

# Convert embeddings into float32 format
embeddings = np.array(embeddings).astype("float32")

# Get embedding dimensions
dimension = embeddings.shape[1]

# Create FAISS index
index = faiss.IndexFlatL2(dimension)

# Add embeddings to FAISS
index.add(embeddings)

# Display index information
print("FAISS index created successfully!")
print("Total vectors stored:", index.ntotal)
print("Vector dimensions:", dimension)
