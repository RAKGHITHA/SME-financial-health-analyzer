# 📊 SME Financial Health Analyzer

A Streamlit-based AI-powered platform that assesses the financial health of Small and Medium Enterprises (SMEs) using uploaded financial data.  
The system calculates a financial health score, evaluates risk level, forecasts revenue, and generates actionable insights for business owners.

---

## 🚀 Problem Statement

Small and Medium Enterprises often lack access to advanced financial analysis tools.  
This project provides an easy-to-use financial health assessment platform that analyzes SME financial data and delivers:

- Creditworthiness evaluation  
- Risk assessment  
- Revenue forecasting  
- Actionable financial insights  

This solution aligns with the **Financial Health Assessment Tool** problem statement.

---

## 🧠 Key Features

- 📂 Upload financial data (CSV / XLSX)
- 📊 Financial Health Score (0–100)
- ⚠️ Risk Level classification (Low / Medium / High)
- 📈 3-Month revenue forecasting
- 🤖 AI-generated financial insights & recommendations
- 🧮 Automated financial ratio analysis
- 🔒 Secure, local data processing

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **Backend & Data Processing:** Python, Pandas, NumPy
- **Forecasting:** Scikit-learn (Linear Regression)
- **AI Insights:** Rule-based + LLM-ready architecture
- **Visualization:** Matplotlib
- **Dataset Format:** CSV / XLSX

---

## 📁 Project Structure

```text
SME-Financial-Health-Analyzer/
│
├── app.py                 # Main Streamlit application
├── scoring.py             # Financial health scoring logic
├── forecast.py            # Revenue forecasting module
├── llm_insights.py        # AI-generated financial insights
├── sample_dataset.csv     # Sample SME financial dataset 
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
