
# Class 5 Mathematics - Term 1 - Unit 1: Geometry
# Topic mapping based on the supplied Tamil Nadu State Board textbook.

GEOMETRY_CURRICULUM = {

    "2D and 3D Shapes": {

        "unit_no": "1",
        "unit_name": "Geometry",

        "chapter_no": "1.1",
        "chapter_name": (
            "2 Dimensional Perspective of "
            "3 Dimensional Objects"
        ),

        "textbook_concepts": [
            "2D shapes",
            "3D shapes",
            "Length and breadth",
            "Length, breadth and height",
            "Reflection",
            "Rotation",
            "Symmetry"
        ]
    },

    "Properties of 3D Shapes": {

        "unit_no": "1",
        "unit_name": "Geometry",

        "chapter_no": "1.1",
        "chapter_name": (
            "2 Dimensional Perspective of "
            "3 Dimensional Objects"
        ),

        "textbook_concepts": [
            "Cube",
            "Cuboid",
            "Cylinder",
            "Sphere",
            "Cone",
            "Faces",
            "Edges",
            "Vertices",
            "Nets of 3D shapes"
        ]
    },

    "Angles": {

        "unit_no": "1",
        "unit_name": "Geometry",

        "chapter_no": "1.2",
        "chapter_name": "Introduction of Angles",

        "textbook_concepts": [
            "Angle",
            "Vertex",
            "Arms of an angle",
            "Acute angle",
            "Right angle",
            "Obtuse angle",
            "Straight angle"
        ]
    }
}


def get_geometry_topic(topic_name):

    return GEOMETRY_CURRICULUM.get(topic_name)


def get_all_geometry_topics():

    return list(GEOMETRY_CURRICULUM.keys())


def validate_question_topics(question_bank):

    missing_topics = []

    for question in question_bank:

        topic_name = question.get("topic")

        if topic_name not in GEOMETRY_CURRICULUM:
            if topic_name not in missing_topics:
                missing_topics.append(topic_name)

    return missing_topics
