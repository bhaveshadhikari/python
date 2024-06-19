# loops_demo.py
"""Demonstrates for and while loops in Python."""

# For loop over a range
print("For loop over range 0-4:")
for i in range(5):
    print(i, end=' ')
print("\n")

# For loop over a list
fruits = ["apple", "banana", "cherry"]
print("Iterating over list:")
for fruit in fruits:
    print(f"- {fruit}")
print()

# While loop counting down
count = 3
print("While loop counting down:")
while count > 0:
    print(count)
    count -= 1
print("Done!")


# output:
# For loop over range 0-4:
# 0 1 2 3 4 
# 
# Iterating over list:
# - apple
# - banana
# - cherry
# 
# While loop counting down:
# 3
# 2
# 1
# Done!
