# Third Year Physics Laboratory Portfolio

Experimental datasets, Jupyter notebooks, Python analysis scripts, and plots for third-year undergraduate physics practicals.

> **Interactive Dashboard:** Open [`physics_labs_visualizer.html`](./physics_labs_visualizer.html) in any browser to explore interactive plots, regression fits, and data tables for all four experiments.

## Contents

### 1. `band_gap/` — Semiconductor Band Gap
- `bandgap.csv`: Collector current ($I_c$) vs temperature ($T$ from 318 K to 348 K).
- `bandgap.ipynb`: Linear least-squares regression of $\log_{10}(I_c)$ vs $1000/T$ ($m = -1.9068 \pm 0.0835$).

### 2. `gm_counter_background/` — G-M Counter Background & Linear Absorption
- **Practical 3 (`scripts/practical3_absorption.py`)**: Linear absorption coefficient ($\mu$) of radiation through varying absorber thicknesses (`data/absorption_data.csv`).
- **Practical 24 (`scripts/practical24_background.py`)**: Directional background radiation statistics across 6 orientations (`data/data.csv`) and pooled Gaussian PDF fit.
- See [`gm_counter_background/README.md`](./gm_counter_background/README.md) for usage instructions.

### 3. `inverse_square/` — G-M Counter Plateau & Inverse Square Law
- `inverse_square.csv`: G-M counter operating voltage characteristic curve (350 V – 800 V).
- `inverse_square1.csv`: Count rate vs distance ($r = 2\text{–}9$) for inverse-square law verification.
- `inverse_square.ipynb`: Plateau identification, background subtraction, and linear regression of net count rate vs $1/r^2$ ($R^2 = 0.9928$).

### 4. `zener_diode/` — Zener Diode Voltage Regulation
- `zener_diode.csv`: Line regulation sweep ($V_{\text{in}} = 0\text{–}12\text{ V}$).
- `zener_diode_resistance.csv`: Load regulation sweep ($R_L = 0\text{–}4.5$).
- `zener_diode.ipynb` & `zener_lab_report.md`: Analysis, plots, and lab report.
