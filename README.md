Python 3.12.4
numpy 2.5.5
pandas: 3.1.1
matplotlib: 3.11.2
* 0b83bbd (HEAD -> main) Add setup verified message
* df47603 Format numpy version print label
* 42af262 Format Python version print label
* 7fd4f03 Add .gitignore to exclude logs, outputs, and editor files
* 36b49e1 (origin/main) Complete E1: verify Python 3.12 environment and record setup output
## Exercise E4: Merge Conflict Resolution
Kept `plt.xlabel("Independent Variable x")` from `main` to clearly define the mathematical role of the horizontal axis relative to $x^2$ and maintain consistency with the primary branch.

## Exercise E5: Round-Trip Commit Hash
`2676e8c`
## Exercise E6: Read and Inspect MOSFET Data
Loads `Electrical Data/MOSFET_ID_VDS.csv` and prints the column names, shape, and summary statistics:
```powershell
py e6_read_data.py
## Exercise E7: MOSFET Output Characteristics
Plots the family of $I_D$–$V_{DS}$ curves across four gate voltages and saves `e7_mosfet_output_characteristics.png` at 300 dpi:
```powershell
python e7_output_characteristics.py
## Exercise E8: Output Conductance and Output Resistance
Computes $g_d = \partial I_D / \partial V_{DS}$ using `np.gradient`, saves `e8_mosfet_output_conductance.png` at 300 dpi, and extracts $r_o = 1/g_d$ in saturation at $V_{GS} = 5.0\text{ V}$ ($g_d \approx 0.6700\text{ mS}$, **$r_o \approx 1.493\text{ k}\Omega$**):
```powershell
python e8_output_conductance.py
```
## Exercise E9: Transfer Characteristics and Transconductance
Plots $I_D$–$V_{GS}$ and $g_m = \partial I_D / \partial V_{GS}$ side-by-side using `plt.subplots`, saves `e9_mosfet_transconductance.png` at 300 dpi, and reports peak $g_m$ across $V_{DS}$ biases (**$12.7200\text{ mS}$** at $V_{DS} = 5.0\text{ V}$, $V_{GS} = 5.0\text{ V}$):
```powershell
python e9_transconductance.py
```
## Exercise E10: Threshold Voltage ($V_T$) Extraction
Extracts the MOSFET threshold voltage from the linear-region transfer curve ($V_{DS} = 0.1\text{ V}$) using linear extrapolation via `np.polyfit` ($x$-intercept $= 1.447\text{ V}$, **$V_T = 1.397\text{ V}$**), and saves `e10_threshold_extraction.png` at 300 dpi:
```powershell
python e10_threshold_extraction.py
## Exercise E11: Diode $I$–$V$ Characteristics Across Ambient Temperatures
Loads `Electrical Data/Diode_IV_Temperature.csv`, plots the forward $I$–$V$ characteristics across ambient temperatures ($0\,^\circ\mathrm{C}$ to $75\,^\circ\mathrm{C}$), and saves `e11_diode_iv_temperature.png` at 350 dpi:
```powershell
python e11_diode_characteristics.py
## Exercise E12: MOSFET $I_D$–$V_{DS}$ Using SPICE Level 1 and Level 3 Equations
Computes device parameters from process inputs ($t_{ox} = 10\text{ nm}$, $N_A = 10^{16}\text{ cm}^{-3}$, $Q_F = 10^{12}\text{ cm}^{-2}$, $W/L = 4/0.18\,\mu\mathrm{m}$, Al gate $\Phi_M = 4.1\text{ eV}$, $\mu_n = 400\text{ cm}^2/\text{V}\cdot\text{s}$, $V_{T0} \approx 0.151\text{ V}$) and plots $I_D$–$V_{DS}$ for $V_{GS} = 1, 2, 3\text{ V}$, saving `e12a_mosfet_spice_level1.png` and `e12b_mosfet_spice_level3.png` at 350 dpi:
```powershell
python e12_mosfet_spice_models.py