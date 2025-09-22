# Function to log a trade action (BUY or SELL) during backtesting or live execution
def log_trade(log, index, action, price):
    # Create a dictionary entry with trade details
    entry = {
        "index": index,     # The index or time step of the trade
        "action": action,   # Trade type: "BUY" or "SELL"
        "price": price      # Price at which the trade was executed
    }

    # Append the trade entry to the log list
    log.append(entry)

    # Print a formatted message to the console for visibility
    print(f"{action} at ${price:.2f} [Index: {index}]")
