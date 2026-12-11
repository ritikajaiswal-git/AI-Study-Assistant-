from langchain.tools import tool
from app.llm.llm_setup import model
from app.tools.quiz_schema import QuizResponse


@tool
def generate_quiz(topic: str, number_of_questions: int = 5) -> str:
    """Generate multiple choice questions on an academic topic."""

    if not topic.strip() or number_of_questions <= 0:
        return "Please provide a valid topic and number of questions."

    prompt = f"""
    Generate {number_of_questions} MCQs on {topic}.

    For each question provide:
    1. Question
    2. Four options (A, B, C, D)
    3. Correct answer
    4. Short explanation

    Use simple student-friendly language.
    Ensure that only one option is correct for each question.
    """

    #response = model.invoke(prompt)
    structured_model = model.with_structured_output(QuizResponse,method="json_schema")

    response = structured_model.invoke(prompt)


    return response.model_dump_json(indent=2)
# response → Pydantic object.
# .model_dump_json() → Pydantic object ko JSON string mein convert karta hai.
# indent=2 → JSON ko properly formatted banata hai, taaki padhna easy ho.

    #return response.content pydantic use krne k bd ab ans response hogab bs qki ye return kra h pydantic object
