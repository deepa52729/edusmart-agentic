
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
from state_machine.state_machine import LearningStateMachine


def main():

    print("\n========== INDEPENDENT STATE TRANSITION TEST ==========")

    student = StudentState(
        student_id="S001",
        class_level=5
    )

    state_machine = LearningStateMachine()

    # Create three separate topic keys
    topics = [
        "Class-5|Mathematics|1|1.1|2D and 3D Shapes",
        "Class-5|Mathematics|1|1.1|Properties of 3D Shapes",
        "Class-5|Mathematics|1|1.2|Angles"
    ]

    # Initialize all topics
    for topic in topics:
        student.set_current_topic(topic)

    # Set different states for different topics
    student.set_topic_state(topics[0], "LEARNING")
    student.set_topic_state(topics[1], "PRACTICE")
    student.set_topic_state(topics[2], "MASTERED")

    print("\n========== BEFORE TRANSITIONS ==========")

    for topic in topics:
        print(topic.split("|")[-1], ":", student.get_topic_state(topic))

    # Transition only the first topic
    student.set_current_topic(topics[0])

    next_state = state_machine.transition(
        student,
        mastery_score=0.50,
        action="PRACTICE"
    )

    print("\nAfter transitioning 2D and 3D Shapes:")
    print("New State:", next_state)

    print("\n========== AFTER TRANSITIONS ==========")

    for topic in topics:
        print(topic.split("|")[-1], ":", student.get_topic_state(topic))

    # Verify independent states
    assert student.get_topic_state(topics[0]) == "PRACTICE"
    assert student.get_topic_state(topics[1]) == "PRACTICE"
    assert student.get_topic_state(topics[2]) == "MASTERED"

    print("\nSUCCESS: Topic states are independent!")


if __name__ == "__main__":
    main()
