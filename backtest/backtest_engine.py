import pandas as pd
import matplotlib.pyplot as plt
from strategy.moving_average_crossover import generate_signals
from utils.logger import log_trade

def backtest(data):
    data = generate_signals(data)
    capital = 10000
    position = 0
    trade_log = []

    for i in range(1, len(data)):
        signal = data['signal'].iloc[i]
        price = data['Close'].iloc[i]

        if signal == 1 and position == 0:
            position = capital / price
            capital = 0
            log_trade(trade_log, i, "BUY", price)

        elif signal == -1 and position > 0:
            capital = position * price
            position = 0
            log_trade(trade_log, i, "SELL", price)

    final_value = capital + (position * data['Close'].iloc[-1])
    print(f"Final Portfolio Value: ${final_value:.2f}")
    return trade_log

if __name__ == "__main__":
    df = pd.read_csv("data/sample_data.csv")
    trades = backtest(df)

    df['signal'].plot()
    df['Close'].plot()
    plt.title("Trading Signals vs Price")
    plt.legend(["Signal", "Price"])
    plt.show()
