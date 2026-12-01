# Silicon Pseudopotential

## 1. Identification

This project uses a silicon norm-conserving pseudopotential from the PseudoDojo library.

| Property | Value |
|---|---|
| Element | Silicon (Si) |
| File | `pseudo/Si.upf` |
| Library | PseudoDojo |
| Pseudopotential family | ONCVPSP |
| Generator version | 0.5 |
| Accuracy family | Standard |
| Exchange-correlation functional | PBE |
| Type | Norm-conserving |
| Relativistic treatment | Scalar-relativistic |
| Valence electrons | 4 |
| Nonlinear core correction | Included |
| Spin-orbit coupling | Not included |
| Format | UPF |

## 2. Valence Electrons

The pseudopotential treats silicon's four outer-shell electrons, corresponding to the \(3s^2 3p^2\) configuration, as valence electrons.

The remaining core electrons are represented through the pseudopotential. This reduces computational cost while retaining the valence states relevant to silicon's bonding and electronic structure.

## 3. Exchange-Correlation Approximation

The PBE exchange-correlation functional is used consistently with this pseudopotential throughout the calculations.

The scalar-relativistic treatment includes relativistic corrections but does not explicitly include spin-orbit coupling.

## 4. File Integrity

The SHA-256 checksum recorded for the pseudopotential used in this project is:

`39822757f53f36e3bf3bfb779356152a8d3f21199c7db9dd5a931e5d18c45282`

To verify the file, run:

`sha256sum pseudo/Si.upf`

## 5. Reproducibility

The UPF file is retained in the repository at `pseudo/Si.upf`. Retaining the actual pseudopotential and its checksum makes it possible to identify the numerical input used in the calculations.

Anyone reproducing this work should verify the file before running Quantum ESPRESSO.

## 6. Limitations

The calculated properties depend on both the pseudopotential and the PBE exchange-correlation approximation.

In particular, semilocal PBE commonly underestimates semiconductor band gaps. The calculated band gap should therefore be interpreted with this limitation in mind.

The selected pseudopotential is used for this reproducible crystalline-silicon study; its use does not imply that it is optimal for every possible silicon property or application.

## 7. Source, Attribution and Licence

The silicon pseudopotential was obtained from the PseudoDojo project:

https://www.pseudo-dojo.org/

PseudoDojo pseudopotential files are distributed under the Creative Commons Attribution 4.0 International licence (CC BY 4.0).

The original PseudoDojo project should be credited when this pseudopotential is reused or redistributed.

### Suggested references

- D. R. Hamann, "Optimized norm-conserving Vanderbilt pseudopotentials", Physical Review B 88, 085117 (2013). https://doi.org/10.1103/PhysRevB.88.085117

- M. J. van Setten et al., "The PseudoDojo: Training and grading a 85 element optimized norm-conserving pseudopotential table", Computer Physics Communications 226, 39–54 (2018). https://doi.org/10.1016/j.cpc.2018.01.012
