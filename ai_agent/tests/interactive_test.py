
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

from diagnosis.mastery import update_mastery_from_attempt
from diagnosis.diagnosis_rules import get_mastery_level
from diagnosis.diagnosis_engine import DiagnosisEngine

from difficulty.difficulty_engine import DifficultyEngine

from planner.planner import LearningPlanner
from state_machine.state_machine import LearningStateMachine


def main():

    print("\n========== EDUSMART LEARNING SYSTEM ==========")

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

    # STEP 3: Initialize AI Agent Core modules
    generator = QuestionGenerator()
    difficulty_engine = DifficultyEngine()
    diagnosis_engine = DiagnosisEngine()
    planner = LearningPlanner()
    state_machine = LearningStateMachine()

    attempts = []
    score = 0
    used_questions = set()

    # Start with easy difficulty
    current_difficulty = "easy"

    print("\n========== ADAPTIVE GEOMETRY TEST ==========")

    # STEP 4: Adaptive question loop
    for index in range(1, total_questions + 1):

        # Find unused questions at selected difficulty
        available_questions = [
            q for q in generator.question_bank
            if q["difficulty"] == current_difficulty
            and q["question"] not in used_questions
        ]

        # Fallback if selected difficulty has no questions
        if not available_questions:

            remaining_questions = [
                q for q in generator.question_bank
                if q["question"] not in used_questions
            ]

            if not remaining_questions:
                print("\nNo more questions available.")
                break

            question_data = random.choice(remaining_questions)

            print(
                "\nNo unused questions available at",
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

        # STEP 5: Shuffle options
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

        question = {
            "question_id": f"GEO{index:03d}",
            "topic": question_data["topic"],
            "difficulty": question_data["difficulty"],
            "question": question_data["question"],
            "options": option_dict,
            "correct_answer": correct_answer,
            "explanation": question_data["explanation"]
        }

        # STEP 6: Display question
        print(
            f"\nQuestion {index} "
            f"({question['difficulty'].upper()}):"
        )

        print(question["question"])

        for key, value in question["options"].items():
            print(f"{key}) {value}")

        # STEP 7: Get valid answer
        while True:

            answer = input(
                "Your answer (A/B/C/D): "
            ).strip().upper()

            if answer in question["options"]:
                break

            print("Invalid option. Enter A, B, C or D.")

        # STEP 8: Check answer
        is_correct = answer == question["correct_answer"]

        if is_correct:

            score += 1
            print("Result: CORRECT")

        else:

            print("Result: WRONG")

            print(
                "Correct answer:",
                question["correct_answer"],
                ")",
                question["options"][question["correct_answer"]]
            )

        print("Explanation:", question["explanation"])

        # STEP 9: Create learning context
        if question["topic"] == "Angles":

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
            topic=question["topic"],
            subtopic=question["topic"],
            learning_outcome=question["explanation"]
        )

        # STEP 10: Create student attempt
        attempt = Attempt(
            question_id=question["question_id"],
            learning_context=context,
            correct=is_correct,
            difficulty=question["difficulty"]
        )

        # Store attempt
        student.add_attempt(attempt)
        attempts.append(attempt)

        # STEP 11: Update mastery exactly once
        mastery_score = update_mastery_from_attempt(
            student,
            attempt
        )

        print(
            "\nUpdated Mastery:",
            round(mastery_score, 2)
        )

        # STEP 12: Cognitive diagnosis
        diagnosis = diagnosis_engine.diagnose(
            student,
            attempt
        )

        print("\n---------- COGNITIVE DIAGNOSIS ----------")

        print("Mastery Level:", diagnosis.mastery_level)

        print(
            "Recommended Difficulty:",
            diagnosis.recommended_difficulty
        )

        print(
            "Learning Recommendation:",
            diagnosis.recommendation
        )

        # STEP 13: Difficulty adaptation
        current_topic_key = attempt.get_topic_key()

        current_difficulty = difficulty_engine.select_difficulty(
            student,
            current_topic_key
        )

        print(
            "\nNext Question Difficulty:",
            current_difficulty.upper()
        )

        # STEP 14: Learning Planner
        plan = planner.plan_next_action(
            student,
            current_topic_key
        )

        print("\n---------- LEARNING PLAN ----------")

        print("Next Action:", plan["action"])

        print("Description:", plan["description"])

        # STEP 15: State Machine
        current_state = state_machine.transition(
            student,
            mastery_score,
            action=plan["action"]
        )

        print("\n---------- LEARNING STATE ----------")

        print("Current State:", current_state)

    # STEP 16: Final performance report
    print("\n========== FINAL RESULT ==========")

    print("Student ID:", student_id)
    print("Total Questions:", len(attempts))
    print("Correct Answers:", score)
    print("Wrong Answers:", len(attempts) - score)

    print("Score:", f"{score}/{len(attempts)}")

    if attempts:
        accuracy = (score / len(attempts)) * 100
    else:
        accuracy = 0

    print("Overall Accuracy:", round(accuracy, 2), "%")

    # STEP 17: Topic-wise mastery report
    print("\n========== TOPIC-WISE MASTERY ==========")

    for topic_key, mastery_score in student.mastery.items():

        topic_accuracy = student.get_accuracy(topic_key)

        mastery_level = get_mastery_level(
            mastery_score
        )

        recommended_difficulty = difficulty_engine.select_difficulty(
            student,
            topic_key
        )

        print("\nTopic:", topic_key)

        print("Mastery Score:", round(mastery_score, 2))

        print(
            "Accuracy:",
            round(topic_accuracy * 100, 2),
            "%"
        )

        print("Mastery Level:", mastery_level)

        print(
            "Recommended Difficulty:",
            recommended_difficulty
        )

    # STEP 18: Final student state
    print("\n========== STUDENT STATE SUMMARY ==========")

    print(student.summary())

    print("\n========== EDUSMART TEST COMPLETED ==========")


if __name__ == "__main__":
    main()
