# Lists: Mutable Sequential Data

When you need to store 100 usernames, creating 100 separate variables (`user1`, `user2`, etc.) is impossible to manage. Instead, we use collections to group related data together.

The most fundamental collection in Python for ordered, changeable sequential data is the **List**.

## Python Lists (The Mutable Workhorse)

A list is an ordered collection of items. In Python, lists are created using square brackets `[]`.

Lists are **mutable**, meaning their contents can be changed, added to, or removed after the list is created. They can also hold mixed data types, though it is best practice to keep them uniform.

```python
# Creating a list of temperatures
temperatures = [72.5, 74.1, 71.8, 75.0]

# 1. Accessing elements (0-based indexing)
print(temperatures[0])  # Outputs: 72.5

# 2. Modifying an element (Mutating)
temperatures[1] = 79.9

# 3. Adding elements
temperatures.append(80.2)       # Adds to the end of the list
temperatures.insert(0, 68.5)    # Inserts 68.5 at index 0

# 4. Removing elements
temperatures.remove(71.8)       # Removes the specific value
last_temp = temperatures.pop()  # Removes and returns the very last item
```

## The Power of Slicing

Python has a brilliant feature for extracting smaller sections of a list called **slicing**. The syntax is `list[start:stop:step]`.

* `start`: The index where the slice begins (inclusive).
* `stop`: The index where the slice ends (exclusive).
* `step`: How many items to jump (optional).

```python
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G']

# Get the first three items (index 0, 1, 2)
print(alphabet[0:3])    # ['A', 'B', 'C']

# If you leave out the start, it assumes 0
print(alphabet[:3])     # ['A', 'B', 'C']

# Negative indexing counts from the end of the list
print(alphabet[-1])     # 'G' (The last item)
print(alphabet[-3:])    # ['E', 'F', 'G'] (The last three items)

# Stepping (every other item)
print(alphabet[0:7:2])  # ['A', 'C', 'E', 'G']
```

## Common List Methods Summary

| Method | Description | Example |
| ------ | ----------- | ------- |
| `.append(x)` | Adds an item to the end of the list | `items.append("apple")` |
| `.insert(i, x)` | Inserts an item at a specific index `i` | `items.insert(0, "first")` |
| `.remove(x)` | Removes the first matching value `x` | `items.remove("apple")` |
| `.pop()` | Removes and returns the last item (or index `i`) | `last = items.pop()` |
| `.sort()` | Sorts the list in place | `nums.sort()` |
| `len(list)` | Returns the total number of items | `len(items)` |
