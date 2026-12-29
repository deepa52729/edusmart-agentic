
import random

from agent import LearningAgent
from models.student_state import StudentState
from models.attempt import Attempt
from models.learning_context import LearningContext
from question_generation.question_generator import QuestionGenerator


class AgentController:

    def __init__(self, student_state):

        self.student_state = student_state
        self.learning_agent = LearningAgent(student_state)
        self.question_generator = QuestionGenerator()

        self.used_questions = set()

    def select_question(self, topic, difficulty):

        # Find questions matching topic and difficulty
        available = [
            q for q in self.question_generator.question_bank
            if q["topic"].lower() == topic.lower()
            and q["difficulty"] == difficulty
            and id(q) not in self.used_questions
        ]

        # Fallback: use another difficulty for the same topic
        if not available:

            available = [
                q for q in self.question_generator.question_bank
                if q["topic"].lower() == topic.lower()
                and id(q) not in self.used_questions
            ]

        if not available:
            return None

        selected = random.choice(available)
        self.used_questions.add(id(selected))

        # Shuffle options
        options = selected["options"].copy()
        random.shuffle(options)

        option_dict = {
            chr(65 + i): option
            for i, option in enumerate(options)
        }

        correct_answer = next(
            key for key, value in option_dict.items()
            if value == selected["answer"]
        )

        return {
            "question_id": f"GEO{len(self.used_questions):03d}",
            "topic": selected["topic"],
            "difficulty": selected["difficulty"],
            "question": selected["question"],
            "options": option_dict,
            "correct_answer": correct_answer,
            "explanation": selected["explanation"]
        }

    def submit_answer(self, question, selected_option, context):

        correct = (
            selected_option == question["correct_answer"]
        )

        attempt = Attempt(
            question_id=question["question_id"],
            learning_context=context,
            correct=correct,
            difficulty=question["difficulty"]
        )

        result = self.learning_agent.process_attempt(attempt)

        return {
            "correct": correct,
            "correct_answer": question["correct_answer"],
            "explanation": question["explanation"],
            "agent_result": result
        }

    def get_next_question(self, topic, result):

        recommended_difficulty = result["recommended_difficulty"]

        return self.select_question(
            topic,
            recommended_difficulty
        )
