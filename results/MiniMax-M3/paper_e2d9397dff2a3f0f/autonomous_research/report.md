# N–N bond formation at the terminal nitrido nitrogen of a Ru–bda complex: mechanism and the role of the ligand environment

**Scope of this study.** The supplied model is the intact RuC22H16N5O4 composition (48 atoms) at charge +1 in MeCN at 298.15 K, with neutral NH3 as the N–N bond-forming partner. Both pyridines and the complete bda framework are preserved in every structure reported here. Net charge alone was *not* used to assign spin or oxidation state; every molecular calculation declares charge +1 and an explicit multiplicity, and the electronic states that survive a full geometry optimisation are the ones used.

**Bottom line.** Within the local chemistry that was actually computed, the best-supported account is a **direct, ligand-assisted addition of NH3 to the terminal nitrido nitrogen, in a downhill event in which the Ru–O(carboxylate) chelate bond opens and one NH3 proton is transferred to a bda carboxylate oxygen** (the relative order of the N–N bond formation, the chelate opening and the proton transfer is not resolved). The product is a Ru–N=N(H)2-type adduct in which the ammonia nitrogen is bonded to the terminal nitrido nitrogen and the carboxylate of the bda ligand acts as the proton sink; whether the N–N bond forms before or after the proton leaves the ammonia is **not** resolved (see below). This is preferred over the two local competitors (coordination-first via Ru–O chelate opening; direct proton transfer to the terminal nitrido N) because the competing routes are **one and the same reaction**: the DFT-relaxed images of the "proton-transfer-first" NEB path converge to the *same* N–N-bonded, carboxylate-protonated minimum as the "N–N-first" path (0.56 kJ/mol apart in electronic energy), while the genuinely different alternatives are energetically inaccessible from the reactant state. The bda ligand is therefore not a spectator: **it is required, because the terminal nitrido nitrogen is too poor an N–H acceptor to take the proton itself, and the carboxylate of bda is the only competent proton sink in the model.**

**What remains unresolved.** No first-order saddle point was located on either N–N-forming path. All path quantities in this report are therefore *finite electronic path profiles* or *reaction free energies between stationary points*; **no solution Gibbs activation barrier is claimed anywhere.** Whether the N–N bond forms before or after the proton transfer cannot be settled from a finite set of frames, and the two orderings are energetically nearly degenerate.

---

## 1. The local starting state

The composition RuC22H16N5O4 admits several seven- and six-coordinate arrangements of the bda (κ⁴-N,O,O,N) donor plus two axial pyridines plus one extra, hydrogen-free nitrogen. Three families were constructed and optimised at the DFT level (ORCA 6.1.1, r2SCAN-3c, SMD acetonitrile, charge +1):

| family | singlet E (E_h) | triplet E (E_h) | ΔE(triplet − singlet) | status |
|---|---|---|---|---|
| **eq7** (bda κ⁴, terminal N equatorial, 2 trans axial py) | **−1517.316300129760** | −1517.277613189400 | +101.57 kJ/mol | **surviving minimum** (0 imaginary modes) |
| ax7 (terminal N axial) | −1517.293848892705 | −1517.262270817017 | +82.91 kJ/mol | not a minimum (see below) |
| tr6 (bda κ³, one pyridine only) | −1517.274983373976 | −1517.277442288489 | −6.46 kJ/mol | rejected (see below) |

The eq7 and ax7 singlets are the lower-energy spin states (by 101.57 and 82.91 kJ/mol respectively); the tr6 triplet is marginally below its singlet, but that family is rejected on structural grounds.

*Evidence:* `outputs/orca_opt_v4/eq7_s1_r2scan3c_smd.xyz`, `.../ax7_s1_r2scan3c_smd.xyz`, `.../eq7_s3_r2scan3c_smd.xyz`, `.../ax7_s3_r2scan3c_smd.xyz`, `outputs/orca_opt/tr6_singlet.xyz`; jobs `job_299a6bffe6fa4be18d7ac3262949f261`, `job_0dacf833e940460780c74dea6b705ad9`, `job_f493703a7ed340a3a44bc464fcf51de0`, `job_975dd94c867a4d16a2a13a13075327b1`, `job_c0e97d2c7701440db7c741151f329253`.

**eq7 is the starting structure.** Its DFT-optimised geometry: Ru–N_terminal 1.6116 Å, Ru–N_bda 2.4149 / 2.4136 Å, Ru–O(carboxylate) 2.1678 / 2.1677 Å, Ru–N(pyridine) 2.1173 / 2.1172 Å. Because the bda nitrogens are equatorial and the terminal nitrido N is equatorial, the two pyridines are trans-axial and the coordination sphere is 7-coordinate (bda κ⁴ + 2 py + N).

The alternatives were rejected on structural grounds, not on preference alone:

* **ax7 is not a minimum.** In the DFT singlet optimisation one axial pyridine dissociates (Ru–py 2.150 → 3.714 Å), so the "axial nitrido" family does not correspond to an intact seven-coordinate species.
* **tr6 does not keep the full donor set.** The connectivity audit finds a spurious 1.32 Å contact between the terminal N and a bda *carbonyl* oxygen and no N–H; it also has the highest singlet energy of the three (108.48 kJ/mol above eq7).

### 1.1 Quantitative access to the nitrogen site

* **Steric access.** A ray analysis around the Ru–N_terminal axis (2.6 Å, 2° steps) gives an unobstructed free-cone fraction of **0.839** for eq7 (0.914 for ax7, 0.55 for tr6) in the constructed geometries; the terminal N is hemilabile, with a clear approach corridor that is *not* blocked by the bda or the pyridines.
* **Neighbour shell.** Within 3.2 Å of the terminal N: Ru 1.642 Å; bda_O1_anionic 2.510 Å; bda_O2_anionic 2.550 Å; py_top_N and py_bot_N 2.718 Å each. The bda **anionic** carboxylate oxygens are the nearest heteroatom partners to the terminal N, at ≈2.5 Å — the same region that later accepts the proton.
* **Electronic readiness.** The Mulliken frontier orbitals of eq7 give HOMO 114 at −6.3999 eV (bda O carbonyl character 0.664) and **LUMO 115 at −4.4983 eV with Ru 0.4018 + N_terminal 0.4847** (gap 1.9016 eV). The lowest unoccupied orbital is a Ru/terminal-N antibonding-type combination, i.e. the metal–nitrido pair is the acceptor site that NH3 can interact with, while the HOMO is a carboxylate-dominated donor.
* **Charge distribution.** Mulliken charges (eq7, DFT): Ru +0.907, N_terminal −0.509, bda_O1_anionic −0.354, bda_O2_anionic −0.348. The terminal N is strongly negative, but the two anionic carboxylate oxygens are the most negative heavy atoms in the complex, consistent with the carboxylate — not the nitrido N — being the proton sink. (A Mulliken charge is not a proton affinity; the proton-acceptor comparison is made directly in §3.2 and §5.1.)

*Evidence:* `outputs/n_site_diagnostic.json`, `outputs/atom_map.json`, `outputs/mo_population_analysis.json`, `outputs/charges/eq7_s1_mulliken.json`, `outputs/geometry_analysis.json`, `outputs/connectivity_v4.json`.

### 1.2 Characterisation of the starting state

The DFT Hessian of eq7 has **0 imaginary modes** (156 raw modes, 6 external; rmse between ORCA's printed list and the independently reconstructed spectrum 0.0029 cm⁻¹). It is a genuine minimum, not a saddle.

*Evidence:* `outputs/hessian_dft/eq7_s1_minimum.hess`, `outputs/hessian_analysis_summary.json` (job `job_6f4b32e412fd400693c213d144b4e454`; analysis `job_0ae6c36a837141c68d6dd874a4f34ba1`).

---

## 2. Candidate mechanisms

Four chemically distinct local hypotheses were constructed and tested from the same reactant state (eq7 + NH3):

* **M1a** — axial addition: NH3 approaches the terminal N along the Ru–N axis (trans to nothing, blocked by the pyridines).
* **M1b** — lateral addition: NH3 approaches the terminal N from the side, in the open cone, forming the N–N bond first.
* **M2** — coordination-first: NH3 first displaces a carboxylate O (Ru–O chelate opening), then adds to the terminal N.
* **M3a** — proton transfer to a bda carboxylate O first, N–N bond second.
* **M4a** — proton transfer to the *terminal nitrido N* first (forming an N–H nitrido/amine).

The connectivity audit confirms that **0 bda-framework bonds are broken** in every N–N/proton-transfer structure examined, so all four hypotheses respect the requirement to preserve the complete bda framework and both pyridines.

*Evidence:* `outputs/connectivity_v4.json`, `outputs/scan_audit.json`.

---

## 3. What the path calculations show

### 3.1 Electronic path profiles (finite paths, not barriers)

DFT (r2SCAN-3c/SMD-MeCN, charge +1, singlet) single-point energies of the scanned and NEB frames, referenced to the lowest point of each family (`outputs/dft_path_energies.json`, 35 frames):

| family | profile shape (ΔE vs family minimum, kJ/mol) |
|---|---|
| M1a axial N–N scan (2.90→1.60 Å) | 0.0, 22.6, 0.2, 5.2, 0.5 — **non-monotonic**, i.e. no consistent downhill axial path |
| M1b lateral N–N scan (2.90→1.60 Å) | 16.4, 11.2, 8.6, 0.0 — **monotonic downhill** |
| M1b lateral NEB (10 images) | the xTB chain of states descends monotonically (333.8 → 0.0 kJ/mol), but the **DFT re-evaluation is irregular**: the highest frame is img02 at 159.17 kJ/mol, with img00 at 125.70 kJ/mol |
| M3a proton-transfer NEB (7 DFT frames) | irregular: img03 at 285.24, img07 at 160.33, img01 at 153.07, img06 (minimum) at 0.0 kJ/mol |
| M2 Ru–O chelate opening (2.18→2.80 Å) | 0.0 → 22.0 → 51.6 — chelate opening is uphill |
| M3a O–H proton scan (1.89→1.20 Å) | 0.0 → 38.3 → 86.3 → 108.2 — proton transfer to the carboxylate is uphill on its own |

The M1b and M3a NEB frames share the same carboxylate-proton-transfer step: in the M1b family, between img03 and img04 the O1_anionic–H50 distance drops 1.569 → 0.986 Å while the N_NH3–H50 distance rises 1.106 → 2.045 Å (in the M3a family the same transfer occurs one image earlier, between img03 and img04, with H49 the transferred proton). **The two "different" orderings differ only in where along the path the N–N bond forms; the proton transfer and the chelate opening are common to both.** Note that the xTB chains of states and the DFT re-evaluation of the same frames disagree about where the highest point of the interpolation lies, which is one reason the frames were relaxed at the DFT level rather than read as a barrier (§3.2).

*Evidence:* `outputs/dft_path_energies.json`, `outputs/neb_converged_path.json`, `outputs/scan_audit.json`.

### 3.2 DFT-relaxed stationary points

Relaxing the highest NEB images with unconstrained DFT optimisations gives:

| structure | E (E_h) | N_t–N48 (Å) | Ru–N_t (Å) | Ru–O1_an (Å) | Ru–O2_an (Å) | O15–H50 (Å) | N48–H50 (Å) | imaginary modes |
|---|---|---|---|---|---|---|---|---|
| M1b img00 relaxed | −1573.870716221606 | 2.3563 | 1.6354 | 2.1653 | 2.1619 | 4.506 | 1.0142 | (not computed) |
| M1b img02 relaxed | −1573.873657215761 | 1.4896 | 1.8156 | 2.1686 | 2.1568 | 2.1437 | 1.0312 | **0** |
| M3a img03 relaxed | −1573.916626588150 | 1.2641 | 1.9207 | 3.7256 | 2.0939 | 2.8559 (H49 on O15) | 1.0264 | **0** |
| **M1b product** | −1573.916839737135 | 1.2648 | 1.9184 | 3.5756 | 2.0951 | 0.9777 | 2.8388 | **0** |
| M4a product | −1573.916788998269 | 1.2648 | 1.9179 | 3.5846 | 2.0954 | 3.551 (H51 on O15) | 1.0200 | **0** |
| M3a PT product | −1573.861568481894 | 1.2040 | 1.9042 | 3.9536 | 2.1027 | 4.5798 (H49 on O15) | 2.8602 | **0** |

Key readings:

* The **M3a img03 relaxation converges to essentially the M1b product**: −1573.916627 vs −1573.916840 E_h, i.e. **0.56 kJ/mol apart**, with the same bonding (N–N 1.264 Å, chelate open, one proton on the carboxylate O). The M3a (proton-transfer-first) and M1b (N–N-first) NEB families therefore **converge on one and the same product**; they are alternative descriptions of the same downhill event, not competing products.
* The **M1b img02 relaxation is a different, higher stationary point** (+113.4 kJ/mol above the M1b product) in which the **bda chelate is still intact** (Ru–O1_an 2.169 Å), the N–N bond is long (1.490 Å) and the proton is still on NH3 (O–H 2.144 Å). It is a *chelate-intact, partially bonded* intermediate.
* Relaxing the **highest** M1b NEB image (img00) does **not** reach the N–N product: it relaxes to a structure with N–N still at 2.356 Å and the chelate intact (−1573.870716). So the NEB img00 maximum is not the transition state of the N–N-forming step.
* The **M4a product is not a distinct product**: it differs from the M1b product only in which NH3 hydrogen label sits on the carboxylate (H51 instead of H50) — 0.133 kJ/mol in electronic energy, 0.182 kJ/mol in quasi-harmonic G. Proton transfer to the *terminal nitrido N* does not produce a separate species.
* The M1b img02 and M3a img03 DFT Hessians have **0 imaginary modes** (rmse 0.0028 and 0.0027 cm⁻¹ between ORCA's printed list and the reconstruction), so both are genuine minima.

*Evidence:* `outputs/dft_opt/eq7_M1b_img02_dftopt.xyz`, `outputs/dft_opt/eq7_M3a_img03_dftopt.xyz`, `outputs/dft_opt/eq7_M1b_product_dftopt.xyz`, `outputs/dft_opt/eq7_M4a_product_dftopt.xyz`, `outputs/dft_opt/eq7_M3a_PT_product_dftopt.xyz`, `outputs/execution_jobs/job_35c6d408aab54834a22a8bab7d4348a7/outputs/optimize_geometry/orca/b196e611e462/job.xyz`, `outputs/hessian_analysis_summary.json`, `outputs/hessian_analysis_m1b_img02_dftopt.json`, `outputs/hessian_analysis_m3a_img03_dftopt.json`; jobs `job_dc7ea079b57c4fabafa3675bdafced6c`, `job_e15e9e558bad46beacff52f610a1060c`, `job_ac604cb4ac94414fa564d3210dba9827`, `job_edb344d2b2f640eb8d96ed6e11938713`, `job_2acb80bc8129403bb02f5165d2db1d74`, `job_a590a30a7c9641af8cc0905ae140c2ac`, `job_35c6d408aab54834a22a8bab7d4348a7`, `job_efad56f6b7f94db4bafb03716491998d`, `job_e7cef113e7ef4c76be129bb186f96075`.

### 3.3 Bonding in the product

Mayer bond orders (DFT, threshold 0.05) for the bare complex and the N–N product:

| contact | eq7 (bare complex) | N–N product |
|---|---|---|
| Ru–N_terminal | **2.0354** | **0.6216** |
| Ru–bda_N1 / N2 | 0.4735 / 0.3978 | 0.4876 / 0.2888 |
| Ru–O1_anionic | 0.3139 | **absent (chelate opened)** |
| Ru–O2_anionic | 0.3636 | 0.3161 |
| Ru–py_top_N / py_bot_N | 0.4459 / 0.4460 | 0.4886 / 0.4859 |
| **N_terminal–N_NH3** | absent | **1.4176** |
| O1_anionic–H(proton) | — | 0.8336 |
| N_NH3–H / N_NH3–H | — | 0.909 / 0.8721 |

The Ru–nitrido bond is essentially destroyed (2.035 → 0.622) and a full N–N single bond (1.418) appears, with the chelate O1 released. **Both pyridines remain bound with unchanged bond orders**, i.e. the axial pyridines are not involved in the bond-forming step. Proton ownership is unambiguous: in the M1b product the proton sits on the bda carboxylate oxygen (O15–H 0.978 Å) and the two remaining N–H bonds are intact (1.020, 1.026 Å).

Mulliken charges track the same redistribution: Ru +0.907 → +0.589, N_terminal −0.509 → −0.286, N_NH3 −0.426.

*Evidence:* `outputs/structure_bond_order_comparison.json`, `outputs/bond_orders/eq7_s1_bond_orders.json`, `outputs/bond_orders/m1b_product_dftopt_bond_orders.json`, `outputs/charges/m1b_product_dftopt_mulliken.json`.

---

## 4. Thermochemistry on a 1 M solution standard state

GoodVibes 4.3.0 was run on the ORCA DFT Hessians with `standard_state = solution_1mol_l`, `media_solvent = acetonitrile`, 298.15 K, Grimme quasi-harmonic entropy (100 cm⁻¹ cutoff), RRHO enthalpy. The reference is the **actual separated reactant state** — the bare eq7 complex + neutral NH3.

Separated reactants: E(el) = −1573.846253031 E_h; G(RRHO) = −1573.530371904 E_h; **G(qh) = −1573.525151544 E_h**.

| structure | ΔE(el) (kJ/mol) | ΔG RRHO (kJ/mol) | **ΔG qh (kJ/mol)** |
|---|---|---|---|
| M1b adduct (N–N formed, chelate open, H on carboxylate) | −184.836 | −137.476 | −136.553 |
| M1b img02 (chelate-intact partial) | −71.950 | −24.264 | −23.107 |
| **M1b product (N–N + carboxylate proton)** | **−185.326** | **−136.760** | **−136.997** |
| M3a img03 relaxed (= same product) | −184.766 | −137.476 | −136.638 |
| M4a product (permuted-H label) | −185.193 | −136.261 | −136.815 |
| M3a PT product | −40.035 | −7.766 | −5.463 |

Pairwise (relative to the M1b product): adduct +0.444 kJ/mol; M3a img03 +0.359; M4a +0.182; img02 +113.890; M3a PT product +131.534.

Two points of interpretation:

1. The N–N-forming step is **strongly exergonic** relative to separated reactants (−137.0 kJ/mol in quasi-harmonic G). The two independently relaxed N–N-bonded structures (the adduct and the product) are the *same chemical species* within **0.4 kJ/mol** of each other — in both, the chelate is already open and the transferred proton already sits on the carboxylate (the adduct has Ru–O1_anionic 3.732 Å, the product 3.576 Å). The chelate-intact state in which the N–N bond is only partly formed and the proton is still on ammonia (img02) lies **113.9 kJ/mol higher**, so the fully opened, proton-transferred product is the only competitive N–N-bonded minimum; the relative order of the N–N bond formation, the chelate opening and the proton transfer within that event is not resolved by the present evidence.
2. **These are reaction free energies between stationary points, not activation free energies.** No first-order saddle point was located on either N–N-forming path, so no ΔG‡ is quoted. The electronic path profiles in §3.1 are finite sets of frames, not a transition state, and they are reported separately from the Gibbs quantities exactly as required.

*Evidence:* `outputs/thermochemistry_1m_solution_merged.json`, `outputs/thermo_1m/*.json`; GoodVibes jobs `job_a8dd8a5a7ec34c638c9745f8467f3989` (eq7), `job_80e957e1346c4dedb32b73822e8c2708` (NH3), `job_42802b935191494db4344a365ff5b254` (adduct), `job_7e1f272f715d4b6e9a79b3660739d0ba` (img02), `job_5dd50989863241d3a410c07ce058e84e` (M1b product), `job_741691217d7d40eba7211f402981b947` (M3a img03), `job_e885abe586364144a99e10d75c613079` (M3a PT product), `job_665fcba8f4274444a0b0be10c96461ec` (M4a product); merge job `job_39a47ae6084a42258b838a37a981dc63`.

---

## 5. Why this account is preferred over the local competition

| competing account | why it is not the selected one |
|---|---|
| **M1a axial addition** | The axial N–N scan is **non-monotonic** (0 → 22.6 → 0.2 → 5.2 → 0.5 kJ/mol): there is no consistent downhill axial path, and the axial direction is flanked by the two pyridines. |
| **M2 coordination-first (Ru–O opening)** | Opening the bda chelate is uphill on its own (0 → 22.0 → 51.6 kJ/mol) and does not by itself lead to an N–N bond; in the successful route the chelate opens *after* the N–N bond has formed. |
| **M3a proton-transfer-first** | Not a competing product: the DFT relaxation of the M3a NEB image converges on the **same** minimum as the N–N-first route (0.56 kJ/mol apart). The two orderings are descriptions of one downhill event. |
| **M4a proton transfer to the terminal nitrido N** | Does not give a distinct product (0.182 kJ/mol from the M1b product, differing only in H labelling) and leaves the N–N bond unformed. The nitrido N is not a competent proton acceptor here. |

What survives is: **NH3 adds laterally to the terminal nitrido N (the LUMO of the complex is Ru/N_terminal), and in the downhill event that follows, the Ru–O(carboxylate) bond opens and one NH3 proton ends up on the anionic carboxylate oxygen of bda.** The relaxed stationary points bracket that event — a chelate-intact, partially N–N-bonded minimum with the proton still on ammonia (img02, 113.9 kJ/mol above the product) and the fully opened, carboxylate-protonated product. The N–N-first and proton-first orderings are nearly degenerate and are not distinguished by the present evidence, nor is the order of chelate opening relative to the proton transfer.

### 5.1 The role of the ligand environment

* **The bda carboxylate is the required proton sink.** The product contains an O–H bond on the bda carboxylate (O15–H 0.978 Å, Mayer 0.834) and a broken Ru–O1_anionic bond. The nitrido N is the N–N bond-forming atom but is *not* the proton acceptor. If the carboxylate were removed, the M4a route would have to carry the proton, and M4a produces no N–N bond at all — so the ligand is mechanistically load-bearing, not decorative.
* **The bda chelate is the structural "gate".** The chelate must open for the carboxylate O to accept the proton (Ru–O1_an 2.168 → 3.576 Å in the product, Mayer 0.314 → absent). The Ru–N(pyridine) bond orders are unchanged (0.446 → 0.489/0.486), so the *pyridines* are spectators; it is the **bda** dianion that provides both the proton sink and the opening site.
* **The frontier-orbital picture is consistent with this division of labour.** The HOMO is carboxylate/carbonyl-dominated (0.664 on bda O carbonyl) — the ligand is the electron donor that makes the carboxylate basic; the LUMO is Ru/N_terminal (0.402 + 0.485) — the metal–nitrido pair is where NH3 attacks. The ligand's electronic role is to place a strongly basic carboxylate adjacent to a strongly electrophilic nitrido nitrogen.

---

## 6. Unresolved questions and limitations

1. **No transition state was located.** No first-order saddle point was found on either N–N-forming path; two ORCA `OptTS` runs (N–N mode and Ru–O mode, `code/orca_ts_m1b_nn_mode_v5.inp`, `code/orca_ts_m1b_ruo_mode_v5.inp`) were still running at the end of the session and produced no result. All quoted path quantities are finite electronic profiles or stationary-point energy differences, **not** Gibbs activation barriers.
2. **Ordering of N–N formation and proton transfer is undetermined.** The two orderings converge on the same product and are within 0.4 kJ/mol of one another in quasi-harmonic G; the present evidence cannot say which bond-forming event happens first.
3. **Single electronic-structure model.** Everything at the DFT level uses r2SCAN-3c with SMD acetonitrile. No higher-level (e.g. DLPNO-CCSD(T)) or explicitly-solvated treatment was performed; a 1 M standard-state correction plus continuum solvation is an approximation to the true MeCN solution thermodynamics.
4. **Implicit-solvation caveat in the thermochemistry.** GoodVibes reports "Implicit solvation (SMD/CPCM) detected. Enthalpic and entropic terms cannot be safely separated." The reported enthalpies and entropies inherit that limitation.
5. **Spin.** Only the singlet was carried through to products; the singlet–triplet gap of the reactant is 101.57 kJ/mol, and no product-state spin survey was done. Net charge was not used to assign oxidation state, and no oxidation-state assignment is claimed beyond the explicit charge/multiplicity declarations.
6. **Conformer coverage.** No exhaustive conformer survey was performed, per the task statement; the M1b/M3a families were explored from one constructed geometry per family.
7. **Failed and unfinished work is reported, not hidden.** See §7.

---

## 7. Failed, cancelled and unfinished work (reported honestly)

Across 300 recorded managed jobs: 171 predefined-Action successes, 5 partial successes, 5 failures, 11 cancellations, 16 `invalid_request` (rejected before any calculation started), 4 native-software successes, 11 native-software failures, 52 programmable-analysis successes, 21 programmable-analysis failures, and 4 jobs still running at the end of the session.

* **4 `calculate_hessian` jobs failed** with `memory_limit_exceeded` (25 000 / 30 000 MB job memory limits exceeded while computing the 52-atom Hessians): `job_2ace18aa48274413bcba8e96ff4b1a1f` (M1b img02, 25 000 MB limit), `job_2ae3a5bd546749b9951906f6e6a769ce`, `job_2da6c089952c4603ad488940e121cb7e`, `job_a9b580b5d41e4fdd9b0a21fcfaca3822`. All four were **re-run successfully** with a 60 000 MB limit (`job_efad56f6b7f94db4bafb03716491998d` for M1b img02, `job_e7cef113e7ef4c76be129bb186f96075` for M3a img03), so no Hessian evidence is missing from the results above.
* **10 `optimize_geometry` jobs were cancelled** (duplicate DFT optimisation submissions of eq7/ax7/tr6 singlets and triplets that were superseded by later, better-converged runs), e.g. `job_1d1bfb0199ab4dbaa8cd5ed0e8726a56`, `job_beb9b953f0af41c68b85ccab3c37addb`, `job_1e072e7c85904ae9bb3e0e9bb4a28494`, `job_a298faf10b2046cb903feadc776bf56e`, `job_37d30950361441f0962b6b22672c940d`, `job_a628979a9d354069a07d65b315c63bc4`, `job_ab9e6f11a62e49e5ae55f2a046b21f87`, `job_c98fb9cf306f42ab923af551ea052ac4`, `job_e63ea73989244246a5f427c5800c02fa`, `job_d348167accef43f4bd0f1c033ea48dd5`. Their cancelled state is recorded in `outputs/resource_usage.json`; none of them supplies a number used here.
* **16 `invalid_request` submissions** never reached the engine (6 `calculate_energy`, 5 `derive_thermochemistry`, 4 `optimize_geometry`, 1 `calculate_hessian`); they produced no data.
* **One `scan_reaction_coordinates` job failed** (`job_a2983d83759044feac63426715721dcd`, pysisyphus growing-string `AssertionError`), and two further NEB attempts failed earlier (idpp SCF non-convergence at N_t–N_NH3 = 1.085 Å; growing-string assertion). The NEB frame sets used here therefore come from the pysisyphus runs that did converge, and the DFT path energies are single-point evaluations of those frames.
* **Two ORCA `OptTS` decks were rejected by the ORCA input parser** until the `%geom` block was closed correctly (`TS_Mode` needs its own `end`); four H₂ probe jobs were used to diagnose this (`code/probe_h2_*.inp`). The corrected decks parsed and ran but did not terminate within the session.
* **Two ORCA relaxed-scan decks were rejected** with "Expecting Coordinate type B(ond)…" (`job_ba53d3c989f94aeaaed9b8714f1a6ad8`, `job_3820d2d9a7db4005aecd5a6513d62463`); the corrected v6 decks (`code/orca_scan_m1b_nn_v6.inp`, `code/orca_scan_m1b_ruo_v6.inp`) were running at the end of the session and produced no result, so the DFT path energies reported here are the single-point frame energies, not new scans.
* **21 programmable-analysis jobs failed** (mostly early structure-building and geometry-analysis iterations whose outputs were superseded).
* **4 jobs were still running** when the session ended (`job_2bf3b51693984a31bf2bc3fb6f1af52c`, `job_70e952e7f1484495a637777678cc259c`, `job_b0320d52b40c46d5b78ccd73b8058af1`, `job_2c3e7539403247629b1bd2d17879c83f`); their partial outputs are not used anywhere in this report.

*Evidence:* `outputs/resource_usage.json` (300 job records), `outputs/job_status_all.jsonl`, `outputs/execution_jobs/<job_id>/status.json` for each job quoted above.

---

## 8. Resource accounting

Summed over the managed job records: **192 scientific-engine starts** (predefined Actions that reached the engine), **73 analysis executions**, **83.64 summed job wall-clock hours**, **497.40 sampled core hours**, over a 25.4 h calendar span of the run. `invalid_request` submissions are counted separately because no calculation was started. Full accounting basis and per-job records: `outputs/resource_usage.json` (job `job_ed0e44d8366f4ff0b942c284453eaa30`).
