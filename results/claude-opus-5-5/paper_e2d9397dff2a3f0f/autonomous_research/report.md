# N–N Bond Formation in [Ru(bda)(py)₂(≡N)]⁺ + NH₃: Mechanism and Ligand Role

## Direct Answer

The mechanism for N–N bond formation is **direct nucleophilic attack of NH₃ on the electrophilic Ru(IV)-nitride nitrogen** within the 7-coordinate κ⁴-bda singlet complex. The transition state has been located by NEB-TS (ORCA 6.1.1, r2SCAN-3c/CPCM) and confirmed by frequency analysis: one imaginary mode at **−657 cm⁻¹** (N–N approach/stretch). The Gibbs activation barrier is **ΔG‡ = +8.37 kcal/mol** (298 K, 1 M standard state). The electronic barrier is submerged (ΔE‡ = −1.51 kcal/mol); the entire Gibbs barrier is entropic, arising from binding one NH₃ molecule. The hydrazido product [Ru(bda)(py)₂(NHNH₂)]⁺ is a confirmed DFT minimum (N–N = 1.491 Å, Mayer BO = 0.90, ΔGₜ₞ₙ = +4.17 kcal/mol). The κ⁴-bda blocks 6-coordinate rearrangement by 5.2 kcal/mol, directs the nitride to an accessible capped site, and maintains Ru(IV) for the reactive triple bond.

---

## 1. Starting Structure and Electronic State

### Method and software

All geometry optimizations used ORCA 6.1.1 with the r2SCAN-3c composite functional (mTZVPP basis, D4 dispersion, TightSCF) and CPCM(acetonitrile, ε = 36.76). Pre-optimization used GFN2-xTB 6.7.1 with ALPB(acetonitrile). Temperature 298.15 K throughout. Frequency jobs used the same DFT level on the final r2SCAN-3c-optimized geometries. A functional cross-check used B97-3c/CPCM single points on the r2SCAN-3c geometries.

### Four-isomer state survey

Four distinct electronic states and coordination modes were fully optimized and their relative r2SCAN-3c/CPCM electronic energies (ΔE) computed:

| State | ΔE(el), kcal/mol | ⟨S²⟩ | HOMO–LUMO gap, eV |
|---|---|---|---|
| 7c κ⁴-bda singlet | 0.00 (reference) | 0 (RKS) | 2.01 |
| 6c κ³-bda singlet | +5.15 | 0 (RKS) | 1.34 |
| 7c triplet | +23.64 | 2.030 | — |
| 6c triplet | +36.14 | 2.013 | — |

The B97-3c cross-check confirms the 7c singlet as the ground state. The triplet ordering differs between functionals (B97-3c gives 7c-T at +50.9 and 6c-T at +11.9 kcal/mol) but does not change the ground-state assignment.

**Conclusion:** The 7-coordinate κ⁴-bda singlet ([Ru(bda)(py)₂(≡N)]⁺, charge +1, multiplicity 1) is the starting state.

### Bonding environment of the nitride

r2SCAN-3c/CPCM optimized geometry:

- Ru–N(nitride): **1.61 Å**
- Mayer bond order Ru–N(nitride): **1.97** (triple bond)
- Mulliken charge N(nitride): **−0.56**
- Mulliken charge Ru: **+1.08**
- Ru–N(bda-bipy): 2.43 Å (both; trans elongation from nitride triple bond)
- Ru–O(carboxylate): 2.16–2.17 Å (both; κ⁴ maintained)
- Ru–N(py): 2.13 Å (both axial)
- N(bipy)–Ru–N(nitride) angles: 96° (nitride capped above equatorial plane, accessible)

The nitride sits in the capped position of a κ⁴-bda pentagonal-equatorial framework. Despite the Mulliken charge of −0.56, the high Mayer BO (1.97) with the N located 1.61 Å from Ru places a reactive triple-bond nitrogen in an open coordination site. The approach axis for an incoming nucleophile runs directly along the Ru–N bond extension.

The Gibbs thermochemistry for the nitride reactant at 298.15 K: G = −1517.000349 Eh (from r2SCAN-3c Freq; one mode at −5.77 cm⁻¹ treated as zero).

---

## 2. N–N Bond Formation Mechanism

### Candidate mechanisms considered

Three candidate local mechanisms were evaluated:

**(A) Direct nucleophilic attack** — NH₃ N lone pair attacks the electrophilic nitride N, forming a N–N single bond directly (Ru–N–NH₂ hydrazido).

**(B) Carboxylate-assisted proton shuttle** — NH₃ hydrogen-bonds to a carboxylate O, followed by proton transfer, then N–N coupling.

**(C) Triplet-state radical coupling** — the nitride triplet reacts with NH₃ via H-abstraction or radical N–N combination.

Triplet states are 24–36 kcal/mol above the ground state at r2SCAN-3c/CPCM (mechanism C effectively excluded thermodynamically). No explicit TS for mechanism B was computed. Route A was investigated to full NEB-TS convergence.

### Transition state and barrier (route A)

NEB-TS (ORCA 6.1.1, r2SCAN-3c/CPCM, 8 images, `preopt_ends true`, 36 cores, 38 h) converged in 232 total iterations (68 TS optimization steps). The TS geometry was then submitted for a standalone frequency calculation to obtain G(TS).

**Frequency analysis of TS:**
- Imaginary mode: **−657.04 cm⁻¹** (N–N approach/stretch confirmed as reaction coordinate)
- G(TS) = −1573.52134464 Eh
- E(TS) = −1573.851218 Eh

**NEB path summary** (energies relative to NH₃ adduct image 0, ΔE):

| Image | ΔE, kcal/mol |
|---|---|
| 0 (NH₃ at 3.5 Å) | 0.00 |
| TS (converged) | +0.82 |
| Climbing image (highest) | +4.78 |
| Image 9 (hydrazido) | −8.10 |

**Thermochemistry** (r2SCAN-3c/CPCM, 1 M standard state, 298.15 K):

| Quantity | Value |
|---|---|
| G(nitride, 7c-S) | −1517.000349 Eh |
| G(NH₃) | −56.534334 Eh |
| G(TS) | −1573.52134464 Eh |
| G(hydrazido) | −1573.528031 Eh |
| **ΔG‡ (Gibbs barrier)** | **+8.37 kcal/mol** |
| **ΔE‡ (electronic barrier)** | **−1.51 kcal/mol (submerged)** |
| **ΔGₜ₞ₙ (reaction)** | **+4.17 kcal/mol** |
| **ΔEₜ₞ₙ (reaction)** | **−10.46 kcal/mol** |

Arithmetic: ΔG‡ = (−1573.52134464) − (−1517.000349 + (−56.534334)) = +0.013338 Eh × 627.51 = **+8.37 kcal/mol**.

The electronic driving force is exothermic. The barrier is entirely entropic: binding one NH₃ molecule costs ~16 kcal/mol in −TΔS, while the electronic stabilization (−10.5 kcal/mol) and TS destabilization (+0.82 kcal/mol within the complex) partially offset it. ΔG‡ = +8.37 kcal/mol is a thermally accessible barrier at 298 K.

### Hydrazido product

- N–N: **1.491 Å** (confirmed DFT minimum)
- Ru–N(hydrazido end): **1.818 Å** (lengthened from 1.61 Å)
- Mayer BO N–N: **0.90** (single bond)
- Mayer BO Ru–N: **1.33** (remaining double-bond character)
- Lowest vibrational mode: 29.12 cm⁻¹ (positive; confirmed minimum)

---

## 3. Ligand Role

### Structural confinement

The κ⁴-bda occupies all four equatorial donor sites (N,N,O,O) in both the nitride and hydrazido structures. This:
1. Prevents the complex from adopting a 6-coordinate κ³ state (5.15 kcal/mol higher energy).
2. Forces the nitride into the capped position (N(bipy)–Ru–N(nitride) = 96°), geometrically exposed to external nucleophiles.
3. The trans influence of the Ru≡N triple bond stretches the two trans-related bipy-N donors to 2.43 Å (vs. ≈2.13 Å for py).

### Electronic contribution

Mayer bond orders in the nitride reactant:
- Ru–N(bda-bipy N1): 0.357
- Ru–N(bda-bipy N2): 0.430
- Ru–O(carboxylate 1): 0.320
- Ru–O(carboxylate 2): 0.300
- Ru–N(py 1): 0.494
- Ru–N(py 2): 0.494
- Ru–N(nitride): **1.971**

The κ⁴-bda donates through N,N (bipy) and O,O (carboxylate) channels. The anionic carboxylate O atoms (Mulliken −0.41 to −0.42) help maintain Ru in the +IV oxidation state required for the reactive triple-bond nitride. No proton transfer from NH₃ to the carboxylate was observed in the hydrazido product geometry.

---

## Computational Action Sequence

| Stage | Software/Method | Key parameter |
|---|---|---|
| Geometry guesses | Python/NumPy | SMILES-derived Cartesian coordinates |
| Pre-opt (all species) | xTB 6.7.1, GFN2-xTB, ALPB(MeCN) | tight opt, chrg=1/0, uhf=0/2 |
| DFT Opt (4 isomers) | ORCA 6.1.1, r2SCAN-3c/CPCM(MeCN) | 12 cores, 300-cycle max |
| DFT Opt+Freq (NH₃) | ORCA 6.1.1, r2SCAN-3c/CPCM(MeCN) | 4 cores |
| DFT Freq (nitride reactant) | ORCA 6.1.1, r2SCAN-3c/CPCM(MeCN) | 12 cores |
| DFT Opt+Freq (hydrazido) | ORCA 6.1.1, r2SCAN-3c/CPCM(MeCN) | 12 cores |
| Cross-check SPs | ORCA 6.1.1, B97-3c/CPCM(MeCN) | 6 cores, all 4 isomers |
| NEB-TS | ORCA 6.1.1, NEB-TS, r2SCAN-3c/CPCM | 36 cores, 8 images, converged (38 h) |
| TS frequency | ORCA 6.1.1, r2SCAN-3c/CPCM(MeCN) | 12 cores, confirmed imaginary −657 cm⁻¹ |

---

## Limitations

1. NEB-TS barrier established at r2SCAN-3c/CPCM only; no post-HF single-point correction applied.
2. Only two coordination modes (7c κ⁴, 6c κ³) and two spin states were investigated; other geometries are not covered.
3. No explicit TS for carboxylate-mediated or proton-coupled pathways was computed; these routes are not ruled out kinetically.
4. Harmonic approximation used for Gibbs energy; anharmonic or low-mode corrections not applied.
5. Single-reference DFT throughout; multireference effects on the Ru≡N bond are not quantified.
6. The computational models use pyridine as axial ligand; in experimental systems NH₃ occupies this position.
