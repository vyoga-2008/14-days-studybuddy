from langchain_community.document_loaders import PyPDFLoader

# Load the PDF
loader = PyPDFLoader("data/document2.pdf")

# Extract pages as LangChain Documents
pdf_pages = loader.load()

# Display the number of pages
print("Total pages:", len(pdf_pages))

# Display metadata of the first page
print("\nFirst page metadata:")
print(pdf_pages[0].metadata)

# Display the first 500 characters
print("\nExtracted text:")
print(pdf_pages[0].page_content[:500])

from langchain_community.document_loaders import WebBaseLoader

# Load a web page
loader = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Large_language_model"
)

web_docs = loader.load()

print("\n--- WEB PAGE RESULTS ---")

print("Total documents:", len(web_docs))

print("\nMetadata:")
print(web_docs[0].metadata)

print("\nExtracted text:")
print(web_docs[0].page_content[:500])

from langchain_community.document_loaders import TextLoader

# Load the text file
loader = TextLoader("data/day08_sample.txt")

text_docs = loader.load()

print("\n--- TEXT FILE RESULTS ---")
print("Total documents:", len(text_docs))

print("\nMetadata:")
print(text_docs[0].metadata)

print("\nExtracted text:")
print(text_docs[0].page_content)

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from llm import get_llm

# Create summarisation prompt
prompt = ChatPromptTemplate.from_template(
    "Summarise the following content for a beginner "
    "in 5 bullet points:\n\n{text}"
)

# Create summarisation chain
summarise = prompt | get_llm() | StrOutputParser()

# Summarise the web page
web_summary = summarise.invoke({
    "text": web_docs[0].page_content[:8000]
})

print("\n--- STUFF SUMMARY ---")
print(web_summary)

from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1. Split PDF into smaller chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=3000,
    chunk_overlap=200
)

chunks = splitter.split_documents(pdf_pages)

print("\nTotal chunks:", len(chunks))

# 2. MAP: Summarise each chunk
map_prompt = ChatPromptTemplate.from_template(
    "Summarise this content in 3 bullet points:\n\n{text}"
)

map_chain = map_prompt | get_llm() | StrOutputParser()

chunk_summaries = []

for chunk in chunks:
    summary = map_chain.invoke({
        "text": chunk.page_content
    })
    chunk_summaries.append(summary)

# 3. REDUCE: Combine all summaries
reduce_prompt = ChatPromptTemplate.from_template(
    "Combine these summaries into one clear summary "
    "for a beginner:\n\n{text}"
)

reduce_chain = reduce_prompt | get_llm() | StrOutputParser()

final_summary = reduce_chain.invoke({
    "text": "\n\n".join(chunk_summaries)
})

print("\n--- MAP REDUCE SUMMARY ---")
print(final_summary)