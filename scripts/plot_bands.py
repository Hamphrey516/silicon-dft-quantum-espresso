
import numpy as np
import matplotlib.pyplot as plt

filename = "outputs/bands/Si_bands.dat.gnu"

# Read the QE band data.
with open(filename) as f:
    content = f.read().strip()

blocks = content.split("\n\n")
bands = [np.loadtxt(block.splitlines()) for block in blocks]

print(f"Number of bands found: {len(bands)}")
print(f"K-points per band: {len(bands[0])}")

# Reciprocal-space distance along the band path.
k_distance = bands[0][:, 0]

# Four occupied and four unoccupied bands.
occupied = bands[:4]
unoccupied = bands[4:]

# Determine extrema along the sampled path.
vbm_band = max(occupied, key=lambda b: b[:, 1].max())
cbm_band = min(unoccupied, key=lambda b: b[:, 1].min())

vbm_index = np.argmax(vbm_band[:, 1])
cbm_index = np.argmin(cbm_band[:, 1])

vbm = vbm_band[vbm_index, 1]
cbm = cbm_band[cbm_index, 1]
gap = cbm - vbm

vbm_k = k_distance[vbm_index]
cbm_k = k_distance[cbm_index]

print(f"VBM: {vbm:.4f} eV")
print(f"CBM: {cbm:.4f} eV")
print(f"Band gap along sampled path: {gap:.4f} eV")
print(f"VBM path distance: {vbm_k:.4f}")
print(f"CBM path distance: {cbm_k:.4f}")

# High-symmetry points: 30 intervals per segment.
indices = [0, 30, 60, 90, 120, 150]
labels = [r"$\Gamma$", "X", "W", "K", r"$\Gamma$", "L"]
ticks = [k_distance[i] for i in indices]

# Create the figure.
fig, ax = plt.subplots(figsize=(10, 6))

# Plot all eight bands relative to the VBM.
for i, band in enumerate(bands):
    ax.plot(
        k_distance,
        band[:, 1] - vbm,
        color="black",
        linewidth=1.0,
        label="Electronic bands" if i == 0 else None
    )

# High-symmetry point separators.
for x in ticks:
    ax.axvline(x, color="gray", linewidth=0.7, alpha=0.6)

# VBM and CBM reference levels.
ax.axhline(
    0,
    color="red",
    linestyle="--",
    linewidth=1.0,
    label="VBM reference"
)

ax.axhline(
    gap,
    color="blue",
    linestyle=":",
    linewidth=1.0,
    label="CBM energy reference"
)

# Mark the actual band extrema.
ax.scatter(
    vbm_k, 0,
    color="red",
    edgecolor="white",
    linewidth=0.8,
    s=75,
    zorder=5,
    label="VBM"
)

ax.scatter(
    cbm_k, gap,
    color="blue",
    edgecolor="white",
    linewidth=0.8,
    s=75,
    zorder=5,
    label="CBM"
)

# Explain the indirect band gap.
ax.text(
    0.98, 0.96,
    f"Path gap = {gap:.4f} eV\n"
    r"VBM: $\Gamma$" "\n"
    "CBM: Along " r"$\Gamma$–X",
    transform=ax.transAxes,
    ha="right",
    va="top",
    fontsize=10,
    bbox=dict(
        boxstyle="round,pad=0.4",
        facecolor="white",
        edgecolor="gray",
        alpha=0.9
    )
)

# Axes and presentation.
ax.set_xticks(ticks)
ax.set_xticklabels(labels)
ax.set_xlim(k_distance[0], k_distance[-1])
ax.set_ylim(-14, 5)

ax.set_ylabel("Energy relative to VBM (eV)")
ax.set_xlabel("Wave-vector path")
ax.set_title("Electronic Band Structure of Silicon (PBE)")

ax.grid(axis="y", alpha=0.2)
ax.legend(loc="lower right", fontsize=8, frameon=True)

fig.tight_layout()

fig.savefig(
    "figures/bands/Si_band_structure.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
