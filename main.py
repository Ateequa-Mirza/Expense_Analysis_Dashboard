from src.load_data import load_dataset

from src.analysis import (
    category_analysis,
    monthly_analysis,
    payment_analysis,
    budget_analysis,
    project_insights
)

from src.visualization import (
    category_chart,
    monthly_chart,
    payment_chart,
    budget_chart
)

from src.insights import show_insights

# Load dataset
df = load_dataset()

# Perform analysis
category_spending = category_analysis(df)

monthly_spending = monthly_analysis(df)

payment_mode = payment_analysis(df)

budget, actual = budget_analysis(df)

insights = project_insights(df)

# Generate visualizations
category_chart(category_spending)

monthly_chart(monthly_spending)

payment_chart(payment_mode)

budget_chart(budget, actual)

# Display insights
show_insights(insights)

print("\nDashboard generated successfully.")