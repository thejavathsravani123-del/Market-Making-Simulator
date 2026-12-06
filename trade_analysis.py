
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. LOAD BACKTEST RESULTS
# ==========================================

df = pd.read_csv("stage5_risk_results.csv")

initial_capital = 100000

# ==========================================
# 2. TRADE ANALYSIS
# ==========================================

buy_trades = df[df["Trade"] == "BUY"]
sell_trades = df[df["Trade"] == "SELL"]

total_trades = len(buy_trades) + len(sell_trades)

print("\n================================")
print(" TRADE ANALYSIS REPORT")
print("================================")

print("Total Trades:", total_trades)
print("Buy Trades:", len(buy_trades))
print("Sell Trades:", len(sell_trades))

# ==========================================
# 3. DAILY PROFIT AND LOSS ANALYSIS
# ==========================================

df["Daily_PnL"] = df["Equity"].diff()

profitable_days = (df["Daily_PnL"] > 0).sum()
losing_days = (df["Daily_PnL"] < 0).sum()

print("\nProfitable Days:", profitable_days)
print("Losing Days:", losing_days)

print(
    "Average Daily P&L:",
    round(df["Daily_PnL"].mean(), 2)
)

# ==========================================
# 4. TRANSACTION COST ESTIMATION
# ==========================================

brokerage_rate = 0.0003
slippage_rate = 0.0002

traded_rows = df[df["Trade"].isin(["BUY", "SELL"])]

# Approximate cost using quoted execution prices
estimated_brokerage = (
    (traded_rows["Bid_Price"] + traded_rows["Ask_Price"]) / 2
).sum() * brokerage_rate

estimated_slippage = (
    (traded_rows["Bid_Price"] + traded_rows["Ask_Price"]) / 2
).sum() * slippage_rate

print("\nEstimated Brokerage:", round(estimated_brokerage, 2))
print("Estimated Slippage:", round(estimated_slippage, 2))

# ==========================================
# 5. INVENTORY ANALYSIS
# ==========================================

print(
    "\nAverage Absolute Inventory:",
    round(df["Inventory"].abs().mean(), 2)
)

print(
    "Maximum Absolute Inventory:",
    df["Inventory"].abs().max()
)

# ==========================================
# 6. SAVE ANALYSIS
# ==========================================

summary = pd.DataFrame([{
    "Total Trades": total_trades,
    "Buy Trades": len(buy_trades),
    "Sell Trades": len(sell_trades),
    "Profitable Days": profitable_days,
    "Losing Days": losing_days,
    "Average Daily PnL": df["Daily_PnL"].mean(),
    "Estimated Brokerage": estimated_brokerage,
    "Estimated Slippage": estimated_slippage,
    "Average Absolute Inventory": df["Inventory"].abs().mean(),
    "Maximum Absolute Inventory": df["Inventory"].abs().max()
}])

summary.to_csv("trade_analysis_results.csv", index=False)

# ==========================================
# 7. VISUALIZATION
# ==========================================

fig, axes = plt.subplots(2, 2, figsize=(12, 9))

axes[0, 0].bar(
    ["BUY", "SELL"],
    [len(buy_trades), len(sell_trades)]
)
axes[0, 0].set_title("Buy vs Sell Trades")

axes[0, 1].plot(df["Daily_PnL"].fillna(0))
axes[0, 1].set_title("Daily P&L")
axes[0, 1].grid()

axes[1, 0].plot(df["Inventory"])
axes[1, 0].set_title("Inventory Behaviour")
axes[1, 0].grid()

axes[1, 1].plot(df["Equity"])
axes[1, 1].set_title("Portfolio Equity")
axes[1, 1].grid()

plt.tight_layout()
plt.savefig("trade_analysis_dashboard.png")
plt.show()

print("\nTrade analysis completed successfully!")
print("Results saved to trade_analysis_results.csv")
