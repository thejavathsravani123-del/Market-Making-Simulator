import pandas as pd
import numpy as np
from itertools import product

# Load historical market data
data = pd.read_csv("market_analysis.csv")

prices = data["Price"].values
volatility = data["Volatility"].fillna(0).values

# Initial capital
initial_capital = 100000

# Parameters to test
base_spreads = [0.001, 0.002, 0.003]
volatility_factors = [0.5, 1.0, 1.5]
inventory_skews = [0.01, 0.02, 0.03]
max_inventories = [5, 10, 15]

results = []

# Test every parameter combination
for base_spread, vol_factor, inv_skew, max_inv in product(
    base_spreads,
    volatility_factors,
    inventory_skews,
    max_inventories
):

    cash = initial_capital
    inventory = 0
    equity_curve = [initial_capital]
    trades = 0

    for i in range(1, len(prices)):

        market_price = prices[i]
        previous_price = prices[i - 1]
        current_volatility = volatility[i - 1]

        fair_price = previous_price

        dynamic_spread = (
            base_spread + vol_factor * current_volatility
        )

        bid_price = fair_price * (1 - dynamic_spread / 2)
        ask_price = fair_price * (1 + dynamic_spread / 2)

        # Inventory-aware quote adjustment
        bid_price -= inv_skew * inventory
        ask_price -= inv_skew * inventory

        # Simplified execution model
        if market_price < bid_price and inventory < max_inv:
            quantity = 1
            execution_price = market_price * (1 + 0.0002)
            cash -= execution_price * quantity
            inventory += quantity
            trades += 1

        elif market_price > ask_price and inventory > -max_inv:
            quantity = 1
            execution_price = market_price * (1 - 0.0002)
            cash += execution_price * quantity
            inventory -= quantity
            trades += 1

        equity = cash + inventory * market_price
        equity_curve.append(equity)

    equity_curve = np.array(equity_curve)

    final_equity = equity_curve[-1]
    total_return = (
        (final_equity - initial_capital) / initial_capital
    ) * 100

    daily_returns = np.diff(equity_curve) / equity_curve[:-1]

    if len(daily_returns) > 1 and np.std(daily_returns) != 0:
        sharpe_ratio = (
            np.mean(daily_returns) /
            np.std(daily_returns)
        ) * np.sqrt(252)
    else:
        sharpe_ratio = 0

    running_max = np.maximum.accumulate(equity_curve)
    drawdowns = (equity_curve - running_max) / running_max
    max_drawdown = abs(np.min(drawdowns)) * 100

    results.append({
        "Base Spread": base_spread,
        "Volatility Factor": vol_factor,
        "Inventory Skew": inv_skew,
        "Max Inventory": max_inv,
        "Final Equity": final_equity,
        "Total Return (%)": total_return,
        "Sharpe Ratio": sharpe_ratio,
        "Max Drawdown (%)": max_drawdown,
        "Total Trades": trades
    })

# Create results table
results_df = pd.DataFrame(results)

# Rank strategies by Sharpe Ratio
results_df = results_df.sort_values(
    by="Sharpe Ratio",
    ascending=False
)

results_df.to_csv("optimization_results.csv", index=False)

print("\n===================================")
print(" STRATEGY OPTIMIZATION RESULTS")
print("===================================")

print("\nTop 10 Strategies:\n")
print(results_df.head(10).to_string(index=False))

print("\nBest Strategy:")
print(results_df.iloc[0].to_string())

print("\nOptimization completed successfully!")