
import pandas as pd
from typing import List, Dict

from models.curriculum import CurriculumTopic


class ExcelCurriculumLoader:

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.sheet_name = "Official_Structure"

    # Load Excel data
    def load(self) -> List[Dict]:

        df = pd.read_excel(
            self.file_path,
            sheet_name=self.sheet_name
        )

        # Convert missing Excel values into Python None
        df = df.astype(object).where(pd.notna(df), None)

        records = df.to_dict(orient="records")

        return records

    # Get available classes
    def get_classes(self) -> List[int]:

        records = self.load()

        classes = sorted(
            set(
                int(record["class"])
                for record in records
                if record.get("class") is not None
            )
        )

        return classes

    # Get subjects for a particular class
    def get_subjects(self, class_level: int) -> List[str]:

        records = self.load()

        subjects = sorted(
            set(
                record["subject"]
                for record in records
                if record.get("class") is not None
                and int(record["class"]) == class_level
                and record.get("subject") is not None
            )
        )

        return subjects

    # Get complete structure for a class
    def get_class_structure(self, class_level: int) -> List[Dict]:

        records = self.load()

        return [
            record
            for record in records
            if record.get("class") is not None
            and int(record["class"]) == class_level
        ]

    # Get curriculum topics as dictionaries
    def get_curriculum_topics(self) -> List[Dict]:

        records = self.load()

        topics = []

        for record in records:

            topic = {
                "class_level": record.get("class"),
                "term": record.get("term"),
                "subject": record.get("subject"),
                "unit_no": record.get("unit_no"),
                "unit_name": record.get("unit_name"),
                "chapter_no": record.get("chapter_no"),
                "chapter_name": record.get("chapter_name"),
                "topic": record.get("topic"),
                "subtopic": record.get("subtopic"),
                "learning_outcome": record.get("learning_outcome"),
                "competency": record.get("competency"),
                "prerequisite": record.get("prerequisite")
            }

            topics.append(topic)

        return topics

    # Convert Excel records into CurriculumTopic objects
    def get_curriculum_topic_objects(self) -> List[CurriculumTopic]:

        records = self.load()

        topics = []

        for record in records:

            # Read prerequisites safely
            prerequisite = record.get("prerequisite")

            if prerequisite is None:
                prerequisite_list = []

            else:
                prerequisite_list = [
                    item.strip()
                    for item in str(prerequisite).split(",")
                    if item.strip()
                ]

            # Convert class value safely
            class_value = record.get("class")

            if class_value is None:
                continue

            topic = CurriculumTopic(

                class_level=int(class_value),

                term=record.get("term"),
                subject=record.get("subject"),

                unit_no=record.get("unit_no"),
                unit_name=record.get("unit_name"),

                chapter_no=record.get("chapter_no"),
                chapter_name=record.get("chapter_name"),

                topic=record.get("topic"),
                subtopic=record.get("subtopic"),

                learning_outcome=record.get("learning_outcome"),
                competency=record.get("competency"),

                prerequisite=prerequisite_list
            )

            topics.append(topic)

        return topics
