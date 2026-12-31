
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from llm import get_llm
from studybuddy.kb import get_retriever


# =====================================
# 1. CREATE RETRIEVER
# =====================================

retriever = get_retriever(k=4)


# =====================================
# 2. CREATE LLM
# =====================================

llm = get_llm(provider="groq")


# =====================================
# 3. CREATE RAG PROMPT
# =====================================

rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a document-based question-answering assistant.

        Follow these rules carefully:

        1. Answer ONLY using the provided context.
        2. Never use your pretrained knowledge.
        3. Do not guess or make assumptions.
        4. Do not invent facts, examples, organizations, or products.
        5. Preserve the exact organization and product names
           mentioned in the context.
        6. If the context does not clearly contain the answer,
           respond exactly:
           "I don't know from these notes."
        7. Keep your answer simple and concise.
        8. Do not add information that is not supported by the context.

        Important:
        The context may contain information from multiple documents.
        Carefully read it before answering.
        Do not confuse similarly named tools or organizations.

        Context:
        {context}
        """
    ),
    ("human", "{question}")
])


# =====================================
# 4. FORMAT RETRIEVED DOCUMENTS
# =====================================

def format_docs(docs):

    return "\n\n".join(
        f"[Source: {doc.metadata.get('source')}, "
        f"Page: {doc.metadata.get('page', '-')}] \n"
        f"{doc.page_content}"
        for doc in docs
    )


# =====================================
# 5. CREATE OUTPUT PARSER
# =====================================

output_parser = StrOutputParser()


# =====================================
# 6. ASK QUESTION
# =====================================

def ask_question(question):

    # Retrieve relevant document chunks
    docs = retriever.invoke(question)

    if not docs:
        return "I don't know from these notes.", []

    # Convert retrieved documents into context
    context = format_docs(docs)

    # Debugging: inspect retrieved context for ADK
    if "agent development kit" in question.lower():

        print("\n--- RETRIEVED CONTEXT FOR ADK ---")
        print(context)
        print("\n--- END OF ADK CONTEXT ---")

    # Prepare prompt
    prompt_value = rag_prompt.invoke({
        "context": context,
        "question": question
    })

    # Generate response
    response = llm.invoke(prompt_value)

    answer = output_parser.invoke(response).strip()

    # Handle unsupported questions
    if answer.lower().startswith(
        "i don't know from these notes"
    ):
        return "I don't know from these notes.", []

    # =================================
    # 7. EXTRACT SOURCES
    # =================================

    sources = []

    for doc in docs:

        source = doc.metadata.get("source")
        page = doc.metadata.get("page", "-")

        # Convert zero-based page number to normal numbering
        if isinstance(page, int):
            page = page + 1

        citation = f"{source}, Page: {page}"

        # Avoid duplicate source references
        if citation not in sources:
            sources.append(citation)

    return answer, sources


# =====================================
# 8. TEST RAG
# =====================================

if __name__ == "__main__":

    questions = [
        "Define an AI agent and explain how it works.",
        "What are the core components of an AI agent?",
        "What is the purpose of orchestration in AI agents?",
        "What is Retrieval-Augmented Generation (RAG)?",
        "What is the Agent Development Kit (ADK)?",
        "What is the capital of Japan?",
        "Who won the FIFA World Cup in 1998?"
    ]

    for question in questions:

        print("\n" + "=" * 60)
        print("QUESTION:", question)
        print("=" * 60)

        answer, sources = ask_question(question)

        print("\n--- RAG ANSWER ---")
        print(answer)

        print("\n--- SOURCES ---")

        if sources:

            for source in sources:
                print(source)

        else:
            print("No supporting sources displayed.")
