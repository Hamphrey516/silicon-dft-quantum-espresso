from pathlib import Path
import re
import csv
import matplotlib.pyplot as plt

root = Path(".")
meshes = [4, 6, 8, 10, 12]
results = []

for k in meshes:
    output = root / "outputs/convergence/k-points" / f"Si_k{k}.out"
    content = output.read_text()

    match = re.search(
        r"!\s+total energy\s+=\s+([-+]?\d+\.\d+)\s+Ry",
        content
    )

    if not match:
        raise ValueError(f"Could not extract energy from {output}")

    results.append((k, float(match.group(1))))

reference_energy = results[-1][1]
ry_to_mev = 13605.693122994

processed = []
for k, energy in results:
    delta = abs(energy - reference_energy) * ry_to_mev / 2
    processed.append((k, energy, delta))

# Save processed data
csv_path = root / "data/processed/kpoint_convergence.csv"

with csv_path.open("w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "kpoint_mesh",
        "total_energy_Ry",
        "energy_difference_meV_per_atom"
    ])
    writer.writerows(processed)

# Plot convergence
x = [f"{k}x{k}x{k}" for k, _, _ in processed]
y = [delta for _, _, delta in processed]

plt.figure(figsize=(8, 5))
plt.plot(x, y, marker="o")
plt.xlabel("K-point mesh")
plt.ylabel("Absolute energy difference (meV/atom)")
plt.title("Silicon: K-point Convergence")
plt.grid(True, alpha=0.3)
plt.tight_layout()

figure_path = root / "figures/convergence/kpoint_convergence.png"
plt.savefig(figure_path, dpi=300, bbox_inches="tight")
plt.show()

print(f"Data saved: {csv_path}")
print(f"Figure saved: {figure_path}")
