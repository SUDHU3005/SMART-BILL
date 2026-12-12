# SMART-BILL - Smart Shopping Bill Calculator

while True:
    name = input("Enter customer name: ").strip()

    if name:
        break

    print("Customer name cannot be empty!")


total = 0
items = []

print("\nEnter shopping items (type 'done' to finish)")

while True:
    item_name = input("\nEnter item name: ").strip()

    if item_name.lower() == "done":
        break

    if not item_name:
        print("Item name cannot be empty!")
        continue

    while True:
        try:
            price = float(input("Enter item price: "))

            if price <= 0:
                print("Price must be greater than zero!")
                continue

            break

        except ValueError:
            print("Invalid price! Enter numbers only.")

    items.append((item_name, price))
    total += price

while True:
    card = input("\nDo you have membership card? (yes/no): ")
    card = card.strip().lower()

    if card == "yes" or card == "no":
        break

    print("Please enter yes or no!")


available_cards = ["GOLD", "SILVER", "PLATINUM"]
card_type = ""

if card == "yes":
    while True:
        card_type = input("Membership card type: ").strip().upper()

        if card_type in available_cards:
            break

        print("Invalid card type! Choose GOLD, SILVER or PLATINUM.")
print("\n+-------WELCOME TO SUDHU'S STORE")
print("\n------- SHOPPING DETAILS -------")
print("Customer name:", name)

print("\nPurchased Items:")

for item_name, price in items:
    print(item_name, ":", f"₹{price:.2f}")

print("\nTotal shopping amount:", f"₹{total:.2f}")

amount_check = total >= 2000
membership_check = card == "yes"
card_check = card_type in available_cards

eligible = amount_check and membership_check and card_check

print("\nAmount check:", amount_check)
print("Membership check:", membership_check)
print("Card check:", card_check)
print("Eligible for discount:", eligible)

if eligible:
    discount = total * 0.10
else:
    discount = 0

final_amount = total - discount

print("\nDiscount:", f"₹{discount:.2f}")
print("Final amount:", f"₹{final_amount:.2f}")

print("\n------- THANK YOU! -------")
