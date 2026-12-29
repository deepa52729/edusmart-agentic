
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
from difficulty.difficulty_engine import DifficultyEngine


def main():

    print("\n========== DIFFICULTY ADAPTATION TEST ==========")

    student = StudentState(
        student_id="S001",
        class_level=5
    )

    engine = DifficultyEngine()

    # Three independent topics
    topics = {
        "Angles": 0.90,
        "2D and 3D Shapes": 0.50,
        "Properties of 3D Shapes": 0.75
    }

    for topic, mastery in topics.items():

        topic_key = f"Class-5|Mathematics|1|{topic}"

        # Store topic mastery
        student.update_mastery(
            topic_key,
            mastery
        )

        # Select difficulty
        difficulty = engine.select_difficulty(
            student,
            topic_key
        )

        print("\nTopic:", topic)
        print("Mastery:", mastery)
        print("Recommended Difficulty:", difficulty)

    print("\n========== FINAL TOPIC DIFFICULTIES ==========")

    for topic_key, difficulty in student.difficulty.items():

        print(topic_key)
        print("Difficulty:", difficulty)

    # Verify expected results
    results = list(student.difficulty.values())

    assert results == ["hard", "easy", "medium"]

    print("\nSUCCESS: Topic-wise difficulty adaptation works!")


if __name__ == "__main__":
    main()
