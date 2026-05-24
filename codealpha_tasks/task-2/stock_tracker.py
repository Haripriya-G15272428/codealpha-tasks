# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140
}

# User input
stock = input("Enter stock name: ").upper()
quantity = int(input("Enter quantity: "))

# Calculation
if stock in stock_prices:
    total = stock_prices[stock] * quantity

    # Output
    print("\nStock:", stock)
    print("Quantity:", quantity)
    print("Price:", stock_prices[stock])
    print("Total Investment:", total)

else:
    print("Stock not found")