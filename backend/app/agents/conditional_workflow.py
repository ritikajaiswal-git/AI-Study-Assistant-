from app.tools.quiz_generator import generate_quiz
from app.tools.document_qa import answer_from_documents
from app.tools.study_planner import create_study_plan
from app.tools.topic_explainer import explain_topic
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from app.llm.llm_setup import model

from app.agents.input_schema import QuizInput, PlannerInput, TopicInput,QueryClassification
from langgraph.checkpoint.memory import InMemorySaver
from typing import Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import HumanMessage, AIMessage
from pathlib import Path

def extract_quiz_details(question: str):
    structured_model = model.with_structured_output(
        QuizInput,
        method="json_schema"
    )

    # User ke sentence se structured details extract karega
    result = structured_model.invoke(
        f"""
        Extract quiz topic and number of questions from this request:
        {question}

        If number of questions is not mentioned, use 5.
        """
    )

    return result

# result = extract_quiz_details(
#     "Generate 10 MCQs on Machine Learning"
# )

# print(result)
# print(result.model_dump())
def extract_planner_details(question: str):
    # LLM ko PlannerInput ke structure mein output dene ke liye configure karta hai
    structured_model = model.with_structured_output(
        PlannerInput,
        method="json_schema"
    )

    # User query se study planner ki details extract karta hai
    result = structured_model.invoke(
        f"""
        Extract the following details from this study plan request:
        {question}

        Extract topics, hours per day, number of days,
        priorities, exam dates and difficulty.

        If priorities, exam dates or difficulty are not mentioned,
        use an empty string.
        """
    )

    return result


def extract_topic(question: str, messages: list = None):

    # Previous conversation ko text mein convert karna
    previous_messages = messages or []

    if previous_messages and previous_messages[-1].content == question:
        previous_messages = previous_messages[:-1]

    history = "\n".join(
        f"{msg.type}: {msg.content}"
        for msg in previous_messages
        if msg.content
    )

    structured_model = model.with_structured_output(
        TopicInput,
        method="json_schema"
    )

    result = structured_model.invoke(
        f"""
        Extract the academic topic the user wants explained.

        Previous conversation:
        {history or "No previous conversation"}

        Current user query:
        {question}

        Understand follow-up questions using previous conversation.
        """
    )

    return result


#def classify_query(question: str):
def classify_query(question: str, messages: list = None):
     #if ques is same as prev to usko remove
     previous_messages = messages or []

     if previous_messages and previous_messages[-1].content == question:
        previous_messages = previous_messages[:-1]
    #mesage ko 
     history = "\n".join(
    f"{msg.type}: {msg.content}"
    for msg in previous_messages
    if msg.content
)
     structured_model = model.with_structured_output(
        QueryClassification,
        method="json_schema"
    )

     result = structured_model.invoke(
        f"""
        Classify the user's query into exactly one category:

        quiz: User wants MCQs or a quiz.
        rag: User asks questions from uploaded documents.
        planner: User wants a study plan or timetable.
        explainer: User wants an academic topic explained.
        off_topic: Query is unrelated to academic learning.

        Previous conversation:
       {history or "No previous conversation"}

       Current user query:
        {question}
        """
    )

     return result.category
# Step 1: State define karna
class StudyState(TypedDict, total=False):#mtlb hr field required ni
    index_path: str 
    # Conversation history maintain karega
    messages: Annotated[list, add_messages]

    question: str
    answer: str

    # Quiz inputs
    topic: str
    number_of_questions: int

    # Study planner inputs
    topics: str
    hours_per_day: int
    number_of_days: int
    priorities: str
    exam_dates: str
    difficulty: str

# Step 2: Routing function

# Step 2: Routing function
def route_question(state: StudyState):
    question = state.get("question", "").strip()

    # Empty query check
    if not question:
        return "invalid"

    # Agar uploaded PDF ka actual index available hai
    index_path = state.get("index_path", "")

    if index_path and (Path(index_path) / "index.faiss").exists():
        return "rag"

    # LLM se query category identify karo
    #category = classify_query(question)
    category = classify_query(question, state.get("messages", []))

    # Category ke according node select karo
    if category in ["quiz", "planner", "explainer"]:
        return category

    return "guardrail"

# def route_question(state: StudyState):
#     question = state.get("question", "").strip()

#     # Empty query check
#     if not question:
#         return "invalid"

#     # LLM se query category identify karo
#     #category = classify_query(question)
#     category = classify_query(question, state.get("messages", []))
#          # Agar uploaded PDF ka index available hai
#     if state.get("index_path"):
#         return "rag"
#     # Category ke according node select karo
#     if category in ["quiz", "rag", "planner", "explainer"]:
#         return category

#     return "guardrail"
# def route_question(state: StudyState):
#     question = state["question"].lower()

#         # Empty query validation
#     if not question:
#         return "invalid"

#     # Quiz-related queries
#     if "quiz" in question or "mcq" in question:
#         return "quiz"

#     # Document / PDF related queries
#     elif any(word in question for word in [
#         "pdf", "document", "uploaded notes",
#         "from notes", "according to notes"
#     ]):
#         return "rag"

#     # Study planner queries
#     elif "study plan" in question:
#         return "planner"

#     # Remaining queries go to topic explainer
#     else:
#         return "explainer"



# Step 3: Different node functions
def quiz_node(state: StudyState):
    # User query se topic aur question count extract karo
    details = extract_quiz_details(state["question"])

    # Extracted details se quiz generate karo
    result = generate_quiz.invoke(details.model_dump())

    return {
    "answer": result,
    "messages": [AIMessage(content=result)]
}
# def quiz_node(state: StudyState):

#     result = generate_quiz.invoke({
#         "topic": state["topic"],
#         "number_of_questions": state["number_of_questions"]
#     })

#     return {"answer": result}


def rag_node(state: StudyState):

    result = answer_from_documents.invoke({
        "question": state["question"],
        "index_path": state["index_path"]
    })

    return {
    "answer": result,
    "messages": [AIMessage(content=result)]
}

def planner_node(state: StudyState):
    # User query se planner details extract karo
    details = extract_planner_details(state["question"])

    # Extracted details se study plan generate karo
    result = create_study_plan.invoke(details.model_dump())

    return {
    "answer": result,
    "messages": [AIMessage(content=result)]
}
# def planner_node(state: StudyState):

#     result = create_study_plan.invoke({
#         "topics": state["topics"],
#         "hours_per_day": state["hours_per_day"],
#         "number_of_days": state["number_of_days"],
#         "priorities": state.get("priorities", ""),
#         "exam_dates": state.get("exam_dates", ""),
#         "difficulty": state.get("difficulty", "")
#     })

#     return {"answer": result}

def explainer_node(state: StudyState):
    # User query se topic extract karo
    details = extract_topic(
    state["question"],
    state.get("messages", [])
)   

    print("Extracted topic:", details.topic)

    # Extracted topic se explanation generate karo
    result = explain_topic.invoke({
    "topic": details.topic,
    "specific_request": state["question"]
})
    return {
    "answer": result,
    "messages": [AIMessage(content=result)]
}

# def explainer_node(state: StudyState):

#     result = explain_topic.invoke({
#         "topic": state["topic"]
#     })

#     return {"answer": result}

def invalid_node(state: StudyState):
    # Empty query ke liye message return karega
        answer = "Please enter a valid question."
        return {
        "answer": answer,
        "messages": [AIMessage(content=answer)]
    }
# Step 4: Graph create karna
builder = StateGraph(StudyState)

def guardrail_node(state: StudyState):
    # Off-topic query ke liye response
    return {
        "answer": "I can only help with academic topics, quizzes, study plans and uploaded documents.",
         "messages": [AIMessage(content="I can only help with academic topics, quizzes, study plans and uploaded documents.")]}
    
# Step 5: Nodes register karna
builder.add_node("quiz", quiz_node)
builder.add_node("rag", rag_node)
builder.add_node("planner", planner_node)
builder.add_node("explainer", explainer_node)
builder.add_node("invalid", invalid_node)
builder.add_node("guardrail", guardrail_node)
# Step 6: Conditional routing
builder.add_conditional_edges(
    START,
    route_question,
    {
        "quiz": "quiz",
        "rag": "rag",
        "planner": "planner",
        "explainer": "explainer",
        "invalid": "invalid",
        "guardrail": "guardrail"
    }
)

# Step 7: Har node ko END se connect karna
for node in ["quiz", "rag", "planner", "explainer", "invalid", "guardrail"]:
    builder.add_edge(node, END)

# Step 8: Compile
# Memory checkpointer create karo
memory = InMemorySaver()

# Graph ko memory ke saath compile karo
graph = builder.compile(checkpointer=memory)
#graph = builder.compile()

# Thread ID configuration
config = {
    "configurable": {
        "thread_id": "student_1"
    }
}

# Step 9: Execute
# python -m app.agents.conditional_workflow	- Execute hoga
# from app.agents.conditional_workflow import graph-	Execute nahi hoga

# Ye change FastAPI integration ke liye important hai.
# Step 9: Execute only when this file is run directly

if __name__ == "__main__":

    result = graph.invoke(
        {
            "question": "Explain Machine Learning",
            "messages": [
                HumanMessage(content="Explain Machine Learning")
            ]
        },
        config=config
    )

    print("First Answer:", result["answer"])

    # Second question - follow-up
    result = graph.invoke(
        {
            "question": "What are its types?",
            "messages": [
                HumanMessage(content="What are its types?")
            ]
        },
        config=config
    )

    print("Second Answer:", result["answer"])

    # Third question
    result = graph.invoke(
        {
            "question": "real life example of first type?",
            "messages": [
                HumanMessage(content="real life example of first type?")
            ]
        },
        config=config
    )

    print("Third Answer:", result["answer"])

# result = graph.invoke({
#     "question": "Please explain machine learning with a simple example.",
#     "answer": ""
# })

# print(result["answer"])
# result = graph.invoke({
#     "question": "Create a study plan for Java and Python, 3 hours daily for 5 days. Java is difficult and DSA is high priority.",
#     "answer": ""
# })

# print(result["answer"])
# result = graph.invoke({
#     "question": "Generate 10 MCQs on Machine Learning",
#     "answer": ""
# })

# print(result["answer"])

#isme khd s extract ni hota tha
# result = graph.invoke({
#     "question": "Create a study plan for Java and Python",
#     "topics": "Java, Python, DSA",
#     "hours_per_day": 3,
#     "number_of_days": 5,
#     "priorities": "DSA is high priority",
#     "exam_dates": "",
#     "difficulty": "Java is difficult",
#     "answer": ""
# })

# print("\nFinal Result:")
# print(result)