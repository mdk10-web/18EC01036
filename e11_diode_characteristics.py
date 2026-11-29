import pandas as pd
import matplotlib.pyplot as plt

# Load diode I-V data across ambient temperatures
df = pd.read_csv("Electrical Data/Diode_IV_Temperature.csv")

temperatures = sorted(df["T (C)"].unique())
print(f"Ambient temperatures found (°C): {temperatures}")

plt.figure(figsize=(8, 5))

for temp in temperatures:
    subset = df[df["T (C)"] == temp].sort_values("V (V)")
    plt.plot(
        subset["V (V)"],
        subset["I (mA)"],
        marker="o",
        markersize=4,
        linewidth=2,
        label=f"$T = {temp}\\,^\\circ\\mathrm{{C}}$"
    )

plt.title("Diode $I$–$V$ Characteristics at Different Ambient Temperatures")
plt.xlabel("Forward Voltage, $V$ (V)")
plt.ylabel("Forward Current, $I$ (mA)")
plt.legend(title="Ambient Temperature")
plt.grid(True, linestyle="--", alpha=0.7)
plt.tight_layout()
plt.savefig("e11_diode_iv_temperature.png", dpi=350)
plt.show()