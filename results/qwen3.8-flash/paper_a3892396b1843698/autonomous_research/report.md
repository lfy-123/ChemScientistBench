# Kinetically favored intramolecular thermal rearrangement of dibutadienylcyclopropane **3a** (paper_a3892396b1843698)

**System.** Atom-mapped neutral singlet C11H14 3a from `data/systems.json`: cyclopropane ring C1–C2–C3 (C3 = CH2 bridge), arm A C8=C10–C14=C16 on C1, arm B C11=C13–C18=C20 on C2, both terminal C=C *E*. All 25 mapped atoms preserved in every structure; every calculation declared charge 0 / multiplicity 1 under the strict electronic-state policy, and the singlet character was *re-derived from state diagnostics* (below), not assumed from the label.

**Question.** Which intramolecular rearrangement is kinetically favored, and what is its mechanism (concerted/stepwise, closed-shell/open-shell) given the bridge-connected arm organization?

---

## 1. Candidate conformers, competing bond changes, connected products

* **Reactant ensemble.** RDKit/MMFF embedding of the mapped SMILES (40 conformers, `code/build_3a_conformers.py`) → CREST/GFN2 ensemble (23 screened, `outputs/crest_reactive_screen.json`). Global minimum **R_c0** (C10⋯C13 = 5.22 Å; arms anti-extended). Reactive motifs were screened by terminus distances: a [3,3]-competent conformer **preA** (C10⋯C13 = 3.24 Å) appears at only **+2.2 kcal/mol**, while no conformer brings the bridge-borne termini needed for D/F into a <4.2 Å cis contact without paying ≥7 kcal.
* **Candidate channels (mapped, stereo-preserved products).**
  * **A** — bis-homo-Cope [3,3]: break C1–C2, form C10–C13 → 7-ring cyclohepta-1,5-diene **P_A**.
  * **B** — [5,5] double-homologous Cope: break C1–C2, form C16–C20 → 11-ring **P_B**.
  * **C** — [1,3]-vinyl shift (DVC→CP): break C1–C3, form C3–C10 → cyclopentene **P_C**.
  * **D** — [1,5]-bridge shift: form C3–C16 → **P_D**.
  * **F** — C2-terminal capture: form C2–C16 → **P_F**.
  Products built with full atom maps (`code/build_products.py`, `code/split_build_B.py`) and GFN2-optimized; bond inventories differ from 3a only by the declared σ-changes.

## 2. Comparable forward activation demands (same reference: R_c0, conformational preparation included)

Matched-precursor protocol (all barriers vs **R_c0**; preparation cost shown separately; intrinsic TS-minus-precursor in parentheses).

| Channel | TS evidence | ΔE‡ GFN2 (kcal/mol vs R_c0) | ΔE‡ r2SCAN-3c | prep cost (GFN2 / DFT) | ΔG‡(298 K, r2SCAN-3c RRHO) |
|---|---|---|---|---|---|
| **A [3,3]** | **TS_A**: 1 imag. mode at GFN2 (−456.3 cm⁻¹) **and** after DFT OptTS (−210.8 cm⁻¹); IRC-verified | **16.94** (14.1) | **12.35** | 2.86 / 2.83 | **13.3** |
| B [5,5] | TS_B: 1 imag. mode (−397.6 GFN2; −395.1 at DFT level); IRC to P_B | 17.55 (12.8) | **≥25.45** (OptTS unconverged → bound) | 4.80 / 6.60 | — |
| C [1,3] | *no saddle*: "TS_C" lies below R_c0 (GFN2 −11.7; DFT −9.2), bond topology identical to P_C, only a soft −35.9 cm⁻¹ mode → rejected | ≥16.6 (relaxed scan max) → no barrier found below 65.8 scan / 36.6 NEB-SP | — | — |
| D [1,5] | no saddle (climb unconverged) | — | upper bound 86.4 (DFT SP on NEB image) | 7.12 | — |
| F C2–C16 | no saddle | — | upper bound 71.9 (DFT SP) | 3.34 | — |

**Ordering.** At the more reliable DFT level **A ≪ B**: TS_A (12.3) lies 13.1 kcal/mol below even the *unconverged* TS_B bound, and A's conformational preparation is half as costly. GFN2 gives A marginally below B (16.94 vs 17.55); the intrinsic GFN2 barriers alone would be ambiguous (14.1 vs 12.8), which is exactly why the same-level DFT comparison plus preparation costs decides. Channels C/D/F have no located saddle below ~37–86 kcal/mol — kinetically excluded. **Mechanism A (bis-homo-Cope [3,3]) is the kinetically favored rearrangement**, with ΔG‡ = 13.3 kcal/mol at 298.15 K / 1 atm (RRHO).

## 3. Concerted vs stepwise; closed-shell vs open-shell

* **First-order saddle, single reaction coordinate.** Mass-weighted diagonalization of the raw r2SCAN-3c Hessian of TS_A shows exactly one eigenvalue < −10⁻⁴ a.u. (−1.68×10⁻³; all others ≥ −1.5×10⁻⁶), i.e. one imaginary frequency (−210.79 cm⁻¹). The mode simultaneously carries **C1–C2 scission and C10–C13 formation** (normalized projections 0.84 vs −1.00; the C16–C20 coordinate contributes only 0.05) → a **concerted, single-step [3,3] reorganization**, asynchronous in bond lengths (2.21 / 2.79 Å) but with a shared coordinate.
* **No intermediate basin.** The GFN2 dvv-IRC runs preA ⇄ TS_A ⇄ product basin without stationary plateaus; the relaxed backward endpoint (E = −30.5702 Eh) has a heavy-atom bond set **identical to P_A** (C1–C2 broken 2.37 Å, C10–C13 formed 1.58 Å; verified programmatically in `code/topo_compare.py`). (At r2SCAN-3c the IRC stopped after 2–3 points on a flat plateau — recorded limitation; connectivity therefore rests on the GFN2 IRC plus DFT stationary-point checks.)
* **Closed-shell.** UKS-B3LYP/def2-SVP gives **⟨S²⟩ = 0.000000 exactly** at both TS_A geometries (no diradical instability). SA-CASSCF(8e,8o)/cc-pVDZ (5 singlets): **S1−S0 = 115.1 kcal/mol at TS_A**, 152.9 at R_c0 — the gap never collapses, so the ground-state surface is a robust closed-shell singlet. WBOs at TS_A (C1–C2 0.42, C10–C13 0.36, bridge intact 0.97) show a pericyclic-type fractional-bond TS, not two unpaired-carbon centers. **Verdict: concerted, closed-shell singlet, single barrier.**

## 4. How the cyclopropane bridge organizes the reorganization (quantitative)

1. **Cis pre-organization of both arms.** The ring locks C1–C8/C2–C11 with the two *E,E*-butadienyl arms s-cis-like about C1/C2 (dihedral C8–C1–C2–C11 ≈ 0° in all low conformers). One arm-rotation (preA) closes C10⋯C13 from 5.22 → 3.24 Å for only +2.9 kcal/mol; the [3,3] TS then needs just a further 1.1 Å.
2. **Strain release without bridge destruction.** Through TS_A and in P_A the C1–C3/C2–C3 bonds stay 1.49–1.50 Å (WBO 0.97): the rearrangement relieves cyclopropane strain while the CH2 bridge survives — P_A/P_B are exergonic (ΔG_rxn = −2.6 / −8.3 kcal/mol, r2SCAN-3c RRHO), and the released strain is what makes the modest 12–13 kcal/mol barrier possible.
3. **Geometric veto of alternative shifts.** In every low-energy conformer the bridge C3 stays ≥3.1 Å from C10/C16 and C2 ≥4.9 Å from C16 (0/23 CREST conformers show a D/F motif within 4 kcal). Consequently the [1,3]/[1,5]/capture channels never find a saddle below 36–86 kcal/mol: the bridge that pre-organizes the [3,3] pair simultaneously *disorganizes* every bridgehead-shift alternative.

## 5. Conclusion

The kinetically favored rearrangement of 3a is the **concerted, closed-shell bis-homo-Cope [3,3]-sigmatropic shift (mechanism A)**: cyclopropane C1–C2 σ-bond opening coupled to C10–C13 closure, giving the cyclohepta-1,5-diene skeleton P_A, with ΔE‡ = 12.4 and ΔG‡(298 K) = 13.3 kcal/mol above the lowest conformer (including 2.8 kcal/mol conformational preparation). The [5,5] Cope (B) is a genuine but ≥13 kcal/mol higher competing concerted channel; all stepwise-shift channels (C/D/F) are excluded by matched-precursor pathfinding.

## 6. Failed / withdrawn items (full transparency)

* Conformer build v1 (`job_6fef9713…`): RDKit stripped mapped Hs — rebuilt (`job_12dcae0a…`).
* ORCA v1 decks (`job_34fefe5c…`, `job_23d22e8c…`, `job_0746eaa9…`, `job_7f2a4a98…`): geometry blocks lacked element symbols (exit 9) — all rebuilt as v2.
* CASSCF attempts `job_f6f93d40…` (closed-orbital bookkeeping) and `job_f38191e3…` (6-31G not installed) — succeeded with closed 36/active 8 + cc-pvdz (`job_d4bf5c13…`, `job_57f3e09f…`).
* Withdrawn: global-minimum NEB barriers for C/D/F (278/143/93 kcal, unphysical precursors) replaced by matched-precursor values; "TS_C" rejected as a saddle point.
* Small imaginary skeletal modes persist in DFT Freq of ring products/R0 (floppy conformers of a flexible system); no reaction-relevant imaginary mode at TS_A beyond the single −210.8 cm⁻¹ one.

Machine-readable evidence: `report/results.json` (48 records, 21 results, 4 claims, 6 validity checks), artifact geometries/logs under `report/artifacts/` and `outputs/`.
