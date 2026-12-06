
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. LOAD STAGE 5 RESULTS
# ==========================================

df = pd.read_csv(
    "stage5_risk_results.csv",
    parse_dates=["Date"]
)

df = df.dropna(subset=["Equity"])
df = df.sort_values("Date").reset_index(drop=True)

initial_capital = 100000

# Include initial capital before the first
# backtesting day to calculate the first return
equity = pd.Series(
    [initial_capital] + df["Equity"].tolist()
)

# Daily percentage returns
daily_returns = equity.pct_change().dropna()

# ==========================================
# 2. BASIC PERFORMANCE METRICS
# ==========================================

final_equity = equity.iloc[-1]

total_return = (
    (final_equity / initial_capital) - 1
) * 100

trading_days = len(daily_returns)

# Annualized return
annualized_return = (
    (final_equity / initial_capital)
    ** (252 / trading_days) - 1
) * 100

# Annualized volatility
annualized_volatility = (
    daily_returns.std(ddof=1) * np.sqrt(252) * 100
)

# ==========================================
# 3. SHARPE RATIO
# ==========================================

risk_free_rate = 0

sharpe_ratio = (
    (daily_returns.mean() - risk_free_rate / 252)
    / daily_returns.std(ddof=1)
) * np.sqrt(252)

# ==========================================
# 4. SORTINO RATIO
# ==========================================

downside_returns = np.minimum(
    daily_returns.to_numpy(),
    0
)

downside_deviation = np.sqrt(
    np.mean(downside_returns ** 2)
)

if downside_deviation > 0:

    sortino_ratio = (
        daily_returns.mean() - risk_free_rate / 252
    ) / downside_deviation * np.sqrt(252)

else:
    sortino_ratio = np.nan

# ==========================================
# 5. MAXIMUM DRAWDOWN
# ==========================================

running_peak = equity.cummax()

drawdown = (
    (equity - running_peak) / running_peak
) * 100

maximum_drawdown = drawdown.min()

# ==========================================
# 6. WIN RATE AND PROFIT FACTOR
# ==========================================

daily_pnl = equity.diff().dropna()

profitable_days = (daily_pnl > 0).sum()
losing_days = (daily_pnl < 0).sum()

win_rate = (
    profitable_days / trading_days
) * 100

gross_profit = daily_pnl[daily_pnl > 0].sum()

gross_loss = abs(
    daily_pnl[daily_pnl < 0].sum()
)

if gross_loss > 0:
    profit_factor = gross_profit / gross_loss
else:
    profit_factor = np.nan

# ==========================================
# 7. PRINT PERFORMANCE REPORT
# ==========================================

print("\n================================")
print(" QUANTITATIVE PERFORMANCE REPORT")
print("================================")

print("Trading Days:", trading_days)

print("Initial Capital: ₹", round(initial_capital, 2))

print("Final Equity: ₹", round(final_equity, 2))

print("Total Return:", round(total_return, 2), "%")

print(
    "Annualized Return:",
    round(annualized_return, 2), "%"
)

print(
    "Annualized Volatility:",
    round(annualized_volatility, 2), "%"
)

print("Sharpe Ratio:", round(sharpe_ratio, 3))

print("Sortino Ratio:", round(sortino_ratio, 3))

print(
    "Maximum Drawdown:",
    round(maximum_drawdown, 2), "%"
)

print("Profitable Days:", profitable_days)

print("Losing Days:", losing_days)

print("Win Rate:", round(win_rate, 2), "%")

print("Profit Factor:", round(profit_factor, 3))

# ==========================================
# 8. SAVE METRICS
# ==========================================

metrics = pd.DataFrame({
    "Metric": [
        "Total Return (%)",
        "Annualized Return (%)",
        "Annualized Volatility (%)",
        "Sharpe Ratio",
        "Sortino Ratio",
        "Maximum Drawdown (%)",
        "Win Rate (%)",
        "Profit Factor"
    ],
    "Value": [
        total_return,
        annualized_return,
        annualized_volatility,
        sharpe_ratio,
        sortino_ratio,
        maximum_drawdown,
        win_rate,
        profit_factor
    ]
})

metrics.to_csv(
    "performance_metrics.csv",
    index=False
)

# ==========================================
# 9. PERFORMANCE DASHBOARD
# ==========================================

dates = pd.to_datetime(df["Date"])

fig, axes = plt.subplots(
    2, 2,
    figsize=(14, 10)
)

# Chart 1: Equity Curve
axes[0, 0].plot(
    dates,
    df["Equity"]
)

axes[0, 0].set_title("Portfolio Equity Curve")
axes[0, 0].set_ylabel("Equity (₹)")
axes[0, 0].grid()

# Chart 2: Drawdown
axes[0, 1].plot(
    dates,
    drawdown.iloc[1:].to_numpy()
)

axes[0, 1].set_title("Portfolio Drawdown")
axes[0, 1].set_ylabel("Drawdown (%)")
axes[0, 1].grid()

# Chart 3: Daily Returns
axes[1, 0].plot(
    dates,
    daily_returns.to_numpy()
)

axes[1, 0].set_title("Daily Portfolio Returns")
axes[1, 0].set_ylabel("Daily Return")
axes[1, 0].grid()

# Chart 4: Return Distribution
axes[1, 1].hist(
    daily_returns,
    bins=25,
    edgecolor="black"
)

axes[1, 1].set_title("Daily Return Distribution")
axes[1, 1].set_xlabel("Daily Return")
axes[1, 1].set_ylabel("Frequency")
axes[1, 1].grid()

plt.tight_layout()

plt.savefig(
    "performance_dashboard.png",
    dpi=150
)

plt.show()

print("\nPerformance dashboard saved successfully.")
print("Metrics saved to performance_metrics.csv")
