# Silicon DFT: Final Plane-Wave Cutoff Cross-Check

## Objective

Verify whether the selected plane-wave cutoff of 40 Ry
remains adequate when using the selected 10 x 10 x 10
k-point mesh.

## Computational settings

- Software: Quantum ESPRESSO 7.5
- Material: Silicon (diamond cubic)
- Unit cell: Primitive cell (2 Si atoms)
- Exchange-correlation functional: PBE
- Pseudopotential: PseudoDojo NC SR PBE
- K-point mesh: 10 x 10 x 10
- SCF convergence threshold: 1.0d-10 Ry
- Wavefunction cutoffs tested: 36, 40, 44, 48 Ry
- Charge-density cutoff: 4 times the wavefunction cutoff

## Results

| ecutwfc (Ry) | ecutrho (Ry) | Total energy (Ry) | Difference from 48 Ry (meV/atom) |
|---:|---:|---:|---:|
| 36 | 144 | -16.92477809 | 0.2922 |
| 40 | 160 | -16.92481166 | 0.0638 |
| 44 | 176 | -16.92481727 | 0.0256 |
| 48 | 192 | -16.92482104 | 0.0000 |

All four calculations achieved SCF convergence in
8 iterations and terminated with JOB DONE.

## Interpretation

The total energy becomes progressively more negative
as the cutoff increases. The energy difference between
40 Ry and the highest tested cutoff (48 Ry) is
approximately 0.0638 meV/atom.

Using a provisional tolerance of 1 meV/atom, the
40 Ry setting satisfies the selected total-energy
convergence criterion.

## Selected settings

- Wavefunction cutoff: 40 Ry
- Charge-density cutoff: 160 Ry
- K-point mesh: 10 x 10 x 10

These settings provide a practical balance between
total-energy convergence and computational cost.

## Important limitation

The wavefunction and charge-density cutoffs were
increased together at a fixed 4:1 ratio. Therefore,
this test assesses the paired cutoff settings and
does not independently establish charge-density
cutoff convergence.

The 48 Ry result is the highest-cutoff reference
tested, not an exact reference energy.

## Reproducibility

Input files:
`inputs/convergence/cutoffs/Si_ecut*_k10.in`

Output files:
`outputs/convergence/cutoffs/Si_ecut*_k10.out`
