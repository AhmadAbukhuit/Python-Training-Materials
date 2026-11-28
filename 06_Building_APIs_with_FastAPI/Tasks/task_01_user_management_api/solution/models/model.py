"""Data models and in-memory database for the User Management API."""

fake_database = {
    1: {"name": "Alice", "age": 30, "email": "alice@example.com", "role": "admin"},
    2: {"name": "Bob", "age": 25, "email": "bob@example.com", "role": "user"},
    3: {"name": "Charlie", "age": 35, "email": "charlie@example.com", "role": "user"},
}


class User:
    """Represents a user record."""

    id: int
    name: str
    age: int
    email: str
    role: str
