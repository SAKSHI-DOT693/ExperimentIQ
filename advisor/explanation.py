def explain_best_model(df):
    """
    Explain why the best model was selected.
    """

    best = df.loc[df["accuracy"].idxmax()]

    avg_accuracy = df["accuracy"].mean()

    explanation = []

    explanation.append(
        f"Highest Accuracy : {best['accuracy']:.2f}"
    )

    if best["accuracy"] > avg_accuracy:

        explanation.append(
            "Performance is above average."
        )

    if best["accuracy"] >= 0.90:

        explanation.append(
            "Excellent prediction performance."
        )

    explanation.append(
        "Recommended for similar datasets."
    )

    return explanation