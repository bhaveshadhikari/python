"""
Weather Data Analysis with Pandas
- Loading tabular data (CSV) using Pandas
- Basic data cleaning and exploration
- Descriptive statistics
"""

import pandas as pd
import os

def create_sample_csv(filename):
    # dummy dataset
    data = {
        'Date': ['2023-01-01', '2023-01-02', '2023-01-03', '2023-01-04', '2023-01-05'],
        'City': ['Biratnagar', 'Biratnagar', 'Biratnagar', 'Biratnagar', 'Biratnagar'],
        'Temp_C': [12, 15, 17, 9, 13],
        'Humidity': [80, 75, 90, 85, 70]
    }
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print(f"Sample data created: {filename}")

def analyze_weather(filename):
    # Loads and analyzes weather data.
    if not os.path.exists(filename):
        print(f"Error: {filename} not found.")
        return

    # Load data
    df = pd.read_csv(filename)
    
    print("\n--- Data Overview ---")
    print(df.head())
    
    print("\n--- Descriptive Statistics ---")
    print(df.describe())
    
    # Filtering data
    cold_days = df[df['Temp_C'] < 15]
    print("\n--- Cold Days (Temp < 15) ---")
    print(cold_days)
    
    # Calculating average humidity
    avg_humidity = df['Humidity'].mean()
    print(f"\nAverage Humidity: {avg_humidity}%")

def main():
    csv_file = "weather_data.csv"
    create_sample_csv(csv_file)
    analyze_weather(csv_file)

if __name__ == "__main__":
    main()
