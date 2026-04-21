import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

# ---------------------------
# LOAD DATA
# ---------------------------
df = pd.read_csv("/Users/radhika/Desktop/sales_analysis/Sample - Superstore.csv")

# ---------------------------
# CLEANING
# ---------------------------
df.drop_duplicates(inplace=True)

# ---------------------------
# FEATURE ENGINEERING
# ---------------------------
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Month'] = df['Order Date'].dt.month
df['Year'] = df['Order Date'].dt.year

# ---------------------------
# TOTAL SALES
# ---------------------------
total_sales = df['Sales'].sum()
print("Total Sales:", total_sales)

# ---------------------------
# SALES BY CATEGORY
# ---------------------------
plt.figure(figsize=(8,5))
category_sales = df.groupby('Category')['Sales'].sum()
category_sales.plot(kind='bar')
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()

# ---------------------------
# MONTHLY SALES TREND
# ---------------------------
plt.figure(figsize=(8,5))
monthly_sales = df.groupby('Month')['Sales'].sum()
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# ---------------------------
# REGION-WISE SALES
# ---------------------------
plt.figure(figsize=(8,5))
region_sales = df.groupby('Region')['Sales'].sum()
sns.barplot(x=region_sales.index, y=region_sales.values)
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.show()

# ---------------------------
# PROFIT VS SALES
# ---------------------------
plt.figure(figsize=(8,5))
sns.scatterplot(x=df['Sales'], y=df['Profit'])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()

# ---------------------------
# TOP 5 SUB-CATEGORIES
# ---------------------------
plt.figure(figsize=(8,5))
top_products = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False).head(5)
top_products.plot(kind='bar')
plt.title("Top 5 Sub-Categories by Sales")
plt.xlabel("Sub-Category")
plt.ylabel("Sales")
plt.show()

# ---------------------------
# LOSS ANALYSIS (NEGATIVE PROFIT)
# ---------------------------
plt.figure(figsize=(8,5))
loss = df[df['Profit'] < 0]
loss_region = loss.groupby('Region')['Profit'].sum()
loss_region.plot(kind='bar', color='red')
plt.title("Loss by Region")
plt.xlabel("Region")
plt.ylabel("Loss")
plt.show()

# ---------------------------
# DISCOUNT VS PROFIT
# ---------------------------
plt.figure(figsize=(8,5))
sns.scatterplot(x=df['Discount'], y=df['Profit'])
plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")
plt.show()

# ---------------------------
# SEGMENT-WISE SALES
# ---------------------------
plt.figure(figsize=(8,5))
segment_sales = df.groupby('Segment')['Sales'].sum()
segment_sales.plot(kind='bar')
plt.title("Sales by Customer Segment")
plt.xlabel("Segment")
plt.ylabel("Sales")
plt.show()

# ---------------------------
# YEARLY SALES TREND
# ---------------------------
plt.figure(figsize=(8,5))
yearly_sales = df.groupby('Year')['Sales'].sum()
yearly_sales.plot()
plt.title("Yearly Sales Trend")
plt.xlabel("Year")
plt.ylabel("Sales")
plt.show()

# ---------------------------
# KEY INSIGHTS
# ---------------------------
print("\nKEY INSIGHTS:")

print("1. Technology category contributes the highest sales among all categories.")
print("2. Sales show noticeable variation across months, indicating seasonal trends.")
print("3. Some regions generate high sales but also incur losses, affecting overall profitability.")
print("4. Higher sales do not always result in higher profit, as seen in the scatter analysis.")
print("5. A few sub-categories dominate total revenue, contributing significantly to sales.")
print("6. Higher discounts tend to reduce profit, showing a negative impact on margins.")
print("7. Consumer segment contributes the most to overall sales compared to other segments.")
print("8. Sales show variation across years, indicating growth patterns and fluctuations over time.")