import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load the MOSFET ID-VDS sweep data
df = pd.read_csv("Electrical Data/MOSFET_ID_VDS.csv")

plt.figure(figsize=(8, 5))

# Compute and plot output conductance gd = d(ID)/d(VDS) for each V_GS
for vgs, group in df.groupby("V_GS (V)"):
    group_sorted = group.sort_values("V_DS (V)")
    vds = group_sorted["V_DS (V)"].to_numpy()
    id_ma = group_sorted["I_D (mA)"].to_numpy()

    # np.gradient computes d(ID)/d(VDS) in mA/V = mS (millisiemens)
    gd_ms = np.gradient(id_ma, vds)

    plt.plot(
        vds,
        gd_ms,
        marker="o",
        markersize=4,
        linewidth=1.8,
        label=f"$V_{{GS}} = {vgs}\\,\\mathrm{{V}}$"
    )

plt.title("MOSFET Output Conductance ($g_d$ vs. $V_{DS}$)")
plt.xlabel("Drain-Source Voltage, $V_{DS}$ (V)")
plt.ylabel("Output Conductance, $g_d$ (mS)")
plt.legend(title="Gate Voltage")
plt.grid(True, linestyle="--", alpha=0.7)
plt.tight_layout()
plt.savefig("e8_mosfet_output_conductance.png", dpi=300)

# Extract saturation ro = 1/gd at highest V_GS (5.0 V)
vgs_max = df["V_GS (V)"].max()
top_group = df[df["V_GS (V)"] == vgs_max].sort_values("V_DS (V)")
vds_top = top_group["V_DS (V)"].to_numpy()
id_top = top_group["I_D (mA)"].to_numpy()
gd_top_ms = np.gradient(id_top, vds_top)

# Saturation region (V_DS >= 3.5 V for V_GS = 5.0 V)
sat_mask = vds_top >= 3.5
gd_sat_mean = np.mean(gd_top_ms[sat_mask])
ro_kohm = 1.0 / gd_sat_mean  # 1 / mS = kOhm

print(f"Highest V_GS = {vgs_max} V")
for v, g in zip(vds_top[sat_mask], gd_top_ms[sat_mask]):
    print(f"  V_DS = {v:.1f} V -> g_d = {g:.4f} mS, r_o = {1.0/g:.3f} kOhm")

print(f"\nAverage saturation g_d (V_DS >= 3.5 V) = {gd_sat_mean:.4f} mS")
print(f"Output resistance in saturation, r_o = {ro_kohm:.3f} kOhm")

plt.show()