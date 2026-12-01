Silicon Structural Optimisation

Objective
The purpose of this calculation was to determine the equilibrium crystal geometry of diamond-cubic silicon using variable-cell structural optimisation (`vc-relax`) in Quantum ESPRESSO 7.5.

Computational Settings

- Exchange-correlation functional: PBE
- Pseudopotential: PseudoDojo norm-conserving, scalar-relativistic
- Wavefunction cutoff: 40 Ry
- Charge-density cutoff: 160 Ry
- k-point mesh: 10 × 10 × 10
- Electronic convergence threshold: 1.0 × 10⁻¹⁰ Ry
- Ionic optimisation: BFGS
- Cell optimisation: BFGS
- Target external pressure: 0 kbar
- Pressure convergence threshold: 0.5 kbar
- Cell degrees of freedom: all

Optimisation Results

The BFGS geometry optimisation converged in 3 BFGS steps and 4 SCF cycles in the final optimisation step.

Final enthalpy: -16.9251969831 Ry

Final pressure: 0.02 kbar

Final primitive cell volume: 40.89035 Å³

### Optimised Cell Parameters

CELL_PARAMETERS (angstrom)
0.000000000  2.734409822  2.734409822
2.734409822  0.000000000  2.734409822
2.734409822  2.734409822  0.000000000
```

Optimised Atomic Positions


ATOMIC_POSITIONS (crystal)
Si  0.0000000000  0.0000000000  0.0000000000
Si  0.2500000000  0.2500000000  0.2500000000


Optimised Lattice Parameter

For the FCC primitive cell of diamond-cubic silicon:

a = 2 × 2.734409822 Å

Therefore:

a = 5.468819644 Å

The initial experimental lattice parameter was 5.43 Å. The optimised PBE lattice parameter is approximately 0.715% larger.

## Interpretation

The optimised structure retains the diamond-cubic arrangement and cubic symmetry. The final pressure is close to the specified zero-pressure target and lies within the chosen pressure convergence threshold.

The increase in lattice parameter indicates that the initial experimental geometry was not the equilibrium geometry predicted by the selected PBE computational setup.

Reproducibility

- Input: `inputs/relaxation/Si_vcrelax.in`
- Output: `outputs/relaxation/Si_vcrelax.out`
- Scratch data: `outputs/tmp/relaxation/`

The optimised geometry will be used for subsequent electronic-structure calculations.