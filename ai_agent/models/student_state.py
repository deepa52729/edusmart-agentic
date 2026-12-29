from dataclasses import dataclass, field
from typing import Dict, List

from models.attempt import Attempt


@dataclass
class StudentState:

    student_id: str
    class_level: int

    # Topic-wise mastery
    mastery: Dict[str, float] = field(default_factory=dict)

    # Topic-wise attempt count
    attempts: Dict[str, int] = field(default_factory=dict)

    # Topic-wise correct answers
    correct_answers: Dict[str, int] = field(default_factory=dict)

    # Topic-wise difficulty
    difficulty: Dict[str, str] = field(default_factory=dict)

    # NEW: Topic-wise learning states
    topic_states: Dict[str, str] = field(default_factory=dict)

    # Student attempt history
    history: List[Attempt] = field(default_factory=list)

    # Current learning information
    current_state: str = "INITIAL"
    current_topic: str = None

    # Store student attempt
    def add_attempt(self, attempt: Attempt):

        if attempt.learning_context.class_level != self.class_level:
            raise ValueError(
                "Attempt class does not match student class."
            )

        self.history.append(attempt)

        topic_key = attempt.get_topic_key()

        if topic_key not in self.attempts:
            self.attempts[topic_key] = 0

        if topic_key not in self.correct_answers:
            self.correct_answers[topic_key] = 0

        if topic_key not in self.mastery:
            self.mastery[topic_key] = 0.0

        if topic_key not in self.topic_states:
            self.topic_states[topic_key] = "INITIAL"

        self.attempts[topic_key] += 1

        if attempt.correct:
            self.correct_answers[topic_key] += 1

    # Calculate topic accuracy
    def get_accuracy(self, topic_key: str) -> float:

        total = self.attempts.get(topic_key, 0)

        if total == 0:
            return 0.0

        correct = self.correct_answers.get(topic_key, 0)

        return correct / total

    # Update mastery
    def update_mastery(
        self,
        topic_key: str,
        mastery_score: float
    ):

        self.mastery[topic_key] = max(
            0.0,
            min(1.0, mastery_score)
        )

    # Get mastery
    def get_mastery(self, topic_key: str) -> float:

        return self.mastery.get(topic_key, 0.0)

    # Set difficulty
    def set_difficulty(
        self,
        topic_key: str,
        difficulty: str
    ):

        self.difficulty[topic_key] = difficulty

    # Get difficulty
    def get_difficulty(self, topic_key: str) -> str:

        return self.difficulty.get(topic_key, "easy")

    # Set current topic
    def set_current_topic(self, topic_key: str):

        self.current_topic = topic_key

        # Keep current_state synchronized
        self.current_state = self.get_topic_state(topic_key)

    # Get current topic
    def get_current_topic(self):

        return self.current_topic

    # NEW: Set learning state for a particular topic
    def set_topic_state(
        self,
        topic_key: str,
        state: str
    ):

        self.topic_states[topic_key] = state

        if self.current_topic == topic_key:
            self.current_state = state

    # NEW: Get learning state for a particular topic
    def get_topic_state(self, topic_key: str) -> str:

        return self.topic_states.get(topic_key, "INITIAL")

    # Final student summary
    def summary(self):

        return {
            "student_id": self.student_id,
            "class_level": self.class_level,
            "mastery": self.mastery,
            "attempts": self.attempts,
            "correct_answers": self.correct_answers,
            "difficulty": self.difficulty,
            "topic_states": self.topic_states,
            "current_state": self.current_state
        }