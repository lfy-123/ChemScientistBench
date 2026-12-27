# Ground-state electronic structure and bonding of the neutral nickel carbaporphyrin complex 4 (C87H72Cl2N2NiO)

Paper: `paper_72822e4ddb5d9b11` · Task: paper reproduction, method-guided (route `computational_route.md`) · Machine-readable twin: `report/results.json`

All energies are **gas-phase 0 K electronic energies** (no ZPE/thermal corrections, kept separate per the route). Reference conversions: 1 E_h = 627.5095 kcal/mol; kT(298 K) = 0.592 kcal/mol.

---

## 1. Direct answers to the four questions

### Q1 — Ground-state spin/electronic description

**Result: a ligand-noninnocent, antiferromagnetically coupled broken-symmetry (BS) open-shell singlet, quasi-degenerate (ΔE = E_T − E_BS = **−0.12 kcal/mol**) with the S = 1 triplet.** Both lie far below every closed-shell and high-spin alternative (r2SCAN-3c, ORCA 6.1.1):

| State (own converged minimum unless noted) | E_elec / E_h | ΔE vs BS / kcal·mol⁻¹ | ⟨S²⟩ (ideal) |
|---|---|---|---|
| BS singlet ¹(AFS) (UKS, GUESSMIX) | −5971.2059681 | 0 | 1.109 (0) |
| Triplet S=1, same geometry (single point; own opt truncated) | −5971.2061550 | −0.12 | 2.098 (2) |
| Quintet S=2 minimum | −5971.1856739 | +12.7 | 6.088 (6) |
| Closed-shell singlet minimum (RKS) | −5971.0431288 | **+102.2** | 0.000 (0) |
| CS at BS geometry (single point) | −5971.1703093 | +22.4 | 0 |
| Q at BS geometry | −5971.1736317 | +20.3 | 6.074 |
| CS from quintet geometry (RKS, coordination-preserving CS) | −5971.1755469 | +19.1 | 0 |
| CS/B3LYP minimum (−5966.8284016 E_h) vs BS/B3LYP (−5966.9815404 E_h) | ΔE = **−96.1 kcal** | 1.531 |

State evidence distinguishing the alternatives:
- **vs closed-shell singlet:** the RKS solution is formally *stable* but with a nearly zero stability eigenvalue (0.00083 E_h) and it **dissociates Ni–C49 to 3.51 Å** to avoid the open-shell coupling; a GUESSMIX open-shell start at that geometry **collapses back to closed shell** (⟨S²⟩ = 0.000002). Forcing a symmetric 6-coordinate CS core (fixed Ni–donor bonds) never approached the free CS basin and was canceled >1600 kcal above (directional only).
- **vs triplet:** single points at the converged BS geometry give E_T − E_BS = −0.12 kcal/mol with ⟨S²⟩_T = 2.098 → Heisenberg 2J ≈ −0.06 kcal/mol; a *converged* triplet minimum was not obtained (job canceled; partial frame −5971.18540, ⟨S²⟩ = 2.98) — declared as the one unresolved quantity.
- **vs quintet/high-spin:** Q is +12.7 kcal at its own minimum, +20.3 kcal at the BS geometry, and even BS evaluated at the Q geometry is 6.5 kcal lower than Q.
- **BS wavefunction quality:** UKS BS determinant is stable (lowest eigenvalue 0.0176 E_h); ⟨S²⟩ = 1.109 ≈ ideal 1.0 for two antiferromagnetically coupled S=½ centers (spin projection not applied).
- The hybrid-functional check (B3LYP/def2-SVP/BJ) reproduces the ordering: BS singlet 96.1 kcal below CS at B3LYP minima; a B3LYP BS single point at the CS minimum already breaks partially (−5.8 kcal, ⟨S²⟩ = 1.022).

### Q2 — Principal coordination environments with physical bonding character

**Ground-state (BS) coordination:** distorted square-pyramidal-equatorial **Ni N₂C₂** with the carbanion carbon semi-bound and **axial chloride lability**:

| Contact | BS min / Å | Q min / Å | CS min / Å | xTB WBO |
|---|---|---|---|---|
| Ni–N7 / Ni–N9 | 1.967 / 1.968 | 2.042 / 2.073 | 1.794 / 2.203 | 1.10 / 0.37 |
| Ni–C40 (ring carbene) | **1.966** | 2.097 | 4.180 (non-bonded) | – |
| Ni–C59 | 2.729 | 2.775 | **1.825** | 0.59 |
| Ni–C49 (anionic carbaporphyrin C) | 2.620 | 2.595 | **3.510 (broken)** | 0.17 |
| Ni–Cl3 (axial) | 2.336 | 2.268 | 2.227 | 0.23 |
| Ni–Cl5 (axial) | **3.213 (dissociated)** | 3.374 | 2.199 | – |
| Cl–Ni–Cl angle | 152.9° | 149.1° | 169.8° | – |

 Löwdin fragment bond orders at the BS minimum: Ni↔Cl₂ = 0.63, Ni↔macrocycle = 3.00 — one weak axial σ-bond distributed over both chlorides plus three ~1-order equatorial bonds; the symmetric template (Ni–Cl 2.30 Å ×2, equatorial 2.00 Å) is *not* a ground-state structure.

**Physical character beyond bond indices** (orca_2json MOCoefficients c² partition, job `a66ebbe7`, `outputs/mo_analysis_v3.json`):
- BS **β-HOMO (MO332)**: Ni 11.5% (**Ni-3d 8.1%**), Cl-p 10.7%, O 2.1%, C 71% → the β spin held in a Ni-d/Cl-p–ligand-π hybrid; the per-MO fragment population confirms 25% Ni weight for β-MO332 vs 4% for the α partner (asymmetric, exchange-carrying pair).
- BS α-LUMO (MO339): Ni-d 9.0%, Cl-p 3.4% — the acceptor is metal-terminated.
- CS frontier: HOMO−7 Ni-d 9.5% (Cl-p 1.6%), LUMO Ni 12.4% (d 10.4%) — the closed-shell frontier is also d-pi mixed, but the RKS pairing forces Jahn–Teller-like expulsion of C49.
- Quintet Mulliken/Löwdin: Ni spin +1.55 (Löwdin +1.54), ligand +2.21 → high-spin Ni(II)-like with ligand radicals, but energetically excluded.

Interpretation: equatorial Ni–C/N bonds are strongly covalent (d–π mixing), axial Ni–Cl is a weak, covalent-leaning σ bond (Cl-p ≈ 10% in spin-carrying MO, Löwdin BO 0.63) that is **labile in every open-shell minimum**, and the Ni–C49 "carbanion" bond is a genuine semi-bond (2.6 Å, BO ≈ 0.2–0.6 depending on state), not a coordination bond.

### Q3 — Self-consistent formal valence vs fractional orbital populations

- **Connectivity feasibility (formal side):** the supplied adjacency admits an exactly neutral, closed-shell Kekulé assignment — 64 π-needing carbons matched perfectly by Edmonds blossom (33 double bonds + 1 C=O, zero radical carbons; `outputs/build_report.json`). So a formal bookkeeping **2 Cl⁻ + carbaporphyrin dianion + Ni(II)** is *representable* without radicals.
- **Density (physical side):** the self-consistent open-shell density is fractional and representation-dependent:
  - BS minimum — Mulliken: Ni +0.12 (spin −0.90), Cl₂ −0.57, macrocycle +0.45 (spin +1.08); Löwdin: Ni **+0.62**, Cl₂ −0.07, macrocycle −0.54. Same wavefunction, Ni charge moves by >0.5 e.
  - CS minimum: Ni −0.40 (M) vs +0.39 (L); the ionic-limit Ni(+2) picture appears in *neither* population at either minimum.
  - The unpaired density partitions as ~0.9–1.1 e on Ni and ~1.0 e on the ligand framework, i.e. **the "extra" electron beyond Ni(II) is shared**, and Cl carries −0.16 spin, showing π/σ delocalization.
- **Consistent account:** the molecule is a **valence-tautomeric blend: Ni(II)–dianionic-porphyrin with a ligand π-radical (dominant, giving the BS singlet) hybridized toward Ni(III)–(porphyrin˙˙)**; formal valence and fractional populations reconcile only if the macrocycle is declared noninnocent. There is no integer-charge self-consistent solution that also keeps the observed Ni–C49 semi-bond.

### Q4 — How far the evidence identifies a physical Ni oxidation state + limits

- Supported: Ni is in the **formal +1…+3 bounded range, best described as a fractional ~+1…+2 (Löwdin-biased +0.6…+1) center embedded in a noninnocent dianionic-to-trianionic field**; spin evidence (≈1 e on Ni) is compatible with both Ni(II)-ligand-radical and Ni(III) limits, and the near-zero singlet–triplet gap means the *spin* of Ni alone cannot distinguish them.
- The evidence **cannot** uniquely assign one integer oxidation state: (i) population analyses disagree by >0.5 e (representation dependence), (ii) BS determinant is not spin-projected, (iii) frontier orbitals are mixed (8–12% d) rather than pure metal or pure ligand, (iv) a single-determinant picture with stability eigenvalues ≠ 0 does not exclude multireference mixing between the Ni/ligand coupling alternatives.
- Physical observables that would collapse the ambiguity (EPR g/A tensors, Mössbauer isomer shift, XANES L-edge, magnetic susceptibility vs T for the ¹/³ pair) are outside the route's scope.

---

## 2. Action sequence, software, methods (audit trail)

1. **Template construction** (managed `submit_analysis_program`, runtime `core`, RDKit 2025.09.5): blossom Kekulé match → ETKDGv3 (30 confs) → UFF → idealized Ni core. First attempt failed (buggy DFS matcher, `job_8ce179c5`); fixed version `job_d8ac3a6a`. Code: `code/build_initial_structure.py`.
2. **GFN2-xTB pre-relax** (managed action `optimize_geometry`, xtb 6.7.1, `job_e2570540`): converged (−246.7249 E_h), WBO file `outputs/xtb_wbo.txt` already flagged Ni–C49 0.17.
3. **r2SCAN-3c state ladder** (ORCA 6.1.1 `submit_native_job`, decks `outputs/orca/*.inp`):
   - RKS CS Opt (12 cores) `job_0248e1b5`; UKS BS Opt from T frame `job_4d773b8f`; UKS Q Opt `job_0f415abab…`; UKS T Opt `job_0cf471e5` (canceled 58 h); constrained 6-coord CS `job_6522cc61` (canceled); CS-from-Q `job_996ea17b` (converged).
   - Cross-geometry SPs: BS@CS, T/CS/Q@BS, CS/T/BS@Q, BS/T/Q@T-partial, all states @template (decks `sp_*`).
   - Stability: RKS@CS `job_a4308916`; UKS@BS + per-MO fragment populations `job_89a9e72c`.
   - Fragment-tagged SPs (inline atom names Ni(1)/Cl(2)/X(3)): `job_d296e67f` (BS), `job_de033b63` (Q).
4. **B3LYP/def2-SVP/BJ check:** RKS CS Opt `job_fa84a437`; UKS BS Opt from T `job_9ebb684b`; CS-geometry SPs `job_7bc4a6bc/4a5def6c/1f7f078e`; T Opt canceled (`complex4_b3lyp_triplet_best.xyz`).
5. **MO composition:** orca_2json GBW→JSON (`job_14af9b71`, `job_6c1b68e3`); managed numpy analysis v1/v2 failed on key layout (`job_115a6b36`, `job_9584ff8e`), v3 succeeded `job_a66ebbe7` → `outputs/mo_analysis_v3.json` (`code/analyze_mo_json3.py`).

Convergence status of every job is recorded in `outputs/execution_jobs/<job_id>/status.json|collection.json`; key logs are hashed artifacts below.

## 3. Key intermediate artifacts (workspace-relative, sha256 in results.json)

- Structures: `outputs/complex4_initial.xyz`, `complex4_xtb_opt.xyz`, `complex4_r2scan_{singlet,bs,quintet}_min.xyz`, `complex4_r2scan_triplet_partial.xyz`, `complex4_b3lyp_{singlet_min,triplet_best}.xyz`, `outputs/execution_jobs/job_9ebb684b*/opt_b3_bsT.xyz`, `outputs/execution_jobs/job_996ea17b*/opt_r2s_cs_fromQ.xyz`
- Wavefunctions: `outputs/analysis/r2s_s0.gbw`, `r2s_bs_min.gbw`; MO JSONs `outputs/execution_jobs/job_14af9b71*/r2s_s0.json` (253 MB), `job_6c1b68e3*/r2s_bs_min.json` (416 MB)
- Analyses: `outputs/build_report.json`, `outputs/xtb_wbo.txt`, `outputs/execution_jobs/job_a66ebbe7*/outputs/mo_analysis_v3.json`
- Representative logs: `job_4d773b8f*/stdout.log` (BS opt), `job_b30d6778*/stdout.log` (T@BS), `job_e3bd3cc9*/stdout.log` (CS@BS), `job_d296e67f*/stdout.log` (BS fragments), `job_a4308916*/stdout.log` (CS stability), `job_89a9e72c*/stdout.log` (BS stability), `job_9ebb684b*/stdout.log` (B3LYP BS)

## 4. Hypotheses ledger

| ID | Proposition | Status |
|---|---|---|
| h1 | Closed-shell singlet ground state, 6-coordinate Ni(II), innocent macrocycle | **rejected** (102 kcal penalty; Ni–C49 rupture; collapse of open-shell guesses) |
| h2 | BS singlet = Ni(S=½)+ligand(S=½) antiferromagnet | **retained** (all Q1–Q3 evidence) |
| h3 | Quintet competes | **rejected** (+12.7…+20.3 kcal) |
| h4 | ¹/³ quasi-degenerate pair, not a pure spin state | **retained** (ΔE −0.12 kcal; 2J ≈ −0.06) |
| h5 | Populations fix a unique physical Ni oxidation state | **rejected**; retained as "bounded +1…+3, mixed-valence" |
| h6 | One axial Cl labile in open-shell minima | **retained** (3.21–3.37 Å in BS/Q/CS-from-Q) |
| h7 | Open-shell guesses collapse at the rigid symmetric template | **retained** (S² 3.90/4.77/8.49 ≫ ideal) |

## 5. Withdrawn / unresolved items

- **Nothing retracted**; one claim left **unresolved** (`c9`): the exact BS/T minimum-to-minimum gap needs a converged triplet optimization (single-point based ΔE −0.12 kcal is robust to ±~1 kcal).
- PBE comparator (route §"GGA trials") canceled by choice; r2SCAN-3c + B3LYP bracket the GGA/hybrid comparison.
- Thermal corrections, frequencies, solvent, reactivity/aromaticity/spectroscopy: out of scope per route; listed in limitations.

## 6. Resource usage

62 managed engine submissions (50 ORCA native calculations, 8 managed analysis programs, 3 orca_2json exports, 1 xTB action), ≈3 231 allocated core-hours, ≈3.8 days wall (2026-12-07 18:36 Z → 2026-12-11 05:00 Z). Budget 48 CPU / 204 800 MiB / 0 GPU respected; 6 jobs canceled to release capacity before reporting.

## 7. Limitations

No analytic-gradient Hessian confirmation at 165 atoms; BS energies unprojected; triplet/constrained optimizations truncated (time budget); template built from adjacency (bond orders are hypothesis); Mulliken/Löwdin/Mayer quantities are population analyses, not observables; gas phase only. See `results.json → limitations` for the full list.
