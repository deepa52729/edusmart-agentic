from typing import List, Optional
from curriculum.excel_loader import ExcelCurriculumLoader
from models.curriculum import CurriculumTopic


class CurriculumRepository:

    def load_from_excel(self, file_path: str):
        loader = ExcelCurriculumLoader(file_path)

        topics = loader.get_curriculum_topic_objects()

        self.add_topics(topics)

    def __init__(self):
        self.topics: List[CurriculumTopic] = []

    def add_topic(self, topic: CurriculumTopic):
        self.topics.append(topic)

    def add_topics(self, topics: List[CurriculumTopic]):
        for topic in topics:
            self.add_topic(topic)

    def get_topic(self, topic_key: str) -> Optional[CurriculumTopic]:
        for topic in self.topics:
            if topic.get_topic_key() == topic_key:
                return topic

        return None

    def get_topics_for_class(
        self,
        class_level: int
    ) -> List[CurriculumTopic]:

        return [
            topic
            for topic in self.topics
            if topic.class_level == class_level
        ]

    def get_topics_for_subject(
        self,
        class_level: int,
        subject: str
    ) -> List[CurriculumTopic]:

        return [
            topic
            for topic in self.topics
            if topic.class_level == class_level
            and topic.subject.lower() == subject.lower()
        ]

    def get_topics_for_term(
        self,
        class_level: int,
        term: str
    ) -> List[CurriculumTopic]:

        return [
            topic
            for topic in self.topics
            if topic.class_level == class_level
            and topic.term.lower() == term.lower()
        ]

    def count(self) -> int:
        return len(self.topics)