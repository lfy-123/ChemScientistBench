# PI1 and PI2 thiolate addition: computational study

## Executive conclusions

The calculations support **simple C5 (delta) monoaddition/protonation as the thermodynamic product assignment for both PI1 and PI2**, not a unique kinetic first-attack assignment. At r2SCAN-3c/SMD(chloroform) with 298.15 K, 1 M GoodVibes quasi-harmonic thermochemistry, simple-delta is the lowest product studied. It lies 2.748 kcal/mol below simple-alpha and 13.199 kcal/mol below cyclic-alpha for PI1; for PI2 it is 3.644 kcal/mol below simple-alpha and 8.548 kcal/mol below cyclic-gamma. These are free energies of local product minima, not predicted experimental yields.

The GFN2-xTB screening result is qualitatively different: cyclic-alpha is lowest for PI1 and cyclic-gamma is lowest for PI2. The ordering reversal is real and important. The DFT preference is corroborated for the compared connectivities by wB97M-V/def2-TZVP/SMD single-point energies and gas-phase r2SCAN-3c single points at the DFT geometries. It is therefore not an artifact of reporting only xTB electronic energies, but it remains a model-dependent computational prediction.

For PI2, both C2–C21 and C4–C21 post-addition closures have explicit GFN2-xTB saddle-point and pathway support. For PI1, C4–C21 closure is supported but C2–C21 closure remains unresolved. These route results concern **ring closure after sulfur addition**, not the initial sulfur-attack selectivity. No initial-attack candidate passed the saddle-point criteria, so the data do not justify a kinetic alpha/delta/beta-prime ranking or a complete explanation of product formation from thermodynamics alone.

The second addition `PI1_simple_alpha + MeSH -> PI1_alpha/delta_bis_adduct` has ΔE = −16.606 kcal/mol, quasi-harmonic ΔH = −13.407 kcal/mol, and quasi-harmonic ΔG° = **−1.083 kcal/mol** at 298.15 K and 1 M. It is weakly thermodynamically favorable in the selected model, not evidence for fast addition or a large bis-adduct fraction.

## Methods and chemical bookkeeping

The supplied SDFs were treated as 2D connectivity/alkene-configuration inputs. Atom mapping was retained: alpha C2, beta C3, gamma C4, delta C5, alpha-prime C20 and beta-prime C21. Three initial sulfur attacks were considered (C2, C5 and C21), followed, after C5 attack, by C2–C21 (cyclic-alpha) or C4–C21 (cyclic-gamma) enolate closure. Initial sulfur attack and subsequent ring closure were never treated as the same step.

Balanced formulas and reactions were checked:

- PI1 anion C14H17O5S−; PI2 anion C15H19O5S−.
- PI1 monoadduct C14H18O5S; PI2 monoadduct C15H20O5S.
- PI1 bis-adduct C15H22O5S2.
- Initial anion formation: `PI + MeS− -> I−`.
- Protonated neutral products: `PI + MeSH -> P`.
- Second addition: `P_mono + MeSH -> P_bis`.

MeSH is only the neutral thiol/proton reservoir; no particular proton-transfer mechanism, counterion, experimental concentration or product distribution is assumed. Neutral protonation was placed at the conjugate carbon of the reduced π bond. Product stereochemistry and axial conformation were sampled, not experimentally assigned.

RDKit 2025.09.5/MMFF94s generated independent conformers/minima. GFN2-xTB 6.7.1 tight optimizations used singlet states, explicit charges and ALPB(chloroform). Native xTB Hessians were used for route candidates. ORCA 6.1.1/r2SCAN-3c/TightSCF/SMD(chloroform) optimizations and frequencies supplied final minima. GoodVibes 4.3.0 supplied 298.15 K, 1 M thermochemistry using Grimme quasi-harmonic entropy and Head-Gordon quasi-harmonic enthalpy, 100 cm−1 cutoffs and frequency scale factor 1.0. Sensitivity used wB97M-V/def2-TZVP/SMD and gas-phase r2SCAN-3c single points at the SMD geometries. wB97M-V values are not reoptimized free energies.

Evidence and direct native links are indexed in [research/evidence_index.md](../research/evidence_index.md). The final numerical synthesis is [final_thermochemistry.json](../outputs/execution_jobs/job_b1cc1dc4b66548028a5ff0575494d3b6/outputs/final_thermochemistry.json); route evidence is in [route_energy_summary.json](../outputs/execution_jobs/job_dc83dcf6fab14ed5a1b78fc7d3e8ed19/outputs/route_energy_summary.json).

## 1. PI1 preferred monoaddition site and protonated product

### Final DFT products

For the balanced reaction `PI1 + MeSH -> P`, the quasi-harmonic values are:

| Product | ΔE (kcal/mol) | ΔG° (kcal/mol) | Relative ΔG° to simple-delta |
|---|---:|---:|---:|
| simple C2 (alpha) | −12.252 | +1.502 | +2.748 |
| simple C5 (delta) | −14.797 | **−1.246** | **0.000** |
| simple C21 (beta-prime) | −9.864 | +5.593 | +6.839 |
| cyclic C2–C21 | −2.776 | +11.954 | +13.199 |
| cyclic C4–C21 | −1.884 | +12.801 | +14.047 |

The balanced ΔG° values combine each product with the same PI1 + MeSH reference. Relative product ΔG° differences are independent of that reference. Every structure in this table has a complete real frequency spectrum. The repaired PI1 cyclic-alpha minimum has its lowest nontrivial mode at 15.35 cm−1; the other positive-direction minimum has 12.23 cm−1 and an electronic energy only 0.00173 kcal/mol higher.

Thus **simple-delta is the preferred PI1 protonated product among the computed minima**, with simple-alpha next. This is not proof that C5 is the fastest initial sulfur-attack site.

### Initial anions

The lowest independently screened GFN2-xTB anion energies give PI1 simple-alpha as reference: beta-prime +0.030, delta +4.481, cyclic-gamma +2.907 and cyclic-alpha +7.627 kcal/mol. The selected simple-delta anion repair still has an imaginary mode at −83.08 cm−1, so that geometry was not promoted to a frequency-validated minimum. More importantly, endpoint anion energies cannot establish attack rates.

### xTB endpoint ordering

GFN2-xTB/ALPB electronic energies, relative to cyclic-alpha, are cyclic-alpha 0.000, cyclic-gamma 2.453, simple-delta 5.005, simple-alpha 9.346 and simple-beta-prime 10.529 kcal/mol. This would favor cyclization thermodynamically, but it is superseded for the final assignment by the consistent DFT and higher-level sensitivity comparisons below.

## 2. Simple addition versus cyclization in PI1

Endpoint thermodynamics at the final DFT level favors simple addition. Formation-route evidence gives a more nuanced result:

- **C4–C21 (gamma) closure is supported.** The optimized candidate has C4–C21 = 2.1277 Å and S–C5 = 1.8814 Å. Its native Hessian has exactly one significant imaginary frequency, −348.79 cm−1. IRC proceeds toward closed C4–C21 = 1.5900 Å on one side and opens to 2.2202 Å on the other. Independent relaxation gives closed C4–C21 = 1.5553 Å and open C4–C21 = 3.1748 Å. The TS lies 30.56 kcal/mol above the open relaxed endpoint in GFN2-xTB electronic energy and 30.91 kcal/mol above the closed endpoint. These are electronic energy differences, not ΔG‡.
- **C2–C21 (alpha) closure is unresolved.** Multiple candidates gave only small imaginary modes around −19 cm−1, with C2–C21 ≈ 2.7 Å and no intended bond closure. The latest candidate has −19.31 cm−1. Its IRC endpoints have C2–C21 = 2.665 and 2.804 Å; neither is a bonded cyclic product. An alternative −50.56 cm−1 candidate also lacks intended-mode/endpoint support. None is called a validated C2–C21 TS.
- The PI1 finite C4–C21 scan maximum is 29.60 kcal/mol above the lowest scan point, while the subsequent optimized saddle has the 30.56 kcal/mol open-endpoint electronic energy rise quoted above. The finite C2–C21 scan is highly distorted and does not repair the missing TS evidence.

Therefore, **simple addition is thermodynamically preferred at DFT, while a post-delta-addition gamma-cyclization route is nevertheless computationally accessible at GFN2-xTB**. No claim is made that the supported route controls the observed product. Alpha cyclization cannot be declared accessible or inaccessible on the present evidence; it is unresolved.

## 3. Incremental second MeSH addition to PI1

The chosen balanced sequence starts from simple-alpha monoadduct and adds sulfur at C5, with balanced neutral protonation, yielding the alpha/delta bis-adduct C15H22O5S2:

`PI1_simple_alpha + MeSH -> PI1_bis_alpha_delta`

| Quantity | Value |
|---|---:|
| ΔE, r2SCAN-3c/SMD | −16.606 kcal/mol |
| quasi-harmonic ΔH° | −13.407 kcal/mol |
| ΔG°, conventional GoodVibes | −0.751 kcal/mol |
| **ΔG°, quasi-harmonic, 298.15 K, 1 M** | **−1.083 kcal/mol** |

The bis-adduct and all reactant/reference species have real vibrational frequencies. The result is **weakly thermodynamically favorable and therefore competitive in the thermodynamic sense**, but its small margin should not be overinterpreted. The conventional/quasi-harmonic ΔG° difference is 0.332 kcal/mol. Entropy loss strongly attenuates the electronic driving force. No second-addition TS was established, so no rate, yield or dominant-product conclusion follows. The xTB electronic increment for the same sequence is −26.548 kcal/mol and is not ΔG.

## 4. PI2 product classes and competing cyclic connectivities

For `PI2 + MeSH -> P`:

| Product | ΔE (kcal/mol) | ΔG° (kcal/mol) | Relative ΔG° to simple-delta |
|---|---:|---:|---:|
| simple C2 (alpha) | −11.311 | +2.758 | +3.644 |
| simple C5 (delta) | −14.944 | **−0.885** | **0.000** |
| simple C21 (beta-prime) | −11.181 | +3.223 | +4.108 |
| cyclic C2–C21 | −1.580 | +15.585 | +16.471 |
| cyclic C4–C21 | −7.288 | +7.662 | +8.548 |

Among the two cyclic connectivities, **C4–C21 (cyclic-gamma) is favored over C2–C21 (cyclic-alpha)** by 7.923 kcal/mol in quasi-harmonic product free energy. Both remain above simple-delta, simple-alpha and simple-beta-prime. Connectivity checks give C4–C21 = 1.5623 Å and C2–C21 = 1.5830 Å in the respective products, with S–C5 retained.

GFN2-xTB instead places cyclic-gamma lowest: cyclic-gamma 0.000, cyclic-alpha 3.106, simple-delta 3.152, simple-alpha 9.658 and simple-beta-prime 11.549 kcal/mol. This is another explicit xTB/DFT ordering reversal.

## 5. PI2 routes and the PI1/PI2 contrast

Both PI2 closures are supported at GFN2-xTB:

| Closure | Imaginary mode | Saddle C–C distance | Open endpoint electronic energy rise | Connection evidence |
|---|---:|---:|---:|---|
| C2–C21 (alpha) | −373.09 cm−1 | 2.1655 Å | 21.123 kcal/mol | IRC 2.2659 ↔ 1.5948 Å; open/closed relaxed minima have lowest modes 10.70/17.10 cm−1 |
| C4–C21 (gamma) | −361.43 cm−1 | 2.1701 Å | 26.203 kcal/mol | Relaxed endpoints 3.1043 ↔ 1.5479 Å; IRC shows the corresponding forming/breaking directions |

For PI2 alpha, the open and closed endpoint electronic energies give saddle rises of 21.123 and 25.435 kcal/mol, respectively. For PI2 gamma, the corresponding values are 26.203 and 38.089 kcal/mol. These electronic quantities are not activation free energies and should not be used alone to rank experimental cyclic yields.

The contrast supported by the calculations is **more restricted post-addition closure for PI1 than PI2**: PI1 only gamma closure was validated; PI2 both alpha and gamma closures were validated. This is route-specific evidence, not a universal steric explanation. The study does not establish initial sulfur-attack selectivity for either substrate:

- PI1 alpha/delta/beta-prime candidates had lowest Hessian modes +24.94, +2.73 and +22.55 cm−1, respectively, not intended imaginary modes.
- Two-sided PI1 relaxations returned to the same short S–C endpoint (about 1.725/1.733 Å on both sides), so they did not establish reactant/product connections.
- PI2 delta/beta-prime candidates likewise had positive lowest modes (+18.46/+14.52 cm−1) and long S–C distances (4.6006/3.9507 Å).
- No PI2 alpha-attack TS was validated.

Consequently, the PI1/PI2 product contrast is explained only at the level of **endpoint thermodynamics plus post-addition closure accessibility**. The initial attack step remains kinetically unresolved.

## 6. Robustness and sensitivity

### Functional and solvation model

Single-point relative energies, measured against each substrate's cyclic-gamma product:

| Product | GFN2-xTB/ALPB | r2SCAN-3c/SMD | r2SCAN-3c/gas | wB97M-V/def2-TZVP/SMD |
|---|---:|---:|---:|---:|
| PI1 simple-alpha | +6.893 | −10.368 | −11.374 | −9.652 |
| PI1 simple-delta | +2.552 | −12.913 | −14.864 | −10.878 |
| PI1 cyclic-alpha | −2.453 | −0.892 | −2.702 | −1.850 |
| PI2 simple-alpha | +9.658 | −4.023 | −4.157 | −3.176 |
| PI2 simple-delta | +3.152 | −7.656 | −6.994 | −5.767 |
| cyclic-gamma reference | 0 | 0 | 0 | 0 |

All DFT/sensitivity columns put simple-delta below cyclic-gamma. The xTB column does the reverse. Gas-phase r2SCAN-3c makes simple products even more favorable relative to cyclic-gamma than SMD in these fixed-geometry comparisons. The final simple-product preference is therefore robust across the DFT comparisons performed, but not across the semiempirical level.

### Minima and conformers

The endpoint screen used independent embeddings rather than the 2D SDF coordinates. Frequency failures revealed real minimum/conformer sensitivity: initial PI2 simple-delta and PI1 cyclic-alpha candidates had −96.67 and −86.36 cm−1 modes (the latter at a non-converged repair geometry). Mode-following found all-real alternatives used here. Both directions for PI1 cyclic-alpha converged to valid minima separated by only 0.00173 kcal/mol in electronic energy. One PI2 simple-delta direction was valid (lowest 20.69 cm−1), while the other retained −166.29 cm−1 and was excluded. Reoptimizing the selected repaired DFT geometries with xTB gave −62.769343600312 hartree (PI1 cyclic-alpha) and −65.930905146748 hartree (PI2 simple-delta), within 0.009 and 0.002 kcal/mol of their independently screened xTB counterparts, respectively.

### Thermodynamic model

The quasi-harmonic correction does not change the product ordering. For the second addition, conventional versus quasi-harmonic ΔG° is −0.751 versus −1.083 kcal/mol. For PI1 cyclic-alpha, conventional versus quasi-harmonic ΔG° is +11.470 versus +11.954 kcal/mol. Low-frequency modes, implicit solvation, conformer ensembles and neglect of explicit ions/proton-transfer steps remain meaningful uncertainties; the small second-addition margin is less robust than the large simple/cyclic separations.

## Limitations and decision status

1. No experimental product distribution was supplied, so none is predicted quantitatively. “Preferred” means lowest among the computed candidate minima under the stated model.
2. Initial sulfur-attack TSs and free-energy barriers were not validated. Endpoint stability is not used as a kinetic argument.
3. PI1 C2–C21 ring closure remains unresolved; its −19 cm−1 candidate is not an intended TS.
4. Validated routes are GFN2-xTB/ALPB pathways, not DFT pathways or exact Gibbs barriers. The electronic TS-to-endpoint differences must not be labeled ΔG‡.
5. Final DFT thermochemistry uses selected frequency-validated local minima, not exhaustive Boltzmann-weighted conformer ensembles or stereochemical assignments.
6. SMD/ALPB continuum solvation does not include explicit chloroform, counterions, reversible thiolate/proton equilibria or ion pairing.
7. The second-addition ΔG° is near zero and is more model-sensitive than the simple/cyclic ordering. It implies thermodynamic competitiveness only, not kinetic feasibility or product fraction.

## Reproducibility

- Software: RDKit 2025.09.5, xTB 6.7.1, ORCA 6.1.1, pysisyphus, GoodVibes 4.3.0, NumPy/core managed analysis runtime.
- Methods/settings and scan/IRC parameters: `research/plan.md`, `research/scan_selection_verified.json`, `research/route_final_config.json`, `research/dft_final_config.json`, and `research/route_energetics_config.json`.
- Native outputs: directly linked in `research/evidence_index.md` and preserved in `outputs/execution_jobs/`.
- Analysis programs: `code/analyze_thermochemistry.py`, `code/synthesize_final_thermochemistry.py`, `code/analyze_model_sensitivity.py`, `code/analyze_route_energetics.py`, `code/analyze_scan_surfaces.py`, `code/analyze_irc_endpoints.py`, `code/analyze_dft_final.py`, `code/analyze_route_evidence_v2.py` and supporting structure/displacement programs.
- Primary machine-readable conclusions: `report/results.json`.
