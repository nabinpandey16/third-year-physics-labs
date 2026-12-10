import sys
import os
import pandas as pd
import numpy as np

# Adjust path to import from src/
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.data_processing import process_directional_data, fit_gaussian
from src.visualization import plot_directional_bar_chart, plot_histogram_with_gaussian

def main():
    print("--- Practical 24: Background Radiation Analysis ---")
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'data.csv')
    
    if not os.path.exists(data_path):
        print(f"Error: Could not find data file at {data_path}")
        return
        
    print(f"Loading data from {data_path}...")
    try:
        # Load the CSV.
        df = pd.read_csv(data_path)
    except Exception as e:
        print(f"Failed to load data: {e}")
        return

    # 1. Process directional data
    print("Calculating statistics (Mean, Std Dev, Std Err) for all directions...")
    stats_df = process_directional_data(df)
    
    print("\nStatistical Summary:")
    print(stats_df.to_string(index=False))
    
    # Visualization 1: Directional Bar Chart
    out_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(out_dir, exist_ok=True)
    
    bar_chart_path = os.path.join(out_dir, 'practical24_directional_bar.png')
    plot_directional_bar_chart(stats_df, save_path=bar_chart_path)
    print(f"\nSaved directional bar chart to {bar_chart_path}")
    
    # 2. Compile database into a single set for Gaussian distribution
    print("\nCompiling full dataset for Gaussian distribution analysis...")
    
    all_data = []
    for col in df.columns:
        all_data.extend(df[col].dropna().values)
    
    all_data = np.array(all_data)
    
    print(f"Total data points collected: {len(all_data)}")
    
    mu, std, _ = fit_gaussian(all_data)
    print(f"Gaussian Fit Parameters: Mean (mu) = {mu:.2f}, Standard Deviation (sigma) = {std:.2f}")
    
    # Visualization 2: Histogram with Gaussian
    histogram_path = os.path.join(out_dir, 'practical24_gaussian_dist.png')
    plot_histogram_with_gaussian(all_data, mu, std, save_path=histogram_path)
    print(f"Saved histogram and Gaussian fit to {histogram_path}")
    
    print("--- Analysis Complete ---")

if __name__ == '__main__':
    main()
