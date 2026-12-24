# Lambda: a short one-line function
# Pure: same input always gives the same output, and it does not change outside data
# Impure: depends on outside data, or changes outside data

prices = [50, 80, 120]
with_vat = list(map(lambda price: price * 1.10, prices))
print("Prices with VAT:", with_vat)

cheap = list(filter(lambda price: price < 100, prices))
print("Under 100:", cheap)


def chai_bill(cups, price):  # pure
    return cups * price


print("Bill:", chai_bill(2, 50))
print("Bill:", chai_bill(2, 50))  # same result every time


shop_total = 0


def add_sale(amount):  # impure: changes shop_total
    global shop_total
    shop_total += amount
    return shop_total


print("After sale:", add_sale(100))
print("After sale:", add_sale(100))  # same input, different result
