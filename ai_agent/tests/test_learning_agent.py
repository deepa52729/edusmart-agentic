
import sys
import os

# Add ai_agent directory to Python path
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

    print("\n========== EDUSMART LEARNING AGENT TEST ==========")

    # STEP 1: Create student
    student = StudentState(
        student_id="S001",
        class_level=5
    )

    # STEP 2: Initialize Learning Agent
    learning_agent = LearningAgent(student)

    # STEP 3: Create learning context
    context = LearningContext(

        class_level=5,
        term="Term 1",
        subject="Mathematics",

        unit_no="1",
        unit_name="Geometry",

        chapter_no="1.1",
        chapter_name=(
            "2 Dimensional Perspective of "
            "3 Dimensional Objects"
        ),

        topic="2D and 3D Shapes",
        subtopic="2D and 3D Shapes",

        learning_outcome=(
            "Understand the dimensions of "
            "2D and 3D shapes."
        )
    )

    # STEP 4: Simulate student attempts
    attempts = [

        Attempt(
            question_id="GEO001",
            learning_context=context,
            correct=True,
            difficulty="easy"
        ),

        Attempt(
            question_id="GEO002",
            learning_context=context,
            correct=True,
            difficulty="easy"
        )
    ]

    # STEP 5: Process each attempt
    for index, attempt in enumerate(attempts, start=1):

        print("\n========================================")
        print("ATTEMPT", index)
        print("========================================")

        result = learning_agent.process_attempt(attempt)

        # Student information
        print("\n--- STUDENT INFORMATION ---")
        print("Student ID:", result["student_id"])
        print("Class:", result["class_level"])
        print("Subject:", result["subject"])
        print("Term:", result["term"])

        # Curriculum information
        print("\n--- CURRICULUM INFORMATION ---")
        print("Unit No:", result["unit_no"])
        print("Unit:", result["unit"])

        print("Chapter No:", result["chapter_no"])
        print("Chapter:", result["chapter"])

        print("Topic:", result["topic"])

        print("Textbook Concepts:")

        for concept in result["textbook_concepts"]:
            print("-", concept)

        # Student answer
        print("\n--- ANSWER INFORMATION ---")
        print("Question ID:", attempt.question_id)
        print("Correct:", result["correct"])

        # Cognitive diagnosis
        print("\n--- COGNITIVE DIAGNOSIS ---")
        print("Mastery Score:", round(result["mastery_score"], 2))
        print("Mastery Level:", result["mastery_level"])

        # Difficulty adaptation
        print("\n--- DIFFICULTY ADAPTATION ---")
        print("Recommended Difficulty:", result["difficulty"].upper())

        # Learning planner
        print("\n--- LEARNING PLANNER ---")
        print("Next Action:", result["next_action"])
        print("Recommendation:", result["description"])

        # State machine
        print("\n--- LEARNING STATE ---")
        print("Current State:", result["learning_state"])

    # STEP 6: Final performance report
    print("\n========== FINAL STUDENT REPORT ==========")

    print("Student ID:", student.student_id)
    print("Class:", student.class_level)

    total_attempts = len(student.history)

    correct_answers = sum(
        1 for attempt in student.history
        if attempt.correct
    )

    wrong_answers = total_attempts - correct_answers

    accuracy = (
        (correct_answers / total_attempts) * 100
        if total_attempts > 0
        else 0
    )

    print("Total Attempts:", total_attempts)
    print("Correct Answers:", correct_answers)
    print("Wrong Answers:", wrong_answers)
    print("Overall Accuracy:", round(accuracy, 2), "%")

    # STEP 7: Topic-wise mastery report
    print("\n========== TOPIC-WISE MASTERY ==========")

    for topic_key, mastery_score in student.mastery.items():

        print("\nTopic:", topic_key)

        print(
            "Mastery:",
            round(mastery_score, 2)
        )

        print(
            "Accuracy:",
            round(student.get_accuracy(topic_key) * 100, 2),
            "%"
        )

        print(
            "Difficulty:",
            student.get_difficulty(topic_key).upper()
        )

    # STEP 8: Final student state
    print("\n========== FINAL STUDENT STATE ==========")

    print("Learning State:", student.current_state)
    print("Current Topic:", student.current_topic)

    print("\n========== STUDENT SUMMARY ==========")
    print(student.summary())

    print("\n========== LEARNING AGENT TEST COMPLETED ==========")


if __name__ == "__main__":
    main()
