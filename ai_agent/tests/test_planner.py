
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from models.student_state import StudentState
from planner.planner import LearningPlanner


student = StudentState(
    student_id="S001",
    class_level=5
)

planner = LearningPlanner()

test_scores = [0.20, 0.50, 0.75, 0.90]

for score in test_scores:

    topic_key = f"Test-Topic-{score}"

    student.update_mastery(topic_key, score)

    print("\n----------------------------")
    print("Mastery Score:", score)

    plan = planner.plan_next_action(
        student,
        topic_key
    )

    print("Mastery Level:", plan["mastery_level"])
    print("Difficulty:", plan["difficulty"])
    print("Action:", plan["action"])
    print("Recommendation:", plan["description"])
