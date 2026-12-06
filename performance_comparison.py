import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load historical data
data = pd.read_csv("market_analysis.csv")

prices = data["Price"].values
volatility = data["Volatility"].fillna(0).values

# Split data
split = int(len(prices) * 0.70)

train_prices = prices[:split]
train_volatility = volatility[:split]

test_prices = prices[split - 1:]
test_volatility = volatility[split - 1:]

initial_capital = 100000

# Best parameters selected in Stage 8
base_spread = 0.001
vol_factor = 0.5
inv_skew = 0.02
max_inventory = 5


def run_backtest(prices, volatility):

    cash = initial_capital
    inventory = 0
    equity_curve = [initial_capital]

    for i in range(1, len(prices)):

        market_price = prices[i]
        previous_price = prices[i - 1]
        current_volatility = volatility[i - 1]

        dynamic_spread = (
            base_spread + vol_factor * current_volatility
        )

        bid_price = previous_price * (1 - dynamic_spread / 2)
        ask_price = previous_price * (1 + dynamic_spread / 2)

        bid_price -= inv_skew * inventory
        ask_price -= inv_skew * inventory

        if market_price < bid_price and inventory < max_inventory:

            execution_price = market_price * (1 + 0.0002)
            cash -= execution_price
            inventory += 1

        elif market_price > ask_price and inventory > -max_inventory:

            execution_price = market_price * (1 - 0.0002)
            cash += execution_price
            inventory -= 1

        equity = cash + inventory * market_price
        equity_curve.append(equity)

    return np.array(equity_curve)


# Run backtests
train_equity = run_backtest(train_prices, train_volatility)
test_equity = run_backtest(test_prices, test_volatility)

# Calculate returns
train_return = (
    (train_equity[-1] - initial_capital) / initial_capital
) * 100

test_return = (
    (test_equity[-1] - initial_capital) / initial_capital
) * 100

print("\n================================")
print(" PERFORMANCE COMPARISON")
print("================================")

print(f"Training Return: {train_return:.3f}%")
print(f"Testing Return: {test_return:.3f}%")

# Calculate drawdown
def calculate_drawdown(equity):

    running_max = np.maximum.accumulate(equity)
    drawdown = (equity - running_max) / running_max * 100

    return drawdown


train_drawdown = calculate_drawdown(train_equity)
test_drawdown = calculate_drawdown(test_equity)

# Plot 1: Training equity
plt.figure(figsize=(10, 5))
plt.plot(train_equity)
plt.title("Training Period - Equity Curve")
plt.xlabel("Trading Days")
plt.ylabel("Portfolio Value (INR)")
plt.grid()
plt.savefig("training_equity.png")
plt.show()

# Plot 2: Testing equity
plt.figure(figsize=(10, 5))
plt.plot(test_equity)
plt.title("Testing Period - Equity Curve")
plt.xlabel("Trading Days")
plt.ylabel("Portfolio Value (INR)")
plt.grid()
plt.savefig("testing_equity.png")
plt.show()

# Plot 3: Drawdown comparison
plt.figure(figsize=(10, 5))
plt.plot(train_drawdown, label="Training Drawdown")
plt.plot(
    np.arange(len(test_drawdown)) + len(train_drawdown),
    test_drawdown,
    label="Testing Drawdown"
)
plt.title("Drawdown Comparison")
plt.xlabel("Trading Days")
plt.ylabel("Drawdown (%)")
plt.legend()
plt.grid()
plt.savefig("drawdown_comparison.png")
plt.show()

# Plot 4: Return comparison
plt.figure(figsize=(8, 5))
plt.bar(
    ["Training", "Testing"],
    [train_return, test_return]
)
plt.title("Training vs Testing Returns")
plt.ylabel("Return (%)")
plt.grid(axis="y")
plt.savefig("return_comparison.png")
plt.show()

print("\nAll comparison charts saved successfully!")