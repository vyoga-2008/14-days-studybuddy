
from pydantic import BaseModel, Field


# Flashcard Models

class Flashcard(BaseModel):
    question: str = Field(
        description="A short question"
    )
    answer: str = Field(
        description="A one-line answer"
    )


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]


# Quiz Models


class QuizQuestion(BaseModel):
    question: str = Field(
        description="A multiple-choice question"
    )

    options: list[str] = Field(
        description="Exactly four answer options",
        min_length=4,
        max_length=4
    )

    correct_answer: str = Field(
        description="Exact text of the correct option"
    )




class QuizSet(BaseModel):
    topic: str

    questions: list[QuizQuestion] = Field(
        description="Exactly three quiz questions",
        min_length=3,
        max_length=3
    )
