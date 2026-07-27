import pandas as pd
import streamlit as st

from utils.logger import setup_logger

logger = setup_logger()


def show_experiment_history(df: pd.DataFrame) -> None:
    """
    Display experiment history with search,
    filtering, sorting and download support.
    """

    st.header("📜 Experiment History")

    if df.empty:
        st.warning("No experiments available.")
        return

    # ---------------------------------------
    # Search
    # ---------------------------------------

    search = st.text_input(
        "🔍 Search Experiment",
        placeholder="Enter experiment name..."
    )

    if search:

        df = df[
            df["experiment_name"]
            .str.contains(search, case=False, na=False)
        ]

        logger.info(f"Search applied : {search}")

    # ---------------------------------------
    # Filter
    # ---------------------------------------

    models = ["All"] + sorted(df["model_name"].unique().tolist())

    selected_model = st.selectbox(
        "🤖 Filter by Model",
        models
    )

    if selected_model != "All":

        df = df[df["model_name"] == selected_model]

        logger.info(f"Filter applied : {selected_model}")

    # ---------------------------------------
    # Sorting
    # ---------------------------------------

    sort_option = st.selectbox(
        "📈 Sort Accuracy",
        [
            "Highest Accuracy",
            "Lowest Accuracy"
        ]
    )

    ascending = sort_option == "Lowest Accuracy"

    df = df.sort_values(
        by="accuracy",
        ascending=ascending
    )

    # ---------------------------------------
    # Summary
    # ---------------------------------------

    st.metric(
        "Total Experiments",
        len(df)
    )

    # ---------------------------------------
    # Data Table
    # ---------------------------------------

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # ---------------------------------------
    # Download
    # ---------------------------------------

    csv = df.to_csv(index=False)

    st.download_button(
        label="⬇ Download CSV",
        data=csv,
        file_name="Experiment_History.csv",
        mime="text/csv"
    )

    logger.info("Experiment history displayed.")