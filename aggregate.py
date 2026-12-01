import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns

# Excercise 1- Revenue by Region
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

df.info()

by_region = (df.groupby("region")['revenue'].sum().reset_index()
             .sort_values('revenue', ascending=False))

print(by_region)

plt.figure(figsize=(10,5))
plt.bar(by_region["region"], by_region["revenue"], color="#FFB6C1")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()
#Findings: South had highest total revenue at $596,255.96.

# Exsercise 2 - Monthly Revenue Trend
df["month"] = df["order_date"].dt.month

monthly = df.groupby("month")["revenue"].sum().reset_index()

print("\nMonthly revenue")
print(monthly)

plt.figure(figsize=(10,5))
plt.plot(monthly["month"], monthly["revenue"], 
         marker="o", color="#FFB6C1")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

peak = monthly.loc[monthly["revenue"].idxmax()]

monthly_average = monthly.set_index("month")["revenue"].reindex(
    range(1, 13), fill_value=0
).mean()

percent_above = (peak["revenue"] - monthly_average) / monthly_average * 100

print("Peak month:", int(peak["month"]))
print("Percentage above average:", round(percent_above, 2))
#Findings: Month had the highest revenue and it was 
# % above the average monthly revenue

# Excercise 3 - Order Size Distribution
print("\nMedian order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())

plt.figure(figsize=(10,5))
sns.histplot(df["revenue"], bins=20, color="#FFB6C1")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()
#Findings: The distribution is 
# The mean/meidan better represents a typical order because it gives 
# the typical number an order is when weighing all orders out

# Excercise 4 - Monthly Order Values 
# Which month has the highest average order value?
# bar chart helps with seperating each month into an easy visual

avg_order_by_month = df.groupby("month")["revenue"].mean().reset_index()

print("\nAverage order value by month:")
print(avg_order_by_month)

plt.figure(figsize=(10,5))
plt.bar(avg_order_by_month["month"], avg_order_by_month["revenue"], color="#FFB6C1")

plt.title("Average Order Value by Month")
plt.xlabel("Month")
plt.ylabel("Average Order Value ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

top_month = avg_order_by_month.loc[avg_order_by_month["revenue"].idxmax()]

print("Month with highest average order value:", int(top_month["month"]))
print("Highest average order value:", round(top_month["revenue"], 2))
#Findings: month had the highest average order value of $

# Excercise 5
# I replaces the matplotlib histogram in the third exercise with a seaborn histogram
# Seaborn provides different default chart styling

# Excercise 6 - Multiple Aggregations
by_region_stats = df.groupby("region").agg({
    "revenue": "sum", 
    "order_id": "count"
}).reset_index()

by_region_stats["aov"] = (
    by_region_stats["revenue"] / by_region_stats["order_id"]
)

print("\nRegion statistics:")
print(by_region_stats.sort_values("aov", ascending=False))

most_orders = by_region_stats.loc[
    by_region_stats["order_id"].idxmax()
]

highest_aov = by_region_stats.loc[
    by_region_stats["aov"].idxmax()
]

print("Most orders:", most_orders["region"])
print("Highest AOV:", highest_aov["region"])
# Most oders:
# Highest Average order value 


