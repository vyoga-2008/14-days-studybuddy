
import numpy as np
from langchain_huggingface import HuggingFaceEmbeddings

# Load the embedding model
emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Six sentences: three related to AI, three unrelated
sentences = [
    "Artificial intelligence helps computers learn.",
    "Machine learning enables systems to learn from data.",
    "Deep learning is a subset of machine learning.",
    "I enjoy playing cricket.",
    "The weather is very sunny today.",
    "Cooking pasta is easy."
]

# Convert sentences into numerical vectors
vectors = emb.embed_documents(sentences)

print("Number of sentences:", len(sentences))
print("Vector dimensions:", len(vectors[0]))
print("\nFirst sentence embedding:")
print(vectors[0][:10])


# Calculate cosine similarity
def cosine(x, y):
    return np.dot(x, y) / (
        np.linalg.norm(x) * np.linalg.norm(y)
    )


# Compare every unique pair of sentences
print("\n--- COSINE SIMILARITY SCORES ---")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):

        score = cosine(vectors[i], vectors[j])

        print(f"\nSentence {i + 1}: {sentences[i]}")
        print(f"Sentence {j + 1}: {sentences[j]}")
        print(f"Similarity: {score:.4f}")
