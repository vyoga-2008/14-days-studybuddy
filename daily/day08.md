# Day 08 – Document Loaders and Summarisation

## 1. What I Learned

- LangChain Document contains `page_content` and `metadata`.
- PyPDFLoader loads PDF pages.
- TextLoader loads text files.
- WebBaseLoader loads web page content.
- `load_all()` loads PDF and TXT files from a folder.

## 2. Summarisation Techniques

**Stuff Summarisation**
- Combines the input text into one prompt.
- Usually requires one LLM call.
- Suitable for smaller documents.

**Map-Reduce Summarisation**
- Splits large documents into chunks.
- Summarises each chunk separately.
- Combines the individual summaries.
- Suitable for larger documents.

## 3. Practical Work Completed

- Loaded PDF, web and text documents.
- Loaded 117 documents using `load_all()`.
- Implemented `summarise_chain()`.
- Integrated the "Summarise my notes" button into Streamlit.
- Successfully generated a summary in StudyBuddy.

## 4. What I Understood

Document loaders help extract information from different sources. Summarisation chains help convert large amounts of study material into shorter, understandable notes.

## 5. Challenges

- Some PDF pages contain only titles or table-of-contents information.
- Web loaders can extract navigation text along with useful content.
- Sending too much text in one prompt can exceed the model's context window.
- LLM-generated summaries need accuracy checks.