
from models.student_state import StudentState
from diagnosis.diagnosis_rules import get_mastery_level


class LearningPlanner:

    def plan_next_action(
        self,
        student_state: StudentState,
        topic_key: str
    ) -> dict:
        """
        Decide the next learning action based on
        the student's mastery and difficulty.
        """

        mastery_score = student_state.get_mastery(
            topic_key
        )

        mastery_level = get_mastery_level(
            mastery_score
        )

        difficulty = student_state.get_difficulty(
            topic_key
        )

        if mastery_level == "Weak":

            action = "REVIEW"
            description = (
                "Revise the basic concepts of this topic "
                "before attempting more questions."
            )

        elif mastery_level == "Developing":

            action = "PRACTICE"
            description = (
                "Continue practising easy questions "
                "to strengthen understanding."
            )

        elif mastery_level == "Good":

            action = "PRACTICE"
            description = (
                "Practise medium-level questions "
                "to improve understanding."
            )

        else:

            action = "CHALLENGE"
            description = (
                "Attempt hard-level questions "
                "to further strengthen understanding."
            )

        return {
            "topic": topic_key,
            "mastery_score": mastery_score,
            "mastery_level": mastery_level,
            "difficulty": difficulty,
            "action": action,
            "description": description
        }
