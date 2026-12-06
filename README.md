
# Market Making and Backtesting Simulator

## Project Overview
A Python-based market-making simulator designed to study bid-ask spreads, inventory management, transaction costs, risk management, and quantitative trading performance using historical stock market data.

The project uses historical Reliance Industries (RELIANCE.NS) daily price data to simulate market-making strategies and evaluate their performance.

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- yfinance

## Project Features

### 1. Basic Market Making
- Simulates market prices.
- Generates bid and ask quotes.
- Models random buy and sell orders.
- Tracks inventory and cash.

### 2. Dynamic Market Making
- Adjusts spreads based on market volatility.
- Uses inventory-aware pricing.
- Implements inventory limits.

### 3. Historical Market Analysis
- Downloads historical stock data.
- Calculates daily returns.
- Computes rolling volatility.
- Generates market analysis charts.

### 4. Historical Backtesting
- Tests the market-making strategy on historical data.
- Tracks cash, inventory, and portfolio equity.
- Calculates daily profit and loss.

### 5. Transaction Costs and Risk Management
- Models brokerage and slippage.
- Implements inventory constraints.
- Includes daily loss and maximum drawdown limits.

### 6. Quantitative Performance Analysis
Calculates:
- Total Return
- Annualized Return
- Annualized Volatility
- Sharpe Ratio
- Sortino Ratio
- Maximum Drawdown
- Win Rate
- Profit Factor

### 7. Strategy Optimization
Tests multiple combinations of:
- Base spread
- Volatility factor
- Inventory skew
- Maximum inventory

Ranks the strategies using performance metrics.

### 8. Out-of-Sample Testing
Splits historical data into training and testing periods to evaluate the selected strategy on unseen observations.

### 9. Performance Dashboard
Visualizes training and testing equity curves, drawdowns, and returns.

### 10. Trade and Cost Analysis
Analyzes:
- Total buy and sell trades
- Profitable and losing days
- Estimated brokerage
- Estimated slippage
- Average and maximum inventory

## Example Results

### Out-of-Sample Backtesting
- Training observations: 158 days
- Testing observations: 70 days
- Testing return: 0.111%
- Testing Sharpe ratio: 0.4642
- Testing maximum drawdown: 0.4475%
- Total trades: 52

### Historical Backtesting
- Trading days: 226
- Total trades: 167
- Final equity: ₹98,603.75
- Total return: -1.40%
- Sharpe ratio: -2.152

Note: Results are from different simulation runs and should not be directly compared.

## Project Structure

```text
Market_Making_Simulator/
│
├── market_making.py
├── market_making_stage2.py
├── historical_backtest.py
├── strategy_optimization.py
├── out_of_sample_backtest.py
├── performance_comparison.py
├── performance_metrics.py
├── trade_analysis.py
│
├── historical_data.csv
├── market_analysis.csv
├── stage5_risk_results.csv
├── optimization_results.csv
├── out_of_sample_results.csv
├── trade_analysis_results.csv
│
└── README.md
```

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.
4. Install the required libraries:

```bash
pip install numpy pandas matplotlib yfinance
```

5. Run the scripts in the appropriate order, beginning with:

```bash
python market_making.py
```

Then run the historical analysis, backtesting, optimization, and reporting scripts.

## Limitations and Future Improvements

- Uses daily historical data rather than tick-level order-book data.
- Uses simplified execution assumptions based on daily closing prices.
- Does not reproduce a real exchange matching engine.
- Strategy performance requires testing across more stocks and market conditions.
- Future work could include order-book simulation, realistic execution models, and multi-asset backtesting.

## Disclaimer
This is an educational quantitative finance project. Its simulated results do not represent actual trading performance or guarantee future returns.
