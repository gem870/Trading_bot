# Import pandas for data manipulation
import pandas as pd

# Function to generate trading signals based on moving average crossover strategy
def generate_signals(data, short_window=20, long_window=50):
    # Calculate short-term moving average
    data['short_ma'] = data['Close'].rolling(window=short_window).mean()

    # Calculate long-term moving average
    data['long_ma'] = data['Close'].rolling(window=long_window).mean()

    # Initialize signal column with neutral value (0)
    data['signal'] = 0

    # Generate BUY signal (1) when short MA crosses above long MA
    data.loc[data['short_ma'] > data['long_ma'], 'signal'] = 1

    # Generate SELL signal (-1) when short MA crosses below long MA
    data.loc[data['short_ma'] < data['long_ma'], 'signal'] = -1

    # Return the modified DataFrame with signals
    return data
