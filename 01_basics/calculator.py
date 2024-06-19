"""
Simple Calculator Script
------------------------
This script demonstrates basic Python constructs:
- Variables and data types
- Input/Output
- Conditionals (if-elif-else)
- Loops (while)
- Basic arithmetic operations
"""

def main():
    print("--- Simple Python Calculator ---")
    print("Type 'exit' to quit.")

    while True:
        try:
            user_input = input("\nEnter operation (e.g., 10 + 5) or 'exit': ").strip()
            
            if user_input.lower() == 'exit':
                print("Goodbye!")
                break

            # Basic parsing
            parts = user_input.split()
            if len(parts) != 3:
                print("Invalid format. Please use: <number> <operator> <number>")
                continue

            num1 = float(parts[0])
            operator = parts[1]
            num2 = float(parts[2])

            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    print("Error: Division by zero is not allowed.")
                    continue
                result = num1 / num2
            else:
                print(f"Unknown operator: {operator}")
                continue

            print(f"Result: {result}")

        except ValueError:
            print("Error: Please enter valid numbers.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()


# output:
# --- Simple Python Calculator ---
# Type 'exit' to quit.

# Enter operation (e.g., 10 + 5) or 'exit': 10 + 5
# Result: 15.0

# Enter operation (e.g., 10 + 5) or 'exit': 10 - 5
# Result: 5.0

# Enter operation (e.g., 10 + 5) or 'exit': 10 * 5
# Result: 50.0

# Enter operation (e.g., 10 + 5) or 'exit': 10 / 5
# Result: 2.0

# Enter operation (e.g., 10 + 5) or 'exit': exit
# Goodbye!
