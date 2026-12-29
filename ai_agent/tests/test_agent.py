import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from agent import LearningAgent
from models.student_state import StudentState
from models.attempt import Attempt
from models.learning_context import LearningContext
from curriculum.excel_loader import ExcelCurriculumLoader


# --------------------------------------------------
# 1. Official curriculum Excel file
# --------------------------------------------------

curriculum_file = r"C:\Users\saran\Downloads\TN_State_Board_Class_1_5_Official_Verified_2026_27 (1).xlsx"


# --------------------------------------------------
# 2. Load curriculum
# --------------------------------------------------

loader = ExcelCurriculumLoader(curriculum_file)

topics = loader.get_curriculum_topic_objects()

print("Total curriculum records:", len(topics))


# --------------------------------------------------
# 3. Find a usable Class 3 Mathematics record
# --------------------------------------------------

selected_topic = None

for topic in topics:

    if (
        topic.class_level == 3
        and topic.subject
        and topic.subject.lower() == "mathematics"
    ):
        selected_topic = topic
        break


# --------------------------------------------------
# 4. Check whether a topic was found
# --------------------------------------------------

if selected_topic is None:

    print("ERROR: Class 3 Mathematics curriculum record not found.")

    sys.exit(1)


# --------------------------------------------------
# 5. Display the selected curriculum record
# --------------------------------------------------

print("\nSelected Curriculum Topic")
print("-------------------------")
print("Class:", selected_topic.class_level)
print("Term:", selected_topic.term)
print("Subject:", selected_topic.subject)
print("Unit:", selected_topic.unit_no)
print("Unit Name:", selected_topic.unit_name)
print("Chapter:", selected_topic.chapter_no)
print("Chapter Name:", selected_topic.chapter_name)
print("Topic:", selected_topic.topic)
print("Subtopic:", selected_topic.subtopic)


# --------------------------------------------------
# 6. Create Learning Context from Excel data
# --------------------------------------------------

context = LearningContext(
    class_level=selected_topic.class_level,
    term=selected_topic.term,
    subject=selected_topic.subject,
    unit_no=selected_topic.unit_no,
    unit_name=selected_topic.unit_name,
    chapter_no=selected_topic.chapter_no,
    chapter_name=selected_topic.chapter_name,
    topic=selected_topic.topic,
    subtopic=selected_topic.subtopic,
    learning_outcome=selected_topic.learning_outcome
)


# --------------------------------------------------
# 7. Create Student
# --------------------------------------------------

student = StudentState(
    student_id="S001",
    class_level=3
)


# --------------------------------------------------
# 8. Create AI Learning Agent
# --------------------------------------------------

agent = LearningAgent(
    student,
    curriculum_file
)


# --------------------------------------------------
# 9. Simulated student answers
# --------------------------------------------------

answers = [
    True,
    True,
    True,
    False,
    True,
    True
]


# --------------------------------------------------
# 10. Process student answers
# --------------------------------------------------

for number, correct in enumerate(answers, start=1):

    attempt = Attempt(
        question_id=f"Q{number}",
        learning_context=context,
        correct=correct,
        difficulty="easy"
    )

    result = agent.process_attempt(attempt)

    print(f"\nQuestion {number}")
    print("--------------------")
    print("Correct:", correct)
    print("Mastery:", result["mastery"])
    print("Mastery Level:", result["mastery_level"])
    print("Difficulty:", result["difficulty"])
    print("State:", result["state"])
    print("Next Action:", result["next_action"])