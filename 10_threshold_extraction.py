import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load ID-VGS transfer data and filter for linear-region drain bias (V_DS = 0.1 V)
df = pd.read_csv("Electrical Data/MOSFET_ID_VGS.csv")
vds_target = 0.1
lin_df = df[df["V_DS (V)"] == vds_target].sort_values("V_GS (V)")

vgs = lin_df["V_GS (V)"].to_numpy()
id_ma = lin_df["I_D (mA)"].to_numpy()

# Select the strong-inversion linear region where gm is at its maximum (V_GS >= 2.0 V)
mask = vgs >= 2.0
vgs_fit = vgs[mask]
id_fit = id_ma[mask]

# Linear regression using np.polyfit: I_D = slope * V_GS + intercept
slope, intercept = np.polyfit(vgs_fit, id_fit, 1)

# Extrapolated x-intercept (I_D = 0) and threshold voltage V_T
vgs_intercept = -intercept / slope
vt_extracted = vgs_intercept - (vds_target / 2.0)

print(f"Linear Fit (V_DS = {vds_target} V): I_D = {slope:.4f} * V_GS + ({intercept:.4f})")
print(f"Extrapolated V_GS intercept (I_D = 0): {vgs_intercept:.4f} V")
print(f"Extracted Threshold Voltage (V_T = V_GS0 - V_DS/2): {vt_extracted:.4f} V")

# Plot ID-VGS data and extrapolated tangent line
vgs_line = np.linspace(vgs_intercept - 0.2, vgs.max(), 100)
id_line = slope * vgs_line + intercept

plt.figure(figsize=(8, 5))
plt.plot(vgs, id_ma, "o-", linewidth=2, markersize=6, label=f"Measured $I_D$ ($V_{{DS}} = {vds_target}\\,\\mathrm{{V}}$)")
plt.plot(vgs_line, id_line, "--", color="crimson", linewidth=1.8, label=f"Linear Fit ($g_{{m,\\max}} = {slope:.2f}\\,\\mathrm{{mS}}$)")
plt.axhline(0, color="black", linewidth=0.9)
plt.scatter([vgs_intercept], [0], color="crimson", edgecolor="black", s=90, zorder=5,
            label=f"$x$-intercept = {vgs_intercept:.3f} V ($V_T = {vt_extracted:.3f}$ V)")

plt.title("Threshold Voltage ($V_T$) Extraction via Linear Extrapolation")
plt.xlabel("Gate-Source Voltage, $V_{GS}$ (V)")
plt.ylabel("Drain Current, $I_D$ (mA)")
plt.ylim(-0.15, id_ma.max() * 1.15)
plt.legend()
plt.grid(True, linestyle="--", alpha=0.7)
plt.tight_layout()
plt.savefig("e10_threshold_extraction.png", dpi=300)
plt.show()