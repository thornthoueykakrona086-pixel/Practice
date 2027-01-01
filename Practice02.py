# Build a Trading Backtesting System
class TradingBot:

    def __init__(self, capital):
        self.capital = capital
        self.position = 0
        self.trades = []

    def buy(self, price, quantity):
        cost = price * quantity

        if cost <= self.capital:
            self.capital -= cost
            self.position += quantity
            self.trades.append(("BUY", price, quantity))

    def sell(self, price, quantity):
        if quantity <= self.position:
            self.capital += price * quantity
            self.position -= quantity
            self.trades.append(("SELL", price, quantity))

    def portfolio_value(self, current_price):
        return self.capital + self.position * current_price


bot = TradingBot(10000)
bot.buy(100, 10)
bot.sell(120, 5)

print("Portfolio:", bot.portfolio_value(120))