print("Welcome to Python Pizza Deliveries!")

size = input("What size pizza do you want? (S/M/L): ").upper()
pepperoni = input("Do you want pepperoni? (Y/N): ").upper()
extra_cheese = input("Do you want extra cheese? (Y/N): ").upper()

prices = {"S": 15, "M": 20, "L": 25}
bill_amount = prices.get(size, 0)

if bill_amount == 0:
    print("Invalid pizza size selected.")
else:
    if pepperoni == "Y":
        bill_amount += 2 if size == "S" else 3

    if extra_cheese == "Y":
        bill_amount += 1

    print(f"Your final bill is: ${bill_amount}")
