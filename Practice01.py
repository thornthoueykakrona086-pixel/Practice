# Stock Market Data Analyzer
import numpy as np
import pandas as pd

data = {
    "Date": pd.date_range("2026-01-01", periods=10),
    "Close": [100, 105, 102, 110, 108, 115, 120, 118, 125, 130]
}

df = pd.DataFrame(data)

# Calculate daily returns
df["Daily_Return"] = df["Close"].pct_change() * 100

# Calculate moving averages
df["MA_3"] = df["Close"].rolling(3).mean()
df["MA_5"] = df["Close"].rolling(5).mean()

# Calculate volatility
volatility = df["Daily_Return"].std()

# Calculate highest and lowest price
highest = df["Close"].max()
lowest = df["Close"].min()

print(df)
print("Volatility:", volatility)
print("Highest:", highest)
print("Lowest:", lowest)