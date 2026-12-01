from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

# Input datasets
original_file = Path("outputs/dos/Si_dos.dat")
broadened_file = Path("outputs/dos/Si_dos_005.dat")

# Output figure
figure_file = Path(
    "figures/electronic_structure/Si_DOS_broadening_comparison.png"
)

# Reference energies from the band-structure calculation
vbm = 6.0116
cbm = 6.6189
band_gap = cbm - vbm


def load_dos(filename):
    data = np.loadtxt(filename, comments="#")

    energy = data[:, 0] - vbm
    dos = data[:, 1]

    return energy, dos


energy_original, dos_original = load_dos(original_file)
energy_broadened, dos_broadened = load_dos(broadened_file)

plt.figure(figsize=(10, 6))

plt.plot(
    energy_original,
    dos_original,
    linewidth=1.0,
    alpha=0.75,
    label="Gaussian broadening: 0.01 eV"
)

plt.plot(
    energy_broadened,
    dos_broadened,
    linewidth=1.4,
    label="Gaussian broadening: 0.05 eV"
)

# Mark the band edges
plt.axvline(0, color="black", linestyle="--", linewidth=1.0,
            label="VBM")

plt.axvline(band_gap, color="black", linestyle=":", linewidth=1.2,
            label=f"CBM (gap = {band_gap:.4f} eV)")

# Shade the band-gap interval
plt.axvspan(0, band_gap, color="grey", alpha=0.15)

plt.xlabel("Energy relative to VBM (eV)")
plt.ylabel("Density of States (states/eV)")
plt.title("Silicon Density of States: Broadening Comparison")

plt.xlim(-8, 8)
plt.ylim(bottom=0)

plt.legend()
plt.grid(alpha=0.25)
plt.tight_layout()

figure_file.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(figure_file, dpi=300, bbox_inches="tight")

print(f"VBM reference: {vbm:.4f} eV")
print(f"CBM: {cbm:.4f} eV")
print(f"Band gap along sampled path: {band_gap:.4f} eV")
print(f"Figure saved to: {figure_file}")
