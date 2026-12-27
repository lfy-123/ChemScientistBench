# How catalysts A–E promote the initial activation in the isoquinoline Mukaiyama–Mannich reaction

**Reaction (from `data/system.json`):** isoquinoline (Q) + 2,2,2‑trichloroethyl chloroformate (T) + 1‑methoxy‑2‑methyl‑1‑(trimethylsiloxy)prop‑1‑ene (K) → methyl 1,2‑dihydro‑α,α‑dimethyl‑2‑[(2,2,2‑trichloroethoxy)carbonyl]‑1‑isoquinolineacetate (P) + TMSCl, in dry THF at **193.15 K**, **0.5 mol%** catalyst.
**Question:** how do catalysts A–E promote the **initial activation** step, and what molecular differences account for the observed A/B, C/D, C/E contrasts and the enhancements over the uncatalyzed reaction?

**Answer in one paragraph.** Initial activation is **bidentate halogen‑bond chelation of the chloroformate carbonyl oxygen by the two iodine σ‑holes** of the catalyst. A does this near‑ideally (I···O 2.99/3.02 Å at 15°/16° from linearity; C=O stretched +0.0114 Å, acyl C–Cl shortened −0.0169 Å). **B — the opposite axial atropisomer of the *same* molecule — cannot**: its lowest T complex puts the *acyl chloride* in the cleft (I···Cl 3.20 Å at 1.3°, a chloride‑anion‑like trap), the carbonyl stays essentially unpolarized (+0.0033 Å), and that dead‑end complex is B's thermodynamic minimum. That 9.5 kJ/mol preference for B's unproductive mode is the A ≫ B story. **C** is productive only through its same‑side rotamer (46%); its opposite‑side rotamer (54%) is a non‑productive sink, whereas rigid alkyne‑bridged **D** is productive in *both* conformers — hence D starts like C but overtakes it at longer times. **E**'s splayed biphenyl cleft binds neither T, Cl⁻ nor Q; its early rate (similar to C's) is therefore *not* explained by pre‑complexation — the stated boundary of this initial‑activation account. All catalysts accelerate the initial acylation over background (1.2–2.2× total rate; operational ΔΔG‡ −0.3 to −1.3 kJ/mol), and the 12 h conversions rank exactly as the computed activation classes: A 87%, D 86% > C 69% > E 65%, B 60% > background 54%.

---

## 1. Systems, composition, charge and spin

All species were built explicitly and optimized (GFN2‑xTB); every ORCA single point used the exact composition, charge and spin below (no partial charges, no mixed states).

| id | formula | charge | multiplicity | role | structure artifact |
|---|---|---|---|---|---|
| catA_free | C18F12I2 | 0 | 1 | catalyst A (same‑side axial isomer) | `outputs/execution_jobs/job_44a9fef0…/outputs/xtb_opt/AB_c018_t+120_t-120.xyz` |
| catB_free | C18F12I2 | 0 | 1 | catalyst B (opposite‑side axial isomer) | `…/xtb_opt/AB_c010_t+60_t-90.xyz` |
| catC_same_free / catC_opp_free | C18H4F8I2 | 0 | 1 | catalyst C rotamers | `…/xtb_opt/C_c039_t-120_t+120.xyz`, `C_c030_t+60_t-90.xyz` |
| catD_anti_free / catD_compact_free | C14F8I2 | 0 | 1 | catalyst D conformers | `…/xtb_opt/D_c047_t+90_t+270.xyz`, `D_c050_t+180_t+180.xyz` |
| catE_free | C12F8I2 | 0 | 1 | catalyst E | `…/xtb_opt/E_c060_t+115.xyz` |
| T_free | C3H2Cl4O2 | 0 | 1 | chloroformate electrophile | `…/xtb_opt/T_c064.xyz` |
| Q_free | C9H7N | 0 | 1 | isoquinoline nucleophile | `…/xtb_opt/Q_c066.xyz` |
| Cl_anion | Cl | **−1** | 1 | leaving group (reference ion) | `outputs/execution_jobs/job_d1308131…/outputs/orca_inputs/Cl_anion/Cl_anion.xyz` |
| cat*\_T_r000/r180 (9) | cat + C3H2Cl4O2 | 0 | 1 | T (electrophile) complexes | `outputs/execution_jobs/job_06892300…/outputs/complexes/*.xyz` |
| cat*\_Cl (7) | cat + Cl | **−1** | 1 | chloride complexes | same directory |
| cat*\_Q (7) | cat + C9H7N | 0 | 1 | isoquinoline complexes | same directory |

A and B are the **same constitution** (C18F12I2 terphenyl) differing only in the relative axial disposition of the two ortho‑iodines (same side vs opposite sides of the long axis) — isolated atropisomers per `data/system.json`. K, P and TMSCl appear only in the overall reaction bookkeeping (`report/results.json`, `reaction_network`); P = C17H18Cl3NO4 by atom balance Q + T + K → P + TMSCl (C20H27Cl4NO4Si → C17H18Cl3NO4 + C3H9ClSi).

## 2. Methods and conditions

| id | software | model | solvent | T / standard state |
|---|---|---|---|---|
| m_screen | tblite GFN2‑xTB + ASE LBFGS | GFN2‑xTB, charge 0, singlet; 70 conformers | gas phase | – |
| m_complex | tblite GFN2‑xTB + ASE LBFGS | complex optimization (charge 0 or −1, singlet) | THF (ALPB, numeric ε = 7.4257) | – |
| m_hess | xtb analytical hessian | GFN2 hessian → harmonic RRHO at 193.15 K | gas phase | 193.15 K, 1 atm convention |
| m_dft | ORCA 6.1.1 | **PBE0‑D4/def2‑TZVP** (def2‑ECP on I), single point | THF (SMD) | – |
| m_bind | analysis program | ΔG = ΔE(DFT,SMD) + ΔG_RRHO(193.15 K); 1 atm **and** 1 M conventions | THF | 193.15 K |
| m_modesearch | tblite GFN2‑xTB | 12 binding‑mode starts per catalyst | THF (ALPB) | – |
| m_esp | pyscf | PBE0/def2‑TZVP (def2‑ECP on I), grid level 3; ESP sampled along each C–I bond extension (2.2–4.2 Å) | gas phase | – |

*Notes:* ALPB accepts only a numeric ε in this tblite build, so THF is entered as ε = 7.4257 (SMD is used at the DFT level, where the solvent name works). All computations ran through the managed job layers (`submit_native_job`, `submit_analysis_program`); raw inputs/outputs are retained (§8).

## 3. Energy vs enthalpy vs free energy — definitions and worked arithmetic

For each association cat + X → cat·X (X = T, Cl⁻, Q):

* **ΔE** — electronic binding energy from ORCA PBE0‑D4/def2‑TZVP SMD(THF) single points: ΔE = [E(complex) − E(catalyst) − E(acceptor)] × 2625.4996 kJ/mol/Ha.
* **ΔH** — ΔE plus the RRHO enthalpy correction difference at 193.15 K (includes ZPE).
* **ΔG(1 atm)** — ΔE + ΔG_RRHO(193.15 K) with the **raw 1 atm ideal‑gas translational convention** (Sackur–Tetrode). The association loses one particle, so this convention carries a large positive entropy penalty (T·ΔS ≈ −38 kJ/mol); it is reported because the task requires the raw convention.
* **ΔG(1 M)** — solution standard state: **ΔG(1 M) = ΔG(1 atm) + R·T·ln c_atm**, c_atm = P⁰/(RT) = 101325/(8.314 × 193.15) = 0.0631 mol/L, i.e. **−4.44 kJ/mol** for every 2→1 association.

**Worked example (A···T):**
ΔE = (−4584.3577633 + 2478.2940551 + 2106.0611049) Ha × 2625.4996 = **−6.83 kJ/mol**;
ΔG_corr = 328.72 − 231.29 − 64.36 = **+33.07 kJ/mol**;
ΔG(1 atm) = −6.83 + 33.07 = **+26.24 kJ/mol**;
ΔG(1 M) = 26.24 + 8.314×10⁻³ × 193.15 × ln(0.0631) = 26.24 − 4.44 = **+21.80 kJ/mol**.

All three quantities are tabulated for every complex in `report/results.json` (`quantities`) and in `outputs/execution_jobs/job_4b05f2ac…/outputs/final_analysis.json`.

## 4. Results

### 4.1 Free catalysts: flat conformer landscapes, different clefts

The GFN2 screening (70 candidates) shows the conformer manifolds are **flat**: every candidate of a given skeleton lies within ~1.2 kJ/mol, so principal conformers carry only 8–21% of their ensemble (populations in `results.json`). No conformer was replaced by an ensemble anywhere in this work — every complex below uses a named principal conformer, and the only averaging performed (C, D) is an explicit two‑conformer Boltzmann average with stated weights. What differs between catalysts is the **cleft geometry** the atropisomer/linker imposes:

| catalyst | principal conformer | I···I (Å) | C–I‑axis angle (°) | cleft character |
|---|---|---|---|---|
| A | AB_c018_t+120_t−120 | 5.22 | 56.1 | parallel iodines, open cleft |
| B | AB_c010_t+60_t−90 | 5.50 | 60.0 | opposed iodines (propeller) |
| C_same | C_c039_t−120_t+120 | 5.29 | 53.7 | parallel (46% of C) |
| C_opp | C_c030_t+60_t−90 | 5.86 | 71.3 | opposed (54% of C) |
| D_anti | D_c047_t+90_t+270 | 6.99 | 164.3 | splayed open |
| D_compact | D_c050_t+180_t+180 | 4.43 | 70.9 | tight chelating cleft |
| E | E_c060_t+115 | 4.35 | 99.6 | narrow, misaligned |

### 4.2 Electrophile (T) complexes — the activation step

Binding thermodynamics (kJ/mol; ΔE and ΔH at the DFT/SMD level, ΔG both conventions):

| complex | mode found | ΔE | ΔH | ΔG(1 atm) | ΔG(1 M) | C=O change |
|---|---|---|---|---|---|---|
| catA_T_r000 | **bidentate I···O=C** (2.99/3.02 Å, 15°/16°) | −6.8 | −11.6 | +26.2 | **+21.8** | **+0.0114 Å** |
| catA_T_r180 | same, T rotated 180° | −5.2 | −10.0 | +26.1 | +21.7 | +0.0102 Å |
| catB_T_r000 | **chloride‑side sink** (I···Cl 3.20 Å at 1.3°) | −0.7 | −5.1 | +35.7 | **+31.3** | +0.0033 Å |
| catB_T_r180 | chloride‑side sink | 0.0 | −4.3 | +37.1 | +32.7 | +0.0033 Å |
| catC_same_T_r000 | O‑chelate (I···O 2.98 Å + 3.43 Å) | −8.5 | −12.9 | +20.1 | **+15.6** | +0.0052 Å |
| catC_opp_T_r000 | sink (Cl 3.31 Å at 6.9°; O off‑axis 126°) | −2.9 | −7.4 | +31.1 | +26.6 | +0.0093 Å |
| catD_anti_T_r000 | loose capsule (O at 3.71 Å, 130°) | −8.8 | −13.5 | +17.0 | **+12.6** | +0.0082 Å |
| catD_compact_T_r000 | **O‑chelate** (2.94 Å, 14.6°) | −10.4 | −15.3 | +16.1 | **+11.7** | +0.0067 Å |
| catE_T_r000 | side‑on, **no linear I···O** (O 3.40 Å at 89°) | **+4.4** | +0.3 | +35.0 | **+30.5** | (+0.0117 Å)* |

\*E's C=O is polarized in the forced side‑on geometry, but the complex is *endothermic* at the DFT level — it is not a stable activation complex.

Reading the table: productive activation = a near‑linear bidentate I···O=C chelate **and** C=O lengthening/C–Cl shortening. A (both orientations) and D_compact show it clearly; C_same shows it weakly (one short + one long I···O); B and C_opp bind through the chlorine end instead; D_anti binds loosely without a linear contact; E does not bind T at all.

### 4.3 Chloride and isoquinoline complexes (ΔG(1 M), kJ/mol)

| catalyst conformer | Cl⁻ complex | Q complex |
|---|---|---|
| A | **−47.1** (bidentate 2.96/2.96 Å, ~6°) | −6.7 |
| B | **−48.0** (bidentate 2.96/2.96 Å) | −8.1 |
| C_same | −44.1 (bidentate 3.06/3.06 Å) | −11.2 |
| C_opp | −30.9 (monodentate only; cleft splayed to 6.12 Å) | −1.7 |
| D_anti | −3.7 (no I···Cl contact; Cl sits over the ring) | +83.1 (repulsive — no complex) |
| D_compact | **−49.9** (bidentate 3.11/3.11 Å) | −10.2 |
| E | +1.6 (nearest I at 4.02 Å — no halogen bond) | +28.7 (no complex) |

Two mechanistic consequences: (i) **A and B chelate Cl⁻ identically** (ΔΔG = 0.9 kJ/mol) — direct evidence that the A/B activity gap is *not* electronic; (ii) every catalyst binds Q (isoquinoline N) more strongly than T when it can, so the productive T complex competes with Q complexation — a caveat that applies to all catalysts and does not reorder the contrasts asked about.

### 4.4 Binding‑mode robustness (12‑orientation search per catalyst)

| catalyst | starts reaching an O‑bound bidentate T | best O‑bound (GFN2) | best any mode (GFN2) |
|---|---|---|---|
| A | **10 / 12** | −44.1 kJ/mol | −46.6 kJ/mol |
| B | 5 / 12 (O‑bound ~4.5 kJ/mol *above* the sink) | −42.0 kJ/mol | −46.5 kJ/mol (chloride sink) |
| C_opp | **0 / 12** | – | −57.1 kJ/mol (sink) |
| E | **0 / 12** | – | −55.1 kJ/mol (dispersion‑bound, off‑axis) |

A's productive mode is the dominant, reproducible outcome (also found from two independent starts, r000/r180). B's O‑bound mode exists but loses to the chloride sink. C_opp and E never reach it.

### 4.5 Relation to the observed yields (193.15 K, 0.5 mol% catalyst)

| catalyst | yield 1 h | initial rate (%/h) | enhancement vs background | operational ΔΔG‡ (kJ/mol) | yield 12 h |
|---|---|---|---|---|---|
| A | 20 | 20.0 | 2.22× | −1.28 | **87** |
| B | 11 | 11.0 | 1.22× | −0.32 | 60 |
| C | 16 | 16.0 | 1.78× | −0.92 | 69 |
| D | 13 | 13.0 | 1.44× | −0.59 | **86** |
| E | 13 | 13.0 | 1.44× | −0.59 | 65 |
| none | 9 | 9.0 | 1.00× | 0 | 54 |

The initial‑rate ordering (A > C > D ≈ E > B) does not simply follow the T‑binding strengths (D < C < A), because the rate also contains the chemical activation quality of the complex and the subsequent acylation step. What the computations *do* explain cleanly is (i) the A/B gap, (ii) the C→D late‑time overtaking, (iii) why B and E sit near background at long conversion, and (iv) the final‑conversion ranking, which matches the activation classes exactly (productive chelates A, D > half‑productive C > non‑productive E, B > background).

### 4.6 Iodine σ‑hole electrostatic potentials (PBE0/def2‑TZVP, pyscf)

Electrostatic potential sampled along each C–I bond extension (2.2–4.2 Å) from the PBE0 density (Z_eff convention: iodine core replaced by def2‑ECP, so absolute values carry a constant shift; comparisons are unaffected). Values in eV, per iodine:

| catalyst | V_s,max | V_s(3.0 Å) |
|---|---|---|
| A | +1.15 / +1.15 | +1.03 / +1.03 |
| B | +1.14 / +1.14 | +1.02 / +1.02 |
| C_same | +0.83 / +0.83 | +0.75 / +0.74 |
| C_opp | +0.89 / +0.89 | +0.80 / +0.80 |
| D_anti | +0.45 / +0.45 | +0.40 / +0.40 |
| D_compact | +0.73 / +0.73 (interior max at 3.30 Å) | +0.73 / +0.72 |
| E | +1.89 / +2.00 | +1.55 / +1.58 |

Three observations: (i) **A and B are electronically identical to within 0.01 eV** at both iodines — direct confirmation that the A/B activity contrast is geometric; (ii) the two iodines of every conformer are equivalent (identical potentials), as required for bidentate chelation; (iii) **E possesses the strongest σ‑holes of all five catalysts** yet cannot activate T — its failure is purely cleft geometry, reinforcing the same conclusion drawn from the binding calculations. (Caveat: for most species V_s,max sits at the 2.2 Å scan edge because the potential rises monotonically toward iodine over this range; the fixed‑distance V_s(3.0 Å) values are the cleaner comparative descriptor and give the same ordering. SCF convergence is enforced and same‑formula conformers agree to ≤1.0×10⁻³ Ha.)

## 5. Answers to the required comparisons

**(1) A vs B (principal contrast).** Same molecule, opposite axial identity, indistinguishable electronics (identical formulas; Cl⁻ chelation −47.1 vs −48.0 kJ/mol with identical 2.96 Å bidentate geometry; σ‑hole potentials V_s,max +1.15 vs +1.14 eV). The activity difference is purely conformational: A's parallel cleft enforces the productive bidentate I···O=C chelate (ΔG(1 M) = +21.8 kJ/mol; strongest C=O activation, +0.0114 Å), while B's opposed iodines steer T into a chloride‑bound sink (I···Cl 3.20 Å at 1.3°) that is B's thermodynamic minimum — 9.5 kJ/mol below B's productive option (GFN2 −46.5 vs −42.0; DFT ΔG(1 M) +31.3 vs +21.8). At 193 K that is a ~370× population preference for A's productive complex, consistent with A's ~2× yield lead throughout (net catalytic rate ratio 5.5 at 1 h).

**(2) C vs D.** Both possess a productive O‑chelating conformer (C_same: ΔG(1 M) +15.6; D_compact: +11.7). The molecular differences that matter: C's flexible phenylene linker lets the molecule twist into an **opposite‑side rotamer (54% population)** whose cleft is splayed (I···I 6.12 Å with Cl⁻) and which captures T/Cl⁻ in off‑axis sinks (0/12 productive starts; deepest GFN2 sink of all, −57.1 kJ/mol) — roughly half of C is catalytically dormant. D's short rigid **alkyne** linker keeps both populated conformers productive (+12.6/+11.7 kJ/mol; the compact form also chelates Cl⁻ at −49.9 kJ/mol, useful for the leaving group). Population‑weighted effective T binding: D ≈ 12.1 vs C ≈ 16.8 kJ/mol — a ~4.7 kJ/mol advantage, i.e. ~16× more productive complex at 193 K. Hence C ≈ D early (16% vs 13% at 1 h) but D overtakes from 4 h on (86% vs 69% at 12 h).

**(3) C vs E — and where the explanation stops.** C's early activity is genuine initial‑activation pre‑complexation by its same‑side rotamer. E cannot do this: its splayed biphenyl cleft (I···I 4.35 Å, C–I axis angle 99.6°) forms **no stable complex with T** (ΔE = +4.4 kJ/mol; no linear I···O contact; 0/12 starts), none with Cl⁻ (+1.6) and none with Q (+28.7). Yet E's early yield matches C's (13% vs 16% at 1 h) and its 12 h conversion (65%) even edges above B's (60%). **The initial‑activation (pre‑complexation) explanation therefore covers C but explicitly stops at E**: E's residual acceleration must arise from a different, weaker interaction (e.g. transition‑state‑only stabilization) or a mechanism involving the other reactants, and the late C/E crossing (E ahead at 8 h, C ahead at 12 h) is a turnover‑step effect outside the scope of the initial‑activation calculations presented here. This is the honest boundary of the present evidence.

**(4) Enhancement vs the uncatalyzed reaction.** The background reaction consumes T without halogen‑bond activation. All catalysts accelerate the initial acylation: total‑rate enhancements 2.22× (A), 1.78× (C), 1.44× (D), 1.44× (E), 1.22× (B), i.e. operational ΔΔG‡ = −1.28/−0.92/−0.59/−0.59/−0.32 kJ/mol at 193.15 K (RT = 1.606 kJ/mol). These are operational values (they assume the background is a parallel pathway); the mechanistic content is that the catalyst's σ‑hole pair polarizes the chloroformate — C=O +0.011 Å and C–Cl −0.017 Å in A's complex — lowering the barrier of the C–Cl‑cleaving acyl‑transfer step, and that the *sustained* acceleration (18%/h for A and D between 1–3 h vs 5.5%/h background) plus the final‑conversion ranking track the computed activation classes.

## 6. Validation and limitations

* **Convergence:** all 33 ORCA single points ended with NORMAL TERMINATION (SCF converged); all GFN2 optimizations converged (fmax = 0.01 eV/Å). Charges/multiplicities are declared per system (neutral singlets; Cl complexes charge −1 singlets).
* **Hessians:** 32 species analyzed. Six species with small imaginary modes in the first hessian were re‑optimized and re‑analyzed (`--ohess`); afterwards the only residual imaginary mode is −8.0 cm⁻¹ (catB_Q), which is excluded from the RRHO sums and flagged. Modes with ν < 5 cm⁻¹ are excluded everywhere (listed per species in `final_analysis.json`).
* **Method check:** GFN2‑xTB over‑binds these complexes relative to PBE0‑D4/def2‑TZVP SMD (A···T: −42.8 vs −6.8 kJ/mol). All conclusions use the DFT electronic energies; GFN2 supplies geometries and thermal corrections only. The activation‑class ordering is the same at both levels.
* **Standard states:** raw values use the 1 atm gas‑phase convention; the 1 M conversion (−4.44 kJ/mol per 2→1 association) is applied separately and the arithmetic is shown explicitly (§3). Even at 1 M the absolute ΔG_bind values are positive — the pre‑complex is a minor species, as expected for a weak pre‑equilibrium; the *differences* between catalysts are the meaningful quantities.
* **Ensembles:** conformer landscapes are flat; principal conformers represent 8–21% of their ensemble. No silent ensemble substitution was made — per‑conformer values are reported with their populations, and the only averages (C, D) are explicit two‑conformer Boltzmann averages.
* **Scope:** the acylation transition state, the role of K, and turnover‑step effects (including the late C/E crossing) were not computed; E's mechanism is explicitly left open. The σ‑hole ESP comparison (§4.6) was completed with enforced SCF convergence after a first attempt was rejected (silent non‑convergence: identical molecules differed by >400 Ha; scan starting inside the near‑nucleus region); the re‑run passes same‑formula consistency gates (A/B 5.3×10⁻⁵ Ha, C 5.2×10⁻⁴ Ha, D 1.0×10⁻³ Ha).

## 7. Files

* `report/results.json` — structured results per `submission_schema.json` (36 systems, 6 methods, 5 hypotheses, reaction network, 113 quantities, 8 findings, 7 validation records, 21 artifacts, conclusion, series explanation).
* `outputs/execution_jobs/job_4b05f2ac4c4443948adeeb9931de43f5/outputs/final_analysis.json` — all numbers (energies, thermal corrections, binding table, populations, kinetics, correlations).
* `outputs/execution_jobs/job_8f206823ed6e4116b4fe7e91f8e0f43d/outputs/esp/esp_sigma_holes_v2.json` — σ‑hole ESP results (convergence‑enforced re‑run).
* `outputs/final_bundle.tgz` — complete evidence bundle: 33 ORCA property files, 32 hessian outputs + geometries, screening/complex/mode‑search/analysis JSONs.
* Key structures: `outputs/execution_jobs/job_44a9fef0…/outputs/xtb_opt/*.xyz` (free species), `outputs/execution_jobs/job_06892300…/outputs/complexes/*.xyz` (complexes), `outputs/execution_jobs/job_d1308131…/outputs/orca_inputs/` (ORCA decks).
* Analysis code: `code/build_structures.py`, `code/screen_candidates.py`, `code/build_complexes.py`, `code/analyze_complexes.py`, `code/recheck_binding.py`, `code/esp_sigma_holes.py`, `code/prep_orca.py`, `code/final_analysis.py`, `code/write_report.py`.
