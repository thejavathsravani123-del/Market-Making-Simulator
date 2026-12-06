import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


class AdvancedMarketMaker:

    def __init__(self, initial_price=100, steps=1000):

        self.initial_price = initial_price
        self.steps = steps

        # Strategy parameters
        self.base_spread = 0.20
        self.volatility_factor = 2.0
        self.inventory_factor = 0.05
        self.max_inventory = 10

        # Trading variables
        self.inventory = 0
        self.cash = 0

        self.data = []

    # Generate market prices
    def simulate_market(self):

        prices = [self.initial_price]

        for i in range(self.steps):

            change = np.random.normal(0, 0.2)

            new_price = prices[-1] + change

            prices.append(new_price)

        return prices

    # Run advanced strategy
    def run_strategy(self):

        np.random.seed(42)

        prices = self.simulate_market()

        self.inventory = 0
        self.cash = 0
        self.data = []

        for i in range(self.steps):

            market_price = prices[i]

            # Calculate market volatility using recent returns
            start = max(0, i - 19)

            recent_prices = prices[start:i + 1]

            returns = np.diff(recent_prices)

            if len(returns) > 1:
                volatility = np.std(returns)
            else:
                volatility = 0.0

            # Dynamic spread
            spread = (
                self.base_spread
                + self.volatility_factor * volatility
            )

            # Inventory-adjusted fair price
            fair_price = (
                market_price
                - self.inventory_factor * self.inventory
            )

            # Calculate bid and ask
            bid_price = fair_price - spread / 2

            ask_price = fair_price + spread / 2

            # Simulate market orders
            buy_fill = np.random.random() < 0.30

            sell_fill = np.random.random() < 0.30

            # Execute buying
            if buy_fill and self.inventory < self.max_inventory:

                self.inventory += 1

                self.cash -= bid_price

            # Execute selling
            if sell_fill and self.inventory > -self.max_inventory:

                self.inventory -= 1

                self.cash += ask_price

            # Calculate P&L
            pnl = self.cash + self.inventory * market_price

            self.data.append({

                "Step": i,
                "Market Price": market_price,
                "Volatility": volatility,
                "Spread": spread,
                "Fair Price": fair_price,
                "Bid Price": bid_price,
                "Ask Price": ask_price,
                "Inventory": self.inventory,
                "Cash": self.cash,
                "PnL": pnl

            })

        return pd.DataFrame(self.data)

    # Display results
    def display_results(self, df):

        print("\n===== ADVANCED MARKET MAKING RESULTS =====")

        print("Initial Price:", self.initial_price)

        print("Final Market Price:",
              round(df["Market Price"].iloc[-1], 2))

        print("Final Spread:",
              round(df["Spread"].iloc[-1], 4))

        print("Final Inventory:", self.inventory)

        print("Final Cash:", round(self.cash, 2))

        print("Final P&L:",
              round(df["PnL"].iloc[-1], 2))

        print("\nFirst 10 Records:")

        print(df.head(10).round(3).to_string(index=False))

    # Generate graphs
    def plot_results(self, df):

        # Graph 1: Market price and quotes
        plt.figure(figsize=(12, 5))

        plt.plot(df["Step"], df["Market Price"],
                 label="Market Price")

        plt.plot(df["Step"], df["Bid Price"],
                 label="Bid Price")

        plt.plot(df["Step"], df["Ask Price"],
                 label="Ask Price")

        plt.title("Dynamic Market Making Strategy")

        plt.xlabel("Time Steps")
        plt.ylabel("Price")

        plt.legend()
        plt.grid()

        # Graph 2: Dynamic spread
        plt.figure(figsize=(12, 5))

        plt.plot(df["Step"], df["Spread"],
                 label="Dynamic Spread")

        plt.title("Spread Changes with Volatility")

        plt.xlabel("Time Steps")
        plt.ylabel("Spread")

        plt.legend()
        plt.grid()

        # Graph 3: Profit and Loss
        plt.figure(figsize=(12, 5))

        plt.plot(df["Step"], df["PnL"],
                 label="Profit and Loss")

        plt.title("Advanced Strategy P&L")

        plt.xlabel("Time Steps")
        plt.ylabel("P&L")

        plt.legend()
        plt.grid()
        
        # Graph 4: Inventory
        plt.figure(figsize=(12, 5))

        plt.plot(df["Step"], df["Inventory"],
                 label="Inventory")

        plt.title("Inventory Management")

        plt.xlabel("Time Steps")
        plt.ylabel("Inventory")

        plt.legend()
        plt.grid()
        #Show all four graphs
        plt.show()

# Main program
if __name__ == "__main__":

    simulator = AdvancedMarketMaker(
        initial_price=100,
        steps=1000
    )

    results = simulator.run_strategy()

    simulator.display_results(results) 

    results.to_csv("advanced_market_results.csv", index=False)

    simulator.plot_results(results)