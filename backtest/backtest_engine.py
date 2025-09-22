# Import necessary libraries
import pandas as pd                      # For data manipulation
import matplotlib.pyplot as plt          # For plotting results
from strategy.moving_average_crossover import generate_signals  # Strategy logic
from utils.logger import log_trade       # Trade logging utility

# Backtesting function to simulate trades on historical data
def backtest(data):
    # Generate buy/sell signals using the strategy
    data = generate_signals(data)

    # Initialize portfolio
    capital = 10000                      # Starting capital in USD
    position = 0                         # Number of shares held
    trade_log = []                       # Store executed trades

    # Iterate through each time step in the dataset
    for i in range(1, len(data)):
        signal = data['signal'].iloc[i]  # Current signal: 1 (buy), -1 (sell), 0 (hold)
        price = data['Close'].iloc[i]    # Current closing price

        # Execute BUY if signal is 1 and no position is held
        if signal == 1 and position == 0:
            position = capital / price   # Buy as many shares as capital allows
            capital = 0                  # All capital invested
            log_trade(trade_log, i, "BUY", price)

        # Execute SELL if signal is -1 and a position is held
        elif signal == -1 and position > 0:
            capital = position * price   # Sell all shares
            position = 0                 # Reset position
            log_trade(trade_log, i, "SELL", price)

    # Calculate final portfolio value (cash + value of held shares)
    final_value = capital + (position * data['Close'].iloc[-1])
    print(f"Final Portfolio Value: ${final_value:.2f}")
    return trade_log

# Main execution block
if __name__ == "__main__":
    # Load historical price data
    df = pd.read_csv("data/sample_data.csv")

    # Run backtest and collect trade history
    trades = backtest(df)

    # Plot signals and price for visual analysis
    df['signal'].plot()
    df['Close'].plot()
    plt.title("Trading Signals vs Price")
    plt.legend(["Signal", "Price"])
    plt.show()
