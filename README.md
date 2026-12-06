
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
- Simulates buy and sell orders.
- Tracks cash, inventory, and profit and loss.

### 2. Dynamic Market Making
- Adjusts spreads based on market volatility.
- Uses inventory-based price adjustments.
- Applies inventory limits.

### 3. Historical Market Data Analysis
- Downloads historical stock data using yfinance.
- Calculates daily returns.
- Estimates rolling market volatility.
- Generates data analysis charts.

### 4. Historical Backtesting
- Tests the market-making strategy using historical prices.
- Tracks portfolio equity and daily P&L.
- Simulates order execution using simplified assumptions.

### 5. Transaction Costs and Risk Management
- Estimates brokerage and slippage.
- Implements daily loss limits.
- Monitors portfolio drawdown.
- Applies inventory constraints.

### 6. Quantitative Performance Analysis
- Calculates total and annualized returns.
- Calculates volatility and Sharpe ratio.
- Calculates Sortino ratio.
- Measures maximum drawdown and win rate.
- Estimates profit factor.

### 7. Strategy Optimization
- Tests multiple combinations of strategy parameters.
- Compares strategy performance using Sharpe ratio.
- Identifies the best-performing parameter combination within the tested dataset.

### 8. Out-of-Sample Backtesting
- Splits historical data into training and testing periods.
- Selects strategy parameters using training data.
- Evaluates the selected strategy on unseen testing data.

### 9. Performance Comparison
- Compares training and testing equity curves.
- Visualizes drawdown.
- Compares strategy returns.

### 10. Trade and Cost Analysis
- Analyzes buy and sell trades.
- Estimates brokerage and slippage.
- Tracks inventory exposure.
- Generates a trade analysis dashboard.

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
- Initial capital: ₹100,000
- Final equity: ₹98,603.75
- Total return: -1.40%
- Sharpe ratio: -2.152
- Maximum drawdown: 1.75%

**Note:** These results come from different simulation runs and should not be directly compared. The out-of-sample test covers only 70 trading days, so the results are not sufficient to establish long-term strategy performance.

## Visual Results

### Performance Dashboard
![Performance Dashboard](performance_dashboard.png)

### Trade Analysis Dashboard
![Trade Analysis Dashboard](trade_analysis_dashboard.png)

### Training Equity Curve
![Training Equity](training_equity.png)

## Project Structure

```text

Market_Making_Simulator/
│
├── market_making.py
├── market_making_stage2.py
├── historical_backtest.py
├── historical_backtest_stage4.py
├── historical_backtest_stage5.py
├── strategy_optimization.py
├── out_of_sample_backtest.py
├── performance_comparison.py
├── performance_metrics.py
├── performance_metrics_stage6.py
├── trade_analysis.py
│
├── historical_data.csv
├── market_analysis.csv
├── market_results.csv
├── advanced_market_results.csv
├── backtest_results.csv
├── stage5_risk_results.csv
├── optimization_results.csv
├── out_of_sample_results.csv
├── performance_metrics.csv
├── trade_analysis_results.csv
│
├── performance_dashboard.png
├── trade_analysis_dashboard.png
├── training_equity.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/thejavathsravani123-del/Market-Making-Simulator.git
```

### 2. Open the project folder

```bash
cd Market-Making-Simulator
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5. Install the required libraries

```bash
pip install -r requirements.txt
```

### 6. Run the scripts

Start with the basic simulator:

```bash
python market_making.py
```

Then run the other scripts as needed:

```bash
python market_making_stage2.py
python historical_backtest.py
python performance_metrics.py
python strategy_optimization.py
python out_of_sample_backtest.py
python performance_comparison.py
python trade_analysis.py
```

The historical backtesting and analysis scripts use the included CSV data files. Run the historical backtest before running scripts that depend on its output.

## Limitations and Future Improvements

- Uses daily historical data rather than tick-level order-book data.
- Uses simplified execution assumptions based on daily closing prices.
- Does not reproduce a real exchange matching engine.
- Strategy performance requires testing across more stocks and market conditions.
- Future improvements could include order-book simulation, more realistic execution models, and multi-asset backtesting.

## Disclaimer

This is an educational quantitative finance project. Its simulated results do not represent actual trading performance or guarantee future returns.
