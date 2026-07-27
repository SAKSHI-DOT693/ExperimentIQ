def calculate_health_score(df):
    """
    Calculate overall health score.
    """

    avg_accuracy = df["accuracy"].mean()

    score = 100

    # Average Accuracy
    if avg_accuracy < 0.90:
        score -= 10

    # Low Accuracy Experiments
    low_models = len(df[df["accuracy"] < 0.85])

    score -= low_models * 5

    if score < 0:
        score = 0

    return score


def get_grade(score):
    """
    Convert score into grade.
    """

    if score >= 95:
        return "A+"

    elif score >= 90:
        return "A"

    elif score >= 80:
        return "B"

    elif score >= 70:
        return "C"

    else:
        return "D"