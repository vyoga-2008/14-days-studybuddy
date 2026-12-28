
import streamlit as st

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)
from llm import get_llm
from chains import study_chain, make_flashcards, summarise_chain
from studybuddy.loaders import load_all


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
# 6. DISPLAY CHAT HISTORY
# =====================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# =====================================
# 7. CHAT INPUT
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
