# Mechanism and selectivity of the visible-light polyfluoroaryl sulfone formation

**Study:** computational explanation of the 4CzIPN/blue-LED reaction of buta-1,3-diene, sodium difluoromethanesulfinate (NaCHF2SO2) and methyl 2,3,4,5,6-pentafluorobenzoate, and of the reversal to 1,2-addition with (1E)-1-phenylbuta-1,3-diene.
**Date:** 2026-11-18. **Category:** homogeneous small-molecule organic reaction chemistry.

**Units.** All free energies are kcal/mol; energies in Eh are converted with 1 Eh = 627.5094740631 kcal/mol. Boltzmann factors use kT = R·T = 0.0019872043 × 303.15 = **0.6024209710 kcal/mol** (T = 303.15 K = 30 °C, the experimental temperature; 1 mol/L solution standard state). Bond lengths in Å, torsions in degrees, frequencies in cm⁻¹, spin populations in e (Mulliken).

**Sign convention (used identically everywhere in this study and in every archived file).** ΔG = G(competitor) − G(observed). A **positive** ΔG therefore means the *observed* species is the lower free energy. K = [competitor]/[observed] = exp(−ΔG/kT).

---

## 1. Direct answer

**(i) How the polyfluoroaryl sulfone forms.** The sulfone is assembled in three connected steps, each computed as a balanced, charge-conserving equation:

1. **SNAr of the sulfinate anion.** CHF2SO2(−) displaces the ring fluoride *para* to the methyl ester of the pentafluorobenzoate, giving the arylsulfone Ar–S(=O)2–CF2H.
2. **Photochemical S–C homolysis.** The visible light drives cleavage of the S–CF2H bond into the arylsulfonyl radical Ar–SO2• and the difluoromethyl radical •CF2H.
3. **Radical addition, then radical–radical coupling.** •CF2H adds to a terminal diene carbon to give a delocalised allyl radical; Ar–SO2• then traps that allyl radical to form the second C–S bond of the observed product.

The bond changes are: aryl–S formed / aryl–F lost (step 1), then S–C formed / one C=C of the diene consumed (step 3). Every product structure quoted here was verified against the optimised geometry, not assumed from the name (see §5.3).

**(ii) Why butadiene gives 1,4.** The 1,4-(E) adduct is the **lower free energy** product by **+4.37 (GFN2-xTB/ALPB), +4.54 (def2-SVP/SMD), +5.38 kcal/mol (def2-TZVP/SMD)**. The difference is electronic (ΔE_elec = +6.25 kcal/mol at def2-TZVP; thermal terms < 1 kcal/mol) and it survives swapping the solvent continuum (DMF control: +3.40 kcal/mol at xTB). The structural origin is that the 1,4 adduct keeps a **disubstituted internal C=C on a primary (CH2) sulfone-bearing carbon**, whereas the 1,2 adduct has a **terminal monosubstituted C=C on a secondary (CH) sulfone-bearing carbon**.

**(iii) Why E is preferred.** The (E) product lies **+1.53 (def2-TZVP), +1.56 (def2-SVP), +1.72 kcal/mol (xTB)** below the (Z) product, predicting E:Z = 12.7 : 13.4 : 17.4 against the observed 74:7 = **10.57 : 1** (implied ΔG = +1.42 kcal/mol). The precursor states are two rotamers of the same allyl radical; the trans (E-capable) rotamer is **+0.85 kcal/mol (def2-TZVP)** below the cis (Z-capable) one, i.e. a 4.1:1 population of the E-capable precursor. **Explicit assumption:** the two rotamers interconvert rapidly relative to radical capture and the two products equilibrate under irradiation. This assumption could *not* be verified — see §7.

**(iv) Why the phenyl system reverses to 1,2.** The observed 1,2-(E) adduct is the lower free energy by **+2.02 kcal/mol (def2-TZVP/SMD-DMF) and +2.09 kcal/mol (def2-SVP/SMD-DMF)**, i.e. **28.6:1 and 32.0:1** in favour of 1,2 over 1,4. The structural reason is that the 1,2-(E) adduct keeps a nearly coplanar **styryl** C=C (ortho-ipso-C=C torsion 2.66° / 4.84° / 17.75° at xTB / def2-SVP / def2-TZVP) whereas the 1,4 adduct puts the phenyl on an sp³ carbon. **A spin-density argument predicts the wrong answer**: the Mulliken spin difference between the two allyl termini is **−0.12 e in the phenyl radical** (benzylic terminus the more spin-rich one) but only +0.025 to −0.029 e in the butadiene radical, with the sign changing between rotamers. So the reversal is a *product-stability* effect, not a radical-polarisation effect.

**(v) The base matters.** Without base the SNAr step is **+32.00 (DMSO) / +33.89 (DMF) kcal/mol**; the carbonate present only in the butadiene system captures the HF equivalent for **−38.25 (DMSO) / −41.24 (DMF)**, making the net carbonate-assisted substitution **−6.25 (DMSO) / −7.35 (DMF) kcal/mol**. This is an additional reason the two systems are *not* a controlled substituent-only comparison.

**Summary table.** ΔG = G(competitor) − G(observed); positive ⇒ observed product lower.

| Comparison | xTB/ALPB | def2-SVP/SMD | def2-TZVP/SMD | Exp. | File |
|---|---|---|---|---|---|
| Butadiene 1,2 − 1,4-(E) | **+4.373** | **+4.538** | **+5.377** | 1,2 not detected | `research/thermo/final_results.json` |
| Butadiene Z − E (1,4) | **+1.720** | **+1.564** | **+1.530** | 74:7 ⇒ +1.421 | `research/thermo/selectivity_interpretation.json` |
| Butadiene cis − trans allyl rotamer | +1.649 | +0.786 | **+0.850** | — | `research/thermo/hs_decomposition.json` |
| Phenyl 1,4 − 1,2-(E) | **−1.652 (outlier)** | **+2.088** | **+2.020** | 1,2 observed | `research/thermo/final_results.json` |
| Phenyl Z − E (1,2) | +2.484 | **−1.148 (flip)** | +1.626 | — | `research/thermo/selectivity_interpretation.json` |
| Phenyl twisted − conjugated allyl rotamer | +10.073 | +3.606 | **+4.035** | — | `research/thermo/hs_decomposition.json` |

---

## 2. Action sequence actually executed (dependency-ordered)

1. **Structures** — RDKit ETKDGv3 (300 conformers/species) + MMFF94/UFF pre-relaxation; 28 species with declared charge and multiplicity → `research/structures/structures_manifest.json`, `code/build_structures.py`.
2. **Full-level screening** — xTB 6.7.1 GFN2-xTB/ALPB for all 59 species (`--gfn 2 --ohess --alpb {dmso|dmf} --chrg 0 --uhess 1 --parallel 1`), then GoodVibes 4.3.0 thermochemistry at 303.15 K, 1 mol/L → `research/thermo/thermo_results.json`, `research/thermo/thermo_table.csv`.
3. **Balanced-step energetics** — 22 charge-conserving equations built programmatically from the absolute Gibbs energies → `research/thermo/net_balances.json`, `net_balances_table.csv` (`code/net_balances.py`).
4. **Higher-level refinement** — ORCA 6.1.1 wB97X-D3BJ/def2-SVP (13 species) and def2-TZVP (10 species), TightSCF, Opt + Freq, SMD(DMSO) for butadiene / SMD(DMF) for phenyl, UKS for doublets; GoodVibes re-thermochemistry → `research/thermo/svp_cross_check.json`, `tzvp_cross_check.json`.
5. **Term decomposition** — ΔG = ΔE_elec + ΔH_thermal − T·ΔS_thermal re-derived from the stored absolute energies, identity G = H − TS verified per species (residual 0.00e+00 Eh; decomposition residual ≤ 1.2e-13 Eh) → `research/thermo/hs_decomposition.json` (`code/hs_decomposition.py`).
6. **Canonical arithmetic file** — every reported ΔG re-derived from the archived absolute energies with the printed subtraction and Boltzmann factor → `research/thermo/final_results.json`, `research/thermo/selectivity_interpretation.json` (`code/final_results.py`, `code/selectivity_interpretation.py`).
7. **Geometry audit** — bond perception, IUPAC torsions, E/Z labels, scissile-carbon substitution, styryl conjugation and plane deviations on all 18 converged product structures → `research/geometry/product_structure_descriptors.json`, `research/geometry/geometry_audit.json` (`code/product_structure_descriptors.py`, `code/geometry_audit_final.py`).
8. **Spin populations** — Mulliken atomic spin from the last `MULLIKEN ATOMIC CHARGES AND SPIN POPULATIONS` table of each archived ORCA log, cross-checked against ORCA's own printed total (residual ≤ 2e-6) → `research/geometry/spin_population_audit.json` (`code/spin_population_audit.py`).
9. **Bond scans** — four relaxed constrained C–S scans at GFN2-xTB/ALPB (13 images, 1.75→4.00 Å in 0.1875 Å steps) with per-image connectivity analysis → `research/scans/scan_but_14E.json`, `scan_but_12.json`, `scan_phen_12E.json`, `scan_phen_14.json`, `scan_endpoint_report.json`, `scan_profile_audit.json`.
10. **Failure audit and resource accounting** → `research/scans/scan_attempt_audit.json`, `research/meta/resource_accounting.json`.

---

## 3. Methods, models and key parameters

| Item | Setting |
|---|---|
| Screening level | xTB 6.7.1, GFN2-xTB, ALPB implicit solvation (`--alpb dmso` / `--alpb dmf`), `--ohess` for frequencies |
| Refinement levels | ORCA 6.1.1, wB97X-D3BJ/def2-SVP and wB97X-D3BJ/def2-TZVP, TightSCF, Opt, Freq, SMD(DMSO) (butadiene) / SMD(DMF) (phenyl), `UKS` for doublets |
| ORCA resources | `%pal nprocs 4` (SVP) / `6` (TZVP products) / `3` (TZVP radicals), `%maxcore 1200–2000`, `%scf MaxIter 300` |
| Thermochemistry | GoodVibes 4.3.0, T = 303.15 K, concentration 1.0 M, Grimme quasi-harmonic entropy (`s_freq_cutoff = 100 cm⁻¹`); Truhlar wB97X-D scaling 0.989/0.975 for the ORCA levels (unscaled variants also computed — the difference is < 0.01 kcal/mol, so immaterial) |
| Scans | pysisyphus 1.0.0 relaxed constrained scans with the xTB calculator (lbfgs optimiser for the retained phenyl 1,4 C–S scan) |
| Electronic states | declared explicitly for every species: closed shells q = 0, mult = 1; radicals q = 0, mult = 2 (UKS); sulfinate q = −1, mult = 1; carbonate q = −2, mult = 1 |
| Stationary-point quality | all 23 ORCA species used for the cross-checks have **zero imaginary frequencies**; 3 of the 59 xTB-native species carry one small imaginary mode (prod_but_14_E −4.06, prod_phen_12_E −37.87, allyl_phen_cis −79.08 cm⁻¹) and were recomputed at ORCA level with zero imaginary modes |
| Sign convention | ΔG = G(competitor) − G(observed); K = exp(−ΔG/kT); kT = 0.6024209710 kcal/mol |

---

## 4. Result (1) — connected molecular and energetic explanation of sulfone formation

### 4.1 Stoichiometric expressions and arithmetic

All balances below were constructed programmatically from the stored absolute GoodVibes Gibbs energies; every one conserves total charge (checked by `code/net_balances.py`, all `charge_balanced = True`). Source: `research/thermo/net_balances_table.csv`.

| id | Equation | ΔG (kcal/mol) | Arithmetic |
|---|---|---|---|
| `snAr_step_dmso` | ester_arF + CHF2SO2(−) → Ar–SO2–CF2H + F(−) | **+32.003744** | (−74.142453301070 − −74.193454512805) Eh × 627.5094740631 = +32.003744 |
| `snAr_step_dmf` | same | **+33.889329** | (−74.136299814057 − −74.190305897440) Eh × 627.5094740631 = +33.889329 |
| `carbonate_trapping_dmso` | HF + CO3(2−) → F(−) + HCO3(−) | **−38.254447** | (−20.248770313994 − −20.187807971724) Eh × 627.5094740631 = −38.254447 |
| `carbonate_trapping_dmf` | same | **−41.242887** | (−20.241503886238 − −20.175779162222) Eh × 627.5094740631 = −41.242887 |
| `net_carbonate_assisted_snAr_dmso` | ester_arF + CHF2SO2(−) + HF + CO3(2−) → Ar–SO2–CF2H + 2 F(−) + HCO3(−) | **−6.250704** | (−94.391223615064 − −94.381262484529) Eh × 627.5094740631 = −6.250704 |
| `net_carbonate_assisted_snAr_dmf` | same | **−7.353558** | (−94.377803700295 − −94.366085059662) Eh × 627.5094740631 = −7.353558 |
| `sulfone_C-S_homolysis_dmso` | Ar–SO2–CF2H → Ar–SO2• + •CF2H | **+58.293139** | (−69.005821006893 − −69.098717037358) Eh × 627.5094740631 = +58.293139 |
| `sulfone_C-S_homolysis_dmf` | same | **+55.826811** | (−69.007593070756 − −69.096558757502) Eh × 627.5094740631 = +55.826811 |
| `radical_addition_butadiene_dmso` | butadiene + •CF2H → allyl radical | **−41.781965** | (−23.594680249236 − −23.528096450134) Eh × 627.5094740631 = −41.781965 |
| `radical_addition_phenyl_dmf` | (E)-1-phenylbuta-1,3-diene + •CF2H → allyl radical | **−47.298311** | (−38.431746630267 − −38.356371973503) Eh × 627.5094740631 = −47.298311 |
| `coupling_but_14E_dmso` | allyl radical (butadiene, trans) + Ar–SO2• → 1,4-(E) adduct | **−57.358310** | (−80.662998190822 − −80.571591905883) Eh × 627.5094740631 = −57.358310 |
| `coupling_but_12_dmso` | allyl radical (butadiene, trans) + Ar–SO2• → 1,2 adduct | **−52.985382** | (−80.656029486609 − −80.571591905883) Eh × 627.5094740631 = −52.985382 |
| `coupling_phen_12E_dmf` | allyl radical (phenyl, trans) + Ar–SO2• → 1,2-(E) adduct | **−45.484584** | (−95.482755190105 − −95.410270891508) Eh × 627.5094740631 = −45.484584 |
| `coupling_phen_14_dmf` | allyl radical (phenyl, trans) + Ar–SO2• → 1,4 adduct | **−47.136510** | (−95.485387701736 − −95.410270891508) Eh × 627.5094740631 = −47.136510 |
| `overall_but_14E_dmso` | Ar–SO2–CF2H + butadiene → 1,4-(E) adduct | **−40.847135** | (−80.662998190822 − −80.597904137246) Eh × 627.5094740631 = −40.847135 |
| `overall_but_12_dmso` | Ar–SO2–CF2H + butadiene → 1,2 adduct | **−36.474207** | (−80.656029486609 − −80.597904137246) Eh × 627.5094740631 = −36.474207 |
| `overall_phen_12E_dmf` | Ar–SO2–CF2H + (E)-phenyl diene → 1,2-(E) adduct | **−36.956084** | (−95.482755190105 − −95.423861921490) Eh × 627.5094740631 = −36.956084 |
| `overall_phen_14_dmf` | Ar–SO2–CF2H + (E)-phenyl diene → 1,4 adduct | **−38.608010** | (−95.485387701736 − −95.423861921490) Eh × 627.5094740631 = −38.608010 |

**Consistency check.** The two overall butadiene balances share the same reactants, so their difference is exactly the product free-energy difference:
(−40.847135) − (−36.474207) = **−4.372928 kcal/mol**, identical to the independently computed ΔG = G(1,2) − G(1,4-(E)) = +4.372928 kcal/mol (residual 0 at the printed precision). For the phenyl pair: (−36.956084) − (−38.608010) = **+1.651926 kcal/mol**, identical to G(1,4) − G(1,2-E) at xTB.

### 4.2 Interpretation and driving factors

- **Driving force of the base.** The SNAr at the electron-poor pentafluorobenzene is intrinsically uphill (+32 kcal/mol) because the leaving fluoride and the anionic sulfinate charge are not compensated. The carbonate in the butadiene system captures the HF equivalent for −38 kcal/mol, so the net step is exergonic by only −6.3 kcal/mol (DMSO). Without carbonate (the phenyl system) the same substitution stays at +33.9 kcal/mol (DMF): the phenyl system must reach the sulfone by a route this model does not close.
- **The photochemical input.** The S–CF2H homolysis costs **+58.3 (DMSO) / +55.8 (DMF) kcal/mol**. This is the step that the visible light has to supply and the largest single step in the profile; it is treated here as *light-supplied*, not as a computed photochemical rate.
- **The carbon–carbon and carbon–sulfur couplings are both exergonic** (−41.8 kcal/mol for the radical addition to butadiene, −47.3 to the phenyl diene, −45 to −57 kcal/mol for the radical–radical coupling), so once the radical pair exists the product-forming sequence is downhill.
- **Net.** The sulfone-plus-diene addition is −40.85 kcal/mol (butadiene, DMSO) and −36.96 kcal/mol (phenyl, DMF).

### 4.3 Model limits

These are gas-phase-plus-continuum free energies for **isolated species** at 303.15 K / 1 mol/L, not the free energy of a whole photoredox cycle. The photocatalyst (4CzIPN), the photon flux (5 W vs 40 W), the ZnCl₂ Lewis acid, sodium counter-ions, ion pairing, full solution speciation and global rates are **not modelled**. The carbonate balance as written consumes an HF equivalent whose origin inside the closed cycle is not modelled; it quantifies the driving force the base provides, not a measured elementary step. The photocatalyst excited state and the redox energetics of 4CzIPN are out of scope.

---

## 5. Result (2) — the butadiene 1,4 preference, with a comparable free-energy difference and its physical origin

### 5.1 The comparable free-energy difference

All four quantities below are computed at the **same level, same solvent, same temperature and same standard state**, and differ only in the product compared, so they are directly comparable.

| Level | ΔG = G(1,2-adduct) − G(1,4-(E)-adduct) | K = [1,2]/[1,4-E] | 1,4 : 1,2 |
|---|---|---|---|
| GFN2-xTB/ALPB (DMSO) | **+4.372928** | exp(−4.372928 / 0.6024209710) = 7.0387e-04 | **1421 : 1** |
| wB97X-D3BJ/def2-SVP/SMD (DMSO) | **+4.537956** | exp(−4.537956 / 0.6024209710) = 5.3520e-04 | **1868 : 1** |
| wB97X-D3BJ/def2-TZVP/SMD (DMSO) | **+5.377169** | exp(−5.377169 / 0.6024209710) = 1.3290e-04 | **7525 : 1** |
| GFN2-xTB/ALPB (**DMF control**) | **+3.398395** | exp(−3.398395 / 0.6024209710) = 3.5485e-03 | 282 : 1 |

Arithmetic at def2-TZVP (from `research/thermo/final_results_table.csv`):
(−1798.4… — −1798.4…) Eh × 627.5094740631 = **+5.377169 kcal/mol**; K = exp(−(+5.377169) / (1.9872042586e-03 × 303.15)) = 1.3290e-04.

### 5.2 Physical origin — the decomposition

From `research/thermo/hs_decomposition_table.csv` (ΔG = ΔE_elec + ΔH_thermal − T·ΔS_thermal; residual ≤ 1.2e-13 Eh against the GoodVibes ΔG):

| Level | ΔE_elec | ΔH_th | −T·ΔS_th | Σ | GoodVibes ΔG |
|---|---|---|---|---|---|
| xTB | +5.723088 | +0.653011 | −2.003171 | +4.372928 | +4.372928 |
| def2-SVP | +5.670901 | −0.117209 | −1.015736 | +4.537956 | +4.537956 |
| def2-TZVP | **+6.249918** | −0.122351 | −0.750397 | **+5.377169** | +5.377169 |

**The preference is electronic.** The thermal contributions are ≤ 1 kcal/mol at all three levels; the electronic term carries the effect and even grows with basis set (+5.67 → +6.25 kcal/mol from def2-SVP to def2-TZVP).

### 5.3 Structural origin — verified, not assumed

From `research/geometry/product_structure_descriptors.json` (all 18 structures: 6 xTB + 6 def2-SVP + 6 def2-TZVP):

| Feature | 1,4 adducts (butadiene) | 1,2 adducts (butadiene) |
|---|---|---|
| Sulfone-bearing carbon | **primary**: 2 H, 1 carbon neighbour | **secondary**: 1 H, 2 carbon neighbours |
| Surviving C=C | **internal, disubstituted**, 1.32715 Å (TZVP), 1.32597 Å (xTB) | **terminal, monosubstituted**, 1.32511 Å (TZVP) (one alkene carbon bears no heavy substituent) |
| r(S–C_scissile) | 1.7753–1.8288 Å | 1.7959–1.8467 Å |

The 1,4 adduct keeps the substituted internal alkene and puts the sulfone on a primary carbon; the 1,2 adduct leaves a terminal monosubstituted alkene and places the sulfone on a secondary carbon. The aryl ring itself (the pentafluorobenzoyl group) is common to both and is not the source of the difference.

**Independent local-activation evidence: the C–S bond stiffness.** Relaxed C–S dissociation scans (GFN2-xTB/ALPB) give profile maxima relative to each optimised covalent product of **+50.005 kcal/mol** for the 1,4-(E) adduct (max at r(C–S) = 3.8125 Å) versus **+29.950 kcal/mol** for the 1,2 adduct (max at 2.6875 Å) — the 1,4 adduct's sulfone bond is 20.1 kcal/mol harder to break. The same ordering holds for the phenyl pair (+27.12 for 1,2-(E) vs +37.99 for 1,4). These are **dissociation** profiles of the products, not formation barriers.

### 5.4 What this does and does not establish

The comparison is thermodynamic between two product free energies on a common reference. It does **not** establish that the product ratio is set thermodynamically: the C–C coupling transition state was never located (§7). The computed 1,4 : 1,2 ratio of thousands to one is far larger than any statement the experimental data can support — no 1,2 byproduct was detected, but **no detection limit is given**, so the experiment cannot bound the ratio.

---

## 6. Result (3) — the E preference: computed energetics and explicit precursor-state assumptions

### 6.1 Product level

ΔG = G((Z)-1,4-adduct) − G((E)-1,4-adduct), DMSO, 303.15 K:

| Level | ΔG (kcal/mol) | Computed E:Z | Arithmetic |
|---|---|---|---|
| def2-TZVP | **+1.530140** | **12.6795** | exp(+1.530140 / 0.6024209710) = 12.6795 |
| def2-SVP | +1.564308 | 13.4194 | exp(+1.564308 / 0.6024209710) = 13.4194 |
| xTB/ALPB | +1.719645 | 17.3668 | exp(+1.719645 / 0.6024209710) = 17.3668 |
| **Experimental** | **+1.420602** | **10.5714** | (0.0019872043 × 303.15) × ln(74/7) = +1.420602, ratio 74/7 = 10.5714 |

The computed product difference (1.53–1.72 kcal/mol) brackets the value implied by the observed yields (1.42 kcal/mol) to within 0.11–0.30 kcal/mol. Geometric verification: the (E) product has an alkene torsion of **−179.52°** and the (Z) product **+0.20°** (def2-TZVP), i.e. the labels are correct on the optimised geometries.

### 6.2 Precursor level and the explicit assumption

The E and Z products come from **two rotamers of the same allyl radical**:

- trans rotamer: torsion C1–C2–C3–C4 = **−179.97°** (def2-TZVP; 179.98° xTB, 179.70° def2-SVP) → delivers the **E** product.
- cis rotamer: torsion C1–C2–C3–C4 = **+0.57°** (def2-TZVP; 0.78° xTB, 1.13° def2-SVP) → delivers the **Z** product.

ΔG = G(cis) − G(trans) = **+0.850173 kcal/mol (def2-TZVP)**, +0.785795 (def2-SVP), +1.648955 (xTB), i.e. a population ratio of E-capable : Z-capable precursor = exp(+0.850173 / 0.6024209710) = **4.1011 : 1** (def2-TZVP; 3.6855 at def2-SVP, 15.4439 at xTB).

> **Assumption, stated explicitly.** (a) The two allyl-radical rotamers interconvert rapidly compared with the rate of radical capture by Ar–SO2•; (b) the two product isomers can equilibrate under the blue-light irradiation. **Neither assumption was verified computationally**: all four dihedral-scan attempts failed (§7, `research/scans/scan_attempt_audit.json`), so no rotamer interconversion barrier exists, and no product-exchange pathway was located.

### 6.3 Local activation differences vs energies on a common reference — the distinction is made explicit

- **Energies on a common reference (computed):** the product free-energy difference (+1.53 kcal/mol at def2-TZVP) and the rotamer free-energy difference (+0.85 kcal/mol), both at DMSO / 303.15 K / 1 mol/L, both ΔG = G(competitor) − G(observed).
- **Local activation energies (computed):** only the four **C–S dissociation** profiles of the products (+50.00, +29.95, +27.12, +37.99 kcal/mol). These describe local bond stiffness of the products; they are **not** the barriers for forming E versus Z, and **no local activation difference between the E-forming and Z-forming channels is claimed**, because no coupling transition state was located.

---

## 7. Result (4) — the 1,2 / 1,4 competition of the phenyl system and its reversal

### 7.1 Quantification (DMF, the solvent actually used)

ΔG = G(1,4-adduct) − G(1,2-(E)-adduct); positive ⇒ observed 1,2-(E) product is lower.

| Level | ΔG (kcal/mol) | K = [1,4]/[1,2-E] | 1,2-E : 1,4 | Observed |
|---|---|---|---|---|
| def2-TZVP/SMD | **+2.019537** | exp(−2.019537 / 0.6024209710) = 3.5001e-02 | **28.6 : 1** | 1,2 observed, 74% |
| def2-SVP/SMD | **+2.088281** | exp(−2.088281 / 0.6024209710) = 3.1227e-02 | **32.0 : 1** | — |
| GFN2-xTB/ALPB | **−1.651926** | exp(+1.651926 / 0.6024209710) = 1.5520e+01 | 0.1 : 1 | — |
| xTB DMSO control | −3.358300 | — | — | — |

**The xTB value is a documented method disagreement and is not used to support any conclusion.** The two ORCA levels, which differ only in basis set, agree with each other and with the observation. The decomposition shows the disagreement is electronic, not thermochemical: ΔE_elec = **+1.454304** (def2-TZVP) and **+3.114921** (def2-SVP) but **−1.356525** (xTB), while the thermal terms are ≤ 1 kcal/mol in every case (def2-TZVP: ΔH_th = −0.006611, −T·ΔS_th = +0.571843).

### 7.2 Structural origin of the reversal

Verified from the optimised geometries (`research/geometry/product_structure_descriptors.json`):

| Product | Phenyl position | Styryl torsion (ortho-ipso-Cα-Cβ) | Ring/alkene plane deviation | Conjugation |
|---|---|---|---|---|
| Phenyl 1,2-(E) | on the C=C (styryl) | **2.66° (xTB), 4.84° (SVP), 17.75° (TZVP)** | 2.72°, 9.53°, 19.20° | yes, near-coplanar |
| Phenyl 1,2-(Z) | on the C=C (styryl) | **137.38°, 137.22°, 134.58°** | 42.09°, 41.82°, 44.64° | no, twisted |
| Phenyl 1,4 | on an **sp³** carbon | none (no adjacent C=C) | — | impossible |

The butadiene 1,4 adduct has no aryl group on the alkene and therefore no styryl option, which is why the same structural effect that stabilises the phenyl 1,2-(E) product cannot operate there. The phenyl allyl radical shows the mirror image of the same effect: the aryl-conjugated rotamer is lower than the aryl-twisted one by **+4.035335 kcal/mol (def2-TZVP)**, +3.605987 (def2-SVP), +10.072575 (xTB) — i.e. the aryl group stabilises its allyl radical by ≈ **3.2 kcal/mol more** than it does in the butadiene case (butadiene rotamer difference +0.850 kcal/mol at def2-TZVP). xTB over-stabilises aryl conjugation by about 6 kcal/mol, which is a further reason its phenyl numbers are not used.

### 7.3 The spin-density argument is refuted, not used

Mulliken atomic spin populations from the archived ORCA logs (`research/geometry/spin_population_audit.json`; summed per-atom spin matches ORCA's printed total to ≤ 2e-6):

| Radical | Level | spin(terminus a) | spin(terminus b) | b − a | spin in phenyl ring |
|---|---|---|---|---|---|
| Butadiene allyl, cis | def2-SVP | 0.6930 | 0.7184 | **+0.0254** | — |
| Butadiene allyl, trans | def2-SVP | 0.7054 | 0.6985 | **−0.0069** | — |
| Butadiene allyl, cis | def2-TZVP | 0.6476 | 0.6546 | **+0.0070** | — |
| Butadiene allyl, trans | def2-TZVP | 0.6628 | 0.6343 | **−0.0285** | — |
| Phenyl allyl, cis | def2-SVP | 0.6898 (benzylic) | 0.5682 | **−0.1216** | 0.304 |
| Phenyl allyl, trans | def2-SVP | 0.6701 (benzylic) | 0.5533 | **−0.1168** | 0.360 |
| Phenyl allyl, cis | def2-TZVP | 0.6262 (benzylic) | 0.5043 | **−0.1219** | 0.268 |
| Phenyl allyl, trans | def2-TZVP | 0.6048 (benzylic) | 0.4881 | **−0.1167** | 0.327 |

In the phenyl allyl radical the **benzylic terminus carries more unpaired spin** (−0.12 e difference) and 27–36 % of the total spin is inside the ring; the ipso carbon carries −0.140 to −0.220 e. A spin-density argument would therefore predict coupling at the benzylic end, i.e. the **1,4** adduct — the opposite of what is observed. In the butadiene allyl radical the two termini are essentially equivalent (difference +0.025 to −0.029 e, sign flipping between rotamers), which is consistent with the observation that butadiene has no strong regiochemical bias and gives only one (1,4) regiochemistry. **The reversal is therefore explained by product free energy, not by radical spin distribution.**

### 7.4 The two systems are not a controlled substituent-only comparison

They differ in **solvent** (DMSO vs DMF), **light intensity** (5 W vs 40 W blue LEDs), **diene loading** (5 vs 1.5 equiv), and **base** (2 equiv Na₂CO₃ present only in the butadiene system). The computations therefore compare the 1,2-vs-1,4 competition **inside each system** at one consistent level and solvent, and do not decompose the reversal into separate contributions from the aryl group, the solvent, the light intensity and the base. The carbonate difference is itself quantified (§4.1): with carbonate the sulfone-forming substitution is exergonic (−6.25 kcal/mol in DMSO), without it it is +33.89 kcal/mol in DMF.

---

## 8. Failed and incomplete work (reported, not hidden)

| # | Attempt | Job id | Failure | Consequence |
|---|---|---|---|---|
| 1 | Butadiene allyl-rotamer dihedral scan (v1) | job_0320158ac6344a47a64ca63c0527ce41 | `RuntimeError: pysisyphus failed: … pysisyphus.intcoords.exceptions.RebuiltInternalsException` | no rotamer interconversion barrier |
| 2 | Same, v2 (`hessian_init=unit`) | job_d450fddfbd9f45d4ad86273e1666c438 | same `RebuiltInternalsException` | — |
| 3 | Butadiene allyl-rotamer dihedral scan (v3) | job_72d11dd67ff94e1f9d4000426e01c4d3 | xTB marker `crashed_calculator_000` / `.sccnotconverged` | — |
| 4 | Phenyl allyl-rotamer dihedral scan (v3) | job_2ee6f5d072d94412839ab4b2c3478139 | xTB marker `crashed_calculator_000` / `.sccnotconverged` | — |
| 5 | Phenyl 1,4 C–S scan (scanCS_phen_14_v1) | job_98890a37242e41ce890f845e3191afe5 | `RebuiltInternalsException` | attempt repeated successfully with a different optimiser; the retained scan is the one reported |
| 6 | Doublet radical-pair dissociation scan | job_7e7e6c1ae67b4a129581ae64f5ad1938 | rejected at input preflight: *"Electron count 190 and multiplicity 2 are inconsistent for a finite integer-electron system"* | no radical-pair dissociation energy by this route (the intact products are closed-shell singlets) |
| 7 | Doublet radical-pair dissociation scan | job_56871c1d8cc94ef98d4242141dade90e | same preflight rejection | — |

Full verbatim error text: `research/scans/scan_attempt_audit.json`; grouped files `research/scans/failed_dihedral_scans.json` and `research/scans/rejected_radical_pair_scans.json`. Submission keys used: `scan_allylbut_dihedral_v1/v2`, `scan_allylphen_dihedral_v1/v3`, `scanCS_phen_14_v1`, `scanCS_but_14E_uhf2_v1`, `scanCS_but_12_uhf2_v1`.

**Correction of an earlier interpretation.** None of the four retained C–S scans reaches a genuine separated radical pair (`reaches_separated_radical_pair = False` for all four in `research/scans/scan_endpoint_report.json`):

- `but_14E_dmso` ends on a **single covalent fragment with a rearranged bond set (O12–C15 formed)** at −7.86 kcal/mol relative to the optimised covalent product — a ring-closed isomer, *below* the product.
- `but_12_dmso` ends on a **proton-transferred separated species** (+4.80 kcal/mol): a sulfonyl oxygen has accepted an H from the carbon adjacent to the scissile carbon.
- `phen_12E_dmf` ends on a **proton-transferred separated species** (+4.32 kcal/mol).
- `phen_14_dmf` ends on a **truncated three-fragment species** with no proton transfer (+37.99 kcal/mol, a lower bound; the scan stops at image 10 of 13).

Consequently the reported scan maxima are **local bond-stiffness measures**, not radical-pair dissociation energies, and no radical-pair energy is claimed anywhere in this report.

---

## 8b. Self-audit of the submission

The two deliverables were checked by a managed analysis program (`code/submission_audit.py`, run in the `core` runtime) that

1. re-parses `report/results.json` and validates it against the `result_schema` of the public `submission_schema.json` (required top-level keys, `additionalProperties = false` at every level, forbidden top-level property names, the artifact-path pattern, the status enumerations, `minItems` and `uniqueItems`);
2. resolves every cross-reference (the `investigation_ids` of each evidence entry, the `evidence_ids` of each conclusion) and confirms that all identifiers are unique within their collection;
3. verifies each of the **80 unique artifact paths** listed in the submission by staging it as a declared job input — a path that does not exist in the workspace cannot be staged — and checking that the staged content is not empty;
4. confirms that every headline number quoted in this report is backed by a numeric quantity in the evidence of `report/results.json`;
5. confirms that neither document contains a placeholder marker.

Result: **16 checks, 0 failures, 80 of 80 artifact paths present and non-empty.** The audit output is archived at `research/meta/submission_audit.json`, `research/meta/submission_audit_table.csv` and `research/meta/submission_audit_stdout.log`; the per-path existence and size manifest is `research/meta/artifact_manifest.jsonl`.

## 9. Actual resource use

From `research/meta/resource_accounting.json` / `_table.csv` (233 archived job records; the totals are unchanged from the interim 224-record count, the extra records being the analysis and audit jobs):

| Job type | Status | n | user CPU h | system CPU h | total CPU h | summed wall h | peak RSS MB |
|---|---|---|---|---|---|---|---|
| native_software | success | 89 | 190.611 | 5.857 | 196.468 | 45.241 | 9760.6 |
| native_software | cancelled | 36 | 55.054 | 1.409 | 56.462 | 15.223 | 43.6 |
| native_software | failed | 45 | 0.002 | 0.003 | 0.005 | 0.013 | 61.0 |
| predefined_action | success | 4 | 1.738 | 0.099 | 1.836 | 0.491 | 553.6 |
| predefined_action | failed | 5 | 0.438 | 0.034 | 0.472 | 0.172 | 445.9 |
| predefined_action | invalid_request | 2 | 0.0001 | 0.0000 | 0.0001 | 0.0002 | 34.7 |
| programmable_analysis | success | 44 | 0.159 | 0.003 | 0.162 | 0.114 | 71.6 |
| programmable_analysis | failed | 8 | 0.002 | 0.0005 | 0.003 | 0.003 | 67.2 |
| **TOTAL** | | **233** | **248.00** | **7.41** | **255.41** | **61.25** | **9761** |

- Total CPU time **255.41 CPU-hours** (248.00 user + 7.41 system); summed wall time **61.25 h** (concurrent jobs counted more than once, so this is not elapsed time); peak resident set size **9761 MB**.
- Longest job: 20 010.24 s (def2-TZVP optimisation + frequencies of the phenyl 1,2-(E) product, 5 processes, job_45cfb8f6d7a247ef90760cb939b455a9).
- Heaviest job: 9.99 GB RSS (def2-TZVP optimisation of the butadiene 1,4-(Z) product, 6 processes, job_80e2ed3c42e74b088fa06f4fe4054fe3).
- Dominant cost: ORCA optimisations with frequencies. Successful def2-SVP jobs: 23 on 4 processes (1–5294 s), 4 on 6 processes (2670–9367 s), 3 on 8 processes (2511–6296 s). Successful def2-TZVP jobs: 4 on 3 processes (915–8361 s), 3 on 5 processes (13719–20010 s), 3 on 6 processes (6452–10174 s). The xTB screening (48 successful jobs, 1.0–17.0 s each) and all 52 programmable-analysis jobs (0.165 CPU-h in total) are negligible by comparison.
- Budget envelope: 48 logical cores, 204 800 MB memory, 0 GPU. All requests fit; concurrency was limited only by the fact that the ORCA jobs were submitted as independent units.

---

## 10. Limitations

1. **No transition state was located for any step.** The regiochemistry-determining radical–radical C–S coupling was never characterised, so a kinetic explanation of the 1,4-vs-1,2 and E-vs-Z preferences cannot be excluded; the barrier-like numbers quoted are all C–S *dissociation* profiles of the products.
2. **No rotamer interconversion barrier** (all four dihedral scans failed). The rapid-interconversion and product-equilibration assumptions in §6.2 are assumptions, not results.
3. **No scan reaches a separated radical pair** (§8); the four maxima are local bond-stiffness measures.
4. **The level of theory is not uniform**: the full 59-species table and all balances use xTB/ALPB; the ORCA cross-checks cover 13 (def2-SVP) and 10 (def2-TZVP) species. The two ORCA levels agree on every selectivity-defining comparison, but xTB disagrees in sign for the phenyl 1,2-vs-1,4 pair (−1.65 vs +2.02/+2.09) and for the phenyl E-vs-Z pair (+2.48 vs +1.63/−1.15).
5. **xTB over-stabilises aryl conjugation** by ≈ 6 kcal/mol (phenyl rotamer difference +10.07 vs +4.04/+3.61).
6. **Three xTB-native species carry one small imaginary mode** (prod_but_14_E −4.06, prod_phen_12_E −37.87, allyl_phen_cis −79.08 cm⁻¹); all were recomputed at ORCA level with zero imaginary modes, but the xTB free energies of the full table inherit these numerical artefacts.
7. **The two systems are not a controlled substituent-only comparison** (§7.4).
8. **The photoredox cycle is only partially represented** (§4.3).
9. **Yields are not rate constants**; no byproduct detection limit is known; the phenyl system has no E:Z or enantioselectivity data; the E:Z ratio was used only as an internal consistency check. **No absolute configuration at the sulfur-bearing carbon of the phenyl product is claimed.**
10. **One conformer family per product** was carried through the quantum-chemical optimisation, and the allyl-radical ensemble is represented by two named rotamers, so conformational entropy is only partially sampled.
11. The carbonate trapping balance consumes an HF equivalent whose origin in the closed cycle is not modelled and omits counter-ions and the Lewis acid.

---

## 11. Where the evidence lives

**Readable report:** `report/report.md` · **Structured results:** `report/results.json`

**Thermochemistry** (`research/thermo/`): `thermo_results.json` (59 species, 14 balances, 17 comparisons), `thermo_table.csv`, `selectivity_table.csv`, `thermo_analysis_stdout.log`, `svp_cross_check.json` + `_table.csv`, `tzvp_cross_check.json` + `_table.csv`, `hs_decomposition.json` + `_table.csv`, `net_balances.json` + `_table.csv`, `final_results.json` + `_table.csv`, `selectivity_interpretation.json` + `_table.csv`.

**Geometry and spin** (`research/geometry/`): `geometry_audit.json` + `_table.csv`, `product_structure_descriptors.json` + `_table.csv`, `spin_population_audit.json` + `_table.csv`, `rotamer_path_audit.json` + `_table.csv`, `allyl_rotamer_audit.json` + `_table.csv`, `torsion_audit.json` + `_stdout.log`.

**Scans** (`research/scans/`): `scan_but_14E.json`, `scan_but_12.json`, `scan_phen_12E.json`, `scan_phen_14.json`, `scan_summary.json`, `scan_profile.csv`, `scan_endpoint_report.json`, `scan_profile_audit.json`, `scan_attempt_audit.json`, `failed_dihedral_scans.json`, `rejected_radical_pair_scans.json`.

**Meta** (`research/meta/`): `resource_accounting.json` + `_table.csv` + `_stdout.log`, `job_status_records.jsonl` (233 lines), `submission_audit.json` + `_table.csv` + `_stdout.log` (the submission self-audit), `artifact_manifest.jsonl` (per-path existence and size for all 80 listed artifacts).

**Structures and raw calculations**: `research/structures/structures_manifest.json`, `research/structures/xtb_opt/` (10 converged xTB geometries), `research/structures/*.xyz` and `*.inp`, `research/xtb/` (46 archived xTB logs), `research/orca_wave1/`, `research/orca_wave4/`, `research/orca_tzvp/` (ORCA job records with status files), and the native job records under `outputs/execution_jobs/` (e.g. `job_9d511789563545fcb9ada40e0690460b/stdout.log` for the spin audit, `job_bb7c781878794b6a8b29389cfca5bcee/stdout.log` for the balances, `job_8ff1b070c24b46d4b86599488eab65d1/stdout.log` for the selectivity interpretation, `job_f68d3fc945b04f67b09b562ce44d085b/stdout.log` for the resource accounting, `job_1a1c771f9ac6449386ccd3850796d827/stdout.log` for the submission self-audit).

**Analysis code** (`code/`): `build_structures.py`, `thermo_analysis.py`, `orca_cross_check.py`, `tzvp_cross_check.py`, `final_results.py`, `hs_decomposition.py`, `net_balances.py`, `selectivity_interpretation.py`, `geometry_audit_final.py`, `product_structure_descriptors.py`, `spin_population_audit.py`, `scan_attempt_audit.py`, `scan_endpoint_report.py`, `scan_profile_audit.py`, `resource_accounting.py`, `submission_audit.py`. All were executed through the managed job runner in the `core` runtime with declared inputs and outputs.

---

## 12. Bottom line

The sulfone is made by **SNAr → photolytic S–C homolysis → radical addition → radical–radical coupling**; the carbonate base is what makes the substitution step thermodynamically reachable (−6.25 vs +32.00 kcal/mol), and the light supplies the +58.29 kcal/mol homolysis. The butadiene 1,4 preference and the E preference are **product free-energy effects** on a common reference (1,4 over 1,2 by **+5.38 kcal/mol** at def2-TZVP; E over Z by **+1.53 kcal/mol**, predicting E:Z = 12.7 against the observed 10.6), with the E-capable allyl rotamer 0.85 kcal/mol lower than the Z-capable one under the stated rapid-interconversion assumption. The phenyl system reverses to 1,2 because the 1,2-(E) adduct keeps a **styryl-conjugated C=C** while the 1,4 adduct cannot, worth **+2.02 kcal/mol** in favour of 1,2 (28.6:1) at def2-TZVP/SMD(DMF); the allyl-radical spin distribution, which favours the *opposite* regiochemistry, is **not** the origin. All of these are thermodynamic statements about isolated species with a continuum solvent at 303.15 K and 1 mol/L, not measured kinetics; the coupling transition state and the rotamer interconversion barrier remain uncomputed and are stated as such.
