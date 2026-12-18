# Operators

Operators are special symbols or keywords in Python used to carry out specific calculations, comparisons, or logical operations on variables and values (known as operands).

Understanding how to manipulate data using these operators is a foundational skill in Python programming. Below is a detailed breakdown of the primary operator categories.

## Arithmetic Operators

Arithmetic operators are used with numeric values to perform common mathematical operations.

| Operator | Name | Description | "Example (a = 10, b = 3)" | Result |
| -------- | ---- | ----------- | ------------------------- | ------ |
| + | Addition | Adds two operands | a + b | 13 |
| - | Subtraction | Subtracts right operand from the left | a - b | 7 |
| * | Multiplication | Multiplies two operands | a * b | 30 |
| / | True Division | Divides left operand by the right (always returns a float) | a / b | 3.3333... |
| // | Floor Division | Divides and rounds down to the nearest whole integer | a // b | 3 |
| % | Modulo | Returns the remainder of the division | a % b | 1 |
| ** | Exponentiation | Raises the left operand to the power of the right | a ** b | 1000 |

**Code Example:**

```python
total_items = 14
box_capacity = 4

# How many full boxes can we pack?
boxes_packed = total_items // box_capacity  # Result: 3

# How many items are left over?
items_left = total_items % box_capacity     # Result: 2
```

## Comparison (Relational) Operators

Comparison operators are used to compare two values. They evaluate the condition and always return a Boolean value (`True` or `False`).

| Operator | Name | Description | "Example (x = 5, y = 8)" | Result |
| -------- | ---- | ----------- | ------------------------- | ------ |
| == | Equal | True if both operands are equal | x == y | False |
| != | Not Equal | True if operands are not equal | x != y | True |
| > | Greater Than | True if left operand is greater than the right | x > y | False |
| < | Less Than | True if left operand is less than the right | x < y | True |
| >= | Greater or Equal | True if left is greater than or equal to the right | x >= y | False |
| <= | Less or Equal | True if left is less than or equal to the right | x <= y | True |

**Code Example:**

```python
sensor_reading = 95.5
threshold = 100.0

if sensor_reading >= threshold:
    print("Warning: Threshold exceeded!")
else:
    print("System operating normally.") # This will execute
```

## Logical Operators

Logical operators are used to combine multiple conditional statements.

| Operator | Description | Example |
| -------- | ----------- | ------- |
| and | Returns True if both statements are true | (5 > 3) and (10 < 20) (True) |
| or | Returns True if at least one statement is true | (5 > 3) or (10 > 20) (True) |
| not | Reverses the logical state of its operand | not (5 > 3) (False) |

**Note on Short-Circuiting:** Python optimizes logical evaluation. In an `and` statement, if the first condition is `False`, Python immediately stops checking the second condition because the overall statement can never be `True`.

**Code Example:**

```python
is_admin = True
is_active = False

# The user must be both an admin AND active to get access
if is_admin and is_active:
    print("Access Granted.")
else:
    print("Access Denied.") # This will execute
```

## Assignment Operators

Assignment operators are used to assign values to variables. Python also supports compound assignment operators, which perform an arithmetic operation and an assignment in a single step.

| Operator | Example | Equivalent To | Description |
| -------- | ------- | ------------- | ----------- |
| = | x = 5 | x = 5 | Assigns the right-side value to the left-side variable. |
| += | x += 3 | x = x + 3 | Adds and assigns. |
| -= | x -= 3 | x = x - 3 | Subtracts and assigns. |
| *= | x *= 3 | x = x * 3 | Multiplies and assigns. |
| /= | x /= 3 | x = x / 3 | Divides and assigns. |
| //= | x //= 3 | x = x // 3 | Floor divides and assigns. |
| %= | x %= 3 | x = x % 3 | Calculates modulo and assigns. |

**Code Example:**

```python
counter = 0
counter += 1  # counter is now 1
counter += 5  # counter is now 6
```

## Identity Operators

Identity operators compare the memory locations of two objects, not their actual values. They are used to determine if two variables point to the exact same object in memory.

| Operator | Description | Example |
| -------- | ----------- | ------- |
| is | Returns True if both variables point to the same object | x is y |
| is not | Returns True if both variables point to different objects | x is not y |

**Code Example:**

```python
list_a = [1, 2, 3]
list_b = [1, 2, 3]
list_c = list_a

# Comparing values (==)
print(list_a == list_b)  # True: They contain the exact same numbers.

# Comparing memory identity (is)
print(list_a is list_b)  # False: They are different objects in memory.
print(list_a is list_c)  # True: list_c points to the exact same memory address as list_a.
```

## Membership Operators

Membership operators are incredibly useful in Python for testing whether a specific value or variable is found within a sequence (like a string, list, tuple, or dictionary).

| Operator | Description | Example |
| -------- | ----------- | ------- |
| in | Returns `True` if a sequence with the specified value is present | `"x" in ["x", "y", "z"]` |
| not in | Returns `True` if a sequence with the specified value is NOT present | `"a" not in "hello"` |

**Code Example:**

```python
allowed_users = ["alice", "bob", "charlie"]
current_user = "eve"

if current_user not in allowed_users:
    print("Intruder detected!")
```

---

## Hands-On Practice Tasks

To practice all six categories of Python operators (Arithmetic, Assignment, Comparison, Logical, Identity, and Membership), complete the two tasks inside the `Tasks/` directory.

### Task 1: Warehouse Packing & Stock Calculator

* **Location:** [`Tasks/task_01_warehouse_calculator/`](./Tasks/task_01_warehouse_calculator/)
* **Objective:** Practice all arithmetic operators (`+`, `-`, `*`, `/`, `//`, `%`, `**`) and compound assignment operators (`+=`, `-=`, `*=`, `//=`, `%=`) to calculate warehouse packing metrics and update inventory counts.
* **Topics Covered:** Arithmetic Operators, Floor Division vs. True Division, Modulo, Exponentiation, Compound Assignment Operators.
* **Starter File:** [`warehouse_calculator.py`](./Tasks/task_01_warehouse_calculator/warehouse_calculator.py)
* **Automated Test:** [`test_warehouse_calculator.py`](./Tasks/task_01_warehouse_calculator/test_warehouse_calculator.py)
* **Solution Reference:** [`warehouse_calculator_solution.py`](./Tasks/task_01_warehouse_calculator/warehouse_calculator_solution.py)

**What You Need to Do (Step-by-Step Points):**

1. **Point 1 — Review the Initial Warehouse Variables:**
   Open [`warehouse_calculator.py`](./Tasks/task_01_warehouse_calculator/warehouse_calculator.py) and inspect `total_items = 29`, `box_capacity = 6`, `item_weight = 2.5`, and `rack_level = 3`.
2. **Point 2 — Calculate Packing, Weight, and Storage Slots (`//`, `%`, `/`, `*`, `**`):**
   * Use floor division (`//`) to compute how many full boxes can be packed (`full_boxes`).
   * Use modulo (`%`) to compute how many items are left over (`leftover_items`).
   * Use true division (`/`) to compute the exact float number of boxes (`exact_boxes`).
   * Use multiplication (`*`) to compute `total_weight = total_items * item_weight`.
   * Use exponentiation (`**`) to compute `storage_slots = 2 ** rack_level`.
3. **Point 3 — Calculate Net Stock (`+`, `-`):**
   Compute `net_items = total_items + incoming_items - damaged_items` using `incoming_items = 11` and `damaged_items = 4`.
4. **Point 4 — Update `stock_counter` Using Compound Assignment Operators:**
   Starting from `stock_counter = 10`, apply the following operations in order:
   * Add `15` using `+=`
   * Subtract `5` using `-=`
   * Multiply by `3` using `*=`
   * Floor-divide by `4` using `//=`
   * Take modulo `4` using `%=`
5. **Point 5 — Print the Summary Report:**
   Print the four lines using f-strings (format `exact_boxes` to 2 decimal places with `:.2f`) so the output matches:

```text
Full Boxes: 4 | Leftover Items: 5 | Exact Boxes: 4.83
Total Weight: 72.5 kg | Storage Slots: 8
Net Items After Delivery: 36
Final Stock Counter: 3
```

**Running the Test:**

```bash
cd Tasks/task_01_warehouse_calculator
python3 test_warehouse_calculator.py
```

---

### Task 2: Security Access & Identity Checker

* **Location:** [`Tasks/task_02_access_and_identity_checker/`](./Tasks/task_02_access_and_identity_checker/)
* **Objective:** Practice comparison, logical, identity (`is` / `is not`), and membership (`in` / `not in`) operators by evaluating system health, user permissions, and object memory identity.
* **Topics Covered:** Comparison Operators (`==`, `!=`, `>`, `>=`, `<=`), Logical Operators (`and`, `or`, `not`), Identity Operators (`is`, `is not`), Membership Operators (`in`, `not in`).
* **Starter File:** [`access_checker.py`](./Tasks/task_02_access_and_identity_checker/access_checker.py)
* **Automated Test:** [`test_access_checker.py`](./Tasks/task_02_access_and_identity_checker/test_access_checker.py)
* **Solution Reference:** [`access_checker_solution.py`](./Tasks/task_02_access_and_identity_checker/access_checker_solution.py)

**What You Need to Do (Step-by-Step Points):**

1. **Point 1 — Review System State & Log Variables:**
   Open [`access_checker.py`](./Tasks/task_02_access_and_identity_checker/access_checker.py) and review the temperature thresholds, user flags, `allowed_users` list, and three log lists (`primary_logs`, `backup_logs`, and `alias_logs`).
2. **Point 2 — Evaluate Comparison Operators (`>=`, `>`, `<=`, `!=`, `==`):**
   * `is_overheating`: check whether `sensor_temp >= max_threshold`.
   * `is_above_min`: check whether `sensor_temp > min_threshold`.
   * `is_temp_safe`: check whether `(sensor_temp <= max_threshold) and (sensor_temp != 0)`.
   * `same_log_values`: check whether `primary_logs == backup_logs` (compares values).
3. **Point 3 — Combine Conditions with Logical Operators (`and`, `or`, `not`):**
   * `full_access = is_admin and is_active`
   * `partial_access = is_admin or is_active`
   * `account_disabled = not is_active`
4. **Point 4 — Compare Memory References with Identity Operators (`is`, `is not`):**
   * `is_same_object_alias = primary_logs is alias_logs` (`True`, same object in memory)
   * `is_different_object_backup = primary_logs is not backup_logs` (`True`, separate list objects with equal contents)
5. **Point 5 — Check List Membership (`in`, `not in`):**
   * `is_user_allowed = current_user in allowed_users`
   * `is_guest_blocked = guest_user not in allowed_users`
6. **Point 6 — Print the Security Report:**
   Print all four formatted lines so the output matches:

```text
Overheating: False | Above Min: True | Temp Safe: True
Full Access: False | Partial Access: True | Account Disabled: True
Same Log Values (==): True | Alias Same Object (is): True | Backup Different Object (is not): True
Current User Allowed (in): True | Guest Blocked (not in): True
```

**Running the Test:**

```bash
cd Tasks/task_02_access_and_identity_checker
python3 test_access_checker.py
```
