# AI Study Assistant

An AI-powered learning companion that helps students understand concepts, interact with study materials, generate quizzes, and plan their studies.

## Features

- **PDF Q&A:** Upload PDFs and ask document-based questions.
- **RAG Pipeline:** Context-aware retrieval using embeddings and FAISS.
- **Topic Explainer:** Generate explanations for complex topics.
- **Quiz Generator:** Create interactive quizzes with performance evaluation.
- **Study Planner:** Generate structured study schedules.
- **Conversational Memory:** Maintain context across interactions.

## Tech Stack

| Component | Technologies |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI, Python |
| AI & Agents | LangChain, LangGraph, Groq |
| RAG & Vector Search | FAISS, Sentence Transformers |
| Database | PostgreSQL |
| Document Processing | PDF Loader, Text Chunking |

## Project Structure

```text
AI-Study-Assistant/
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   ├── llm/
│   │   ├── prompts/
│   │   ├── rag/
│   │   ├── tools/
│   │   └── main.py
│   ├── data/
│   ├── requirements.txt
│   └── setup_checkpointer.py
├── frontend/
│   └── app.py
├── docs/
│   └── learning_notes.md
├── tests/
├── .env.example
└── .gitignore
```

## How It Works

1. **User Interaction:** Users interact with the Streamlit frontend to access different learning features.
2. **API Communication:** The frontend sends requests to the FastAPI backend.
3. **Agent Processing:** LangGraph coordinates the AI workflow and invokes the relevant tools.
4. **RAG Pipeline:** For PDF-based queries, documents are processed, converted into embeddings, and stored in FAISS for relevant context retrieval.
5. **AI Response:** The LLM generates responses based on the user's query and retrieved context.
6. **Conversation Memory:** PostgreSQL maintains conversation state across interactions.

## Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/ritikajaiswal-git/AI-Study-Assistant-.git
cd AI-Study-Assistant-
```

**2. Create and activate a virtual environment**

```bash
python -m venv .venv
```

**3. Install dependencies**

```bash
pip install -r backend/requirements.txt
```

**4. Configure environment variables**

Create a `.env` file using `.env.example` and add the required API keys and database credentials.

**5. Run the backend**

```bash
cd backend
uvicorn app.main:app --reload
```

**6. Run the frontend** (in a separate terminal)

```bash
cd frontend
streamlit run app.py
```

## Future Improvements

- Enhanced agent workflows.
- Improved learning progress tracking.

---

**Built with Python and Agentic AI.**