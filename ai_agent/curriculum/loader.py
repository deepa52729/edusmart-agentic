from curriculum.repository import CurriculumRepository
from models.curriculum import CurriculumTopic


def load_sample_curriculum() -> CurriculumRepository:
    """
    Load sample Class 1-5 curriculum topics.

    These are TEST records only.
    They will later be replaced by the actual
    Tamil Nadu Class 1-5 curriculum dataset.
    """

    repository = CurriculumRepository()

    topics = [

        # =========================
        # CLASS 1
        # =========================

        CurriculumTopic(
            class_level=1,
            term="Term-I",
            subject="Mathematics",
            unit_no="1",
            unit_name="Numbers",
            chapter_no="1.1",
            chapter_name="Numbers Around Us",
            topic="Counting",
            subtopic="Counting objects",
            learning_outcome="Student can count objects correctly",
            competency="Numeracy",
            prerequisite=[]
        ),

        CurriculumTopic(
            class_level=1,
            term="Term-I",
            subject="Mathematics",
            unit_no="1",
            unit_name="Numbers",
            chapter_no="1.1",
            chapter_name="Numbers Around Us",
            topic="Number Recognition",
            subtopic="Recognizing numbers",
            learning_outcome="Student can recognize numbers correctly",
            competency="Numeracy",
            prerequisite=["Counting"]
        ),

        # =========================
        # CLASS 2
        # =========================

        CurriculumTopic(
            class_level=2,
            term="Term-I",
            subject="Mathematics",
            unit_no="1",
            unit_name="Numbers",
            chapter_no="1.1",
            chapter_name="Numbers",
            topic="Counting",
            subtopic="Counting numbers",
            learning_outcome="Student can count numbers correctly",
            competency="Numeracy",
            prerequisite=[]
        ),

        CurriculumTopic(
            class_level=2,
            term="Term-I",
            subject="Mathematics",
            unit_no="1",
            unit_name="Numbers",
            chapter_no="1.1",
            chapter_name="Numbers",
            topic="Addition",
            subtopic="Two-digit addition",
            learning_outcome="Student can add two-digit numbers",
            competency="Numeracy",
            prerequisite=["Counting"]
        ),

        # =========================
        # CLASS 3
        # =========================

        CurriculumTopic(
            class_level=3,
            term="Term-I",
            subject="Mathematics",
            unit_no="1",
            unit_name="Numbers",
            chapter_no="1.1",
            chapter_name="Numbers Around Us",
            topic="Counting",
            subtopic="Counting numbers",
            learning_outcome="Student can count numbers accurately",
            competency="Numeracy",
            prerequisite=[]
        ),

        CurriculumTopic(
            class_level=3,
            term="Term-I",
            subject="Mathematics",
            unit_no="1",
            unit_name="Numbers",
            chapter_no="1.1",
            chapter_name="Numbers Around Us",
            topic="Number Recognition",
            subtopic="Recognizing numbers",
            learning_outcome="Student can recognize numbers",
            competency="Numeracy",
            prerequisite=["Counting"]
        ),

        CurriculumTopic(
            class_level=3,
            term="Term-I",
            subject="Mathematics",
            unit_no="1",
            unit_name="Numbers",
            chapter_no="1.1",
            chapter_name="Numbers Around Us",
            topic="Addition",
            subtopic="Basic addition",
            learning_outcome="Student can add numbers correctly",
            competency="Numerical reasoning",
            prerequisite=[
                "Counting",
                "Number Recognition"
            ]
        ),

        CurriculumTopic(
            class_level=3,
            term="Term-I",
            subject="Mathematics",
            unit_no="1",
            unit_name="Numbers",
            chapter_no="1.1",
            chapter_name="Numbers Around Us",
            topic="Subtraction",
            subtopic="Basic subtraction",
            learning_outcome="Student can subtract numbers correctly",
            competency="Numerical reasoning",
            prerequisite=["Addition"]
        ),

        # =========================
        # CLASS 4
        # =========================

        CurriculumTopic(
            class_level=4,
            term="Term-I",
            subject="Mathematics",
            unit_no="1",
            unit_name="Numbers",
            chapter_no="1.1",
            chapter_name="Number System",
            topic="Addition",
            subtopic="Large number addition",
            learning_outcome="Student can add larger numbers",
            competency="Numerical reasoning",
            prerequisite=[]
        ),

        CurriculumTopic(
            class_level=4,
            term="Term-I",
            subject="Mathematics",
            unit_no="1",
            unit_name="Numbers",
            chapter_no="1.1",
            chapter_name="Number System",
            topic="Multiplication",
            subtopic="Multiplication facts",
            learning_outcome="Student can multiply numbers correctly",
            competency="Numerical reasoning",
            prerequisite=["Addition"]
        ),

        # =========================
        # CLASS 5
        # =========================

        CurriculumTopic(
            class_level=5,
            term="Term-I",
            subject="Mathematics",
            unit_no="1",
            unit_name="Numbers",
            chapter_no="1.1",
            chapter_name="Number System",
            topic="Multiplication",
            subtopic="Multi-digit multiplication",
            learning_outcome="Student can multiply multi-digit numbers",
            competency="Numerical reasoning",
            prerequisite=[]
        ),

        CurriculumTopic(
            class_level=5,
            term="Term-I",
            subject="Mathematics",
            unit_no="1",
            unit_name="Numbers",
            chapter_no="1.1",
            chapter_name="Number System",
            topic="Fractions",
            subtopic="Understanding fractions",
            learning_outcome="Student can identify simple fractions",
            competency="Mathematical reasoning",
            prerequisite=["Multiplication"]
        )
    ]

    for topic in topics:
        repository.add_topic(topic)

    return repository