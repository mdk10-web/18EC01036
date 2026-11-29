import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load the MOSFET ID-VGS transfer sweep data
df = pd.read_csv("Electrical Data/MOSFET_ID_VGS.csv")

# Create a 1x2 subplot figure (Transfer characteristics + Transconductance gm)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

print("Peak Transconductance (g_m) Summary:")
for vds, group in df.groupby("V_DS (V)"):
    group_sorted = group.sort_values("V_GS (V)")
    vgs = group_sorted["V_GS (V)"].to_numpy()
    id_ma = group_sorted["I_D (mA)"].to_numpy()

    # gm = d(ID)/d(VGS) in mA/V = mS (millisiemens)
    gm_ms = np.gradient(id_ma, vgs)

    label_str = f"$V_{{DS}} = {vds}\\,\\mathrm{{V}}$"

    # Left subplot: Transfer characteristics (ID vs VGS)
    ax1.plot(vgs, id_ma, marker="o", markersize=4, linewidth=1.8, label=label_str)

    # Right subplot: Transconductance (gm vs VGS)
    ax2.plot(vgs, gm_ms, marker="s", markersize=4, linewidth=1.8, label=label_str)

    # Report peak gm and the VGS where it occurs
    peak_idx = np.argmax(gm_ms)
    print(f"  V_DS = {vds:.1f} V -> Peak g_m = {gm_ms[peak_idx]:.4f} mS at V_GS = {vgs[peak_idx]:.1f} V")

# Configure Left Subplot
ax1.set_title("Transfer Characteristics ($I_D$ vs. $V_{GS}$)")
ax1.set_xlabel("Gate-Source Voltage, $V_{GS}$ (V)")
ax1.set_ylabel("Drain Current, $I_D$ (mA)")
ax1.legend(title="Drain Voltage")
ax1.grid(True, linestyle="--", alpha=0.7)

# Configure Right Subplot
ax2.set_title("Transconductance ($g_m$ vs. $V_{GS}$)")
ax2.set_xlabel("Gate-Source Voltage, $V_{GS}$ (V)")
ax2.set_ylabel("Transconductance, $g_m$ (mS)")
ax2.legend(title="Drain Voltage")
ax2.grid(True, linestyle="--", alpha=0.7)

plt.tight_layout()
plt.savefig("e9_mosfet_transconductance.png", dpi=300)
plt.show()