from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

print("=" * 50)
print("VECTOR DATABASE - FAISS SEARCH")
print("=" * 50)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Documents
documents = [
    "Patient Name John Smith Policy Number POL12345",
    "Patient Name David Policy Number POL56789",
    "Patient Name Alice Policy Number POL99999"
]

# Convert documents to vectors
embeddings = model.encode(documents)

# Create FAISS Index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

# Store vectors
index.add(np.array(embeddings))

print("Documents Stored :", index.ntotal)

# User Question
question = "What is the policy number of John Smith?"

# Convert question to vector
question_embedding = model.encode([question])

# Search similar document
distance, position = index.search(np.array(question_embedding), k=1)

print("\nBest Match Position :", position[0][0])

print("\nRetrieved Document :")
print(documents[position[0][0]])