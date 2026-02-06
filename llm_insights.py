def generate_insights(avg_score, risk_level):
    insights = []

    if risk_level == "Low":
        insights.append("The business shows strong financial stability.")
        insights.append("Cash flow and profitability indicators are healthy.")
    elif risk_level == "Medium":
        insights.append("Financial performance is stable but has improvement potential.")
        insights.append("Expense control and debt management should be monitored.")
    else:
        insights.append("The business shows financial stress indicators.")
        insights.append("Immediate cost optimization and debt restructuring are recommended.")

    if avg_score < 70:
        insights.append("Improve cash reserves and reduce operational inefficiencies.")
    else:
        insights.append("Maintain current strategy while planning for growth.")

    return insights
