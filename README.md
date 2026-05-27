# Algorithmic Trading Strategy using Backtrader

## Overview

This project implements a quantitative trading strategy using Python, Backtrader, and Yahoo Finance historical stock data.

The goal of the project was to:
- build a working trading strategy,
- perform historical backtesting,
- evaluate performance metrics,
- conduct walk-forward analysis,
- and test robustness across multiple parameter combinations.

The strategy is based on a Simple Moving Average (SMA) crossover system with stop-loss risk management.

---

## Features

- Historical data collection using Yahoo Finance
- SMA crossover trading strategy
- Stop-loss implementation for risk management
- Backtesting using Backtrader
- Walk-forward analysis
- Robustness testing using multiple SMA parameter combinations
- Performance evaluation metrics

---

## Technologies Used

- Python
- Backtrader
- yFinance
- Pandas

---

## Project Structure

```text
trading_strategy/
│
├── strategy.py
├── backtest.py
├── walk_forward.py
├── robustness.py
├── requirements.txt
└── README.md
```

---

## Strategy Logic

The trading strategy uses:
- Fast SMA
- Slow SMA
- Stop-loss mechanism

### Buy Condition

A buy signal is generated when:
- Fast SMA crosses above Slow SMA.

### Sell Condition

A sell signal is generated when:
- Fast SMA crosses below Slow SMA,
OR
- price falls below the stop-loss threshold.

---

## Installation

### Clone the Repository

```bash
git clone <repository-link>
cd trading_strategy
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Requirements

The project uses the following libraries:

```text
backtrader
pandas
yfinance
matplotlib
```

---

## Running the Project

### Run Backtest

```bash
python backtest.py
```

### Run Walk-Forward Analysis

```bash
python walk_forward.py
```

### Run Robustness Testing

```bash
python robustness.py
```

---

## Backtesting Results

### Portfolio Performance

| Metric | Value |
|---|---|
| Initial Capital | 100000 |
| Final Portfolio Value | 166368.43 |
| Total Return | 50.90% |
| Maximum Drawdown | 9.85% |

---

## Walk-Forward Analysis Results

### Output Summary

| Metric | Result |
|---|---|
| Average Test Return | 9.12% |
| Best Test Return | 27.37% |
| Worst Test Return | 0.00% |

### Interpretation

The walk-forward analysis shows that the strategy performs well in certain market conditions while remaining inactive during others. This indicates that the strategy is trend-sensitive and works better during strong directional market movements.

---

## Robustness Testing Results

### Parameter Testing

Different combinations of fast and slow moving averages were tested.

### Best Performing Parameters

| Parameter | Value |
|---|---|
| Fast SMA | 10 |
| Slow SMA | 50 |
| Return | 167.29% |

### Robustness Score

| Metric | Score |
|---|---|
| Robustness Score | 77.36 |

### Interpretation

The robustness analysis demonstrates that the strategy remains profitable across multiple parameter combinations, although performance varies depending on market conditions and moving average settings.

---

## Risk Management

The strategy includes a stop-loss mechanism to reduce downside risk.

Current stop-loss setting:

```text
5%
```

This helps limit losses during sudden market reversals.

---

## Future Improvements

Possible future enhancements include:
- Adding RSI confirmation signals
- Implementing Sharpe Ratio analysis
- Testing multiple stocks
- Portfolio diversification
- Hyperparameter optimization
- Machine learning-based signals
- Transaction cost modeling
- Live trading integration

---

## Learning Outcomes

Through this project, the following concepts were explored:
- Quantitative trading strategies
- Backtesting frameworks
- Financial data analysis
- Risk management
- Strategy robustness evaluation
- Walk-forward validation
- Python-based financial engineering

---

## Conclusion

This project demonstrates the complete workflow of developing and evaluating a quantitative trading strategy using Python.

The implementation covers:
- strategy development,
- backtesting,
- validation,
- and robustness testing.

The results show that the SMA crossover strategy can generate positive returns under certain market conditions while highlighting the importance of proper validation and parameter testing.

---

## Author

Riya Kumari

B.Tech in Electronics & Electrical Engineering  
KIIT University