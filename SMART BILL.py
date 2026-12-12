#SMART BILL COUNTER!

name = input("Enter the customer name: ")

total = 0
items = []
print("\nEnter your shopping items (type 'done' to finish)")

while True:
    item_name = input("\nEnter item name: ")

    if item_name.lower() == "done":
        break

    price = int(input("Enter item price: "))

    items.append((item_name, price))
    total += price

card = input("\nDo you have membership card? ").lower()
card_type = input("Membership card type: ").upper()

available_cards = ["GOLD", "SILVER", "PLATINUM"]
print("\n+--WELCOME TO SUDHU'S STORE--+")
print("\n------- SHOPPING DETAILS ------")
print("Customer name:", name)

print("\nPurchased Items:")

for item_name, price in items:
    print(item_name, ":", price)

print("\nTotal shopping amount:", total)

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

print("\nDiscount:", discount)
print("Final amount:", final_amount)
print("\n------- THANK YOU! -------")
