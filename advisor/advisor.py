import streamlit as st

from llm.ai_engine import ask_ai

from advisor.recommendation_engine import generate_recommendations
from advisor.scoring import calculate_health_score, get_grade
from advisor.explanation import explain_best_model
from advisor.confidence import calculate_confidence

from reports.pdf_generator import generate_pdf


def show_ai_advisor(df):
    """
    Display AI Recommendation Engine
    """

    st.header("🤖 AI Recommendation Engine")

    if df.empty:
        st.warning("No experiments found.")
        return

    # =====================================================
    # AI Recommendations
    # =====================================================

    st.subheader("💡 AI Recommendations")

    recommendations = generate_recommendations(df)

    for recommendation in recommendations:
        st.info(recommendation)

    st.divider()

    # =====================================================
    # AI Health Score
    # =====================================================

    score = calculate_health_score(df)
    grade = get_grade(score)

    st.subheader("🏆 AI Health Score")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Health Score", f"{score}/100")

    with col2:
        st.metric("Grade", grade)

    st.divider()

    # =====================================================
    # Explainable AI
    # =====================================================

    st.subheader("🧠 Explainable AI")

    explanations = explain_best_model(df)

    for explanation in explanations:
        st.success(explanation)

    st.divider()

    # =====================================================
    # Confidence Score
    # =====================================================

    st.subheader("🤖 Confidence Score")

    confidence, reasons = calculate_confidence(df)

    st.metric("Confidence", f"{confidence}%")

    st.write("### Why this confidence?")

    for reason in reasons:
        st.info(reason)

    st.divider()

    # =====================================================
    # PDF Report
    # =====================================================

    st.subheader("📄 AI Report")

    report_path = "ExperimentIQ_Report.pdf"

    if st.button("Generate PDF Report"):

        generate_pdf(df, report_path)

        st.success("PDF Report Generated Successfully!")

        with open(report_path, "rb") as pdf_file:

            st.download_button(
                label="⬇ Download AI Report",
                data=pdf_file,
                file_name="ExperimentIQ_Report.pdf",
                mime="application/pdf"
            )

    st.divider()

    # =====================================================
    # AI Chat
    # =====================================================

    st.subheader("💬 ExperimentIQ AI")

    question = st.chat_input(
        "Ask anything about your ML experiments..."
    )

    if question:

        # User Message
        with st.chat_message("user"):
            st.write(question)

        # AI Message
        with st.chat_message("assistant"):

            with st.spinner("🤖 Thinking..."):

                try:
                    answer = ask_ai(question, df)
                    st.markdown(answer)

                except Exception as e:
                    st.error(f"AI Error: {e}")