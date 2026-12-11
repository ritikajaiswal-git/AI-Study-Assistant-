Current Workflow – AI Study Assistant
1. LLM Setup: init_chat_model() se Groq LLM initialize kiya.

2. Tool Creation: topic_explainer.py mein @tool decorator se explain_topic function banaya.

3. Import Tool: study_agent.py mein explain_topic ko import kiya.

4. Bind Tool: model.bind_tools([explain_topic]) se LLM ko available tool ke baare mein bataya.

5. Pass Query: User ki query LLM ko di using model_with_tools.invoke().

6. Tool Selection: LLM query understand karke decide karta hai ki explain_topic tool use karna hai.

7. Tool Execution: LLM tool ka naam aur arguments return karta hai. Hamara Python code .invoke(tool_call["args"]) se tool execute karta hai.

8. Tool Result: Tool execute hokar result return karta hai, jo result variable mein store hota hai.

ToolMessage mein do important cheezein hoti hain:
- content → Tool ka returned result.
- tool_call_id → Batata hai ki ye result kis tool call ka hai.

Normal Function vs LangChain Tool
1. Normal Python Function

Directly function name se arguments pass karte hain.
def generate_quiz(topic, number_of_questions):    return "Quiz generated"generate_quiz("Machine Learning", 3)



2. LangChain Tool

@tool decorator function ko LangChain Tool mein convert karta hai. Isliye .invoke() se execute karte hain.
from langchain.tools import tool@tooldef generate_quiz(topic: str, number_of_questions: int) -> str:    """Generate MCQs on an academic topic."""    return "Quiz generated"generate_quiz.invoke({    "topic": "Machine Learning",    "number_of_questions": 3})

pip install pydantic to use pydantic 

ye backend k andr data k andr docuemnt m pdf file h

Step 1: PDF loader install karna
Hum LangChain ka PyPDFLoader use karenge. Ye PDF ko read karke pages ke text aur metadata ko extract karta hai.

Backend terminal mein run karo:
pip install pypdf langchain-community


 PyPDFLoader PDF ko load karke Document objects ki list return karta hai.

Har Document mein do important parts hote hain:
- page_content – PDF page ka extracted text.
- metadata – Page number aur source PDF ki information.
Example:
Document(    page_content="Statistical learning refers to...",    metadata={"source": "ISLP_website.pdf", "page": 0})


RAG – PDF Loading and Text Extraction

1. PyPDFLoader

PyPDFLoader is a LangChain document loader used to read PDF files.

It extracts text page by page.

2. Pathlib

Path is a Python class used to handle file and folder paths.

__file__ gives the current Python file location.

.resolve() converts it into an absolute path.

.parents[2] accesses the third parent directory.

/ joins folder names and filenames into a path.

3. Loading PDF

loader = PyPDFLoader(str(PDF_PATH))
documents = loader.load()

str(PDF_PATH) converts the Path object into a string.

loader.load() reads the PDF and returns a list of Document objects.

4. Document Object

Each PDF page is represented as a Document object containing:

page_content: Extracted text of the page.

metadata: Additional information such as source and page number.

5. Useful Operations

pages = load_pdf()
len(pages)                 # Total loaded pages
pages[0].page_content      # First page text
pages[0].metadata          # First page metadata
pages[0].page_content[:1000]  # First 1000 characters

6. Main Function

if __name__ == "__main__":

This condition executes the code below it only when the Python file is run directly as a module or script, not when imported into another module.


embedding generate krne k liye, pip install langchain-huggingface sentence-transformers

1. Pehle result kya hai?
generate_answer(question) se humein ek dictionary milti hai:
result = {    "answer": "Statistical learning is a method ...",    "sources": [        {"source": "ISLP_website.pdf", "page": 3},        {"source": "ISLP_website.pdf", "page": 5}    ]}



Yahan:
- result["answer"] = answer ki string.
- result["sources"] = dictionaries ki list.
2. Sources ko readable format mein convert karna
sources = "\n".join(    f"File: {source['source']}, Page: {source['page']}"    for source in result["sources"])



Isko step by step samjho.

A. for source in result["sources"]

Ye sources list ke har dictionary par loop chalata hai.

Pehli iteration:
source = {"source": "ISLP_website.pdf", "page": 3}



Doosri iteration:
source = {"source": "ISLP_website.pdf", "page": 5}



B. f-string
f"File: {source['source']}, Page: {source['page']}"



Ye dictionary se values nikal kar string banata hai.

Output:
File: ISLP_website.pdf, Page: 3


C. "\n".join()

Ab maan lo loop se do strings bani:
"File: ISLP_website.pdf, Page: 3""File: ISLP_website.pdf, Page: 5"



.join() dono strings ko combine karta hai.
- \n ka matlab newline.
- join() ka matlab strings ko jodna.
Final sources string:
File: ISLP_website.pdf, Page: 3
File: ISLP_website.pdf, Page: 5


3. Final answer aur sources return karna
return f"""Answer:{result['answer']}Sources:{sources}"""



Yahan:
- {result['answer']} ki jagah actual answer aayega.
- {sources} ki jagah upar bani sources string aayegi.
Final output kuch aisa hoga:
Answer:
Statistical learning is a method ...

Sources:
File: ISLP_website.pdf, Page: 3
File: ISLP_website.pdf, Page: 5

1. __pycache__ kya hota hai?
Jab hum Python file run ya import karte hain, Python uska compiled bytecode generate kar sakta hai. Ye bytecode __pycache__ folder mein store hota hai.

Example:
app/
├── tools/
│   ├── topic_explainer.py
│   └── __pycache__/
│       └── topic_explainer.cpython-312.pyc
- .py → Humara original Python code.
- .pyc → Compiled bytecode.
- __pycache__ → .pyc files store karne ka folder.
Iska purpose: Python ko baar-baar same module compile karne ki zarurat kam pade, jisse imports faster ho sakte hain.

Is folder ko manually create karne ki zarurat nahi hoti. Python automatically banata hai. Delete karne par bhi zarurat padne par dobara create ho jayega.
2. __main__ kya hota hai?
Python mein __name__ ek special variable hai.

Jab hum kisi file ko directly run karte hain, toh us file mein:
__name__ == "__main__"
hota hai.

Example:
def greet():    print("Hello!")if __name__ == "__main__":    greet()
Agar run karoge:
python test.py
Toh greet() execute hoga.

Lekin agar kisi doosri file mein import karoge:
import test
Toh greet() automatically execute nahi hoga, kyunki test.py ka __name__ ab "test" hoga.
3. __init__.py kya hota hai?
Ye ek special file hai jo Python package ko identify karne mein help karti hai.

Example:
app/
├── __init__.py
├── tools/
│   ├── __init__.py
│   └── quiz_generator.py
- app/__init__.py → app package.
- tools/__init__.py → tools package.
Isse hum imports likh sakte hain:
from app.tools.quiz_generator import generate_quiz
Modern Python mein kuch situations mein __init__.py ke bina bhi packages work karte hain, lekin hum apne project mein ise use kar rahe hain.
Quick revision
Concept	Purpose
__pycache__	Compiled bytecode store karta hai
__main__	Directly run hone wali file ko identify karta hai
__init__.py	Package structure define karne mein help karta hai
Yaad rakhna: __main__ ek special value hai, jabki __init__.py aur __pycache__ file/folder names hain.


pip install langgraph,
Step 1: LangGraph kya hai?
LangGraph ek framework hai jo AI applications ke workflow ko graph structure mein build aur control karne deta hai.

Ismein 3 main concepts hain:
1. Nodes
Node ek function hota hai jo koi specific task perform karta hai.

Example:
- explain_topic → Topic explain karega.
- generate_quiz → Quiz generate karega.
- answer_from_documents → PDF se answer dega.
2. Edges
Edges nodes ko connect karte hain. Ye decide karte hain ki ek node ke baad workflow kahan jayega.
3. Conditional Edges
Ye conditions ke basis par next node decide karte hain.

Example:
- User quiz maange → Quiz node.
- PDF se question pooche → RAG node.
- Topic explanation maange → Explanation node.
Step 2: Humare project ka proposed workflow
User Query

Router Node

Query ka intent identify karega

Quiz Node


RAG Node


Planner Node


Explainer Node



Final Response


Ye humara planned workflow hai. Implementation mein existing tools reuse honge.

TypedDict structure aur type hints define karta hai; ye runtime par values ko automatically validate nahi karta.

Learning note
- State: Workflow ka shared data.
- Node: Function jo task perform karta hai.
- Edge: Nodes ke beech connection.
- StateGraph: State-based workflow create karne ke liye LangGraph class.

1. StateGraph kya hai?
StateGraph LangGraph ki class hai jo State ke basis par workflow ka graph create karti hai.
from langgraph.graph import StateGraph, START, END



- StateGraph → Workflow graph create karta hai.
- START → Workflow ka starting point.
- END → Workflow ka ending point.
2. Nodes kya hote hain?
Node ek Python function hota hai jo State receive karta hai aur updated State return karta hai.

Example:
def process_question(state: StudyState):    return {        "answer": "Machine Learning is a branch of AI."    }



Yahan:
- state → Current workflow data.
- return → State mein update hone wali information.
3. Edges kya hote hain?
Edges decide karte hain ki workflow mein next node kaunsa execute hoga.

Example:
builder = StateGraph(StudyState)builder.add_node("process", process_question)builder.add_edge(START, "process")builder.add_edge("process", END)



- add_node() → Graph mein node register karta hai.
- add_edge() → Nodes ko connect karta hai.

LangGraph – Conditional Edges

Conditional Edges allow the workflow to select the next node dynamically based on a condition.

Example: If the user asks for a quiz, the Quiz Node executes. If the user asks a PDF-related question, the RAG Node executes.

Syntax

builder.add_conditional_edges(
    "router",
    route_question,
    {
        "quiz": "quiz_node",
        "rag": "rag_node",
        "planner": "planner_node",
        "explainer": "explainer_node"
    }
)

router: Starting node from where routing begins.

route_question: Function that decides the next node.

Dictionary: Maps the function's returned value to the corresponding node.


Routing Function – route_question()
Ye function user ki query check karta hai aur decide karta hai ki kaunsa node execute hona chahiye.
def route_question(state: StudyState):    question = state["question"].lower()    if "quiz" in question:        return "quiz"    elif "pdf" in question:        return "rag"    elif "study plan" in question:        return "planner"    else:        return "explainer"



Explanation:
- state: Current workflow data receive karta hai.
- state["question"]: User ki query access karta hai.
- .lower(): Query ko lowercase mein convert karta hai.
- if / elif: Query mein specific keyword check karta hai.
- return: Matching node ka name return karta hai.
- else: Agar koi keyword match nahi hua toh explainer select hota hai.

Code	Kya hota hai?
add_node("quiz", quiz_node)	Function register hota hai
add_conditional_edges(..., route_question, ...)	Routing function register hota hai
graph.compile()	Graph execution ke liye ready hota hai
graph.invoke()	Workflow execute hota hai aur required functions call hote hain

Iska meaning:
- Agar "priorities" key present hai → uski value milegi.
- Agar key present nahi hai → default "" milega.

result["answer"] iska mtlb answer h waha, .get m ni v hoga to wo error ni dega
.get() Ye user provide na kare toh empty string mil jayegi.

LangGraph – State Update in Nodes

1. What is State Update?

In LangGraph, a node can return a partial State containing only the fields that need to be updated. LangGraph merges these updates with the existing State.

2. Example

Initial State:

state = {
    "question": "Create a study plan",
    "topics": "Java, Python",
    "answer": ""
}

Node Function:

def planner_node(state: StudyState):

    result = "Java and Python study timetable"

    return {"answer": result}

3. Explanation

result stores the output generated by the tool or function.

return sends the updated field to LangGraph.

"answer" is the State field that needs to be updated.

result is the new value assigned to that field.

4. Updated State

After the node executes, LangGraph merges the returned update with the existing State.

{
    "question": "Create a study plan",
    "topics": "Java, Python",
    "answer": "Java and Python study timetable"
}

Step 2: Ab hum kya implement karenge?
Ek Input Preparation Node jo user query ko required fields mein convert karega.

Isse workflow kuch aisa hoga:
User Query

Input Preparation

Required details extract karna

Router

Quiz / RAG / Planner / Explainer

Example:

User input:
Generate 5 MCQs on Java.


Prepared State:
{    "question": "Generate 5 MCQs on Java",    "topic": "Java",    "number_of_questions": 5}



Iske liye hum LLM + Pydantic Structured Output use karenge.

Pydantic – BaseModel and Field()
from pydantic import BaseModel, Fieldclass QuizInput(BaseModel):    topic: str = Field(        description="Topic on which the quiz should be generated"    )    number_of_questions: int = Field(        description="Number of MCQs required"    )



1. BaseModel
- Pydantic ki base class hai.
- Isse hum structured data ka model define karte hain.
2. Model Fields
- topic aur number_of_questions class ke fields/attributes hain.
- Ye data members ki tarah kaam karte hain.
- str aur int unke data types hain.
3. Field()
- Field ka use extra information dene ke liye hota hai.
- description field ka purpose explain karta hai.
- Validation rules bhi add kar sakte hain, jaise gt=0 (value 0 se greater honi chahiye).


Concept	Meaning	Use
InMemorySaver	Temporary memory checkpointer	Conversation state save karna
Annotated	Type ke saath additional information attach karna	State mein reducer define karna
add_messages	Message reducer	Old aur new messages combine karna
HumanMessage	User ka message	User conversation store karna
AIMessage	AI ka message	AI response store karna
Annotated[list, add_messages] → Messages list mein naye messages append karne ka rule.
mtlb list ya koi data type k ngl m jo likhte wo uskodescribe krta(annotated)

add_messages → Messages ko state mein combine karta hai.



InMemorySaver → Graph state ko checkpoints mein save karta hai.



thread_id → Batata hai ki kaunsi conversation continue karni hai.

# Memory checkpointer create karo
memory = InMemorySaver()

# Graph ko memory ke saath compile karo
graph = builder.compile(checkpointer=memory)


List comprehension ka syntax hota hai:
[expression for item in iterable if condition]



Yahan:
Part	Code
Expression	f"{msg.type}: {msg.content}"
For loop	for msg in (messages or [])
Condition	if msg.content

- messages = Original conversation list.
- history = Us conversation ka readable text format.
- question = Current question.

Important terms
Term	Simple meaning
API	Frontend aur backend ke beech communication ka medium
Request	Frontend ki taraf se bheja gaya data
Response	Backend ki taraf se mila result
Endpoint	API ka specific URL
Server	Backend application jo requests handle karti hai
HTTP	Communication ke rules/protocol

Tumhare project ka example
Maan lo backend server ka address hai:
http://localhost:8000


Aur endpoint hai:
http://localhost:8000/ask


Frontend is URL par question bhejega

POST /ask


Iska matlab:
- POST = frontend backend ko data bhej raha hai.
- /ask = endpoint ka path, jo batata hai ki request kis kaam ke liye hai.

Maan lo student React chatbox mein likhta hai:

Explain Machine Learning
1. React question ko FastAPI ke paas bhejega.
2. FastAPI question receive karega.
3. FastAPI tumhare LangGraph workflow ko call karega.
4. LangGraph decide karega ki explainer tool use karna hai.
5. LLM answer generate karega.
6. FastAPI answer React ko return karega.
7. React answer screen par show karega.

Method	Purpose	Example
GET	Data lena	Get profile
POST	Data bhejna/create karna	Generate quiz
PUT	Data update karna	Update profile
DELETE	Data delete karna	Delete plan

1. FastAPI kya hai?
FastAPI Python ka ek web framework hai, jiska use Python code ko APIs ke form mein expose karne ke liye hota hai.

pip install fastapi uvicorn


Dono ka kaam samjho:
Package	Purpose
fastapi-	API endpoints create karna
uvicorn	- FastAPI application ko server par run karna

uvicorn app.main:app --reload


Is command ka meaning:
Part	Meaning
uvicorn	Server start karta hai
app.main	app folder ke andar main.py
:app	Us file ka FastAPI application object
--reload	Code change hone par server automatically restart

Swagger UI ek testing page hai, jahan tum bina React frontend banaye apne backend ke endpoints ko test kar sakti ho.
url/docs tb jo open hota wo h swagger ui
GET
/ — Home

- GET: HTTP method hai.
- /: Endpoint ka path hai.
- Home: Function ka naam Swagger UI mein description ke roop mein dikh raha hai.

Frontend se JSON
{
  "question": "Explain Machine Learning"
}


React sends JSON
FastAPI receives JSON and converts it into Python data
LangGraph processes it and returns a Python dictionary
FastAPI returns JSON to React
FastAPI automatically Python dictionary ko JSON response mein convert kar dega

if __name__ == "__main__" ka meaning
Python mein iska matlab hai:
- Agar tum file directly run karti ho, toh testing code execute hoga.
- Agar koi doosri file isse import karti hai, toh testing code execute nahi hoga.
- Lekin graph object import ho sakega.

GET                      	POST
Backend se data lena	Backend ko data bhejna


Normally manually call nahi karna.

Humne State mein pehle hi declare kar diya hai:
messages: Annotated[list, add_messages]



Isliye jab node messages key return karta hai, LangGraph reducer automatically merge karta hai.

Ab PostgreSQL integration start karte hain. Iska purpose hai conversation memory ko permanently save karna, taaki FastAPI server restart hone ke baad bhi previous chats available rahen.

InMemorySaver RAM mein conversation save karta hai. Server restart hone par memory reset ho jaati hai.

Hum ise baad mein PostgreSQL-based checkpointer se replace karenge. Iske liye Neon PostgreSQL use kar sakte hain, jisse cloud database mil jayega.
Neon PostgreSQL kya hai?










Neon

Ye ek cloud-based PostgreSQL service hai. Isse apne computer par PostgreSQL server install kiye bina online database create kar sakte hain.
Hum Neon use karenge kyunki tumhara backend bhi future mein Render par deploy hoga.

Step 3: PostgreSQL dependencies install karo
VS Code terminal open karo aur ensure karo ki tum backend folder mein ho.

Command run karo:
pip install langgraph-checkpoint-postgres psycopg[binary,pool]

langgraph-checkpoint-postgres-	LangGraph conversation checkpoints PostgreSQL mein save karega
psycopg-	Python aur PostgreSQL ke beech connection banayega
pool-	Database connections ko efficiently manage karega

pip freeze > requirements.txt
Ye command tumhare current Python environment ke installed packages ko requirements file mein likhegi.


1. Without with
Agar hum normal way mein likhein:
conn = psycopg.connect(DATABASE_URL)cur = conn.cursor()cur.execute("SELECT 1")result = cur.fetchone()cur.close()conn.close()



Yahan humein manually:
- Cursor close karna pad raha hai.
- Database connection close karna pad raha hai.
Agar beech mein error aa gaya, toh cleanup miss ho sakta hai.
2. With with
with psycopg.connect(DATABASE_URL) as conn:    with conn.cursor() as cur:        cur.execute("SELECT 1")        result = cur.fetchone()



Yahan Python automatically context ke end par cleanup manage karta hai.

Important distinction:
- Cursor ka with block end hone par cursor close ho jata hai.
- Connection ka with block end hone par transaction commit hota hai, agar sab successful raha; error aane par rollback hota hai.
- Psycopg mein connection context manager connection ko khud close nahi karta. Connection ko close karne ke liye conn.close() ya with psycopg.connect(...) as conn, conn: jaisa pattern use hota hai.

psycopg.connect()	PostgreSQL se connection banata hai.
conn.cursor()	SQL queries execute karne ke liye cursor deta hai.
PostgresSaver.from_conn_string()	LangGraph ke PostgreSQL checkpointer ka connection context banata hai

checkpointer.setup()



Ye sabse important line hai.

Iska kaam PostgreSQL database mein LangGraph ke checkpoint system ke liye required tables aur migrations create karna hai.

Simple example:

Maan lo tumhari application mein students ki information save karni hai. Toh database mein us information ko rakhne ke liye tables chahiye.

Waise hi LangGraph ko conversation checkpoints save karne ke liye apni tables chahiye.

setup() un required tables ko initialize karta hai.

python-multipart sirf file upload ka ek part hai. Ye PDF ka content read nahi karta aur na hi embeddings banata hai.Upload request se file receive karne mein help
pip install python-multipart

python-multipart kya karta hai?
Ye ek Python package/library hai.

Jab frontend se file multipart/form-data format mein aati hai, toh ye package us request ko parse karne mein FastAPI ki help karta hai.

Matlab ye backend ko incoming file data samajhne aur extract karne deta hai.
2. UploadFile kya karta hai?
Ye FastAPI ka class hai.

Iska use endpoint ke andar uploaded file ko represent aur access karne ke liye hota hai.

pip install streamlit requests