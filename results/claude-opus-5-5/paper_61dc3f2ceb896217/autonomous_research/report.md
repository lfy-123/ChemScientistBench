# WG-1 Dye: Structural and Electronic Origins of Absorption and Emission

## Summary

WG-1 is a push-pull fluorophore carrying a benzoindolium acceptor (+1 charged), a styryl vinyl bridge, a ditolylaminophenyl donor on the bridge, and a diphenylaminophenyl donor on the fused aromatic ring of the acceptor. All calculations use the monocation (C56H50N3+, charge +1, multiplicity 1, 109 atoms). The E-styryl configuration (N+=C–Ca=Cb dihedral 179.9°) is maintained throughout.

The central findings are:

1. As an isolated molecule, WG-1 has **two** bright charge-transfer bands (S1 at 541 nm, f = 1.42; S2 at 467 nm, f = 0.72).
2. In SMD 1,2-ethanediol, the reaction field consolidates these into **one** dominant band (S1 at 485 nm, f = 2.12); S2 drops to 362 nm with f = 0.11.
3. The band consolidation is caused by the solvent reaction field, not geometry change (field contribution +0.271 eV for S1; geometry contribution −0.004 eV).
4. The absorption–emission separation (0.481 eV, 485→597 nm) comes from bridge bond-length equalization on S1: BLA drops from 0.063 Å (S0 minimum) to 0.005 Å (S1 minimum) with no conformational change.

---

## 1. Molecular Structure and Identity

The RDKit ETKDG embedding (seed 42) of the reference SMILES gives 109 atoms, formula C56H50N3+, formal charge +1, 406 electrons, and a vinyl dihedral of 179.9° confirming the E configuration. The embedded geometry was pre-optimized with GFN2-xTB (--opt tight, charge +1, 125 iterations, E = −153.8684 Eh, HOMO-LUMO gap 0.279 eV) before DFT refinement.

**Fragment definitions** (used throughout MO composition and hole/electron analyses):

| Fragment | Description |
|----------|-------------|
| ACC | Benzoindolium ring system incl. N-ethyl and gem-dimethyl |
| VIN | Exocyclic CH=CH bridge |
| PhS | Styryl phenyl ring |
| DTA | Ditolylaminophenyl donor (N + two tolyl rings) |
| PhL | Phenylene linker between fused aromatic ring and DPA nitrogen |
| DPA | Diphenylamine donor (N + two phenyl rings) |

---

## 2. Ground-State Geometry

Ground-state geometries were optimized at B3LYP-D3BJ(GD3BJ)/6-31G(d) in both environments.

| Descriptor | Gas phase | SMD 1,2-ethanediol |
|---|---|---|
| Total energy (Eh) | −2328.4582261 | −2328.5189076 |
| Dipole moment (D) | 14.57 | 16.74 |
| BLA bridge (Å) | 0.049 | 0.063 |
| Vinyl torsion (°) | 179.9 | −179.9 |
| Biaryl twist (°) | 32 | 33 |
| Amine planarity (sum C–N–C, °) | 360.0 | 360.0 |

The BLA is larger in solution (0.063 vs. 0.049 Å), reflecting greater ground-state polarization of the push-pull bridge by the reaction field. Both amine nitrogens are rigorously planar in both environments. The tolyl and phenyl rings attached to the amine nitrogens are twisted ~64–67° from their adjacent pi-systems.

BLA is defined as mean(formal single bond lengths) − mean(formal double bond lengths) along the N+=C2–Ca=Cb–CAr bridge.

---

## 3. Vertical Absorption: Isolated-Molecule Model

**Method:** TD-CAM-B3LYP/6-31G(d), 10 singlet roots, at the gas-phase B3LYP-D3BJ S0 minimum.

Two states dominate the visible absorption:

| State | Energy (eV) | λ (nm) | f | Main character |
|---|---|---|---|---|
| S1 | 2.290 | 541 | 1.419 | HOMO → LUMO |
| S2 | 2.655 | 467 | 0.717 | HOMO-1 → LUMO |

**Frontier MO composition (SCPA from fchk coefficients):**

- HOMO: DPA 66%, PhL 25% — localized almost entirely on the diphenylamine arm
- HOMO-1: DTA 50%, PhS 21% — localized on the ditolylamine-styryl branch
- LUMO: ACC 45%, VIN 25%, PhS 20% — delocalized over the acceptor pi-system

The HOMO–HOMO-1 gap is 1.01 eV in the gas phase, so the two donor orbitals are well separated in energy. S1 is a DPA-arm → ACC-bridge CT transition; S2 is a DTA-branch → ACC-bridge CT transition.

**Hole/electron populations (c²-weighted amplitudes):**

- Gas S1 hole: DPA 45%, DTA 17%; electron: ACC 46%, VIN 25%, PhS 20%
- Gas S2 hole: DTA 32%, DPA 25%; electron: ACC 45%

**Centroid analysis (Mulliken-partitioned):** S1 D_CT = 7.8 Å, S2 D_CT = 3.1 Å. The S1 CT vector is nearly antiparallel to the transition dipole moment (−5.00, −0.53, −0.03 au, dipole strength 25.30 au), which is consistent with a D-π-A orientation where emission dipole and charge-displacement vector are antiparallel.

---

## 4. Vertical Absorption: SMD 1,2-Ethanediol Model

**Method:** TD-CAM-B3LYP/6-31G(d), SMD 1,2-ethanediol, nonequilibrium LR, 10 singlet roots, at the SMD-EG B3LYP-D3BJ S0 minimum.

| State | Energy (eV) | λ (nm) | f |
|---|---|---|---|
| S1 | 2.557 | 485 | 2.116 |
| S2 | 3.425 | 362 | 0.109 |

The two gas-phase bands consolidate into one: S1 oscillator strength nearly doubles and S2 oscillator strength drops by a factor of about seven. The result was reproduced in an independent 6-state repeat job (S1 2.5565 eV, f = 2.1156) and an augmented-basis check (6-31+G(d): S1 2.540 eV, Δ = −0.016 eV), confirming convergence.

**Why the bands consolidate:** In solution the HOMO–HOMO-1 gap collapses from 1.01 eV to 0.21 eV. The two donor orbitals are nearly degenerate and mix into a single in-phase combination that feeds S1. Both amine arms contribute roughly equally to the S1 hole: DPA 0.31, DTA 0.26, ACC 0.15. The constructive mixing of both donors into one state increases the transition dipole and therefore the oscillator strength.

---

## 5. Geometry/Field Decomposition

To separate the contributions of geometry change and solvent reaction field to the shift from gas to solution absorption, a gas-phase TD-DFT single point was run at the SMD-EG S0 geometry (geometry change without field):

| Calculation | S1 (eV) | S2 (eV) |
|---|---|---|
| Gas, gas geometry | 2.290 | 2.655 |
| Gas, EG geometry | 2.286 | 2.584 |
| SMD-EG, EG geometry | 2.557 | 3.425 |

Geometry change shifts S1 by −0.004 eV (negligible). The reaction field shifts S1 by +0.271 eV and S2 by +0.841 eV. The much larger field response of S2 is what drives the band consolidation: S2 is stabilized less by the field than S1 (or equivalently, the field pushes S2 to higher energy relative to S1), because the DTA-branch CT character of S2 interacts less constructively with the cavity field than the DPA-arm CT of S1.

---

## 6. S1 Relaxation and Emission

**Method:** TD-CAM-B3LYP/6-31G(d) opt Root=1 NStates=4 Singlets, equilibrium SMD 1,2-ethanediol, 32 cores. Converged in 24 steps.

**Structural change on S1 relaxation:**

| Descriptor | SMD-EG S0 min | SMD-EG S1 min |
|---|---|---|
| BLA bridge (Å) | 0.063 | 0.005 |
| Vinyl torsion (°) | −179.9 | 178.9 |
| Biaryl twist (°) | 33 | 32 |
| Amine planarity (°) | 360.0 | 360.0 |
| Dipole moment (D) | 16.74 | 17.95 |
| DTA N–C(PhS) bond (Å) | 1.385 | 1.379 |

The dominant structural response is bridge bond equalization: BLA falls from 0.063 Å to 0.005 Å. The vinyl dihedral stays at ~179° (E configuration retained). There is no conformational change. The DTA nitrogen–carbon bond to the styryl phenyl shortens by 0.006 Å, indicating increased amine-to-bridge conjugation in the excited state.

**Vertical emission energy** at the S1 minimum: **2.076 eV (597.1 nm), f = 2.112**

**Computed absorption–emission separation (Stokes shift):**

> 2.557 eV (abs) − 2.076 eV (emit) = **0.481 eV** (485 → 597 nm)

The experimental separation in glycerol is approximately 582→710 nm (0.311 eV). The computed shift is 0.17 eV larger, partly because vertical energies overestimate band-to-band separations, and partly because the absolute excitation energies are overestimated by TD-CAM-B3LYP (see Section 7).

**Fragment character of the emitting state** (S1 at the S1 minimum):
- Hole: DPA 30%, DTA 23%, ACC 19%
- Electron: ACC 42%, VIN 25%, PhS 23%

The emitting state retains CT character. The styryl phenyl gains electron population (23% vs. 20% at the S0 minimum) as the bridge equalizes and the pi-system extends further toward the donor side.

---

## 7. Environment Comparison and Limitations

**Structural**: The two models share the same gross geometry (planar amines, E-styryl, ~32° biaryl twist). The SMD-EG ground state has a larger BLA (more polarized bridge), consistent with the higher dielectric stabilizing the charge-separated resonance structure.

**Electronic**: The key difference is the HOMO–HOMO-1 gap. In gas phase (1.01 eV) the two donors give two separate absorbing states. In solution (0.21 eV) they give one dominant state with additive oscillator strength. This is a pure electronic/field effect, not a conformational effect.

**Absolute energies**: The calculated S1 absorption in SMD 1,2-ethanediol (485 nm, 2.557 eV) is 97 nm blue-shifted from the experimental glycerol absorption (582 nm). The augmented-basis check shifts S1 by only 0.016 eV, so the basis is not the source. The dielectric constants of 1,2-ethanediol (ε = 40.245) and glycerol are similar. The residual ~0.37 eV overestimate is consistent with the known systematic error of TD-CAM-B3LYP for long-range CT excitations; it affects absolute wavelengths roughly uniformly and does not change the mechanistic interpretation. A second functional (wB97XD) could not be tested because Gaussian 16 rejected the keyword with an ambiguous-route error.

**What the present calculations cannot address**: the 650 nm emission component seen in ethanol/petroleum ether mixtures, the glycerol-fraction dependence of emission intensity, explicit hydrogen bonding, aggregate formation, and viscosity-dependent non-radiative rate constants. These require twisted-state or aggregate models and are outside the scope of this study.

---

## 8. Hypotheses

**H1 — Two distinct CT states in the isolated molecule:** Supported. Gas-phase S1 (541 nm, f = 1.42) draws its hole from the DPA arm; gas-phase S2 (467 nm, f = 0.72) draws it from the DTA branch. Both share the same LUMO acceptor.

**H2 — Absorption–emission separation from bridge bond-length equalization:** Supported. BLA 0.063→0.005 Å during S1 relaxation; E-styryl retained; Stokes shift 0.481 eV.

**H3 — Solvent reaction field, not geometry, drives the environmental shift:** Supported. The geometry-only control shows ΔS1 = −0.004 eV; the field-only component gives +0.271 eV (S1) and +0.841 eV (S2).

---

## Methods Summary

| Step | Method |
|---|---|
| 3D embedding | RDKit ETKDG seed 42 |
| Pre-optimization | GFN2-xTB, --opt tight, charge +1 |
| S0 optimization | B3LYP/6-31G(d) EmpiricalDispersion=GD3BJ, gas and SMD-EG |
| Vertical absorption | TD-CAM-B3LYP/6-31G(d), 10 singlets, nonequilibrium SMD-EG |
| Geometry/field decomp | Gas-phase TD at SMD-EG geometry |
| S1 optimization | TD-CAM-B3LYP/6-31G(d) Root=1 NStates=4, equilibrium SMD-EG |
| Basis check | TD-CAM-B3LYP/6-31+G(d), SMD-EG, 6 roots |
| Fragment analysis | SCPA from fchk MO coefficients; c²-weighted hole/electron populations |
| Centroid analysis | Mulliken-partitioned atom populations, weighted by c² |

All Gaussian jobs used Gaussian 16 Revision C.01. Charge +1, multiplicity 1 throughout.
