
from models.student_state import StudentState
from models.attempt import Attempt


def update_mastery_from_attempt(
    student_state: StudentState,
    attempt: Attempt
) -> float:
    """
    Estimate mastery using smoothed topic-wise accuracy.
    StudentState.add_attempt() must be called first.
    """

    topic_key = attempt.get_topic_key()

    total_attempts = student_state.attempts.get(
        topic_key, 0
    )

    correct_answers = student_state.correct_answers.get(
        topic_key, 0
    )

    mastery_score = (
        (correct_answers + 1) /
        (total_attempts + 2)
    )

    student_state.update_mastery(
        topic_key,
        mastery_score
    )

    return mastery_score


def calculate_mastery(
    student_state: StudentState,
    topic_key: str
) -> float:
    return student_state.get_mastery(topic_key)
