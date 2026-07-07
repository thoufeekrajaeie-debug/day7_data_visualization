# ==========================
# 1. Import Libraries
# ==========================
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================
# 2. Read Dataset
# ==========================
df = pd.read_csv("RetailSales Day7.csv")

# ==========================
# 3. Calculate Total Sales by Category
# ==========================
category_sales = df.groupby("Category")["Sales"].sum().reset_index()

# Check the result (optional)
print(category_sales)

# ==========================
# 4. Create Figure
# ==========================
plt.figure(figsize=(8,5))

# ==========================
# 5. Draw Bar Chart
# ==========================
sns.barplot(
    data=category_sales,
    x="Category",
    y="Sales"
)

# ==========================
# 6. Add Title and Labels
# ==========================
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

# Rotate labels if needed
plt.xticks(rotation=15)

# Add grid (optional)
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Adjust layout
plt.tight_layout()

# ==========================
# 7. Save the Chart (BEFORE show)
# ==========================
plt.savefig("Sales_by_category.png", dpi=300)

# ==========================
# 8. Display the Chart
# ==========================
plt.show()

# ==========================
# 9. Close the Figure (optional)
# ==========================
plt.close()

# ==========================
# Insight
# ==========================
# Electronics generated the highest total sales among all categories,
# while Books generated the lowest total sales.


# ==========================
# Profit by Region
# ==========================

region_profit = df.groupby("Region")["Profit"].sum().reset_index()

print(region_profit)


plt.figure(figsize=(8,5))

sns.barplot(
    data=region_profit,
    x="Region",
    y="Profit"
)

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()


plt.savefig("Profit_by_region.png", dpi=300)

plt.show()

plt.close()

# ========================
# Insight:
# ========================
# The West region generated the highest total profit,
# while the South region generated the lowest total profit.

# ==========================
# 4. Scatter Plot showing Sales vs Profit
# ==========================

# Create a figure
plt.figure(figsize=(8,5))

# Create Scatter Plot
sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit"
)

# Add title and labels
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")

# Add grid
plt.grid(True, linestyle="--", alpha=0.5)

# Adjust layout
plt.tight_layout()

# Save the chart
plt.savefig("Sales_vs_Profit.png", dpi=300)

# Display the chart
plt.show()

# Close the figure
plt.close()

# Insight:
# The scatter plot shows a positive correlation between sales and profit, indicating that as sales increase, profit tends to increase as well. However, there are some outliers where high sales do not correspond to high profit, suggesting that other factors may be affecting profitability.

# ==========================
# 5. Boxplot to detect Outliers in Sales
# ==========================

# Create a figure
plt.figure(figsize=(8,5))

# Create Boxplot
sns.boxplot(
    data=df,
    y="Sales"
)

# Add title and labels
plt.title("Boxplot of Sales")
plt.ylabel("Sales")

# Adjust layout
plt.tight_layout()

# Save the chart
plt.savefig("Sales_boxplot.png", dpi=300)

# Display the chart
plt.show()

# Close the figure
plt.close()

# Insight:
# Most sales values fall within a relatively small range , while a few transactions have exceptionally high sales and appear as outliers.

# ==========================
# 7. Subplots
# ==========================

# Prepare data
category_sales = df.groupby("Category")["Sales"].sum().reset_index()
region_profit = df.groupby("Region")["Profit"].sum().reset_index()

# Create subplots
fig, ax = plt.subplots(1, 2, figsize=(14,5))

# First Chart
sns.barplot(
    data=category_sales,
    x="Category",
    y="Sales",
    ax=ax[0]
)

ax[0].set_title("Sales by Category")
ax[0].set_xlabel("Category")
ax[0].set_ylabel("Total Sales")
ax[0].tick_params(axis='x', rotation=20)

# Second Chart
sns.barplot(
    data=region_profit,
    x="Region",
    y="Profit",
    ax=ax[1]
)

ax[1].set_title("Profit by Region")
ax[1].set_xlabel("Region")
ax[1].set_ylabel("Total Profit")

# Adjust layout
plt.tight_layout()

# Save the chart
plt.savefig("Subplots.png", dpi=300)

# Display the chart
plt.show()

# Close the figure
plt.close()

# Insight:
# The subplot compares total sales by category and total profit by region .
# Electronics has the highest sales, while the west region generates the highest total profit.