import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. LOAD HISTORICAL DATA
# ==========================================

df = pd.read_csv(
    "market_analysis.csv",
    index_col=0,
    parse_dates=True
)

df = df.dropna()

prices = df["Price"].to_numpy()
volatility = df["Volatility"].to_numpy()

# ==========================================
# 2. INITIAL SETTINGS
# ==========================================

initial_cash = 100000
cash = initial_cash

inventory = 0
max_inventory = 10

base_spread = 0.001
volatility_factor = 0.5
inventory_factor = 0.0005

# Trading costs
brokerage_rate = 0.0003
slippage_rate = 0.0002

# Risk management
daily_loss_limit = 500
max_drawdown_limit = 0.05

previous_equity = initial_cash
peak_equity = initial_cash
trading_stopped = False

results = []

# ==========================================
# 3. BACKTESTING ENGINE
# ==========================================

for i in range(1, len(df)):

    market_price = prices[i - 1]
    next_price = prices[i]

    current_volatility = volatility[i - 1]

    # Calculate spread
    spread = market_price * (
        base_spread +
        volatility_factor * current_volatility
    )

    # Inventory-adjusted fair price
    fair_price = market_price - (
        inventory * market_price * inventory_factor
    )

    bid_price = fair_price - spread / 2
    ask_price = fair_price + spread / 2

    trade = "NONE"
    trading_allowed = not trading_stopped

    # Daily loss and drawdown checks
    daily_pnl = previous_equity - (
        cash + inventory * market_price
    )

    current_equity = cash + inventory * market_price

    peak_equity = max(peak_equity, current_equity)

    drawdown = (
        peak_equity - current_equity
    ) / peak_equity

    # Stop trading if risk limits are breached
    if daily_pnl <= -daily_loss_limit:
        trading_allowed = False

    if drawdown >= max_drawdown_limit:
        trading_stopped = True
        trading_allowed = False

    # ======================================
    # 4. SIMULATE EXECUTION
    # ======================================

    if trading_allowed:

        # Buy at bid with adverse slippage
        if (
            next_price <= bid_price
            and inventory < max_inventory
        ):

            execution_price = (
                bid_price * (1 + slippage_rate)
            )

            fee = execution_price * brokerage_rate

            cash -= execution_price + fee
            inventory += 1

            trade = "BUY"

        # Sell at ask with adverse slippage
        elif (
            next_price >= ask_price
            and inventory > -max_inventory
        ):

            execution_price = (
                ask_price * (1 - slippage_rate)
            )

            fee = execution_price * brokerage_rate

            cash += execution_price - fee
            inventory -= 1

            trade = "SELL"

    # ======================================
    # 5. CALCULATE PERFORMANCE
    # ======================================

    equity = cash + inventory * next_price

    pnl = equity - initial_cash

    peak_equity = max(peak_equity, equity)

    drawdown = (
        peak_equity - equity
    ) / peak_equity

    results.append({

        "Date": df.index[i],
        "Market_Price": next_price,
        "Bid_Price": bid_price,
        "Ask_Price": ask_price,
        "Inventory": inventory,
        "Trade": trade,
        "Cash": cash,
        "Equity": equity,
        "PnL": pnl,
        "Drawdown": drawdown,
        "Trading_Stopped": trading_stopped

    })

    previous_equity = equity

# ==========================================
# 6. SAVE RESULTS
# ==========================================

results_df = pd.DataFrame(results)

results_df.to_csv(
    "stage5_risk_results.csv",
    index=False
)

# ==========================================
# 7. PERFORMANCE REPORT
# ==========================================

total_trades = (
    results_df["Trade"] != "NONE"
).sum()

final_pnl = results_df["PnL"].iloc[-1]

max_drawdown = results_df["Drawdown"].max()

print("\n===== STAGE 5 RISK REPORT =====")

print("Trading Days:", len(results_df))
print("Total Trades:", total_trades)
print("Final Inventory:", inventory)
print("Final Cash:", round(cash, 2))
print("Final Equity:", round(results_df["Equity"].iloc[-1], 2))
print("Final P&L:", round(final_pnl, 2))
print("Maximum Drawdown:", round(max_drawdown * 100, 2), "%")
print("Trading Stopped:", trading_stopped)

# ==========================================
# 8. VISUALIZATION
# ==========================================

fig, axes = plt.subplots(
    4, 1,
    figsize=(13, 16)
)

axes[0].plot(
    results_df["Date"],
    results_df["Equity"]
)
axes[0].set_title("Portfolio Equity")
axes[0].grid()

axes[1].plot(
    results_df["Date"],
    results_df["PnL"]
)
axes[1].set_title("Profit and Loss")
axes[1].grid()

axes[2].plot(
    results_df["Date"],
    results_df["Inventory"]
)
axes[2].set_title("Inventory Management")
axes[2].grid()

axes[3].plot(
    results_df["Date"],
    results_df["Drawdown"] * 100
)
axes[3].set_title("Portfolio Drawdown (%)")
axes[3].grid()

plt.tight_layout()
plt.show()
