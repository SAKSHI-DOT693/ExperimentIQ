def get_best_model(df):
    """
    Return the best performing model.
    """

    best = df.loc[df["accuracy"].idxmax()]

    return {
        "model": best["model_name"],
        "accuracy": best["accuracy"]
    }


def get_worst_model(df):
    """
    Return the worst performing model.
    """

    worst = df.loc[df["accuracy"].idxmin()]

    return {
        "model": worst["model_name"],
        "accuracy": worst["accuracy"]
    }


def get_average_accuracy(df):
    """
    Return average accuracy.
    """

    return round(df["accuracy"].mean(), 4)


def get_low_accuracy(df, threshold=0.85):
    """
    Return low accuracy experiments.
    """

    return df[df["accuracy"] < threshold]