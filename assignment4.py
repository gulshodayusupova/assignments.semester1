stock = {"vanilla": 8, "chocolate": 6, "mango": 5, "strawberry": 7}

def read_amount(text):
    text = text.strip()

    if not text.isdigit():
        raise ValueError("amount must be a whole number")

    amount = int(text)

    if amount < 1 or amount > 10:
        raise ValueError("amount must be from 1 to 10")

    return amount

def sell(stock, flavour, amount):
    if amount > stock[flavour]:
        raise ValueError(f"only {stock[flavour]} left")

    stock[flavour] -= amount

def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'flavour: amount'")

    flavour, amount_text = line.split(":")

    flavour = flavour.strip().lower()
    amount = read_amount(amount_text)

    sell(stock, flavour, amount)

    sale_record = (flavour, amount)

    return sale_record

sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")

    if line.strip().lower() == "done":
        break

    try:
        sale_record = handle_line(stock, line)

        flavour, amount = sale_record

        sold[flavour] = sold.get(flavour, 0) + amount
        accepted += 1

        print(f"{line} -> sold")

    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")

    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown flavour {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if sold:
    print("Sold:")
    for flavour, amount in sold.items():
        print(f"  {flavour}: {amount}")

    best_seller = max(sold, key=sold.get)
    print(f"Best seller: {best_seller} ({sold[best_seller]} cups)")

else:
    print("Sold: none")

out_of_stock = [
    flavour for flavour, amount in stock.items()
    if amount == 0
]

if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")