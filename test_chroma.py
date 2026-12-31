
from studybuddy.kb import build_index

store = build_index()

question = "What are AI agents?"

# Normal similarity search
print("\n--- NORMAL SIMILARITY SEARCH ---")

normal_results = store.similarity_search(
    question,
    k=4
)

for doc in normal_results:
    print("\nSource:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:200])


# MMR search
print("\n--- MMR SEARCH ---")

retriever = store.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 4,
        "fetch_k": 10
    }
)

mmr_results = retriever.invoke(question)

for doc in mmr_results:
    print("\nSource:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:200])
