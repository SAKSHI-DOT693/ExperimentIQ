from advisor.rules import (
    get_best_model,
    get_worst_model,
    get_average_accuracy,
    get_low_accuracy
)


def generate_recommendations(df):
    """
    Generate AI recommendations based on experiment results.
    """

    recommendations = []

    # ----------------------------
    # Best Model
    # ----------------------------
    best = get_best_model(df)

    recommendations.append(
        f"🏆 Best Model: {best['model']} "
        f"(Accuracy: {best['accuracy']:.2f})"
    )

    # ----------------------------
    # Worst Model
    # ----------------------------
    worst = get_worst_model(df)

    recommendations.append(
        f"⚠ Lowest Model: {worst['model']} "
        f"(Accuracy: {worst['accuracy']:.2f})"
    )

    # ----------------------------
    # Average Accuracy
    # ----------------------------
    avg = get_average_accuracy(df)

    if avg >= 0.90:
        recommendations.append(
            "✅ Excellent overall model performance."
        )

    elif avg >= 0.80:
        recommendations.append(
            "👍 Good performance. Hyperparameter tuning may improve results."
        )

    else:
        recommendations.append(
            "❌ Low performance. Consider feature engineering or trying another algorithm."
        )

    # ----------------------------
    # Low Accuracy Models
    # ----------------------------
    low_models = get_low_accuracy(df)

    if len(low_models) > 0:

        recommendations.append(
            f"⚠ {len(low_models)} experiment(s) have accuracy below 0.85."
        )

    else:

        recommendations.append(
            "🎉 No low accuracy experiments detected."
        )

    return recommendations