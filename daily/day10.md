# Day 10 – Vector Databases and Semantic Search

## Concepts Learned
- Vector databases and ChromaDB
- Semantic search
- Embeddings and persistent storage
- Similarity search
- Maximum Marginal Relevance (MMR)
- Retrievers and `k` parameter

## Implementation
- Installed `langchain-chroma`.
- Created a persistent ChromaDB vector store.
- Stored 277 document chunks.
- Implemented `build_index()`.
- Implemented `get_retriever()`.
- Tested similarity search and MMR.
- Compared retrieval with k=2 and k=6.

## Experiments
- Tested five questions using semantic search.
- Compared normal similarity search with MMR.
- Tested retriever using `retriever.invoke()`.

## Key Learning
Semantic search retrieves information based on meaning rather than exact keywords. MMR helps retrieve diverse results and reduce repetitive chunks.

A retriever accepts a question and returns relevant document chunks from the vector database.

## Observation
Increasing k provides more results, but not every retrieved chunk is useful. MMR provides more varied results than normal similarity search.

## Status
Day 10 completed – Vector Database and Retrieval.