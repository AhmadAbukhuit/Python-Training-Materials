"""Task 1: Interactive Store Receipt Generator.

Practice standard input with input(), explicit type casting (float, int),
and modern f-string formatting with expressions and decimal precision (:.2f).
"""

TAX_RATE = 0.08

# Point 1: Collect user inputs and cast numbers immediately
# - Read customer name (str) using input("Enter customer name: ") -> `customer_name`
# - Read item name (str) using input("Enter item name: ") -> `item_name`
# - Read unit price (float) using float(input("Enter unit price: ")) -> `unit_price`
# - Read quantity (int) using int(input("Enter quantity: ")) -> `quantity`
# customer_name = ...
# item_name = ...
# unit_price = ...
# quantity = ...

# Point 2: Calculate totals
# - `subtotal` = unit_price * quantity
# - `tax_amount` = subtotal * TAX_RATE
# - `final_total` = subtotal + tax_amount
# subtotal = ...
# tax_amount = ...
# final_total = ...

# Point 3: Print the formatted receipt using f-strings (round currency values with :.2f)
# Expected output for Alice, Wireless Mouse, 25.5, 3:
# === RECEIPT FOR ALICE ===
# Item: Wireless Mouse (x3)
# Unit Price: $25.50
# Subtotal: $76.50
# Tax (8%): $6.12
# Total Due: $82.62
