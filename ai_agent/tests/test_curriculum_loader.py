
import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from curriculum.excel_loader import ExcelCurriculumLoader


# Official curriculum Excel file
curriculum_file = r"C:\Users\saran\Downloads\TN_State_Board_Class_1_5_Official_Verified_2026_27 (1).xlsx"


# Load curriculum
loader = ExcelCurriculumLoader(curriculum_file)

topics = loader.get_curriculum_topic_objects()


print("\n===================================")
print("CURRICULUM VERIFICATION")
print("===================================")

print("\nAvailable Classes:")
print(loader.get_classes())

print("\nTotal Records:", len(topics))


print("\nClass 5 Mathematics Records")
print("-----------------------------------")

count = 0

for topic in topics:

    if (
        topic.class_level == 5
        and topic.subject
        and topic.subject.strip().lower() == "mathematics"
    ):

        count += 1

        print("\nRecord", count)
        print("Term:", topic.term)
        print("Unit No:", topic.unit_no)
        print("Unit Name:", topic.unit_name)
        print("Chapter No:", topic.chapter_no)
        print("Chapter Name:", topic.chapter_name)
        print("Topic:", topic.topic)
        print("Subtopic:", topic.subtopic)
        print("Learning Outcome:", topic.learning_outcome)
        print("Competency:", topic.competency)
        print("Prerequisite:", topic.prerequisite)


print("\n===================================")
print("Total Class 5 Mathematics Records:", count)
print("===================================")
