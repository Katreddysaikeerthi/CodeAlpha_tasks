# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 320
}

portfolio = {}
total_investment = 0

print("📈 Stock Portfolio Tracker")

# Number of stocks user wants to add
n = int(input("How many different stocks do you want to add? "))

for i in range(n):
    stock = input("Enter stock symbol: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock in stock_prices:
        portfolio[stock] = quantity
    else:
        print("Stock not found in price list")

print("\nYour Portfolio:")
print("---------------------")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity
    total_investment += value

    print(f"{stock} | Quantity: {quantity} | Price: {price} | Value: {value}")

print("---------------------")
print("Total Investment Value:", total_investment)

# Save result to file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("----------------------\n")

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity
        file.write(f"{stock} - Quantity: {quantity} - Value: {value}\n")

    file.write(f"\nTotal Investment: {total_investment}")

print("\nPortfolio saved to portfolio.txt")