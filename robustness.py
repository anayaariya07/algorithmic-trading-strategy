import backtrader as bt
import yfinance as yf

from strategy import SMA_Strategy


# Download data
data = yf.download(
    "AAPL",
    start="2019-01-01",
    end="2025-01-01"
)

# Fix columns
if hasattr(data.columns, 'levels'):
    data.columns = data.columns.get_level_values(0)

data = data.dropna()


# Parameter combinations
fast_ma_values = [5, 10, 15]
slow_ma_values = [20, 30, 50]

results = []


for fast_ma in fast_ma_values:

    for slow_ma in slow_ma_values:

        # Avoid invalid combinations
        if fast_ma >= slow_ma:
            continue

        cerebro = bt.Cerebro()

        datafeed = bt.feeds.PandasData(dataname=data)

        cerebro.adddata(datafeed)

        # Pass parameters
        cerebro.addstrategy(
            SMA_Strategy,
            fast_ma=fast_ma,
            slow_ma=slow_ma
        )

        cerebro.broker.setcash(100000)

        cerebro.run()

        final_value = cerebro.broker.getvalue()

        total_return = (
            (final_value - 100000) / 100000
        ) * 100

        results.append(
            (fast_ma, slow_ma, total_return)
        )

        print(
            f"Fast MA: {fast_ma}, "
            f"Slow MA: {slow_ma}, "
            f"Return: {total_return:.2f}%"
        )


# Best result
best = max(results, key=lambda x: x[2])

print("\n==========================")
print("BEST PARAMETER SET")
print(f"Fast MA : {best[0]}")
print(f"Slow MA : {best[1]}")
print(f"Return  : {best[2]:.2f}%")
# Strategy metrics

total_return = 21.60
max_drawdown = 11.74
wfa_score = 85
consistency_score = 85


# Return component (0–25)
return_component = min(
    (total_return / 25) * 25,
    25
)

# Drawdown component (0–25)
drawdown_component = max(
    0,
    25 - max_drawdown
)

# WFA component (0–30)
wfa_component = min(
    (wfa_score / 100) * 30,
    30
)

# Consistency component (0–20)
consistency_component = min(
    (consistency_score / 100) * 20,
    20
)

# Final robustness score
robustness_score = (
    return_component +
    drawdown_component +
    wfa_component +
    consistency_component
)

print(f"Robustness Score: {robustness_score:.2f}")