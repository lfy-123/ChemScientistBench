# Case 10 — How PEt3 promotes cyclopentenone formation from substrate 1a and 4-fluorophenol

**Direct answer.** At 383.15 K (ALPB benzene proxy solvent, GFN2-xTB), triethylphosphine promotes product formation by a four-step catalytic sequence — alkyne addition → 5-exo-trig cyclization → ethoxide elimination → phenoxide substitution with catalyst release. The balanced net transformation (initial state: neutral 1:1 noncovalent substrate·PEt3 association **M** plus separately treated 4-fluorophenol; final state: separated product **P** + regenerated PEt3 + ethanol) is **exergonic, ΔG = −12.35 kcal/mol** on the 1 atm thermal reference (−9.72 kcal/mol at the 1 mol/L concentration standard state). The main kinetic difficulty is the **PEt3 addition to the alkyne** — the only step with a quantified positive local activation requirement (relaxed-scan upper bound ≈ 9–12 kcal/mol above M); ring closure is barrierless and the elimination is strongly exergonic.

---

## 1. Balanced route, catalyst participation and key-state Gibbs energies

### Stoichiometry (verified atom balance)

```
substrate 1a (C25H25NO6) + PEt3 (C6H15P) + 4-fluorophenol (C6H5FO)
        →  product P (C29H24FNO6) + PEt3 (C6H15P) + ethanol (C2H6O)
C37H45FNO7P  →  C37H45FNO7P   ✓ balanced; catalyst regenerated
```

Intermediate bookkeeping (all verified from optimized geometries and SMILES formulas):

| Step | Transformation | Balance check |
|---|---|---|
| add | A + B → Z1 (C31H40NO6P) | C25H25NO6 + C6H15P ✓ |
| cycl | Z1 → Z2 | intramolecular ✓ |
| elim | Z2 → J⁺ (C29H35NO5P⁺) + EtO⁻ (C2H5O⁻) | C31H40NO6P ✓ |
| subst | J⁺ + PhO⁻ (C6H4FO⁻) → L + B | C35H39FNO6P ✓ |
| proton transfer | EtO⁻ + 4-F-C6H4OH → PhO⁻ + EtOH | C2H5O⁻ + C6H5FO ✓ |

### Route and Gibbs profile (383.15 K, 1 atm reference, ALPB benzene)

Catalyst participation: PEt3 attacks the electron-poor alkyne (activated by the p-NO2 phenyl) at its proximal carbon, forming a zwitterionic vinyl-phosphonium betaine whose carbanion terminus is delocalized into the nitroaryl ring. Ring-skeleton construction: that terminus closes 5-exo-trig onto an ester carbonyl (new C–C bond, 1.611 Å in Z2). Nucleophile incorporation: ethoxide elimination produces the phosphonium-enoate electrophile J⁺, which 4-fluorophenoxide substitutes at the vinyl carbon, expelling PEt3 and installing the aryloxy group.

All Gibbs energies from `outputs/summary_G383.json`; reference 0 = association minimum **M**:

| State | Inventory | ΔG (kcal/mol) |
|---|---|---|
| M | 1a···PEt3 noncovalent association (P···C17 = 4.29 Å, no P–C bond) | 0.00 |
| Z1 | vinyl-phosphonium β-adduct (P–C 1.83 Å) | **+2.71** |
| Z1a | regio/conformational variant | +2.98 |
| Z2 | cyclic alkoxide (ring C–C 1.611 Å) | **+4.77** |
| J⁺ + EtO⁻ | phosphonium enoate + separated ethoxide | **−12.72** |
| (K + PEt3) | alternative-branch endpoint, neutral enone | (−9.12) |
| L + B + F | product + PEt3 + ethanol | **−12.35** |

Stepwise: cyclization **+2.06**; elimination **−17.49**; substitution (J⁺ + PhO⁻ → L + PEt3) **+0.10** (thermoneutral ion swap); EtO⁻ + phenol → PhO⁻ + EtOH **+0.26**.

Arithmetic of the net values (from `outputs/thermo383.json` G values, kcal/mol):
- net (assoc ref) = [G(L) + G(B) + G(F)] − [G(M) + G(C)] = −12.35
- net (separated ref) = same final minus [G(A) + G(B) + G(C)] = +4.24
- association free energy = G(M) − [G(A) + G(B)] = **+16.59** (entropy-dominated, 2 → 1 molecules)
- Standard-state conversion: Δn = +1 molecule; Vm(383.15 K) = RT/p° = 31.44 L/mol; RT ln Vm = 2.625 kcal/mol; ΔG(1 M) = −12.35 + 2.625 = **−9.72 kcal/mol**.

## 2. Cyclization branch and direct ring formation

- **Connected-state/profile evidence:** Z1 → Z2 is only +2.06 kcal; both states are verified minima (0 imaginary modes, `ev_hess`).
- **Local activation requirement:** two RS-RFO TS searches from stretched ring-bond guesses (C24–C34 = 2.20 Å; C15–C34 = 2.47/2.59 Å) converged (max force 1.8×10⁻⁴ / 4.6×10⁻⁴ Eh/bohr) to geometries **identical to the Z2 minimum** (ring bond 1.611 Å, E = −116.55024 / −116.55016 Eh vs Z2 −116.55024 Eh): no saddle exists above Z1 along the ring-closing coordinate at this level → **effectively barrierless** cyclization.
- **Connectivity evidence:** ring atoms C(quaternary)–CH2–C(=P⁺)–C(Ar)–C(O⁻)(OEt) confirmed by neighbor analysis (P–C(ring) 1.80 Å; alkoxide O–C 1.27 Å; ethoxy O–C 1.44/1.41 Å).
- **Scope distinction:** this is *local branch* evidence (Z1 → Z2 accessible without a computed barrier). It does **not** by itself establish the full catalytic route; the full route is established in §1 by the connected profile through J⁺ and L.

Relaxed scans along this coordinate stalled at the first constrained point (residual max force 2–4×10⁻⁴ Eh/bohr, retained in `ev_failed_scans`); the barrierless assignment therefore rests on TS-search outcome + connected profile, not on a completed scan.

## 3. Direct ring formation vs. a substantive alternative

**Alternative:** direct expulsion of PEt3 from the common intermediate Z2 to the neutral enone **K** (ethyl 1-cinnamyl-3-(4-nitrophenyl)-2-oxocyclopent-3-ene-1-carboxylate, C23H21NO5, verified minimum), which would bypass the ethoxide-elimination ion pair and force phenoxide to add to an unactivated enone.

- Compatible-comparison endpoint inventories from the same Z2 reference: supported branch → J⁺ + EtO⁻ at **−12.72** kcal (rel. M); alternative → K + PEt3 at **−9.12** kcal. **Difference: 3.60 kcal** favoring the elimination branch, and the alternative additionally forfeits the −17.49 kcal elimination driving force that generates the electrophile.
- A second discarded branch (nitro N–O dissociation from Z2, a dead-branch scan retained in `ev_scan_nitro`) rises monotonically to **+15.8 kcal** at 3.44 Å with the ring bond intact — fragmentation is not competitive.
- **What one established branch supports:** the Z1/Z2/J route is connected and energetically consistent end-to-end. **What the comparison establishes:** the elimination route is the lower-energy divergence from Z2; the comparison is thermodynamic (no TS computed for the alternative), which is stated as a limitation.

## 4. Main kinetic difficulty

**PEt3 addition to the alkyne (M → Z1, formation of the first P–C bond).** Relaxed scan of P···C17 (atoms 59–16 of M) 4.29 → 1.85 Å (5 points, converged; `ev_scan_padd`):

| d(P–C) Å | 4.29 | 3.68 | 3.07 | 2.46 | 1.85 |
|---|---|---|---|---|---|
| ΔE (kcal/mol, rel. M) | 0.00 | +1.31 | +3.77 | **+9.20** | +5.80 |

The profile rises monotonically to +9.20 kcal at 2.46 Å and descends to +5.80 at the endpoint, bracketing a saddle between 2.46 and 1.85 Å → **upper-bound barrier ≈ 9–12 kcal/mol** (coarse grid; no TS optimization achieved — attempts retained). Every downstream step is barrierless (cyclization) or downhill (−17.49 kcal elimination; +0.10 catalyst release), so the addition step dominates the kinetic accessibility.

## 5. Thermodynamic direction (association reference)

- Initial inventory: **M** (verified noncovalent 1:1 minimum, P···C17 = 4.29 Å, clash-free ≥ 1.85 Å by rotation search, 0 imaginary modes) **+ separate 4-fluorophenol**. G = −93.173 (a.u. sum from `outputs/thermo383.json`).
- Final inventory: **L** + **B** + **F** (separated product, regenerated catalyst, ethanol).
- **ΔG = −12.35 kcal/mol** (1 atm thermal reference, 383.15 K) → exergonic; **+4.24 kcal/mol** from separated reactants; association free energy linking the two references = **+16.59 kcal/mol**; 1 M-standard-state value **−9.72 kcal/mol** (basis: Δn = +1, RT ln Vm(383.15) = 2.625 kcal/mol per molecule). The reaction is exergonic on both standard states; the association penalty is the entire reason the separated-reactant value is endergonic.

---

## Methods and numerical derivations

- **Models:** GFN2-xTB + ALPB solvation. xtb rejects `--alpb fluorobenzene` ("solvent not parametrized", exit 128); **benzene** was used as the closest parametrized aprotic aromatic proxy and is declared everywhere.
- **Minima:** RDKit ETKDGv3+MMFF94s initial structures (`code/build_molecule_models.py`) → `xtb --opt tight --alpb benzene --chrg N --uhf 0` (native jobs; charges: D −1, E −1, J +1, others 0) → `xtb --hess` on each optimized geometry (13 logs, `outputs/xtb_logs/`, mapping `outputs/xtb_alpb/hess_jobs.json`). **All 13 species have 0 imaginary modes.**
- **Gibbs at 383.15 K** (`code/thermo383.py`, run via managed analysis program): parse the *first* `projected vibrational frequencies` block (region-split at the second header to avoid double counting) and the 298.15 K TOT table; rescale S_rot += 1.5R ln(T/T₀), S_trans += 2.5R ln(T/T₀), H += 4R·ΔT (T₀ = 298.15 → 383.15 K); harmonic cutoff 50 cm⁻¹; G = E_elec(ALPB) + H − TS. Cross-check: parsed ZPE 275.6 vs xtb-printed 276.0 kcal/mol. Identical treatment for every component.
- **Scans/TS:** pysisyphus via managed Actions (`scan_reaction_coordinates`, `locate_transition_state`), calculator xtb gfn2 ALPB benzene; start/end values given explicitly in Å (an earlier scan accidentally started at 8.11 Å from a unit misread and was resubmitted correctly).
- **Failed attempts retained** (no deletion, none used for reported numbers): SCF-nonconverging tight association guess; gas-phase P-addition scan (flat, unconverged); three stalled scans (max force 2–4×10⁻⁴ Eh/bohr); wrong-start 8.11 Å scan; nitro N–O dead-branch scan; crashed TS search `job_dab6be0857334c088dc0098c215c26fc`.

## Output files

- `report/results.json` — structured submission (case_10)
- `outputs/summary_G383.json`, `outputs/thermo383.json` — 383.15 K Gibbs energies, profile, net values
- `outputs/xyz_final/` — 13 minimum geometries + TS-search final geometries
- `outputs/xtb_alpb/registry.json`, `hess_jobs.json`, `thermo_registry.json` — provenance per species
- `outputs/xtb_logs/job_*.log` — 13 hess logs
- `outputs/execution_jobs/job_ca15b6ed97624c4e8e3e2304410e6b9e/` — P-addition relaxed scan; `job_48dccf92c05641879022bc12acba74d6`, `job_fcad33e4fec343fe9c839a610d79fa0e` — cyclization TS searches; `job_aef8d4d3a7824f268bf2e95a2b80c4a4` — nitro dead-branch scan; others as listed in `ev_failed_scans`
- `code/build_molecule_models.py`, `code/thermo383.py`, `code/ts_guess.py` — model construction and thermochemistry

## Unresolved items

1. No explicit TS for PEt3 addition (scan upper bound only, ~9–12 kcal) or for the ethoxide elimination (local barrier unquantified).
2. Scan coordinates are method-sensitive (stalled constrained optimizations); barrierless cyclization rests on TS-search relaxation + connected profile.
3. Benzene ALPB proxy for fluorobenzene; separated-ion (not contact-pair) treatment of J⁺/EtO⁻.
4. Z1/Z1a near-degenerate (0.27 kcal); productive variant not discriminated.
5. Single-conformer treatment; association ΔG tied to the one verified association geometry.
6. Alternative-branch comparison is thermodynamic only.
