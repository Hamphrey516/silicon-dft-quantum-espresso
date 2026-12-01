# Computational Parameters and Convergence Tests

## 1. Overview

The silicon DFT calculations were performed using Quantum
ESPRESSO 7.5 and the PBE exchange-correlation functional.

Plane-wave basis-set and Brillouin-zone sampling convergence
tests were conducted to select computational parameters
that provide a practical balance between numerical accuracy
and computational cost.

The calculations used the primitive diamond-cubic silicon
unit cell containing two atoms.

## 2. Plane-wave cutoff convergence

The wavefunction cutoff (`ecutwfc`) controls the size of the
plane-wave basis set.

The charge-density cutoff (`ecutrho`) controls the
representation of the electronic charge density.

An initial cutoff convergence test was performed using a
6 x 6 x 6 k-point mesh.

The wavefunction and charge-density cutoffs were varied
together at a ratio of 1:4.

| ecutwfc (Ry) | ecutrho (Ry) | Total energy (Ry) |
|---:|---:|---:|
| 28 | 112 | -16.92272099 |
| 32 | 128 | -16.92296804 |
| 36 | 144 | -16.92306384 |
| 40 | 160 | -16.92309673 |
| 44 | 176 | -16.92310231 |
| 48 | 192 | -16.92310597 |

The total energy became progressively more negative as
the cutoff increased, with diminishing changes at higher
cutoffs.

## 3. K-point convergence

The Brillouin-zone sampling was investigated using
Monkhorst-Pack meshes at fixed cutoffs of:

- ecutwfc = 40 Ry
- ecutrho = 160 Ry

The following meshes were tested:

| K-point mesh | Total energy (Ry) | Difference from 12 x 12 x 12 (meV/atom) |
|---|---:|---:|
| 4 x 4 x 4 | -16.91100443 | 94.21 |
| 6 x 6 x 6 | -16.92309673 | 11.96 |
| 8 x 8 x 8 | -16.92457773 | 1.883 |
| 10 x 10 x 10 | -16.92481166 | 0.292 |
| 12 x 12 x 12 | -16.92485461 | 0.000 |

The 12 x 12 x 12 calculation was used as the highest-density
reference among the tested meshes.

A provisional tolerance of 1 meV/atom was adopted for
comparing the total energies.

The 10 x 10 x 10 mesh satisfies this criterion, with an
energy difference of approximately 0.292 meV/atom relative
to the 12 x 12 x 12 result.

## 4. Final cutoff cross-check

After selecting the 10 x 10 x 10 mesh, the plane-wave
cutoff was checked again at this denser sampling.

| ecutwfc (Ry) | ecutrho (Ry) | Total energy (Ry) | Difference from 48 Ry (meV/atom) |
|---:|---:|---:|---:|
| 36 | 144 | -16.92477809 | 0.2922 |
| 40 | 160 | -16.92481166 | 0.0638 |
| 44 | 176 | -16.92481727 | 0.0256 |
| 48 | 192 | -16.92482104 | 0.0000 |

The 40 Ry calculation differs from the highest tested
cutoff by approximately 0.0638 meV/atom.

This is below the provisional tolerance of 1 meV/atom.

The selected cutoff pair was therefore retained.

## 5. Selected computational parameters

The following parameters were used for the principal
SCF, NSCF, structural optimisation and electronic-structure
calculations.

| Parameter | Selected value |
|---|---|
| Wavefunction cutoff | 40 Ry |
| Charge-density cutoff | 160 Ry |
| K-point mesh | 10 x 10 x 10 |
| SCF convergence threshold | 1.0 x 10^-10 Ry |
| Exchange-correlation functional | PBE |
| Spin treatment | Non-spin-polarized |

## 6. Convergence considerations and limitations

The selected settings satisfy the adopted total-energy
tolerance relative to the highest tested reference values.

However, the convergence tests have limitations:

- The 12 x 12 x 12 mesh is a reference calculation,
  not an exact Brillouin-zone integration.
- The wavefunction and charge-density cutoffs were varied
  together at a fixed 4:1 ratio. Their convergence was
  therefore assessed as paired settings rather than
  independently.
- The 1 meV/atom tolerance is a practical criterion
  adopted for this project, not a universal requirement.
- Convergence of total energy does not automatically
  establish convergence of every derived property,
  including band gaps and structural parameters.

## 7. Reproducibility

Cutoff convergence inputs:

    inputs/convergence/cutoffs/

Cutoff convergence outputs:

    outputs/convergence/cutoffs/

K-point convergence inputs:

    inputs/convergence/k-points/

K-point convergence outputs:

    outputs/convergence/k-points/

Final cutoff cross-check:

    docs/cutoff_crosscheck_10x10x10.md

Convergence figures:

    figures/convergence/

The calculations were performed using Quantum ESPRESSO 7.5.
