# Zn/L-proline-promoted Cadiot–Chodkiewicz coupling of p-tolylacetylene with bromo(phenyl)acetylene

**Paper ID:** `paper_cfff299c39d69520` · **Schema:** `autonomous-evidence-20261011`
**Machine-readable record:** `report/results.json` (23 models, 15 operations, 128 artifacts, 104 results, 8 claims, 10 validations, 4 hypotheses, 7 decisions)

---

## 1. Direct answer

**Active catalyst.** The supported active zinc species is **(p-tolylethynyl)zinc L-prolinate**, a κ²-N,O-chelated d¹⁰ Zn(II) acetylide (`catalyst_ArCCZnPro`, C₁₅H₁₇NO₂Zn, charge 0, singlet). It is generated from the supplied diethylzinc/L-proline inventory by two exergonic steps: protonolysis of one Zn–Et bond by the proline COOH (**−39.17 kcal/mol**) and Zn-mediated σ-bond metathesis that activates the terminal alkyne (**−17.55 kcal/mol**), i.e. **−56.73 kcal/mol** in total on the common balanced reference (298.15 K, 1 atm gas-phase standard state, SMD ethanol, r2SCAN-3c).

**Bond-forming chemistry.** A **Cadiot–Chodkiewicz-type C(sp)–C(sp) coupling** in which the zinc acetylide carbon displaces bromide from the alkynyl bromide. The new single bond is formed between **R1 atom map 9** (terminal alkyne carbon) and **R2 atom map 10** (carbon bearing Br); the C–Br bond is broken. The product is **1-phenyl-4-(p-tolyl)buta-1,3-diyne**, `Cc1ccc(C#CC#Cc2ccccc2)cc1`, **C₁₇H₁₂**, derived from the mapped reactants (not assumed).

**Zinc oxidation state.** **+2 in every species**; no redox occurs. The zinc centre is three-coordinate N,O-chelated with anionic ligands only in every resting species (ethyl → acetylide → bromide). The ligand swaps are protonolysis, σ-bond metathesis and nucleophilic displacement of bromide — all non-redox.

**Finite free-energy profile** (ΔG relative to the common balanced reference R0, kcal/mol, 298.15 K / 398.15 K):

| Point (balanced state) | ΔG 298.15 K | ΔG 398.15 K |
|---|---|---|
| Common reference R0 | 0.0000 | 0.0000 |
| Catalyst precursor (EtZn(prolinate) + ethane) | −39.1705 | −38.5824 |
| **Active zinc acetylide catalyst** | **−56.7254** | **−55.5508** |
| Zn-activation pre-reactive complex | −36.3040 | −31.3180 |
| **Zn-activation TS (`tsn_deprot`)** | **+10.6714** | **+15.7556** |
| Coupling pre-reactive complex (catalyst + alkynyl bromide) | −37.1202 | −30.8592 |
| **Coupling TS (`tsn_coupling`)** | **−41.4923** | **−35.1857** |
| Coupling product contact complex | −102.4946 | −96.1099 |
| **Product release (diyne + BrZn(prolinate))** | **−110.3565** | **−109.0595** |

**Principal activation demand.** Within the tested product-forming transformations the principal demand is the **Zn-mediated activation of the terminal alkyne** (`tsn_deprot`): **local barrier +46.98 kcal/mol** (298.15 K) but **height on the common balanced precatalyst/reactant reference only +10.67 kcal/mol**. The 36.30 kcal/mol difference is exactly the amount by which the pre-reactive complex already lies *below* the starting inventory. The coupling saddle point is **−4.37 kcal/mol below its own preceding complex** and therefore poses no activation demand at all. *This finite-path comparison does not establish the energy span or rate-limiting step of an uncomputed full catalytic cycle.*

**Effect of heating to 125 °C (398.15 K).** The answer depends on the reference, and the two must not be conflated:
* Measured from the **already-formed precursor** (local barrier), the conditional Eyring rate constant rises by **5.94 × 10⁸** (constant-ΔG illustration) or **5.25 × 10⁸** (temperature-dependent ΔG) — the step is essentially frozen at 25 °C (1/k ≈ 1.4 × 10¹⁴ years) and becomes accessible at 125 °C (1/k ≈ 2.3 × 10⁵ years under the constant-ΔG illustration).
* Measured from the **full precatalyst reference R0**, the height of the same saddle point **rises** from +10.67 to +15.76 kcal/mol, and the corresponding conditional rate constant **falls** from 9.36 × 10⁴ s⁻¹ to 1.86 × 10⁴ s⁻¹ (ratio **0.199**).

All rate numbers are **conditional single-channel Eyring illustrations** with unit transmission coefficient and standard-state reactant activities of 1; they are **not** a steady-state catalytic turnover frequency and **not** a measured reaction rate.

---

## 2. Action sequence, software backend, method and key parameters

### 2.1 Managed execution

Every calculation and every numerical analysis ran as an observable managed job (ORCA/GoodVibes native jobs through `submit_native_job`; GoodVibes 4.3.0 profiles and the temperature series through the `goodvibes` Action layer; all post-processing through `submit_analysis_program` in the `core` runtime with `JobContext` inputs/outputs). No scientific number in this report was produced by an unmanaged interpreter invocation.

### 2.2 Electronic-structure backend

| Item | Setting |
|---|---|
| Program | **ORCA 6.1.1** (`.software_cache/installations/orca/6.1.1/orca`) |
| Level of theory | **r2SCAN-3c** (Truhlar-compatible composite), `TightSCF` |
| Solvent | **SMD** implicit solvation, `%cpcm smd true SMDsolvent "ethanol"` |
| Minima | `Opt` + `Freq` (analytical Hessians), `%geom MaxIter 300 / Calc_Hess true / Recalc_Hess 10` |
| Stationary points | `OptTS` + `Freq` |
| Parallelism | `%pal nprocs 8`, `%maxcore 2500` (8 cores, 2.5 GB per core) |
| Charge/spin | Declared explicitly for every species in every deck (strict electronic-state policy); all species closed-shell singlets except where noted |

### 2.3 Thermochemistry backend

| Item | Setting |
|---|---|
| Program | **GoodVibes 4.3.0** (`goodvibes` runtime/backend) |
| Entropy | Grimme mRRHO with 100 cm⁻¹ quasi-harmonic cutoff |
| Enthalpy | Head–Gordon quasi-harmonic, 100 cm⁻¹ cutoff |
| Scale factors | `auto` for frequency and ZPE → **1.0** (the Truhlar v5 database has no r2SCAN-3c entry; the literal `'auto'` was used because the Action layer rejects numeric factors) |
| Profile mode | lowest-conformer |
| Standard state | **gas, 1 atm** (`gas_1atm`), reporting temperature **298.15 K**, experimental temperature **125 °C = 398.15 K** |
| Hartree→kcal/mol | 627.5094740630558 |

### 2.4 Workflow actually executed

1. **Structure construction** (RDKit + explicit organozinc assembly): 23 species, atom-mapped product, clash screen (0 errors) → `outputs/stage_a_v17/`.
2. **23 native ORCA jobs**: 20 minima (`Opt+Freq`), 3 stationary points (`OptTS+Freq`), including a restarted `tsn_deprot` run.
3. **Base-route saddle-point search (4 further native ORCA jobs)**: a 10-image **CI-NEB-TS** path for the carbonate deprotonation, a standalone `Freq` on the converged climbing image, and two relaxed **ScanTS** runs (C–H scan and O···H scan). This search did **not** deliver a first-order saddle point — see §7.
4. **GoodVibes profiles**: Zn route (298.15 K), carbonate base route (298.15 K), and a full temperature series (298.15 K **and** 398.15 K) over all 23 species.
5. **Ten managed analysis programs**: balanced profile assembly, reactive-centre/imaging audit, balanced stoichiometric expressions, three-reference re-framing, conditional Eyring, Zn coordination-sphere extraction, ZPE/imaginary-mode convention audit, SMD-CDS convention audit, NEB climbing-image characterisation, and the submission assembler.

### 2.5 Species inventory (23 computed models)

| Class | Species |
|---|---|
| Reactants / reservoirs | `R1_ptolylacetylene` (C₉H₈), `R2_bromophenylacetylene` (C₈H₅Br), `zinc_diethyl` (C₄H₁₀Zn), `proline_L` (C₅H₉NO₂), `carbonate` (CO₃²⁻), `cesium_cation` (Cs⁺), `ethane`, `acetylide_anion`, `bicarbonate`, `bromide` |
| Products / zinc species | `diyne_product` (C₁₇H₁₂), `precursor_EtZnPro`, `catalyst_ArCCZnPro`, `retained_ZnProBr` |
| Zn-route complexes | `cxn_deprot`, `cxn_deprot_product`, `cxn_reactant`, `cxn_product` |
| Base-route complexes | `cxn_base_deprot`, `cxn_base_deprot_product` |
| Stationary points | `tsn_deprot`, `tsn_coupling`, `tsn_base_deprot` |

---

## 3. Balanced references (three distinct references, stated explicitly)

The task requires that catalyst formation from the precatalyst, local activation barriers and finite-path energy heights not be conflated. Three balanced references were therefore computed, all with **69 atoms and net charge 0**:

| Reference | Balanced composition | ΔG 298.15 K |
|---|---|---|
| **R0** — common precatalyst/reactant reference | 1·zinc_diethyl + 1·proline_L + 1·R1 + 1·R2 + 1·carbonate + 2·cesium_cation | 0.0000 |
| **R2** — catalyst-precursor reference | 1·precursor_EtZnPro + 1·ethane + 1·R1 + 1·R2 + 1·carbonate + 2·cesium_cation | −39.1705 |
| **R1** — activated-catalyst reference | 1·catalyst_ArCCZnPro + 2·ethane + 1·R2 + 1·carbonate + 2·cesium_cation | −56.7254 |

The **local barrier** of a transition state is measured from its *own* preceding intermediate; the **finite-path height** is measured from R0. The difference between the two for `tsn_deprot` is the topic of §5.

---

## 4. Stoichiometric expressions and the arithmetic behind every reaction value

All expressions below are atom-balanced and charge-balanced (verified: `atoms_balanced = true`, `charge_balanced = true` for all ten). The arithmetic is

```
ΔG = ( Σ_products n_i · G_i  −  Σ_reactants m_j · G_j ) × 627.5094740630558  kcal/mol per Hartree
```

with G_i the GoodVibes quasi-harmonic Gibbs free energy of species i (Hartree). The full arithmetic (ΣG products, ΣG reactants, the difference in Hartree) is stored in `outputs/analysis/balanced_expressions.json` and tabulated in `outputs/analysis/balanced_expressions_table.csv`.

| # | Balanced expression | ΣG(prod) / Eh | ΣG(react) / Eh | Δ(Eh) | **ΔG 298.15 K (kcal/mol)** | ΔG 398.15 K | ΔH 298.15 K | atoms | net charge |
|---|---|---|---|---|---|---|---|---|---|
| E1 | 1·zinc_diethyl + 1·proline_L → 1·precursor_EtZnPro + 1·ethane | −2338.70906861 | −2338.64664648 | −0.06242213 | **−39.1705** | −38.5824 | −40.8854 | 32/32 | 0/0 |
| E2 | 1·precursor_EtZnPro + 1·R1 → 1·catalyst_ArCCZnPro + 1·ethane | −2606.51797901 | −2606.49000353 | −0.02797548 | **−17.5549** | −16.9684 | −19.2165 | 41/41 | 0/0 |
| E9 | 1·precursor_EtZnPro + 1·R1 → 1·cxn_deprot | −2606.48543556 | −2606.49000353 | +0.00456797 | **+2.8664** | +7.2643 | −10.2377 | 41/41 | 0/0 |
| E3 | 1·catalyst_ArCCZnPro + 1·R2 → 1·cxn_reactant | −5408.53142152 | −5408.56266439 | +0.03124287 | **+19.6052** | +24.6916 | +4.5572 | 47/47 | 0/0 |
| E4 | 1·cxn_reactant → 1·cxn_product | −5408.63560237 | −5408.53142152 | −0.10418086 | **−65.3745** | −65.2506 | −65.7415 | 47/47 | 0/0 |
| E5 | 1·cxn_product → 1·diyne_product + 1·retained_ZnProBr | −5408.64813105 | −5408.63560237 | −0.01252868 | **−7.8619** | −12.9496 | +7.2248 | 47/47 | 0/0 |
| **E6 = E10** | 1·zinc_diethyl + 1·proline_L + 1·R1 + 1·R2 + 1·carbonate + 2·cesium_cation → 1·diyne_product + 1·retained_ZnProBr + 2·ethane + 1·carbonate + 2·cesium_cation | −5872.38146705 | −5872.20560278 | −0.17586427 | **−110.3565** | −109.0595 | −114.0614 | 69/69 | 0/0 |
| E8 | 1·cxn_base_deprot → 1·cxn_base_deprot_product | −611.55502337 | −611.56688870 | +0.01186532 | **+7.4456** | +7.0475 | +8.7106 | 21/21 | −2/−2 |
| **E7** | 1·zinc_diethyl + 1·proline_L + 1·R1 + 1·R2 + 1·carbonate + 2·cesium_cation → 1·diyne_product + 1·bromide + 1·bicarbonate + 1·zinc_diethyl + 1·proline_L + 2·cesium_cation | −5872.30153326 | −5872.20560278 | −0.09593047 | **−60.1973** | −58.5336 | −65.1261 | 69/69 | 0/0 |

Notes on the reservoirs and byproducts:

* **E1/E2 release two equivalents of ethane** — the proton of the proline COOH and the two ethyl groups leave as ethane; every atom of the starting inventory is accounted for.
* **E6/E10** carry the **carbonate base and the two Cs⁺ counterions explicitly on both sides** as spectators, so the balanced reference of the profile is identical to the balanced net reaction. The overall Zn route is **−110.36 kcal/mol** exergonic at 298.15 K.
* **E7** is the overall balanced **base-promoted** coupling: the terminal alkyne is deprotonated by carbonate (bicarbonate is the conjugate-acid product) and the acetylide displaces bromide (Br⁻ is the leaving ion). Diethylzinc and free L-proline are carried **unchanged on both sides** because the carbonate route does not consume them — that is precisely the assumption of the tested base-route hypothesis, and it is why the net value (−60.20 kcal/mol) is a thermodynamic endpoint only.
* **E8** is the carbonate deprotonation inside the assembled base complex (net charge −2 on both sides).

---

## 5. Required result 1 — active catalyst and its balanced accessibility

**Formation.** L-proline protonolyses one Zn–Et bond of diethylzinc (E1, −39.17 kcal/mol) to give the chelated ethylzinc L-prolinate precursor. The remaining Zn–Et bond then activates the terminal alkyne by σ-bond metathesis (E2, −17.55 kcal/mol), releasing the second ethane and forming the zinc acetylide. The sum, −56.73 kcal/mol, is the depth of the catalyst below R0.

**Evidence that `catalyst_ArCCZnPro` is a genuine minimum and a zinc acetylide:**
* Last frequency block: 99 modes, **0 imaginary modes**, converged optimisation, no abort line (`outputs/analysis/stationary_point_table.csv`).
* Zn first coordination sphere: O(carboxylate) 1.972 Å, N(proline amine) 2.017 Å, C(sp acetylide) **1.885 Å** → three-coordinate N,O-chelated Zn(II) with an anionic acetylide (`outputs/analysis/zinc_coordination_table.csv`).
* L-proline stereochemistry preserved: the CIP descriptor at C2 is **S** for the free acid and **S** for the coordinated prolinate; the amine N–H is retained in every zinc species.

**Stoichiometry.** Two equivalents of ethane leave; the prolinate (–1), acetylide (–1) and Zn(II) balance the neutral species. Total charge 0 throughout.

---

## 6. Required result 2 — coupling bond changes, mapped connectivity, zinc oxidation state

### 6.1 Mapped product connectivity (derived, not assumed)

RDKit atom mapping of the supplied SMILES gives
`[c:1]1([CH3:7])[cH:2][cH:3][c:4]([C:8]#[CH:9])[cH:5][cH:6]1` and `Br[C:10]#[C:11][c:12]1...1`.

* **Bond made:** R1 map **9** (terminal alkyne C–H carbon) – R2 map **10** (carbon bearing Br), **single (sp–sp)** order; both carbons remain in their C≡C units.
* **Bond broken:** R2 Br – R2 map 10.
* **Product:** `Cc1ccc(C#CC#Cc2ccccc2)cc1` = **1-phenyl-4-(p-tolyl)buta-1,3-diyne, C₁₇H₁₂** (canonical check reproduces the same string).

### 6.2 Reaction-coordinate evidence at the coupling saddle point (`tsn_coupling`)

| Observable | Pre-reactive complex `cxn_reactant` | Saddle point `tsn_coupling` | Product complex `cxn_product` |
|---|---|---|---|
| C–Br distance | **1.792 Å** | **2.358 Å** | Br⁻ released (Zn–Br 2.271 Å) |
| forming C(sp)···C(sp) | — | **1.469 Å** | — |
| attacked C≡C of the alkynyl bromide | 1.210 Å | **1.286 Å** | — |
| new C(sp)–C(sp) single bond | — | — | **1.345 Å** (between two 1.222 Å C≡C units) |

`tsn_coupling` carries exactly **one** imaginary mode (−328.84 cm⁻¹) whose displacement **projects onto the C–Br axis (0.2018)**; the attacked carbon carries the largest Cartesian displacement (0.192). This is the expected SN2-like displacement of bromide by the acetylide.

### 6.3 Zinc oxidation state — from computed coordination spheres, not from atomic charges

| Species | Zn coordination number | First sphere |
|---|---|---|
| `zinc_diethyl` | 2 | two sp³ ethyl carbons (1.957 Å) |
| `precursor_EtZnPro` | 3 | O 2.007, N 2.056, sp³ C 1.957 |
| `catalyst_ArCCZnPro` | 3 | O 1.972, N 2.017, sp C 1.885 |
| `cxn_reactant` / `tsn_coupling` / `cxn_deprot` / `tsn_deprot` | 4 | chelated O,N + reacting carbon(s) |
| `cxn_product` | 3 | O 1.955, N 2.023, Br 2.271 |
| `retained_ZnProBr` | 3 | O 1.960, N 2.011, Br 2.272 |

In every resting species the zinc centre carries **only anionic ligands** (prolinate –1, acetylide –1, ethyl –1, bromide –1) and is d¹⁰. The formal oxidation state is therefore **Zn(+2) at every point of the pathway**; each ligand swap exchanges one anionic X-type ligand for another, so **no redox occurs anywhere** — the protonolysis, the σ-bond metathesis and the displacement of bromide are all non-redox. The Zn–C distances of 1.875–1.962 Å are ordinary covalent Zn–C bonds, not the short contacts of an oxidative-addition intermediate.

**Retained zinc species after product release:** bromozinc L-prolinate, **BrZn(prolinate)** (`retained_ZnProBr`, C₅H₈BrNO₂Zn), and the diyne is released as a free molecule.

---

## 7. Required result 3 — balanced numerical profile, retained species and reservoirs

The full profile is in §1 and in `outputs/analysis/profile_points.csv` (every point with its dG and dH at both temperatures, atom count and net charge). Successive step free energies (ΔG 298.15 K):

| Step | ΔG 298.15 K | ΔG 398.15 K | ΔH 298.15 K |
|---|---|---|---|
| R0 → catalyst precursor (E1) | −39.1705 | −38.5824 | −40.8854 |
| precursor → Zn-activation pre-complex (E9) | +2.8664 | +7.2643 | −10.2377 |
| pre-complex → `tsn_deprot` | **+46.9754** | +47.0736 | +46.7374 |
| activated catalyst → coupling pre-complex (E3) | +19.6052 | +24.6916 | +4.5572 |
| coupling pre-complex → `tsn_coupling` | **−4.3721** | −4.3265 | −4.5121 |
| `tsn_coupling` → coupling product contact complex | −61.0024 | −60.9241 | −61.2294 |
| contact complex → released diyne + BrZn(prolinate) (E5) | −7.8619 | −12.9496 | +7.2248 |
| **Net R0 → diyne + BrZn(prolinate) + 2 ethane (E6/E10)** | **−110.3565** | −109.0595 | −114.0614 |

**Thermodynamic relationships within this finite path.**
1. Catalyst formation is strongly downhill (−56.73 kcal/mol); the organozinc is not an energetically uphill precursor, it is the thermochemical sink that makes the terminal alkyne available.
2. Association of the alkynyl bromide with the saturated zinc acetylide costs **+19.61 kcal/mol** (E3) — the coupling step pays an entropic/association price and then repays it many times over.
3. The coupling step itself is strongly exergonic (**−65.37 kcal/mol**, E4) and, crucially, **exothermic and downhill from the pre-reactive complex through the saddle point** — the coupling saddle point lies *below* its own reactant complex.
4. Product release costs only −7.86 kcal/mol (E5) but is +7.22 kcal/mol **endothermic**: the diyne is only weakly bound to the bromozinc prolinate, which is why the free diyne is the natural endpoint.
5. The overall route is **−110.36 kcal/mol** exergonic (ΔH −114.06 kcal/mol). The carbonate base and both Cs⁺ counterions are **spectators** in this route and are carried explicitly on both sides of the balanced expression.

**Alternative (base) route.** The carbonate route was tested as a competing hypothesis and is thermodynamically accessible (net E7 = **−60.20 kcal/mol**), but **no first-order saddle point was located for its deprotonation step**, so that route contributes an endpoint and an upper bound, not an activation demand. It is neither confirmed nor excluded.

The saddle-point search for that step was carried out three independent ways, all with the same outcome:

1. **Direct `OptTS`** from the carbonate/alkyne contact complex: the optimiser relaxed to a *minimum* with **no imaginary mode** (`tsn_base_deprot`), so the reported +3.01 kcal/mol is an energy difference between two minima, not a barrier.
2. **CI-NEB-TS** (10 images, IDPP interpolation) between the carbonate/alkyne complex and the acetylide/bicarbonate pair (`outputs/evidence/orca_base_deprot_nebts.log`): the path converged and is a genuine **proton-transfer** path — at the climbing image (image 4) the transferring proton sits **1.550 Å** from the terminal sp carbon and **1.096 Å** from the carbonate oxygen in a **178.3°** C–H–O arrangement, with C≡C = 1.235 Å and C–O = 1.378 Å. The climbing image lies **+8.36 kcal/mol** above the first (reactant) image on the electronic-energy scale. **However**: (a) the eigenvector-following stage of NEB-TS relaxed back to the *reactant* minimum (C–H 1.089 Å, O···H 1.947 Å) instead of holding the saddle; (b) a standalone `Freq` analysis on the climbing-image geometry gives **two imaginary modes (−99.68 and −72.28 cm⁻¹)**, so the image is not a first-order saddle point; (c) both relaxed **ScanTS** runs (C–H scan and O···H scan) aborted in their post-scan TS stage on SCF non-convergence; (d) a follow-up `OptTS` started from the climbing image and the exact climbing-image Hessian was rejected by the ORCA input parser (`TS_Active_Atoms`/`TS_Mode` are not accepted in that syntax in the installed version).
2. **Mass-weighted mode analysis** of the two imaginary modes (`outputs/analysis/base_route_neb_ci_analysis.json`): the −72.28 cm⁻¹ mode overlaps the mass-weighted C–H/O–H stretch subspace of the transferring proton with an overlap of **0.62** and carries 48 % of its amplitude on the protonated carbonate oxygen — i.e. it *is* the proton-transfer mode, but a second, essentially orthogonal negative-curvature direction (−99.68 cm⁻¹, overlap 0.05, dominated by the alkyne and the carbonate oxygen) is present as well. A first-order saddle point would have exactly one imaginary mode, so the carbonate deprotonation barrier remains **unresolved**; the +8.36 kcal/mol climbing-image height is reported as an **upper bound on the electronic activation demand** of that step and not as a barrier, and it is not a free energy.

The metric used for that projection was determined empirically rather than assumed: the printed ORCA mode set is mutually orthogonal only in the √m-weighted metric (mean normalised off-diagonal Gram element 6 × 10⁻⁷, versus 5.5 × 10⁻² in the plain Cartesian metric), and the diagnostic is reported alongside the projections.

---

## 8. Required result 4 — principal activation demand, local barrier vs finite-path height

| Stationary point | Kind | Local barrier (ΔG 298.15 K) | Height on R0 (ΔG 298.15 K) | Height on R2 (precursor) | Height on R1 (activated catalyst) |
|---|---|---|---|---|---|
| `tsn_deprot` (Zn-mediated C–H activation) | transition state, 1 imag. mode −517.7 cm⁻¹ | **+46.9754** | **+10.6714** | +49.8418 | +67.3967 |
| `tsn_coupling` (C(sp)–C(sp) coupling) | transition state, 1 imag. mode −328.84 cm⁻¹ | **−4.3721** | −41.4923 | −2.3218 | +15.2331 |
| `tsn_base_deprot` | **minimum, no imaginary mode → no barrier assigned** | (+3.0132 is an energy difference) | +10.1769 | — | — |

The third tested transformation, the **carbonate deprotonation**, has **no assigned barrier**: the direct `OptTS` gave a minimum, and the independent CI-NEB search produced a climbing image with **two** imaginary modes (−99.68, −72.28 cm⁻¹) whose eigenvector-following relaxation fell back to the reactant minimum. Its **electronic** height on the NEB path (+8.36 kcal/mol above the reactant image) is an **upper bound only** and is not a free energy and not a barrier; it is therefore *not* comparable with the two free-energy numbers above and is not counted as a candidate for the principal activation demand.

**The principal activation demand is the Zn-mediated terminal-alkyne activation.**

*Local barrier* = ΔG(`tsn_deprot`) − ΔG(pre-reactive complex `cxn_deprot`) = **+46.98 kcal/mol** at 298.15 K (+47.07 kcal/mol at 398.15 K). The saddle point has the expected σ-bond-metathesis geometry: the transferring H sits 1.776 Å from the ethyl carbon, 2.251 Å from the alkyne carbon and 2.437 Å from Zn, and the imaginary mode projects on exactly those three coordinates (H···C(ethyl) −0.5902, H···C(alkyne) +0.4744, H···Zn −0.1831). This is a genuine four-centre H-transfer saddle point.

*Height on the common balanced reference R0* = ΔG(`tsn_deprot`) − ΔG(R0) = **+10.67 kcal/mol** at 298.15 K (+15.76 kcal/mol at 398.15 K).

**Why the two numbers differ.** The difference is **36.30 kcal/mol**, and it is not a bookkeeping artefact: the pre-reactive complex `cxn_deprot` itself already lies **36.30 kcal/mol below R0** (ΔG = −36.3040 kcal/mol), because the two preceding steps — protonolysis (−39.17) and σ-bond-metathesis complex formation (+2.87) — have already put the system 36.30 kcal/mol downhill before the transfer takes place. A local barrier therefore measures the climb *from an already-activated intermediate*, while the finite-path height measures the climb *from the actual starting inventory*. Reporting only the +46.98 kcal/mol local barrier would misrepresent the overall demand of the modelled path; reporting only the +10.67 kcal/mol height would hide how hard the C–H activation step is in itself. Both are reported, on their own references.

**The coupling step imposes no activation demand**: `tsn_coupling` lies 4.37 kcal/mol *below* its own preceding complex and 41.49 kcal/mol below R0.

*This finite-path comparison does not establish the energy span or rate-limiting step of an uncomputed full catalytic cycle* — no catalyst regeneration, cycle closure or steady-state turnover was computed, so no claim of that kind is made.

---

## 9. Required result 5 — conditional temperature effect at 125 °C

### 9.1 Kinetic model and assumptions (stated explicitly)

* **Model:** Eyring transition-state rate constant for a single activated-complex channel,
  `k = (k_B T / h) · exp(−ΔG‡ / R T)`, with `k_B = 1.380649 × 10⁻²³ J K⁻¹`, `h = 6.62607015 × 10⁻³⁴ J s`, `R = 8.314462618 J mol⁻¹ K⁻¹`, **unit transmission coefficient κ = 1**.
* **Reactant activities:** the **standard-state activity of 1** for every species of the balanced reference state — a concentration-free idealisation. No real concentrations, no catalyst loading, no bimolecular collision term.
* **Temperature assumptions:** two separate evaluations, never mixed:
  * **constant-ΔG illustration** — ΔG‡ frozen at its 298.15 K value; only T is changed in the Eyring expression. This is an *illustration*, not a computed ΔG(398.15 K).
  * **actual temperature-dependent ΔG** — ΔG‡ recomputed at 398.15 K from the GoodVibes temperature series over all 23 species.
* These are **conditional illustrations**, not a steady-state catalytic turnover frequency and not a measured reaction rate. (The carbonate deprotonation step has no transition state, so no kinetic statement is made for it.)

### 9.2 Results

| Quantity | ΔG‡ 298.15 K | ΔG‡ 398.15 K | k(298.15 K) / s⁻¹ | k(398.15 K) constant-ΔG / s⁻¹ | k(398.15 K) actual-ΔG / s⁻¹ | ratio const. | ratio actual |
|---|---|---|---|---|---|---|---|
| `tsn_deprot`, **local barrier** | +46.9754 | +47.0736 | 2.2912 × 10⁻²² | 1.36136 × 10⁻¹³ | 1.2024 × 10⁻¹³ | **5.94 × 10⁸** | **5.25 × 10⁸** |
| `tsn_deprot`, **height on R0** | +10.6714 | +15.7556 | 9.3563 × 10⁴ | 1.15171 × 10⁷ | 1.86463 × 10⁴ | +123.1 | **0.1993** |
| `tsn_deprot`, height on R2 (precursor formed) | +49.8418 | +54.3379 | 1.81529 × 10⁻²⁴ | 3.6356 × 10⁻¹⁵ | 1.2378 × 10⁻¹⁷ | **2.00 × 10⁹** | **6.82 × 10⁶** |
| `tsn_deprot`, height on R1 (catalyst formed) | +67.3967 | +71.3064 | 2.46112 × 10⁻³⁷ | 8.40743 × 10⁻²⁵ | 6.00679 × 10⁻²⁷ | 3.42 × 10¹² | 2.44 × 10¹⁰ |
| `tsn_coupling`, local barrier | −4.3721 | −4.3265 | 9.95472 × 10¹⁵ | 2.08318 × 10¹⁵ | 1.9666 × 10¹⁵ | 0.2093 | 0.1976 |
| `tsn_coupling`, height on R1 | +15.2331 | +20.3650 | 42.3954 | 36090 | 55.0123 | 851.3 | 1.2976 |

Implied timescales (1/k) for the principal step under the constant-ΔG illustration: **1.383 × 10¹⁴ years** at 298.15 K and **2.328 × 10⁵ years** at 398.15 K.

### 9.3 What this establishes about heating to 125 °C

1. **Heating is essential for the C–H activation step *if the zinc precursor is the relevant starting state*.** From the precursor or from the activated catalyst, the conditional Eyring rate constant for the alkyne activation rises by five to ten orders of magnitude when going from 25 °C to 125 °C. The step is effectively frozen at room temperature and only becomes accessible at the experimental temperature.
2. **But measured from the full starting inventory, heating makes the *height* of that saddle point worse, not better.** The finite-path height rises from +10.67 to +15.76 kcal/mol, and the corresponding conditional rate constant falls by a factor of ≈5 (0.1993). The reason is thermodynamic, not statistical: at 398.15 K the *entropic* part of the free energy makes the pre-reactive complex less favourable relative to the reference (ΔG of `cxn_deprot` relative to R0 goes from −36.30 to −31.32 kcal/mol), so the climb to the saddle point is steeper.
3. The two statements are not contradictory — they answer different questions. "Does heating help the H-transfer itself?" → **yes, by ~10⁸–10⁹** (from a pre-formed precursor). "Does heating make the overall path from the raw inventory easier?" → **no; the conditional rate constant from R0 falls by ~5×**, because the same heating also destabilises the preceding intermediates.
4. The **coupling step** is unaffected by heating (the ratio is <1 in every frame): it is not rate-limiting in any of these conditional pictures, consistent with its negative local barrier.
5. These statements are conditional on the kinetic model, the unit transmission coefficient, the standard-state activities of 1, and the single optimised conformer per species. They are **not** a measured reaction rate and **not** a steady-state turnover frequency.

---

## 10. Validations and the important intermediate tool results

| Validation | Question | Outcome (evidence-linked) |
|---|---|---|
| `val_balance` | Is every profile point balanced? | All 9 Zn-route and all 5 base-route points: 69 atoms, net charge 0; all 10 balanced expressions report `atoms_balanced`/`charge_balanced` = true. |
| `val_stationary_points` | Are the saddle points genuine? | `tsn_deprot`: exactly 1 imag. mode (−517.7 cm⁻¹); `tsn_coupling`: exactly 1 (−328.84 cm⁻¹); both converged, no abort line. `tsn_base_deprot`: **no** imaginary mode → minimum, no barrier assigned. Three minima carry small spurious imaginary modes (−49.36, −23.39, −4.10 cm⁻¹), disclosed and not used. The independent CI-NEB climbing image of the carbonate deprotonation carries **two** imaginary modes (−99.68, −72.28 cm⁻¹) — a second, independent reason why that step gets no barrier. |
| `val_neb_climbing_image` | Does the CI-NEB path confirm a proton-transfer mechanism, and is its climbing image a first-order saddle point? | Yes for the mechanism: at the climbing image the transferring proton is 1.550 Å from the terminal sp carbon, 1.096 Å from the carbonate oxygen, C–H–O = 178.3°, and the image is +8.36 kcal/mol above the reactant image. **No** for the saddle-point character: the frequency analysis of that exact geometry gives **two** imaginary modes; the −72.28 cm⁻¹ mode overlaps the mass-weighted C–H/O–H stretch subspace by **0.62** (48 % of its amplitude on the protonated oxygen), the −99.68 cm⁻¹ mode by only **0.05** (alkyne 11 %, carbonate O 20 %). The NEB-TS eigenvector-following relaxation fell back to the reactant minimum. Conclusion: genuine proton-transfer path, **no first-order saddle point**, +8.36 kcal/mol as an **upper bound** (electronic, not a free energy). |
| `val_reaction_coordinate` | Do the imaginary modes match the expected coordinates? | Coupling: largest projection on the C–Br axis (0.2018), attacked carbon largest displacement (0.192). Metathesis: projections concentrated on H···C(ethyl) −0.5902, H···C(alkyne) +0.4744, H···Zn −0.1831. |
| `val_zinc_coordination` | Is Zn(II) supported by geometry rather than charges? | Three-coordinate N,O-chelated in every resting species (Zn–N 2.01–2.06 Å, Zn–O 1.96–2.01 Å, Zn–C 1.875–1.962 Å, Zn–Br 2.272 Å); all ligands anionic → d¹⁰ Zn(II) throughout. |
| `val_imaginary_mode_convention` | How does the imaginary mode enter ZPE/entropy? | The "excluded" convention reproduces the reported ZPE of every species to <1.3 × 10⁻⁷ Eh (0.0001 kcal/mol); inverted/signed variants are off by ≈0.04–0.05 kcal/mol for the TS. The imaginary mode therefore contributes **neither** to the ZPE nor to the vibrational entropy. |
| `val_smd_cds_convention` | How much does the omitted SMD-CDS term matter? | Per-species gap 0.00–6.04 kcal/mol (not a constant offset); per-point profile shifts −1.23 to +2.29 kcal/mol; principal local barrier 46.98 → **44.04 kcal/mol**; coupling local barrier −4.37 → −4.89 kcal/mol. **No conclusion changes.** |
| `val_goodvibes_crosscheck` | Is the recomputed profile consistent with GoodVibes? | Recomputed qh-G agrees with the GoodVibes qh-G values to ≤6.1 × 10⁻⁶ kcal/mol for every point of both routes. |
| `val_product_connectivity` | Is the connectivity derived rather than assumed? | Mapped product `Cc1ccc(C#CC#Cc2ccccc2)cc1` (C₁₇H₁₂); new bond R1 map 9 – R2 map 10, single sp–sp order; bromine removed; new C(sp)–C(sp) single bond at 1.345 Å between two 1.222 Å C≡C units. |
| `val_stereochemistry` | Is L-proline stereochemistry preserved? | CIP at C2 is **S** for the free acid and **S** for the coordinated prolinate; the amine N–H is retained in every zinc species; the stereocentre is never broken. |

**Important intermediate tool results used to obtain the answer** (all reproducible from the listed artifacts):
1. `outputs/analysis/profile_analysis.json` — the balanced two-temperature profile, barriers, activation thermodynamics and Eyring data.
2. `outputs/analysis/balanced_expressions.json` (+ `_table.csv`) — the ten balanced expressions with their Hartree arithmetic and balance checks.
3. `outputs/analysis/reference_frame_analysis.json` (+ `_table.csv`) — the three balanced references and the successive step free energies.
4. `outputs/analysis/reactive_center_audit.json` — imaginary modes, projections and reactive-bond geometry of every stationary point.
5. `outputs/analysis/zinc_coordination_audit.json` (+ `_table.csv`) — Zn first coordination spheres.
6. `outputs/analysis/zpe_convention_audit.json`, `imaginary_mode_convention.json` — the two thermochemistry-convention audits.
7. `outputs/analysis/smd_cds_convention_audit.json`, `cds_profile_impact.json`, `cds_convention_sensitivity.json` — the SMD-CDS gap, its per-point impact and the recomputed barriers.
8. `outputs/analysis/eyring_reference_frames.json` (+ `_table.csv`) — the conditional rate/timescale illustrations on all three references.
9. `outputs/analysis/stationary_point_table.csv` — the 23-species stationary-point audit from the native ORCA logs.
10. `outputs/stage_a_v17/product_mapping.json` — the atom-mapped product derivation and the proline CIP check.
11. `outputs/analysis/base_route_neb_ci_analysis.json` (+ `_table.csv`) — the CI-NEB path summary, the climbing-image geometry and frequency analysis, and the mass-weighted projection of the two imaginary modes onto the proton-transfer coordinate of the carbonate deprotonation.

---

## 11. Hypotheses, decisions and unresolved alternatives

**Hypotheses.**
* `hyp_zn_acetylide_catalysis` — the Zn/proline pair is a stoichiometric organozinc acetylide generator; L-proline protonolyses a Zn–Et bond and the remaining Zn–Et bond activates the terminal alkyne by σ-bond metathesis; the acetylide performs the Cadiot–Chodkiewicz coupling. → **supported within the computed finite path** (two validated saddle points, fully balanced profile, thermodynamically released product).
* `hyp_carbonate_base_only` — Cs₂CO₃ alone deprotonates the alkyne and the free acetylide couples. → **partially assessed**: thermodynamically accessible (−60.20 kcal/mol net) and mechanistically plausible (the CI-NEB path is a genuine proton transfer), but **no first-order saddle point** was located for the deprotonation step by any of the three search strategies, so there is no activation barrier and no kinetic conclusion; **neither confirmed nor excluded**.
* `hyp_redox_coupling` — the coupling proceeds through a change of the zinc oxidation state. → **not supported by the modelled pathway**: every Zn species is a three-coordinate d¹⁰ Zn(II) centre with anionic ligands only, and both validated saddle points are σ-bond metathesis and bromide displacement with no oxidation-state change. Higher-valent or radical zinc species and a bimetallic pathway were **not computed** and are therefore not excluded.
* `hyp_catalyst_turnover` — the retained BrZn(prolinate) is regenerated to the acetylide, so the zinc/proline pair is a catalyst. → **not computed** (regeneration, cycle closure and steady-state turnover are outside scope); no turnover claim is made.

**Key decisions.** Choice of active species from the full inventory rather than by assumption; product connectivity derived from the atom mapping; a fixed, affordable level of theory for all 23 species so that every number is comparable; the `tsn_deprot` restart with `%geom Calc_Hess false` after the ORCA augmented-Hessian abort; use of the literal `'auto'` scale factors rather than inventing numeric ones; computing three balanced references so that the local barrier and the finite-path height can be compared on a common footing; and keeping the constant-ΔG Eyring illustration strictly separate from the genuine 398.15 K ΔG.

**Unresolved / not computed:** catalyst regeneration, cycle closure, steady-state turnover and any energy span or rate-limiting step of a full cycle; higher-valent, radical or bimetallic zinc mechanisms; additional base-deprotonation routes; **the barrier of the carbonate deprotonation** (three search strategies failed to locate a first-order saddle point; the +8.36 kcal/mol CI-NEB climbing-image height is an electronic upper bound only); conformational sampling beyond one optimised conformer per species.

---

## 12. Conventions disclosed (and their effect)

1. **SMD-CDS omission.** ORCA prints both "Total Energy after SMD CDS correction" and "FINAL SINGLE POINT ENERGY"; GoodVibes 4.3.0 parses the latter, so the SMD cavity-formation-dispersion free-energy term is **not** included in the reported free energies. The per-species gap is 0.00–6.04 kcal/mol (species dependent, not a constant offset), shifting profile points by −1.23 to +2.29 kcal/mol and moving the principal local barrier from 46.98 to **44.04 kcal/mol** and the coupling local barrier from −4.37 to −4.89 kcal/mol. The gap is **disclosed, not silently corrected** (`outputs/analysis/cds_convention_sensitivity.json`).
2. **Imaginary-mode convention.** GoodVibes excludes the imaginary mode from both the zero-point energy and the vibrational entropy; this was established numerically, not assumed (ZPE reproduced to <1.3 × 10⁻⁷ Eh). The activation entropies of the two saddle points are consequently computed with one missing degree of freedom.
3. **No vibrational scaling.** The Truhlar v5 database contains no r2SCAN-3c entry, so both scale factors fall back to 1.0.
4. **Implicit-solvent entropy caution.** Grimme mRRHO (100 cm⁻¹) with the Head–Gordon enthalpy is a continuum approximation; GoodVibes itself warns that enthalpic and entropic terms cannot be safely separated with implicit solvation, so the **activation entropies are the least reliable numbers in this report** — which matters directly for the 398.15 K evaluation.
5. **Single conformer.** One optimised conformer per species; conformational entropic contributions are not sampled, so the free energies are upper bounds with respect to conformational freedom.
6. **Three minima with small spurious imaginary modes** (−49.36, −23.39, −4.10 cm⁻¹) indicate slightly non-converged vibrational analyses; disclosed, and no barrier was assigned to them.
7. **Standard state.** Gas-phase 1 atm convention throughout, consistently applied to both the 298.15 K and 398.15 K columns; no mixing with a 1 M solution convention.

---

## 13. Paths to relevant output files

**Deliverables**
* `report/results.json` — machine-readable submission record
* `report/report.md` — this report

**Durable evidence (all hashes recorded in `report/results.json`, all also inside `outputs/evidence/evidence_bundle.tar.gz`)**

| Path | Content |
|---|---|
| `outputs/stage_a_v17/product_mapping.json` | atom-mapped product derivation, CIP check |
| `outputs/stage_a_v17/species_manifest.json` | per-species identity, charge, multiplicity, role |
| `outputs/stage_a_v17/clash_report.json` | interatomic clash screen (0 errors) |
| `outputs/stage_a_v17/structures/*.xyz` (23) | every starting geometry |
| `outputs/stage_a_v17/inputs/*.inp` (23) | every ORCA input deck |
| `outputs/evidence/orca_*.log` (23) | native ORCA 6.1.1 stdout logs |
| `outputs/evidence/evidence_bundle.tar.gz` | archive of every file above plus all analysis outputs and code |
| `outputs/analysis/profile_analysis.json` | balanced two-temperature profile, barriers, Eyring |
| `outputs/analysis/profile_points.csv` | tabular profile with atom count and net charge |
| `outputs/analysis/profile_zn_route_complete_298K.json` | GoodVibes Zn-route profile (298.15 K) |
| `outputs/analysis/profile_base_route_298K.json` | GoodVibes base-route profile (298.15 K) |
| `outputs/analysis/thermochemistry_temperature_series.json` | GoodVibes series at 298.15 K and 398.15 K |
| `outputs/analysis/balanced_expressions.json` / `_table.csv` | E1–E10 with arithmetic and balance |
| `outputs/analysis/reference_frame_analysis.json` / `_table.csv` | three balanced references, step free energies |
| `outputs/analysis/eyring_reference_frames.json` / `_table.csv` | conditional Eyring on all references |
| `outputs/analysis/reactive_center_audit.json` | imaginary modes, projections, reactive bonds |
| `outputs/analysis/stationary_point_table.csv` | 23-species stationary-point audit |
| `outputs/analysis/zinc_coordination_audit.json` / `_table.csv` | Zn first coordination spheres |
| `outputs/analysis/zpe_convention_audit.json` / `_table.csv` | ZPE reconstruction and convention test |
| `outputs/analysis/imaginary_mode_convention.json` / `_table.csv` | imaginary-mode convention audit |
| `outputs/analysis/smd_cds_convention_audit.json` / `_table.csv` | per-species SMD-CDS gap |
| `outputs/analysis/cds_profile_impact.json` / `_table.csv` | per-point CDS impact |
| `outputs/analysis/cds_convention_sensitivity.json` / `_table.csv` | barriers/heights under the alternative convention |
| `outputs/analysis/species_logs.tar.gz` | archived native ORCA logs used by the audits |
| `code/*.py` (all analysis programs) | every analysis program, hash-recorded |
| `code/goodvibes/*.yaml` | the GoodVibes profile definitions |
| `code/orca_decks_v19/tsn_deprot_restart.inp` | the restarted saddle-point deck |
| `data/system.json` | supplied input (unmodified) |

**Failure handling** (recorded in `report/results.json` → `failure_report`): the ORCA augmented-Hessian abort on `tsn_deprot` was resolved by restarting from the last converged geometry with `%geom Calc_Hess false` and `Recalc_Hess 10` (converged in 20.6 min with exactly one imaginary mode at −517.7 cm⁻¹); the `OptTS` run for the carbonate deprotonation relaxed to a minimum and is therefore reported **without** a barrier; the GoodVibes action layer's rejection of numeric scale factors was resolved by passing the literal `'auto'`; three managed analyses failed on their first attempt (normal-mode parser `IndexError`, route-flattening `ValueError`, ZPE-audit `NameError`) and were fixed and re-run successfully. **No barrier, rate or product was invented for any failed step.**

---

## 14. Bottom line

The Zn/proline pair is best understood as a **stoichiometric organozinc acetylide generator**: L-proline protonolyses diethylzinc (−39.17 kcal/mol) and the resulting ethylzinc prolinate activates the terminal alkyne by σ-bond metathesis (−17.55 kcal/mol), delivering a chelated d¹⁰ Zn(II) acetylide 56.73 kcal/mol below the starting inventory. That acetylide then performs an SN2-like C(sp)–C(sp) coupling with the alkynyl bromide — C–Br 1.792 → 2.358 Å, new C(sp)–C(sp) bond 1.469 Å at the saddle point and 1.345 Å in the product — giving 1-phenyl-4-(p-tolyl)buta-1,3-diyne (C₁₇H₁₂) plus bromozinc L-prolinate, with zinc remaining **+2** throughout. The whole finite path is **−110.36 kcal/mol** exergonic at 298.15 K (1 atm, SMD ethanol, r2SCAN-3c). Its principal activation demand is the **Zn-mediated C–H activation**: **+46.98 kcal/mol** as a local barrier, but only **+10.67 kcal/mol** as a height on the common precatalyst/reactant reference, the 36.30 kcal/mol difference being the amount by which the pre-reactive complex already lies below the starting inventory; the coupling saddle point imposes no activation demand at all (−4.37 kcal/mol). Heating to 125 °C helps enormously the H-transfer *from a pre-formed precursor* (conditional Eyring rate up by ~10⁸–10⁹) but **hurts** the same step measured from the raw inventory (height +10.67 → +15.76 kcal/mol; conditional rate down by ≈5×), because heating destabilises the preceding intermediates. All kinetic statements are conditional single-channel Eyring illustrations (κ = 1, activities = 1) and are neither a turnover frequency nor a measured reaction rate.
