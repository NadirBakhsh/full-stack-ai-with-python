# You're building a simple app that registers users.
# Separate concerns: getting input, validating it, and saving it.
#
# Task: write register_user() that calls:
#   - get_input()
#   - validate_input()
#   - save_to_db()

def get_input():
    print("Enter your name: ")

def validate_input():
    print("Validate your input: ")

def save_to_db():
    print("Save your input to the database: ")

def register_user():
    get_input()
    validate_input()
    save_to_db()

register_user()

# You sell different chai sizes instead of formulas everywhere, create a funcation task
# write calculate_bill(cups, price_per_cup) that returns the total bill.
# use this funcation for multiple orders.

price_per_cup = 10

def calculate_bill(cups, price_per_cup):
    return cups * price_per_cup

print(calculate_bill(10, price_per_cup))
print(calculate_bill(20, price_per_cup))
print(calculate_bill(30, price_per_cup))


# your shop adds a 10% Vat on all orders. you want this to be consistent and traceable
# task
# 

def add_vat(amount, vat_rate):
    return amount * (1 + vat_rate)/100

print(add_vat(100, 10))
print(add_vat(200, 10))
print(add_vat(300, 10))

orders = [100, 200, 300]

for order in orders:
    print(add_vat(order, 10))
    print(f"The total bill is {add_vat(order, 10)}")
    print("--------------------------------")


