# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}

portfolio = {}
total_value = 0

# Get number of stocks
num_stocks = int(input("Enter number of stocks: "))

# Input stock details
for i in range(num_stocks):
    stock_name = input("\nEnter stock symbol: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        portfolio[stock_name] = quantity
    else:
        print("Stock not available in price list.")

# Calculate investment value
print("\n===== PORTFOLIO SUMMARY =====")

for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total_value += investment

    print(
        f"{stock} | Quantity: {quantity} | "
        f"Price: ${stock_prices[stock]} | "
        f"Value: ${investment}"
    )

print("\nTotal Investment Value = $", total_value)

# Save result to file
save_choice = input("\nSave report to file? (yes/no): ").lower()

if save_choice == "yes":
    with open("portfolio_report.txt", "w") as file:
        file.write("PORTFOLIO SUMMARY\n")
        file.write("=================\n\n")

        for stock, quantity in portfolio.items():
            investment = stock_prices[stock] * quantity

            file.write(
                f"{stock} | Quantity: {quantity} | "
                f"Price: ${stock_prices[stock]} | "
                f"Value: ${investment}\n"
            )

        file.write(
            f"\nTotal Investment Value = ${total_value}"
        )

    print("Report saved successfully as portfolio_report.txt")