# Day 6 – Chat History and Memory

## What I Learned
- LLMs are stateless by default.
- Chat history helps an LLM remember previous messages.
- SystemMessage defines the assistant's behaviour.
- HumanMessage stores user input.
- AIMessage stores the assistant's response.
- Long conversation history increases token usage.
- Trimming keeps the conversation within a manageable size.
- A persona defines the assistant's role and tone.

## Project
Built a terminal-based StudyBuddy chatbot.

Features:
- Maintains conversation history.
- Uses a friendly StudyBuddy persona.
- Remembers recent conversation details.
- Trims history to the system message and last four messages.

## Memory Test

Before trimming:
- Observation: [Write your result]

After trimming:
- Observation: [Write your result]

## Key Takeaway
An LLM needs conversation history to maintain context.
Trimming helps control token usage but can cause it to
forget older information.