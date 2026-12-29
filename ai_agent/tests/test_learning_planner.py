
import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from models.student_state import StudentState
from planner.planner import LearningPlanner


def main():

    print("\n========== LEARNING PLANNER TEST ==========")

    student = StudentState(
        student_id="S001",
        class_level=5
    )

    planner = LearningPlanner()

    topics = {
        "2D and 3D Shapes": 0.20,
        "Properties of 3D Shapes": 0.50,
        "Angles": 0.75,
        "Symmetry": 0.90
    }

    expected_actions = [
        "REVIEW",
        "PRACTICE",
        "PRACTICE",
        "CHALLENGE"
    ]

    actual_actions = []

    for index, (topic, mastery) in enumerate(topics.items()):

        topic_key = f"Class-5|Mathematics|1|{topic}"

        student.update_mastery(topic_key, mastery)

        # Set difficulty for this topic
        from diagnosis.diagnosis_rules import get_recommended_difficulty

        difficulty = get_recommended_difficulty(mastery)

        student.set_difficulty(topic_key, difficulty)

        # Generate learning plan
        plan = planner.plan_next_action(
            student,
            topic_key
        )

        actual_actions.append(plan["action"])

        print("\nTopic:", topic)
        print("Mastery:", plan["mastery_score"])
        print("Mastery Level:", plan["mastery_level"])
        print("Difficulty:", plan["difficulty"])
        print("Next Action:", plan["action"])
        print("Recommendation:", plan["description"])

    print("\n========== TEST VERIFICATION ==========")

    assert actual_actions == expected_actions

    print("All four learning plans are correct!")
    print("\nSUCCESS: Learning Planner test passed!")


if __name__ == "__main__":
    main()
