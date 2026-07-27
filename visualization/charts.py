import streamlit as st
import plotly.express as px


def show_summary_cards(df):
    """
    Display summary metrics.
    """

    total = len(df)
    best_accuracy = round(df["accuracy"].max(), 4)
    average_accuracy = round(df["accuracy"].mean(), 4)
    total_models = df["model_name"].nunique()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🧪 Experiments", total)

    with col2:
        st.metric("🏆 Best Accuracy", best_accuracy)

    with col3:
        st.metric("📈 Average Accuracy", average_accuracy)

    with col4:
        st.metric("🤖 Models", total_models)


def show_accuracy_chart(df):
    """
    Accuracy comparison chart.
    """

    fig = px.bar(
        df,
        x="experiment_name",
        y="accuracy",
        color="model_name",
        title="Accuracy Comparison"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


def show_model_distribution(df):
    """
    Pie chart of model distribution.
    """

    distribution = (
        df["model_name"]
        .value_counts()
        .reset_index()
    )

    distribution.columns = [
        "Model",
        "Count"
    ]

    fig = px.pie(
        distribution,
        names="Model",
        values="Count",
        title="Model Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


def show_accuracy_trend(df):
    """
    Accuracy trend line chart.
    """

    df = df.sort_values("id")

    fig = px.line(
        df,
        x="id",
        y="accuracy",
        markers=True,
        title="Accuracy Trend"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
