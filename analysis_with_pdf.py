import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

# ---------------------------
# LOAD DATA (CSV / PDF)
# ---------------------------
def load_data(file_path):
    if file_path.endswith('.csv'):
        df = pd.read_csv(file_path)

    elif file_path.endswith('.pdf'):
        import tabula
        df_list = tabula.read_pdf(file_path, pages='all', multiple_tables=True)
        df = pd.concat(df_list, ignore_index=True)

    else:
        raise ValueError("Unsupported file format. Use CSV or PDF.")

    return df


# ---------------------------
# AUTO COLUMN DETECTION
# ---------------------------
def detect_columns(df):
    col_map = {}

    for col in df.columns:
        c = col.lower()

        if 'sale' in c or 'revenue' in c or 'amount' in c:
            col_map['sales'] = col
        elif 'profit' in c or 'gain' in c:
            col_map['profit'] = col
        elif 'date' in c or 'time' in c:
            col_map['date'] = col
        elif 'region' in c or 'location' in c:
            col_map['region'] = col
        elif 'category' in c:
            col_map['category'] = col
        elif 'segment' in c or 'customer' in c:
            col_map['segment'] = col
        elif 'discount' in c:
            col_map['discount'] = col

    return col_map


# ---------------------------
# MAIN EXECUTION
# ---------------------------
file_path = "SampleSuperstore.csv"   # 🔁 Change this for other datasets

df = load_data(file_path)

# ---------------------------
# CLEANING
# ---------------------------
df.drop_duplicates(inplace=True)
df = df.dropna(how='all')

# ---------------------------
# DETECT COLUMNS
# ---------------------------
col_map = detect_columns(df)
print("\nDetected Columns:", col_map)

# ---------------------------
# DATE HANDLING
# ---------------------------
if 'date' in col_map:
    df[col_map['date']] = pd.to_datetime(df[col_map['date']], errors='coerce')
    df['Month'] = df[col_map['date']].dt.month
    df['Year'] = df[col_map['date']].dt.year


# ---------------------------
# TOTAL SALES
# ---------------------------
if 'sales' in col_map:
    total_sales = df[col_map['sales']].sum()
    print("\nTotal Sales:", total_sales)


# ---------------------------
# CATEGORY ANALYSIS
# ---------------------------
if 'category' in col_map and 'sales' in col_map:
    plt.figure(figsize=(8,5))
    df.groupby(col_map['category'])[col_map['sales']].sum().plot(kind='bar')
    plt.title("Sales by Category")
    plt.xlabel("Category")
    plt.ylabel("Sales")
    plt.show()


# ---------------------------
# REGION ANALYSIS
# ---------------------------
if 'region' in col_map and 'sales' in col_map:
    plt.figure(figsize=(8,5))
    region_sales = df.groupby(col_map['region'])[col_map['sales']].sum()
    sns.barplot(x=region_sales.index, y=region_sales.values)
    plt.title("Sales by Region")
    plt.xlabel("Region")
    plt.ylabel("Sales")
    plt.show()


# ---------------------------
# MONTHLY TREND
# ---------------------------
if 'Month' in df.columns and 'sales' in col_map:
    plt.figure(figsize=(8,5))
    df.groupby('Month')[col_map['sales']].sum().plot()
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.show()


# ---------------------------
# YEARLY TREND
# ---------------------------
if 'Year' in df.columns and 'sales' in col_map:
    plt.figure(figsize=(8,5))
    df.groupby('Year')[col_map['sales']].sum().plot()
    plt.title("Yearly Sales Trend")
    plt.xlabel("Year")
    plt.ylabel("Sales")
    plt.show()


# ---------------------------
# PROFIT VS SALES
# ---------------------------
if 'sales' in col_map and 'profit' in col_map:
    plt.figure(figsize=(8,5))
    sns.scatterplot(x=df[col_map['sales']], y=df[col_map['profit']])
    plt.title("Sales vs Profit")
    plt.xlabel("Sales")
    plt.ylabel("Profit")
    plt.show()


# ---------------------------
# DISCOUNT VS PROFIT
# ---------------------------
if 'discount' in col_map and 'profit' in col_map:
    plt.figure(figsize=(8,5))
    sns.scatterplot(x=df[col_map['discount']], y=df[col_map['profit']])
    plt.title("Discount vs Profit")
    plt.xlabel("Discount")
    plt.ylabel("Profit")
    plt.show()


# ---------------------------
# SEGMENT ANALYSIS
# ---------------------------
if 'segment' in col_map and 'sales' in col_map:
    plt.figure(figsize=(8,5))
    df.groupby(col_map['segment'])[col_map['sales']].sum().plot(kind='bar')
    plt.title("Sales by Segment")
    plt.xlabel("Segment")
    plt.ylabel("Sales")
    plt.show()


# ---------------------------
# GENERIC NUMERIC ANALYSIS (BONUS)
# ---------------------------
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns

if len(numeric_cols) > 1:
    plt.figure(figsize=(8,5))
    sns.heatmap(df[numeric_cols].corr(), annot=True, cmap='coolwarm')
    plt.title("Correlation Matrix")
    plt.show()


# ---------------------------
# FINAL INSIGHTS
# ---------------------------
print("\nKEY INSIGHTS:")
print("- Sales trends identified across time (monthly/yearly)")
print("- Category and segment performance analyzed")
print("- Regional performance differences observed")
print("- Profitability impacted by discounts and sales patterns")
print("- Correlation between numerical variables explored")