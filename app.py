import streamlit as st
import pandas as pd

from scoring import calculate_financial_health, assign_risk
from forecast import revenue_forecast
from llm_insights import generate_insights

st.set_page_config(page_title="SME Financial Health Analyzer", layout="wide")

st.title("SME Financial Health Analyzer")

# =========================
# File Upload
# =========================
uploaded_file = st.file_uploader(
    "Upload Financial Data (CSV or XLSX)",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:
    # Load data
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success("File uploaded successfully")

    # =========================
    # Scoring
    # =========================
    df["HealthScore"] = df.apply(calculate_financial_health, axis=1)
    df["RiskLevel"] = df["HealthScore"].apply(assign_risk)

    avg_score = round(df["HealthScore"].mean(), 2)
    overall_risk = assign_risk(avg_score)

    # =========================
    # Metrics
    # =========================
    col1, col2 = st.columns(2)
    col1.metric("Financial Health Score", avg_score)
    col2.metric("Risk Level", overall_risk)

    # =========================
    # Revenue Forecast
    # =========================
    st.subheader("3-Month Revenue Forecast")

    revenues = df["AnnualRevenue"].tail(12).tolist()
    forecast = revenue_forecast(revenues)

    forecast_df = pd.DataFrame({
        "Month": ["Month 1", "Month 2", "Month 3"],
        "Forecasted Revenue": forecast
    })

    st.line_chart(forecast_df.set_index("Month"))

    # =========================
    # AI Insights
    # =========================
    st.subheader("AI-Generated Insights")
    insights = generate_insights(avg_score, overall_risk)

    for ins in insights:
        st.write("•", ins)

    # =========================
    # Raw Data (Optional)
    # =========================
    with st.expander("View Uploaded Data"):
        st.dataframe(df)

else:
    st.info("Please upload a CSV or XLSX file to continue.")
