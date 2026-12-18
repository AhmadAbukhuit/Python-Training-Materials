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
# - Full boxes packed using floor division (//) -> `full_boxes`
# - Leftover items using modulo (%) -> `leftover_items`
# - Exact boxes using true division (/) -> `exact_boxes`
# - Total weight using multiplication (*) -> `total_weight`
# - Storage slots as 2 raised to `rack_level` (**) -> `storage_slots`
# full_boxes = ...
# leftover_items = ...
# exact_boxes = ...
# total_weight = ...
# storage_slots = ...

# Point 3: Calculate net items after delivery and damage (+ and -)
incoming_items = 11
damaged_items = 4
# net_items = ...

# Point 4: Update `stock_counter` step by step using compound assignment operators
stock_counter = 10
# - Add 15 using +=
# - Subtract 5 using -=
# - Multiply by 3 using *=
# - Floor-divide by 4 using //=
# - Take remainder when divided by 4 using %=

# Point 5: Print the summary report in the exact format below:
# Full Boxes: 4 | Leftover Items: 5 | Exact Boxes: 4.83
# Total Weight: 72.5 kg | Storage Slots: 8
# Net Items After Delivery: 36
# Final Stock Counter: 3
