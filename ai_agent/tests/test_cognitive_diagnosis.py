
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

from diagnosis.mastery import update_mastery_from_attempt
from diagnosis.diagnosis_engine import DiagnosisEngine


def create_attempt(student, topic, question_id, correct):

    context = LearningContext(
        class_level=5,
        term="Term 1",
        subject="Mathematics",
        unit_no="1",
        unit_name="Geometry",
        chapter_no="1.1",
        chapter_name="Geometry",
        topic=topic,
        subtopic=topic,
        learning_outcome=""
    )

    attempt = Attempt(
        question_id=question_id,
        learning_context=context,
        correct=correct,
        difficulty="easy"
    )

    student.add_attempt(attempt)

    update_mastery_from_attempt(student, attempt)

    return attempt


def run_scenario(name, answers):

    print("\n==========", name, "==========")

    student = StudentState(
        student_id="TEST001",
        class_level=5
    )

    diagnosis_engine = DiagnosisEngine()

    for index, answer in enumerate(answers, start=1):

        attempt = create_attempt(
            student,
            "2D and 3D Shapes",
            f"Q{index:03d}",
            answer
        )

        diagnosis = diagnosis_engine.diagnose(
            student,
            attempt
        )

        print(
            f"Attempt {index}: "
            f"Correct={answer}, "
            f"Mastery={diagnosis.mastery_score:.2f}, "
            f"Level={diagnosis.mastery_level}, "
            f"Difficulty={diagnosis.recommended_difficulty}"
        )


def main():

    print("\n========== COGNITIVE DIAGNOSIS TESTING ==========")

    # Scenario 1: All answers correct
    run_scenario(
        "ALL CORRECT ANSWERS",
        [True, True, True, True]
    )

    # Scenario 2: Some answers correct
    run_scenario(
        "MIXED ANSWERS",
        [True, False, True, False]
    )

    # Scenario 3: All answers incorrect
    run_scenario(
        "ALL INCORRECT ANSWERS",
        [False, False, False, False]
    )

    print("\n========== TESTING COMPLETED ==========")


if __name__ == "__main__":
    main()
