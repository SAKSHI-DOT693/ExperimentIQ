import streamlit as st

from experiments.loader import (
    load_experiment,
    validate_columns
)

from experiments.cleaning import (
    clean_data
)

from experiments.history import (
    show_experiment_history
)

from database.database import (
    create_database,
    insert_experiment
)

from advisor.advisor import show_ai_advisor
from database.database import get_all_experiments
from utils.logger import setup_logger

logger = setup_logger()
# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="ExperimentIQ",
    page_icon="🧪",
    layout="wide"
)
logger.info("ExperimentIQ Application Started")
# -----------------------------
# Create Database
# -----------------------------
create_database()

# -----------------------------
# Title
# -----------------------------
st.title("🧪 ExperimentIQ")
st.subheader("AI-Powered ML Experiment Advisor")

st.write("""
Welcome to **ExperimentIQ**

This application helps Machine Learning Engineers:

- 📊 Track ML Experiments
- 📈 Compare Models
- 🤖 Get AI Recommendations
- 📄 Generate Reports
""")

st.divider()

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Option",
    [
        "Home",
        "Upload Experiment",
        "Dashboard",
        "AI Advisor"
    ]
)

# ==========================================================
# HOME PAGE
# ==========================================================

def show_home():
    """
    Display Home Page.
    """

    st.header("🏠 Home")

    ...
    st.info("Upload your first experiment.")


# ==========================================================
# PAGE ROUTING
# ==========================================================

if page == "Home":
    show_home()


    

# ==========================================================
# UPLOAD PAGE
# ==========================================================

elif page == "Upload Experiment":

    st.header("📂 Upload Experiment")

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded_file:

        # Load CSV
        df = load_experiment(uploaded_file)

        if df is not None:

            # Validate Columns
            missing = validate_columns(df)

            if missing:

                st.error(
                    f"Missing Columns: {', '.join(missing)}"
                )

            else:

                # Clean Data
                clean_df, report = clean_data(df)

                st.success(
                    "Data Cleaning Completed"
                )

                st.subheader("Cleaning Report")

                st.write(
                    f"Rows Before : {report['rows_before']}"
                )

                st.write(
                    f"Rows After : {report['rows_after']}"
                )

                st.write(
                    f"Duplicates Removed : {report['duplicates_removed']}"
                )

                st.write(
                    f"Missing Values : {report['missing_values']}"
                )

                st.write(
                    f"Invalid Accuracy : {report['invalid_accuracy']}"
                )

                st.subheader("Cleaned Dataset")

                st.dataframe(clean_df)

                # Save into Database
                insert_experiment(clean_df)

                st.success(
                    "Experiments saved into SQLite Database."
                )

# ==========================================================
# DASHBOARD
# ==========================================================
elif page == "Dashboard":

    df = get_all_experiments()

    if df.empty:
        st.warning("No experiments found. Please upload a dataset first.")
    else:
        show_experiment_history(df)
# ==========================================================
# AI ADVISOR
# ==========================================================
# Dashboard

elif page == "Dashboard":

    df = get_all_experiments()

    if df.empty:
        st.warning("No experiments found. Please upload a dataset first.")
    else:
        show_experiment_history(df)


# AI Advisor

elif page == "AI Advisor":

    df = get_all_experiments()

    show_ai_advisor(df)