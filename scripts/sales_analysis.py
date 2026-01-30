import pandas as pd

# Load sales data
df = pd.read_csv("../data/sales.csv")

# Basic cleaning
df.dropna(inplace=True)

# Simple metrics
total_sales = df["sales_amount"].sum()
print("Total Sales:", total_sales)
