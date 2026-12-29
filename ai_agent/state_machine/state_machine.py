
from models.student_state import StudentState


class LearningStateMachine:

    INITIAL = "INITIAL"
    LEARNING = "LEARNING"
    PRACTICE = "PRACTICE"
    ASSESSMENT = "ASSESSMENT"
    MASTERED = "MASTERED"

    def transition(
        self,
        student_state: StudentState,
        mastery_score: float,
        action: str = "PRACTICE"
    ) -> str:

        # STEP 1: Get the current topic
        topic_key = student_state.get_current_topic()

        if topic_key is None:
            raise ValueError("No current topic is assigned.")

        # STEP 2: Get this topic's learning state
        current_state = student_state.get_topic_state(topic_key)

        # STEP 3: Determine the next state
        if current_state == self.INITIAL:

            next_state = self.LEARNING

        elif current_state == self.LEARNING:

            if action == "REVIEW":
                next_state = self.LEARNING
            else:
                next_state = self.PRACTICE

        elif current_state == self.PRACTICE:

            if action == "REVIEW":
                next_state = self.LEARNING

            elif mastery_score >= 0.85:
                next_state = self.ASSESSMENT

            else:
                next_state = self.PRACTICE

        elif current_state == self.ASSESSMENT:

            if mastery_score >= 0.85:
                next_state = self.MASTERED
            else:
                next_state = self.PRACTICE

        elif current_state == self.MASTERED:

            if mastery_score < 0.70:
                next_state = self.PRACTICE
            else:
                next_state = self.MASTERED

        else:

            next_state = self.INITIAL

        # STEP 4: Save state for this particular topic
        student_state.set_topic_state(
            topic_key,
            next_state
        )

        # STEP 5: Return updated state
        return next_state
