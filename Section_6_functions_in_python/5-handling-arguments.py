# Handling arguments
# positional : order matters
# keyword    : name=value, order does not matter
# default    : used when the caller skips that argument
# *args      : extra positional values, stored as a tuple
# **kwargs   : extra named values, stored as a dict


def make_chai(size, sugar=1):
    print(f"{size} chai with {sugar} sugar")


make_chai("small")                 # default sugar
make_chai("large", 2)              # positional
make_chai(size="medium", sugar=0)  # keyword


def add_toppings(chai, *toppings):
    print(chai, "toppings:", toppings)


add_toppings("masala chai", "ginger", "elaichi", "mint")


def print_order(**details):
    print(details)


print_order(customer="Ali", table=4, takeaway=False)
