
import random


class QuestionGenerator:

    def __init__(self):

        # Class 5 Mathematics - Term 1 - Unit 1: Geometry

        self.question_bank = [

            # ================= EASY QUESTIONS =================

            {
                "topic": "2D and 3D Shapes",
                "difficulty": "easy",
                "question": "How many dimensions does a 2D shape have?",
                "options": ["One", "Two", "Three", "Four"],
                "answer": "Two",
                "explanation": "A 2D shape has length and breadth."
            },

            {
                "topic": "2D and 3D Shapes",
                "difficulty": "easy",
                "question": "Which of the following is a 3D shape?",
                "options": ["Square", "Triangle", "Cube", "Rectangle"],
                "answer": "Cube",
                "explanation": "A 3D shape has length, breadth and height."
            },

            {
                "topic": "Properties of 3D Shapes",
                "difficulty": "easy",
                "question": "How many faces does a cube have?",
                "options": ["4", "6", "8", "12"],
                "answer": "6",
                "explanation": "A cube has six faces."
            },

            {
                "topic": "Properties of 3D Shapes",
                "difficulty": "easy",
                "question": "How many vertices does a cube have?",
                "options": ["4", "6", "8", "12"],
                "answer": "8",
                "explanation": "A cube has eight vertices."
            },

            {
                "topic": "Properties of 3D Shapes",
                "difficulty": "easy",
                "question": "How many edges does a cube have?",
                "options": ["6", "8", "10", "12"],
                "answer": "12",
                "explanation": "A cube has twelve edges."
            },

            {
                "topic": "Properties of 3D Shapes",
                "difficulty": "easy",
                "question": "How many flat surfaces does a cylinder have?",
                "options": ["One", "Two", "Three", "Four"],
                "answer": "Two",
                "explanation": "A cylinder has two flat surfaces and one curved surface."
            },

            {
                "topic": "Properties of 3D Shapes",
                "difficulty": "easy",
                "question": "Which 3D shape has no vertices or edges?",
                "options": ["Cone", "Cube", "Sphere", "Cuboid"],
                "answer": "Sphere",
                "explanation": "A sphere has one curved surface and no vertices or edges."
            },

            {
                "topic": "Properties of 3D Shapes",
                "difficulty": "easy",
                "question": "How many vertices does a cone have?",
                "options": ["One", "Two", "Three", "Four"],
                "answer": "One",
                "explanation": "A cone has one vertex."
            },

            {
                "topic": "Angles",
                "difficulty": "easy",
                "question": "What is the measurement of a right angle?",
                "options": ["45 degrees", "90 degrees", "120 degrees", "180 degrees"],
                "answer": "90 degrees",
                "explanation": "A right angle measures exactly 90 degrees."
            },

            {
                "topic": "Angles",
                "difficulty": "easy",
                "question": "An angle greater than 90 degrees and less than 180 degrees is called:",
                "options": ["Acute angle", "Right angle", "Obtuse angle", "Straight angle"],
                "answer": "Obtuse angle",
                "explanation": "An obtuse angle is greater than 90 degrees and less than 180 degrees."
            },

            {
                "topic": "Angles",
                "difficulty": "easy",
                "question": "What is the measurement of a straight angle?",
                "options": ["45 degrees", "90 degrees", "120 degrees", "180 degrees"],
                "answer": "180 degrees",
                "explanation": "A straight angle measures exactly 180 degrees."
            },

            {
                "topic": "Angles",
                "difficulty": "easy",
                "question": "An angle less than 90 degrees is called:",
                "options": ["Acute angle", "Obtuse angle", "Right angle", "Straight angle"],
                "answer": "Acute angle",
                "explanation": "An acute angle is greater than 0 degrees and less than 90 degrees."
            },

            # ================= MEDIUM QUESTIONS =================

            {
                "topic": "Properties of 3D Shapes",
                "difficulty": "medium",
                "question": "Which two shapes have six faces, eight vertices and twelve edges?",
                "options": [
                    "Cube and Cuboid",
                    "Sphere and Cone",
                    "Cylinder and Sphere",
                    "Cone and Cube"
                ],
                "answer": "Cube and Cuboid",
                "explanation": "Both a cube and a cuboid have six faces, eight vertices and twelve edges."
            },

            {
                "topic": "Properties of 3D Shapes",
                "difficulty": "medium",
                "question": "Which shape has two flat surfaces and one curved surface?",
                "options": [
                    "Sphere",
                    "Cylinder",
                    "Cube",
                    "Cone"
                ],
                "answer": "Cylinder",
                "explanation": "A cylinder has two flat surfaces and one curved surface."
            },

            {
                "topic": "Angles",
                "difficulty": "medium",
                "question": "An angle measures 135 degrees. What type of angle is it?",
                "options": [
                    "Acute angle",
                    "Right angle",
                    "Obtuse angle",
                    "Straight angle"
                ],
                "answer": "Obtuse angle",
                "explanation": "135 degrees is greater than 90 degrees and less than 180 degrees."
            },

            {
                "topic": "Angles",
                "difficulty": "medium",
                "question": "Which angle measures exactly half of a straight angle?",
                "options": [
                    "45 degrees",
                    "90 degrees",
                    "120 degrees",
                    "180 degrees"
                ],
                "answer": "90 degrees",
                "explanation": "A straight angle is 180 degrees. Half of 180 degrees is 90 degrees."
            },

            # ================= HARD QUESTIONS =================

            {
                "topic": "Properties of 3D Shapes",
                "difficulty": "hard",
                "question": "A 3D shape has six faces, eight vertices and twelve edges. All its sides are equal. Identify the shape.",
                "options": [
                    "Cuboid",
                    "Cylinder",
                    "Cube",
                    "Cone"
                ],
                "answer": "Cube",
                "explanation": "A cube has six equal square faces, eight vertices and twelve edges."
            },

            {
                "topic": "Properties of 3D Shapes",
                "difficulty": "hard",
                "question": "Which combination of 2D shapes forms the net of a cylinder?",
                "options": [
                    "One rectangle and two equal circles",
                    "One circle and one square",
                    "Six equal squares",
                    "One rectangle and one triangle"
                ],
                "answer": "One rectangle and two equal circles",
                "explanation": "The net of a cylinder consists of one rectangle and two equal circles."
            },

            {
                "topic": "Properties of 3D Shapes",
                "difficulty": "hard",
                "question": "A 3D shape has one flat surface, one curved surface and one vertex. Which shape is it?",
                "options": [
                    "Sphere",
                    "Cylinder",
                    "Cone",
                    "Cuboid"
                ],
                "answer": "Cone",
                "explanation": "A cone has one flat surface, one curved surface and one vertex."
            },

            {
                "topic": "2D and 3D Shapes",
                "difficulty": "hard",
                "question": "An object and its mirror image have equal size and are at equal distances from the mirror line. Which concept does this describe?",
                "options": [
                    "Rotation",
                    "Reflection",
                    "Measurement",
                    "Angle"
                ],
                "answer": "Reflection",
                "explanation": "In reflection, the object and its image have equal size and equal distance from the reflection axis."
            }
        ]

    def generate_questions(self, topic=None, count=5, difficulty="easy"):

        # Filter questions by difficulty
        available_questions = [
            q for q in self.question_bank
            if q["difficulty"] == difficulty
        ]

        # Filter by topic if provided
        if topic:
            available_questions = [
                q for q in available_questions
                if q["topic"].lower() == topic.lower()
            ]

        # Return empty list if no questions are available
        if not available_questions:
            return []

        # Randomly select questions
        selected_questions = random.sample(
            available_questions,
            min(count, len(available_questions))
        )

        generated_questions = []

        for index, q in enumerate(selected_questions, start=1):

            # Shuffle options
            options = q["options"].copy()
            random.shuffle(options)

            # Convert options into A, B, C and D
            option_dict = {
                chr(65 + i): option
                for i, option in enumerate(options)
            }

            # Find correct answer after shuffling
            correct_answer = next(
                key for key, value in option_dict.items()
                if value == q["answer"]
            )

            generated_questions.append({
                "question_id": f"GEO{index:03d}",
                "topic": q["topic"],
                "difficulty": q["difficulty"],
                "question": q["question"],
                "options": option_dict,
                "correct_answer": correct_answer,
                "explanation": q["explanation"]
            })

        return generated_questions
