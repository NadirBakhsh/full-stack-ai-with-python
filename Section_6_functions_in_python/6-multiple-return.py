# Multiple return values
# A function can send back more than one value.
# Python packs them as a tuple. You can unpack them into names.


def make_bill(cups, price_per_cup):
    subtotal = cups * price_per_cup
    vat = subtotal * 0.10
    total = subtotal + vat
    return subtotal, vat, total


subtotal, vat, total = make_bill(3, 50)
print("Subtotal:", subtotal)
print("VAT:", vat)
print("Total:", total)


def check_stock(cups_left, order_cups):
    if cups_left >= order_cups:
        return True, "Order accepted"
    return False, "Not enough chai"


ok, message = check_stock(5, 3)
print(ok, message)
