"""Task 1: Interactive Store Receipt Generator.

Practice standard input with input(), explicit type casting (float, int),
and modern f-string formatting with expressions and decimal precision (:.2f).
"""

TAX_RATE = 0.08

# Point 1: Collect user inputs and cast numbers immediately
customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")
unit_price = float(input("Enter unit price: "))
quantity = int(input("Enter quantity: "))

# Point 2: Calculate totals
subtotal = unit_price * quantity
tax_amount = subtotal * TAX_RATE
final_total = subtotal + tax_amount

# Point 3: Print the formatted receipt using f-strings
print(f"=== RECEIPT FOR {customer_name.upper()} ===")
print(f"Item: {item_name} (x{quantity})")
print(f"Unit Price: ${unit_price:.2f}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax (8%): ${tax_amount:.2f}")
print(f"Total Due: ${final_total:.2f}")
