# What are comprehensions?
# A comprehension is a short way to build a list, set, dict, or generator.
# Anything you can do with a comprehension can also be done with a loop.
# People use comprehensions because the code is shorter and common in real projects.

menu = ["masala chai", "iced lemon tea", "green tea", "iced peach tea"]

# Same job with a loop
iced_with_loop = []
for tea in menu:
    if "iced" in tea:
        iced_with_loop.append(tea)

# Same job with a comprehension
iced_with_comprehension = [tea for tea in menu if "iced" in tea]

print("Loop:", iced_with_loop)
print("Comprehension:", iced_with_comprehension)

# Common uses:
# 1. Filter items     -> keep only iced teas
# 2. Transform items  -> change every price
# 3. Build a new collection
