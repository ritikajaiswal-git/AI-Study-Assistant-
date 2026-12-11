
from fastapi import FastAPI, UploadFile, File #fastapi class h
from pydantic import BaseModel
#lifespan k liye graph ko builder s
#from app.agents.conditional_workflow import graph
from app.agents.conditional_workflow import builder
from langchain_core.messages import HumanMessage
#for lifespan-
import os
from contextlib import asynccontextmanager#Lifespan function banana
from dotenv import load_dotenv
from langgraph.checkpoint.postgres import PostgresSaver#LangGraph ki PostgreSQL memory manage karna

from pathlib import Path
import shutil#uploaded file ko destination folder mein save karne ke liye.
import uuid#unique identifiers generate karne ke liye Python ka built-in module hai
from app.rag.vectorstore import create_vector_store

from psycopg_pool import ConnectionPool
from langgraph.checkpoint.postgres import PostgresSaver

UPLOAD_DIR = Path(__file__).resolve().parents[1] / "data" / "uploads" #isse hmesha file whi save hoga
UPLOAD_DIR.mkdir(exist_ok=True)#create krega folder ar phle s h to v thk h
FAISS_INDEX_DIR = Path(__file__).resolve().parents[1] / "data" / "faiss_indexes"
FAISS_INDEX_DIR.mkdir(parents=True, exist_ok=True)

load_dotenv()
from psycopg_pool import ConnectionPool

@asynccontextmanager
async def lifespan(app: FastAPI):

    DATABASE_URL = os.getenv("DATABASE_URL")

    pool = ConnectionPool(
        conninfo=DATABASE_URL,
        kwargs={
            "autocommit": True,
            "prepare_threshold": 0
        },
        min_size=1,
        max_size=5
    )

    try:
        pool.open(wait=True)

        checkpointer = PostgresSaver(pool)
        checkpointer.setup()

        app.state.graph = builder.compile(
            checkpointer=checkpointer
        )

        yield

    finally:
        pool.close()

# @asynccontextmanager#Python ko batata hai ki ye function context manager ki tarah kaam karega.
# async def lifespan(app: FastAPI):#FastAPI application ke startup aur shutdown tasks define karta hai.

#     DATABASE_URL = os.getenv("DATABASE_URL")

#     with PostgresSaver.from_conn_string(DATABASE_URL) as checkpointer:#PostgreSQL ke saath LangGraph checkpointer connection establish karta hai.

#         checkpointer.setup()

#         app.state.graph = builder.compile(checkpointer=checkpointer)#Tumhare existing workflow ko PostgreSQL memory ke saath compile karta hai.

#         yield# Ab FastAPI requests handle kar sakta hai
#         #yield ka simple meaning hai: "Yahan tak startup ka kaam complete ho gaya, ab application ko run hone do."
# #Lifespan function mein yield ek separator ki tarah kaam karta hai:
# # FastAPI application create karna, fastapi k object create jise fastapi application create hora
# # app = FastAPI()
app = FastAPI(lifespan=lifespan) #fastapi k sath lifespan ko connect krna
# #FastAPI ko batata hai ki application start aur shutdown hone par tumhara lifespan() function execute karna hai.
# #QuestionRequest input ka format define karta hai, 
# # jabki @app.post("/ask") us input ko receive karne wala endpoint banayega.

#questionrequest pydantic model h
class QuestionRequest(BaseModel):
    question: str
    thread_id: str
    document_id: str


# First API endpoint
#decorator hai
#FastAPI automatically us endpoint ko /docs mein show karta hai.
#ye endpoint register krta h
@app.get("/") # ye btata h ki ye get endpoint h, / ye iska url path h, home() functn h jo request aane p run hoga
def home():
    return {"message": "AI Study Assistant Backend is running!"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        return {"error": "Only PDF files are allowed"}

    # 1. Unique document ID generate
    document_id = str(uuid.uuid4())

    # 2. Filename create
    unique_name = f"{document_id}_{Path(file.filename).name}"
    file_path = UPLOAD_DIR / unique_name

    # 3. PDF save
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    #index_path = FAISS_INDEX_DIR / document_id
    if document_id:
        index_path = FAISS_INDEX_DIR / document_id
    else:
        index_path = ""

    # create_vector_store(file_path, index_path)
    try:
       create_vector_store(file_path, index_path)
       print("FAISS index created successfully!")

       return {
            "message": "PDF uploaded successfully!",
            "filename": file.filename,
            "document_id": document_id
        }

    except Exception as e:
        print("FAISS ERROR:", repr(e))
        raise

    # 4. Frontend ko document_id return
    return {
        "message": "PDF uploaded successfully!",
        "filename": file.filename,
        "document_id": document_id
    }

@app.post("/ask")
def ask_question(data: QuestionRequest):

    print("ASK API CALLED", flush=True)

    document_id = data.document_id

    # PDF available hai toh uska UUID index path use hoga
    if document_id:
        index_path = FAISS_INDEX_DIR / document_id
    else:
        index_path = ""

    # Conversation ki unique identity
    config = {
        "configurable": {
            "thread_id": data.thread_id
        }
    }

    print("GRAPH INVOKE STARTED", flush=True)

    # User ka question LangGraph ko bhejna
    result = app.state.graph.invoke(
        {
            "question": data.question,
            "index_path": str(index_path) if index_path else "",
            # User ka current question conversation history mein add hoga
            "messages": [
                HumanMessage(content=data.question)
            ]
        },
        config=config
    )

    # AI ka answer return karna
    return {
        "answer": result["answer"]
    }
