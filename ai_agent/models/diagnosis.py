from dataclasses import dataclass


@dataclass
class Diagnosis:
    student_id: str
    topic: str
    mastery_score: float
    mastery_level: str
    recommended_difficulty: str
    recommendation: str