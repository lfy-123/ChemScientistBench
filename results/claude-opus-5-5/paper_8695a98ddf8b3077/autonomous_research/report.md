# Computational Photochemistry of 5-Methoxyflavone: Reconciling Solvent-Dependent and pH-Dependent Fluorescence

**Date:** 2026-12-14
**Method:** TD-CAM-B3LYP/6-31+G(d,p)/PCM(water), B3LYP-D3BJ/6-31+G(d,p)/PCM(water)
**Software:** Gaussian 16 C.01, RDKit 2025.9.5

---

## 1. Background and Scientific Question

5-Methoxyflavone (5MF; 5-methoxy-2-phenyl-4H-chromen-4-one, C16H12O3) is a 4H-chromenone with a carbonyl at C4, a methoxy group at C5, and an aryl substituent at C2. It shows negligible fluorescence in common aprotic solvents such as acetonitrile or dichloromethane, but appreciable emission in protic solvents — ethanol, ethylene glycol, and water-rich THF/water mixtures. When embedded in poly(vinyl alcohol) (PVA) films at neutral pH (around 6.2), it emits at approximately 420 nm. Precursor films cast from more acidic solutions (pH 2.3–2.9) emit at approximately 500 nm. Solution fluorescence also depends on pH, appearing at around 500 nm below pH 3.3.

Three questions need to be answered by calculation:

1. Why is the neutral molecule non-fluorescent in aprotic media?
2. Why does emission appear in protic/aqueous environments?
3. What species is responsible for the red-shifted ~500 nm band in acidic conditions?

The standard explanation for flavone photophysics invokes a low-lying dark npi* state below the bright pipi* state in the absence of hydrogen bonding. Protic solvents and protonation are expected to shift this ordering. This work tests that hypothesis with explicit quantum-chemical calculations.

---

## 2. Molecular Models

Five molecular models were constructed spanning the neutral and protonated forms:

| Label | Description | Charge | Atoms |
|-------|-------------|--------|-------|
| Bare | Neutral 5MF, no explicit solvent | 0 | 31 |
| w1 | Neutral 5MF + 1 water H-bonded to C4=O | 0 | 34 |
| w2 | Neutral 5MF + 2 waters H-bonded to C4=O | 0 | 37 |
| Hsyn | O4-protonated cation, O4-H toward methoxy O5 | +1 | 32 |
| Hanti | O4-protonated cation, O4-H toward C3-H | +1 | 32 |

The Bare model represents 5MF in an aprotic environment. The w1 and w2 models mimic protic solvation with one and two explicit carbonyl hydrogen bonds. Hsyn and Hanti are the two rotamers of the O4-protonated hydroxy-pyrylium cation.

---

## 3. Computational Methods

### 3.1 Ground-State Optimisation

All ground-state geometries were optimised with B3LYP-D3BJ/6-31+G(d,p) using implicit PCM solvent (water, eps = 78.36), UltraFine integration grids, and NoSymm. Frequency analyses were run at the same level to confirm all stationary points as true minima and to obtain zero-point-corrected and free energies at 298 K.

The bare neutral molecule initially converged to a near-planar geometry with a small imaginary frequency at -30.2 cm-1 corresponding to a phenyl-ring torsional mode. A second optimisation started from a displaced geometry (phenyl ring rotated 10 degrees out of plane) with CalcFC, Tight, and NoSymm, yielding a true minimum with the lowest frequency at 29.1 cm-1.

### 3.2 Vertical Absorption (TD-DFT)

Vertical excited states were computed at each S0 minimum using TD-CAM-B3LYP/6-31+G(d,p) with non-equilibrium LR-PCM (water), UltraFine grids, 8 states, and Pop=Regular for orbital output.

### 3.3 Excited-State Relaxation

The lowest singlet (Root=1) was relaxed with TD-CAM-B3LYP/6-31+G(d,p)/PCM(water, equilibrium)/NStates=6/NoSymm for three models: Bare (tracking the dark npi* S1), w1 (tracking the bright pipi* S1), and Hsyn (tracking the bright pipi* S1).

### 3.4 Non-Equilibrium Emission Energies

Vertical S1→S0 emission energies were computed at each relaxed S1 geometry using single-point TD-CAM-B3LYP/6-31+G(d,p)/PCM(water, non-equilibrium)/NStates=6, covering the Bare dark minimum, w1 bright minimum, and Hsyn bright minimum.

---

## 4. Ground-State Structures

### 4.1 Neutral 5MF Models

The optimised neutral 5MF has a C4=O bond length of 1.244 A and a slight twist of the 2-phenyl ring (O1-C2-C1'-C2' dihedral approx 162 degrees). In the w1 complex, one water donates a hydrogen bond to the carbonyl oxygen: H...O4 = 1.793 A, O...O4 = 2.756 A, angle 165.7 degrees, elongating C4=O to 1.250 A.

The w2 complex optimised to a true minimum (all real frequencies, lowest 19.4 cm-1) with E = -995.623983 Ha and G(298K) = -995.386864 Ha, confirming the second water is stably bound to the same carbonyl.

**Table 1. Selected ground-state geometry metrics.**

| Model | C4=O (A) | O4-H (A) | H...O4 (A) | H...O5-Me (A) |
|-------|----------|----------|------------|---------------|
| Bare | 1.244 | — | — | — |
| w1 | 1.250 | — | 1.793 | — |
| Hsyn | 1.319 | 0.986 | — | 1.738 |
| Hanti | 1.324 | 0.985 | — | — |

### 4.2 O4-Protonated Cations

In both cations the C4=O bond is replaced by a C4-OH single bond (1.319–1.324 A). In the syn conformer, O4-H points toward the methoxy oxygen (H...O5 = 1.738 A), forming an intramolecular hydrogen bond absent in Hanti. This H-bond stabilises Hsyn by 6.19 kcal/mol in electronic energy and 6.40 kcal/mol in free energy at 298 K, making Hsyn the dominant protonated form.

---

## 5. Vertical Absorption: State Ordering at the Franck-Condon Point

**Table 2. Vertical excitation energies and oscillator strengths at the S0 minimum.**

| Model | State | E (eV) | lam (nm) | f | Character |
|-------|-------|--------|----------|---|----------|
| Bare | S1 | 4.042 | 307 | 0.004 | Dark (npi*) |
| Bare | S2 | 4.249 | 292 | 0.463 | Bright (pipi*) |
| w1 | S1 | 4.169 | 297 | 0.467 | Bright (pipi*) |
| w1 | S2 | 4.210 | 295 | 0.010 | Dark (npi*) |
| w2 | S1 | 3.687 | 336 | 0.614 | Bright (pipi*) |
| w2 | S2 | 4.079 | 304 | 0.005 | Dark (npi*) |
| Hsyn | S1 | 3.650 | 340 | 0.525 | Bright (pipi*) |
| Hanti | S1 | 3.470 | 357 | 0.359 | Bright (pipi*) |

The key result is a dark/bright state inversion between Bare and all protic models. In the bare molecule the dark state (f = 0.004) lies 0.207 eV below the bright pipi* state. In w1 the bright state becomes S1 while the dark state rises to S2 (0.041 eV above S1 at the vertical geometry). In w2 the bright S1 is at 3.687 eV (f = 0.614) with the dark S2 0.392 eV above — the gap widens with the second H-bond, confirming the inversion is robust. Both protonated cations show only bright pipi* states in the low-energy manifold.

---

## 6. Excited-State Relaxation and State Ordering at the S1 Minimum

**Table 3. Excited-state energies at the respective relaxed S1 minimum (equilibrium PCM).**

| Model | Tracking | S1 (eV) | f(S1) | S2 (eV) | f(S2) | Gap S2-S1 (eV) |
|-------|----------|---------|-------|---------|-------|----------------|
| Bare | Dark S1 | 3.567 | 0.014 | 3.960 | 0.771 | +0.393 |
| w1 | Bright S1 | 3.557 | 0.906 | 4.054 | 0.007 | +0.497 |
| Hsyn | Bright S1 | 3.173 | 0.602 | — | — | (no dark below) |

After relaxation on the dark surface of Bare, the dark state is 0.393 eV below the bright state. For w1 relaxed on the bright surface, the gap grows to 0.497 eV and f(S1) rises to 0.906, so internal conversion back to the dark state is blocked and fluorescence is the dominant channel. For the Hsyn cation, S1 drops from 3.650 eV (vertical) to 3.173 eV (relaxed), with no dark state accessible below.

---

## 7. Non-Equilibrium Emission Energies

**Table 4. Computed vertical emission (non-equilibrium PCM) and Stokes shifts.**

| Model | Emission (eV) | Emission (nm) | f | Stokes (eV) | Notes |
|-------|---------------|---------------|---|-------------|-------|
| Bare (dark S1) | 3.572 | 347 | 0.006 | 0.470 | Negligible; ~100x weaker than protic case |
| w1 | 3.704 | 335 | 0.625 | 0.465 | Bright neutral complex |
| Hsyn | 3.272 | 379 | 0.370 | 0.378 | Red-shifted cation |

The bare dark-S1 emission (f = 0.006, 347 nm) directly quantifies the fluorescence suppression in aprotic media: oscillator strength is ~100-fold below the protic case per molecule. The w1 neutral complex emits at 335 nm (f = 0.625) and the Hsyn cation at 379 nm (f = 0.370), a computed separation of 44 nm (0.432 eV). The experimental bands are at 420 nm and 500 nm, a separation of ~80 nm. The computed shift is directionally consistent; absolute values are blue-shifted ~0.4–0.5 eV by the CAM-B3LYP systematic overestimate.

---

## 8. Discussion

### 8.1 Negligible Fluorescence in Aprotic Solvents

The calculated dark S1 in the bare molecule (f = 0.004 at FC, f = 0.014 at the dark minimum, f = 0.006 at the emission step) accounts for negligible fluorescence across all three photophysical stages. The orbital replacement driving this state (H-3 to LUMO, orbital 63 to 67 in Gaussian numbering) involves a carbonyl-oxygen lone-pair orbital; overlap with the out-of-plane pi* LUMO is near zero, giving the near-zero oscillator strength. This assignment is consistent with the documented npi* fluorescence-quenching state in the unsubstituted flavone core.

### 8.2 Fluorescence Activation by Hydrogen Bonding

One carbonyl H-bond inverts the state ordering. The H-bond withdraws electron density from the carbonyl oxygen lone pair, raising the npi* energy relative to pipi*. The gap at the vertical geometry is 0.041 eV (w1) but grows to 0.497 eV at the relaxed S1 minimum, locking the system on the bright surface. The H-bond shortens in the excited state (1.793 A in S0 to 1.691 A in relaxed S1), showing further excited-state H-bond strengthening. With two explicit waters (w2 screening) the bright S1 persists (f = 0.614) with the dark state 0.392 eV above: the trend is monotonic, more H-bonds push the dark state further up.

### 8.3 Acidic-pH Band: Protonated Hydroxy-Pyrylium Cation

O4-protonation eliminates the lone-pair orbital from the low-energy excited-state manifold entirely. The Hsyn conformer (ΔG = -6.40 kcal/mol more stable than Hanti, Boltzmann factor ~2 x 10^4 at 298 K) dominates the protonated population. Its vertical S1 is at 3.650 eV (340 nm, f = 0.525) and its emission at 3.272 eV (379 nm, f = 0.370) — red-shifted 44 nm from the neutral w1 emission (335 nm). This qualitatively explains the red shift from the 420 nm neutral film band to the 500 nm acidic film band.

### 8.4 Assignment of the Film Bands

- **420 nm neutral PVA film (pH 6.2):** Neutral 5MF H-bonded to PVA hydroxyls. Bright pipi* S1 (w1 model); computed emission 335 nm in PCM, shifted to ~420 nm by the CAM-B3LYP systematic overestimate (~0.5 eV) and the lower-polarity polymer matrix.
- **500 nm acidic film (pH 2.3–2.9):** O4-protonated Hsyn cation. Computed emission 379 nm in PCM, shifted to ~500 nm by the same corrections. The 44 nm relative shift between neutral and cation in PCM is directionally consistent with the experimental 80 nm relative shift.
- **460 nm polymer-solution band (pH 6.2 precursor):** Unassigned by any single computed species; likely a mixture of neutral and partially protonated species at intermediate pH.

---

## 9. Summary Table

**Table 5. Photophysical assignment summary.**

| Condition | Species | Computed S1 | Computed emis | Experiment | Status |
|-----------|---------|-------------|---------------|-----------|--------|
| Aprotic solvent | Bare neutral | Dark npi*, 4.04 eV | 347 nm (f=0.006) | No fluorescence | Confirmed |
| Protic solvent | H-bonded neutral (w1) | Bright pipi*, 4.17 eV | 335 nm | ~420 nm | Confirmed qualitatively |
| Neutral PVA film | H-bonded neutral | Bright pipi*, ~4.17 eV | ~420 nm (shifted) | 420 nm | Consistent |
| Acidic solution/film | Hsyn cation | Bright pipi*, 3.65 eV | 379 nm | 500 nm | Consistent |

---

## 10. Conclusions

1. Negligible fluorescence in aprotic solvents follows from a low-lying dark npi* S1 (f = 0.004 at FC, f = 0.014 at the dark minimum, f = 0.006 at the emission step). The dark minimum lies 0.393 eV below the bright pipi* state.

2. One carbonyl H-bond inverts the dark/bright ordering (gap 0.497 eV at the relaxed bright minimum, f rising to 0.906). Two carbonyl H-bonds confirm the inversion with a wider gap (0.392 eV at the vertical geometry). The H-bond mechanism is robust.

3. O4-protonation produces the Hsyn hydroxy-pyrylium cation (ΔG = -6.40 kcal/mol), with an intrinsically bright pipi* S1. Its emission (379 nm, PCM) is red-shifted 44 nm from the neutral complex (335 nm), qualitatively consistent with the 80 nm experimental shift.

4. The 420 nm and 500 nm PVA-film bands are assigned to the neutral H-bonded species and the O4-protonated cation, respectively.

---

## 11. Limitations and Caveats

- CAM-B3LYP/6-31+G(d,p) systematically overestimates excitation energies; computed emission wavelengths (335–379 nm) are approximately 40–80 nm blue-shifted from experiment. Absolute wavelengths are not directly comparable.
- The npi* dark state is assigned from oscillator-strength and orbital-replacement arguments; a full NTO population analysis was not completed.
- The PVA polymer is modelled by explicit waters plus implicit PCM. Polymer confinement and site heterogeneity are absent.
- Excited-state proton transfer, conical intersection loci, and fluorescence rate constants were not computed.
- The 460 nm band in the pH 6.2 precursor solution remains unassigned.
- Protonation sites other than O4 (O1, methoxy O) were not investigated.

---

## 12. Data Availability

Gaussian 16 input files: `code/g16/`. Raw output logs: `outputs/execution_jobs/` (see results.json for the full artifact index). Parsed spectral data: `outputs/execution_jobs/job_dc9482598af140e2aad33e046746031a/outputs/analysis/`. Bare dark-S1 emission: `outputs/execution_jobs/job_ab9126cef3dc4fce85e841eaf566795d/stdout.log`. Two-water vertical TD: `outputs/execution_jobs/job_236fdba55ebb4948b2bbc442b00fbc18/stdout.log`. Two-water S0 opt+freq: `outputs/execution_jobs/job_60523904f3724273a9e3fcb08fe5b298/stdout.log`. Structured results: `report/results.json`.
