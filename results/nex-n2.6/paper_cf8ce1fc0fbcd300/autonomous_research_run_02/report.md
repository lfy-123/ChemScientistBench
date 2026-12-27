# Case 03 — Methanol functionalization of siloxy cyclopropene S: origin of P1/P2/P3

**Scope.** Competition among the three constitutional isomers **P1 / P2 / P3** formed when
**S** (1-(difluoromethyl)-1-(dimethylphenylsiloxy)-3-phenylcycloprop-2-ene, C₁₈H₁₈F₂OSi) reacts with
**MeOH (3.0 equiv)** catalyzed by **TMSCl (5 mol%)** in **dichloromethane at room temperature** under
acidic conditions. Only the **methanol-functionalization stage** is investigated (C–O bond formation and
the immediately preceding/following proton transfers); no experimental product ranking was supplied, and
acid concentration / proton activity are unspecified, so the acid pool is modelled by isolated
MeOH₂⁺/HCl reference states.

---

## 1. Computational models

| model | use | details |
|---|---|---|
| **M1** | all minima (S, S–H⁺, I⁺, ox_P1H⁺/ox_P2H⁺/ox_P3H⁺, P1, P2, P3, PhMe₂SiOH, MeOH, MeOH₂⁺, HCl, TMSCl, TMSOMe) | ORCA 6.1.1, ωB97X-D3/def2-TZVP, SMD(CH₂Cl₂), Opt+Freq, TightSCF/RIJCOSX, 298.15 K |
| **M2** | C···O attack profiles | ωB97X-D3/def2-SVP, SMD(CH₂Cl₂), constrained relaxed scans d(C_k···O) = 2.60→1.50 Å (12 steps) on the I⁺···MeOH complex (charge +1), with matching def2-SVP single-point references for separated I⁺ (−584.11919564 Eₕ) and MeOH (−115.60365340 Eₕ); reference sum −699.72284904 Eₕ |
| **M3** | conformer generation | CREST / GFN2-xTB + ALPB(CH₂Cl₂); conformers within ~2 kcal/mol re-optimized at M1 (max 3 per species) |

**Standard state.** Ideal-gas 1 atm entropies shifted to **1 M**: RT ln(24.466) = **1.8943 kcal/mol per
species** at 298.15 K. Isomer *differences* (P1−P2, P2−P3, P1−P3) are independent of this shift; association
(2→1) profiles are 1.89 kcal/mol lower at 1 M, dissociation (1→2) 1.89 kcal/mol higher. The shift is applied
explicitly in the thermochemical metrics (`dG_ionization`, `dG_deprotonation_*`) and stated separately for the
scan profiles.

---

## 2. Mechanism and proton inventory (activation model)

1. **Acid generation (upstream):** TMSCl + MeOH ⇌ TMSOMe + HCl, ΔG = **+3.89 kcal/mol** (mildly endergonic →
   small steady-state [HCl], consistent with a weakly acidic, water-free medium).
2. **O-protonation of the siloxy group:** S + MeOH₂⁺ → S–H⁺ + MeOH, ΔG = **−6.27 kcal/mol**
   (`dG_protonation`).
3. **Ionization of the C5–O bond:** S–H⁺ → **I⁺** (cyclopropenyl cation, C₁₀H₇F₂⁺) + PhMe₂SiOH,
   ΔG = **−12.49 kcal/mol** at 1 M (`dG_ionization`; exergonic → the free cation is accessible).
4. **Methanol attack** on I⁺ at **C5 → ox_P2H⁺**, **C9 → ox_P1H⁺**, **C16 → ox_P3H⁺** (Section 3). No proton
   transfer occurs here; the attacking methanol carries its own hydroxyl proton.
5. **Deprotonation** by a second MeOH: ox_P_kH⁺ + MeOH → P_k + MeOH₂⁺, ΔG = **+3.47 (P2) / +4.59 (P1) /
   +6.20 (P3) kcal/mol** (`dG_deprotonation_*`), returning a proton to the solvent pool.

**Proton inventory.** The net reaction S + MeOH → P_k + PhMe₂SiOH is proton-balanced (C₁₉H₂₂F₂O₂Si on both
sides). One catalytic proton is transferred from the acid pool onto the siloxy oxygen and leaves *inside* the
silanol byproduct (step 3); it is regenerated when TMSCl silylates the silanol (releasing HCl). The oxonium
proton of step 4 (from the attacking MeOH's OH) is handed to the solvent pool in step 5. Thus **one proton
shuttles through the silanol and one through the methanol/methyloxonium pair per turnover; no proton is
consumed**. The proton that ends up in PhMe₂SiOH is returned by TMSCl-mediated silylation.

All optimized minima are true minima (no imaginary frequencies; the two exceptions noted in
`evidence` — PhMe₂SiOH_c0 (−23.7 cm⁻¹) and TMSOMe (−47.4 cm⁻¹, methyl torsions) — are **not** the conformers
used: the lowest-Gibbs PhMe₂SiOH_c1 and the re-optimized TMSOMe_min are genuine minima). Heavy-atom
connectivities of S, P1, P2, P3 (vs `data/molecules.json`) and of I⁺, ox_P2H⁺, PhMe₂SiOH (vs the mapped
build SMILES) were verified computationally (`outputs/geometry_validation.json`: 7/7 match).

---

## 3. Pathway energies for each C–O connectivity (methanol attack on I⁺)

Relaxed-scan profiles ΔE(d) = E(complex at d) − E(I⁺) − E(MeOH), ωB97X-D3/def2-SVP/SMD, electronic energy
(`outputs/attack_profiles.json`; endpoint connectivities verified — each 1.5 Å endpoint has O bonded to the
intended carbon only).

| d(C···O) Å | C5 (→P2) | C9 (→P1) | C16 (→P3) |
|---:|---:|---:|---:|
| 2.6 | −10.06 | −8.51 | −9.00 |
| 2.5 | **−10.16** (min) | −7.77 | −8.16 |
| 2.3 | −9.72 | −0.09 | −2.39 |
| 2.1 | −8.52 | +10.46 | +14.40 |
| 1.9 | −7.64 (shoulder max) | **+35.45** (max) | **+37.03** (max) |
| 1.7 | −8.35 | −1.33 | −6.68 |
| 1.5 | −8.92 (oxonium) | −1.63 (oxonium) | −7.84 (oxonium) |

**Activation requirement per connectivity** (maximum of the profile relative to separated I⁺ + MeOH):

- **C5–O (→P2): ≈ 0 kcal/mol — barrierless.** The whole profile lies below the reactants (deepest −10.16,
  highest point −7.64 kcal/mol); capture is diffusion/encounter-controlled and the subsequent C–O bond
  formation has only a submerged shoulder.
- **C9–O (→P1): +35.45 kcal/mol** (`dGts_attack_C9`) — a genuine barrier on this coordinate; the oxonium well
  is shallow (−1.6 kcal/mol).
- **C16–O (→P3): +37.03 kcal/mol** (`dGts_attack_C16`) — similar high barrier; oxonium well −7.84 kcal/mol.

These are **upper bounds along the defined ring-normal approach coordinate** (each scan point inherits the
previous point's MeOH orientation). Unconstrained OptTS refinements started at the C9/C16 scan maxima ran to
stationary points whose single imaginary modes (−250.4 / −259.7 cm⁻¹) are dominated by CHF₂-group motion
(CHF₂ carbon amplitude 8.0 vs ≤0.41 for every other atom; C5–CHF₂ intact at 1.486/1.497 Å) rather than by
clean C–O formation — so no channel-specific **Gibbs** barriers from full TS optimization are claimed, and the
scan values are adopted as the computed activation requirements (see `unresolved`).

**Mechanistic reading.** The cation I⁺ is most safely intercepted at C5 — the carbon already bearing the
strongly σ-withdrawing CHF₂ group — where attack both avoids steric congestion (Ph at C9) and gives the
oxonium leading to the most stable neutral product. Attack at the Ph-bearing C9 is both sterically and
electronically disfavored (the scan climbs to +35 kcal/mol and its oxonium is nearly thermoneutral), and
attack at C16 behaves similarly (+37 kcal/mol).

---

## 4. Channel comparison (required differences, subtraction order stated)

On the common precursor I⁺ + MeOH (1 M reference):

- **P2/P3:** ΔΔG‡(P2 − P3) = ΔG‡(C5→P2) − ΔG‡(C16→P3) = 0 − 37.03 = **−37.03 kcal/mol**
  (`ddGts_P2_minus_P3`; negative ⇒ P2 channel lower).
- **P2/P1:** ΔΔG‡(P2 − P1) = ΔG‡(C5→P2) − ΔG‡(C9→P1) = 0 − 35.45 = **−35.45 kcal/mol**
  (`ddGts_P2_minus_P1`; negative ⇒ P2 channel lower).

Both differences are large and negative: the **C5→P2 connectivity requires by far the least activation**;
the P3 and P1 channels are kinetically suppressed (≈10⁻²⁶ and ≈10⁻²⁶ relative rates if read as ΔΔG‡ at
298 K — formally; see limitations — rates were not computed).

---

## 5. Neutral-product stability (required ordering and differences)

Comparable Gibbs energies (same level M1, same standard state; isomer differences shift-free):

| isomer | G (Eₕ, 1 atm, lowest conformer) | ΔG vs P2 (kcal/mol) |
|---|---:|---:|
| **P2** (OMe + CHF₂ on C5) | −699.962832 | 0.00 |
| **P3** (OMe on C16) | −699.958670 | **+2.612** (`dG_P2_minus_P3` = −2.612) |
| **P1** (OMe + Ph on C9) | −699.951465 | **+7.133** (`dG_P1_minus_P2`) |

- ΔG(P1 − P2) = **+7.133** kcal/mol
- ΔG(P2 − P3) = **−2.612** kcal/mol
- ΔG(P1 − P3) = **+4.521** kcal/mol

**Complete stability ordering: P2 (most stable) < P3 < P1 (least stable).**

Net reaction free energies S + MeOH → P_k + PhMe₂SiOH: **−2.51 (P2), +0.11 (P3), +4.63 (P1) kcal/mol**
(`dG_net_*`) — only the P2-forming functionalization is exergonic.

---

## 6. Does formation preference agree with stability?

**Yes — both criteria select P2.** The kinetically easiest connectivity (C5 attack, barrierless) leads to the
thermodynamically most stable isomer (P2 lowest in Gibbs energy; net reaction exergonic). The agreement is
chemically coherent: C5 carries the σ-withdrawing CHF₂ substituent, so (i) the developing oxonium/cationic
character in the attack TS is best stabilized when the CHF₂ group stays on the attacked center, and (ii) the
resulting cyclopropane (P2) has the CHF₂ group on the most substituted, OMe-bearing carbon.

**Redistribution direction.** If the isomers could interconvert (e.g., via reversible ring opening of the
cyclopropyl cation framework or retro-addition), the Gibbs-energy ladder P1 → P3 → P2 (downhill by 4.52 and
2.61 kcal/mol, respectively) would drive enrichment of **P2**. This is a thermodynamic statement only: **no
interconversion pathway, rate constant, or equilibrium constant was computed**, and the task supplies no
experimental ranking against which the computed preference can be checked.

---

## 7. Evidence index (all paths relative to the workspace root)

- Optimized geometries: `outputs/orca_final/*.xyz` (28 files; lowest-Gibbs conformers used: S_c0, Iplus_c0,
  P1_c0, P2_c0, P3_c0, S_Hplus_c0, PhMe2SiOH_c1, ox_Pkp_c0, TMSOMe_min).
- ORCA logs: `outputs/orca_logs/*.log` (33 files, incl. `dftscan_C5/C9/C16.log`, `sp_svp_Iplus/MeOH.log`,
  `TSref_C9/C16.log`).
- ORCA input decks: `outputs/dft_decks/*/input.inp`, `code/orca/*/input.inp`.
- Scan/attack analysis: `outputs/attack_profiles.json`; endpoint check `outputs/scan_endpoints.json`;
  connectivity validation `outputs/geometry_validation.json`; thermochemistry `outputs/thermo_parsed.json`;
  TS diagnostics `outputs/ts_validation.json`, `outputs/ts_analysis3.json`; xTB scouting
  `outputs/scan/profiles.json`.
- Managed execution: ORCA/CREST native jobs and `core`-runtime analysis jobs
  (e.g., job_60e05d83… thermo, job_389dcd0c… scans, job_ccd12c3a… geometry validation,
  job_d8b0a624… endpoint check, job_177f8146…/job_1c5b0dc6… TS analysis); submission keys retained in the
  job receipts under `outputs/execution_jobs/`.

## 8. Limitations and unresolved items

1. **Channel Gibbs barriers not from optimized TSs.** Unconstrained OptTS refinements from the C9/C16 scan
   maxima converged to stationary points with one imaginary mode each, but the modes are dominated by
   CHF₂-group motion — not clean C–O formation — so the reported C9/C16 activation requirements remain the
   relaxed-scan electronic barriers (upper bounds on the defined approach coordinate; true minimum-energy-path
   barriers could be lower, as the barrierless C5 channel shows).
2. Scan barriers carry no thermal/Gibbs correction (constrained geometries cannot be frequency-validated).
3. No rate constants or product-interconversion network were computed; kinetic statements are barrier-height
   comparisons only.
4. Continuum solvation (SMD), no explicit counterions (Cl⁻/TMS⁺) in the ionic steps; acid strength modelled by
   isolated MeOH₂⁺/HCl at 1 M (task gives no acid concentration or proton activity).
5. No experimental product ranking was provided, so the computed P2-preference is internally consistent but
   externally unchecked.
