# Physics Laboratory Data Analysis Portfolio

This repository contains Python-based data processing and visualization scripts for two nuclear physics experiments using a Geiger-Müller (G-M) counter. The objective is to demonstrate proficiency in experimental data analysis, statistical modeling, and generating publication-quality visualizations using modern data science libraries.

## Experiments

### 1. Practical 3: Linear Absorption Coefficient 
The absorption of beta/gamma radiation through matter follows an exponential decay law: 
\[ I = I_0 e^{-\mu x} \]
where \(I\) is the transmitted intensity, \(I_0\) is the initial intensity, \(x\) is the absorber thickness, and \(\mu\) is the linear absorption coefficient.

**Methodology:**
- By taking the natural logarithm, the relationship is linearized: \(\ln(I) = -\mu x + \ln(I_0)\)
- The script performs ordinary least squares (OLS) linear regression to calculate \(\mu\) and its standard error.
- Generates a scatter plot of experimental \( \ln(I) \) vs \( x \) overlaid with the best-fit regression line.

### 2. Practical 24: Background Radiation Statistics
Analysis of natural background radiation measured across different spatial directions (North, South, East, West, Up, Down).

**Methodology:**
- Computes sample statistics: Mean, Standard Deviation, and Standard Error for count rates in each specific direction.
- Evaluates the overarching probability distribution of the pooled background radiation counts.
- Generates a directional bar chart with error bars.
- Generates a histogram fitted with a theoretical Gaussian probability density function (PDF).

## Repository Structure

```text
├── data/
│   ├── data.csv                # Raw directional background data
│   └── absorption_data.csv     # Thickness and counts data
├── src/
│   ├── data_processing.py      # Statistical and regression models
│   └── visualization.py        # Matplotlib/Seaborn plotting routines
├── scripts/
│   ├── practical3_absorption.py # Main execution script for Practical 3
│   └── practical24_background.py# Main execution script for Practical 24
├── output/                     # Generated High-Resolution Plots
├── requirements.txt
└── README.md
```

## Running the Analyses

**1. Install Dependencies**
```bash
pip install -r requirements.txt
```

**2. Execute Scripts**
From the root of the repository, run:
```bash
python scripts/practical3_absorption.py
python scripts/practical24_background.py
```

The resulting high-quality plots will be saved to the `output/` directory as `.png` files.

---
*Created as part of an advanced Physics Data Analysis portfolio.*
