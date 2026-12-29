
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

from state_machine.state_machine import LearningStateMachine


def main():

    print("\n========== TOPIC-WISE STATE TEST ==========")

    student = StudentState(
        student_id="S001",
        class_level=5
    )

    state_machine = LearningStateMachine()

    topics = [
        ("2D and 3D Shapes", "1.1"),
        ("Properties of 3D Shapes", "1.1"),
        ("Angles", "1.2")
    ]

    for index, (topic, chapter) in enumerate(topics, start=1):

        context = LearningContext(
            class_level=5,
            term="Term 1",
            subject="Mathematics",
            unit_no="1",
            unit_name="Geometry",
            chapter_no=chapter,
            chapter_name="Geometry",
            topic=topic,
            subtopic=topic,
            learning_outcome=""
        )

        attempt = Attempt(
            question_id=f"GEO{index:03d}",
            learning_context=context,
            correct=True,
            difficulty="easy"
        )

        student.add_attempt(attempt)

        topic_key = attempt.get_topic_key()

        student.set_current_topic(topic_key)

        # Set initial topic state
        next_state = state_machine.transition(
            student,
            mastery_score=0.67,
            action="PRACTICE"
        )

        print("\nTopic:", topic)
        print("Learning State:", next_state)

    print("\n========== INDEPENDENT TOPIC STATES ==========")

    for topic_key, state in student.topic_states.items():

        print("\nTopic:", topic_key)
        print("State:", state)

    print("\n========== TEST COMPLETED ==========")


if __name__ == "__main__":
    main()
