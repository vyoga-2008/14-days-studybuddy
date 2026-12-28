
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from llm import get_llm
from schemas import FlashcardSet, QuizSet


# Initialize LLM
llm = get_llm()


# ==========================================
# DAY 4: PROMPT TEMPLATES AND CHAINS
# ==========================================

# Step 1: Create Prompt Template
explain = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])


# Step 2: Create Explain Chain
explain_chain = explain | llm | StrOutputParser()


# Step 3: Test Explain Chain
result = explain_chain.invoke({
    "level": "school",
    "topic": "embeddings"
})

print("\n--- EXPLAIN CHAIN ---")
print(result)


# Step 4: Create Study Chain
points = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points
    | llm
    | StrOutputParser()
)


# Step 5: Test Study Chain
result = study_chain.invoke({
    "level": "college",
    "topic": "Machine Learning"
})

print("\n--- STUDY CHAIN ---")
print(result)


# Step 6: Batch Execution
print("\n--- BATCH EXECUTION ---")

topics = [
    {"level": "college", "topic": "tokens"},
    {"level": "college", "topic": "temperature"},
    {"level": "college", "topic": "context window"}
]

for result in study_chain.batch(topics):
    print(result)
    print("---")


# ==========================================
# DAY 5: STRUCTURED OUTPUT WITH PYDANTIC
# ==========================================

# Step 1: Create Structured Flashcard Generator
card_maker = llm.with_structured_output(FlashcardSet)


# Step 2: Create Reusable Flashcard Function
def make_flashcards(topic):

    prompt = f"""
    Create exactly 5 beginner-level flashcards about {topic}.

    Each flashcard must contain:
    - One clear question
    - One short and accurate answer.

    Ensure the information is factually correct.
    """

    return card_maker.invoke(prompt)


# Step 3: Generate and Display Flashcards
print("\n--- STRUCTURED FLASHCARDS ---")

flashcards = make_flashcards("Prompt Templates")

print("Topic:", flashcards.topic)

for card in flashcards.cards:
    print("Q:", card.question)
    print("A:", card.answer)
    print()


# Step 4: Create Structured Quiz Generator
quiz_maker = llm.with_structured_output(QuizSet)


# Step 5: Create Quiz Function
def make_quiz(topic):

    prompt = f"""
    Create exactly 3 beginner-level multiple-choice
    questions about {topic}.

    Each question must have exactly 4 options.
    Only ONE option must be correct.

    The correct_answer must:
    - Contain the exact text of the correct option.
    - Match one of the four options exactly.

    Make questions clear and unambiguous.
    Ensure the answers are factually accurate.
    """

    return quiz_maker.invoke(prompt)


# Step 6: Generate Quiz
print("\n--- GENERATED QUIZ ---")

quiz = make_quiz("Python")


# Step 7: Run Interactive Terminal Quiz
print("\n--- TERMINAL QUIZ ---")

score = 0
total_questions = 0

for i, q in enumerate(quiz.questions, start=1):

    print(f"\nQuestion {i}: {q.question}")

    for j, option in enumerate(q.options):
        print(f"{j + 1}. {option}")

    # Validate the answer key
    if q.correct_answer not in q.options:
        print("Invalid answer key. Skipping this question.")
        continue

    try:
        answer = int(input("Enter your answer (1-4): "))

        if answer < 1 or answer > 4:
            print("Invalid choice! Enter a number from 1 to 4.")
            continue

        total_questions += 1

        if q.options[answer - 1] == q.correct_answer:
            print("Correct!")
            score += 1
        else:
            print("Incorrect!")
            print("Correct answer:", q.correct_answer)

    except ValueError:
        print("Invalid input! Please enter a number.")


# Step 8: Display Final Score
print("\n================================")
print(f"Your final score: {score}/{total_questions}")
print("================================")
