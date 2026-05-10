import matplotlib.pyplot as plt

# DONUT CHART

def category_chart(category_spending):

    plt.figure(figsize=(9,9))

    colors = [
        "#FF6B6B",
        "#4ECDC4",
        "#FFD93D",
        "#6A4C93",
        "#1A936F",
        "#3A86FF",
        "#F95738"
    ]

    plt.pie(
        category_spending,
        labels=category_spending.index,
        autopct='%1.1f%%',
        pctdistance=0.78,
        startangle=90,
        colors=colors,
        textprops={'fontsize': 11, 'fontweight': 'bold'},
        wedgeprops=dict(width=0.38, edgecolor='white')
    )

    plt.title(
        "Expense Distribution by Category",
        fontsize=20,
        fontweight='bold'
    )

    plt.tight_layout()

    plt.savefig(
        "output/category_distribution.png",
        dpi=300
    )

    plt.close()

# LINE CHART

def monthly_chart(monthly_spending):

    plt.figure(figsize=(12,6))

    monthly_spending.plot(
        kind="line",
        marker='o',
        linewidth=4,
        color="#3A86FF"
    )

    plt.title(
        "Monthly Spending Trend",
        fontsize=18,
        fontweight='bold'
    )

    plt.xlabel(
        "Month",
        fontsize=12
    )

    plt.ylabel(
        "Amount",
        fontsize=12
    )

    plt.grid(
        linestyle='--',
        alpha=0.5
    )

    plt.tight_layout()

    plt.savefig(
        "output/monthly_trend.png",
        dpi=300
    )

    plt.close()


# HORIZONTAL BAR CHART

def payment_chart(payment_mode):

    plt.figure(figsize=(10,6))

    bars = plt.barh(
        payment_mode.index,
        payment_mode.values,
        color=[
    "#1D3557",
    "#457B9D",
    "#A8DADC"
]
    )

    # ADD VALUES ON BARS
    for bar in bars:

        width = bar.get_width()

        plt.text(
            width + 1,
            bar.get_y() + bar.get_height()/2,
            f'{width}',
            va='center',
            fontsize=11,
            fontweight='bold'
        )

    plt.title(
        "Payment Mode Distribution",
        fontsize=20,
        fontweight='bold'
    )

    plt.xlabel(
        "Number of Transactions",
        fontsize=12
    )

    plt.ylabel(
        "Payment Mode",
        fontsize=12
    )

    plt.grid(
        axis='x',
        linestyle='--',
        alpha=0.4
    )

    plt.tight_layout()

    plt.savefig(
        "output/payment_mode.png",
        dpi=300
    )

    plt.close()

# BUDGET VS ACTUAL

def budget_chart(budget, actual):

    plt.figure(figsize=(12,6))

    x = range(len(actual.index))

    plt.bar(
        x,
        budget,
        width=0.4,
        label='Budget',
        color="#4ECDC4"
    )

    plt.bar(
        [i + 0.4 for i in x],
        actual,
        width=0.4,
        label='Actual',
        color="#FF6B6B"
    )

    plt.xticks(
        [i + 0.2 for i in x],
        actual.index,
        rotation=20
    )

    plt.title(
        "Budget vs Actual Spending",
        fontsize=18,
        fontweight='bold'
    )

    plt.xlabel(
        "Category",
        fontsize=12
    )

    plt.ylabel(
        "Amount",
        fontsize=12
    )

    plt.legend()

    plt.grid(
        axis='y',
        linestyle='--',
        alpha=0.4
    )

    plt.tight_layout()

    plt.savefig(
        "output/budget_vs_actual.png",
        dpi=300
    )

    plt.close()