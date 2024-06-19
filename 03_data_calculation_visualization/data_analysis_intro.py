"""
Introduction to Scientific Computing
- Basic array operations using NumPy
- Simple data visualization using Matplotlib
- Vectorization vs. Loops performance awareness
"""

import numpy as np
import matplotlib.pyplot as plt
import time

def numpy_demo():
    print("\n--- NumPy Array Operations ---")
    a = np.array([1, 2, 3, 4, 5])
    b = np.array([10, 20, 30, 40, 50])
    
    print(f"Array A: {a}")
    print(f"Array B: {b}")
    
    # Vectorized addition
    print(f"A + B: {a + b}")
    
    # Mathematical functions
    print(f"Mean of A: {np.mean(a)}")
    print(f"Standard Deviation of B: {np.std(b):.2f}")

def plotting_demo():
    print("\n--- Matplotlib Plotting ---")
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    
    plt.figure(figsize=(8, 4))
    plt.plot(x, y, label='Sine Wave', color='blue', linewidth=2)
    plt.title("Simple Sine Wave Plot")
    plt.xlabel("X Axis")
    plt.ylabel("Y Axis")
    plt.grid(True)
    plt.legend()
    
    # Save the plot instead of showing it (for non-interactive environments)
    plt.savefig("sine_wave.png")
    print("Plot saved as 'sine_wave.png'")

def performance_comparison():
    print("\n--- Vectorization vs Loops ---")
    size = 1000000
    data = np.random.rand(size)
    
    # Using a loop
    start = time.time()
    loop_result = []
    for x in data:
        loop_result.append(x * 2)
    end = time.time()
    print(f"Loop time: {end - start:.4f} seconds")
    
    # Using vectorization
    start = time.time()
    vector_result = data * 2
    end = time.time()
    print(f"Vectorized time: {end - start:.4f} seconds")

    # --- Vectorization vs Loops ---
    # Loop time: 0.2118 seconds
    # Vectorized time: 0.0000 seconds
    # oho vectorization is much faster than loops

def main():
    print("Exploring Scientific Python Libraries")
    
    choice = input("Enter demo to run (numpy/performance/plotting/all): ").lower()
    
    match choice:
        case "numpy":
            numpy_demo()
        case "performance":
            performance_comparison()
        case "plotting":
            plotting_demo()
        case "all":
            numpy_demo()
            performance_comparison()
            plotting_demo()
        case _:  # default case
            print("Invalid choice. Please enter numpy, performance, plotting, or all.")

if __name__ == "__main__":
    main()