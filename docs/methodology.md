# Computational Methodology

## 1. Overview

This project investigates the structural and electronic
properties of crystalline silicon using density functional
theory (DFT) and plane-wave calculations.

All first-principles calculations were performed using
Quantum ESPRESSO 7.5.

The workflow consisted of:

1. Crystal structure construction.
2. Pseudopotential selection and computational setup.
3. Plane-wave cutoff convergence.
4. Brillouin-zone sampling convergence.
5. Variable-cell structural optimisation.
6. Self-consistent electronic structure calculation.
7. Non-self-consistent electronic structure calculation.
8. Density of states calculation.
9. Electronic band-structure calculation.
10. Post-processing, analysis and visualization.

## 2. Crystal structure

Silicon was modelled in its diamond-cubic crystal structure.

The primitive cell contains two silicon atoms and represents
the face-centred cubic Bravais lattice with a two-atom basis.

The initial conventional cubic lattice parameter was
5.43 Angstrom.

The primitive cell was constructed using the lattice vectors:

    a1 = (0, 2.715, 2.715) Angstrom
    a2 = (2.715, 0, 2.715) Angstrom
    a3 = (2.715, 2.715, 0) Angstrom

The fractional atomic positions were:

    Si  (0.00, 0.00, 0.00)
    Si  (0.25, 0.25, 0.25)

## 3. Pseudopotential and exchange-correlation treatment

A norm-conserving, scalar-relativistic PBE pseudopotential
from the PseudoDojo library was used.

The pseudopotential describes four valence electrons per
silicon atom.

The exchange-correlation energy was treated using the
Perdew-Burke-Ernzerhof (PBE) generalized gradient
approximation.

The calculations were non-spin-polarized.

Further pseudopotential information is provided in:

    docs/pseudopotential.md

## 4. Numerical convergence

Before the principal calculations, convergence tests were
performed to determine suitable plane-wave cutoffs and
Brillouin-zone sampling.

The wavefunction and charge-density cutoffs were initially
tested together at a fixed 4:1 ratio.

K-point meshes from 4 x 4 x 4 to 12 x 12 x 12 were
investigated at fixed cutoffs.

A final cutoff cross-check was then performed using the
selected 10 x 10 x 10 mesh.

The selected parameters were:

    ecutwfc = 40 Ry
    ecutrho = 160 Ry
    k-point mesh = 10 x 10 x 10

A provisional total-energy tolerance of 1 meV/atom
was used when comparing the tested settings.

The detailed results are documented in:

    docs/computational_parameters.md

## 5. Structural optimisation

The initial silicon structure was relaxed using
Quantum ESPRESSO's variable-cell optimisation procedure:

    calculation = 'vc-relax'

The BFGS algorithm was used for ionic and cell optimisation.

The target external pressure was set to zero, with a
pressure convergence threshold of 0.5 kbar.

All cell degrees of freedom were allowed to vary.

The resulting equilibrium geometry was used in the
subsequent electronic-structure calculations.

Structural optimisation results are documented in:

    docs/structural_optimisation.md

## 6. Self-consistent field calculation

A self-consistent field calculation was performed using
the optimised silicon geometry.

The SCF procedure iteratively determined the electronic
charge density and effective potential until the electronic
convergence criterion was satisfied.

The converged potential and associated calculation data
were retained for subsequent NSCF, DOS and band-structure
calculations.

## 7. Non-self-consistent field calculation

The NSCF calculation reused the converged SCF potential.

Eight Kohn-Sham bands were requested to include the four
occupied bands and four additional unoccupied bands.

The calculation used the selected 10 x 10 x 10 k-point mesh.

Crystal symmetry reduced the mesh to 47 irreducible
k-points in the reported calculation.

## 8. Density of states

The density of states was obtained using Quantum ESPRESSO's
`dos.x` post-processing utility.

The calculation used the electronic information generated
by the NSCF calculation.

The original DOS dataset used approximately 0.01 eV
Gaussian broadening.

A second DOS dataset was generated using 0.05 eV
Gaussian broadening to examine the effect of smoothing
on the DOS representation.

The energy-grid spacing was 0.01 eV.

The two datasets were compared using Python and Matplotlib.

## 9. Band-structure calculation

The electronic band structure was calculated using the
converged SCF potential along the selected high-symmetry
path:

    Gamma - X - W - K - Gamma - L

Thirty intervals were used per path segment, producing
151 sampled k-points.

Eight bands were calculated.

The eigenvalues were subsequently processed using
Quantum ESPRESSO's `bands.x` utility.

The resulting band structure was analysed to identify
the valence-band maximum and conduction-band minimum
along the sampled path.

## 10. Data analysis and visualization

Python was used for numerical analysis and visualization.

The principal libraries were:

- NumPy for numerical data processing.
- Matplotlib for scientific plotting.

The analysis included:

- Plane-wave cutoff convergence.
- K-point convergence.
- Structural optimisation results.
- DOS broadening comparison.
- Electronic band structure and band-edge analysis.

Figures were generated from the calculation outputs
and processed data stored in the project repository.

## 11. Computational reproducibility

The project maintains separate directories for:

- Input files.
- Raw calculation outputs.
- Processed numerical data.
- Scientific figures.
- Documentation.
- Analysis and plotting scripts.

This organization allows the calculation workflow
and its principal results to be inspected and reproduced.

The main computational results are documented in:

    docs/computational_parameters.md
    docs/structural_optimisation.md
    docs/electronic_structure.md

The project uses Quantum ESPRESSO 7.5, Python 3,
NumPy and Matplotlib.
