 # Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 300
}

total_investment = 0

print("📈 Welcome to Stock Portfolio Tracker")

while True:
    stock_name = input("\nEnter stock name (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:
        quantity = int(input(f"Enter quantity for {stock_name}: "))

        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        print(f"✅ Added {stock_name} | Investment: ${investment}")

    else:
        print("❌ Stock not found! Try again.")

print("\n💰 Total Investment Value: $", total_investment)

# Save result to file
with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment Value: ${total_investment}")

print("📁 Portfolio saved to portfolio.txt")