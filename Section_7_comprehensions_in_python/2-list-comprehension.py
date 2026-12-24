# List comprehension
# Syntax: [expression for item in iterable if condition]
# Read it from the for loop first, then look at the expression.

menu = [
    "masala chai",
    "iced lemon tea",
    "green tea",
    "iced peach tea",
    "ginger tea",
]

# Keep only iced teas
iced_tea = [tea for tea in menu if "iced" in tea]
print("Iced tea:", iced_tea)

# Keep names longer than 12 characters
long_names = [tea for tea in menu if len(tea) > 12]
print("Long names:", long_names)

# Transform: make every name uppercase
upper_menu = [tea.upper() for tea in menu]
print("Upper menu:", upper_menu)
