# Silicon DFT: First-Principles Study of Crystalline Silicon

## Overview

This project investigates the structural and electronic properties of crystalline silicon using Density Functional Theory (DFT) and Quantum ESPRESSO 7.5.

The study follows a reproducible computational workflow, beginning with pseudopotential selection and numerical convergence testing, followed by structural optimisation and electronic-structure calculations.

The main objectives are to:

- Establish suitable plane-wave energy cutoffs and k-point sampling.
- Optimise the equilibrium crystal structure of silicon.
- Calculate the electronic density of states (DOS).
- Investigate the electronic band structure and estimate the band gap along a selected high-symmetry path.
- Document the computational methodology, numerical parameters and results for reproducibility.

## Computational Methods

Calculations were performed using Quantum ESPRESSO 7.5 within Density Functional Theory.

| Parameter | Setting |
|---|---|
| Material | Crystalline silicon |
| Crystal structure | Diamond cubic |
| Unit cell | Primitive cell (2 Si atoms) |
| Exchange-correlation functional | PBE |
| Pseudopotential | PseudoDojo ONCVPSP |
| Pseudopotential type | Norm-conserving |
| Relativistic treatment | Scalar-relativistic |
| Plane-wave cutoff | 40 Ry |
| Charge-density cutoff | 160 Ry |
| k-point mesh | 10 × 10 × 10 |
| SCF convergence threshold | 1.0 × 10⁻¹⁰ Ry |
| Structural optimisation | Variable-cell relaxation (BFGS) |

The pseudopotential is included in `pseudo/Si.upf`. Its SHA-256 checksum is documented in [docs/pseudopotential.md](docs/pseudopotential.md).

## Computational Workflow

1. **Pseudopotential selection:** Selection and verification of a PBE norm-conserving silicon pseudopotential.
2. **Crystal construction:** Definition of the primitive diamond-cubic silicon unit cell.
3. **Convergence testing:** Investigation of plane-wave cutoff and k-point mesh dependence.
4. **Structural optimisation:** Variable-cell relaxation to obtain the optimised lattice geometry.
5. **Electronic structure:** SCF, NSCF, DOS and band-structure calculations.
6. **Scientific analysis:** Processing and plotting of convergence data, DOS and electronic bands.
7. **Documentation:** Recording computational settings, results and methodological limitations.

## Key Results

### 1. Numerical Convergence

The selected computational parameters are:

- Plane-wave kinetic-energy cutoff: 40 Ry.
- Charge-density cutoff: 160 Ry.
- k-point mesh: 10 × 10 × 10.

At the selected 10 × 10 × 10 mesh, the total-energy difference relative to the 12 × 12 × 12 calculation was approximately 0.292 meV/atom.

At the same k-point mesh, the 40 Ry cutoff calculation differed from the 48 Ry reference calculation by approximately 0.0638 meV/atom.

These tests support the selected settings for the present study. The cutoff tests varied the wavefunction and charge-density cutoffs together at a ratio of 1:4.

**Convergence figures**

![Plane-wave cutoff convergence](figures/convergence/cutoff_convergence.png)

![K-point convergence](figures/convergence/kpoint_convergence.png)

### 2. Structural Optimisation

Variable-cell relaxation was performed using the BFGS algorithm.

| Property | Result |
|---|---:|
| Initial conventional lattice parameter | 5.4300 Å |
| Optimised conventional lattice parameter | 5.46882 Å |
| Primitive cell volume | 40.89035 Å³ |
| Final residual pressure | Approximately 0.02 kbar |
| Final enthalpy | -16.9251969831 Ry |

The optimised conventional lattice parameter increased by approximately 0.715% relative to the initial value.

The relaxation converged successfully within the specified pressure convergence threshold.

### 3. Electronic Structure

The electronic-structure calculations were performed using the optimised silicon geometry.

The NSCF calculation used eight bands and produced 47 irreducible k-points for the regular sampling mesh.

#### Density of States

Two DOS datasets were analysed using Gaussian broadenings of approximately 0.01 eV and 0.05 eV.

![Silicon density of states](figures/electronic_structure/Si_DOS.png)

![DOS broadening comparison](figures/electronic_structure/Si_DOS_broadening_comparison.png)

#### Band Structure

The band structure was evaluated along the high-symmetry path:

**Γ – X – W – K – Γ – L**

The sampled path contained 151 k-points.

| Quantity | Result |
|---|---:|
| Valence-band maximum (VBM) | 6.0116 eV |
| Conduction-band minimum (CBM) | 6.6189 eV |
| Gap along sampled path | 0.6073 eV |

The VBM occurs at Γ, while the lowest sampled conduction-band energy occurs along Γ–X.

The reported 0.6073 eV value is the gap obtained along this selected path. It is not presented as a fully established global fundamental band gap because a search for extrema throughout the full Brillouin zone was not performed.

![Silicon electronic band structure](figures/bands/Si_band_structure.png)

## Repository Structure

```text
Silicon_DFT/
├── data/
│   ├── processed/
│   └── raw/
├── docs/
│   ├── computational_parameters.md
│   ├── cutoff_crosscheck_10x10x10.md
│   ├── electronic_structure.md
│   ├── methodology.md
│   ├── pseudopotential.md
│   └── structural_optimisation.md
├── figures/
│   ├── convergence/
│   ├── electronic_structure/
│   ├── structural/
│   └── bands/
├── inputs/
│   ├── bands/
│   ├── convergence/
│   ├── dos/
│   ├── nscf/
│   ├── relaxation/
│   └── scf/
├── outputs/
│   ├── bands/
│   ├── convergence/
│   ├── dos/
│   ├── relaxation/
│   ├── scf/
│   ├── nscf/
│   └── tmp/
├── pseudo/
│   └── Si.upf
└── scripts/
    ├── analysis/
    ├── convergence/
    ├── plotting/
    ├── plot_bands.py
    └── plot_dos.py

## Pseudopotential Attribution

The silicon calculations use a norm-conserving PBE pseudopotential from the [PseudoDojo project](https://www.pseudo-dojo.org/).

The pseudopotential data are distributed under the [Creative Commons Attribution 4.0 International licence (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Please credit the PseudoDojo project when reusing or redistributing the pseudopotential.

Relevant references:

- D. R. Hamann, "Optimized norm-conserving Vanderbilt pseudopotentials", *Physical Review B* **88**, 085117 (2013). https://doi.org/10.1103/PhysRevB.88.085117
- M. J. van Setten et al., "The PseudoDojo: Training and grading a 85 element optimized norm-conserving pseudopotential table", *Computer Physics Communications* **226**, 39–54 (2018). https://doi.org/10.1016/j.cpc.2018.01.012

See [`docs/pseudopotential.md`](docs/pseudopotential.md) for the pseudopotential details and checksum.
