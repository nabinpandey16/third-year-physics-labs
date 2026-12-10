import numpy as np
import pandas as pd
from scipy.stats import norm
from scipy.optimize import curve_fit

def compute_statistics(data_series):
    """
    Compute basic statistics for a given pandas Series or 1D array.
    Returns a dictionary with mean, std_dev, and std_err.
    """
    n = len(data_series)
    mean = np.mean(data_series)
    # ddof=1 provides unbiased estimator for sample standard deviation
    std_dev = np.std(data_series, ddof=1)
    std_err = std_dev / np.sqrt(n) if n > 0 else 0
    
    return {
        'mean': mean,
        'std_dev': std_dev,
        'std_err': std_err,
        'count': n
    }

def process_directional_data(df):
    """
    Process a DataFrame containing directional background radiation data.
    Returns a DataFrame with statistics for each direction.
    """
    stats_list = []
    for col in df.columns:
        # Drop NaN values for each direction
        clean_data = df[col].dropna()
        stats = compute_statistics(clean_data)
        stats['direction'] = col
        stats_list.append(stats)
    
    return pd.DataFrame(stats_list)

def fit_gaussian(data):
    """
    Fit a Gaussian distribution to the data.
    Returns mean and standard deviation of the fit, and a probability density function.
    """
    # Fit a normal distribution to the data:
    mu, std = norm.fit(data)
    
    def gaussian_pdf(x):
        return norm.pdf(x, mu, std)
        
    return mu, std, gaussian_pdf

def compute_linear_regression(x, y):
    """
    Perform linear regression y = mx + c.
    Returns slope, intercept, r_value, p_value, std_err.
    """
    # Using numpy's polyfit as a simple approach, but scipy.stats.linregress gives more stats
    from scipy.stats import linregress
    slope, intercept, r_value, p_value, std_err = linregress(x, y)
    return slope, intercept, r_value, std_err
