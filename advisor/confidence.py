def calculate_confidence(df):
    """
    Calculate AI confidence score.
    """

    confidence = 100
    reasons = []

    # -------------------------
    # Average Accuracy
    # -------------------------

    avg_accuracy = df["accuracy"].mean()

    if avg_accuracy >= 0.90:
        reasons.append("High average accuracy.")

    elif avg_accuracy >= 0.80:
        confidence -= 10
        reasons.append("Average accuracy can be improved.")

    else:
        confidence -= 25
        reasons.append("Low average accuracy.")

    # -------------------------
    # Low Accuracy Models
    # -------------------------

    low_models = len(df[df["accuracy"] < 0.85])

    if low_models > 0:

        confidence -= low_models * 5

        reasons.append(
            f"{low_models} low accuracy experiment(s)."
        )

    else:

        reasons.append(
            "No low accuracy experiments."
        )

    # -------------------------
    # Number of Experiments
    # -------------------------

    total = len(df)

    if total >= 10:

        reasons.append(
            "Good number of experiments."
        )

    else:

        confidence -= 5

        reasons.append(
            "More experiments will improve confidence."
        )

    confidence = max(0, confidence)

    return confidence, reasons