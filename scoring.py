def calculate_financial_health(row):
    score = 0

    # Revenue
    if row["AnnualRevenue"] > 5_000_000:
        score += 25
    elif row["AnnualRevenue"] > 3_000_000:
        score += 18
    else:
        score += 10

    # Profitability
    profit_margin = row["NetIncome"] / row["AnnualRevenue"]
    if profit_margin > 0.20:
        score += 25
    elif profit_margin > 0.10:
        score += 18
    else:
        score += 10

    # Credit Score
    if row["CreditScore"] >= 750:
        score += 25
    elif row["CreditScore"] >= 680:
        score += 18
    else:
        score += 10

    # Late payments
    if row["LatePayments"] == 0:
        score += 15
    elif row["LatePayments"] <= 3:
        score += 10
    else:
        score += 5

    # Debt burden
    debt_ratio = row["Debt"] / row["AnnualRevenue"]
    if debt_ratio < 0.2:
        score += 10
    elif debt_ratio < 0.4:
        score += 7
    else:
        score += 4

    return round(score, 2)


def assign_risk(score):
    if score >= 80:
        return "Low"
    elif score >= 60:
        return "Medium"
    else:
        return "High"
