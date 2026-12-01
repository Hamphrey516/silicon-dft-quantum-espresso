# Electronic Structure Analysis of Silicon

## 1. Objective

The objective of this stage was to investigate the electronic
structure of diamond-cubic silicon using plane-wave density
functional theory (DFT) in Quantum ESPRESSO 7.5.

The calculations included self-consistent field (SCF),
non-self-consistent field (NSCF), density of states (DOS),
and band-structure calculations.

The analysis focused on the distribution of occupied and
unoccupied electronic states, the valence-band maximum,
the conduction-band minimum, and the band gap along the
selected high-symmetry path.

## 2. Computational methodology

The relaxed primitive silicon cell obtained from the
variable-cell structural optimisation was used.

### 2.1 Computational parameters

| Parameter | Value |
|---|---|
| Material | Silicon (Si) |
| Crystal structure | Diamond cubic |
| Unit cell | Primitive, 2 atoms |
| Exchange-correlation functional | PBE |
| Pseudopotential | PseudoDojo norm-conserving, scalar-relativistic |
| Wavefunction cutoff | 40 Ry |
| Charge-density cutoff | 160 Ry |
| SCF k-point mesh | 10 x 10 x 10 |
| Valence electrons | 8 |
| Spin treatment | Non-spin-polarized |

The calculations used the converged computational parameters
established during the preceding convergence tests.

### 2.2 Self-consistent field calculation

The SCF calculation determined the self-consistent electronic
charge density and effective potential using the optimised
silicon structure.

The calculation converged successfully and produced the
electronic potential used in subsequent NSCF, DOS, and
band-structure calculations.

The converged SCF total energy was:

    -16.92519902 Ry

### 2.3 Non-self-consistent field calculation

The NSCF calculation reused the converged SCF potential to
calculate Kohn-Sham eigenvalues on the selected reciprocal-space
mesh.

Eight bands were requested:

    nbnd = 8

The primitive cell contains two silicon atoms, each contributing
four valence electrons in the selected pseudopotential
description. The system therefore contains eight valence
electrons.

For a non-spin-polarized calculation, each band can accommodate
two electrons. Four bands are consequently occupied, while
the remaining four bands provide additional unoccupied states.

The NSCF calculation reported:

- Number of Kohn-Sham states: 8
- Irreducible k-points after symmetry reduction: 47
- Successful termination: JOB DONE

An electronic state is characterised by a band index and
wavevector, represented by:

    psi(n,k)

Its corresponding Kohn-Sham eigenvalue is:

    epsilon(n,k)

These eigenvalues form the basis for the DOS and band-structure
analysis.

## 3. Density of States

### 3.1 Method

The density of states describes the distribution of available
electronic states as a function of energy.

It was calculated using Quantum ESPRESSO's `dos.x` post-processing
program, using the converged NSCF data.

The original calculation used an energy-grid spacing of:

    DeltaE = 0.01 eV

The original DOS calculation used approximately 0.01 eV
Gaussian broadening.

A second DOS calculation was subsequently performed using:

    degauss = 0.003675 Ry

This corresponds to approximately 0.05 eV Gaussian broadening.

The two datasets therefore allow the effect of Gaussian
broadening on the DOS representation to be examined while
keeping the underlying electronic-structure calculation fixed.

The energy-grid spacing and Gaussian broadening are distinct
parameters: the former controls the spacing between plotted
energy points, while the latter controls the smoothing of
the calculated DOS.

### 3.2 Energy reference

The DOS output reported:

    EFermi = 6.012 eV

For the band-structure analysis, the valence-band maximum
was identified at 6.0116 eV.

The DOS comparison figure shifts the energy axis by this
VBM value, placing the valence-band maximum at zero energy.

The reported DOS reference energy should not be treated as
an independently established band edge.

### 3.3 DOS observations

The original DOS data showed a low-density-of-states region
between the valence and conduction states.

A preliminary estimate based on the broadened DOS edges was
approximately:

    Eg(DOS) = 6.60 - 6.04
            = 0.56 eV

This is an approximate visual estimate and is sensitive to
the finite k-point sampling and Gaussian broadening.

The integrated DOS also provides information about the
cumulative number of states. Its plateau in the occupied
energy region is consistent with the four occupied,
spin-degenerate bands.

The second DOS calculation, using 0.05 eV broadening,
provides a smoother representation of the same underlying
electronic states. It does not constitute an independent
electronic-structure calculation.

### 3.4 DOS figure

The broadening comparison is presented in:

    figures/electronic_structure/Si_DOS_broadening_comparison.png

The original DOS figure is retained as:

    figures/electronic_structure/Si_DOS.png

The comparison illustrates how the choice of Gaussian
broadening affects the visual smoothness and apparent
features of the DOS.

## 4. Band-Structure Calculation

### 4.1 Methodology

The band structure was calculated using the optimised
silicon structure and converged SCF potential.

The calculation used:

- Exchange-correlation functional: PBE
- Wavefunction cutoff: 40 Ry
- Charge-density cutoff: 160 Ry
- Number of bands: 8
- High-symmetry path: Gamma-X-W-K-Gamma-L
- Sampling: 30 intervals per segment
- Total sampled k-points: 151

The calculation was performed using `pw.x` with
`calculation = 'bands'`. The resulting eigenvalues were
processed using `bands.x`.

### 4.2 Calculated band edges

The analysis of the eight calculated bands gave:

| Quantity | Calculated value |
|---|---:|
| Valence-band maximum | 6.0116 eV |
| Conduction-band minimum along sampled path | 6.6189 eV |
| Gap along sampled path | 0.6073 eV |
| VBM location | Gamma |
| CBM location | Along Gamma-X |

The conduction-band minimum along the sampled path occurs
approximately 83.3% of the way from Gamma to X.

The valence-band maximum and the identified conduction-band
minimum occur at different wavevectors. This is consistent
with the indirect-band-gap character of silicon.

The calculated value is specifically the gap along the
selected high-symmetry path. A global search throughout the
Brillouin zone would be required to establish the exact
fundamental gap independently.

### 4.3 Comparison with DOS

The preliminary DOS-based estimate was approximately
0.56 eV, compared with 0.6073 eV from the sampled
band structure.

The difference is approximately 0.0473 eV.

The values are reasonably close, but they are not
identical measurements: the DOS estimate depends on the
apparent broadened DOS edges, whereas the band-structure
value is obtained from eigenvalues along a specified path.

The band structure provides the more direct identification
of the band-edge locations along that path.

### 4.4 Comparison with experiment

The experimental room-temperature band gap of silicon is
approximately 1.12 eV.

The calculated PBE gap along the selected path is smaller.
This is consistent with the well-known tendency of
semilocal exchange-correlation functionals such as PBE
to underestimate semiconductor band gaps.

The calculated result should therefore be interpreted
within the limitations of the selected functional and
the sampled reciprocal-space path.

### 4.5 Band-structure figure

The calculated band structure is presented in:

    figures/bands/Si_band_structure.png

## 5. Limitations

The following limitations should be considered:

- The 10 x 10 x 10 mesh provides finite reciprocal-space
  sampling. A denser mesh could improve the DOS resolution.
- Gaussian broadening affects the apparent smoothness and
  edges of the DOS.
- The DOS-based gap estimate is approximate.
- The band gap reported here is determined along the
  selected high-symmetry path, not through a global search
  of the entire Brillouin zone.
- The PBE functional generally underestimates semiconductor
  band gaps relative to experiment.
- The calculations use a pseudopotential and a finite
  plane-wave basis set, which introduce approximations.

## 6. Reproducibility

### Input files

    inputs/scf/Si_scf_optimized.in
    inputs/nscf/Si_nscf.in
    inputs/dos/Si_dos.in
    inputs/bands/Si_bands.in
    inputs/bands/Si_bands_post.in

### Output files

    outputs/scf/Si_scf_optimized.out
    outputs/nscf/Si_nscf.out
    outputs/dos/Si_dos.out
    outputs/dos/Si_dos.dat
    outputs/dos/Si_dos_005.dat
    outputs/dos/Si_dos_005.out
    outputs/bands/Si_bands.out
    outputs/bands/Si_bands_post.out
    outputs/bands/Si_bands.dat
    outputs/bands/Si_bands.dat.gnu

### Figures

    figures/electronic_structure/Si_DOS.png
    figures/electronic_structure/Si_DOS_broadening_comparison.png
    figures/bands/Si_band_structure.png

### Software

- Quantum ESPRESSO 7.5
- Python 3
- NumPy
- Matplotlib

## 7. Conclusion

The SCF, NSCF, DOS, and band-structure calculations
successfully established a computational description
of the electronic structure of diamond-cubic silicon
using plane-wave DFT.

The NSCF calculation provided eight Kohn-Sham bands,
including four occupied and four additional unoccupied
bands. The DOS analysis revealed a low-density-of-states
region between the valence and conduction states, while
the broadening comparison demonstrated the effect of
Gaussian smoothing on the DOS representation.

The band-structure calculation identified a valence-band
maximum at Gamma and a conduction-band minimum along
Gamma-X. The resulting energy separation was 0.6073 eV
along the sampled high-symmetry path.

The calculated gap is smaller than the experimental
room-temperature value, consistent with the known
underestimation of semiconductor band gaps by PBE.

Together, these calculations complete the electronic-
structure stage of the silicon DFT project and provide
the results required for the final project documentation.
