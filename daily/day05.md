# Day 5 – Structured Output with Pydantic

## What I Learned

- Learned how to use Pydantic `BaseModel` and `Field` to define structured data.
- Used LangChain's `with_structured_output()` to generate structured responses.
- Created flashcards dynamically using a reusable Python function.
- Generated multiple-choice quiz questions with four options.
- Used Python conditions to validate answers and calculate quiz scores.

## Practical Implementation

1. Created Pydantic models for flashcards and quizzes.
2. Implemented `make_flashcards(topic)` to generate five flashcards.
3. Implemented `make_quiz(topic)` to generate three MCQs.
4. Built an interactive terminal quiz.
5. Displayed the final score based on user answers.

## Result

Successfully generated structured flashcards and an interactive quiz using LangChain and Pydantic.

**Quiz Score:** 3/3

## Key Takeaway

Pydantic helps convert LLM responses into structured Python objects, making AI applications easier to manage and use.