from typing import Optional

from models.student_state import StudentState

from curriculum.repository import CurriculumRepository
from models.curriculum import CurriculumTopic


class CurriculumManager:

    def __init__(
        self,
        repository: CurriculumRepository
    ):
        self.repository = repository

    def get_topic(
        self,
        topic_key: str
    ) -> Optional[CurriculumTopic]:
        """
        Find a curriculum topic using its unique key.
        """

        return self.repository.get_topic(topic_key)

    def find_prerequisite_topic(
        self,
        current_topic: CurriculumTopic,
        prerequisite_name: str
    ) -> Optional[CurriculumTopic]:
        """
        Find the actual curriculum topic that represents
        a prerequisite.
        """

        topics = self.repository.get_topics_for_class(
            current_topic.class_level
        )

        for topic in topics:

            if topic.topic.lower() == prerequisite_name.lower():
                return topic

            if topic.subtopic.lower() == prerequisite_name.lower():
                return topic

        return None

    def is_prerequisite_mastery_sufficient(
        self,
        topic: CurriculumTopic,
        student_mastery: dict,
        minimum_mastery: float = 0.60
    ) -> bool:
        """
        Check whether all prerequisites have sufficient mastery.
        """

        for prerequisite_name in topic.prerequisite:

            prerequisite_topic = self.find_prerequisite_topic(
                topic,
                prerequisite_name
            )

            # Prerequisite is not available in the curriculum
            if prerequisite_topic is None:
                return False

            prerequisite_key = (
                prerequisite_topic.get_topic_key()
            )

            mastery = student_mastery.get(
                prerequisite_key,
                0.0
            )

            if mastery < minimum_mastery:
                return False

        return True

    def can_start_topic(
        self,
        topic: CurriculumTopic,
        student_mastery: dict
    ) -> bool:
        """
        Determine whether a student can start a topic.
        """

        if not topic.prerequisite:
            return True

        return self.is_prerequisite_mastery_sufficient(
            topic,
            student_mastery
        )

    def select_next_topic(
        self,
        class_level: int,
        student_mastery: dict
    ) -> Optional[CurriculumTopic]:
        """
        Select the next suitable curriculum topic.
        """

        topics = self.repository.get_topics_for_class(
            class_level
        )

        for topic in topics:

            topic_key = topic.get_topic_key()

            mastery = student_mastery.get(
                topic_key,
                0.0
            )

            if mastery < 0.80:

                if self.can_start_topic(
                    topic,
                    student_mastery
                ):
                    return topic

        return None

    def assign_next_topic(
        self,
        student_state: StudentState
    ) -> Optional[CurriculumTopic]:
        """
        Select the next suitable topic and assign it
        to the student's current learning state.
        """

        topic = self.select_next_topic(
            student_state.class_level,
            student_state.mastery
        )

        if topic is None:
            return None

        topic_key = topic.get_topic_key()

        student_state.set_current_topic(topic_key)

        return topic