# Day 4 – Building AI Workflows Using LangChain

## 1. Prompt Templates

Learned to create reusable prompts using `ChatPromptTemplate` and dynamic placeholders such as `{topic}` and `{level}`.

## 2. Explain Chain

Created an explain chain that connects a prompt template, an LLM, and an output parser.

## 3. Study Chain

Built a second chain that converts AI-generated explanations into three short revision points.

## 4. LCEL (LangChain Expression Language)

Learned to connect multiple components using the pipe (`|`) operator to create sequential workflows.

## 5. Lambda Function

Used a lambda function to transform the explanation into a dictionary that can be passed to the next prompt.

## 6. Invoke and Batch

- `invoke()` executes a chain with a single input.
- `batch()` processes multiple inputs together.

## 7. Practical Implementation

Built a two-stage AI study workflow that explains topics and generates revision notes for multiple concepts.

## Learning Outcome

Understood how to build multi-step AI workflows using LangChain, connect components, and process multiple topics through batch execution.