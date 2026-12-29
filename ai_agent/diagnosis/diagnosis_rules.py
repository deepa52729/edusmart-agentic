MASTERY_THRESHOLDS = {
    "weak": 0.40,
    "developing": 0.70,
    "good": 0.85
}


def get_mastery_level(mastery_score: float) -> str:
    """
    Convert a mastery score into a mastery level.
    """

    if mastery_score < MASTERY_THRESHOLDS["weak"]:
        return "Weak"

    elif mastery_score < MASTERY_THRESHOLDS["developing"]:
        return "Developing"

    elif mastery_score < MASTERY_THRESHOLDS["good"]:
        return "Good"

    else:
        return "Strong"


def get_recommended_difficulty(mastery_score: float) -> str:
    """
    Decide the next question difficulty based on mastery.
    """

    if mastery_score < 0.40:
        return "easy"

    elif mastery_score < 0.70:
        return "easy"

    elif mastery_score < 0.85:
        return "medium"

    else:
        return "hard"