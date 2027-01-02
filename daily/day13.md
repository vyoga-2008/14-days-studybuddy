# Day 13 – Building Your First AI Agent in n8n

## 1. Basic LLM Chain vs AI Agent

| Basic LLM Chain | AI Agent |
|---|---|
| Follows a fixed pipeline. | Makes decisions dynamically. |
| Executes predefined steps. | Chooses tools based on the task. |
| Does not independently select tools. | Can select and execute tools. |
| Suitable for predictable tasks. | Suitable for tasks requiring reasoning. |

**Key difference:** A Basic LLM Chain follows predefined steps, whereas an AI Agent decides how to complete a task using available tools.

## 2. Three Components of an AI Agent

### A. Chat Model – Brain

- Understands user messages.
- Processes information.
- Reasons about which tool is required.
- Generates the final response.

Examples: Groq Chat Model and Gemini Chat Model.

### B. Memory – Context

Memory allows an AI Agent to remember previous conversations.

**Simple Memory:**
- Stores conversation history.
- Uses a session ID to identify conversations.
- Maintains context between messages.
- Context window length determines how many previous interactions are retained for context.

For this task, use context window length **5**.

### C. Tools – Hands

Tools allow an AI Agent to interact with external services and perform specific operations.

| Tool | Purpose |
|---|---|
| Wikipedia | Retrieves factual and background information. |
| Calculator | Performs mathematical calculations. |
| HTTP Request Tool | Fetches information from external APIs. |

The AI Agent decides which available tool is suitable for the user's request.

## 3. System Message

A System Message defines the agent's identity, behaviour and instructions.

### StudyBuddy System Message

```text
You are StudyBuddy, a friendly AI study assistant for beginners.

Rules:
1. Use the Wikipedia tool whenever you need background facts or dates.
2. Always use the Calculator tool for arithmetic instead of guessing.
3. Keep explanations clear, beginner-friendly and under 150 words.
4. End every explanation with one short check-your-understanding question.
```

This makes StudyBuddy a beginner-friendly assistant with clear tool-selection rules.

## 4. AI Agent Workflow

The workflow contains:

- **Chat Trigger:** Receives messages from the user.
- **AI Agent:** Processes requests and decides what actions are needed.
- **Chat Model:** Provides reasoning and generates responses.
- **Simple Memory:** Maintains conversation context.
- **Tools:** Perform external tasks when required.

Workflow structure:

```text
Chat Trigger
     |
     v
  AI Agent
     |
     |--- Chat Model
     |
     |--- Simple Memory
     |
     |--- Wikipedia
     |
     |--- Calculator
```

## 5. Four-Turn Testing

### Test 1 – Conversation Context

**Input:**

"Hi! Today I am studying attention mechanisms."

**Purpose:** Introduce a topic and establish conversation context.

### Test 2 – Wikipedia Tool

**Input:**

"Who introduced the Transformer paper and when?"

**Purpose:** Test whether the agent selects Wikipedia to retrieve factual information.

### Test 3 – Calculator Tool

**Input:**

"If an attention matrix is 512 by 512, how many cells is that?"

**Purpose:** Test automatic Calculator tool selection.

**Expected calculation:**

512 × 512 = 262,144 cells.

### Test 4 – Simple Memory

**Input:**

"What topic did I say I am studying today?"

**Purpose:** Check whether the agent remembers the earlier conversation.

**Expected answer:** Attention mechanisms.

## 6. Inspecting Execution Logs

Execution logs help us understand the agent's decision-making and tool execution.

Inspect:

- Which tool was selected.
- What input was passed to the tool.
- What output was received.
- How the agent used the tool result.
- How the final answer was generated.

## Key Learning

An AI Agent combines a Chat Model, Memory and Tools to handle tasks dynamically. Unlike a fixed LLM Chain, it can decide which tool to use depending on the user's request.

**Project: StudyBuddy v0.3**