import pandas as pd
import matplotlib.pyplot as plt

# Load the MOSFET ID-VDS sweep data
df = pd.read_csv("Electrical Data/MOSFET_ID_VDS.csv")

plt.figure(figsize=(8, 5))

# Group by V_GS and plot ID vs VDS for each gate voltage
for vgs, group in df.groupby("V_GS (V)"):
    group_sorted = group.sort_values("V_DS (V)")
    plt.plot(
        group_sorted["V_DS (V)"],
        group_sorted["I_D (mA)"],
        marker="o",
        markersize=4,
        linewidth=1.8,
        label=f"$V_{{GS}} = {vgs}\\,\\mathrm{{V}}$"
    )

plt.title("MOSFET Output Characteristics ($I_D$ vs. $V_{DS}$)")
plt.xlabel("Drain-Source Voltage, $V_{DS}$ (V)")
plt.ylabel("Drain Current, $I_D$ (mA)")
plt.legend(title="Gate Voltage")
plt.grid(True, linestyle="--", alpha=0.7)
plt.tight_layout()

# Save at 300 dpi as required
plt.savefig("e7_mosfet_output_characteristics.png", dpi=300)
plt.show()