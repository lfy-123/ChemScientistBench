# Case 03 — Competition in the formation of constitutional isomers P1/P2/P3 from siloxy cyclopropene S

**System.** Siloxy cyclopropene S + methanol (3.0 equiv) + TMSCl (5 mol %) in CH2Cl2 at room temperature, acidic conditions, giving three methyl-ether constitutional isomers that differ only in which ring carbon (C5/CF2H, C9/Ph, C16/H) receives the methoxy group.

**All numbers below are computed results** from managed ORCA 6.1.1 native jobs: ωB97X-D3/def2-SVP(def2/J), SMD(CH2Cl2), 298.15 K, 1 M standard state, unscaled frequencies (ORCA quasi-RRHO default). Hartree→kcal/mol via 627.509474. Every value is transcribed from the archived logs listed in `report/results.json` (`evidence[]`) and combined only in managed analysis jobs (`code/final_analysis.py` v2 → `report/analysis_summary.json`, `report/summary_table.csv`; `code/selectivity.py` → `report/selectivity.json`; `code/ts_gaps.py` → `report/ts_gaps.json`).

---

## 1. Activation model and reaction evidence for each C–O connectivity

Model (authorized method input `computational_route.md`, tested here): acid activation of S generates the localized cyclopropenium cation **CPplus** (C10H7F2+) plus the siloxy leaving fragment (tracked as PhMe2SiOH); methanol then adds through a **face-specific encounter complex cplx_j (+1)** to a **transition state TS_j (+1)** and forms the **oxonium ox_j (+1)**, which is deprotonated (auxiliary proton inventory: HCl/Cl⁻ and MeOH/MeOH2⁺) to neutral **Pn**. Proton inventory is closed: CPplus + MeOH → ox_j; ox_j + base → Pn + conjugate acid; silicon fate balanced by silanol in the overall reaction S + MeOH → Pn + PhMe2SiOH.

Definition of the activation energy for channel *j*:
**ΔG‡_j = G(TS_j) − G(cplx_j)** (face-specific encounter reference), with the common-reference variant **ΔG‡_j,free = G(TS_j) − [G(CPplus) + G(MeOH)]** (all channels share it, so TS-to-TS differences are reference-independent) and the effective variant **ΔG‡_j,eff = G(TS_j) − min_k G(cplx_k)** (lowest encounter complex = cplx_b, G = −699.58404163 Eh).

| channel | attack site | product | TS E (Eh) | TS G (Eh) | ν_imag (cm⁻¹) | d(C–O) in TS (Å) | ΔE‡ vs cplx (kcal/mol) | **ΔG‡ vs cplx (kcal/mol)** | ΔG‡_free (1 M ions) | ΔG‡_eff (global cplx) |
|---|---|---|---|---|---|---|---|---|---|---|
| a | **C5** (CF2H carbon) | **P2** | −699.734989 | −699.576451 | **−251.0** (C5-O: C5 z −0.47, O z +0.30) | 1.877 | 2.54 | **4.67** | 7.60 | 4.76 |
| b | **C9** (Ph carbon) | **P1** | −699.723315 | −699.565887 | **−238.8** (C9-O: C9 (−0.10,−0.39,−0.41), O (+0.05,+0.25,+0.34)) | 1.784 | 9.28 | **11.39** | 14.23 | 11.39 |
| c | **C16** (=CH) | **P3** | −699.733000 | −699.575366 | **−223.6** (C16-O: C16 z +0.49, O z −0.41) | 1.893 | 0.95 | **2.48** | 8.28 | 5.44 |

Each TS is a converged `OptTS` saddle (eigenvector-following with active atoms {C, O19}, initial `Calc_Hess`) with **exactly one imaginary frequency**, and that mode is the C–O-forming coordinate at the labeled carbon (displacement vectors quoted above, taken from the final normal-mode block). **No barrierless assignment is used for any channel** (see §5, retraction).

**Endpoint-connection evidence (IRC-equivalent).** No explicit IRC was run; instead each saddle is bracketed by constrained relaxed C–O scans and forced downhill relaxations:

- **P2/a:** scan2_a (2.95→1.90 Å) and scan3_a (1.90→1.30 Å) form a continuous relaxed profile: −699.73676 (2.95) → **−699.73892 (2.425, encounter well)** → −699.73712 (2.16) → −699.73501 (1.90 = TS_a ridge) → −699.73753 (1.54) → −699.71588 (1.30). Downhill relaxation from the far side (d = 1.30 Å) converges to a covalent C5–oxonium, d(C5–O) = **1.553 Å**, E = −699.737551 Eh — inside the ox_a basin (Δ 0.06 kcal/mol from the lowest ox_a conformer). Back side terminates in the cplx_a encounter minimum (O···C5 2.505 Å). → TS_a connects **cplx_a → ox_a → P2**.
- **P1/b:** scan_b (3.20→1.45 Å) profile from the log's RELAXED SURFACE SCAN RESULTS: −699.73768 (3.20) → **−699.73806 (3.04, encounter min = cplx_b)** → monotonic rise to **−699.72333 (1.768, maximum)** → −699.72118 (1.45); fine_b (1.927→1.609 Å) refines the maximum to 1.768–1.799 Å, coincident with converged TS_b. Downhill relaxations from 1.45 Å and 1.609 Å both retain a covalent C9–O bond (1.450 / 1.586 Å) and land in the ox_b basin (final `down_b2`: 0 imaginary, G = −699.56546 Eh vs ox_b avg −699.56663). → TS_b connects **cplx_b → ox_b → P1**.
- **P3/c:** scan2_c (2.95→1.90 Å) rises monotonically −699.73877 → −699.73300 (0.95 kcal), i.e. the C16 approach climbs toward TS_c with no pre-saddle; a free optimization started from the 2.95 Å ridge frame (attempted TS_c2) slid **back to the encounter basin** (E = −699.73893, one −44 cm⁻¹ soft mode), confirming the reactant-side connection cplx_c ↔ TS_c. On the product side scan3_c (1.90→1.45 Å) descends through −699.73638 (1.5625 Å) toward the covalent ox_c well (−699.73515 at the converged ox_c, d = 1.431 Å). → TS_c connects **cplx_c → ox_c → P3**.

**Deprotonation step (charged intermediates → neutral products), Boltzmann-averaged oxonium G:**

| oxonium | G_avg (Eh) | ΔG capture (1 M) vs CPplus+MeOH | ΔG deprot by MeOH → Pn + MeOH2⁺ | ΔG deprot by Cl⁻ → Pn + HCl |
|---|---|---|---|---|
| ox_a (→P2) | −699.577949 | +6.66 | +2.09 | −48.36 |
| ox_b (→P1) | −699.566628 | +13.77 | +1.34 | −49.12 |
| ox_c (→P3) | −699.575418 | +8.25 | +2.79 | −47.67 |

MeOH-promoted deprotonation is mildly endergonic (1–3 kcal/mol) and nearly isoenergetic across channels; chloride deprotonation is strongly exergonic but is an ion-pair quantity whose absolute value is dominated by the extrapolated solvation of isolated Cl⁻ in SMD(CH2Cl2) — charged-state numbers are kept separate from the neutral-product table below.

**Why each site reacts (computed electronic structure of CPplus):** Mulliken charges — **C5 +0.537 ≫ C16 +0.210 > C9 +0.187**. The C5 face additionally organizes a methanol **O–H···F(CF2H) pre-contact of 2.29 Å** in cplx_a, retained at 2.27 Å in TS_a; the C9 and C16 encounter complexes/TSs show no such contact (H···F ≥ 2.97 Å). C9 attack is disfavored by both electrophilicity and steric shielding by the phenyl substituent (TS_b is the tightest, d = 1.784 Å, yet highest in energy).

## 2. Activation-energy differences (definitions and subtraction orders)

Subtraction order is always `X_minus_Y = value(X) − value(Y)`; negative ⇒ X needs the smaller activation.

On the **common CPplus+MeOH reference** (= TS-to-TS gaps, reference-independent):

| quantity | definition | value (kcal/mol) |
|---|---|---|
| ΔΔG‡(P2−P3) | G(TS_a) − G(TS_c) | **−0.681** |
| ΔΔG‡(P2−P1) | G(TS_a) − G(TS_b) | **−6.629** |
| ΔΔG‡(P3−P1) | G(TS_c) − G(TS_b) | **−5.948** |

Referenced instead to **each channel's own encounter complex** (ΔG‡_j − ΔG‡_k):

| quantity | value (kcal/mol) |
|---|---|
| ΔΔG‡(P2−P3) vs own cplx | +2.194 |
| ΔΔG‡(P2−P1) vs own cplx | −6.722 |
| ΔΔG‡(P3−P1) vs own cplx | −8.916 |

The two framings differ because the face-specific encounter complexes are not isoenergetic (G: cplx_b −699.58404 < cplx_a −699.58389 < cplx_c −699.57931 Eh); since all three channels share the same CPplus + MeOH source, the **TS-to-TS numbers are the operative selectivity determinants** (Curtin–Hamwing). The gap deciding P2 vs P3, 0.681 kcal/mol, corresponds to an initial kinetic ratio P2:P3 ≈ **3.2:1** at 298.15 K; P2:P1 ≈ 7×10⁴.

## 3. Neutral-product Gibbs energies (comparable set, separate from charged states)

Conformer search: three DFT-verified conformers per product (Opt Freq, 0 imaginary each), Boltzmann-averaged G at 298.15 K (spread ≤ 1.1 kcal/mol; weights in `report/analysis_summary.json`).

| species | G_main (Eh) | G_Boltzmann (Eh) | lowest conformer (Eh) |
|---|---|---|---|
| **P1** (MeOH at C9) | −699.169135 | **−699.170079** | −699.170510 |
| **P2** (MeOH at C5) | −699.180192 | **−699.180194** | −699.180404 |
| **P3** (MeOH at C16) | −699.176523 | **−699.176554** | −699.176667 |

Full stability ordering (most → least stable): **P2 > P3 > P1**, robust to conformational averaging and to the electronic-energy comparison (P2 is also lowest in E_avg).

| difference (subtraction order) | Boltzmann-avg G (kcal/mol) | main-conformer G (kcal/mol) |
|---|---|---|
| G(P2) − G(P3) | **−2.284** | −2.302 |
| G(P1) − G(P2) | **+6.347** | +6.938 |
| G(P1) − G(P3) | **+4.063** | +4.636 |

Atom-balanced overall formations S + MeOH → Pn + PhMe2SiOH (neutral set; HCl is catalytic): ΔG(P2) = **−3.54**, ΔG(P3) = **−1.26**, ΔG(P1) = **+2.81** kcal/mol — same ordering, all channels close to thermoneutral, P2 most exergonic. The charged formation-state quantities (cplx/TS/oxonium/Cl⁻/MeOH2⁺) are tabulated in §1 and never mixed into these product stabilities.

## 4. Do formation preference and stability agree? Isomer redistribution

**Yes — both criteria favor P2.**

- Kinetic (activation): lowest TS is TS_a (P2), then TS_c (P3), with TS_b (P1) 6.6–6.7 kcal/mol higher; predicted initial ratio P2 : P3 : P1 ≈ **76 : 24 : ~0**.
- Thermodynamic (neutral product G): **P2 lowest**, by 2.28 (vs P3) and 6.35 (vs P1) kcal/mol.

Because P3 is both the second-choice kinetic product and the second-most stable isomer, and P1 is last by both measures, the computed energies support a redistribution direction **P3 → P2** and **P1 → P2/P3**, i.e. acid-mediated isomer exchange, if operative, can only reinforce the kinetic preference (a hypothetical interconverting equilibrium would sit at ≈ 97.9 % P2, 2.1 % P3 — computed Boltzmann fractions in `report/selectivity.json`). There is no computed scenario in which redistribution favors P1.

**Explicit boundary:** we did **not** compute any isomer-exchange transition states (degenerate methanol transfer or retro-Michael/Michael pairs), therefore no exchange rates, time courses, or reached equilibrium concentrations are claimed here; the redistribution statement is purely the direction implied by the computed free energies.

## 5. Mechanistic synthesis and caveats

- The channel that "looks barrierless on the raw first-pass scan" claim was **retracted**: an early parse of trajectory gradient energies for scan_b suggested barrierless C9 capture; re-reading the log's RELAXED SURFACE SCAN RESULTS (Actual Energy) shows a real ~9 kcal/mol barrier on the C9 path, now corroborated by the converged TS_b. C5 (P2) and C16 (P3) are the facile channels (barriers 2.5–4.7 kcal/mol above their encounter complexes); **C9 (P1) is effectively shut at room temperature** on this surface.
- P2 vs P3 is the only genuinely competitive pair (0.68 kcal/mol TS gap — within typical sensitivity to basis set at def2-SVP; a def2-TZVP re-evaluation could invert it), consistent with co-formation of P2 and P3 in the experimental mixture with P2 dominant, while P1 requires the different connectivity that our energetics disfavor at every stage (least electrophilic carbon, no stabilizing H-bond pre-organization, highest capture and deprotonation-endpoint costs except in the ion-pair metric).
- Remaining unresolved items are listed in `report/results.json` under `unresolved` (exchange kinetics, explicit TMSCl/Cl⁻-assisted capture, basis-set sensitivity of the P2/P3 gap, soft modes in the loose encounter complexes).

### File map
- Schemas/results: `report/results.json` (this directory), `report/analysis_summary.json`, `report/summary_table.csv`, `report/selectivity.json`, `report/ts_gaps.json`
- ORCA decks: `code/orca/*` (stage A), `outputs/decks2/*` (encounter/TS/scan), `outputs/decks3/*` (conformers), `outputs/decks4/*` (Cl⁻ freq, MeOH2⁺), `outputs/decks5/*` (TS refinements, continuation scans, downhill relaxations)
- Logs (one directory per job, `stdout.log` = full ORCA output): `outputs/execution_jobs/job_*/`
- Retained converged geometries: `outputs/report_geoms/*.xyz`, `outputs/final_geoms_TS_{a,b,c}.xyz`
