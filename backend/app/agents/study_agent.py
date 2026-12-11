
# ==========================================
# IMPORTS
# ==========================================

from app.llm.llm_setup import model
from app.tools.topic_explainer import explain_topic

from langchain_core.messages import HumanMessage, ToolMessage
from langchain.agents import create_agent
from app.tools.quiz_generator import generate_quiz
from app.tools.study_planner import create_study_plan
from app.tools.document_qa import answer_from_documents

# ==========================================
# PART 1: MANUAL TOOL CALLING (LEARNING)
# ==========================================

# Step 1: LLM ko available tools ke baare mein batana

# model_with_tools = model.bind_tools([explain_topic])


# Step 2: User query LLM ko pass karna

# response = model_with_tools.invoke(
#     "Use the explain_topic tool for the topic Machine Learning."
# )


# Step 3: Check whether LLM requested a tool call

# print(response.tool_calls)


# Step 4: Execute the requested tool manually

# for tool_call in response.tool_calls:

#     if tool_call["name"] == explain_topic.name:

#         result = explain_topic.invoke(tool_call["args"])

#         print("\nTool Result:\n", result)


# Step 5: Tool result ko ToolMessage mein convert karna

#         tool_message = ToolMessage(
#             content=result,
#             tool_call_id=tool_call["id"]
#         )


# Step 6: Original query, AI response aur tool result ko combine karna

#         messages = [
#             HumanMessage(
#                 content="Explain Machine Learning in simple language."
#             ),
#             response,
#             tool_message
#         ]


# Step 7: Tool result LLM ko wapas bhejna

#         final_response = model.invoke(messages)

#         print("\nFinal Answer:\n", final_response.content)


# ==========================================
# PART 2: CREATE AGENT (ACTUAL APPLICATION)
# ==========================================

# Step 1: Create an agent using the model and tools

agent = create_agent(
    model=model,
    tools=[
    explain_topic,
    generate_quiz,
    create_study_plan,
     answer_from_documents
],
    system_prompt=(
                "You are an AI Study Assistant. "
        "Explain academic topics in simple language with examples. "
        "Generate quizzes when requested. "
        "Create personalized study plans when requested."
        "give answer from document when asked"
    )
)


# Step 2: Pass the user's query to the agent

result = agent.invoke({
    "messages": [
        {
            "role": "user",
            
"content": "According to the uploaded PDF, what is the purpose of this book?"
        }
    ]
})


# Step 3: Print the final response

print("\nFinal Answer:\n", result["messages"][-1].content)
for message in result["messages"]:
    if message.type == "tool":
        print("Tool Executed:", message.name)

for message in result["messages"]:
    if message.type == "tool":
        print("\nRaw Tool Output:\n", message.content)

#         result["messages"][-1].content	Agent ka final answer
# message.name	Execute hua tool ka naam
# message.content	Tool ka raw output