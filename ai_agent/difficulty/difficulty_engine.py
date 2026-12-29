from models.student_state import StudentState
from diagnosis.diagnosis_rules import get_recommended_difficulty


class DifficultyEngine:

    def select_difficulty(
        self,
        student_state: StudentState,
        topic_key: str
    ) -> str:
        """
        Select the difficulty of the next question
        based on the student's current mastery.
        """

        mastery_score = student_state.get_mastery(topic_key)

        difficulty = get_recommended_difficulty(
            mastery_score
        )

        student_state.set_difficulty(
            topic_key,
            difficulty
        )

        return difficulty