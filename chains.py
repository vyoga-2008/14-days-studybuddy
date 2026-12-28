
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from llm import get_llm
from schemas import FlashcardSet, QuizSet


# Initialize LLM
llm = get_llm()


# ==========================================
# DAY 4: EXPLANATION AND STUDY CHAINS
# ==========================================

explain = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])

explain_chain = explain | llm | StrOutputParser()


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


# ==========================================
# DAY 5: FLASHCARD GENERATOR
# ==========================================

card_maker = llm.with_structured_output(FlashcardSet)


def make_flashcards(topic):

    prompt = f"""
    Create exactly 5 beginner-level flashcards about {topic}.

    Each flashcard must contain:
    - One clear question
    - One short and accurate answer.

    Ensure the information is factually correct.
    """

    return card_maker.invoke(prompt)


# ==========================================
# DAY 5: QUIZ GENERATOR
# ==========================================

quiz_maker = llm.with_structured_output(QuizSet)


def make_quiz(topic):

    prompt = f"""
    Create exactly 3 beginner-level multiple-choice
    questions about {topic}.

    Each question must have exactly 4 options.
    Only ONE option must be correct.

    The correct_answer must contain the exact text
    of the correct option.

    Make questions clear and factually accurate.
    """

    return quiz_maker.invoke(prompt)

def summarise_chain(text):
    prompt = ChatPromptTemplate.from_template(
        "Summarise the following study material "
        "in 5 clear bullet points for a beginner:\n\n{text}"
    )

    chain = prompt | get_llm() | StrOutputParser()

    return chain.invoke({"text": text})