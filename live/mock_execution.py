import time
import random

def mock_live_feed():
    while True:
        price = round(random.uniform(100, 200), 2)
        print(f"Live Price: ${price}")
        time.sleep(2)

if __name__ == "__main__":
    mock_live_feed()
