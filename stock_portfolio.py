stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 140,
    "AMZN": 150,
    "MSFT": 300
}

total = 0

print("Available Stocks:")
for stock in stocks:
    print(stock, "-", stocks[stock])

n = int(input("How many stocks do you want to buy? "))

for i in range(n):
    name = input("Enter Stock Name: ").upper()
    qty = int(input("Enter Quantity: "))

    if name in stocks:
        amount = stocks[name] * qty
        total += amount
    else:
        print("Stock Not Found!")

print("\nTotal Investment =", total)

file = open("portfolio.txt", "w")
file.write("Total Investment = " + str(total))
file.close()

print("Result saved in portfolio.txt")
