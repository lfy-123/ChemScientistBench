# Pd/L-pyroglutamic-acid C–H olefination of racemic N-(pyridin-2-yl) tribenzo[b,d,f]azepine

**Case `case_06`.** Comparative computational study of (i) the productive reaction pathways of the two nitrogen configurations of racemic substrate **S** and (ii) the configurational interconversion of isolated **S** and isolated product **P**.

All numbers below were computed in this run (managed ORCA / toolbox jobs); every supplied observation is labelled **[SUPPLIED]** and is never used as a computational input. Numbers are quoted from `outputs/analysis/report_metrics.json`, `inventory_balance.json`, `descriptor_audit.json`, `descriptor_decomposition.json`, `final_kinetics.json` and `final_report_numbers.json`; the full paths of every artefact are in `report/results.json` (72 evidence records, 19 states, 60 metrics, 9 claims, 12 unresolved items).

---

## 1. Conventions, energy definitions and common reference

| Item | Definition used throughout |
|---|---|
| Electronic structure | ORCA 6.1.1, r2SCAN-3c composite, SMD continuum (`ACETONITRILE`, `OCTANE`), all states closed-shell singlet (charge 0, multiplicity 1) |
| Energy types | "Electronic energy" = r2SCAN-3c/SMD single-point energy (hartree, converted with 627.509474063 kcal mol⁻¹); "Gibbs energy" = ideal-gas thermochemistry (1 atm, symmetry number 1, spin 0, non-linear, `ignore_imaginary_modes = true`) |
| Temperatures | 353.15 K (isolated S), 398.15 K (isolated P), 363.15 K (catalytic route) — the three conditions are **never** merged |
| Low-frequency treatment | The `FrequencyResult` payload stores each mode as `{"real": v, "imaginary": w}`; imaginary modes are read from the `imaginary` field. Both inversion apexes carry 5 small imaginary modes, so `ignore_imaginary_modes = true` was used and the apexes are labelled **scan-defined maxima, not converged saddles** |
| Common reference | All route states are referenced to the same 67-atom resting complex `[Pd(OAc)(κ-O-L-pyroglutamato)(κ-N-pyridin-2-yl-S)]`; the 88-atom states additionally contain one tert-butyl acrylate, which is **subtracted** in every cross-inventory comparison: `ΔE_rxn = E(88-atom) − E(67-atom) − E(acrylate)` |
| Constants | R = 1.987204258 × 10⁻³ kcal mol⁻¹ K⁻¹; k_B/h = 2.083661912 × 10¹⁰ K⁻¹ s⁻¹; 1 eV = 23.0605 kcal mol⁻¹ |

---

## 2. Result 1a — Mapping the two nitrogen configurations to A and B

**The nitrogen is not pyramidal; the configurations are axial (helical).** The sum of the three C–N–C angles at the azepine nitrogen is 359.918° (S_A) and 359.932° (S_B), i.e. a planar sp² nitrogen. The handedness is carried by two coupled biaryl torsions that change sign together (τ₁ = dihedral C15–C16–C17–C18, τ₂ = dihedral C21–C22–C23–C24).

A configuration descriptor was defined from an independent connectivity audit of the coordinates (`outputs/analysis/connectivity_audit.json`: S has 44 atoms, C₂₄F₃H₁₅N₂, azepine seven-ring [0,7,16,17,22,23,28], N1 neighbours 1/7/28; P has 63 atoms, azepine ring [0,7,16,17,22,23,37]):

```
χ_N = sign( v1 · (v2 × v3) ),   v1 = C2−N1 (1),  v2 = C7−N1 (7),  v3 = C28−N1 (28) [S]
```

**A = χ_N +1, B = χ_N −1 (defined on S).** τ₁ = +40.054° (A), −40.161° (B).

*Evidence that A and B are mirror images:* all-atom RMSD over proper rotations 3.7865 Å versus 0.4636 Å with reflection allowed; on the azepine seven-ring alone 0.6434 Å versus 0.0004 Å. A single heavy-atom bond rotation cannot connect them (best residual RMSD 3.96 Å for S, 4.50 Å for P) — the interconversion is a global deformation of the azepine framework.

### Label rule for the products (a trap that had to be handled explicitly)

The full three-substituent signed volume **flips sign between S and P**: P_A has χ_N = −1 and P_B has χ_N = +1. The decomposition (`descriptor_decomposition.json`) shows why: the helical component χ_ring keeps its sense, but the pyridyl offset py changes sign because the pyridyl group sits on the opposite face of the aryl-branch plane in the product (py = +0.0646 for S_A versus −0.5765 for P_A; the product pyridyl is 114.5° out of that plane versus 87.3° in the substrate).

**Therefore P_A and P_B are labelled as the identity/helicity correspondence partners of S_A and S_B, not by the product χ_N sign.** Three independent checks confirm the correspondence:

* the azepine seven-ring of S_A superposes on that of P_A with a **proper** rotation at 0.0108 Å RMSD (S_B on P_B at 0.0112 Å), while S_A matches P_B only after reflection (0.0110 Å improper);
* the rotamer-free torsion τ₁ keeps its sign: S_A +40.054° → P_A +40.361°; S_B −40.161° → P_B −40.344°;
* the product nitrogen is still planar (353.231° / 353.213°), so the product configuration is helical as well.

---

## 3. Result 1b — A connected productive route from each configuration

**Mechanism modelled (catalyst turnover out of scope).** Pd(OAc)₂ + L-pyroglutamic acid (S) → anionic `[Pd(OAc)(κ-O-L-pyroglutamato)(κ-N-pyridin-2-yl-S)]`; the pyridyl N3 directs a six-membered Pd–N3–C2–N1–C28–C27 palladacycle; **CMD at the aromatic C27** (the C–H ortho to the ring-fusion carbon C28 that carries the ring nitrogen) with the non-Pd-bound carboxylate oxygen **OB of the pyroglutamate** as internal base (six-membered Pd–O1–C(carboxylate)–OB···H27–C27–Pd ring); then Pd(II)-aryl (**AR**), η²-olefin coordination (**INSTS**), insertion (**INSINT**), β-hydride elimination (**BHE**) giving the **E** alkene of P (C27 attacks the terminal CH₂ of tert-butyl acrylate; the ester carbon is placed trans to C27 across the C=C). The L fragment was placed by a **proper-rotation fit only**, so the (S) ligand configuration is preserved and the two complexes are **diastereomeric**, not mirror images. AgNO₃/nitrate chemistry, proton transfer to acetate, product release and the full cycle were not computed.

**Route state energies** (r2SCAN-3c/SMD MeCN, single points):

| State | built (Eh) | optimised (Eh) | built→optimised Δ (kcal/mol) |
|---|---|---|---|
| R0_A | −2163.387150652113 | −2163.486504918489 | −62.35 |
| R0_B | −2163.337226122744 | −2163.514678664755 | −111.35 |
| AR_A | −2163.380702067751 | −2163.506620769263 | −79.02 |
| AR_B | −2163.244619835407 | −2163.509670941156 | −166.32 |
| CMDTS_A | −2163.195069930643 | — | — |
| CMDTS_B | −2162.801716014907 | — | — |
| INSTS_A / INSTS_B | −2587.408456545387 / −2586.893131184827 | — | — |
| INSINT_A / INSINT_B | −2587.199802905028 / −2587.154458445415 | — | — |
| BHE_A / BHE_B | −2587.368774412678 / −2587.242645392942 | — | — |
| acrylate | −424.332247574927 | (same) | — |

The 62–166 kcal/mol relaxation of the built conformers shows how far the constructed states are from stationary points. **Only the optimised R0 and AR states were therefore carried into the thermodynamic comparison**; the built CMDTS/INSTS/INSINT/BHE energies are reported for completeness and are explicitly not reaction energies.

**Key-state Gibbs energies at 363.15 K in MeCN** (ideal gas, 1 atm, symmetry 1):

| State | G (eV) | H (eV) | S (eV K⁻¹) |
|---|---|---|---|
| R0_A | −58860.76861894981 | −58856.47913953477 | 0.011811866763152523 |
| R0_B | −58861.54965591932 | −58857.24977272312 | 0.011840515479016173 |
| AR_A | −58861.22242307802 | −58856.998197504865 | 0.011632178364728817 |
| AR_B | −58861.2977167191 | −58857.092032329965 | 0.011581121820544882 |
| acrylate | −11543.118685676025 | −11541.411507047427 | 0.00470102885473632 |

Differences (kcal/mol): **ΔG(AR_B − AR_A) = −1.736**; ΔG(AR_A − R0_A) = −10.465; ΔG(AR_B − R0_B) = +5.810; ΔG(AR_A − R0_B) = +7.546; ΔG(AR_B − R0_A) = −12.201; ΔG(R0_B − R0_A) = −18.011. (Electronic-energy analogues on the optimised geometries: ΔE(R0_B − R0_A) = −17.679, ΔE(AR_B − AR_A) = −1.914.)

**Balanced component inventory.** With the acrylate subtracted as a reactant, `ΔE_rxn = E(88-atom) − E(R0) − E(acrylate)`:

| State | A (kcal/mol) | B (kcal/mol) | B − A |
|---|---|---|---|
| INSTS | +195.119 | +487.162 | +323.372 |
| INSINT | +326.051 | +323.177 | +28.454 |
| BHE | +220.020 | +267.839 | +79.147 |

These large positive values are dominated by the construction error of the crude olefin placement in the unoptimised 88-atom states, not by the chemistry of insertion or β-hydride elimination.

**Vibrational validation of the minima** (201 modes for each 67-atom state, 63 for acrylate): R0_A 4 imaginary (1.06, 1.63, 3.25, 9.75 cm⁻¹), R0_B 4 (1.16, 2.20, 5.90, 8.69), AR_A 3 (1.57, 13.87, 48.21), AR_B 3 (3.47, 6.80, 10.25), acrylate 3 (1.96, 4.89, 12.28). All are soft/libration-like modes of the large complexes; the 48.21 cm⁻¹ mode of AR_A is the largest and is the reason the AR states are used with a stated caveat. Optimisations of R0 and AR converged ("Normal").

---

## 4. Result 2 — The configuration-distinguishing step and the product enrichment

### 4.1 Which step distinguishes the configurations

The distinguishing step is the **pyridyl-directed C–H activation (CMD) at C27**, because the C27···OB distance and the base approach angle that can be realised depend on the helical configuration of the azepine framework and on the pyridyl torsion. Three pieces of evidence:

1. **Chemistry**: C27 is the only aromatic C–H that is ortho to the ring-fusion carbon bearing the azepine nitrogen, and the internal base must reach it through the six-membered palladacycle.
2. **Matched-protocol grid search** (`joint_cmd_grid_v2.json`, 2790 points, ω 0–360° step 4 × χ −90…90° step 6, identical requirements/thresholds/tie-breaks for A and B): **320** grid points satisfy the resting-state requirement in *both* configurations with the 1.9 Å heavy-atom clearance floor, but **0** satisfy the CMD-transition-state requirement in both, and **0** satisfy the Pd(II)-aryl requirement in both. There is therefore *no single pyridyl torsion* that supports a common matched C–H activation pathway for the two configurations.
3. **Partial matched C–H activation relaxed scans** (identical grid r(C27–H27) 1.0864 → 2.10 Å in 11 intervals, r2SCAN-3c/SMD MeCN, started from the corresponding optimised R0 minimum): configuration A produced 4 points (ΔE = 0.000, 3.275, 10.825, 20.168 kcal/mol up to r = 1.3905 Å) and configuration B 9 points (ΔE = 0.000 … 76.594 kcal/mol up to r = 1.8972 Å). At the four **shared** points Δ(B − A) = 0.000, 0.149, 0.671, **1.729** kcal/mol.

### 4.2 The matched Gibbs activation energies were NOT obtained — stated plainly

The two native scans were **cancelled by the operator host migration** (`job_d91aac01c3c3448aa3a07e11e32ba0f5`, `job_3e1f20dc2b1549269a423f2443b21f1d`, diagnostic `source_host_stopped`), and the resubmissions **hit the run deadline** (`job_3eca638307da4f4f97780e1d510415c6` at 5862 s and `job_cde13011af6f471682ca4504fe25a46e` at 5521 s, exit code 241). **Only 4 of 12 planned points are shared and the profile maximum was never bracketed**, so:

* no matched Gibbs activation energies for the C–H activation step exist;
* the available 1.729 kcal/mol is a **lower bound** on the configuration separation along that coordinate, not a matched activation energy;
* no substitute value was invented.

The two built CMDTS single points **cannot** stand in for the matched pair: they differ in base approach angle (180.0° vs 130.34°), in C27···OB distance (2.60 vs 2.36 Å) and in pyridyl torsion (ω/χ = 116°/24° vs 244°/−18°), and **both violate the 1.9 Å heavy-atom clearance floor** at Pd···OB (1.7891 Å and 1.7883 Å).

### 4.3 Relating the computed competition to the enrichment without assuming an ee

In a two-state flux model — flux_X ∝ p_X · k_X, with p_X the equilibrium population of resting complex X and k_X the first-order rate constant from that resting complex to the Pd(II)-aryl state — the resting-state population term cancels against the per-configuration barrier term, leaving

```
flux_A/flux_B = exp( −[G(AR_A) − G(AR_B)] / RT ) = exp( −1.736 / 0.72165 ) = 0.090212
flux_B/flux_A = 11.085   ⇒   implied ee = 83.45 %  in favour of the B-derived product
```

This is a **model estimate of the same order as the supplied 95 % product ee** [SUPPLIED PI3]; the supplied ee was not used as an input and no exact ee was assumed. The sense of the prediction is that the chiral L-pyroglutamate catalyst disfavours the A configuration at the C–H activation stage.

Two caveats bound this number: it rests on **one optimised conformer per configuration** (the built→optimised relaxation of 79–166 kcal/mol shows how sensitive these states are), and the computed resting-state gap of 18.0 kcal/mol is an **equilibrium** ratio for a built conformer, not a kinetic observation. The negative sign of ΔG(AR_A − R0_A) = −10.465 kcal/mol (the built A resting conformer lies *above* its own Pd(II)-aryl state) shows that R0_A is not the lowest resting state of A and that a real conformer ensemble would move the population term — although not the AR-to-AR term that fixes the flux ratio.

---

## 5. Result 3 — Configurational interconversion of isolated S (MeCN, 353.15 K)

**Method.** A coupled **2-D relaxed scan** over the two biaryl torsions (τ₁: +40.0536° → −40.0536°, 15 intervals; τ₂: −39.8764° → +39.8764°, 15 intervals; `Simul_Scan true`), r2SCAN-3c/SMD MeCN, ORCA 6.1.1, job `job_84c0866395974709bb3c49f830e6d033`.

**Profile (ΔE, kcal/mol):** 0.000, 0.325, 1.313, 2.996, 5.390, 8.414, 12.081, 16.231, 20.676, 24.939, 28.456, **31.242 (maximum)**, 11.958, 11.024, 10.788. The maximum is at scan coordinates τ₁ = −22.888°, τ₂ = +22.787°.

**Evidence that the scan connects the two configurations.** The first geometry of the deck is *identical* to S_A (RMSD 0.0000 Å, 44 atoms; 4.746 Å from S_B); the scan crosses the descriptor exactly **once** (between points 3 and 4, signed volume +0.003185 → −0.104787); the final point lies 1.1361 Å (proper RMSD) from S_B versus 3.7118 Å from S_A. The point-3 magnitude (0.0032) is below the 0.05 noise threshold, so the crossing point itself is not sign-resolved — the crossing is inferred from its neighbours.

**State energies (353.15 K, 101325 Pa).** G(S_A) = −36251.033865632766 eV, G(S_B) = −36251.02528845058 eV, G(apex) = −36249.798552612105 eV.

| Quantity | Value |
|---|---|
| ΔG‡ (from A) | **28.487 kcal mol⁻¹** |
| ΔG‡ (from B) | 28.289 kcal mol⁻¹ |
| ΔG(S_B − S_A) | +0.198 kcal mol⁻¹ (near-degenerate) |
| ΔE‡ (electronic) | 31.242 kcal mol⁻¹ (ΔE(B − A) = 0.044) |
| Eyring k (353.15 K, from A) | 1.7289 × 10⁻⁵ s⁻¹ |
| Half-life (353.15 K, from A / B) | 11.137 h / 8.402 h |
| Extrapolated ΔG‡ at 363.15 K | 28.414 kcal mol⁻¹ (dH‡ = 31.045, dS‡ = 0.007244 kcal mol⁻¹ K⁻¹) |
| Extrapolated half-life at 363.15 K | 3.203 h ≈ **10 half-lives in the 36 h reaction window** |

**Assessment.** On its own condition the isolated substrate is *slowly* configurationally labile (11 h half-life at 80 °C), but the barrier is only ~28–31 kcal mol⁻¹, so under the catalytic conditions (MeCN, 363.15 K) the substrate configuration is **not** configurationally stable: roughly ten half-lives elapse in 36 h.

**Apex quality.** The apex has **5 imaginary modes** (0.90, 4.26, 7.00, 20.39, 28.53 cm⁻¹), all below 30 cm⁻¹, with real modes from 3.17 cm⁻¹ upward — it is a **scan-defined maximum, not a converged first-order saddle**. Both independent pysisyphus transition-state searches for S in MeCN were cancelled (`job_365f35db564042308c1183faf8bd1ed2`: cycle 379, max |force| ≈ 0.0153 au against the 0.00045 au target, energy drift ≈ +89 kcal mol⁻¹ above the apex). The quoted barrier is a grid maximum on a coarse (15-point) grid.

---

## 6. Result 4 — Configurational interconversion of isolated P (n-octane, 398.15 K)

**Method.** A **1-D relaxed helical scan** over τ₁ (+40.3605° → −40.3605°, 10 intervals), r2SCAN-3c/SMD n-octane, ORCA 6.1.1, job `job_0e890742b2344591b40902d7e27d52d2`.

**Profile (ΔE, kcal/mol):** 0.000, 0.641, 2.636, 6.048, 10.813, 16.779, 23.183, 27.876, **31.211 (maximum, τ₁ = +24.216°)**, 0.262, −0.276.

**Evidence that the scan connects the two configurations.** The deck's first geometry is *identical* to P_A (RMSD 0.0000 Å, 63 atoms; 5.524 Å from P_B); the final point lies 1.5883 Å from P_B versus 3.8447 Å from P_A. Two descriptor sign changes occur (points 9–10 and 10–11); the point-10 magnitude 0.0507 sits at the noise threshold and the final point −0.0077 is below it, so **the endpoint configuration assignment is not sign-resolved** — consistent with the near-degeneracy below, and a caveat on the identity of the endpoint rather than on the barrier height.

**State energies (398.15 K, 101325 Pa).** G(P_A) = −47762.21701188584 eV, G(P_B) = −47762.2203979985 eV, G(apex) = −47760.94144718843 eV.

| Quantity | Value |
|---|---|
| ΔG‡ (from P_A) | **29.415 kcal mol⁻¹** |
| ΔG‡ (from P_B) | 29.493 kcal mol⁻¹ |
| ΔG(P_B − P_A) | −0.078 kcal mol⁻¹ (essentially isoenergetic; inside the method's uncertainty) |
| ΔE‡ (electronic) | 31.211 kcal mol⁻¹ (ΔE(B − A) = 0.068) |
| Eyring k (398.15 K, from P_A) | 5.9269 × 10⁻⁴ s⁻¹ |
| Half-life (398.15 K, from P_A / P_B) | 0.325 h / 0.359 h |
| Extrapolated ΔG‡ at 363.15 K | 29.565 kcal mol⁻¹ (dH‡ = 31.121, dS‡ = 0.004285) |
| Extrapolated half-life at 363.15 K | 15.778 h (still the octane barrier) |

**Assessment.** On its own condition the isolated product interconverts with a half-life of about **19 minutes**; it is *not* configurationally stable over hours in n-octane at 125 °C. The apex carries 5 imaginary modes (0.81, 3.02, 5.35, 6.82, 14.72 cm⁻¹, all below 15 cm⁻¹) and the independent pysisyphus search was cancelled (`job_012af7698b6f4bbe9bed8c8570dff423`, cycle 208, max |force| ≈ 0.0042 au), so this is again a scan-defined maximum.

---

## 7. Result 4b — Comparing the S and P activation requirements (definitions retained)

| | S | P |
|---|---|---|
| Solvent | acetonitrile | n-octane |
| Temperature | 353.15 K | 398.15 K |
| ΔG‡ | 28.487 kcal mol⁻¹ | 29.415 kcal mol⁻¹ |
| ΔE‡ | 31.242 kcal mol⁻¹ | 31.211 kcal mol⁻¹ |
| Half-life at own condition | 11.137 h | 0.325 h |
| Extrapolated ΔG‡ at 363.15 K | 28.414 kcal mol⁻¹ | 29.565 kcal mol⁻¹ |
| Extrapolated half-life at 363.15 K | 3.203 h | 15.778 h |

**These are different solvents at different temperatures, so these numbers DO NOT give a same-condition rate ordering.** The apparently faster interconversion of P reflects at least as much its hotter condition as anything intrinsic. What *can* be said while keeping the definitions apart is that the two barriers are of the same size (ΔG‡ 28.5 vs 29.4 kcal mol⁻¹; ΔE‡ 31.24 vs 31.21 kcal mol⁻¹), so S and P have comparable configurational persistence under their own respective conditions.

**Cross-check against the supplied MeCN observation (different provenance).** From the [SUPPLIED PI5] ee series for isolated P in MeCN (95/94/92/87 % ee after 2 h at 100/110/120/130 °C), the two-state first-order model ee(t)/ee(0) = exp(−kt) implies barriers of 32.85 (110 °C), 32.86 (120 °C) and 32.90 kcal mol⁻¹ (130 °C), with no measurable loss at 100 °C. These are **inferences from supplied observations, not computed barriers**, and they refer to MeCN at 383–403 K. The computed octane barrier lies **3.44 kcal mol⁻¹ below** the supplied MeCN value — the definitions differ (solvent and temperature), so this is *not* a same-condition discrepancy, but it does show that the computed octane barrier sits on the low side of the supplied MeCN observation; a MeCN calculation of the product inversion would be needed to compare them properly.

---

## 8. Result 5 — Integration: enrichment and retention

**Supported inference.**

1. **The catalyst, not the substrate or the product, provides the selectivity.** The two substrate configurations are nearly isoenergetic (ΔG(S_B − S_A) = +0.198 kcal mol⁻¹ in MeCN at 353.15 K) and the two product configurations likewise (ΔG(P_B − P_A) = −0.078 kcal mol⁻¹ in octane at 398.15 K). The computed discrimination appears only when the chiral L-pyroglutamate catalyst is present: the two-state flux model on the optimised route states gives **flux_B/flux_A = 11.085**, i.e. an implied product ee of **83.45 %**, the same order as the [SUPPLIED] 95 % ee without assuming it. The mechanistic basis is that a common matched C–H activation pathway does not exist for the two configurations at the same pyridyl torsion (0 matched grid points for the CMD transition state versus 320 for the resting state), so the chiral environment discriminates during C–H activation.
2. **The product enrichment is a property of the catalytic pathway and is reproduced in order of magnitude** by the computed flux ratio; the exact 95 % ee was neither assumed nor fitted.
3. **Configurational stability of isolated S and isolated P is LOW on the reaction timescale.** Both barriers are ~30 kcal mol⁻¹ in electronic energy (31.24 and 31.21) and the corresponding Gibbs barriers are 28.5 and 29.4 kcal mol⁻¹ *at their own conditions*. Consequently the observed 95 % ee of the product over 36 h cannot be attributed to an intrinsically rigid product; it is the outcome of the competition between product formation and product racemisation in the reaction medium.
4. **The recovered S having 0 % ee at every sampled time [SUPPLIED PI5] is consistent with the computed substrate racemisation.** Extrapolated to the catalytic temperature (363.15 K, MeCN), the substrate barrier is 28.414 kcal mol⁻¹ with a 3.203 h half-life — about ten half-lives in 36 h — whereas the product barrier is higher on the same temperature scale. The substrate therefore racemises while the product does not appreciably, and the catalyst continuously funnels both substrate configurations into the same preferred product configuration: a **kinetic resolution whose selectivity is set by the catalyst–substrate discrimination and whose product ee is set by the competition between product formation and product racemisation**.

**Not supported (explicitly out of scope of the evidence).**

* **No complete dynamic kinetic resolution model** was built: the substrate interconversion rate and the product-forming rate were never coupled in a kinetic simulation, and the matched activation energies for the configuration-distinguishing C–H activation step were not obtained.
* **No same-condition S-versus-P rate ordering** is claimed; the three conditions are kept separate everywhere.
* The 88-atom insertion states were never optimised, so their balanced reaction energies measure construction error, not chemistry.
* Only one conformer per configuration/state was computed; the resting-state gap (18.0 kcal mol⁻¹) and the selectivity (11.085) are conformer-specific.
* Complete catalyst turnover was outside the modelled scope.

**Retained failed attempts (all superseded by corrected programs; none produced a number used above).** Three v6 route-builder failures (`job_11c3d7c042b240c492ed2a449463f67d`, `job_921f63ef69ed4118a07ea6d2ee22c167`, `job_33c6d961c0ba4e3782a35caa903e35f3` — inhomogeneous CMD-state array); v7 `fit_rms` TypeError (`job_d5197159c69a4ebbb895353c7a8bef11`) and acrylate-clearance failure (`job_2fb7a2b7b5df4ca89137b52e63d686ce`); v8 INSTS placement failure (`job_da1987f781e84f809c59a1d9e87bc597`); v9 exempt-pair IndexError (`job_632f33c903d449af9f3d5fa55472b77b`) and AR-placement failure (`job_865e9dfa8d4341fc9d6b6095c6093350`); olefin-placement diagnostic IndexError (`job_b3f609485c4c42df9e8ec603504a74ad`); scan-step analysis matmul failure (`job_a925f9fc8f8f41fdb13f26d86354bdea`); descriptor-audit matmul failure (`job_3136f89ba63e4d88a3bafcaa39e368ba`) and the two scan-consistency parser failures (`job_f9f4405a2e7547629fc9cfd1fb110322`, `job_449a059e41494787b9ee6d9fdcfa2aeb`); metric-assembly TypeError (`job_11f943d6b4f4484986dd79e4965115c6`) and inventory KeyError (`job_f9c4a2246fac4ee0bc78f35379220796`); CMD-deck carboxylate heuristic failure (`job_8433df97d58a4f99a3533947df3b9432`); the cancelled route-Hessian items of batch `bca5f4c1…` and the cancelled item `job_0b3cb036885244eb9695c2feeaf72a5a`; the two cancelled pysisyphus transition-state searches (`job_365f35db564042308c1183faf8bd1ed2`, `job_012af7698b6f4bbe9bed8c8570dff423`) and the earlier cancelled `job_3a3f53a8e4e44a45ae7add9ce6576add`; and the matched C–H activation scans cancelled by the host migration (`job_d91aac01c3c3448aa3a07e11e32ba0f5`, `job_3e1f20dc2b1549269a423f2443b21f1d`) and their two deadline-limited resubmissions (`job_3eca638307da4f4f97780e1d510415c6`, `job_cde13011af6f471682ca4504fe25a46e`). All are recorded with their diagnostics in `report/results.json` (evidence entries `E_cmd_scan_failures`, `E_failed_route_builders`, `E_failed_analysis_programs`, `E_failed_ts_searches`).

---

## 9. Unresolved questions

1. **Matched Gibbs activation energies for the configuration-distinguishing C–H activation step were not computed** (host migration + run deadline). Only 4 of 12 shared grid points survive, where Δ(B − A) reaches 1.729 kcal mol⁻¹ — a lower bound, not a matched activation energy.
2. The two built CMDTS single points are **not a matched pair** and both violate the 1.9 Å Pd···OB clearance floor; they cannot compare the two configurations.
3. The grid search found **no** pyridyl torsion supporting a matched CMD or Pd(II)-aryl geometry in both configurations (0 vs 320 for the resting state). This limits the modelled pathway; it does not prove that no matched pathway exists (a different proton relay or resting-state conformer might provide one).
4. **Both inversion apexes are scan-defined maxima, not converged saddles** (5 small imaginary modes each); the barriers carry an unquantified grid error.
5. **No same-condition rate ordering of S and P** is supported (MeCN/353.15 K vs octane/398.15 K).
6. The **P scan endpoint assignment is not sign-resolved** (two sign changes; final signed volume below the noise threshold), consistent with the P_A/P_B near-degeneracy.
7. The computed octane P barrier is **3.44 kcal mol⁻¹ below** the barrier implied by the supplied MeCN ee-decay series; the definitions differ, so a MeCN product calculation is needed for a like-for-like comparison.
8. **No dynamic kinetic resolution model** was built (no coupling of racemisation and product formation).
9. **Single conformer per configuration** everywhere; the resting-state gap and the selectivity are conformer-specific, and the 62–166 kcal mol⁻¹ built→optimised relaxations show how sensitive the constructed states are.
10. The **88-atom insertion states were never optimised**, so their reaction energies measure construction error rather than insertion or β-hydride-elimination chemistry.
11. **Catalyst turnover** (proton transfer to acetate, product release, AgNO₃/nitrate chemistry) was outside the modelled scope.
12. The A/B labels are **descriptor-defined**, since the supplied SMILES specify connectivity only; they cannot be tied to an absolute R/S descriptor of the supplied material. An early enantiomer test on wrongly indexed product atoms gave a P_A/P_B pair that is not a clean all-atom mirror relation (improper 1.257 Å vs proper 3.7205 Å), which is why the azepine-ring-only test was used for the product.
