import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from curriculum.geometry_mapping import (
    get_geometry_topic,
    get_all_geometry_topics,
    validate_question_topics
)

from question_generation.question_generator import QuestionGenerator


def main():

    print("\n========== GEOMETRY CURRICULUM MAPPING ==========")

    # STEP 1: Display mapped topics
    topics = get_all_geometry_topics()

    print("\nAvailable Topics:")

    for topic in topics:

        print("\nTopic:", topic)

        details = get_geometry_topic(topic)

        print("Unit:", details["unit_name"])
        print("Chapter No:", details["chapter_no"])
        print("Chapter Name:", details["chapter_name"])

        print("Textbook Concepts:")

        for concept in details["textbook_concepts"]:
            print("-", concept)

    # STEP 2: Validate question bank
    generator = QuestionGenerator()

    missing_topics = validate_question_topics(
        generator.question_bank
    )

    print("\n========== QUESTION TOPIC VALIDATION ==========")

    if not missing_topics:
        print("All question topics have curriculum mappings.")
    else:
        print("Topics without mappings:", missing_topics)

    print("\n========== TEST COMPLETED ==========")


if __name__ == "__main__":
    main()