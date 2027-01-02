# Day 12 – n8n: Workflow Automation for AI Agents

## Overview

Today, I explored **n8n**, a low-code workflow automation platform that connects applications, APIs, and AI models using a visual node-based interface.

## 1. What is n8n?

n8n is a workflow automation tool that allows us to create automated workflows by connecting different nodes.

### Key Features

- Visual workflow creation.
- API integration.
- AI model integration.
- Automated task execution.
- Secure credential management.
- Low-code workflow development.

## 2. Triggers vs Action Nodes

### Trigger Nodes

Trigger nodes initiate a workflow when a particular event occurs.

| Trigger | Purpose |
|---|---|
| Manual Trigger | Starts a workflow manually. |
| Schedule Trigger | Starts a workflow at a scheduled time. |
| Webhook Trigger | Starts a workflow when an external request arrives. |
| Chat Trigger | Starts a workflow when a chat message arrives. |

### Action Nodes

Action nodes perform operations after a workflow is triggered.

Examples:
- HTTP Request
- Edit Fields
- IF
- Switch
- Merge
- Code

## 3. JSON Items and Expressions

n8n transfers data between nodes using JSON items.

Example:

```json
{
  "title": "Artificial Intelligence",
  "category": "Technology"
}
```

### Expressions

Expressions allow us to access and manipulate data dynamically.

Example:

```javascript
{{ $json.title }}
```

This retrieves the title field from the current JSON item.

Another example:

```javascript
{{ $json.extract.slice(0, 800) }}
```

This extracts the first 800 characters from the extract field.

## 4. Essential n8n Nodes

| Node | Purpose |
|---|---|
| HTTP Request | Sends requests to external APIs. |
| Edit Fields | Creates, modifies, and selects fields. |
| IF | Routes data based on a condition. |
| Switch | Routes data into multiple branches. |
| Merge | Combines data from different branches. |
| Code | Executes custom JavaScript code. |

## 5. Credentials Management

Credentials allow n8n to connect securely with external services and APIs.

Examples:
- Groq API key.
- Google Gemini API key.

Instead of directly writing API keys inside workflow nodes, n8n provides a Credentials section to store and manage them.

This is similar to using `.env` files and `os.getenv()` in Python.

## 6. LangChain Concepts in n8n

n8n provides AI nodes and sub-nodes that support different AI workflow components.

| LangChain Concept | n8n Equivalent |
|---|---|
| Chains | AI Chain nodes |
| Agents | AI Agent node |
| Vector Stores | Vector Store nodes |
| Models | Language Model sub-nodes |
| Memory | Memory sub-nodes |
| Tools | Tool sub-nodes |
| Embeddings | Embedding sub-nodes |

## 7. Python vs Visual Workflow Automation

In Python, we write code to create prompts, connect models, and execute chains.

In n8n, we visually connect nodes to perform similar operations.

Both approaches can build AI-powered workflows, but n8n provides a visual way to organize and automate tasks.

## 8. Day 12 Workflow Design

The planned StudyBuddy workflow consists of four main nodes:

```text
Manual Trigger
      |
      v
HTTP Request
      |
      v
Edit Fields
      |
      v
Basic LLM Chain
```

### Workflow Purpose

1. **Manual Trigger:** Starts the workflow.
2. **HTTP Request:** Retrieves information from the Wikipedia summary API.
3. **Edit Fields:** Selects and organizes the required information.
4. **Basic LLM Chain:** Uses an LLM to generate three StudyBuddy bullet points from the retrieved text.

### API Used for Learning

```text
https://en.wikipedia.org/api/rest_v1/page/summary/Transformer_(deep_learning_architecture)
```

## 9. n8n Installation

Installed and launched n8n locally using:

```bash
npx n8n
```

The n8n editor became accessible at:

```text
http://localhost:5678
```

Successfully started n8n version 2.50.24 and learned how to stop the running server using `Ctrl + C`.

## Key Takeaways

- Understood the purpose of n8n.
- Learned trigger and action nodes.
- Understood JSON items and expressions.
- Explored essential workflow nodes.
- Learned secure API credential management.
- Understood the relationship between LangChain and n8n.
- Explored the design of a visual AI automation workflow.
- Successfully launched and stopped the local n8n server.

## Conclusion

Day 12 introduced me to visual workflow automation using n8n. I learned how different nodes work together to connect APIs, process information, and integrate AI models into automated workflows.

**Day 12 – Learning and documentation completed.**