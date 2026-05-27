import backtrader as bt
import yfinance as yf
import pandas as pd

from strategy import SMA_Strategy


def run_backtest(data):

    cerebro = bt.Cerebro()

    datafeed = bt.feeds.PandasData(dataname=data)

    cerebro.adddata(datafeed)

    cerebro.addstrategy(SMA_Strategy)

    cerebro.broker.setcash(100000)

    cerebro.broker.setcommission(commission=0.001)

    results = cerebro.run()

    final_value = cerebro.broker.getvalue()

    return_percent = ((final_value - 100000) / 100000) * 100

    return return_percent


# Download data
data = yf.download(
    "AAPL",
    start="2019-01-01",
    end="2025-01-01"
)

# Fix column names
if hasattr(data.columns, 'levels'):
    data.columns = data.columns.get_level_values(0)


# Walk-forward windows
windows = [
    ("2019-01-01", "2020-12-31", "2021-01-01", "2021-06-30"),
    ("2020-01-01", "2021-12-31", "2022-01-01", "2022-06-30"),
    ("2021-01-01", "2022-12-31", "2023-01-01", "2023-06-30"),
]

test_returns = []

for train_start, train_end, test_start, test_end in windows:

    train_data = data.loc[train_start:train_end]

    test_data = data.loc[test_start:test_end]

    train_return = run_backtest(train_data)

    test_return = run_backtest(test_data)

    print("\n==============================")

    print(f"Train Period: {train_start} to {train_end}")

    print(f"Test Period : {test_start} to {test_end}")

    print(f"Train Return: {train_return:.2f}%")

    print(f"Test Return : {test_return:.2f}%")

    test_returns.append(test_return)

print("\n==============================")

print(
    f"Average Test Return: "
    f"{sum(test_returns)/len(test_returns):.2f}%"
)

print(
    f"Best Test Return: "
    f"{max(test_returns):.2f}%"
)

print(
    f"Worst Test Return: "
    f"{min(test_returns):.2f}%"
)

