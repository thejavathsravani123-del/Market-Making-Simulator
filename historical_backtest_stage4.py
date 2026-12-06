import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================
# 1. LOAD HISTORICAL MARKET DATA
# =====================================

df = pd.read_csv("market_analysis.csv", index_col=0, parse_dates=True)

df = df.dropna()

prices = df["Price"].to_numpy()
volatility = df["Volatility"].to_numpy()

# =====================================
# 2. STRATEGY PARAMETERS
# =====================================

initial_cash = 100000
cash = initial_cash

inventory = 0
max_inventory = 10

base_spread = 0.001
volatility_factor = 0.5
inventory_factor = 0.0005

results = []

# =====================================
# 3. HISTORICAL BACKTESTING
# =====================================

for i in range(1, len(df)):

    market_price = prices[i - 1]
    next_price = prices[i]

    # Use only volatility known at the
    # previous trading day's close
    current_volatility = volatility[i - 1]

    # Calculate dynamic spread
    spread = market_price * (
        base_spread +
        volatility_factor * current_volatility
    )

    # Adjust quotes according to inventory
    fair_price = market_price - (
        inventory * market_price * inventory_factor
    )

    bid_price = fair_price - spread / 2
    ask_price = fair_price + spread / 2

    # Simulate orders using next day's
    # closing price as a simplified fill proxy

    if next_price <= bid_price and inventory < max_inventory:

        cash -= bid_price
        inventory += 1
        trade = "BUY"

    elif next_price >= ask_price and inventory > -max_inventory:

        cash += ask_price
        inventory -= 1
        trade = "SELL"

    else:
        trade = "NONE"

    # Calculate mark-to-market P&L
    pnl = cash + inventory * next_price - initial_cash

    results.append({
        "Date": df.index[i],
        "Market_Price": next_price,
        "Bid_Price": bid_price,
        "Ask_Price": ask_price,
        "Spread": spread,
        "Inventory": inventory,
        "Trade": trade,
        "Cash": cash,
        "PnL": pnl
    })

# =====================================
# 4. SAVE BACKTEST RESULTS
# =====================================

results_df = pd.DataFrame(results)

results_df.to_csv("backtest_results.csv", index=False)

# =====================================
# 5. PERFORMANCE SUMMARY
# =====================================

print("\n===== BACKTEST RESULTS =====")

print("Total Trading Days:", len(results_df))
print("Total Trades:", (results_df["Trade"] != "NONE").sum())
print("Final Inventory:", inventory)
print("Final Cash:", round(cash, 2))
print("Final P&L:", round(results_df["PnL"].iloc[-1], 2))

# =====================================
# 6. VISUALIZATION
# =====================================

fig, axes = plt.subplots(4, 1, figsize=(13, 16))

axes[0].plot(results_df["Date"], results_df["Market_Price"])
axes[0].set_title("Historical Market Price")
axes[0].set_ylabel("Price")
axes[0].grid()

axes[1].plot(results_df["Date"], results_df["Bid_Price"], label="Bid")
axes[1].plot(results_df["Date"], results_df["Ask_Price"], label="Ask")
axes[1].set_title("Dynamic Bid and Ask Prices")
axes[1].legend()
axes[1].grid()

axes[2].plot(results_df["Date"], results_df["PnL"])
axes[2].set_title("Historical Backtesting P&L")
axes[2].set_ylabel("Profit / Loss")
axes[2].grid()

axes[3].plot(results_df["Date"], results_df["Inventory"])
axes[3].set_title("Inventory Management")
axes[3].set_ylabel("Inventory")
axes[3].grid()

plt.tight_layout()
plt.show()
