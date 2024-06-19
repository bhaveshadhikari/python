"""
Geometry Utilities:
- Function definitions with parameters and return values
- Docstrings for documentation
- Reusable utility functions
"""

import math

def calculate_circle_area(radius):
    """Calculates the area of a circle given its radius."""
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return math.pi * (radius ** 2)

def calculate_rectangle_area(length, width):
    """Calculates the area of a rectangle."""
    if length < 0 or width < 0:
        raise ValueError("Dimensions cannot be negative.")
    return length * width

def calculate_triangle_area(base, height):
    """Calculates the area of a triangle."""
    if base < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative.")
    return 0.5 * base * height

def main():
    print("--- Geometry Utilities Demo ---")
    
    r = 5
    print(f"Circle area (r={r}): {calculate_circle_area(r):.2f}")
    
    l, w = 10, 4
    print(f"Rectangle area ({l}x{w}): {calculate_rectangle_area(l, w)}")
    
    b, h = 6, 8
    print(f"Triangle area (base={b}, height={h}): {calculate_triangle_area(b, h)}")

if __name__ == "__main__":
    main()

# output:
# --- Geometry Utilities Demo ---
# Circle area (r=5): 78.54
# Rectangle area (10x4): 40
# Triangle area (base=6, height=8): 24.0