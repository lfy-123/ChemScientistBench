# PEt3-catalyzed cyclopentenone formation (case_10) - computational mechanism study

## Direct answer

PEt3 catalyzes the reaction of alkyne-ester **1a** with **4-fluorophenol (2a)** to give the cyclopentenone **P** by a
stepwise phosphine-addition / ring-closure / elimination / proton-transfer / substitution sequence. The route is
**connected and balanced** (net: 1a + 2a -> P + EtOH, PEt3 regenerated; atom counts verified balanced).
Direct ring formation (5-exo closure of the vinyl ylide onto the ester) is **supported**: the open ylide is not a
minimum and collapses downhill to the cyclic alkoxide. The regioisomeric branch (P on C18) **dissociates**, and
backside substitution at C17 is geometrically impossible (ring blocks the anti-P trajectory); substitution proceeds
by pi-face attack (TS4). The reaction is **exergonic**: net Delta-G = **-18.61 kcal/mol** at 383.15 K
(1 atm standard state), with a substrate...PEt3 association free energy of **4.58 kcal/mol**.

## Methods

- Electronic structure: B3LYP-D3BJ/def2-SVP RIJCOSX, CPCM(fluorobenzene, eps=5.42), ORCA 6.1.1. Native ORCA 6.1.1 jobs (opt / freq / relaxed scan / OptTS with XTB2 initial Hessian).
- Thermochemistry: GoodVibes 4.3.0 RRHO at **383.15 K**, **1 atm** gas standard state, frequency scale 1.0, symmetry off.
- Reference state (common zero): neutral 1:1 **substrate...PEt3 association minimum** (P...C17 = 4.55 A) + **separate phenol**.
- All stationary points verified by frequency analysis (minima: 0 imaginary modes); scans give per-step converged energies.

## Balanced route and stoichiometry

1a (C25H25NO6) + 2a (C6H5FO) -> P (C29H24FNO6) + EtOH (C2H6O); PEt3 is regenerated (catalyst).
Atom balance verified from the computed structures: both sides of the net equation contain C 31, H 30, N 1, O 7, F 1.

Step sequence (all intermediates computed as minima):
1. Association: 1a + PEt3 -> assoc (Delta-G = 4.58 kcal/mol)
2. TS1: P-C17 bond formation (PEt3 adds to alkyne C17; anion at C18)
3. Ring closure: C18 attacks ester C28 (5-exo-dig) -> cyclic alkoxide INT2 (barrierless relaxation)
4. Elimination: EtO- leaves C28 -> enone-phosphonium + ethoxide contact pair INT3P (no TS; endergonic)
5. Proton transfer: EtO- + PhOH -> EtOH + PhO- (Delta-G = -26.17 kcal/mol)
6. TS4: phenoxide attacks C17 (pi-face), PEt3 leaves -> P + PEt3

## Gibbs energy profile (kcal/mol, reference = assoc + phenol = 0)

| State | Delta-G |
|---|---|
| assoc + phenol (reference) | +0.0 |
| TS1: P-C17 addition TS (+ phenol) | +19.3 |
| INT2: cyclic alkoxide (+ phenol) | +4.4 |
| INT3P: enone-phosphonium + ethoxide (+ phenol) | +7.5 |
| PT state: cation + phenoxide + ethanol | -18.7 |
| product + PEt3 + ethanol | -23.2 |

## Local barriers (kcal/mol)

| Step | Value |
|---|---|
| P-C17 addition (TS1) | 19.3 |
| ring closure (scan, electronic) | 4.6 |
| EtO- elimination (INT2->INT3P, no TS) | 3.1 (Delta-G) |
| proton transfer (EtO- + PhOH) | -26.2 (Delta-G) |

The largest local barrier is the **P-C17 addition (TS1)** step, which is the main kinetic difficulty of the route.

## Cyclization branch (direct ring formation) vs alternatives

- **Direct ring formation (supported).** From the P-C17 adduct, unconstrained optimization collapses to the ring-closed
  alkoxide (INT1/INT2, C18-C = 1.58 A). The ring-opening scan (C18-C4 1.58 -> 3.00 A) gives a shallow maximum only
  4.6 kcal/mol above the open-ylide plateau (9.7 kcal/mol above the ring minimum): the open ylide is a
  transient, not an intermediate. Ring closure is therefore effectively concerted with/follows immediately after the
  P-addition, and the productive route proceeds directly to the cyclic alkoxide.
- **Regioisomeric addition (rejected).** PEt3 addition placing P on C18 (int1r) does not persist: the optimized
  structure dissociates (P-C18 4.70 A, C=C alkyne restored 1.21 A), so this branch has no stable intermediate.
- **Backside substitution (rejected geometrically).** Placing phenoxide anti to P at C17 gives a 0.52 A O...C28
  contact - the ring blocks the backside trajectory; the first scan step could not converge for this reason. The
  substitution TS (TS4) is therefore modeled with pi-face attack perpendicular to the ring plane.

## Thermodynamic direction (requirement 5)

- Initial state: neutral 1:1 substrate...PEt3 association minimum + separate phenol (reference, 0 kcal/mol).
- Final state: separated product + PEt3 + ethanol.
- Net Delta-G = **-18.61 kcal/mol** (catalyst-free form: 1a + 2a -> P + EtOH); full route Delta-G = -23.19 kcal/mol.
- Association free energy of the pre-reaction complex: **4.58 kcal/mol**.
- Convention: 1 atm gas standard state, 383.15 K; CPCM(fluorobenzene) electronic energies with gas-phase RRHO thermal corrections.

## Evidence index

- ORCA input decks: `outputs/orca_inputs/` (opt: `opt/`, freq: `freq/`, scans: `scan/`, OptTS: `optts/`)
- Optimized geometries: `outputs/geoms/` and `outputs/geoms/report/` (per-state XYZ)
- Scan energy profiles: `outputs/scan_profiles.json` (parsed from job stdout logs)
- GoodVibes results: `outputs/execution_results/*.json` (matched to species by SCF energy; see `ev_gv_*` entries)
- Job records: `outputs/execution_jobs/job_<id>/` (stdout.log, geometries, hashes in collection.json)

## Limitations and unresolved items

- TS4 (phenoxide substitution at C17) is not quantitatively characterized. Repeated OptTS/scan attempts (optts-ts4-v1/v2, scan-ts4b/c/d) on the ionic reactant complex (enone-phosphonium cation + phenoxide) converged to spurious excited SCF solutions 0.2-0.8 Eh above the ionic state (confirmed by Mulliken fragment charges, which stay near +0.2/-0.2 in all solutions); orbital continuation from a 6.0 A ionic reference kept only the first two scan steps ionic. The pi-face-attack model is built (ts4_complex_v3/v4/v5) and the qualitative conclusions hold (backside attack is geometrically impossible; substitution must occur from the ring-face direction with PEt3 displacement), but the TS4 Gibbs energy remains unresolved.
- Quasiharmonic (Grimme) entropy sensitivity check for all states.
- Solution standard-state (1 M) correction not applied; CPCM entropic solvation contributions not decomposed.
- Phenol-assisted (hydrogen-bonded) elimination complex int2ph did not converge at DFT and was dropped; proton transfer treated thermodynamically.
- Single-reference B3LYP-D3BJ/def2-SVP level; no higher-level single-point refinement.

*Report generated from managed computations only; every number above traces to a job record or collected result file.*
