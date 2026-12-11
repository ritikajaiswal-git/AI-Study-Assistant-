from pydantic import BaseModel, Field


# Structure of one MCQ
class QuizQuestion(BaseModel):
    question: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    correct_answer: str
    explanation: str


# Structure of the complete quiz
class QuizResponse(BaseModel):
    topic: str
    questions: list[QuizQuestion]  # Multiple MCQs in the same format