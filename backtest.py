import backtrader as bt
import yfinance as yf

from strategy import SMA_Strategy


# Download stock data
data = yf.download(
    "AAPL",
    start="2019-01-01",
    end="2025-01-01"
)

# Fix MultiIndex issue
data.columns = data.columns.droplevel(1)

data = data.dropna()

# Fix column names
if hasattr(data.columns, 'levels'):
    data.columns = data.columns.get_level_values(0)

# Create Backtrader data feed
datafeed = bt.feeds.PandasData(dataname=data)

# Initialize Cerebro engine
cerebro = bt.Cerebro()

# Add strategy
cerebro.addstrategy(SMA_Strategy)

# Add data
cerebro.adddata(datafeed)

# Set starting cash
cerebro.broker.setcash(100000)

# Set commission
cerebro.broker.setcommission(commission=0.001)

# Print starting balance
print(f"Starting Portfolio Value: {cerebro.broker.getvalue():.2f}")

# Add analyzers
cerebro.addanalyzer(
    bt.analyzers.DrawDown,
    _name="drawdown"
)

cerebro.addanalyzer(
    bt.analyzers.Returns,
    _name="returns"
)

# Run strategy
results = cerebro.run()

strategy = results[0]

# Print final balance
print(f"Final Portfolio Value: {cerebro.broker.getvalue():.2f}")

# Get analyzer results
drawdown = strategy.analyzers.drawdown.get_analysis()
returns = strategy.analyzers.returns.get_analysis()

# Print metrics
print(f"Total Return: {returns['rtot'] * 100:.2f}%")
print(f"Max Drawdown: {drawdown.max.drawdown:.2f}%")

# Plot chart
#cerebro.plot()