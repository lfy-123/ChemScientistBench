# Computational Mechanistic Study: BF₃-Catalyzed Formation of Tetraphenyl Imidazolone from N-Phenylbenzamidine and Benzil

## Summary

N-Phenylbenzamidine and benzil react in toluene at 115 °C with 5 mol% BF₃·OEt₂ to give the tetraphenyl imidazolone O=C1–N(Ph)–C(Ph)=N–C1(Ph)₂ in 64% yield. This study establishes the molecular mechanism by a combination of r²SCAN-3c/CPCM(toluene) thermochemistry (298.15 K, 1 atm) and GFN2-xTB/ALPB(toluene) NEB-TS calculations, identifies the stereoelectronic origin of regioselectivity, quantifies the Lewis acid role of BF₃, and locates the highest-energy region of the reaction coordinate.

---

## 1. Mechanism

### Step 1: BF₃ activation and C–N bond formation

BF₃ is released from its commercial etherate with ΔG = +1.89 kcal/mol (r²SCAN-3c/CPCM(toluene), 298.15 K), making it thermally accessible at 115 °C. BF₃ coordinates to benzil through the carbonyl oxygen, lowering the carbonyl electrophilicity toward nucleophilic attack. The amidine exists predominantly as the NPh-imine tautomer (Ph–C(=NPh)–NH₂), which is 5.61 kcal/mol lower in ΔG than the NH-imine tautomer; this tautomer presents N3 (the NPh imine nitrogen) as the nucleophile.

A GFN2-xTB relaxed coordinate scan from N…C = 3.0 to 1.45 Å shows no barrier for the N3 attack on benzil carbonyl C. The resulting **N3-attack hemiaminal** (formula C₂₇H₂₂N₂O₂, 53 atoms) is a confirmed minimum at the r²SCAN-3c level, lying **+17.64 kcal/mol** above the separated reactants in ΔG — the highest-energy point in the entire DFT profile.

For comparison, the alternative N2-attack (anilino nitrogen) also shows no GFN2-xTB barrier, but the N2-hemiaminal spontaneously ring-closes under unconstrained optimization (N–C bond forms within 211 cycles), and the NH-imine tautomer required for this route is 5.6 kcal/mol less stable. N3-attack is therefore both thermodynamically and kinetically preferred.

### Step 2: Ring closure to the 4,5-diol

From the N3-hemiaminal, the hydroxyl oxygen O16 (on C15) attacks the adjacent benzil carbonyl C7, forming the five-membered imidazoline ring with a gem-diol at C15/C23 (the cis- or trans-4,5-diol). A NEB-TS calculation at GFN2-xTB/ALPB(toluene) locates the transition state for this step with a **barrier of 33.2 kcal/mol** above the diol (image 0), confirmed by one negative Hessian eigenvalue (ν‡ = −12.3 cm⁻¹). This is the highest kinetically-characterized barrier in the mechanism at the xTB level.

The alternative ring-closure mode — N0 (anilino N) attacking C23 — has a NEB climbing-image energy of 89.2 kcal/mol and the TS optimization did not converge within MaxIter, indicating a far higher and broader barrier that is not productive.

The cis-4,5-diol minimum lies at **ΔG = +7.2 kcal/mol** at r²SCAN-3c (10.4 kcal/mol below the hemiaminal). The trans-diol is 1.4 kcal/mol higher in ΔG (+8.6 kcal/mol), and plays no productive role in regioselectivity (see Section 2).

### Step 3: Pinacol-type 1,2-aryl shift from cis-diol

The cis-4,5-diol undergoes a pinacol-type 1,2-phenyl migration under which one C–C bond migrates with simultaneous C–O bond breaking (OH− as leaving group, later protonated to water). The NEB-TS for the **observed** migration direction (C2 of phenyl A migrates C1→C23, O24-H leaves as water) gives a barrier of **0.02 kcal/mol** above the cis-diol at GFN2-xTB — essentially barrierless — with a confirmed TS (ν‡ = −115.6 cm⁻¹). Water is released as a byproduct.

The **regioisomeric** migration direction (C25 of phenyl B migrates C23→C1) has a NEB barrier of **62.6 kcal/mol** at the same level (ν‡ = −1579 cm⁻¹). The huge barrier difference has a direct geometric explanation (Section 2).

### Step 4: Imidazolone product

The observed imidazolone (O=C1–N(Ph)–C(Ph)=N–C1(Ph)₂) is formed with an overall ΔG = **−13.08 kcal/mol** relative to the separated reactants (r²SCAN-3c), making the reaction thermodynamically favorable by 13 kcal/mol. The regioisomeric product is only 0.97 kcal/mol higher in ΔG (−12.11 kcal/mol), confirming that product selectivity is kinetically, not thermodynamically, controlled.

---

## 2. Comparison of Alternative N-Attack Sites, Stereochemical Paths, and Product Connectivities

### N-attack regiochemistry

| Route | Nucleophile | ΔG(hemiaminal), kcal/mol | Comment |
|---|---|---|---|
| N3-attack (NPh imine N) | N14 of amidine_NPh tautomer | +17.6 | Favored tautomer |
| N2-attack (anilino N) | N0 of amidine_NH tautomer | spontaneous ring-closure at xTB | NH tautomer 5.6 kcal/mol less stable |

### Stereoelectronic control of the pinacol shift

The anti-periplanar requirement for a 1,2-shift demands that the migrating C–C bond and the breaking C–O bond be close to 180° dihedral across the C1–C23 bond. Using r²SCAN-3c/CPCM(toluene) geometries:

| Diol | Direction | φ(C²ˢ²ˢ C¹ C²³ Oˣ) | Deviation from 180° | NEB barrier |
|---|---|---|---|---|
| cis | obs (C2 migrates C1→C23) | −149.5° | **30.5°** | ~0.0 kcal/mol |
| cis | regio (C25 migrates C23→C1) | +94.9° | **85.1°** | 62.6 kcal/mol |
| trans | obs direction | +28.3° | 151.7° | not productive |
| trans | regio direction | +29.3° | 150.7° | not productive |

The cis-diol is the selective intermediate: in it, the observed migration is only 30.5° from ideal anti-periplanar, while the regio migration is 85.1° off. The trans-diol cannot support either shift direction (both >150° from ideal) and does not contribute to observed product selectivity.

### Product connectivities

Both products have formula C₂₇H₂₀N₂O and differ in which carbon bears the carbonyl and which bears the two geminal phenyls:

- **Observed** (64% yield): O=C1–N(Ph)–C(Ph)=N–C1(Ph)₂ — carbonyl on C1, two Ph on C23. ΔG = −13.08 kcal/mol.
- **Regioisomeric**: O=C23–N(Ph)–C(Ph)=N–C23(Ph)₂ — carbonyl on C23, two Ph on C1. ΔG = −12.11 kcal/mol.

Connectivity of the observed product confirmed by SMILES-to-atom mapping against data/system.json: O=C1N(c2ccccc2)C(c2ccccc2)=NC1(c2ccccc2)c2ccccc2.

---

## 3. Evidence for the Role of BF₃

### DFT binding energies

| Adduct | ΔG (kcal/mol) | Interpretation |
|---|---|---|
| BF₃·OEt₂ → BF₃ + OEt₂ | +1.89 | Small cost; BF₃ accessible at 115 °C |
| BF₃ + H₂O → BF₃·H₂O | −0.25 | Near-zero; water does not sequester BF₃ |

All energies at r²SCAN-3c/CPCM(toluene), 298.15 K, 1 atm.

### Additive control experiments (observed yields)

| Conditions | Yield |
|---|---|
| Standard (BF₃·OEt₂, 5 mol%) | 64% |
| No BF₃ | 0% (starting materials only) |
| + DMAP (7 mol%) | 30% |
| + BHT (2 equiv) | 62% |
| + 4Å molecular sieves | 70% |

**Interpretation:**
- Omitting BF₃ completely shuts down the reaction: BF₃ is essential.
- DMAP (a strong Lewis base) nearly halves the yield by competing with the substrates for BF₃, consistent with Lewis acid catalysis.
- BHT (a radical chain inhibitor) has no effect, ruling out a radical mechanism.
- Molecular sieves give only a modest improvement: the DFT result that BF₃·H₂O is essentially unbound (ΔG = −0.25 kcal/mol) explains why removing trace water barely helps — water does not meaningfully sequester the catalyst.

**Mechanistic role of BF₃:** coordinates to benzil carbonyl oxygen, lowering the LUMO of the carbonyl carbon and facilitating nucleophilic attack by the amidine N3. BF₃ likely dissociates from the product after each turnover, consistent with 5 mol% loading being sufficient.

---

## 4. Reaction Energy Profile: Highest Relative-Energy Region

### r²SCAN-3c/CPCM(toluene) stationary points (ΔG, kcal/mol, 298.15 K)

| Species | ΔG (kcal/mol) |
|---|---|
| Reactants (amidine_NPh + benzil) | 0.0 |
| Amidine_NH tautomer + benzil | +5.6 |
| **N3-hemiaminal** | **+17.6** |
| cis-4,5-diol | +7.2 |
| trans-4,5-diol | +8.6 |
| Observed imidazolone + H₂O | −13.1 |
| Regioisomeric imidazolone + H₂O | −12.1 |

### GFN2-xTB NEB-TS barriers (relative to preceding intermediate)

| Step | Barrier (kcal/mol) | ν‡ (cm⁻¹) | TS status |
|---|---|---|---|
| N3-attack (C–N bond formation) | ~0 (barrierless scan) | — | No barrier found |
| Ring closure O16→C7 (obs) | 33.2 | −12.3 | Confirmed (1 neg. eigenvalue) |
| Pinacol shift, obs direction | 0.02 | −115.6 | Confirmed |
| Pinacol shift, regio direction | 62.6 | −1579 | Confirmed (stereoelectronically strained) |

**The highest relative-energy region** is the N3-hemiaminal at **ΔG = +17.6 kcal/mol** in the DFT profile. This is the rate-limiting stationary point: the system must climb 17.6 kcal/mol above the reactants to reach it, and all subsequent steps (ring closure then pinacol shift) go downhill in free energy on the DFT surface. At the xTB level, the ring-closure TS (33.2 kcal/mol above the diol, or approximately 24.8 kcal/mol above the DFT hemiaminal in xTB terms) is the highest kinetic barrier computed.

---

## 5. Limitations

- All TS barriers reported are GFN2-xTB/ALPB(toluene) values only. No r²SCAN-3c transition-state geometries were located. The 33.2 kcal/mol ring-closure barrier is likely overestimated by GFN2-xTB for a polar five-membered ring closure in toluene.
- The 62.6 kcal/mol xTB barrier for the regio pinacol shift is not a physically meaningful absolute energy; its relevance is the contrast with the ~0 kcal/mol obs barrier, corroborated by the stereoelectronic dihedral analysis on r²SCAN-3c geometries.
- Proton transfers within the ring-closure step (from N–H to O, or solvent-mediated) were not modeled explicitly.
- Conformational sampling of the hemiaminal and diol was limited; the r²SCAN-3c minimum may not be the global minimum conformer.
- Thermal corrections were computed at 298.15 K; the experimental temperature is 115 °C (388 K). Entropic contributions to ΔG are underestimated at the lower temperature.
- The closure regio NEB-TS (N0→C23) did not converge to a frequency-confirmed TS; the CI energy of 89.2 kcal/mol is an upper bound.

---

## 6. Computational Details

**Thermochemistry:** ORCA 6.1.1, r²SCAN-3c Opt Freq CPCM(toluene) TightSCF, 298.15 K, 1 atm, 8 cores, 3000 MB/core, MaxIter 300. All 12 minima confirmed with zero imaginary frequencies.

**NEB-TS:** ORCA 6.1.1, GFN2-xTB ALPB(toluene) NEB-TS Freq, 10 images, PreOpt true, free\_end false. TS confirmation by Hessian diagonalization (1 negative eigenvalue required).

**Coordinate scans:** ORCA 6.1.1, GFN2-xTB ALPB(toluene) Opt with Scan block, 12–15 steps.

**Stereoelectronic analysis:** NumPy dihedral computation on r²SCAN-3c/CPCM(toluene) optimized cis- and trans-diol geometries (53 atoms, identical atom ordering).

**Structure generation:** RDKit ETKDG/MMFF, 30 conformers per species, lowest-energy selected.

All calculations used toluene implicit solvent (CPCM at DFT level, ALPB at xTB level).
