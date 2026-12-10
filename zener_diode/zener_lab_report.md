# Zener Diode — Voltage Regulation Study
*Generated: 2025-11-19 09:34:56*

## 1. Files used
- Voltage sweep data: `C:\Users\LENOVO\Desktop\third year\zener_diode\zener_diode.csv`
- Load-resistance sweep data: `C:\Users\LENOVO\Desktop\third year\zener_diode\zener_diode_resistance.csv`

## 2. Plots
![Vout vs Vin](./vout_vs_vin.png)
![Vout vs Load Resistance](./vout_vs_load_resistance.png)

## 3. Calculations & Results
### Line regulation (from V_in sweep)
- Vout_max = 7.100000 V
- Vout_min = 0.000000 V
- ΔVout = Vout_max - Vout_min = 7.100000 V
- Vin range: 0.000000 V to 12.000000 V (ΔVin = 12.000000 V)
- Mean Vout = 4.638462 V (std = 2.574406 V)
- Line regulation (percent) = (ΔVout / mean Vout) * 100 = 153.067993 %
- Line regulation (V change per V in) = ΔVout / ΔVin = 0.591667 V/V
- Line regulation (percent per volt) = 12.755666 %/V

### Load regulation (from load resistance sweep)
- Vout @ R_min (0.0 Ω) = 0.000000 V  (considered full-load)
- Vout @ R_max (4.5 Ω) = 7.400000 V  (considered no-load)
- ΔVout (no-load - full-load) = 7.400000 V
- Load regulation (percent, vs full-load) = (ΔVout / Vout_full_load) * 100 = nan %
- Approx V change per decade of R (from fit) = nan V/decade

## 4. Observations (write your lab observations here)
- The Zener maintains approximately constant Vout across the tested Vin range (see Vout vs Vin plot).
- The output voltage changes by ΔVout across input variation; compute regulation percentage above.
- The Vout vs load resistance plot shows how Vout deviates when the load current increases (low R).

## 5. Conclusions (fill in after inspecting the plots)
- e.g., The Zener diode provides acceptable regulation for [Vin range], with load regulation of X% across tested loads.

## 6. Appendix: raw data previews
### Voltage sweep (first 6 rows)
|   V_in |   V_out |
|-------:|--------:|
|      0 |     0   |
|      1 |     0.9 |
|      2 |     1.8 |
|      3 |     2.8 |
|      4 |     3.6 |
|      5 |     4.5 |

### Load-resistance sweep (first 6 rows)
|   load_resistance |   output_voltage |
|------------------:|-----------------:|
|               0   |              0   |
|               0.5 |              3.5 |
|               1   |              5   |
|               1.5 |              6   |
|               2   |              6.7 |
|               2.5 |              7.1 |
