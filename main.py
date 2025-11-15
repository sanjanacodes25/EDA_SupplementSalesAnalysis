import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import warnings

# Suppress minor warnings for cleaner output
warnings.filterwarnings("ignore")

# Load the dataset
df = pd.read_csv("Supplement_Sales_Weekly_Expanded.csv")
# Convert 'Date' column to datetime (handling potential different formats automatically)
df["Date"] = pd.to_datetime(df["Date"])

# Data Cleaning Checks (as per user's original code)
# print(f"Missing values count: {df.isna().sum().sum()}")
# print(f"Duplicate rows count: {df.duplicated().sum()}")

# Aggregate daily sales
daily_sales = df.groupby("Date").agg({
    "Revenue": "sum",
    "Units Sold": "sum",
    "Units Returned": "sum"
}).reset_index()

# ----------------------------------------------------
# USER'S ORIGINAL PLOTS
# ----------------------------------------------------

# lineplot: Daily Revenue Over Time
plt.figure(figsize=(10, 6))
sns.lineplot(x="Date", y="Revenue", data=daily_sales)
plt.title("Daily Revenue Over Time", fontsize=16)
plt.xlabel("Date", fontsize=12)
plt.ylabel("Revenue ($)", fontsize=12)
plt.xticks(rotation=45)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

# Create pivot table and plot heatmap: Location vs Platform (Number of Records)
pivot_count = pd.pivot_table(df, values='Units Sold', index='Location', columns='Platform', aggfunc='count', fill_value=0)
plt.figure(figsize=(10, 6))
sns.heatmap(pivot_count, annot=True, fmt="d", cmap="YlGnBu", linewidths=.5, linecolor='white', cbar_kws={'label': 'Number of Records'})
plt.title("Location vs Platform (Number of Records)", fontsize=16)
plt.xlabel("Platform", fontsize=12)
plt.ylabel("Location", fontsize=12)
plt.tight_layout()
plt.show()

# LINEGRAPH: Monthly Revenue Trend
# Group by month and year to calculate total revenue per month
monthly_revenue = df.set_index('Date')['Revenue'].resample('M').sum().reset_index()
# Extract month names for x-axis labels
month_names = monthly_revenue['Date'].dt.strftime('%b %Y')

plt.figure(figsize=(18, 6))
plt.plot(monthly_revenue['Date'], monthly_revenue['Revenue'], marker='o', color='#1f77b5', linewidth=2, markersize=5, label='Monthly Revenue')
# Customize the plot
plt.title('Monthly Revenue Trend (Jan 2020 - Mar 2025)', fontsize=16)
plt.xlabel('Month', fontsize=12)
plt.ylabel('Revenue ($)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.xticks(monthly_revenue['Date'], month_names, rotation=45, ha='right')
plt.legend(loc='upper left')
plt.tight_layout()
plt.show()

# ----------------------------------------------------
# NEW CHARTS AS REQUESTED
# ----------------------------------------------------

# 1. Sales Over Time – Line chart showing weekly units sold trends
weekly_sales = df.set_index('Date')['Units Sold'].resample('W').sum().reset_index()

plt.figure(figsize=(12, 6))
sns.lineplot(x="Date", y="Units Sold", data=weekly_sales, color='teal')
plt.title("Weekly Units Sold Trend Over Time", fontsize=16)
plt.xlabel("Date", fontsize=12)
plt.ylabel("Units Sold (Weekly Sum)", fontsize=12)
plt.xticks(rotation=45)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()


# 2. Top-Selling Products – Bar chart of products with highest revenue
top_products = df.groupby('Product Name')['Revenue'].sum().nlargest(10).reset_index()

plt.figure(figsize=(12, 7))
sns.barplot(x='Revenue', y='Product Name', data=top_products, palette='viridis')
plt.title("Top 10 Products by Total Revenue", fontsize=16)
plt.xlabel("Total Revenue ($)", fontsize=12)
plt.ylabel("Product Name", fontsize=12)
plt.tight_layout()
plt.show()


# 3. Sales by Category – Pie chart showing category-wise revenue contribution
category_revenue = df.groupby('Category')['Revenue'].sum().reset_index()

# Use Plotly for an interactive and visually appealing pie chart
fig = px.pie(
    category_revenue,
    values='Revenue',
    names='Category',
    title='Revenue Contribution by Product Category',
    hole=.3, # Donut chart style
    template='seaborn'
)
fig.update_traces(textposition='inside', textinfo='percent+label')
fig.show()


# 4. Revenue vs. Quantity Sold – Scatter plot to find patterns (colored by Price)
plt.figure(figsize=(10, 7))
# Plotting the relationship, using Price to show how it influences the Revenue/Quantity correlation
sns.scatterplot(
    x='Units Sold',
    y='Revenue',
    hue='Price', # Color based on price
    size='Discount', # Size based on discount
    data=df,
    palette='Spectral',
    alpha=0.7
)
plt.title("Revenue vs. Units Sold (Colored by Price, Sized by Discount)", fontsize=16)
plt.xlabel("Units Sold", fontsize=12)
plt.ylabel("Revenue ($)", fontsize=12)
plt.legend(title='Price / Discount', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()


# 5. Customer Segmentation / Demographics – Bar chart of sales by Location
location_sales = df.groupby('Location')['Revenue'].sum().sort_values(ascending=False).reset_index()

plt.figure(figsize=(10, 6))
sns.barplot(x='Location', y='Revenue', data=location_sales, palette='icefire')
plt.title("Total Revenue by Geographic Location", fontsize=16)
plt.xlabel("Location", fontsize=12)
plt.ylabel("Total Revenue ($)", fontsize=12)
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# 6. Seasonality or Monthly Trends – Box plot of Daily Revenue Distribution by Month
# Extract month name for better plotting
df['Month'] = df['Date'].dt.strftime('%b')
# Order of months for correct plotting
month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
# Recalculate daily_sales with Month column
daily_sales['Month'] = daily_sales['Date'].dt.strftime('%b')

plt.figure(figsize=(12, 6))
sns.boxplot(x='Month', y='Revenue', data=daily_sales, order=month_order, palette='Pastel1')
plt.title("Daily Revenue Distribution by Month (Seasonality Check)", fontsize=16)
plt.xlabel("Month", fontsize=12)
plt.ylabel("Daily Revenue ($)", fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()


# 7. Correlation Analysis – Heatmap of correlations between numerical features
# Select numerical columns for correlation matrix
numerical_cols = ['Units Sold', 'Price', 'Revenue', 'Discount', 'Units Returned']
correlation_matrix = df[numerical_cols].corr()

plt.figure(figsize=(8, 6))
sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap='coolwarm',
    fmt=".2f",
    linewidths=.5,
    linecolor='black',
    cbar_kws={'label': 'Correlation Coefficient'}
)
plt.title("Correlation Matrix of Key Sales Metrics", fontsize=16)
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)
plt.tight_layout()
plt.show()