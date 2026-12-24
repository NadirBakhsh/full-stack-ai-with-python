# Dictionary comprehension
# Use curly braces AND a key:value expression
# {key: value for item in iterable if condition}

tea_prices_inr = {
    "masala chai": 40,
    "green tea": 50,
    "lemon tea": 200,
}

# Convert every price from INR to USD
tea_prices_usd = {tea: price / 80 for tea, price in tea_prices_inr.items()}
print("USD prices:", tea_prices_usd)

# Keep only teas that cost 50 INR or more
premium_tea = {tea: price for tea, price in tea_prices_inr.items() if price >= 50}
print("Premium tea:", premium_tea)
