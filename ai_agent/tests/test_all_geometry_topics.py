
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
from models.attempt import Attempt
from models.learning_context import LearningContext

from agent import LearningAgent


def main():

    print("\n========== EDUSMART GEOMETRY TOPIC TEST ==========")

    student = StudentState(
        student_id="S001",
        class_level=5
    )

    learning_agent = LearningAgent(student)

    # Three question-bank topics and their textbook sections
    topics = [

        {
            "topic": "2D and 3D Shapes",
            "chapter_no": "1.1",
            "chapter_name": (
                "2 Dimensional Perspective of "
                "3 Dimensional Objects"
            )
        },

        {
            "topic": "Properties of 3D Shapes",
            "chapter_no": "1.1",
            "chapter_name": (
                "2 Dimensional Perspective of "
                "3 Dimensional Objects"
            )
        },

        {
            "topic": "Angles",
            "chapter_no": "1.2",
            "chapter_name": "Introduction of Angles"
        }
    ]

    # Test every topic
    for index, item in enumerate(topics, start=1):

        print("\n========================================")
        print("TOPIC TEST", index)
        print("========================================")

        context = LearningContext(

            class_level=5,
            term="Term 1",
            subject="Mathematics",

            unit_no="1",
            unit_name="Geometry",

            chapter_no=item["chapter_no"],
            chapter_name=item["chapter_name"],

            topic=item["topic"],
            subtopic=item["topic"],

            learning_outcome=""
        )

        attempt = Attempt(

            question_id=f"GEO{index:03d}",

            learning_context=context,

            correct=True,

            difficulty="easy"
        )

        result = learning_agent.process_attempt(attempt)

        print("Topic:", result["topic"])
        print("Unit:", result["unit"])
        print("Chapter No:", result["chapter_no"])
        print("Chapter:", result["chapter"])

        print("\nTextbook Concepts:")

        for concept in result["textbook_concepts"]:
            print("-", concept)

        print("\nMastery:", round(result["mastery_score"], 2))
        print("Mastery Level:", result["mastery_level"])
        print("Difficulty:", result["difficulty"].upper())
        print("Next Action:", result["next_action"])
        print("Learning State:", result["learning_state"])

        # Verify curriculum mapping
        expected_chapter = item["chapter_no"]

        if result["chapter_no"] == expected_chapter:
            print("\nCURRICULUM MAPPING: PASSED")
        else:
            print("\nCURRICULUM MAPPING: FAILED")

    print("\n========== FINAL TEST SUMMARY ==========")

    print("Topics Tested:", len(topics))
    print("Total Attempts:", len(student.history))

    print("\nTopic-wise Mastery:")

    for topic_key, mastery in student.mastery.items():

        print(
            topic_key,
            "->",
            round(mastery, 2)
        )

    print("\n========== ALL TOPIC TESTS COMPLETED ==========")


if __name__ == "__main__":
    main()
