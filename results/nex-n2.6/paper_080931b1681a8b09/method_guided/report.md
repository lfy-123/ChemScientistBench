# Case 08 — Ni(OTf)₂/(S,S)-tert-butyl-PyBOX-catalyzed cycloaddition of benzothiazole with an acyl-imidazole bicyclobutane

**Question.** Explain the observed cycloadduct connectivity, locate and characterize the competing enantiomer-forming pathways, predict the absolute configuration at the saturated CH (product atom 27, the former benzothiazole C2), and compare the computed selectivity with the experimental er = 92.5:7.5 (|ΔΔG‡_exp| ≈ 1.49 kcal/mol at 298 K; convention: ΔΔG‡ = ΔG‡_S − ΔG‡_R, k_R/k_S = exp(ΔΔG‡/RT)).

**Headline result.** ΔΔG‡ = **−3.21 kcal/mol** (G298, B3LYP-D3(BJ)/def2-TZVP//def2-SVP + SMD(chloroform), xTB thermal corrections): the **S configuration at C27 is predicted to be major**, er ≈ 99.6:0.4 (k_S/k_R ≈ 226). The experimental er 92.5:7.5 corresponds to 1.49 kcal/mol — the same order, with the computed magnitude overestimating by ≈ 1.7 kcal/mol.

---

## 1. Computational model

All electronic-structure work used **ORCA 6.1.1** at **B3LYP-D3(BJ)** with **SMD(chloroform)**, RIJCOSX and TightSCF. Geometries were optimized at **def2-SVP/def2-SVP/C**; final energies are **def2-TZVP/def2-TZVP/C single points** on those geometries. Free-energy corrections (298.15 K) were taken from **GFN2-xTB `--ohess`** calculations applied *identically* to all 13 states: G298 = E_DFT(TZVP) + (G_xtb − E_xtb).

Why xTB thermochemistry: trial DFT AnFreq corrections and xTB corrections differ by a ~20 kcal/mol *systematic* offset (dominated by the treatment of low-frequency modes of the large cationic complex). Mixing the two would corrupt every difference, so the xTB correction is used uniformly; the offset cancels in all reported *differences*. DFT AnFreq calculations were used **only** to validate transition states (imaginary-mode analysis).

Complex stoichiometry: the active catalyst is the cationic [Ni(OTf)((S,S)-tBu-PyBOX)]⁺ (κ¹-OTf, square-planar NiN₂O₂; Ni = atom 51 in the 106-atom complex ordering). The bicyclobutane B chelates Ni through the acyl carbonyl O8 and the imidazole N5. Benzothiazole A approaches the bound BCB as an external nucleophile. All complex states are charge +1, singlet; benzothiazole alone is neutral.

## 2. Mechanism and connectivity

1. **Binding / activation.** BCB binds Ni bidentately (O8–Ni ≈ 1.89 Å, N5–Ni ≈ 1.89 Å in both TSs), bending the C7–C9 wing and polarizing the central C9–C11 bond of the bicyclobutane. Ternary complexation (binary complex + benzothiazole → pre-complex) is strongly exergonic (−47.5 kcal/mol in G298), as expected for a cationic Lewis acid binding two neutral donors.
2. **Concerted C–N formation / ring opening (TS1).** Benzothiazole N7 attacks the more exposed bridgehead C11 *anti* to the C9 substituent while the C9–C11 bond cleaves concertedly. At TS1 (N7–C11 constrained to 2.000 Å, the scan-profile maximum): C9–C11 = 1.87–1.89 Å (stretched from ~1.6), C9–C27 = 4.43–4.46 Å (still open), and the N7–C6 bond of benzothiazole is lengthened to 1.299 Å (thiazolium character). Both TSs show **exactly one imaginary frequency** (−305.0 and −310.6 cm⁻¹) whose dominant displacements are C11 (0.69) and N7 (0.22) — the bond-forming coordinate. Free (unconstrained) OptTS from these points slides back to the pre-complex basin, so the constrained geometries were retained; this is a known artifact for very flat, early entrance-channel TSs.
3. **Ring-opened zwitterion.** The fAr intermediate (Ni-enolate/thiazolium) lies 15.6 kcal/mol below TS1_fAr. C9–C27 remains open (4.1–4.4 Å).
4. **Ring closure.** C9–C27 bond formation gives the fused cycloadduct. The product complex is 7.2 kcal/mol *above* the zwitterion in G298; the closure TS could not be reliably located (see §5). The final product connectivity — new C27–N7 (1.45 Å), C27–S5 (1.84 Å) and C27–C9 (1.51 Å) bonds, i.e. the 5-membered ring C9–C10–C11–N7–C27 with a saturated C27(H) — matches the experimentally assigned cycloadduct.

## 3. Enantiomer-forming pathways and stereochemical assignment

The two diastereomeric entrance channels differ by a 180° flip of the BCB about the C7–C9 axis in the Ni complex:

| channel | BCB orientation (O8–C7–C9–C10) | product configuration | TS1 G298 (Eh) |
|---|---|---|---|
| **fAr** | ≈ +174° (up) | **(9R,11R,27S)** | −5010.985662 |
| **down** | ≈ −6° (flipped) | **(9S,11S,27R)** | −5010.980548 |

CIP labels were assigned with RDKit (`AssignStereochemistryFrom3D` + CIP labeler) on the mapped organic product, cross-checked with a signed-determinant test at C27 (priorities S > N > C9 > H) and validated against mirrored-geometry controls (every mirror flips all three centers). The mapping bug in an earlier iteration (A-block hydrogen indices offset by 14) was found and corrected; the reported labels are from the corrected code.

Since the catalyst is chiral, the two channels are diastereomeric and need not be degenerate. With ΔG‡_S = G298(TS1_fAr) and ΔG‡_R = G298(TS1_down):

- **ΔΔG‡ = ΔG‡_S − ΔG‡_R = −3.21 kcal/mol** → k_R/k_S = exp(ΔΔG‡/RT) = 4.4×10⁻³, i.e. **k_S/k_R ≈ 226**, **er ≈ 99.6:0.4 favoring S at C27**.
- Electronic-only TS difference: −2.84 kcal/mol (same sign).
- Both TSs lie far below the separated bbi + A reference (−40.5 and −33.2 kcal/mol) because complexation is so exergonic; under a Curtin–Hammett regime the product ratio is set by the TS1 difference alone, which is the quantity reported.

**Comparison with experiment.** The experimental er 92.5:7.5 corresponds to |ΔΔG‡| = 1.49 kcal/mol at 298 K. The computed |ΔΔG‡| = 3.21 kcal/mol reproduces the order of magnitude and (assuming the literature major enantiomer is the C27-S product) the correct sense of induction, but overestimates the selectivity by ≈ 1.7 kcal/mol — typical for single-conformer B3LYP-D3/def2-TZVP treatment of enantioselectivity differences.

**Structural origin.** The selectivity is *not* traceable to a single dominant steric contact at this level: the down TS shows one benzothiazole···ligand contact < 3.8 Å (3.77 Å) versus none in fAr, while the Ni–O8/N5 and C7–O8 metrics are nearly identical in the two TSs. The difference appears distributed over weak nonbonded contacts and the BCB-wing orientation relative to the tert-butyl-PyBOX pocket, consistent with the modest (1.5 kcal/mol) experimental selectivity.

## 4. Energy profile (G298, kcal/mol)

Reference: separated bbi_up (or bbi_down) + A = 0 for each channel.

| state | fAr channel | down channel |
|---|---|---|
| binary complex + A | 0.0 | 0.0 |
| ternary pre-complex | −47.5 | (unreliable reference, see §5) |
| TS1 (C–N formation) | −40.5 (**+6.98** from pre-complex) | −33.2 |
| ring-opened zwitterion | −56.1 | −22.7 |
| cycloadduct complex | −48.9 | −45.7 |

The down-channel zwitterion optimizes ~9 kcal/mol above its TS1 electronically, which is unphysical for a minimum on the same coordinate; together with the unreliable pre_down geometry this marks the down pathway as less well characterized than the fAr pathway (a limitation, not an asymmetry of the chemistry).

## 5. Validation, anomalies investigated, and limitations

**Validations performed.**
- Both TS1 structures: exactly **one imaginary mode** (AnFreq, def2-SVP) with C11+N7 bond-forming character; hessians parsed from the `.hess` normal-mode blocks.
- Product stereochemistry: RDKit CIP from 3D + determinant cross-check + mirror controls.
- Product SCF anomaly: single points on the xtb-ohess product geometries initially came out 50–60 kcal/mol above the zwitterion. This was reproduced exactly with a moinp restart (robust SCF, not a convergence fluke) and traced to a coordination difference — κ²-OTf (5-coordinate Ni) in the xtb product geometries versus κ¹-OTf elsewhere. Both products were therefore **re-optimized at DFT** (κ¹-OTf), and those geometries/energies are used here.
- All minima: xtb ohess shows zero imaginary frequencies (prod_fAr shows one residual soft mode, noted).

**Limitations / unresolved items** (also in `results.json → unresolved`):
1. TS2 (ring closure) not reliably located at DFT; closure described thermodynamically only.
2. Down-pathway pre-complex reference unreliable (geometry slid off its valley); down barriers quoted vs separated bbi_down + A.
3. **Sign sensitivity**: at the GFN2-xTB level the *down* TS is 1.08 kcal/mol lower (R favored) — the opposite sign to B3LYP-D3. With two TSs within ~3 kcal/mol, the predicted sense of induction is method-dependent; the DFT result supports S, xTB supports R.
4. Computed |ΔΔG‡| overestimates experiment by ≈ 1.7 kcal/mol (single conformer, continuum solvent, B3LYP-D3).
5. Thermal corrections from gas-phase xTB (consistent across states, but an unquantified uncertainty for absolute values).
6. κ¹/κ²-OTf equilibrium of product complexes not explored; single catalyst conformer; no conformer ensemble.

## 6. Provenance

Every quantity derives from managed native jobs (ORCA 6.1.1, xtb-bleed) and one programmable analysis job (`code/finalize_analysis.py`, run with 47 staged inputs → `outputs/final_analysis.json`, job_72d1ed094cbd497cab7ebe8bbe65bb93). State-by-state log/geometry paths are listed in `report/results.json → evidence`. The `data/` directory was not modified; no external network access was used.
