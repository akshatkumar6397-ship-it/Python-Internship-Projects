stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

total = 0
portfolio = []

print("===== STOCK PORTFOLIO TRACKER =====")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

while True:
    stock = input("\nEnter stock name (or done): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Invalid stock name!")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Enter a positive quantity.")
            continue
    except ValueError:
        print("Invalid quantity!")
        continue

    value = stock_prices[stock] * quantity
    total += value

    portfolio.append(f"{stock} x {quantity} = ${value}")
    print(f"Investment value: ${value}")

print("\n===== PORTFOLIO SUMMARY =====")

for item in portfolio:
    print(item)

print(f"Total Investment: ${total}")

with open("portfolio.txt", "w") as file:
    for item in portfolio:
        file.write(item + "\n")
    file.write(f"Total Investment: ${total}")

print("Portfolio saved successfully!")
