
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from models.student_state import StudentState
from state_machine.state_machine import LearningStateMachine


student = StudentState(
    student_id="S001",
    class_level=5
)

machine = LearningStateMachine()

print("\n========== STATE MACHINE TEST ==========")

test_cases = [
    (0.20, "REVIEW"),
    (0.50, "PRACTICE"),
    (0.90, "CHALLENGE"),
    (0.90, "CHALLENGE")
]

for mastery, action in test_cases:

    print("\n----------------------------")
    print("Current State:", student.current_state)
    print("Mastery:", mastery)
    print("Planner Action:", action)

    next_state = machine.transition(
        student,
        mastery,
        action
    )

    print("Next State:", next_state)

print("\n========== TEST COMPLETED ==========")
