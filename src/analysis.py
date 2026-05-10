def category_analysis(df):

    return df.groupby("Category")["Amount"].sum()


def monthly_analysis(df):

    return df.groupby("Month")["Amount"].sum()


def payment_analysis(df):

    return df["Payment_Mode"].value_counts()


def budget_analysis(df):

    actual_spending = df.groupby("Category")["Amount"].sum()

    budget = actual_spending * 0.85

    return budget, actual_spending


def project_insights(df):

    insights = {
        "Total Spending": df["Amount"].sum(),
        "Average Spending": round(df["Amount"].mean(), 2),
        "Highest Expense": df["Amount"].max(),
    }

    return insights