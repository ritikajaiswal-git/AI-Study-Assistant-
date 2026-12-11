import os
from dotenv import load_dotenv
load_dotenv()
api_key=os.getenv("GROQ_API_KEY")


from langchain.chat_models import init_chat_model

model = init_chat_model("groq:openai/gpt-oss-120b")

#response = model.invoke("Hello, introduce yourself.")
#print(response.content)

