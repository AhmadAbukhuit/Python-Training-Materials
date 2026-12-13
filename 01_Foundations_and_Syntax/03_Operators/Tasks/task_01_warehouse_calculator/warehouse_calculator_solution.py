"""Task 1: Warehouse Packing & Stock Calculator.

Practice Python arithmetic operators (+, -, *, /, //, %, **) and
compound assignment operators (+=, -=, *=, //=, %=).
"""

# Point 1: Initial warehouse variables
total_items = 29
box_capacity = 6
item_weight = 2.5
rack_level = 3

# Point 2: Perform division, multiplication, and exponentiation
full_boxes = total_items // box_capacity
leftover_items = total_items % box_capacity
exact_boxes = total_items / box_capacity
total_weight = total_items * item_weight
storage_slots = 2 ** rack_level

# Point 3: Calculate net items after delivery and damage (+ and -)
incoming_items = 11
damaged_items = 4
net_items = total_items + incoming_items - damaged_items

# Point 4: Update `stock_counter` step by step using compound assignment operators
stock_counter = 10
stock_counter += 15
stock_counter -= 5
stock_counter *= 3
stock_counter //= 4
stock_counter %= 4

# Point 5: Print the summary report
print(f"Full Boxes: {full_boxes} | Leftover Items: {leftover_items} | Exact Boxes: {exact_boxes:.2f}")
print(f"Total Weight: {total_weight} kg | Storage Slots: {storage_slots}")
print(f"Net Items After Delivery: {net_items}")
print(f"Final Stock Counter: {stock_counter}")
