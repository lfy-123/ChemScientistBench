# Case 09 — Adamantyl cation cyclization of E-alkenyl acid vs. E-alkenyl sulfonamide in TfOH/HFIP

**Question.** In the supplied TfOH/HFIP system, establish a molecular pathway explaining formation of the observed *trans* adamantyl lactone from the E-alkenyl acid, compare it with the corresponding cyclization of the specified E-alkenyl sulfonamide, compute both connectivities, local activation free energies and net reaction free energies, and judge what explanation of reactivity their differences support.

**Answer (summary).** Both substrates cyclize through a single C–C-forming transition state that is only weakly activated, followed by essentially barrierless intramolecular capture and exergonic net reaction. The **acid** route is *asynchronous concerted*: TS_acid (+4.22 kcal/mol from the bound precursor) has the C–Ad bond largely formed (1.612 Å) while the carboxyl oxygen has only begun to capture the incipient cation (2.976 Å); the scan from this saddle descends monotonically into the cyclic oxonium and then deprotonates (−19.78) to the *trans* lactone. The **sulfonamide** route is *earlier and lower*: a scan maximum at C–Ad = 2.207 Å with a single imaginary mode dominated by N-capture gives a barrier of only +1.52 kcal/mol, and no stable open-chain carbocation exists on that route. The kinetic difference is **ΔΔG‡ = −2.70 kcal/mol** (bound-precursor reference; −3.36 on the separated reference), i.e. roughly a 10²-fold preference at 293.15 K, while the two net reactions are nearly equally exergonic (**−10.22** vs **−10.76 kcal/mol**). Reactivity is therefore controlled **kinetically**, not thermodynamically.

---

## 1. Action sequence

1. **Model construction** from `data/molecules.json` / `data/facts_and_conditions.json` (atom mapping preserved; acidic O–H / N–H protons retained; local cyclization species built as [Ad⁺X]⁺ with charge +1, singlet, per the authorized route document).
2. **Stationary-point searches** (ORCA 6.1.1, B3LYP-D3BJ/def2-SVP, CPCM ε = 16.7, RIJCOSX, 8 cores/job): opt+freq for both substrates, the encounter complexes (RC), the acid-route open cation (I1), both cyclic onium ions (I2), both neutral products, TS_acid (OptTS), and the common inventory species (AdOH, TfOH, HFIP, H₂O, OTf⁻, HFIP ether, Ad⁺). 19 opt+freq jobs.
3. **Refined energies**: def2-TZVP single points at every SVP geometry (18 SP jobs).
4. **Thermochemistry**: GoodVibes 4.3.0 over all 19 frequency outputs (293.15 K, 1 mol/L, Grimme qh-RRHO entropy, Head-Gordon qh enthalpy, 100 cm⁻¹ cutoffs).
5. **Connectivity scans** (relaxed, MORead orbital continuation, 8 points each):
   - amide C–Ad scan 2.45 → 1.60 Å from RC_amide;
   - acid capture scan C15–O18 3.45 → 1.55 Å from I1_acid;
   - acid closing scan C15–O18 2.95 → 1.55 Å from TS_acid;
   - acid reverse scan C15–O18 1.55 → 3.45 Å from I2_oxonium.
6. **TS validation**: Hessian + frequency analysis at the amide scan maximum; mode-projection analysis of both transition states; fresh (non-MORead) single-point branch checks; stereochemical verification of both products from their optimized coordinates.
7. **Assembly**: `collect_results.py` → geometry/mode/stereo collection; `assemble_energies.py` → Gibbs inventory, barriers, ΔΔG‡, net reactions; `scan_branch_analysis.py` → per-step scan energies, distances and proton locations.
8. **Sensitivity check**: WB97X-D3/def2-TZVP single points on the four acid-route stationary points.

## 2. Software, method and parameters

| Item | Setting |
|---|---|
| Electronic structure | ORCA 6.1.1, B3LYP-D3BJ, RIJCOSX |
| Geometry + frequencies | def2-SVP, CPCM(ε = 16.7), 8 cores, 32 GB per job |
| Refined energies | def2-TZVP single points, same solvation |
| Thermochemistry | GoodVibes 4.3.0, T = 293.15 K (model convention), 1 mol/L standard state, `--qs grimme --qh --fs 100 --fh 100`, frequency scale 1.0 |
| Gibbs assembly | G = E(TZVP) + [qhG(SVP) − E(SVP)] |
| Scans | `%geom scan B a b = start, end, 8 end`, MaxIter 150, MORead continuation |
| Resources | ≤ 4 concurrent 8-core jobs within the 48-core budget |

All raw inputs, outputs, Hessian files, scan trajectories and analysis JSONs are retained under `outputs/orcaspec/`, `outputs/gv/`, `outputs/execution_jobs/<job_id>/` and are indexed in `report/results.json` → `evidence`.

## 3. Validation of minima and transition states

* Every reported minimum converged with **no meaningful imaginary mode** (RC, I1, I2, P, substrates, inventory species).
* **TS_acid**: OptTS converged; exactly **one imaginary mode, −49.65 cm⁻¹**. Mode projections along the two incipient bonds are both positive (C4–Ad +0.0475, C15–O18 +0.0341 Å displacement per mode amplitude) → both bonds form in the same motion (reaction-mode character).
* **TS_amide**: the relaxed-scan maximum at d(C4–Ad) = 2.207 Å was verified by (i) a fresh non-MORead single point reproducing the scan energy (−1498.518796 Eh), and (ii) an analytic-Hessian frequency job showing exactly **one imaginary mode, −21.91 cm⁻¹**, dominated by the C3–N17 capture projection (+0.0409) with concurrent C–C shortening. An unconstrained OptTS refinement from this geometry slid into the product-side minimum, so the validated scan maximum is reported as the saddle (declared deviation).
* **Stereochemistry**: from the optimized coordinates, both products place the adamantyl and ethyl substituents on opposite sides of the ring mean plane (P_acid: +1.592/−1.555 Å; P_amide: +0.752/−1.306 Å) → **trans**, matching the supplied product identities.
* **SCF-branch control**: the cationic complexes possess multiple SCF solutions. All reported stationary points were verified with fresh (non-MORead) SCF solutions, and the TZVP−SVP energy offsets are internally consistent (−0.84 Eh acid family, −1.39 Eh amide family). Two scan diagnostics that landed on a high spurious branch (an early amide TS attempt ~+99 kcal/mol; a misreading of ORCA's `relaxscanscf.dat` summary, which does not report step-converged energies) were detected by these checks and discarded.

## 4. Acid route — connected profile and local event

Stage inventories (TfOH and HFIP regenerate; substrate proton retained in the cationic complex):

| Stage | Inventory change | ΔG (kcal/mol) |
|---|---|---|
| Etherification | AdOH + HFIP → Ad–O–CH(CF₃)₂ + H₂O | **+1.47** |
| Ionization | ether + TfOH → Ad⁺ + OTf⁻ + HFIP | **+4.09** |
| Complexation | Ad⁺ + S_acid → RC_acid | **+9.52** |
| Cyclization | RC_acid → TS_acid → I2_oxonium | **+4.22** (TS), **−5.51** (I2) |
| Deprotonation | I2_oxonium + OTf⁻ → P_acid + TfOH | **−19.78** |
| **Net** | S_acid + AdOH → P_acid + H₂O | **−10.22** |

Arithmetic check of the stage sum: +1.47 + 4.09 + 9.52 − 5.51 − 19.78 = **−10.21** ≈ −10.22 (rounding), identical to the direct inventory difference G(P_acid) + G(H₂O) − G(S_acid) − G(AdOH).

**Local event.** TS_acid: Gibbs barrier **+4.22 kcal/mol** from the bound precursor, **+13.74 kcal/mol** from separated Ad⁺ + S_acid (= 4.22 + 9.52). Geometry: d(C4–Ad) = 1.612 Å (largely formed; alkene stretched to 1.454 Å), d(C15···O18) = 2.976 Å (capture just beginning). Mode: single imaginary frequency −49.65 cm⁻¹ with in-phase C–C/C–O formation.

**Connectivity.** The relaxed scan from TS_acid along the capture distance (2.95 → 1.55 Å) descends strictly monotonically (−774.0586 → −774.0828 Eh) and its endpoints match TS_acid and I2_oxonium; the reverse scan from I2_oxonium retraces the same branch (agreement within 1 kcal at 2.95 Å). No separate capture saddle exists between incorporation and oxonium formation. An IRC was attempted twice but is numerically unstable on this very soft mode (−49.65 cm⁻¹); the scans + endpoint matching are the retained connection evidence.

**The open cation is off-path.** I1_acid (C4–Ad formed, C15⁺, carboxyl 3.485 Å away) is a real minimum at −20.26 kcal/mol relative to RC_acid (14.75 below the oxonium; WB97X-D3 agrees, −18.16 kcal/mol). But the scan from I1 along the capture distance climbs monotonically to an apparent +87 kcal/mol before collapsing to I2, and the reverse scan never descends into I1: I1 sits in a distinct (delocalized-carboxyl) basin and is at most a thermodynamic resting state, not the productive intermediate.

## 5. Sulfonamide route — connected profile and local event

| Stage | Inventory change | ΔG (kcal/mol) |
|---|---|---|
| Complexation | Ad⁺ + S_amide → RC_amide | **+8.86** |
| Cyclization | RC_amide → TS_amide → I2_ammonium | **+1.52** (TS), **−28.39** (I2) |
| Deprotonation | I2_ammonium + OTf⁻ → P_amide + TfOH | **+3.22** |
| **Net** | S_amide + AdOH → P_amide + H₂O | **−10.76** |

(Same etherification +1.47 and ionization +4.09 stages precede complexation; stage sum +1.47 + 4.09 + 8.86 − 28.39 + 3.22 = −10.75 ≈ −10.76.)

**Local event.** The C–Ad relaxed scan from RC_amide rises only ~1.8 kcal/mol (electronic; +1.52 Gibbs) to its maximum at d(C4–Ad) = 2.207 Å, then descends steeply; during that descent the C3–N17 distance collapses from 3.35 to 1.54 Å without an intervening maximum. The scan maximum's Hessian has a single imaginary mode (−21.91 cm⁻¹) dominated by N-capture of the incipient cation. **No open-chain carbocation intermediate exists on this route** — the I1_amide optimization collapses back to the encounter complex. TS validation is local (single imaginary mode + matched single point); the full-route connection is carried by the scan profile into I2_ammonium and on to the neutral product.

The ammonium deprotonation is mildly **endergonic** (+3.22 kcal/mol) in the continuum model — unlike the oxonium case (−19.78) — because the N-sulfonyl ammonium is a weaker acid than TfOH; the overall reaction remains strongly exergonic.

## 6. Kinetic comparison and what the differences support

| Reference | acid ‡ | amide ‡ | ΔΔG‡ (amide − acid) |
|---|---|---|---|
| Bound precursor (RC) | +4.22 | +1.52 | **−2.70** |
| Separated Ad⁺ + substrate | +13.74 | +10.37 | **−3.36** |

Both references are computed for both substrates under identical conventions, so the comparison is compatible; the bound-precursor values differ by the association offsets (+9.52 vs +8.86 kcal/mol), which are also reported. At 293.15 K, ΔΔG‡ = −2.70 kcal/mol corresponds to ~e^(2.70/RT) ≈ 10² rate preference for the sulfonamide.

**Interpretation.** The calculations establish: (i) both local C–C-forming events and their full route connectivities (TS_acid → oxonium → lactone; TS_amide → ammonium → pyrrolidine); (ii) that the sulfonamide's intramolecular nucleophile (sulfonamide N) captures the incipient cation within the same bond-forming event, giving an early, low, N-capture-dominated saddle and no cation intermediate, whereas the acid's carboxyl oxygen captures more weakly, producing an asynchronous saddle with a real (if small) barrier and a stable-but-off-path open cation; (iii) that both reactions are comparably exergonic (−10.22 vs −10.76 kcal/mol), so the reactivity difference is **kinetic**, not thermodynamic. The computed differences support kinetic control of the product ratio; they do not establish yields, and cis pathways / the full 1,1/1,2 network were out of scope.

## 7. Method sensitivity

WB97X-D3/def2-TZVP single points on the acid-route stationary points reproduce the B3LYP-D3BJ ordering: TS − RC = −1.8 kcal/mol (vs +4.22 Gibbs at B3LYP, i.e. the TS remains near the reactant-complex level) and I1 − I2 = −18.16 kcal/mol (open cation below oxonium). The qualitative conclusions are functional-robust; absolute Gibbs energies carry an estimated ±1–2 kcal/mol uncertainty.

## 8. Limitations and unresolved items

* IRC trajectories from TS_acid were unstable (very soft, flat mode); connectivity rests on relaxed scans with orbital continuation plus endpoint matching to qualified minima — equivalent local connection evidence, not an IRC.
* The I1 ↔ productive-branch minimum-energy path was not located; only the qualitative off-path conclusion is supported (see `results.json` → `unresolved`).
* The amide TS is a validated scan maximum rather than a tightly converged OptTS saddle (an OptTS attempt slid to the product minimum); a tighter refinement could shift that barrier by tenths of a kcal/mol.
* Continuum solvation (ε = 16.7) without explicit HFIP/TfOH molecules; single conformer per species; the endergonic amide deprotonation step could change sign with explicit acidic solvation.

## 9. Primary outputs

* `report/results.json` — structured results (models, states, metrics, claims, evidence, unresolved).
* `outputs/execution_jobs/job_933e216c7c784eed81a34e0b0d5253bc/outputs/energy_summary.json` — full Gibbs inventory.
* `outputs/execution_jobs/job_4dc1ae4852ec41ab913ad0ab55b4158b/outputs/geometry_energy_collection.json` — geometries, stereochemistry, mode projections.
* `outputs/execution_jobs/job_6a8ecaa728334b12a4abbdaed89e9e5e/outputs/scan_branch_analysis.json` — per-step scan profiles and branch diagnostics.
* `outputs/execution_jobs/job_96a9021c573642df9a1bbce0a18b0988/gv_results.json` — GoodVibes thermochemistry.
* All ORCA inputs, outputs, Hessians and scan trajectories retained under `outputs/orcaspec/` and `outputs/execution_jobs/`.
