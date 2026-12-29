# Day 9 – Document Chunking and Embeddings

## 1. What I learned

### Document Chunking
- Chunking divides large documents into smaller text pieces.
- Smaller pieces make information easier to search and retrieve.
- Used LangChain's `RecursiveCharacterTextSplitter`.

### Chunk Size and Overlap
- Chunk size determines the maximum target size of each chunk.
- Chunk overlap maintains shared information between consecutive chunks.
- Experimented with chunk sizes 300, 1000 and 2000 characters.
- Selected 1000 characters with 200 overlap as the starting configuration for StudyBuddy.

### Embeddings
- Embeddings convert text into numerical vectors.
- These vectors capture semantic meaning.
- Used Hugging Face's `all-MiniLM-L6-v2` model.
- Generated 384-dimensional embeddings.

### Cosine Similarity
- Measures the similarity in direction between two vectors.
- Used NumPy to calculate cosine similarity.
- Compared six sentences and calculated 15 unique pairs.

## 2. Chunking Experiment Results

| Chunk Size | Number of Chunks |
|---|---:|
| 300 | 1763 |
| 1000 | 277 |
| 2000 | 163 |

Chosen configuration:
- Chunk size: 1000
- Chunk overlap: 200

Reason: Provides a reasonable starting balance between contextual information and retrieval granularity.

## 3. Cosine Similarity Results

| Sentence Pair | Score |
|---|---:|
| Sentence 1 & 2 | 0.6031 |
| Sentence 1 & 3 | 0.4851 |
| Sentence 2 & 3 | 0.5642 |
| Sentence 1 & 4 | 0.1622 |
| Sentence 1 & 5 | -0.0643 |
| Sentence 1 & 6 | 0.1693 |
| Sentence 2 & 4 | 0.0980 |
| Sentence 2 & 5 | 0.0119 |
| Sentence 2 & 6 | 0.1492 |
| Sentence 3 & 4 | 0.0354 |
| Sentence 3 & 5 | -0.0503 |
| Sentence 3 & 6 | 0.1040 |
| Sentence 4 & 5 | 0.0913 |
| Sentence 4 & 6 | 0.0095 |
| Sentence 5 & 6 | 0.0573 |

## 4. Implementation

Created `studybuddy/kb.py` with:

- `split_docs(docs)`
- `get_embeddings()`

## 5. Libraries Used

- langchain-text-splitters
- langchain-huggingface
- sentence-transformers
- numpy

## 6. Key Takeaways

- Chunking makes document retrieval more manageable.
- Embeddings represent the semantic meaning of text numerically.
- Cosine similarity compares embedding vectors.
- Hugging Face provides pretrained embedding models that can run locally.

## 7. Challenges

- Installed the missing `sentence-transformers` dependency.
- Successfully downloaded and loaded the Hugging Face embedding model.
- Generated embeddings and calculated cosine similarity scores.