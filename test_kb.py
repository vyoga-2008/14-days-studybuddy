from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings

# Load documents
docs = load_all("data")
print("Original documents:", len(docs))

# Split documents
chunks = split_docs(docs)
print("Total chunks:", len(chunks))

# Display first chunk
print("\nFirst chunk:")
print(chunks[0].page_content[:300])

# Load embedding model
emb = get_embeddings()
print("\nEmbedding model loaded successfully!")

# Generate embedding
vector = emb.embed_query("What are AI agents?")

print("Vector dimensions:", len(vector))
print("First 10 values:", vector[:10])