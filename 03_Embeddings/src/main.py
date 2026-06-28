from sentence_transformers import SentenceTransformer

print("=" * 50)
print("EMBEDDINGS")
print("=" * 50)

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "Patient Name is John Smith",
    "Policy Number is POL12345",
    "Claim Amount is 45000"
]

embeddings = model.encode(sentences)

for sentence, embedding in zip(sentences, embeddings):

    print("\nSentence:")
    print(sentence)

    print("\nEmbedding Length:")
    print(len(embedding))

    print("\nFirst 10 Numbers:")
    print(embedding[:10])