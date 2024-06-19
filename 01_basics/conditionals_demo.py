# conditionals_demo.py
"""Demonstrates if-elif-else statements in Python."""

x = 10
if x > 0:
    print("x is positive")
elif x == 0:
    print("x is zero")
else:
    print("x is negative")

# Ternary expression
result = "even" if x % 2 == 0 else "odd"
print(f"x is {result}")
