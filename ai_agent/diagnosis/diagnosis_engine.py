
from models.student_state import StudentState
from models.attempt import Attempt
from models.diagnosis import Diagnosis

from diagnosis.mastery import calculate_mastery

from diagnosis.diagnosis_rules import (
    get_mastery_level,
    get_recommended_difficulty
)


class DiagnosisEngine:

    def diagnose(
        self,
        student_state: StudentState,
        attempt: Attempt
    ) -> Diagnosis:

        # 1. Get topic key
        topic_key = attempt.get_topic_key()

        # 2. Get total attempts
        total_attempts = student_state.attempts.get(
            topic_key, 0
        )

        # 3. Get correct answers
        correct_answers = student_state.correct_answers.get(
            topic_key, 0
        )

        # 4. Calculate accuracy
        accuracy = student_state.get_accuracy(topic_key)

        # 5. Get mastery score
        mastery_score = calculate_mastery(
            student_state,
            topic_key
        )

        # 6. Identify mastery level
        mastery_level = get_mastery_level(
            mastery_score
        )

        # 7. Recommend difficulty
        recommended_difficulty = get_recommended_difficulty(
            mastery_score
        )

        # 8. Generate recommendation
        if mastery_level == "Weak":

            recommendation = (
                "Review basic concepts and practice easy questions."
            )

        elif mastery_level == "Developing":

            recommendation = (
                "Reinforce the concepts through easy practice questions."
            )

        elif mastery_level == "Good":

            recommendation = (
                "Practice medium-level questions."
            )

        else:

            recommendation = (
                "Try harder questions to strengthen mastery."
            )

        # 9. Store recommended difficulty
        student_state.set_difficulty(
            topic_key,
            recommended_difficulty
        )

        # 10. Display diagnosis report
        print("\n========== COGNITIVE DIAGNOSIS ==========")

        print("Topic:", attempt.learning_context.topic)
        print("Total Attempts:", total_attempts)
        print("Correct Answers:", correct_answers)
        print(f"Accuracy: {accuracy * 100:.2f}%")
        print(f"Mastery Score: {mastery_score:.2f}")
        print("Mastery Level:", mastery_level)
        print("Recommended Difficulty:", recommended_difficulty)
        print("Recommendation:", recommendation)

        # 11. Return diagnosis
        return Diagnosis(
            student_id=student_state.student_id,
            topic=topic_key,
            mastery_score=mastery_score,
            mastery_level=mastery_level,
            recommended_difficulty=recommended_difficulty,
            recommendation=recommendation
        )
