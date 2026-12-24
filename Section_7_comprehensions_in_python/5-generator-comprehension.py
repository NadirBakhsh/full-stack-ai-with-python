# Generator comprehension
# Same idea as a list comprehension, but use parentheses: (expression for item in iterable if condition)
# A list stores every value in memory at once.
# A generator gives one value at a time, which saves memory.

daily_sales = [5, 10, 12, 7, 3, 8, 9, 15]

# List comprehension: builds the full list now
sales_list = [sale for sale in daily_sales if sale > 5]
print("List:", sales_list)

# Generator comprehension: does not build the full list yet
sales_gen = (sale for sale in daily_sales if sale > 5)
print("Generator:", sales_gen)

# sum() can consume the generator one value at a time
total_cups = sum(sale for sale in daily_sales if sale > 5)
print("Total cups from sales above 5:", total_cups)
