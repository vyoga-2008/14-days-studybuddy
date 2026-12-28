
from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from llm import get_llm


# Step 1: Initialize LLM
llm = get_llm()


# Step 2: Define StudyBuddy Persona
persona = SystemMessage(
    content="""
    You are StudyBuddy, a friendly study assistant.

    Rules:
    1. Explain concepts in beginner-friendly language.
    2. Encourage learners.
    3. Give simple examples.
    4. Ask a check-your-understanding question
       at the end of explanations.
    5. Do not give unnecessarily complicated answers.
    """
)


# Step 3: Create Chat Function
def chat(history, user_text):

    # Add user's message to history
    history.append(HumanMessage(content=user_text))

    # Send conversation history to LLM
    reply = llm.invoke(history)

    # Save AI response
    history.append(reply)

    # Keep system message + last 4 messages
    history = [history[0]] + history[-4:]

    return reply.content, history


# Step 4: Initialize Conversation History
history = [persona]


# Step 5: Create Terminal Chat Loop
print("\n===== STUDYBUDDY CHAT =====")
print("Type 'exit' or 'quit' to stop.\n")

while True:

    user_text = input("You: ")

    if user_text.lower().strip() in {"exit", "quit"}:
        print("StudyBuddy: Keep learning! See you again!")
        break

    if not user_text.strip():
        print("Please enter a message.")
        continue

    try:
        response, history = chat(history, user_text)

        print("\nStudyBuddy:", response)
        print()

    except Exception as e:
        print("Error:", e)
