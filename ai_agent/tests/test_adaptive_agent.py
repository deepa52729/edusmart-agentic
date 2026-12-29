import sys
import os
import random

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

from question_generation.question_generator import QuestionGenerator
from agent import LearningAgent


def main():

    print("\n========== EDUSMART ADAPTIVE LEARNING AGENT ==========")

    # STEP 1: Student details
    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID is required.")
        return

    class_level = 5
    subject = "Mathematics"
    term = "Term 1"
    total_questions = 5

    print("\nClass:", class_level)
    print("Subject:", subject)
    print("Term:", term)
    print("Unit: 1 - Geometry")

    # STEP 2: Create student cognitive state
    student = StudentState(
        student_id=student_id,
        class_level=class_level
    )

    # STEP 3: Initialize Question Generator and Agent
    generator = QuestionGenerator()
    learning_agent = LearningAgent(student)

    used_questions = set()
    attempts = []
    score = 0

    current_difficulty = "easy"

    # STEP 4: Adaptive question loop
    for index in range(1, total_questions + 1):

        print("\n===================================")
        print("QUESTION", index)
        print("===================================")

        # Select an unused question at current difficulty
        available_questions = [
            q for q in generator.question_bank
            if q["difficulty"] == current_difficulty
            and q["question"] not in used_questions
        ]

        # Fallback if no questions exist at selected difficulty
        if not available_questions:

            remaining_questions = [
                q for q in generator.question_bank
                if q["question"] not in used_questions
            ]

            if not remaining_questions:
                print("No more questions available.")
                break

            question_data = random.choice(remaining_questions)

            print(
                "No unused questions at",
                current_difficulty,
                "difficulty."
            )

            print(
                "Selecting",
                question_data["difficulty"],
                "question instead."
            )

        else:
            question_data = random.choice(available_questions)

        used_questions.add(question_data["question"])

        # STEP 5: Prepare question options
        options = question_data["options"].copy()
        random.shuffle(options)

        option_dict = {
            chr(65 + i): option
            for i, option in enumerate(options)
        }

        correct_answer = next(
            key for key, value in option_dict.items()
            if value == question_data["answer"]
        )

        # STEP 6: Display question
        print("\nDifficulty:", question_data["difficulty"].upper())
        print("\n", question_data["question"])

        for key, value in option_dict.items():
            print(f"{key}) {value}")

        # STEP 7: Get student answer
        while True:

            answer = input("\nYour answer (A/B/C/D): ").strip().upper()

            if answer in option_dict:
                break

            print("Invalid option. Enter A, B, C or D.")

        # STEP 8: Check answer
        is_correct = answer == correct_answer

        if is_correct:
            score += 1
            print("\nResult: CORRECT")

        else:
            print("\nResult: WRONG")
            print(
                "Correct Answer:",
                correct_answer,
                ")",
                option_dict[correct_answer]
            )

        print("Explanation:", question_data["explanation"])

        # STEP 9: Create learning context
        if question_data["topic"] == "Angles":

            chapter_no = "1.2"
            chapter_name = "Introduction of Angles"

        else:

            chapter_no = "1.1"
            chapter_name = (
                "2 Dimensional Perspective of "
                "3 Dimensional Objects"
            )

        context = LearningContext(
            class_level=class_level,
            term=term,
            subject=subject,
            unit_no="1",
            unit_name="Geometry",
            chapter_no=chapter_no,
            chapter_name=chapter_name,
            topic=question_data["topic"],
            subtopic=question_data["topic"],
            learning_outcome=question_data["explanation"]
        )

        # STEP 10: Create student attempt
        attempt = Attempt(
            question_id=f"GEO{index:03d}",
            learning_context=context,
            correct=is_correct,
            difficulty=question_data["difficulty"]
        )

        attempts.append(attempt)

        # STEP 11: Process through Learning Agent
        result = learning_agent.process_attempt(attempt)

        # STEP 12: Display Agent decision
        print("\n---------- AGENT DECISION ----------")

        print(
            "Mastery Score:",
            round(result["mastery_score"], 2)
        )

        print(
            "Mastery Level:",
            result["mastery_level"]
        )

        print(
            "Recommended Difficulty:",
            result["difficulty"].upper()
        )

        print(
            "Next Learning Action:",
            result["next_action"]
        )

        print(
            "Learning Recommendation:",
            result["description"]
        )

        print(
            "Learning State:",
            result["learning_state"]
        )

        # STEP 13: Adapt next question difficulty
        current_difficulty = result["difficulty"]

    # STEP 14: Final performance report
    print("\n========== FINAL PERFORMANCE REPORT ==========")

    print("Student ID:", student_id)
    print("Total Questions:", len(attempts))
    print("Correct Answers:", score)
    print("Wrong Answers:", len(attempts) - score)

    if attempts:
        accuracy = (score / len(attempts)) * 100
    else:
        accuracy = 0

    print("Score:", f"{score}/{len(attempts)}")
    print("Overall Accuracy:", round(accuracy, 2), "%")

    # STEP 15: Topic-wise mastery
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
            student.get_difficulty(topic_key)
        )

    # STEP 16: Final student state
    print("\n========== STUDENT STATE SUMMARY ==========")

    print(student.summary())

    print("\n========== ADAPTIVE LEARNING TEST COMPLETED ==========")


if __name__ == "__main__":
    main()