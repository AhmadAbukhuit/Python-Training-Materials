"""Task 1: Interactive Store Receipt Generator."""

TAX_RATE = 0.08

# Point 1: Inputs
customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")
unit_price = float(input("Enter unit price: "))
quantity = int(input("Enter quantity: "))

# Point 2: Totals
subtotal = unit_price * quantity
tax_amount = subtotal * TAX_RATE
final_total = subtotal + tax_amount

# Point 3: Receipt
print(f"=== RECEIPT FOR {customer_name.upper()} ===")
print(f"Item: {item_name} (x{quantity})")
print(f"Unit Price: ${unit_price:.2f}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax ({TAX_RATE * 100:.0f}%): ${tax_amount:.2f}")
print(f"Total Due: ${final_total:.2f}")