
# ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up
# Name: Kaden

# SELF-ASSESSMENT
# 1. The charts show the main findings, but clear titles and labels
# help someone understand the results quickly.
# 2. Q1: The region with the highest revenue is the strongest sales region.
# Q2: The peak month is the month with the highest total revenue.
# Q3: Revenue is right-skewed, so the median is useful because
# unusually large orders can raise the mean.
# 3. The most difficult part was grouping the data and making
# charts. Saving each chart in the correct folder also required care.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create charts folder if it does not exist
os.makedirs("charts", exist_ok=True)

# Load cleaned Lab 14 data
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# EXERCISE 1 — Q1: Revenue by region
# Business question: Which region generates the most revenue?

region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

print("\nQ1 — Revenue by region:")
print(region_revenue)

top_region = region_revenue.iloc[0]
print(
    f"Top region: {top_region['region']} "
    f"with ${top_region['revenue']:,.2f} in revenue."
)

plt.figure(figsize=(9, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"])
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()


# EXERCISE 2 — Q2: Monthly revenue trend
# Business question: Which month has the highest revenue?

df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)

average_monthly = monthly_revenue.mean()
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
percent_above_average = (
    (peak_revenue - average_monthly) / average_monthly * 100
)

print("\nQ2 — Monthly revenue:")
print(monthly_revenue)
print(
    f"Peak month: {peak_month}, "
    f"{percent_above_average:.2f}% above the monthly average."
)

plt.figure(figsize=(9, 5))
plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o"
)
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()


# EXERCISE 3 — Q3: Order size distribution
# Business question: How are order revenues distributed?

print("\nQ3 — Order revenue statistics:")
print(f"Median: ${df['revenue'].median():,.2f}")
print(f"Mean: ${df['revenue'].mean():,.2f}")

# The mean can be pulled upward by unusually large orders.
# The median better represents a typical order when data is right-skewed.

plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20)
plt.title("Distribution of Order Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()


# EXERCISE 4 — Q4: Revenue by product category
# Business question: Which product categories generate the most revenue?
# A bar chart is appropriate because it compares totals across categories.

category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nQ4 — Revenue by product category:")
print(category_revenue)

plt.figure(figsize=(10, 5))
plt.bar(category_revenue.index, category_revenue.values)
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()


# EXERCISE 5 — Seaborn version of Q1
# Seaborn provides a different default chart appearance.

plt.figure(figsize=(9, 5))
sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue"
)
plt.title("Revenue by Region — Seaborn")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Seaborn provides a different default visual style and can
# make statistical charts with less formatting code.


# EXERCISE 6 — Multiple aggregations

regional_summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("revenue", "count")
    )
)

regional_summary["average_order_value"] = (
    regional_summary["total_revenue"] /
    regional_summary["order_count"]
)

print("\nQ6 — Regional summary:")
print(regional_summary)

most_orders = regional_summary["order_count"].idxmax()
highest_average = regional_summary["average_order_value"].idxmax()

print("Most orders:", most_orders)
print("Highest average order value:", highest_average)

# The region with the most orders has the largest order count.
# The region with the highest average order value has the
# highest revenue divided by its order count.


# EXERCISE 7 — Notebook tidy-up
# This Python script uses section comments before each chart
# instead of Jupyter markdown headings.


print("\nAll charts saved successfully in the charts folder.")
