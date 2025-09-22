# Import required libraries
import time           # Used to pause execution between price updates
import random         # Used to generate random price values

# Function to simulate a live price feed
def mock_live_feed():
    while True:
        # Generate a random price between $100 and $200, rounded to 2 decimal places
        price = round(random.uniform(100, 200), 2)

        # Print the simulated live price to the console
        print(f"Live Price: ${price}")

        # Wait for 2 seconds before generating the next price
        time.sleep(2)

# Entry point of the script
if __name__ == "__main__":
    # Start the mock live feed simulation
    mock_live_feed()
