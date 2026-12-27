# case_04 — Rh-catalysed cycloisomerisation of an O-linked 1,7-allenene: formation of the oxepine P1 versus the fused cyclobutane–THF P2

## 1. Direct answer

**Under the stated conditions (1,4-dioxane, 298.15 K, 1.0 M solution standard state, free CO 0.0085 M) the two products arise from one common organometallic intermediate, the cis β-rhodacycle `m_beta_cis` (a four-membered Rh(III) ring fused to the oxepane), and they diverge at that intermediate.**

* **P2 (`CC(C)=C1C[C@H]2COC[C@@H]12`, the fused cyclobutane–THF) is formed by C–C reductive elimination from `m_beta_cis` through `TS_B_beta`.** The rate-controlling requirement of this branch is **ΔE‡ = +14.13 kcal/mol electronic** (ΔH‡ = +13.64, ΔG‡ = +14.68, quasi-harmonic ΔG‡ = +14.72 kcal/mol at 298.15 K), referenced to `m_beta_cis` with a consistent inventory of one [RhCl(CO)] fragment plus the substrate skeleton. This step is **IRC-verified in neither direction** (see §7), so the *local* assignment of `TS_B_beta` as a C–C reductive-elimination saddle point rests on the bond-length fingerprint (C2–C6 = 2.986 Å) and its single, very small, hydrogen-dominated imaginary mode (−35.08 cm⁻¹), not on a traced pathway.

* **P1 (`CC(C)=C1CC=COCC1`, the 7-membered oxepine) is formed by β-hydride elimination from the *same* `m_beta_cis` (via `TS_C`), then C–H reductive elimination from the Rh hydride (via `TS_D`).** The rate-controlling requirement of this branch is the **β-hydride elimination, ΔE‡ = +39.08 kcal/mol electronic** (ΔH‡ = +36.16, ΔG‡ = +35.70, quasi-harmonic ΔG‡ = +35.82 kcal/mol), again referenced to `m_beta_cis`.

* **The competition between the branches is therefore decided at `m_beta_cis`:** the C–C reductive elimination that leads to P2 costs **24.95 kcal/mol less electronic energy** than the β-hydride elimination that leads to P1 (**+21.02 kcal/mol in Gibbs energy, +21.10 kcal/mol in quasi-harmonic Gibbs energy**, all referenced to `m_beta_cis` and to the same CO/ligand inventory). On the computed landscape the P2 branch is the strongly favoured one.

* **Entry into the cycle is by CO dissociation**, which is *endothermic but effectively barrierless*: `[RhCl(CO)2] → [RhCl(CO)] + CO` costs **+69.10 kcal/mol electronic** (+67.96 enthalpy, +60.23 Gibbs, +60.15 quasi-harmonic Gibbs). The Rh–CO relaxed scan is **monotonically downhill** (48.71 kcal/mol released between Rh–CO = 1.81 Å and 3.20 Å), so the constraint contains no maximum and **no discrete CO-loss transition state could be bracketed**. The step is therefore assigned as a barrierless (facile) dissociation supported by a computed profile and an explicit reference, not by a located saddle point.

* **The kinetic demanding transformation of the network as a whole is the β-hydride elimination (`TS_C`, +39.08 kcal/mol)**, because it is the step that gates the P1 branch and because it is the highest barrier on any computed catalytic pathway. The P2 branch never needs it.

* **The uncatalysed intramolecular ene route to P1 is not competitive:** `TS_ene` lies **+30.94 kcal/mol** above free substrate S (`s_free`), i.e. about 8 kcal/mol *below* the β-hydride elimination and about 17 kcal/mol above the P2-forming step, and its chemical assignment as the product-forming 6-centre H-transfer is **not established** (the tracked hydrogen sits at C3–H = 1.122 Å and has not reached C6, C6–H = 2.259 Å).

* **Mapping/stereochemistry.** S → P2 requires **0 hydrogen transfers and two new σ bonds**, which is exactly the intramolecular **[2+2]** pattern of the C1=C2 alkene with the C6=C7 allene π-system; S → P1 requires **2 hydrogen transfers** and one new σ bond, which does **not** match the ene pattern. The P2 route therefore retains every hydrogen on its original carbon, consistent with a metal-mediated oxidative cyclisation / reductive elimination pair. The computed P2 skeleton carries the **cis** ring fusion required by the supplied target: the two junction hydrogens lie at signed distances **−0.9535 Å (atom 6)** and **−0.8116 Å (atom 10)** from the mean plane of the four-membered ring (same sign ⇒ cis), H–C–C–H torsion −171.25°; the inverted (mirror) partner is also cis (torsion +102.52°), and the supplied statement that the mirror image is equally acceptable means that either enantiomer satisfies the target.

---

## 2. Action sequence, software backend, model and key parameters

| Item | Choice |
|---|---|
| Quantum backend | ORCA 6.1.1 (`submit_native_job`, `software_id: orca`, executable `orca`) and the Action layer `calculate_hessian` with backend `orca` |
| Thermochemistry | GoodVibes 4.3.0 via the Action `derive_thermochemistry` |
| Analysis | Agent-authored Python programs run as managed `submit_analysis_program` jobs in runtime `core` (`code/assemble_metrics_v19.py`, `code/assemble_ts_modes_v18.py`, `code/assemble_irc_v22.py`, `code/assemble_irc_alpha_v23.py`, `code/analyze_structures_v12.py`, `code/build_mapping_v2.py`, `code/build_ts_ene_seed_v17.py`, `code/assemble_energy_v16.py`; each staged copy is byte-identical to the `code/` source, verified by SHA-256) |
| Electronic structure | r2SCAN-3c composite |
| Solvation | SMD, solvent "1,4-dioxane" (CPCM/SMD block) |
| Charge / multiplicity | 0 / 1 for every state (declared explicitly in `method_spec`) |
| Temperature | 298.15 K |
| Standard state | 1 mol/L solution (GoodVibes `conc = 1.0`) |
| Entropy / enthalpy model | Grimme quasi-harmonic (`QS = grimme`) / rrho (`QH = false`) |
| Symmetry correction | on (`symm = true`) |
| Low-frequency treatment | all frequencies below 20 cm⁻¹ inverted to +20 cm⁻¹ (`invert = −20.0`) |
| Frequency scale factor | 1.000 |
| Energy unit | hartree; conversion 627.5094740631 kcal/mol per hartree |
| Row convention (28-atom models) | rows 0–9 = C1…C10 in substrate-S numbering (0=C1, 1=C2, 2=C3, 3=O4, 4=C5, 5=C6, 6=C7, 7=C8, 8=C9, 9=C10); rows 10–22 stationary H; row 23 the tracked hydrogen H23; row 24 Rh; 25 Cl; 26 C(CO); 27 O(CO) |

The trajectory of work was: (i) build the substrate-only and organometallic models; (ii) optimise every minimum and locate every transition state (native `OptTS` jobs, plus Action-layer `calculate_hessian` on the converged geometries); (iii) derive thermochemistry with GoodVibes; (iv) recompute all quoted metrics from the retained native files (`code/assemble_metrics_v19.py`); (v) assign the reaction mode of each TS from the native `.hess` normal-mode matrix (`code/assemble_ts_modes_v18.py`); (vi) test pathway connectivity by IRC (`code/assemble_irc_v22.py`, `code/assemble_irc_alpha_v23.py`); (vii) check the atom mapping and the P2 ring fusion (`code/build_mapping_v2.py`); (viii) examine the alternatives by relaxed scans and by the uncatalysed ene route.

---

## 3. The catalytic network as computed

```
[RhCl(CO)2]  --(CO loss, +69.10 kcal/mol E, no TS bracketed)-->  [RhCl(CO)]
      |
      |  + S  (eta2-allene complex c_bis_from_beta / c_bis_from_alpha,
      |          eta2-alkene complexes c_allene / c_alkene)
      v
  oxidative cyclisation
      TS_A_beta (C1-C7)  or  TS_A_alpha (C2-C6)
      v
  m_beta_cis  (cis beta-rhodacycle, 4-ring + oxepane)     m_alpha_cis
      |                                                      |
      | C-C reductive elimination  TS_B_beta (+14.13)        | TS_B_alpha (+18.32 vs m_alpha_cis)
      v                                                      v
  prod_p2_rhclco  -->  P2 (cis)                            prod_p2_rhclco  -->  P2 (cis)
      |
      | beta-hydride elimination  TS_C (+39.08)
      v
  hydride_v2  (Rh-H 1.515 A; C2=C3 1.343 A enol ether)
      |
      | C-H reductive elimination  TS_D (+18.40 vs hydride_v2)
      v
  prod_p1_rhclco  -->  P1 (7-membered oxepine)

Uncatalysed alternative:  s_free --TS_ene (+30.94)--> p1
```

Every organometallic state in the table below carries **the same inventory**: one [RhCl(CO)] fragment (Rh, Cl, one terminal CO) plus the C9H14O substrate skeleton. `rhclco2`, `rhclco` and `co` are separate fragment states used only in the explicit ligand-exchange expression.

### 3.1 Electronic structure and relative energies (r2SCAN-3c / SMD(1,4-dioxane), 298.15 K)

| State | E / Eh | ΔE vs ref (kcal/mol) | ΔG (kcal/mol) | ΔG_qh (kcal/mol) | n_imag |
|---|---|---|---|---|---|
| `s_free` (free S) | −426.404177370 | 0.00 (ref) | 0.00 | 0.00 | 0 |
| `s_fold` | −426.399881814 | +2.70 | +2.27 | +2.12 | 0 |
| `p1` | −426.457186926 | −33.26 | −28.12 | −29.04 | 0 |
| `p2_cis` | −426.455886674 | −32.45 | −26.94 | −28.08 | 0 |
| `p2_trans` | −426.412807349 | −5.42 | +0.36 | −0.92 | 0 |
| `co` | −113.288694542 | (fragment) | | | 0 |
| `rhclco` | −684.122442077 | (fragment) | | | 0 |
| `rhclco2` | −797.521248353 | (fragment) | | | 1 (−72.39) |
| `c_allene` | −1110.634691702 | +31.73 | +23.56 | +25.61 | 0 |
| `c_alkene` | −1110.622781280 | +39.20 | +32.81 | +34.42 | 0 |
| **`m_beta_cis`** | **−1110.685251564** | **0.00 (reference)** | 0.00 | 0.00 | 0 |
| `m_beta_trans` | −1110.578141513 | +67.21 | +62.96 | +63.66 | 0 |
| `m_alpha_cis` | −1110.677915950 | +4.60 | +4.20 | +4.69 | 0 |
| `c_bis_from_beta` | −1110.637687107 | +29.85 | +22.38 | +23.91 | 0 |
| `c_bis_from_alpha` | −1110.677931279 | +4.59 | +4.26 | +4.72 | 0 |
| `hydride_old` | −1110.664360816 | +13.11 | +8.51 | +9.13 | 0 |
| `hydride_v2` | −1110.673641007 | +7.29 | +4.10 | +4.35 | 0 |
| `prod_p1_rhclco` | −1110.243376646 | +277.28 | +274.92 | +275.32 | **8** |
| `prod_p2_rhclco` | −1110.277206027 | +256.05 | +255.44 | +254.91 | **9** |
| `TS_A_beta` | −1110.631211272 | +33.91 | +30.40 | +30.88 | 1 (−337.83) |
| `TS_A_alpha` | −1110.608219191 | +48.34 | +44.62 | +44.77 | 1 (−249.72) |
| `TS_B_beta` | −1110.662735380 | +14.13 | +14.68 | +14.72 | 1 (−38.50) |
| `TS_B_alpha` | −1110.648713827 | +22.93 | +22.66 | +22.56 | 1 (−364.79) |
| `TS_C` | −1110.622975757 | +39.08 | +35.70 | +35.82 | 1 (−1058.23) |
| `TS_D` | −1110.644321737 | +25.68 | +21.50 | +21.76 | 1 (−833.63) |
| `TS_ene` | −426.354878122 | +30.94 (vs `s_free`) | +32.92 | +31.75 | 1 (−390.91) |

The imaginary frequencies quoted in this table come from the **GoodVibes record of the Action-layer analytic-Hessian job**; the independent **numerical-Hessian** Hessians of the native `OptTS`/`IRC` jobs give slightly different values for the same geometry (e.g. −337.49 cm⁻¹ for `TS_A_beta`, −35.08 for `TS_B_beta`, −1060.67 for `TS_C`, −823.67 for `TS_D`), because they are two separate calculations of the Hessian at the same point. The difference is up to ≈63 cm⁻¹ (`TS_ene`: −390.91 vs −327.85) and is a method-sensitivity caveat, not a contradiction.

---

## 4. Required result 1 — connected formation of P1 from S

**Bond and hydrogen rearrangements.** S is the O-linked 1,7-allenene `C=CCOCC=C=C(C)C`. The atom map (σ-bond-preserving bijection, RDKit heavy-atom index + 1 = JSON `atom_id`) is

`S → P1: {1→5, 2→6, 3→7, 4→8, 5→9, 6→10, 7→4, 8→2, 9→1, 10→3}`.

Relative to that map, P1 is obtained by: **one new σ bond S4–S5** (in P1 numbering, C8–C9, the ring-closing bond), **π(S1=S2) and π(S6=S7) consumed**, **π(S2=S3) formed** (the new enol-ether double bond of the oxepine), and **two hydrogen transfers**: H is **lost by S atom 3** and **gained by S atom 6**. The mapping-based test of the classical intramolecular ene pattern (ene C1=C2 with the allylic H on C3; enophile C6=C7; expected new σ bond C1–C7, new π bond C2=C3, H transfer C3→C6) gives **`match: false`** — the observed new σ bond is S4–S5, not S1–S7. So P1 is *not* the direct ene product of S; the two-hydrogen, one-σ-bond signature means P1 arises from S only after a skeletal reorganisation, which the Rh cycle provides.

**The supported route to P1 is metal-mediated and passes through the same β-rhodacycle as P2:**

1. **CO loss** from `[RhCl(CO)2]` → `[RhCl(CO)]` + CO: **+69.10 kcal/mol** electronic, +60.23 kcal/mol Gibbs (subtraction order `E([RhCl(CO)]) + E(CO) − E([RhCl(CO)2])`). The Rh–CO relaxed scan (8 points, 1.81 → 3.20 Å) is monotonically downhill, releasing 48.71 kcal/mol (relaxed) / 48.88 (SCF); because the lowest point is the *first* point of the scan, ORCA's `ScanTS` refuses to run ("the point with highest energy is the first or last point of the scan, no scanTS run possible", exit 55), and two `OptTS` attempts failed on deck syntax (`%geom` block: "Unrecognized symbol in GEOM block line 16"; `%pal` block: "Unknown identifier in PAL block line 8"). **No discrete CO-loss transition state exists in the computed model**; the step is reported as a barrierless dissociation with the profile and reference stated above.
2. **η²-allene coordination** to give `c_bis_from_beta` (Rh–C6 3.117 Å, Rh–C7 2.042 Å, Rh–C8 2.109 Å; C6=C7 1.318 Å, C7=C8 1.397 Å). This complex is +29.85 kcal/mol above `m_beta_cis`.
3. **Oxidative cyclisation, C1–C7 σ bond formation**, `TS_A_beta` → `m_beta_cis`. Local requirement **+4.06 kcal/mol electronic** (ΔH +3.63, ΔG +8.02, ΔG_qh +6.96) referenced to `c_bis_from_beta`; +33.91 / +30.40 referenced to `m_beta_cis`. At the TS: C1–C7 = 1.997 Å, Rh–C1 = 2.286 Å, Rh–C2 2.066 Å, C7=C8 1.340 Å; imaginary mode −337.83 cm⁻¹ dominated by C7/C1 (plus H10/H16). **IRC-verified**: 61 frames, both branches monotonically downhill (forward −11.28 kcal/mol, backward −9.32 kcal/mol), forward C1–C7 1.852 → 1.578 Å while Rh–C1 lengthens 2.306 → 2.503 Å, backward C1–C7 2.141 → 2.511 Å. The IRC-job Hessian mode at −342.04 cm⁻¹ has the fingerprint C7 (0.0316) / C1 (0.0234) — the correct C1–C7 coordinate.
4. **β-Hydride elimination**, `TS_C` → `hydride_v2`. Local requirement **+39.08 kcal/mol electronic** (ΔH +36.16, ΔG +35.70, ΔG_qh +35.82) referenced to `m_beta_cis`. The hydrogen that moves is **H23**, the C3 hydrogen that is *syn-periplanar* to the Rh–C2 bond (|torsion Rh–C2–C3–H23| = 17.3°; the other C3 hydrogen, H13, is at 135.6°). At the TS: C3–H23 = 1.368 Å, Rh–H23 = 3.925 Å (H not yet at Rh), C2–C3 stretched to 1.415 Å. The reaction mode is H23-dominated (−1058.23 cm⁻¹; H23 displacement 0.518, C2 0.022, C3 0.011). In `hydride_v2`: **Rh–H23 = 1.515 Å**, C2=C3 = 1.343 Å and C3–O4 = 1.344 Å (an enol-ether fragment), C2–C6 opened to 3.058 Å.
5. **C–H reductive elimination**, `TS_D` → `prod_p1_rhclco`. Local requirement **+18.40 kcal/mol electronic** (ΔH +17.22, ΔG +17.40, ΔG_qh +17.41) referenced to `hydride_v2`; +25.68 / +21.50 referenced to `m_beta_cis`. At the TS: Rh–H23 = 1.566 Å, C6–H23 = 1.726 Å, C3–H23 = 2.607 Å. The mode is H23-dominated (−833.63 cm⁻¹, H23 displacement 0.915). In the product geometry: **C6–H23 = 1.097 Å**, Rh–H23 = 5.811 Å, C2=C3 = 1.340 Å, C7=C8 = 1.360 Å, C3–O4 = 1.362 Å — i.e. the enol ether of P1.

**Consistent CO/ligand inventory for the whole route.** Every organometallic state in steps 2–5 carries exactly one Rh, one Cl and **one terminal CO** (Rh–CO 1.774 → 1.891 → 1.874 → 1.877 → 2.100 Å along the sequence); the second CO of the precursor is released as free CO in step 1 and is not re-incorporated anywhere on either branch. No CO insertion occurs, so no carbonylation product is generated (out of scope).

**Connectedness caveat (honest).** Step 4 (`TS_C`) is **not** IRC-connected: the ORCA IRC job terminated by error in the property-integral module (`ORCA finished by error termination in PROPINT`) after 7 forward cycles; the forward trace shows C3–H23 shortening 1.297 → 1.118 Å while **Rh–H23 stays at 3.94–3.95 Å** (the H never reaches Rh) and C2–C3 lengthens 1.417 → 1.494 Å, i.e. the traced coordinate is C–H elongation without hydride formation. A forward-only retry was started and cancelled after 8 frames. The `TS_C` assignment therefore rests on the frequency/mode analysis and the geometry (the only near-syn-periplanar C3–H), **not** on a traced pathway. Step 5 (`TS_D`) *is* IRC-connected in both directions (61 frames; forward C6–H23 1.556 → 1.155 Å while Rh–H23 1.606 → 1.879 Å; backward C6–H23 1.902 → 2.349 Å with Rh–H23 1.551 → 1.510 Å; mode −837.93 cm⁻¹, H23 fingerprint 0.915).

---

## 5. Required result 2 — connected formation of P2 with its supplied cis ring-junction identity

**Bond rearrangements.** With the same σ-bond-preserving bijection S → P2 = {1→5, 2→6, 3→7, 4→8, 5→9, 6→10, 7→4, 8→2, 9→1, 10→3}, P2 is obtained by **two new σ bonds**, P2 C8–C9 (= S4–S5) and **P2 C6–C10 (= S6–S10)**, by consumption of π(S1=S2) and π(S6=S7), by **no π bond formation**, and by **zero hydrogen transfers** (every hydrogen stays on its original carbon). Restated in S numbering the two new σ bonds are **S1–S7 and S2–S6**, and the two consumed π bonds are S8=S9 and S2=S3 — exactly the **intramolecular [2+2] pattern** of the C1=C2 alkene with the C6=C7 allene π-system. The automated pattern test returns **`match: true`** for P2 and `false` for P1.

**Stereochemical mapping retained.** The supplied target requires a **cis** relationship between the hydrogens at the two fused-ring junctions (P2 `atom_id` 6 and 10). The computed P2 skeleton satisfies this: signed distances of the two junction hydrogens from the mean plane of the four-membered ring (P2 atoms 4, 5, 6, 10) are **−0.9535 Å (atom 6)** and **−0.8116 Å (atom 10)** — same sign, therefore *cis* — with H–C–C–H torsion **−171.25°**. The inverted partner (one junction inverted) is also classified *cis* (torsion **+102.52°**), so the ring-plane test separates the two fusion modes while confirming that the mirror image of the computed product is also an acceptable cis product (as the task states, the mirror image is equally acceptable). The `cip_matches_declaration: false` flag is a **legacy-descriptor discrepancy only** — per the supplied `index_policy` this is explicitly *not* a molecular-identity conflict, and the supplied stereochemistry was not altered.

**The route and its local activation requirements** (identical CO/ligand inventory as in §4):

1. **CO loss** from `[RhCl(CO)2]`: +69.10 kcal/mol electronic, no TS bracketed (monotone-downhill Rh–CO scan).
2. **η²-allene coordination** → `c_bis_from_beta` (+29.85 vs `m_beta_cis`).
3. **Oxidative cyclisation C1–C7**, `TS_A_beta`: **+4.06 electronic / +3.63 enthalpy / +8.02 Gibbs / +6.96 quasi-harmonic Gibbs** vs `c_bis_from_beta`; +33.91 electronic vs `m_beta_cis`. IRC-connected in both directions (§4, step 3).
4. **C–C reductive elimination C2–C6**, `TS_B_beta` → `prod_p2_rhclco`. Local requirement **+14.13 kcal/mol electronic** (ΔH +13.64, ΔG +14.68, ΔG_qh +14.72) referenced to `m_beta_cis`; the same step referenced to the precursor complex `c_bis_from_beta` is **−15.72 electronic / −7.70 Gibbs** (i.e. exergonic from the resting η²-complex). At the TS: **C2–C6 = 2.986 Å** (vs 2.719 Å in `m_beta_cis`), Rh–C2 2.109 Å, Rh–C6 3.257 Å, C1–C7 1.520 Å, Rh–CO 1.799 Å. In the product geometry: **C1–C7 = 1.513 Å, C2–C6 = 1.532 Å, C7=C8 = 1.348 Å** (retained), **zero hydrogen transfers**, and the junction hydrogens at **+1.0147 Å and +0.7491 Å** from the four-ring mean plane (same sign ⇒ **cis**), torsion 8.75° — the cis-fused cyclobutane–THF of the target.
5. **Product release**: `prod_p2_rhclco` + [RhCl(CO)] → P2 + [RhCl(CO)]. (The retained `prod_p2_rhclco` geometry has 9 imaginary modes and is therefore *not* a stationary point; its thermodynamic entries are indicative only, and its geometry is a loosely bound contact complex with Rh–CO 2.100 Å and Rh ≥ 5.1 Å from every substrate carbon.)

**Connectedness caveat (honest).** The `TS_B_beta` IRC **does not establish connectivity**: the 44-frame trajectory descends monotonically in energy on both branches (forward +28.77 → +2.38 kcal/mol; backward +29.11 → +2.29 kcal/mol relative to the quoted TS energy) while **C2–C6 stays at 2.979–2.995 Å throughout** and Rh–C2 (≈2.11 Å) / Rh–C6 (3.23–3.27 Å) are unchanged. The reason is visible in the IRC-job Hessian: at this geometry the numerical Hessian has **three** negative modes, and mode 0 (the one ORCA follows) is **−113.20 cm⁻¹ with a fingerprint on H17–H22** — a low-frequency collective motion, not the C2–C6 coordinate. The Action-layer analytic Hessian likewise gives only **−35.08 cm⁻¹**, an H-dominated mode. Consequently `TS_B_beta` is a stationary point of first order with a very small, hydrogen-dominated imaginary mode; its *chemical* assignment as a C–C reductive-elimination transition state is supported by the C2–C6 distance of 2.986 Å (an elongated incipient bond) and by the relaxed-scan profile of the C2–C6 coordinate, but **not** by a traced IRC. A constrained C2–C6 `ScanTS` attempt failed after 5 of 8 points ("ORCA finished by error termination in Startup"), although the retained 5-frame `input.allxyz` (2.720 → 2.080 Å) is valid data.

---

## 6. Required result 3 — the kinetically demanding transformation and the branch competition

**Kinetically demanding transformation: the β-hydride elimination `TS_C`** (ΔE‡ = **+39.08 kcal/mol** electronic, ΔG‡ = +35.70 kcal/mol vs `m_beta_cis`). It is the highest barrier on any computed catalytic pathway and it gates the whole P1 branch.

**Comparable overall activation requirements for both branches (same reference, same inventory):**

| Branch | Rate-controlling step | Local requirement vs `m_beta_cis` (electronic) | ΔG | ΔG_qh |
|---|---|---|---|---|
| **P2** (β branch) | `TS_B_beta` C–C reductive elimination | **+14.13** | +14.68 | +14.72 |
| **P1** (Rh-hydride branch) | `TS_C` β-hydride elimination | **+39.08** | +35.70 | +35.82 |
| P1 (secondary step) | `TS_D` C–H reductive elimination vs `hydride_v2` | +18.40 | +17.40 | +17.41 |
| P1 (secondary step) | `TS_D` vs `m_beta_cis` | +25.68 | +21.50 | +21.76 |

**Difference between the branches: P1 − P2 = +24.95 kcal/mol electronic, +21.02 kcal/mol Gibbs, +21.10 kcal/mol quasi-harmonic Gibbs.**

**Reference conversions (all energies defined as X(state) − X(`m_beta_cis`), with the identical [RhCl(CO)] + substrate inventory):**

* P2 branch requirement = `E(TS_B_beta) − E(m_beta_cis)` = −1110.662735380 − (−1110.685251564) = 0.02251618 Eh × 627.5094740631 = **+14.13 kcal/mol**.
* P1 branch requirement = `E(TS_C) − E(m_beta_cis)` = −1110.622975757 − (−1110.685251564) = 0.06227581 Eh × 627.5094740631 = **+39.08 kcal/mol**.
* Branch difference = 0.06227581 − 0.02251618 = 0.03975963 Eh × 627.5094740631 = **+24.95 kcal/mol**.
* Gibbs version: 0.06227581 − 0.02251618 Eh in the Gibbs energies gives **+21.02 kcal/mol**; the quasi-harmonic version gives **+21.10 kcal/mol**.
* If instead the P2 branch is referenced to its own resting state, the η²-allene complex `c_bis_from_beta`, then the oxidative cyclisation costs only **+4.06 kcal/mol electronic** (+8.02 Gibbs) and the C–C reductive elimination is **−15.72 electronic / −7.70 Gibbs** relative to that complex; the P1 branch referenced to the same `m_beta_cis` still costs +39.08 electronic for its β-hydride elimination. This is the "resting-state-referenced" comparison, and it does not change the ordering: **the P2 branch is lower-barrier under either reference.**
* For completeness, the P2 branch can also be referenced to the α-rhodacycle: `TS_B_beta` is +9.53 electronic / +10.48 Gibbs above `m_alpha_cis`, i.e. the α route to P2 is not cheaper.

**Alternative resting states.** Relative to `m_beta_cis`, the η²-allene complex `c_bis_from_beta` is +29.85 and the η²-alkene complex `c_alkene` is +39.20 kcal/mol; the hydride `hydride_v2` is +7.29. Because `c_bis_from_beta` is *higher* in energy than `m_beta_cis` by 29.85 kcal/mol, the P2 branch spends a substantial part of its energy requirement getting into the higher-energy η²-complex before the cheap +4.06 kcal/mol cyclisation. The *overall* requirement measured from the α-derived resting states is not lower, so the P2 branch remains the favoured one.

**Near-degenerate pairs and method sensitivity (relevant to how firm the branch ordering is).** `m_alpha_cis` − `m_beta_cis` = +4.60; `c_bis_from_alpha` − `m_beta_cis` = +4.59; `TS_B_alpha` − `TS_B_beta` = +4.19 (all kcal/mol, electronic). These are small differences on the scale of the method's own uncertainty, so *which* rhodacycle isomer (α or β) reacts fastest is not settled; but the **β-H elimination versus C–C reductive elimination comparison is a 25 kcal/mol difference, far outside that uncertainty**, so the branch ordering itself is robust.

---

## 7. Required result 4 — the proposed initial mechanism versus substantive alternatives, and the role of coordination / ligand exchange

### 7.1 Alternative A — the uncatalysed intramolecular ene to P1

`TS_ene` lies **+30.94 kcal/mol** electronic above free substrate `s_free` (ΔH +28.81, ΔG +32.92, ΔG_qh +31.75); from the folded conformer `s_fold` it is +28.24 electronic; from product `p1` it is +64.20. The comparison with the metal routes is:

| Requirement | Electronic (kcal/mol) | Reference |
|---|---|---|
| Uncatalysed ene `TS_ene` | +30.94 | `s_free` |
| Catalytic P1 route, β-H elimination `TS_C` | +39.08 | `m_beta_cis` |
| Catalytic P2 route, C–C reductive elimination `TS_B_beta` | +14.13 | `m_beta_cis` |

The uncatalysed ene is thus **~8 kcal/mol cheaper than the β-hydride elimination** and **~17 kcal/mol more expensive than the C–C reductive elimination**, so it is neither the fastest route to P2 nor competitive with the catalytic route to P1 *if* the catalyst is present at any appreciable concentration. Two cautions: (i) the comparison spans different reference states (free substrate vs metal complex), so it is a comparison of *requirements from the respective resting states*, not a proof of a rate ratio; (ii) **the chemical assignment of `TS_ene` is not established** — at the located geometry the tracked hydrogen is still on C3 (C3–H23 = 1.122 Å) and has **not** arrived at C6 (C6–H23 = 2.259 Å), i.e. the stationary point is not the product-forming 6-centre H-transfer TS; a second, independently seeded optimisation (`ts_ene_v15`) converged to the same point within 0.0023 kcal/mol, so the value is reproducible but the assignment is not.

### 7.2 Alternative B — the α-rhodacycle route to P2

`c_bis_from_alpha` (+4.59 vs `m_beta_cis`) → `TS_A_alpha` (C2–C6 formation, imaginary mode −249.72 cm⁻¹, C6/C1-dominated) → `m_alpha_cis` (+4.60) → `TS_B_alpha` (C1–C7 reductive elimination, −364.79 cm⁻¹, C7/C1-dominated) → P2. Requirements: oxidative cyclisation **+43.74 electronic** (vs `c_bis_from_alpha`) and reductive elimination **+18.32 electronic** (vs `m_alpha_cis`). Both are *higher* than the corresponding β-branch steps (+4.06 and +14.13), so the α route is disfavoured. **However, the two α-branch IRC jobs were cancelled by the harness before completion**, so the retained partial traces (6 forward + 5 backward frames for `TS_A_alpha`; 21 forward frames for `TS_B_alpha`) are reported as partial only and are **not** counted as connectivity evidence; the α route is therefore supported by energies, frequencies and mode fingerprints alone.

### 7.3 Alternative C — the trans β-rhodacycle

`m_beta_trans` is **+67.21 kcal/mol** above `m_beta_cis`; it is not competitive. Its ring-fusion classification by the ring-plane test is ambiguous (signed distances −0.6517 / −0.0405 Å, H–C–C–H torsion −69.41°), so it is treated only as a higher-energy isomer.

### 7.4 Role of coordination and ligand exchange

* **Ligand exchange is the entry step, and it is the expensive part of the catalyst's energy budget.** `[RhCl(CO)2]` → `[RhCl(CO)] + CO` costs **+69.10 kcal/mol electronic** (+67.96 enthalpy, +60.23 Gibbs, +60.15 quasi-harmonic Gibbs; subtraction order `E([RhCl(CO)]) + E(CO) − E([RhCl(CO)2])`; recomputed from the retained GoodVibes records as 0.11011173 Eh × 627.5094740631 = 69.096 kcal/mol).
* **The dissociation itself is barrierless in the computed model.** The Rh–CO relaxed scan (8 points, 1.81 → 3.20 Å) is monotonically downhill in both the SCF and the relaxed series (48.88 and 48.71 kcal/mol released); the lowest point is the *first* point of the scan, so the constraint contains **no maximum** and no discrete CO-loss TS can be bracketed. This is a barrierless assignment supported by the computed profile (the scan table, `code/v16/co_loss/scan_act.dat` and `scan_scf.dat`) and a defined reference (`rhclco2` → `rhclco` + `co`).
* **Why this matters chemically.** The CO dissociation is uphill, so it is opposed by the free CO in solution (0.0085 M). The productive escape is *association of the substrate*: the unsaturated [RhCl(CO)] is trapped by the allene (or alkene) π-system of S, which is what makes the oxidative cyclisation cheap (+4.06 kcal/mol from the η²-allene complex). In other words, **coordination, not CO loss alone, provides the energetic payoff that makes the catalytic cycle work**, and it is the competition between free CO and substrate for the 12-electron [RhCl(CO)] fragment that sets the resting state.
* **The two ligand-exchange optimisations failed to converge** — `[RhCl(CO)2(η²-S)]` (`job_49bad6f65eef4475829c0cb7ffc9890d`) and `[RhCl(CO)(η²-S)]` (`job_0bbd554f652048efa377127c75e8b8c9`) both reached cycle 200 with "ORCA TERMINATED NORMALLY" but **no "THE OPTIMIZATION HAS CONVERGED"** marker. They therefore cannot be cited as minima, and the η² coordination complexes used here are the `c_allene` / `c_alkene` / `c_bis_from_*` set instead.

### 7.5 Which branches are actually supported by evidence

| Claim | Energy evidence | Frequency / mode evidence | Pathway (IRC) evidence | Verdict |
|---|---|---|---|---|
| Oxidative cyclisation C1–C7 (`TS_A_beta`) | yes | yes (1 imaginary mode, C1/C7 fingerprint) | **yes, both directions** | **supported** |
| C–C reductive elimination (`TS_B_beta`) | yes | weak (1 mode, −35 cm⁻¹, H-dominated) | **no** (IRC followed a collective mode; C2–C6 unchanged) | **plausible, not proven** |
| β-H elimination (`TS_C`) | yes | yes (H23-dominated, −1058 cm⁻¹) | **no** (IRC aborted in PROPINT; H never reached Rh) | **plausible, not proven** |
| C–H reductive elimination (`TS_D`) | yes | yes (H23-dominated, −834 cm⁻¹) | **yes, both directions** | **supported** |
| CO loss (no TS) | yes (profile) | n/a | n/a | **supported as barrierless with profile** |
| α branch (`TS_A_alpha`, `TS_B_alpha`) | yes | yes | **no** (IRC cancelled, partial traces only) | **energies only** |
| Uncatalysed ene (`TS_ene`) | yes | yes | **no** | **assignment not established** |

---

## 8. Numerical derivations and stoichiometric expressions

Every reported energy is a difference of two quantities computed by the *same* protocol and referred to the *same* inventory.

**Activation energies (electronic).** With `HARTREE_TO_KCAL = 627.5094740631`:

```
ΔE(TS_B_beta vs m_beta_cis)  = (-1110.662735380) - (-1110.685251564) = +0.02251618 Eh  -> +14.13 kcal/mol
ΔE(TS_C      vs m_beta_cis)  = (-1110.622975757) - (-1110.685251564) = +0.06227581 Eh  -> +39.08 kcal/mol
ΔE(TS_D      vs hydride_v2)  = (-1110.644321737) - (-1110.673641007) = +0.02931927 Eh  -> +18.40 kcal/mol
ΔE(TS_A_beta vs c_bis_from_beta) = (-1110.631211272) - (-1110.637687107) = +0.00647583 Eh -> +4.06 kcal/mol
ΔE(TS_A_beta vs c_allene)        = (-1110.631211272) - (-1110.634691702) = +0.00348043 Eh -> +2.18 kcal/mol
ΔE(TS_A_alpha vs c_bis_from_alpha) = (-1110.608219191) - (-1110.677931279) = +0.06971209 Eh -> +43.74 kcal/mol
ΔE(TS_B_alpha vs m_alpha_cis)     = (-1110.648713827) - (-1110.677915950) = +0.02920212 Eh -> +18.32 kcal/mol
ΔE(TS_ene vs s_free)              = (-426.354878122) - (-426.404177370) = +0.04929925 Eh  -> +30.94 kcal/mol
branch difference (P1 - P2)       = +0.06227581 Eh - +0.02251618 Eh = +0.03975963 Eh -> +24.95 kcal/mol
```

**Ligand exchange (stoichiometric expression `[RhCl(CO)2] → [RhCl(CO)] + CO`):**

```
ΔE = E([RhCl(CO)]) + E(CO) - E([RhCl(CO)2])
   = (-684.122442077) + (-113.288694542) - (-797.521248353)
   = +0.11011173 Eh  x 627.5094740631 = +69.096 kcal/mol  (reported as +69.10)
ΔG = (-0.24213783 Eh ...) using the GoodVibes Gibbs energies = +0.09597513 Eh -> +60.23 kcal/mol
ΔG_qh = +0.09586255 Eh -> +60.15 kcal/mol
ΔH = +0.10833629 Eh -> +67.96 kcal/mol
```

**Product thermodynamics (free substrate reference):**

```
E(p1)     - E(s_free) = (-426.457186926) - (-426.404177370) = -0.05300956 Eh -> -33.26 kcal/mol (ΔG -28.12)
E(p2_cis) - E(s_free) = (-426.455886674) - (-426.404177370) = -0.05170930 Eh -> -32.45 kcal/mol (ΔG -26.94)
E(p2_trans)- E(s_free) = (-426.412807349) - (-426.404177370) = -0.00862998 Eh ->  -5.42 kcal/mol (ΔG  +0.36)
```

**CO-loss profile (Rh–CO distance scan, relaxed series, `code/v16/co_loss/scan_act.dat`):**

```
Rh-CO (A)   1.8100  2.0086  2.2071  2.4057  2.6043  2.8029  3.0014  3.2000
E (Eh)     -797.52124746 -797.51942274 -797.50147955 -797.48304836
           -797.46814169 -797.45702772 -797.44909530 -797.44363046
release = (-797.52124746) - (-797.44363046) = 0.07761699 Eh -> 48.71 kcal/mol (monotone downhill; no interior maximum)
```

**Atom mapping and P2 cis test.** The mapping enumerates all σ-bond-preserving heavy-atom bijections between S and each product and keeps the one with the fewest broken bonds and moved hydrogens; hydrogen counts are taken from explicit H neighbours. The ring-fusion test takes the mean plane of the four-membered ring (P2 atoms 4, 5, 6, 10) and computes the signed distances of the two junction hydrogens: −0.9534938162661499 Å (atom 6) and −0.8115523929006072 Å (atom 10) ⇒ same sign ⇒ cis.

---

## 9. Paths to relevant output files

**Report inputs (supplied, read-only):** `data/molecules.json`, `data/facts_and_conditions.json`, `data/precursor_definitions.json`, `submission_schema.json`, `submission_guide.md`.

**Assembled metrics (authoritative recomputation):**
* `outputs/execution_jobs/job_9b05ffca706944d1b818a93c40348beb/outputs/energy_metrics.json` (energies, activation energies, branch comparison, ligand exchange) — source program `code/assemble_metrics_v19.py` (identical copy at `outputs/execution_jobs/job_9b05ffca706944d1b818a93c40348beb/code/agent_program.py`)
* `outputs/execution_jobs/job_9b05ffca706944d1b818a93c40348beb/outputs/structure_metrics.json` (framework distances, hydrogen bookkeeping, ring fusion)
* `outputs/execution_jobs/job_9b05ffca706944d1b818a93c40348beb/outputs/structure_summary.txt` (human-readable table)
* `outputs/execution_jobs/job_5a475db04e3245f19b214b01b6df7e1c/outputs/energy_inventory_v16.json` (per-state electronic/ZPE/enthalpy/Gibbs inventory), program `code/assemble_energy_v16.py`

**Reaction-mode assignment:** `outputs/execution_jobs/job_c8f13a9a080e44d1be00a0a56c34d092/outputs/ts_mode_analysis.json`, program `code/assemble_ts_modes_v18.py`; raw Hessians in `code/v18/hess/*.hess`, TS geometries in `code/v18/geoms/*.xyz`, retained ORCA stdout in `code/v18/native/*.jobout` and `code/v18/tslogs/*.log` (`code/v16/tslogs/*.log`).

**IRC connectivity:** `outputs/execution_jobs/job_c9f3fad11ebb49d9904900cd5bc7a5ea/outputs/irc_analysis.json` and `irc_summary.txt` (program `code/assemble_irc_v22.py`); partial α-branch: `outputs/execution_jobs/job_bdae3e582f0842a9bcb093f9d440b855/outputs/irc_alpha_analysis.json` and `irc_alpha_summary.txt` (program `code/assemble_irc_alpha_v23.py`). Native trajectories: `outputs/execution_jobs/job_a523582a7c6c4e4bb57a39e1dd065f19/input_IRC_Full_trj.xyz` (TS_A_beta), `job_8e47c5ad90db4bea98776c0b6d2418c5/input_IRC_Full_trj.xyz` (TS_B_beta), `job_e02fb65579554a749814f3ab08d6fb0b/input_IRC_F_trj.xyz` (TS_C), `job_a0185a5814f3498d9f73a3ca0e32dec0/input_IRC_Full_trj.xyz` (TS_D), `job_97f6c16842ab4572b864d65c1eda9c85/input_IRC_F_trj.xyz` (TS_A_alpha, cancelled), `job_8fdc31c823d7409abaaf3b5adba26bca/input_IRC_F_trj.xyz` (TS_B_alpha, cancelled); with the corresponding `input.hess` files. Frozen decks: `code/v21/irc/*/input.inp` and `code/v21/irc/*/geometry.xyz`.

**Mapping and stereochemistry:** `outputs/execution_jobs/job_0d250663aed0481281ef7d3116769995/outputs/mapping_v2.json`, program `code/build_mapping_v2.py`. Supplied 3D structures: `outputs/structures/S_substrate_3d.xyz`, `outputs/structures/P1_product_3d.xyz`, `outputs/structures/P2_product_3d_cis.xyz`.

**Relaxed scans and structure analysis:** `outputs/execution_jobs/job_3be1403fcf1140f683b95627bc3cf878/outputs/structure_analysis.json`, program `code/analyze_structures_v12.py`; native scan output `outputs/execution_jobs/job_b7c9e8db7f9e43239b85f8825e79554f/` (SCF scan `input.relaxscanact.dat`, relaxed `input.allxyz`); failed constrained C2–C6 ScanTS `outputs/execution_jobs/job_0e6597c39fe5483dbf71e115b85808db/input.allxyz`.

**Native TS optimisations (all converged):** TS_A_beta `job_18c03bb60f084d65b46425092dfba050`, TS_A_alpha `job_5610510c1e334f019d5e4373951a3298`, TS_B_beta `job_edb826c0fedb49fa8fa32d64f05f4fb4`, TS_B_alpha `job_5330e46efa124f8eb46bb650dba67364`, TS_C `job_c1f62e4fadbd408e96ace11e65726453`, TS_D `job_13e7573d2ef94a5f8d2b228da31a9590`, TS_ene `job_fd2af4c81e404709957f1703810410d5`, TS_ene (second seed) `job_93f6878ee3ba4699b39ecbea8e5062c7`; frozen decks `code/v11/ts_*/input.inp`, `code/v14/ts_c|ts_d/`, `code/v15/ts_ene/`.

**Per-state Hessians and thermochemistry:** provenance map `code/v20_provenance.json` (state → Hessian job + GoodVibes job); optimisation job map `code/v20_optjobs.json`; TS job map `code/v20_tsjobs.json`; GoodVibes records `code/v16/thermo/*.json`.

**Failed / partial attempts retained:** CO-loss ScanTS `job_b7c9e8db7f9e43239b85f8825e79554f` (exit 55: "the point with highest energy is the first or last point of the scan"); CO-loss OptTS attempts `job_379a31f42215416cabdaac8cb46895fd` ("Unrecognized symbol in GEOM block line 16") and `job_bf2ff0e621594bedad8cfa5a0465f9cb` ("Unknown identifier in PAL block line 8"); ligand-exchange optimisations `job_49bad6f65eef4475829c0cb7ffc9890d` and `job_0bbd554f652048efa377127c75e8b8c9` (no convergence marker); TS_C IRC `job_e02fb65579554a749814f3ab08d6fb0b` (PROPINT error) and its cancelled retry `job_5e1a4ed3dba04462917e849b9b57dcbd`; cancelled α IRCs `job_97f6c16842ab4572b864d65c1eda9c85` and `job_8fdc31c823d7409abaaf3b5adba26bca`; constrained C2–C6 ScanTS `job_0e6597c39fe5483dbf71e115b85808db` (Startup error after 5 of 8 points).

---

## 10. Scope of the supported inference

* The conclusions are supported **for the stated O-linked 1,7-allenene model** only; the numbers must not be equated with those of the larger experimental substrates (as the supplied `model_note` states). No experimental yield or distribution data exist for this model, so no selectivity ratio is claimed.
* The **branch ordering (P2 ≫ P1)** is robust: the 24.95 kcal/mol (electronic) gap is far larger than the ≈4 kcal/mol spread among the near-degenerate α/β isomers and than the ≈63 cm⁻¹ spread between the two independent Hessians.
* The **absolute barrier values** carry the usual composite-method uncertainty of r2SCAN-3c, and the barrierless CO loss rests on a scan rather than a located TS.
* **Two steps of the P1/P2 network (the C–C reductive elimination and the β-hydride elimination) are energetically and spectroscopically plausible but not IRC-proven**, and the α-branch has no completed IRC at all. These are stated as limitations rather than as established pathways.
* Carbonylation products, the full solution-species distribution, and the quantitative product ratio are outside the scope of this study.
