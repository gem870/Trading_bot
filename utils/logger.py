def log_trade(log, index, action, price):
    entry = {
        "index": index,
        "action": action,
        "price": price
    }
    log.append(entry)
    print(f"{action} at ${price:.2f} [Index: {index}]")
