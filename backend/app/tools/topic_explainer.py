from langchain.tools import tool
from app.llm.llm_setup import model

@tool
def explain_topic(topic: str, specific_request: str = ""):
    """Explain academic topics in simple language with examples."""

    prompt = f"""
    Explain the following topic: {topic}

Focus specifically on this request:
{specific_request or "Give a complete explanation of the topic."}

    Use simple, student-friendly language.
    """

    response = model.invoke(prompt)

    return response.content