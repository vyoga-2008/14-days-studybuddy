
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.messages import SystemMessage, HumanMessage

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GROQ_API_KEY")

# Initialize the LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=1.0,
    api_key=api_key
)

# Define messages
messages = [
    SystemMessage(content="You are a helpful AI assistant."),
    HumanMessage(content="What is an AI Agent? Explain in simple words.")
]

# Generate response
response = llm.invoke(messages)

# Print response
print(response.content)
