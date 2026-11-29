import numpy as np
import matplotlib.pyplot as plt

# Physical constants (at T = 300 K)
q = 1.60217663e-19       # Elementary charge (C)
k = 1.380649e-23         # Boltzmann constant (J/K)
T = 300.0                # Ambient temperature (K)
Vt_th = k * T / q        # Thermal voltage (~0.02585 V)
eps_0 = 8.8541878e-14    # Vacuum permittivity (F/cm)
eps_si = 11.7 * eps_0    # Silicon permittivity (F/cm)
eps_ox = 3.9 * eps_0     # SiO2 permittivity (F/cm)
ni = 1.45e10             # Intrinsic carrier concentration in Si (cm^-3)

# Given MOSFET parameters (Exercise E12)
tox = 10e-7              # 10 nm in cm
NA = 1e16                # Substrate doping (cm^-3)
QF = 1e12                # Fixed oxide charge density (cm^-2)
W = 4.0                  # Channel width (um)
L = 0.18                 # Channel length (um)
mu_0 = 400.0             # Low-field electron mobility (cm^2 / V*s)
phi_m = 4.1              # Aluminum gate work function (eV)
chi_si = 4.05            # Silicon electron affinity (eV)
Eg = 1.12                # Silicon bandgap (eV)

# Derived threshold voltage parameters
Cox = eps_ox / tox                                      # Gate oxide capacitance per unit area (F/cm^2)
phi_f = Vt_th * np.log(NA / ni)                         # Bulk Fermi potential (V)
phi_s = chi_si + (Eg / 2.0) + phi_f                     # p-Si work function (eV)
phi_ms = phi_m - phi_s                                  # Metal-semiconductor work function difference (V)
Vfb = phi_ms - (q * QF) / Cox                           # Flat-band voltage (V)
gamma = np.sqrt(2.0 * q * eps_si * NA) / Cox            # Body-effect coefficient (V^0.5)
Vt0 = Vfb + 2.0 * phi_f + gamma * np.sqrt(2.0 * phi_f)  # Long-channel threshold voltage (V)

print(f"Cox   = {Cox:.4e} F/cm^2")
print(f"phi_f = {phi_f:.4f} V")
print(f"Vfb   = {Vfb:.4f} V")
print(f"gamma = {gamma:.4f} V^0.5")
print(f"Vt0   = {Vt0:.4f} V")

# Bias sweeps
vgs_values = [1.0, 2.0, 3.0]
vds = np.linspace(0.0, 4.0, 400)

# --- (a) SPICE Level 1 (Shichman-Hodges Model) ---
# Standard Level 1 parameters: LAMBDA = 0 (default unless specified)
lambda_l1 = 0.0

plt.figure(figsize=(8, 5))
for vgs in vgs_values:
    vov = vgs - Vt0
    id_l1 = np.zeros_like(vds)
    if vov > 0:
        lin = vds < vov
        sat = ~lin
        id_l1[lin] = mu_0 * Cox * (W / L) * (vov * vds[lin] - 0.5 * vds[lin]**2) * (1.0 + lambda_l1 * vds[lin])
        id_l1[sat] = 0.5 * mu_0 * Cox * (W / L) * (vov**2) * (1.0 + lambda_l1 * vds[sat])
    plt.plot(vds, id_l1 * 1e3, linewidth=2, label=f"$V_{{GS}} = {vgs:.0f}\\,\\mathrm{{V}}$")

plt.title("SPICE Level 1 MOSFET $I_D$–$V_{DS}$ Characteristics ($L = 0.18\\,\\mu\\mathrm{m}$)")
plt.xlabel("Drain-Source Voltage, $V_{DS}$ (V)")
plt.ylabel("Drain Current, $I_D$ (mA)")
plt.legend(title="Gate-Source Voltage")
plt.grid(True, linestyle="--", alpha=0.7)
plt.tight_layout()
plt.savefig("e12a_mosfet_spice_level1.png", dpi=350)
plt.show()

# --- (b) SPICE Level 3 (Semi-Empirical Short-Channel Model) ---
# Typical SPICE Level 3 short-channel mobility & velocity saturation parameters
theta = 0.15             # Gate-field mobility degradation factor (V^-1)
vmax = 1.0e7             # Carrier saturation velocity in Si (cm/s)
L_cm = L * 1e-4          # Channel length in cm (0.18 um = 1.8e-5 cm)
Fb = 1.0 + (gamma / (4.0 * np.sqrt(2.0 * phi_f)))  # Bulk-charge Taylor expansion factor

plt.figure(figsize=(8, 5))
for vgs in vgs_values:
    vov = vgs - Vt0
    id_l3 = np.zeros_like(vds)
    if vov > 0:
        # Gate-field degraded effective mobility
        mu_s = mu_0 / (1.0 + theta * vov)
        # Critical pinch-off / velocity-saturation drain voltage (Vdsat)
        vc = vmax * L_cm / mu_s
        v_norm = vov / Fb
        vdsat = v_norm + vc - np.sqrt(v_norm**2 + vc**2)

        # Effective Vds clamped at Vdsat in saturation
        vdeff = np.minimum(vds, vdsat)
        # Lateral-field velocity saturation mobility reduction
        mu_eff = mu_s / (1.0 + (mu_s * vdeff) / (vmax * L_cm))

        id_l3 = mu_eff * Cox * (W / L) * (vov - 0.5 * Fb * vdeff) * vdeff

    plt.plot(vds, id_l3 * 1e3, linewidth=2, label=f"$V_{{GS}} = {vgs:.0f}\\,\\mathrm{{V}}$")

plt.title("SPICE Level 3 MOSFET $I_D$–$V_{DS}$ Characteristics ($L = 0.18\\,\\mu\\mathrm{m}$)")
plt.xlabel("Drain-Source Voltage, $V_{DS}$ (V)")
plt.ylabel("Drain Current, $I_D$ (mA)")
plt.legend(title="Gate-Source Voltage")
plt.grid(True, linestyle="--", alpha=0.7)
plt.tight_layout()
plt.savefig("e12b_mosfet_spice_level3.png", dpi=350)
plt.show()