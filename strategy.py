import backtrader as bt


class SMA_Strategy(bt.Strategy):

    params = (
        ("fast_ma", 10),
        ("slow_ma", 30),
        ("stop_loss", 0.05),
    )

    def __init__(self):

        self.fast_ma = bt.indicators.SimpleMovingAverage(
            self.data.close,
            period=self.params.fast_ma
        )

        self.slow_ma = bt.indicators.SimpleMovingAverage(
            self.data.close,
            period=self.params.slow_ma
        )

        self.crossover = bt.indicators.CrossOver(
            self.fast_ma,
            self.slow_ma
        )

        self.buy_price = None

    def next(self):

        if not self.position:

            if self.crossover > 0:

                size = int(self.broker.getcash() / self.data.close[0])

                self.buy(size=size)

                self.buy_price = self.data.close[0]

        else:

            stop_loss_price = self.buy_price * (1 - self.params.stop_loss)

            if self.crossover < 0 or self.data.close[0] < stop_loss_price:

                self.sell(size=self.position.size)