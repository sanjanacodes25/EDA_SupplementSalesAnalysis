Supplement Sales Data Analysis and Visualization

This repository contains a Python script for comprehensive exploratory data analysis (EDA) and visualization of the
Supplement_Sales_Weekly_Expanded.csv dataset. The script generates multiple charts to analyze trends, product
performance, seasonality, and feature correlations.

📊 Overview of Charts

The sales_analysis_charts.py script generates a total of 10 visualizations, providing a deep dive into the supplement
 sales data:

![Figure 1](figures/Figure_1.png)
Line Plot-Daily Revenue Over Time
Shows daily changes in total revenue across all products, highlighting short-term volatility and revenue spikes/dips.
![Figure 2](figures/Figure_2.png)
Heatmap-Location vs. Platform (Record Count)
A heatmap detailing the volume of sales transactions (record count) broken down by the purchasing location and the
e-commerce platform used.
![Figure 3](figures/Figure_3.png)
Line Plot-Monthly Revenue Trend
A line plot tracking the aggregated total revenue for each month, useful for observing long-term growth or decline
trends.
![Figure 4](figures/Figure_4.png)
Line Plot-Weekly Units Sold Trend
Displays the total number of units sold, aggregated weekly, which helps in spotting recent short-term sales performance
trends.
![Figure 5](figures/Figure_5.png)
Bar Chart-Top 10 Products by Revenue
A horizontal bar chart identifying the ten specific product names that have generated the highest cumulative revenue.
![Figure 6](figures/Figure_6.png)
Pie/Donut Chart-Revenue Contribution by Category
An interactive donut chart illustrating the proportional revenue share of each supplement category
(e.g., Protein, Vitamin) to the total revenue.
![Figure 7](figures/Figure_7.png)
Scatter Plot-Revenue vs. Units Sold
A scatter plot visualizing the correlation between units sold and revenue, where point size and color encode the Price
and Discount applied, respectively.
![Figure 8](figures/Figure_8.png)
Bar Chart-Total Revenue by Location
A bar chart comparing the aggregate revenue performance across different geographic locations where the products are
sold.
![Figure 9](figures/Figure_9.png)
Box Plot-Daily Revenue Distribution by Month
A box plot showing the statistical distribution of daily revenue across each month, useful for detecting seasonality
and outlier revenue days.
![Figure 10](figures/Figure_10.png)
Heatmap-Correlation Matrix
A heatmap showing the Pearson correlation coefficients between numerical features, indicating the strength and
direction of linear relationships.

🛠️ Requirements

To run this script, you will need Python and the following libraries installed:
pip install pandas numpy matplotlib seaborn plotly
You also need the Supplement_Sales_Weekly_Expanded.csv file in the same directory as the Python script.

🚀 How to Run the Script

Save the files: Save the provided Python code as sales_analysis_charts.py and ensure the dataset
(Supplement_Sales_Weekly_Expanded.csv) is in the same folder.
Execute: Run the script from your terminal:
python sales_analysis_charts.py
The script will generate and display each of the ten visualizations sequentially in separate windows.
The Plotly chart will open in your default web browser for interactive viewing.

📁 Data Source
File: Supplement_Sales_Weekly_Expanded.csv
Columns Used: Date, Revenue, Units Sold, Units Returned, Location, Platform, Product Name, Category, Price, Discount.