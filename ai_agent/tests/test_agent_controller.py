
import sys
from pathlib import Path

# Add ai_agent folder to Python path
AI_AGENT_PATH = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(AI_AGENT_PATH))

from models.student_state import StudentState
from models.learning_context import LearningContext
from agent_controller import AgentController


# STEP 1: Create student
student = StudentState(
    student_id="S001",
    class_level=5
)

# STEP 2: Initialize controller
controller = AgentController(student)

# STEP 3: Create learning context
context = LearningContext(
    class_level=5,
    term="Term 1",
    subject="Mathematics",
    unit_no="1",
    unit_name="Geometry",
    chapter_no="1.1",
    chapter_name="2 Dimensional Perspective of 3 Dimensional Objects",
    topic="2D and 3D Shapes",
    subtopic="2D and 3D Shapes",
    learning_outcome="Understanding 2D and 3D shapes"
)

print("\n===== ADAPTIVE LEARNING TEST =====")

# STEP 4: Select first question
question = controller.select_question(
    topic="2D and 3D Shapes",
    difficulty="easy"
)

if question is None:
    print("No question available.")
    raise SystemExit

print("\nFIRST QUESTION:")
print(question["question"])

# STEP 5: Simulate student's correct answer
selected_option = question["correct_answer"]

print("\nStudent selected:", selected_option)

# STEP 6: Submit answer to Learning Agent
result = controller.submit_answer(
    question,
    selected_option,
    context
)

print("\nANSWER RESULT:")
print("Correct:", result["correct"])

agent_result = result["agent_result"]

print("\nAGENT ANALYSIS:")
print("Mastery:", agent_result["mastery_score"])
print("Mastery Level:", agent_result["mastery_level"])
print("Recommended Difficulty:", agent_result["recommended_difficulty"])
print("Next Action:", agent_result["next_action"])
print("Learning State:", agent_result["learning_state"])

# STEP 7: Select next question automatically
next_question = controller.get_next_question(
    topic="2D and 3D Shapes",
    result=agent_result
)

print("\nNEXT QUESTION:")

if next_question:
    print(next_question["question"])
    print("Selected Difficulty:", next_question["difficulty"])
else:
    print("No unused questions remain for this topic.")

print("\n===== TEST COMPLETED =====")
