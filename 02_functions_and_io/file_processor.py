"""
FIle processing in Python
- File I/O (reading and writing)
- String manipulation
- Using functions for modularity
- Error handling for file operations
"""

import os

def count_words(text):
    """Counts the frequency of each word in the given text."""
    words = text.lower().split()
    word_counts = {}
    for word in words:
        # Clean word from punctuation
        word = word.strip('.,!?;:"()')
        if word:
            word_counts[word] = word_counts.get(word, 0) + 1
    return word_counts

def process_file(input_path, output_path):
    """Reads input file, counts words, and writes results to output file."""
    try:
        if not os.path.exists(input_path):
            print(f"Error: Input file '{input_path}' not found.")
            return

        with open(input_path, 'r') as f:
            content = f.read()

        counts = count_words(content)

        with open(output_path, 'w') as f:
            f.write("Word Frequency Analysis\n")
            f.write("=======================\n\n")
            for word, count in sorted(counts.items(), key=lambda x: x[1], reverse=True):
                f.write(f"{word}: {count}\n")

        print(f"Success! Analysis written to '{output_path}'.")

    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    # Create a sample input file for demonstration
    sample_input = "sample.txt"
    sample_output = "analysis_result.txt"

    with open(sample_input, 'w') as f:
        f.write("Hello WOrld, Python Learning Journey.Hi! This is where I am keeping all the code I am writing while learning Python. I am starting from the very basics and slowly trying to build bigger things.")

    print(f"Processing '{sample_input}'...")
    process_file(sample_input, sample_output)

if __name__ == "__main__":
    main()
