from pathlib import Path
import re
import csv
import matplotlib.pyplot as plt

root = Path(".")
cutoffs = [28, 32, 36, 40, 44, 48]
results = []

# Extract total energies directly from QE output files
for cutoff in cutoffs:
    output = root / "outputs/convergence/cutoffs" / f"Si_ecut{cutoff}.out"
    content = output.read_text()

    match = re.search(
        r"!\s+total energy\s+=\s+([-+]?\d+\.\d+)\s+Ry",
        content
    )

    if not match:
        raise ValueError(f"Could not extract energy from {output}")

    energy = float(match.group(1))
    results.append((cutoff, 4 * cutoff, energy))

# Calculate energy differences relative to the highest cutoff
reference_energy = results[-1][2]
ry_to_mev = 13605.693122994

processed = []
for cutoff, ecutrho, energy in results:
    delta = abs(energy - reference_energy) * ry_to_mev / 2
    processed.append((cutoff, ecutrho, energy, delta))

# Save processed data
csv_path = root / "data/processed/cutoff_convergence.csv"
with csv_path.open("w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "ecutwfc_Ry",
        "ecutrho_Ry",
        "total_energy_Ry",
        "energy_difference_meV_per_atom"
    ])
    writer.writerows(processed)

# Generate convergence plot
x = [row[0] for row in processed]
y = [row[3] for row in processed]

plt.figure(figsize=(8, 5))
plt.plot(x, y, marker="o")
plt.xlabel("Wavefunction cutoff (Ry)")
plt.ylabel("Absolute energy difference (meV/atom)")
plt.title("Silicon: Plane-Wave Cutoff Convergence")
plt.grid(True, alpha=0.3)
plt.tight_layout()

figure_path = root / "figures/convergence/cutoff_convergence.png"
plt.savefig(figure_path, dpi=300, bbox_inches="tight")
plt.show()

print(f"\nData saved: {csv_path}")
print(f"Figure saved: {figure_path}")
