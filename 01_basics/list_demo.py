# list_demo.py
"""Demonstrates basic list operations in Python."""

# Create a list
fruits = ["apple", "banana", "cherry"]
print("Original list:", fruits)

# Append an item
fruits.append("date")
print("After append:", fruits)

# Insert at position
fruits.insert(1, "blueberry")
print("After insert:", fruits)

# Remove an item
fruits.remove("banana")
print("After remove:", fruits)

# List comprehension to uppercase
upper_fruits = [f.upper() for f in fruits]
print("Uppercase list:", upper_fruits)

# output:
# Original list: ['apple', 'banana', 'cherry']
# After append: ['apple', 'banana', 'cherry', 'date']
# After insert: ['apple', 'blueberry', 'banana', 'cherry', 'date']
# After remove: ['apple', 'blueberry', 'cherry', 'date']
# Uppercase list: ['APPLE', 'BLUEBERRY', 'CHERRY', 'DATE']