import sys
import os
import pandas as pd
import numpy as np

# Adjust path to import from src/
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.data_processing import compute_linear_regression
from src.visualization import plot_linear_absorption

def main():
    print("--- Practical 3: Linear Absorption Coefficient Analysis ---")
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'absorption_data.csv')
    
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

    # Check columns
    if 'thickness_mm' not in df.columns or 'counts' not in df.columns:
        print("Data must contain 'thickness_mm' and 'counts' columns.")
        return

    print("Data loaded successfully. Preview:")
    print(df.head())
    
    # 1. Processing: Calculate natural log of counts
    # Using I = I_0 e^(-mu * x)  => ln(I) = -mu * x + ln(I_0)
    df['ln_counts'] = np.log(df['counts'])
    
    print("\nPerforming Linear Regression on ln(counts) vs thickness...")
    x = df['thickness_mm'].values
    y = df['ln_counts'].values
    
    slope, intercept, r_value, std_err = compute_linear_regression(x, y)
    
    mu_val = abs(slope)
    print(f"Regression completed.")
    print(f"Slope (m) \t\t= {slope:.5f}")
    print(f"Intercept (c) \t\t= {intercept:.5f}")
    print(f"R-squared (R^2) \t= {r_value**2:.5f}")
    print(f"Standard Error \t\t= {std_err:.5f}")
    print(f"\nCalculated Linear Absorption Coefficient (mu) = {mu_val:.5f} mm^-1")
    
    # 2. Visualization
    out_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(out_dir, exist_ok=True)
    
    plot_path = os.path.join(out_dir, 'practical3_linear_absorption.png')
    plot_linear_absorption(x, y, slope, intercept, r_value, save_path=plot_path)
    
    print(f"\nSaved linear absorption plot to {plot_path}")
    print("--- Analysis Complete ---")

if __name__ == '__main__':
    main()
