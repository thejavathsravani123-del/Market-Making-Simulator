import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Download historical data
ticker = "RELIANCE.NS"

data = yf.download(
    ticker,
    period="1y",
    interval="1d",
    auto_adjust=True
)

# Extract closing prices
prices = data["Close"].squeeze()

# Calculate daily returns
returns = prices.pct_change()

# Calculate rolling volatility
volatility = returns.rolling(window=20).std()

# Create analysis dataframe
df = pd.DataFrame({
    "Price": prices,
    "Returns": returns,
    "Volatility": volatility
})

df = df.dropna()

# Display results
print("\nHistorical Market Analysis")
print(df.head())

print("\nAverage Daily Return:", df["Returns"].mean())
print("Average Daily Volatility:", df["Volatility"].mean())

# Save analysis
df.to_csv("market_analysis.csv")

# Graph 1: Historical price
plt.figure(figsize=(12, 5))
plt.plot(df.index, df["Price"])
plt.title("Reliance Historical Stock Price")
plt.xlabel("Date")
plt.ylabel("Price")
plt.grid()

# Graph 2: Daily returns
plt.figure(figsize=(12, 5))
plt.plot(df.index, df["Returns"])
plt.title("Daily Returns")
plt.xlabel("Date")
plt.ylabel("Returns")
plt.grid()

# Graph 3: Rolling volatility
plt.figure(figsize=(12, 5))
plt.plot(df.index, df["Volatility"])
plt.title("20-Day Rolling Volatility")
plt.xlabel("Date")
plt.ylabel("Volatility")
plt.grid()

plt.show()