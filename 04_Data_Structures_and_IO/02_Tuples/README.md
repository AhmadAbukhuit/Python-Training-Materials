# Tuples: Immutable Sequential Data

A **tuple** is an ordered collection of items, just like a list, but it is created using parentheses `()`.

## Tuples (The Immutable Vault)

The critical difference between lists and tuples is that **tuples are immutable**. Once a tuple is created, its size and contents can never be changed. You cannot append to it, remove from it, or reassign its elements.

```python
# Creating a tuple representing database connection credentials
db_config = ("localhost", 5432, "admin_user")

# Accessing elements (0-based indexing & slicing work just like lists)
print(db_config[0])   # Outputs: "localhost"
print(db_config[-1])  # Outputs: "admin_user"

# Attempting to mutate a tuple will crash your program:
# db_config[1] = 8080  <-- TypeError: 'tuple' object does not support item assignment
```

> **Note on Single-Element Tuples:** To create a tuple with only one item, you must include a trailing comma: `single = ("only_one",)`. Without the comma, Python treats `("only_one")` as a regular string.

## Tuple Unpacking

One of the cleanest features of tuples is **unpacking**, which lets you assign each item in a tuple to its own variable in a single line:

```python
host, port, username = db_config
print(f"Connecting to {host}:{port} as {username}")
```

## Why Use Tuples If Lists Do More?

1. **Safety:** If you pass a tuple into a function, you are guaranteed that the function cannot accidentally alter your data.
2. **Performance:** Because Python knows a tuple will never change size, it optimizes them in memory. Tuples are slightly faster and use less memory than lists.
3. **Dictionary Keys:** As you will see in the **Dictionaries** topic, you can use a tuple as a key in a dictionary, whereas you cannot use a list.

## Lists vs. Tuples Comparison Summary

| Feature | List `[]` | Tuple `()` |
| ------- | --------- | ---------- |
| Mutability | Mutable (can change) | Immutable (locked) |
| Methods | Many (`append`, `remove`, `sort`) | Few (`count`, `index`) |
| Best Used For | Dynamic data (user inputs, queues) | Fixed data (coordinates, settings) |
| Memory | Heavier | Lighter |
