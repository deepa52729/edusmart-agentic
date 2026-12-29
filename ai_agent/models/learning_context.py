from dataclasses import dataclass


@dataclass
class LearningContext:
    class_level: int
    term: str
    subject: str
    unit_no: str
    unit_name: str
    chapter_no: str
    chapter_name: str
    topic: str
    subtopic: str
    learning_outcome: str

    def get_topic_key(self) -> str:
        """
        Create a unique identifier for this curriculum topic.
        """

        return (
            f"Class-{self.class_level}"
            f"|{self.subject}"
            f"|{self.unit_no}"
            f"|{self.chapter_no}"
            f"|{self.topic}"
        )