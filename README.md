# Sales Data Analysis and Interactive Dashboard
This is a simple project that focuses on analyzing retail sales data and presenting the results through both Python-based visualizations and an interactive dashboard. The main idea was to take raw sales data, clean and process it, and then extract useful insights that could actually help in decision-making.

Instead of just plotting graphs, the goal was to understand patterns like which categories perform well, how discounts affect profit, and how sales vary across regions and time.

## Project Overview
The project uses a sample retail dataset and performs:
* Data cleaning and preprocessing
* Exploratory data analysis
* Visualization of key trends
* Creation of an interactive dashboard

The final output includes both Python-generated insights and a standalone HTML dashboard that can be opened directly in a browser.

## Project Structure
The project contains the following main files:
* The dataset used for analysis: Sample - Superstore.csv 
*  A flexible script that works with both CSV and PDF inputs: analysis_with_pdf.py
* A focused script specifically for the Superstore dataset: main_analysis.py 
* Interactive dashboard built using HTML, CSS, and JavaScript: sales_dashboard.html 
* Project documentation: README.md 

## Features
### Data Analysis
* Automatic detection of important columns like sales, profit, date, and region
* Handling of missing values and duplicate records
* Monthly and yearly sales trend analysis
* Category-wise and segment-wise performance
* Regional comparison of sales
* Analysis of how discounts affect profit
* Identification of loss-making areas
* Top-performing sub-categories

### Visualizations (Python)
The analysis scripts generate multiple types of plots:
* Bar charts for category, region, and segment comparisons
* Line charts to show trends over time
* Scatter plots for understanding relationships (like sales vs profit)
* Heatmaps to show correlation between variables

### Interactive Dashboard
The HTML dashboard is designed to present the analysis in a more user-friendly way.

It includes:
* Summary cards showing total sales, profit, and number of orders
* Charts for category, region, and segment distribution
* Monthly sales trend visualization
* Top-performing sub-categories
* Discount vs profit analysis
* A section highlighting key insights

The dashboard works directly in the browser and does not require any setup.

## How to Run
### Running the Analysis
1. Install required libraries: pip install pandas matplotlib seaborn tabula-py
2. Run the scripts: python analysis_with_pdf.py or python main_analysis.py

### Viewing the Dashboard
Simply open the file in any web browser: sales_dashboard.html

No additional setup is required.

## Significant Insights
Some of the main observations from the analysis:
* The Technology category contributes the highest sales
* Sales show clear variation across different months
* Some regions generate high sales but also show losses
* Higher sales do not always mean higher profit
* A few sub-categories dominate overall revenue
* Increasing discounts tends to reduce profit
* The Consumer segment contributes the most to total sales
* Sales show growth over time, but not consistently

## Dataset
The dataset used contains over 1000 records of sales transactions, including:
* Order date
* Sales amount
* Profit
* Discount
* Category and sub-category
* Region
* Customer segment

This is a commonly used sample dataset for learning sales analysis.

## Technologies Used
* Python (Pandas for data handling)
* Matplotlib and Seaborn for visualization
* HTML, CSS, and JavaScript for the dashboard
* Chart.js for interactive charts

## Future Scope
Some features that can be added later:
* Filters in the dashboard (by date, region, category)
* Integration with a backend for real-time data
* Exporting reports to PDF or Excel
* Adding prediction models for future sales
