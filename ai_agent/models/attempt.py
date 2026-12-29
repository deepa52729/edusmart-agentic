from dataclasses import dataclass
from datetime import datetime

from models.learning_context import LearningContext


@dataclass
class Attempt:
    question_id: str
    learning_context: LearningContext

    correct: bool
    difficulty: str
    response_time: float = 0.0
    timestamp: datetime = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

    def get_topic_key(self) -> str:
        """
        Get the unique curriculum topic key.
        """

        return self.learning_context.get_topic_key()