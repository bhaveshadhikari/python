"""
Python Data Structures Demo
---------------------------
This script explores basic Python data structures:
- Lists: Ordered, mutable collections
- Dictionaries: Key-value pairs
- Sets: Unique elements
- Tuples: Immutable sequences
"""

def list_demo():
    print("\n--- List Operations ---")
    fruits = ["apple", "banana", "cherry"]
    fruits.append("date")
    print(f"Fruits: {fruits}")
    print(f"First fruit: {fruits[0]}")
    
    # List comprehension
    upper_fruits = [f.upper() for f in fruits]
    print(f"Uppercase fruits: {upper_fruits}")

def dict_demo():
    print("\n--- Dictionary Operations ---")
    student = {
        "name": "Alex",
        "age": 21,
        "courses": ["Math", "CS"]
    }
    print(f"Student: {student}")
    print(f"Name: {student['name']}")
    
    # Adding a new key
    student["graduated"] = False
    print(f"Updated Student: {student}")

def set_and_tuple_demo():
    print("\n--- Set and Tuple Operations ---")
    # Set (unique elements)
    numbers = {1, 2, 2, 3, 4, 4, 5}
    print(f"Unique numbers (Set): {numbers}")
    
    # Tuple (immutable)
    coordinates = (10.0, 20.0)
    print(f"Coordinates (Tuple): {coordinates}")

def main():
    print("Exploring Python Data Structures")
    list_demo()
    dict_demo()
    set_and_tuple_demo()

if __name__ == "__main__":
    main()


# output:
# Exploring Python Data Structures
# 
# --- List Operations ---
# Fruits: ['apple', 'banana', 'cherry', 'date']
# First fruit: apple
# Uppercase fruits: ['APPLE', 'BANANA', 'CHERRY', 'DATE']
# 
# --- Dictionary Operations ---
# Student: {'name': 'Alex', 'age': 21, 'courses': ['Math', 'CS'], 'graduated': False}
# Name: Alex
# Updated Student: {'name': 'Alex', 'age': 21, 'courses': ['Math', 'CS'], 'graduated': False}
# 
# --- Set and Tuple Operations ---
# Unique numbers (Set): {1, 2, 3, 4, 5}
# Coordinates (Tuple): (10.0, 20.0)
