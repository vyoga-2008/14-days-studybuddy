
from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all

# Load our actual documents
docs = load_all("data")

print("Total documents:", len(docs))

# Experiment with three chunk sizes
for size in [300, 1000, 2000]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    print("\n--------------------------")
    print("CHUNK SIZE:", size)
    print("TOTAL CHUNKS:", len(chunks))

    # Display first three chunks
    for i, chunk in enumerate(chunks[:3]):
        print(f"\nChunk {i + 1}:")
        print(chunk.page_content)
        print("Characters:", len(chunk.page_content))
