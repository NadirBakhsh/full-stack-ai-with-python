# Set comprehension
# Same syntax as a list, but use curly braces: {expression for item in iterable if condition}
# A set keeps only unique values.

favorite_chais = [
    "masala chai",
    "green tea",
    "masala chai",
    "lemon tea",
    "green tea",
    "lemon tea",
]

unique_chai = {chai for chai in favorite_chais}
print("Unique chai:", unique_chai)

# Nested example: collect every unique spice from recipes
recipes = {
    "masala chai": ["ginger", "cardamom", "clove"],
    "elaichi chai": ["cardamom", "milk"],
    "spicy chai": ["ginger", "black pepper", "clove"],
}

# spice is the final value we want to keep
unique_spices = {spice for ingredients in recipes.values() for spice in ingredients}
print("Unique spices:", unique_spices)
