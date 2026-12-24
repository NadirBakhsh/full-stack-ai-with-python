# Documenting functions
# A docstring is the first string inside a function.
# It explains what the function does. help() and __doc__ can read it.


def calculate_bill(cups, price_per_cup):
    """Return the total bill for a chai order.

    cups: number of cups ordered
    price_per_cup: price of one cup
    """
    return cups * price_per_cup


print(calculate_bill.__doc__)
print("Bill:", calculate_bill(4, 50))


# Built-in functions: already provided by Python
order = [50, 80, 50, 120]
print("Cups:", len(order))
print("Highest price:", max(order))
print("Lowest price:", min(order))
print("Total:", sum(order))
print("Rounded VAT:", round(12.567, 2))
print("Sorted:", sorted(order))
