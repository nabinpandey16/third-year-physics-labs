import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# Set global plot style for publication quality
sns.set_theme(style="whitegrid", context="paper", font_scale=1.2)

def plot_directional_bar_chart(stats_df, save_path=None):
    """
    Plots a bar chart with error bars for directional data.
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Capitalize directions for the plot
    directions = stats_df['direction'].str.capitalize()
    means = stats_df['mean']
    std_errs = stats_df['std_err']
    
    # Bar plot
    ax.bar(directions, means, yerr=std_errs, capsize=5, 
           color='skyblue', edgecolor='black', alpha=0.8)
    
    ax.set_title('Background Radiation Across Different Directions', fontsize=16, fontweight='bold', pad=15)
    ax.set_ylabel('Average Counts per Interval', fontsize=14)
    ax.set_xlabel('Direction', fontsize=14)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()

def plot_histogram_with_gaussian(data, mu, std, save_path=None):
    """
    Plots a histogram of the given data overlaid with a Gaussian PDF.
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Plot the histogram
    # Density=True normalizes it so the area is 1
    counts, bins, patches = ax.hist(data, bins='auto', density=True, 
                                    alpha=0.6, color='coral', edgecolor='black', label='Experimental Data')
    
    # Plot the Gaussian fit
    x_range = np.linspace(min(data), max(data), 100)
    pdf = (1 / (std * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x_range - mu) / std)**2)
    
    ax.plot(x_range, pdf, 'k--', linewidth=2, label=f'Gaussian Fit\n$\mu={mu:.2f}$, $\sigma={std:.2f}$')
    
    ax.set_title('Distribution of Background Radiation Counts', fontsize=16, fontweight='bold', pad=15)
    ax.set_xlabel('Counts', fontsize=14)
    ax.set_ylabel('Probability Density', fontsize=14)
    ax.legend(loc='upper right', frameon=True, shadow=True)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()

def plot_linear_absorption(x, y, slope, intercept, r_value, save_path=None):
    """
    Plots the linear absorption regression line over the scatter data.
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Scatter plot of data points
    ax.scatter(x, y, color='darkblue', marker='o', s=50, label='Experimental ln(I)', zorder=3)
    
    # Best-fit line
    line_x = np.linspace(min(x), max(x), 100)
    line_y = slope * line_x + intercept
    ax.plot(line_x, line_y, color='red', linestyle='--', linewidth=2, 
            label=f'Best-fit line\ny = {slope:.4f}x + {intercept:.4f}\n$R^2 = {r_value**2:.4f}$', zorder=2)
    
    ax.set_title('Linear Absorption Coefficient ($\mu$) of Radiation', fontsize=16, fontweight='bold', pad=15)
    ax.set_xlabel('Thickness x (mm)', fontsize=14)
    ax.set_ylabel('$\ln(I)$', fontsize=14)
    
    # Calculate mu (absorption coefficient)
    mu_val = abs(slope)
    
    # Add text box with info
    props = dict(boxstyle='round', facecolor='wheat', alpha=0.5)
    textstr = '\n'.join((
        r'$\mu = %.4f$ mm$^{-1}$' % (mu_val, ),
        r'$I = I_0 e^{-\mu x}$'
    ))
    ax.text(0.05, 0.05, textstr, transform=ax.transAxes, fontsize=12,
            verticalalignment='bottom', bbox=props)

    ax.legend(loc='upper right', frameon=True, shadow=True)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()
