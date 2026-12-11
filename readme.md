# AI Study Assistant – Agentic Learning Companion

## Project Overview

An AI-powered study assistant designed to help students understand topics, generate quizzes, create study plans, and learn from their uploaded study materials.

## Project Structure

```text
AI-STUDY-ASSISTANT/
│
├── backend/
│   ├── __init__.py
│   │
│   └── app/
│       ├── __init__.py
│       ├── main.py
│       │
│       ├── llm/
│       │   ├── __init__.py
│       │   └── llm_setup.py
│       │
│       ├── prompts/
│       │   ├── __init__.py
│       │   └── prompt_templates.py
│       │
│       ├── tools/
│       │   ├── __init__.py
│       │   ├──  study_planner.py
│       │   ├── quiz_generator.py
│       │   └── topic_explainer.py
│       │
│       └── agents/
│           ├── __init__.py
│           └── study_agent.py
│
├── frontend/
│
├── tests/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Tech Stack

- Python
- LangChain
- LangGraph
- Groq
- FastAPI
- React
- PostgreSQL

## Project Development

The project will be developed step by step, with each module implemented and tested independently before integration.