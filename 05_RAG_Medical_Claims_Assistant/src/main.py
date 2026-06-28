from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import ollama

print("=" * 50)
print("RAG MEDICAL CLAIMS ASSISTANT")
print("=" * 50)

# Step 1 - Load Embedding Model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Step 2 - Medical Documents
documents = [
    "Patient Name John Smith Policy Number POL12345 Hospital Apollo Claim Amount 45000",

    "Patient Name David Policy Number POL56789 Hospital Fortis Claim Amount 67000",

    "Patient Name Alice Policy Number POL99999 Hospital MGM Claim Amount 55000"
]

# Step 3 - Convert Documents into Embeddings
embeddings = model.encode(documents)

# Step 4 - Create FAISS Vector Database
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

# Step 5 - Store Embeddings
index.add(np.array(embeddings))

# Step 6 - User Question
question = input("Ask your Question : ")

# Step 7 - Convert Question into Embedding
question_embedding = model.encode([question])

# Step 8 - Search Similar Document
distance, position = index.search(
    np.array(question_embedding),
    k=1
)

context = documents[position[0][0]]

print("\nRetrieved Context:")
print(context)

# Step 9 - Prompt
prompt = f"""
Answer only from the context.

Context:
{context}

Question:
{question}
"""

print("\nPrompt Ready")

# Step 10 - Send Prompt to LLM
response = ollama.chat(
    model="llama3",
    messages=[
        {
            "role":"user",
            "content":prompt
        }
    ]
)

print("\nFinal Answer\n")

print(response["message"]["content"])