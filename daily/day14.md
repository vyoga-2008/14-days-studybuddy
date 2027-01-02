# Day 14 – Production-Grade RAG Using NVIDIA NIMs

## 1. NVIDIA NIM

- NVIDIA NIM stands for NVIDIA Inference Microservices.
- Provides optimized AI model inference through APIs.
- Supports OpenAI-compatible endpoints.
- Can be accessed through NVIDIA Build or self-hosted containers.

## 2. Production RAG Architecture

RAG consists of two separate pipelines.

**Ingestion Pipeline:**
1. Load PDF documents.
2. Split documents into smaller chunks.
3. Generate embeddings.
4. Store embeddings and metadata in a persistent Vector Database.
5. Avoid duplicate document insertion.

**Retrieval and Generation Pipeline:**
1. Receive the user's question.
2. Retrieve relevant document chunks.
3. Pass retrieved context to the AI Agent.
4. Generate a grounded answer with source citations.

## 3. Persistent Vector Databases

- **Qdrant:** Stores and retrieves vector embeddings using collections.
- **Pinecone:** Managed Vector Database.
- **Simple Vector Store:** In-memory storage for experiments.

Important concepts:
- Collections
- Metadata
- Embeddings
- Document chunking
- Duplicate prevention

**Chunking configuration:**
- Chunk size: 1000
- Chunk overlap: 200

## 4. NVIDIA NIM Integration

- Base URL: `https://integrate.api.nvidia.com/v1`
- API key: NVIDIA key starting with `nvapi-`.
- Model: `meta/llama-3.3-70b-instruct`.

The NVIDIA Nemotron Chat Model connects to the n8n AI Agent to generate responses.

## 5. Vector Store as an AI Agent Tool

Using **Retrieve Documents (As Tool for AI Agent)** allows the agent to search the Vector Database when answering questions.

- The agent retrieves relevant document chunks.
- Metadata helps identify document sources.
- Retrieved passages provide context for answers.

## 6. Grounding and Fallback

Grounding ensures answers are based on retrieved documents rather than unsupported assumptions.

If the answer is unavailable, the agent must respond:

"I could not find this in your study notes."

## 7. Workflow Architecture

**Ingestion Workflow:**

```text
Form Trigger
     ↓
Default Data Loader
     ↓
Text Splitter (1000 / 200)
     ↓
Embeddings
     ↓
Qdrant / Pinecone
```

**RAG Agent Workflow:**

```text
Chat Trigger
     ↓
AI Agent
     ├── NVIDIA Nemotron Chat Model
     ├── Simple Memory
     └── Vector Store Tool
```

## 8. Testing

- Test three questions from the uploaded study notes.
- Test one unrelated question.
- Verify retrieved information and source citations.
- Check the "I don't know" fallback.

## Key Takeaways

- Understood NVIDIA NIM.
- Learned ingestion and retrieval pipelines.
- Explored persistent Vector Databases.
- Understood chunking, embeddings and metadata.
- Learned NVIDIA Nemotron integration.
- Understood grounding and fallback mechanisms.

**Project Version: StudyBuddy v1.0**