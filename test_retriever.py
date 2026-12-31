from studybuddy.kb import get_retriever

retriever = get_retriever(k=4)

question = "What are AI agents?"

results = retriever.invoke(question)

for doc in results:
    print("\nSource:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:200])