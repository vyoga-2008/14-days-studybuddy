
import streamlit as st

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

from llm import get_llm
from chains import study_chain, make_flashcards, summarise_chain
from studybuddy.loaders import load_all
from studybuddy.rag import ask_question


# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy")
st.write("Your personal AI-powered study assistant!")


# =====================================
# 2. INITIALIZE LLM
# =====================================

llm = get_llm()


# =====================================
# 3. STUDYBUDDY PERSONA
# =====================================

persona = SystemMessage(
    content="""
    You are StudyBuddy, a friendly study assistant.

    Rules:
    1. Explain concepts in beginner-friendly language.
    2. Encourage learners.
    3. Give simple examples.
    4. Ask a check-your-understanding question
       at the end of explanations.
    5. Avoid unnecessarily complicated answers.
    """
)


# =====================================
# 4. SESSION STATE
# =====================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "rag_result" not in st.session_state:
    st.session_state.rag_result = None


# =====================================
# 5. SIDEBAR
# =====================================

st.sidebar.title("Study Tools")

topic = st.sidebar.text_input(
    "Enter a topic to study"
)


# Explain Button
if st.sidebar.button("Explain"):

    if topic.strip():

        with st.spinner("Preparing your explanation..."):

            result = study_chain.invoke({
                "level": "college",
                "topic": topic
            })

        st.subheader("📖 Revision Notes")
        st.write(result)

    else:
        st.sidebar.warning("Please enter a topic.")


# Summarise Notes Button
if st.sidebar.button("Summarise my notes"):

    with st.spinner("Loading and summarising your notes..."):

        documents = load_all("data")

        if documents:
            text = "\n\n".join(
                doc.page_content for doc in documents
            )

            summary = summarise_chain(text)

            st.subheader("Summary of Your Notes")
            st.write(summary)

        else:
            st.warning("No study documents found in the data folder.")


# Flashcards Button
if st.sidebar.button("Flashcards"):

    if topic.strip():

        with st.spinner("Creating flashcards..."):

            flashcards = make_flashcards(topic)

        st.subheader(f"📝 Flashcards: {flashcards.topic}")

        for i, card in enumerate(flashcards.cards, start=1):

            with st.expander(f"Card {i}: {card.question}"):
                st.write("**Answer:**", card.answer)

    else:
        st.sidebar.warning("Please enter a topic.")


# =====================================
# 6. ASK MY NOTES (RAG FEATURE)
# =====================================

st.divider()

st.subheader("📚 Ask My Notes")

st.write(
    "Ask questions about your uploaded study documents. "
    "StudyBuddy will retrieve relevant information from your notes."
)

question = st.text_input(
    "Enter your question",
    key="rag_question",
    placeholder="Example: What are the core components of an AI agent?"
)

if st.button("Get Answer from My Notes"):

    if question.strip():

        with st.spinner("Searching your notes and generating an answer..."):

            answer, sources = ask_question(question)

            st.session_state.rag_result = {
                "question": question,
                "answer": answer,
                "sources": sources
            }

    else:
        st.warning("Please enter a question.")


# Display RAG result
if st.session_state.rag_result:

    result = st.session_state.rag_result

    st.markdown("### 💡 Answer")

    st.write(result["answer"])

    with st.expander("📄 View Sources"):

        if result["sources"]:

            for source in result["sources"]:
                st.write(f"- {source}")

        else:
            st.write("No supporting sources displayed.")


# =====================================
# 7. DISPLAY CHAT HISTORY
# =====================================

st.divider()

st.subheader("💬 Chat with StudyBuddy")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# =====================================
# 8. CHAT INPUT
# =====================================

if prompt := st.chat_input("Ask me anything you are studying"):

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    # Convert stored messages into LangChain messages
    history = [persona]

    for message in st.session_state.messages:

        if message["role"] == "user":
            history.append(
                HumanMessage(content=message["content"])
            )

        else:
            history.append(
                AIMessage(content=message["content"])
            )

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("StudyBuddy is thinking..."):

            reply = llm.invoke(history)

        st.write(reply.content)

    # Save AI response
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply.content
    })
