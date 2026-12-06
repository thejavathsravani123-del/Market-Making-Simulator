import pandas as pd
import numpy as np
from itertools import product

# Load historical data
data = pd.read_csv("market_analysis.csv")

prices = data["Price"].values
volatility = data["Volatility"].fillna(0).values

# Split data: 70% training, 30% testing
split = int(len(prices) * 0.70)

train_prices = prices[:split]
train_volatility = volatility[:split]

test_prices = prices[split - 1:]
test_volatility = volatility[split - 1:]

initial_capital = 100000

# Parameter combinations
base_spreads = [0.001, 0.002, 0.003]
volatility_factors = [0.5, 1.0, 1.5]
inventory_skews = [0.01, 0.02, 0.03]
max_inventories = [5, 10, 15]


# Backtesting function
def run_backtest(prices, volatility, parameters):

    base_spread, vol_factor, inv_skew, max_inv = parameters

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

        bid_price -= inv_skew * inventory
        ask_price -= inv_skew * inventory

        if market_price < bid_price and inventory < max_inv:

            execution_price = market_price * (1 + 0.0002)

            cash -= execution_price
            inventory += 1
            trades += 1

        elif market_price > ask_price and inventory > -max_inv:

            execution_price = market_price * (1 - 0.0002)

            cash += execution_price
            inventory -= 1
            trades += 1

        equity = cash + inventory * market_price
        equity_curve.append(equity)

    equity_curve = np.array(equity_curve)

    daily_returns = np.diff(equity_curve) / equity_curve[:-1]

    if len(daily_returns) > 1 and np.std(daily_returns) > 0:
        sharpe = (
            np.mean(daily_returns) / np.std(daily_returns)
        ) * np.sqrt(252)
    else:
        sharpe = 0

    final_equity = equity_curve[-1]

    total_return = (
        (final_equity - initial_capital) / initial_capital
    ) * 100

    running_max = np.maximum.accumulate(equity_curve)

    drawdown = (
        (equity_curve - running_max) / running_max
    )

    max_drawdown = abs(np.min(drawdown)) * 100

    return {
        "Final Equity": final_equity,
        "Total Return (%)": total_return,
        "Sharpe Ratio": sharpe,
        "Max Drawdown (%)": max_drawdown,
        "Total Trades": trades
    }


# STEP 1: Find best parameters using training data
training_results = []

for parameters in product(
    base_spreads,
    volatility_factors,
    inventory_skews,
    max_inventories
):

    result = run_backtest(
        train_prices,
        train_volatility,
        parameters
    )

    training_results.append({
        "Parameters": parameters,
        "Sharpe Ratio": result["Sharpe Ratio"]
    })

best_strategy = max(
    training_results,
    key=lambda x: x["Sharpe Ratio"]
)

best_parameters = best_strategy["Parameters"]


# STEP 2: Test selected parameters on unseen data
test_result = run_backtest(
    test_prices,
    test_volatility,
    best_parameters
)


# Display results
print("\n====================================")
print(" OUT-OF-SAMPLE BACKTEST RESULTS")
print("====================================")

print("\nTraining data days:", len(train_prices))
print("Testing data days:", len(test_prices))

print("\nBest Parameters Selected:")
print("Base Spread:", best_parameters[0])
print("Volatility Factor:", best_parameters[1])
print("Inventory Skew:", best_parameters[2])
print("Maximum Inventory:", best_parameters[3])

print("\nTesting Performance:")
for metric, value in test_result.items():
    print(f"{metric}: {value:.4f}")

print("\nOut-of-sample testing completed!")

# Save report
report = pd.DataFrame([{
    "Base Spread": best_parameters[0],
    "Volatility Factor": best_parameters[1],
    "Inventory Skew": best_parameters[2],
    "Max Inventory": best_parameters[3],
    **test_result
}])

report.to_csv("out_of_sample_results.csv", index=False)

print("\nResults saved to out_of_sample_results.csv")