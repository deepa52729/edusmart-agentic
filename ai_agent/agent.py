
from models.student_state import StudentState
from models.attempt import Attempt

from diagnosis.mastery import update_mastery_from_attempt
from diagnosis.diagnosis_engine import DiagnosisEngine

from difficulty.difficulty_engine import DifficultyEngine
from planner.planner import LearningPlanner
from state_machine.state_machine import LearningStateMachine

# Curriculum mapping
from curriculum.geometry_mapping import get_geometry_topic


class LearningAgent:

    def __init__(self, student_state: StudentState):

        self.student_state = student_state

        # Initialize AI Agent Core modules
        self.diagnosis_engine = DiagnosisEngine()
        self.difficulty_engine = DifficultyEngine()
        self.planner = LearningPlanner()
        self.state_machine = LearningStateMachine()

    def process_attempt(self, attempt: Attempt) -> dict:

        # STEP 1: Store student answer
        self.student_state.add_attempt(attempt)

        # STEP 2: Get topic information
        topic_key = attempt.get_topic_key()
        context = attempt.learning_context

        # STEP 3: Retrieve textbook curriculum mapping
        curriculum_details = get_geometry_topic(context.topic)

        # STEP 4: Update current topic
        self.student_state.set_current_topic(topic_key)

        # STEP 5: Update mastery exactly once
        mastery_score = update_mastery_from_attempt(
            self.student_state,
            attempt
        )

        # STEP 6: Cognitive diagnosis
        diagnosis = self.diagnosis_engine.diagnose(
            self.student_state,
            attempt
        )

        # STEP 7: Difficulty adaptation
        difficulty = self.difficulty_engine.select_difficulty(
            self.student_state,
            topic_key
        )

        # STEP 8: Learning Planner
        plan = self.planner.plan_next_action(
            self.student_state,
            topic_key
        )

        # STEP 9: State Machine
        current_state = self.state_machine.transition(
            self.student_state,
            mastery_score,
            action=plan["action"]
        )

        # STEP 10: Retrieve curriculum information
        if curriculum_details:

            unit_no = curriculum_details["unit_no"]
            unit_name = curriculum_details["unit_name"]

            chapter_no = curriculum_details["chapter_no"]
            chapter_name = curriculum_details["chapter_name"]

            textbook_concepts = curriculum_details["textbook_concepts"]

        else:

            # Fallback when topic mapping is unavailable
            unit_no = context.unit_no
            unit_name = context.unit_name

            chapter_no = context.chapter_no
            chapter_name = context.chapter_name

            textbook_concepts = []

        # STEP 11: Collect student performance
        total_attempts = self.student_state.attempts.get(
            topic_key, 0
        )

        correct_answers = self.student_state.correct_answers.get(
            topic_key, 0
        )

        accuracy = self.student_state.get_accuracy(
            topic_key
        )

        # STEP 12: Return complete agent result
        return {

            # Student information
            "student_id": self.student_state.student_id,
            "class_level": context.class_level,
            "subject": context.subject,
            "term": context.term,

            # Curriculum information
            "unit_no": unit_no,
            "unit": unit_name,
            "chapter_no": chapter_no,
            "chapter": chapter_name,
            "topic": context.topic,
            "textbook_concepts": textbook_concepts,

            # Answer information
            "question_id": attempt.question_id,
            "correct": attempt.correct,

            # Student performance
            "total_attempts": total_attempts,
            "correct_answers": correct_answers,
            "accuracy": accuracy,

            # Cognitive diagnosis
            "mastery_score": mastery_score,
            "mastery_level": diagnosis.mastery_level,

            # Difficulty adaptation
            "difficulty": difficulty,
            "recommended_difficulty": diagnosis.recommended_difficulty,

            # Learning planner
            "next_action": plan["action"],
            "description": plan["description"],

            # State machine
            "learning_state": current_state
        }
