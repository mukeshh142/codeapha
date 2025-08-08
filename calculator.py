stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 300,
    "GOOGL": 140,
    "AMZN": 130
}
num_stocks = int(input("Enter number of different stocks you own: "))
portfolio = {}

for i in range(num_stocks):
    stock_name = input(f"Enter stock name {i+1}: ").upper()
    quantity = int(input(f"Enter quantity of {stock_name}: "))
    portfolio[stock_name] = quantity
    total_investment = 0
print("\n--- Investment Details ---")
for stock, qty in portfolio.items():
    if stock in stock_prices:
        investment = stock_prices[stock] * qty
        total_investment += investment
        print(f"{stock}: {qty} × {stock_prices[stock]} = {investment}")
    else:
        print(f"Price for {stock} not found.")

print(f"\nTotal Investment Value: ${total_investment}")
with open("portfolio.txt", "w") as file:
    for stock, qty in portfolio.items():
        if stock in stock_prices:
            investment = stock_prices[stock] * qty
            file.write(f"{stock}: {qty} × {stock_prices[stock]} = {investment}\n")
    file.write(f"\nTotal Investment Value: ${total_investment}")

print("Portfolio saved to portfolio.txt")