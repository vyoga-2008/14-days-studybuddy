# Day 11 – Retrieval-Augmented Generation (RAG)

## 🎯 Objective

Build a Retrieval-Augmented Generation (RAG) system that answers questions using my uploaded study documents instead of relying only on the LLM's pretrained knowledge.

Integrate the RAG system into the StudyBuddy Streamlit application through an **Ask My Notes** feature.

---

## 1. What is RAG?

Retrieval-Augmented Generation (RAG) is a technique that combines information retrieval with Large Language Models (LLMs).

Instead of depending only on the model's pretrained knowledge, RAG retrieves relevant information from an external knowledge base and provides it to the LLM as context.

### Three main steps

1. **Retrieve:** Find relevant document chunks based on the user's question.
2. **Augment:** Add the retrieved information to the prompt as context.
3. **Generate:** The LLM generates an answer using the provided context.

### RAG workflow

User Question → Retriever → Relevant Document Chunks → Context Augmentation → LLM → Answer with Sources

---

## 2. Closed-Book vs Open-Book Question Answering

| Closed-Book | Open-Book (RAG) |
|---|---|
| Uses pretrained knowledge. | Uses retrieved external documents. |
| Does not retrieve documents. | Retrieves relevant document chunks. |
| May generate unsupported answers. | Can ground answers in provided context. |
| Knowledge depends on model training. | Can use updated external knowledge. |

---

## 3. Implemented RAG System

Created:

`studybuddy/rag.py`

### Main components

- **Retriever:** Retrieves the four most relevant document chunks.
- **LLM:** Uses Groq for answer generation.
- **Prompt Template:** Instructs the model to answer only from retrieved context.
- **Output Parser:** Extracts the generated text.
- **Source Extraction:** Displays document names and page numbers.

### Retrieval Configuration

```python
retriever = get_retriever(k=4)
```

The retriever fetches the four most similar document chunks for each question.

### Important RAG Instructions

The prompt instructs the LLM to:

1. Answer only using the provided context.
2. Never guess or make assumptions.
3. Avoid inventing facts or product names.
4. Preserve exact organization and product names.
5. Return exactly:

`I don't know from these notes.`

when the context does not contain the answer.

---

## 4. Source Formatting

Retrieved documents contain metadata such as:

- Source filename
- Page number
- Document content

The `format_docs()` function combines the retrieved chunks and includes their source information in the context.

The source extraction logic:

- Collects document filenames and page numbers.
- Converts zero-based page metadata to human-friendly page numbering.
- Avoids duplicate filename-page references.

---

## 5. Streamlit Integration

Integrated the RAG functionality into the existing StudyBuddy application.

Updated:

`app.py`

Added the import:

```python
from studybuddy.rag import ask_question
```

### New Feature: Ask My Notes

Users can now:

1. Enter a question about uploaded documents.
2. Retrieve relevant document chunks.
3. Generate an answer using the retrieved context.
4. View the document names and page numbers in an expandable section.

The existing features remain available:

- Explain
- Summarise My Notes
- Flashcards
- Chat with StudyBuddy

### Difference Between the Two Chat Modes

| Ask My Notes | Normal Chat |
|---|---|
| Uses RAG. | Uses the LLM directly. |
| Retrieves information from PDFs. | Does not retrieve PDF content. |
| Answers using retrieved context. | Can use pretrained knowledge. |
| Has source references. | Does not provide document citations. |

---

## 6. Testing and Results

Tested the RAG system with seven questions.

| No. | Test Question | Expected Result | Status |
|---|---|---|---|
| 1 | Define an AI agent and explain how it works. | Answer from notes | PASS |
| 2 | What are the core components of an AI agent? | Answer from notes | PASS |
| 3 | What is the purpose of orchestration in AI agents? | Answer from notes | PASS |
| 4 | What is Retrieval-Augmented Generation (RAG)? | Answer from notes | PASS |
| 5 | What is the Agent Development Kit (ADK)? | Answer from notes | PASS |
| 6 | What is the capital of Japan? | Refuse unsupported question | PASS |
| 7 | Who won the FIFA World Cup in 1998? | Refuse unsupported question | PASS |

### Important Test Observations

**Answerable question:**

Question: What is the purpose of orchestration in AI agents?

Result: The system correctly explained that orchestration acts as the agent's operational core, planning which tools to use, in what order, and how to combine their outputs.

**Unanswerable question:**

Question: What is the capital of Japan?

Result:

`I don't know from these notes.`

The system correctly refused to provide an answer unsupported by the retrieved context.

---

## 7. Retrieval Optimization

Initially, the retriever fetched eight document chunks.

After testing, reduced the retrieval size to four chunks.

| Configuration | Retrieved Chunks |
|---|---:|
| Initial | 8 |
| Updated | 4 |

### Benefits

- Reduces the amount of context sent to the LLM.
- Helps reduce potentially irrelevant information.
- Can reduce unnecessary token usage.
- Makes source lists shorter.

Also improved source display by converting zero-based page numbers and removing duplicate source-page references.

Note: Retrieving fewer chunks does not automatically guarantee better relevance.

---

## 8. Key Concepts Learned

- Retrieval-Augmented Generation (RAG)
- Closed-book and open-book question answering
- Semantic search
- Context augmentation
- Grounded generation
- Hallucination reduction
- Source attribution
- Document metadata
- Prompt engineering
- Streamlit integration
- Retrieval optimization

---

## 9. Day 11 Outcome

Successfully implemented a document-based question-answering system in StudyBuddy.

The application can retrieve relevant information from uploaded PDFs, generate answers using Groq, display source references, and refuse questions that are not supported by the retrieved context.

### Final Features

- Document-based question answering
- Semantic document retrieval
- Context-grounded generation
- Source and page references
- Unsupported-question handling
- Streamlit Ask My Notes interface
- Reduced retrieval size from 8 to 4 chunks

### Future Improvement

- Build an automated RAG evaluation script.
- Improve retrieval relevance.
- Evaluate answer faithfulness and correctness.
- Improve source attribution to show only genuinely supporting passages.

---

**Day 11 Status: RAG implementation and Streamlit integration completed.** 🎉