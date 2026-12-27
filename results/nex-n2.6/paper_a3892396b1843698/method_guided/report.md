# Kinetic preference of the 3a dibutadienylcyclopropane rearrangement: [3,3] vs [5,5]

**Paper:** `paper_a3892396b1843698` · **System:** 3a = *cis*-1,2-bis((1E)-buta-1,3-dien-1-yl)cyclopropane, C₁₁H₁₄ (25 atoms, neutral singlet) · **Date:** 2026-12-06

---

## 1. Answer

**The [3,3] (divinylcyclopropane-type) rearrangement is the kinetically favored product-forming pathway.**

| Channel | product | ΔG‡ (kcal/mol) | ΔE‡ (kcal/mol) | character |
|---|---|---|---|---|
| **[3,3]** | P33, 3,4-divinylcyclohepta-1,5-diene | **16.5** | 15.1 | concerted, closed shell |
| **[5,5]** | P55, cycloundeca-1,3,7,9-tetraene | **29.5** | 26.9 | concerted, closed shell |

**Preference: ~13 kcal/mol in favor of [3,3]** (11.8 kcal/mol on electronic energies alone) — decisive and reproduced at both computed levels (B97-3c: 6.5 kcal/mol; DLPNO-CCSD(T): 11.8 kcal/mol).

All barriers are referenced to the **same lowest reactant conformer R_low** and **include the conformational preparation** of each channel (+1.7 kcal/mol for [3,3], +4.2 kcal/mol for [5,5]).

**Why:** the *cis*-1,2-disposed butadienyl arms on the cyclopropane preorganize the **proximal** vinyl termini C10/C13 for bond formation at little cost, so the compact 6-electron [3,3] saddle is low-lying. The [5,5] channel must fold both arms to meet the **distal** termini C16/C20 and assemble a strained 11-membered-ring 10-electron saddle, which costs ~12 kcal/mol more. In both channels the bond that breaks is the cyclopropane **C1–C2** edge, while the bridge methylene C3 stays bonded to both C1 and C2 (bond orders ≈0.94 at the [3,3] saddle) — the bridge is reorganized, not broken.

Thermodynamically the order is reversed: P55 (ΔG = −12.5 kcal/mol) is more stable than P33 (ΔG = −9.5 kcal/mol), so the reaction is **kinetically controlled** and selects P33.

---

## 2. Atom map and the two reorganizations

Atoms follow the supplied `data/systems.json` mapping (XYZ index *i* = map_id *i*+1):

- cyclopropane: **C1, C2, C3** (C3 = CH₂ bridge)
- arm A (butadienyl): C8=C10–C14=C16
- arm B (butadienyl): C11=C13–C18=C20

Both channels **cleave the cyclopropane C1–C2 σ bond** and form a new C–C bond, with π-bond shifts:

- **[3,3]:** break C1–C2, form **C10–C13**, π shift C8=C10→C1=C8 and C11=C13→C2=C11 → P33 (cycloheptadiene ring, vinyls untouched).
- **[5,5]:** break C1–C2, form **C16–C20**, π shift → C1=C8, C10=C14, C2=C11, C13=C18 → P55 (cycloundecatetraene ring).

The complete C₁₁H₁₄ inventory and the published map ids are conserved in every structure (validated in `vc_atom_mapping`).

---

## 3. What was computed (action sequence)

1. **Seed** — RDKit (ETKDGv3 + MMFF94) embedded the mapped SMILES with explicit H; atoms ordered by map_id → `outputs/structures/3a_seed.xyz`.
2. **Conformer search** — CREST/GFN2-xTB, 12 kcal/mol window → 23 conformers → classified by the C10/C13 (proximal) and C16/C20 (distal) termini distances and the diene *s-cis/s-trans* dihedrals.
3. **Reactant reference** — the ten selected conformers re-optimized at **ORCA 6.1.1 B97-3c** (Tight): R_low = global minimum (both arms *s-trans*), R33 = [3,3]-preorganized (frame 5, d(C10,C13)=3.41 Å), R55 = [5,5]-preorganized (frame 11, d(C16,C20)=4.85 Å).
4. **Products** — P33/P55 built by mapped bond surgery on the 3a graph, embedded and optimized at B97-3c; lowest conformer of each kept.
5. **Transition structures** — relaxed scans of the forming C–C distance (C10–C13 for [3,3]; C16–C20 for [5,5]), first at GFN2-xTB then at B97-3c; saddle refinement with pysisyphus `rsprfo` ([3,3]) and Sella/hessian-verified scan maximum ([5,5]); every saddle **verified by an analytic Hessian to have exactly one imaginary mode**.
6. **Connectivity** — IRC (pysisyphus `eulerpc`, B97-3c) from TS33 in both directions; the endpoints re-optimize to R33 and to a P33 conformer with **no intermediate** on the path.
7. **Energetics** — **DLPNO-CCSD(T)/def2-TZVPP** single points (native ORCA, `def2-TZVPP/C`, TightSCF) on all seven B97-3c geometries; **quasi-harmonic thermal corrections** (ORCA built-in Grimme QRRHO, 100 cm⁻¹ reference) at **298.15 K, 1 atm**.
8. **Mechanistic probes** — Mayer bond orders (B97-3c) along R_low → TS33 → P33; triplet energies at both saddles for open-shell diagnostics.

---

## 4. Energy ladder (relative to R_low)

DLPNO-CCSD(T)/def2-TZVPP // B97-3c, with B97-3c quasi-harmonic corrections (298.15 K, 1 atm):

| species | ΔE (kcal/mol) | ΔG (kcal/mol) | imag. modes |
|---|---|---|---|
| R_low (reference) | 0.00 | 0.00 | 0 |
| R33 ([3,3]-preorganized) | +1.65 | +1.73 | 0 |
| R55 ([5,5]-preorganized) | +4.25 | +4.17 | 0 |
| **TS33** ([3,3] saddle) | **+15.10** | **+16.48** | 1 (−239 cm⁻¹) |
| **TS55** ([5,5] saddle) | **+26.91** | **+29.52** | 1 (−205 cm⁻¹) |
| P33 | −12.05 | −9.50 | 0 |
| P55 | −16.21 | −12.46 | 0 |

(B97-3c-only ladder: TS33 +13.59/+14.97; TS55 +20.09/+22.70 kcal/mol, ΔE/ΔG — same ordering.)

### Conformational preparation (part of the barriers above)
- R_low → R33: **+1.7 kcal/mol** (ΔG) — cheap: the *cis* arms already place C10/C13 near each other.
- R_low → R55: **+4.2 kcal/mol** (ΔG) — both arms must fold to bring C16/C20 together.

Intrinsic (conformer → saddle) barriers: [3,3] ≈ 14.8 kcal/mol; [5,5] ≈ 25.4 kcal/mol.

---

## 5. Mechanistic and electronic character

**Concerted, not stepwise.** TS33 has one imaginary mode (−239 cm⁻¹) and the IRC descends continuously to R33 (backward) and P33 (forward) with no intervening minimum. An additional first-order saddle with C1–C2 cleaved (2.185 Å) but **no new bond formed** was located at +14.9 kcal/mol (B97-3c, −125 cm⁻¹) — it lies *above* TS33, so a stepwise ring-opening route is not competitive.

**Closed shell, not open shell.** Vertical singlet–triplet gaps at the saddles are large: **65.3 kcal/mol** (TS33) and **56.9 kcal/mol** (TS55). There is no significant diradical character; the rearrangements are pericyclic.

**Asynchronous concerted [3,3] geometry (TS33):**

| bond | R_low | TS33 | P33 | role |
|---|---|---|---|---|
| C1–C2 | 0.845 | **0.106** | cleaved | σ bond breaking (2.287 Å at TS33) |
| C10–C13 | — | **0.572** | 0.885 | new σ bond forming (2.082 Å at TS33) |
| C1–C8 | 1.111 | 1.826 | 2.027 | new π bond (1.345 Å at TS33) |
| C8–C10 | 1.762 | 1.011 | 0.960 | old π bond consumed |
| C1–C3 / C2–C3 | ~0.95 | 0.94 / 0.94 | intact | **bridge retained** |
| C14=C16 / C18=C20 | 1.77 | 1.87 / 1.87 | 1.95 | spectator vinyls |

The π shift and C1–C2 cleavage run ahead of new-bond formation → asynchronous but concerted (single saddle).

---

## 6. Methods and settings (declared, reproducible)

Full details in `outputs/analysis/method_settings.json`; input template `code/dlpno_sp.inp`.

- **Electronic state:** charge 0, multiplicity 1 declared in every job's method spec.
- **Conformers:** CREST / GFN2-xTB, 12 kcal/mol window.
- **DFT:** ORCA 6.1.1 **B97-3c** (def2-mTZVP + D3BJ + SRB), Tight optimization, analytic Hessians.
- **TS search:** pysisyphus `rsprfo`/`rfo` relaxed scans and saddle refinement; Sella 2.5.0 (order 1); validation = exactly one imaginary mode + IRC connectivity.
- **Single points:** ORCA 6.1.1 **DLPNO-CCSD(T)/def2-TZVPP** with **def2-TZVPP/C**, TightSCF, `%maxcore 3000`, `%pal nprocs 6`.
- **Thermochemistry:** ORCA built-in **Grimme QRRHO** (100 cm⁻¹ reference), **298.15 K**, gas, **1 atm**, frequency scale factor 1.0; imaginary modes excluded for saddles.
- **Reference:** B97-3c-optimized lowest reactant conformer **R_low** (CREST frame 0) for all relative energies.

---

## 7. Validity checks performed

| check | method | outcome |
|---|---|---|
| saddles are genuine | analytic Hessian, imaginary-mode count | **passed** — TS33 −239 cm⁻¹, TS55 −205 cm⁻¹, one mode each; minima have zero |
| TS33 connectivity | IRC both directions + endpoint optimization | **passed** — back → R33 (within 0.01 kcal/mol), forward → P33 conformer; no intermediate |
| single reference/state | one assembly script, one T, one standard state, one QRRHO treatment | **passed** |
| closed shell justified | triplet gaps at both saddles | **passed** — 65.3 / 56.9 kcal/mol |
| atom inventory & mapping | bond surgery on one mapped graph; XYZ order = map_id order | **passed** — all 25 atoms conserved |

---

## 8. Uncertainty and limitations

**Decisive limitations**
- TS55 is the **Hessian-verified maximum of a B97-3c relaxed scan**, not a converged standalone saddle optimization (two `rsprfo` attempts left the flat 11-membered-ring saddle region). It is a genuine first-order saddle, but its geometry carries the residual scan constraint.
- Barriers are DLPNO-CCSD(T) **single points on B97-3c geometries** with B97-3c thermal corrections; no CCSD(T)-level optimization or frequencies.
- The conformer search is finite (CREST, 12 kcal/mol window, 23 conformers) and the study covers the two route-defined channels plus one extra saddle — not an exhaustive PES survey.

**Assessment:** the ~13 kcal/mol [3,3] preference far exceeds the ~2 kcal/mol method uncertainty and is reproduced at both levels, so the conclusion is robust. Also supported: concerted closed-shell character of both channels, bridge retention, and the kinetic-vs-thermodynamic reversal (P55 more stable, P33 kinetically selected).

**Other limitations:** no experimental rate/branching data were supplied for comparison; QRRHO treats hindered rotors approximately (notably for the floppy [5,5] saddle); the ring-opening-like saddle's downstream connectivity was not traced; gas-phase standard state only.

---

## 9. Key artifacts

| file | role |
|---|---|
| `outputs/analysis/energy_ladder.json` | final energies (B97-3c and DLPNO-CCSD(T)//B97-3c, ΔE and ΔG vs R_low) |
| `outputs/analysis/thermo_table_b973c.json` | per-species E, ZPE, H, G, imaginary-mode counts |
| `outputs/analysis/scan_analysis.json` | bond reorganization along both scans |
| `outputs/analysis/method_settings.json` | declared protocol/settings |
| `outputs/conformers/R_low_opt.xyz`, `R33_opt.xyz`, `R55_opt.xyz` | reactant conformers |
| `outputs/ts_guesses/TS33_b973c_final.xyz`, `TS55_final.xyz` | verified saddles |
| `outputs/ts_guesses/TS55_sella_final.xyz` | extra ring-opening-like saddle (+14.9 kcal/mol) |
| `outputs/products/P33_min.xyz`, `P55_min.xyz` | products |
| `outputs/ts_guesses/IRC33_fwd_optimized.xyz`, `IRC33_backward_last.xyz` | IRC connectivity evidence |
| `outputs/structures/3a_seed.xyz`, `3a_seed_meta.json` | mapped seed |
| `code/assemble_energies.py`, `code/analyze_scans.py`, `code/dlpno_sp.inp` | analysis code / ORCA input template |

Machine-readable results: `report/results.json`. SHA-256 hashes for all manifest artifacts are recorded there.
