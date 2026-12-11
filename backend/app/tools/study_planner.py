
from langchain.tools import tool
from app.llm.llm_setup import model


# ==========================================
# 1. LLM-BASED STUDY PLANNER (ACTIVE)
# ==========================================

@tool
def create_study_plan(
    topics: str,
    hours_per_day: int,
    number_of_days: int,
    priorities: str = "",
    exam_dates: str = "",
    difficulty: str = ""
) -> str:
    """Create a personalized study timetable based on topics, priorities, exam dates and difficulty."""

    if not topics.strip() or hours_per_day <= 0 or number_of_days <= 0:
        return "Please provide valid topics, study hours and number of days."

    prompt = f"""
    You are an intelligent AI study planner.

    Create a personalized study timetable using these details:

    Topics: {topics}
    Available hours per day: {hours_per_day}
    Number of days: {number_of_days}
    Subject priorities: {priorities or "Not specified"}
    Exam dates: {exam_dates or "Not specified"}
    Subject difficulty: {difficulty or "Not specified"}

    Instructions:
    1. Prioritize subjects based on exam dates, importance and difficulty.
    2. Allocate more time to difficult and high-priority subjects.
    3. Distribute topics properly across the available days.
    4. Include short breaks between study sessions.
    5. Include regular revision sessions.
    6. Avoid overloading any single day.
    7. Ensure total study time does not exceed daily available hours.
    8. Provide a clear daily timetable in table format.
    9. Explain briefly why certain subjects received higher priority.

    Use simple, student-friendly language.
    """

    response = model.invoke(prompt)

    return response.content


# ==========================================
# 2. MANUAL PYTHON STUDY PLANNER (REFERENCE)
# Preserved for future use and comparison.
# ==========================================

# from langchain.tools import tool

# @tool
# def study_planner(topics: list[str], study_hours: float, days: int) -> str:
#     """Generate a daily study timetable based on topics, available hours and days."""

#     # Validate inputs
#     if not topics or study_hours <= 0 or days <= 0:
#         return "Please provide valid topics, study hours and days."

#     # Remove empty and duplicate topics
#     topics = list(dict.fromkeys(
#         topic.strip() for topic in topics if topic.strip()
#     ))

#     if not topics:
#         return "Please provide at least one valid topic."

#     # Convert hours into minutes
#     daily_minutes = int(study_hours * 60)
#     break_minutes = 10

#     # Calculate available study time
#     study_minutes = daily_minutes - break_minutes * (len(topics) - 1)

#     if study_minutes < len(topics):
#         return "Not enough time for all topics with the selected breaks."

#     # Divide time equally among topics
#     base_time = study_minutes // len(topics)
#     extra_time = study_minutes % len(topics)

#     plan = "YOUR STUDY PLAN\n"

#     # Generate daily timetable
#     for day in range(days):
#         plan += f"\nDay {day + 1}:\n"
#         current_time = 0

#         for i, topic in enumerate(topics):
#             duration = base_time + (1 if i < extra_time else 0)

#             start = current_time
#             end = start + duration

#             plan += (
#                 f"{topic}: {start // 60:02d}:{start % 60:02d} - "
#                 f"{end // 60:02d}:{end % 60:02d}\n"
#             )

#             current_time = end

#             # Add break between topics
#             if i < len(topics) - 1:
#                 current_time += break_minutes
#                 plan += "10-minute break\n"

#     return plan
