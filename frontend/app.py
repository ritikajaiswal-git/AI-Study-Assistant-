import streamlit as st
import requests
import uuid
import json
from json_repair import repair_json

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

#BACKEND_URL = "http://127.0.0.1:8000"
import os

BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://127.0.0.1:8000"
)


# ==================================================
# 2. PROFESSIONAL DARK THEME
# ==================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #0f172a;
    color: #f1f5f9;
}

/* Main content */
[data-testid="stMain"] {
    background-color: #0f172a;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #334155;
}

[data-testid="stSidebar"] * {
    color: #f1f5f9;
}

/* Headings */
h1, h2, h3, h4 {
    color: #f8fafc !important;
}

/* Normal text */
p, label, li {
    color: #cbd5e1;
}

/* Hero section */
.hero {
    padding: 34px;
    border-radius: 18px;
    background: linear-gradient(120deg, #172554, #2563eb);
    border: 1px solid #3b82f6;
    margin-bottom: 28px;
}

.hero h1 {
    color: white !important;
    font-size: 34px;
    margin-bottom: 10px;
}

.hero p {
    color: #dbeafe !important;
    font-size: 16px;
}

/* Feature cards */
.feature-card {
    background: #1e293b;
    padding: 24px;
    border-radius: 14px;
    border: 1px solid #334155;
    min-height: 150px;
    margin-bottom: 15px;
}

.feature-card h3 {
    color: #60a5fa !important;
    margin-bottom: 12px;
}

.feature-card p {
    color: #cbd5e1 !important;
    font-size: 15px;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: #1e293b !important;
    color: #f8fafc !important;
    border: 1px solid #475569 !important;
    border-radius: 9px !important;
}

/* Input placeholders */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #94a3b8 !important;
}

/* Select box */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #1e293b;
    color: #f8fafc;
    border-color: #475569;
}

/* Buttons */
div.stButton > button {
    background-color: #2563eb;
    color: white !important;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    min-height: 44px;
}

div.stButton > button:hover {
    background-color: #1d4ed8;
    border: 1px solid #60a5fa;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: #1e293b;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 12px;
}

/* Chat input */
[data-testid="stChatInput"] textarea {
    background-color: #1e293b !important;
    color: white !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #1e293b;
    border: 1px solid #334155;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #60a5fa !important;
}

/* Divider */
hr {
    border-color: #334155 !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 13px;
    padding: 20px;
}

/* AI generated response styling */
[data-testid="stMarkdownContainer"] {
    color: #f1f5f9 !important;
    opacity: 1 !important;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #e2e8f0 !important;
    font-size: 16px;
    line-height: 1.8;
    opacity: 1 !important;
}

[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4 {
    color: #ffffff !important;
    opacity: 1 !important;
}

[data-testid="stMarkdownContainer"] strong {
    color: #ffffff !important;
}

[data-testid="stMarkdownContainer"] a {
    color: #60a5fa !important;
}

/* Output containers */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #172554;
    border: 1px solid #334f85;
    border-radius: 14px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. SESSION STATE
# ==================================================

defaults = {
    "document_id": None,
    "thread_id": str(uuid.uuid4()),
    "chat_history": [],
    "last_result": None,
    "last_result_type": None
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# ==================================================
# 4. BACKEND CONNECTION
# ==================================================

def ask_backend(question, use_pdf=False):

    payload = {
        "question": question,
        "thread_id": st.session_state["thread_id"],
        "document_id": (
            st.session_state["document_id"]
            if use_pdf else ""
        )
    }

    try:

        response = requests.post(
            f"{BACKEND_URL}/ask",
            json=payload,
            timeout=300
        )

        response.raise_for_status()

        result = response.json()

        return result.get(
            "answer",
            "No answer received from backend."
        )

    except requests.exceptions.ConnectionError:

        st.error(
            "Backend connection failed. "
            "Please start your FastAPI server."
        )

    except requests.exceptions.Timeout:

        st.error("Request timed out. Please try again.")

    except requests.exceptions.HTTPError:

        st.error(f"Backend error: {response.text}")

    except requests.exceptions.RequestException as e:

        st.error(f"Something went wrong: {e}")

    return None


# ==================================================
# QUIZ RESULT RENDERER
# ==================================================

def render_quiz(result):

    try:
        # JSON string ko Python dictionary mein convert karna
        if isinstance(result, str):

            result = result.strip()

            # Agar response code block ya extra text ke saath ho
            if "```" in result:
                result = result.split("```", 1)[1]
                if result.lstrip().startswith("json"):
                    result = result.lstrip()[4:]
                result = result.split("```", 1)[0].strip()

            # JSON object extract karna
            if not result.startswith("{"):
                start_index = result.find("{")
                end_index = result.rfind("}")
                if start_index != -1 and end_index > start_index:
                    result = result[start_index:end_index + 1]

            quiz_data = json.loads(result)

        else:
            quiz_data = result

        questions = quiz_data.get("questions", [])

        if not questions:
            st.warning("No questions found in the generated quiz.")
            return

        st.markdown(
            f"**Topic:** {quiz_data.get('topic', 'Practice Quiz')}"
        )

        st.caption(f"Total Questions: {len(questions)}")

        st.divider()

        # Interactive quiz form
        with st.form("quiz_form"):

            answers = {}

            for i, question in enumerate(questions):

                with st.container(border=True):

                    st.markdown(f"### Question {i + 1}")

                    st.markdown(
                        f"**{question.get('question', '')}**"
                    )

                    options = [
                        ("A", question.get("option_a", "")),
                        ("B", question.get("option_b", "")),
                        ("C", question.get("option_c", "")),
                        ("D", question.get("option_d", ""))
                    ]

                    formatted_options = [
                        f"{letter}. {value}"
                        for letter, value in options
                        if value
                    ]

                    answers[i] = st.radio(
                        "Select your answer:",
                        formatted_options,
                        index=None,
                        key=f"quiz_answer_{i}"
                    )

            submitted = st.form_submit_button(
                "Submit Quiz",
                type="primary",
                use_container_width=True
            )

        # Calculate score after submission
        if submitted:

            score = 0

            for i, question in enumerate(questions):

                selected = answers[i]

                correct = str(
                    question.get("correct_answer", "")
                ).strip().upper()

                selected_letter = (
                    selected.split(".", 1)[0].strip().upper()
                    if selected else ""
                )

                if selected_letter == correct:
                    score += 1

            st.divider()

            st.subheader("🏆 Your Quiz Result")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Your Score", f"{score}/{len(questions)}")

            with col2:
                percentage = (score / len(questions)) * 100
                st.metric("Accuracy", f"{percentage:.1f}%")

            st.progress(percentage / 100)

            st.divider()

            st.subheader("Answer Review")

            for i, question in enumerate(questions):

                selected = answers[i]

                correct = str(
                    question.get("correct_answer", "")
                ).strip().upper()

                selected_letter = (
                    selected.split(".", 1)[0].strip().upper()
                    if selected else ""
                )

                is_correct = selected_letter == correct

                with st.container(border=True):

                    st.markdown(
                        f"**Q{i + 1}. {question.get('question', '')}**"
                    )

                    if is_correct:
                        st.success("Correct answer!")
                    else:
                        st.error(
                            f"Your answer: {selected or 'Not attempted'}"
                        )

                    st.markdown(
                        f"**Correct Answer: {correct}**"
                    )

                    st.info(
                        question.get(
                            "explanation",
                            "No explanation available."
                        )
                    )

    except (json.JSONDecodeError, AttributeError, TypeError, IndexError):

        st.warning(
            "Quiz response was not in the expected JSON format. "
            "Displaying the original response below."
        )

        st.markdown(str(result))


# ==================================================
# 5. SIDEBAR NAVIGATION
# ==================================================

with st.sidebar:

    st.markdown("# 📚 Study AI")

    st.caption("Your Agentic Learning Companion")

    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "Dashboard",
            "Upload PDF",
            "Ask from PDF",
            "Topic Explainer",
            "Quiz Generator",
            "Study Planner"
        ]
    )

    st.divider()

    st.markdown("### DOCUMENT STATUS")

    if st.session_state["document_id"]:

        st.success("PDF Connected")

    else:

        st.info("No PDF uploaded")

    st.divider()

    st.markdown("### SYSTEM STATUS")

    if st.button(
        "Check Backend",
        use_container_width=True
    ):

        try:

            response = requests.get(
                f"{BACKEND_URL}/",
                timeout=5
            )

            if response.status_code == 200:
                st.success("Backend Online")
            else:
                st.error("Backend Error")

        except requests.exceptions.RequestException:

            st.error("Backend Offline")

    st.divider()

    st.caption("AI Study Assistant | 2026")


# ==================================================
# 6. DASHBOARD
# ==================================================

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to AI Study Assistant 👋</h1>

        <p>
            Learn smarter with your personal AI learning companion.
            Upload documents, understand concepts, practice quizzes
            and organize your study schedule.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Your Learning Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "PDF Status",
            "Connected"
            if st.session_state["document_id"]
            else "Not Uploaded"
        )

    with col2:

        st.metric(
            "Chat Messages",
            len(st.session_state["chat_history"])
        )

    with col3:

        st.metric(
            "Learning Tools",
            "4"
        )

    st.divider()

    st.subheader("Explore Your Learning Tools")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="feature-card">
            <h3>📄 Document Learning</h3>
            <p>
                Upload your study PDFs and ask questions
                directly from your documents.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h3>🧠 Topic Explainer</h3>
            <p>
                Understand difficult concepts through
                simple AI-generated explanations.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="feature-card">
            <h3>📝 Quiz Generator</h3>
            <p>
                Generate practice questions and
                test your knowledge.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h3>📅 Study Planner</h3>
            <p>
                Create a personalized timetable
                for your learning goals.
            </p>
        </div>
        """, unsafe_allow_html=True)


# ==================================================
# 7. PDF UPLOAD
# ==================================================

elif page == "Upload PDF":

    st.title("📄 Upload Study Material")

    st.write(
        "Upload your PDF document to start "
        "document-based learning."
    )

    st.divider()

    uploaded_file = st.file_uploader(
        "Choose your PDF file",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.success(
            f"Selected file: {uploaded_file.name}"
        )

        if st.button(
            "Upload and Process PDF",
            type="primary",
            use_container_width=True
        ):

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    "application/pdf"
                )
            }

            try:

                with st.spinner(
                    "Uploading and processing your PDF..."
                ):

                    response = requests.post(
                        f"{BACKEND_URL}/upload",
                        files=files,
                        timeout=600
                    )

                response.raise_for_status()

                result = response.json()

                if result.get("document_id"):

                    st.session_state["document_id"] = (
                        result["document_id"]
                    )

                    st.session_state["thread_id"] = str(
                        uuid.uuid4()
                    )

                    st.session_state["chat_history"] = []

                    st.session_state["last_result"] = None

                    st.success("PDF uploaded successfully!")

                    st.write("Document ID:")

                    st.code(result["document_id"])

                    st.info(
                        "Your PDF is ready. "
                        "Go to Ask from PDF to start asking questions."
                    )

                else:

                    st.error(
                        result.get("error", "Upload failed.")
                    )

            except requests.exceptions.RequestException as e:

                st.error(f"Upload failed: {e}")


# ==================================================
# 8. ASK FROM PDF
# ==================================================

elif page == "Ask from PDF":

    st.title("💬 Chat with your PDF")

    if not st.session_state["document_id"]:

        st.warning(
            "Please upload a PDF before asking questions."
        )

    else:

        st.success("Your document is connected.")

        st.divider()

        # Display chat history
        for message in st.session_state["chat_history"]:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

        # User question
        question = st.chat_input(
            "Ask anything from your PDF..."
        )

        if question:

            st.session_state["chat_history"].append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):

                st.markdown(question)

            with st.chat_message("assistant"):

                with st.spinner(
                    "Analyzing your document..."
                ):

                    answer = ask_backend(
                        question,
                        use_pdf=True
                    )

                if answer is not None:

                    st.markdown(answer)

                    st.session_state["chat_history"].append({
                        "role": "assistant",
                        "content": answer
                    })


# ==================================================
# 9. TOPIC EXPLAINER
# ==================================================

elif page == "Topic Explainer":

    st.title("🧠 Topic Explainer")

    st.write(
        "Understand difficult concepts with simple explanations."
    )

    st.divider()

    topic = st.text_input(
        "Enter your topic",
        placeholder="Example: Machine Learning"
    )

    specific_request = st.text_area(
        "What would you like to understand?",
        placeholder=(
            "Explain with examples, step by step, "
            "or in simple language..."
        )
    )

    if st.button(
        "Explain Topic",
        type="primary",
        use_container_width=True
    ):

        if not topic.strip():

            st.warning("Please enter a topic.")

        else:

            prompt = (
                f"Explain the topic: {topic}. "
                f"Specific instructions: {specific_request}. "
                "Act as a patient teacher. "
                "Explain in simple language with examples."
            )

            with st.spinner("Preparing your explanation..."):

                result = ask_backend(prompt)

            if result is not None:

                st.session_state["last_result"] = result

                st.session_state["last_result_type"] = (
                    "explanation"
                )

    if st.session_state["last_result_type"] == "explanation":

        st.divider()

        st.subheader("✨ Your Explanation")

        with st.container(border=True):

            st.markdown(st.session_state["last_result"])


# ==================================================
# 10. QUIZ GENERATOR
# ==================================================

elif page == "Quiz Generator":

    st.title("📝 Quiz Generator")

    st.write(
        "Generate practice questions and test your knowledge."
    )

    st.divider()

    quiz_topic = st.text_input(
        "Enter quiz topic",
        placeholder="Example: Java, Python, DSA"
    )

    number_of_questions = st.number_input(
        "Number of questions",
        min_value=1,
        max_value=20,
        value=5
    )

    difficulty = st.selectbox(
        "Select difficulty",
        ["Easy", "Medium", "Hard"]
    )

    if st.button(
        "Generate Quiz",
        type="primary",
        use_container_width=True
    ):

        if not quiz_topic.strip():

            st.warning("Please enter a quiz topic.")

        else:

            prompt = (
                f"Generate a quiz on {quiz_topic}. "
                f"Generate exactly {int(number_of_questions)} MCQs. "
                f"Difficulty: {difficulty}. "
                "Give four options for each question, "
                "the correct answer and a short explanation. "
                "Format the output clearly."
            )

            with st.spinner("Generating your quiz..."):

                result = ask_backend(prompt)

            if result is not None:

                st.session_state["last_result"] = result

                st.session_state["last_result_type"] = "quiz"

    if st.session_state["last_result_type"] == "quiz":

        st.divider()

        st.subheader("📝 Generated Quiz")

        render_quiz(st.session_state["last_result"])


# ==================================================
# 11. STUDY PLANNER
# ==================================================

elif page == "Study Planner":

    st.title("📅 Study Planner")

    st.write(
        "Create a personalized timetable for your study goals."
    )

    st.divider()

    topics = st.text_area(
        "Enter topics to study",
        placeholder="Example: Java, DSA, Machine Learning"
    )

    col1, col2 = st.columns(2)

    with col1:

        study_hours = st.number_input(
            "Daily study hours",
            min_value=1,
            max_value=24,
            value=4
        )

    with col2:

        days = st.number_input(
            "Number of days",
            min_value=1,
            max_value=30,
            value=7
        )

    if st.button(
        "Generate Study Plan",
        type="primary",
        use_container_width=True
    ):

        if not topics.strip():

            st.warning("Please enter your study topics.")

        else:

            prompt = (
                f"Create a detailed study plan for these topics: {topics}. "
                f"I can study {int(study_hours)} hours per day "
                f"for {int(days)} days. "
                "Divide the topics across days. "
                "Include study sessions, breaks and revision time. "
                "Present the plan in a clear day-wise table."
            )

            with st.spinner("Creating your study plan..."):

                result = ask_backend(prompt)

            if result is not None:

                st.session_state["last_result"] = result

                st.session_state["last_result_type"] = "plan"

    if st.session_state["last_result_type"] == "plan":

        st.divider()

        st.subheader("📅 Your Personalized Study Plan")

        with st.container(border=True):

            st.markdown(st.session_state["last_result"])


# ==================================================
# 12. FOOTER
# ==================================================

st.divider()

st.markdown("""
<div class="footer">
    AI Study Assistant | Powered by LangChain,
    LangGraph and Groq
</div>
""", unsafe_allow_html=True)
