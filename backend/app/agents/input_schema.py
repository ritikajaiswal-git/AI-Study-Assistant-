from pydantic import BaseModel, Field


class QuizInput(BaseModel):

    topic: str = Field(
        description="Topic on which the quiz should be generated"
    )

    number_of_questions: int = Field(
        description="Number of MCQs required"
    )

class PlannerInput(BaseModel):
    topics: str = Field(
        description="Subjects or topics to study"
    )

    hours_per_day: int = Field(
        description="Available study hours per day"
    )

    number_of_days: int = Field(
        description="Total number of days for the study plan"
    )

    priorities: str = Field(
        description="Priority of subjects"
    )

    exam_dates: str = Field(
        description="Exam dates, if mentioned"
    )

    difficulty: str = Field(
        description="Difficulty level of subjects"
    )

class TopicInput(BaseModel):
    topic: str = Field(
        description="Academic topic that the user wants to understand"
    )

class QueryClassification(BaseModel):
    category: str = Field(
        description="Query category: quiz, rag, planner, explainer or off_topic"
    )