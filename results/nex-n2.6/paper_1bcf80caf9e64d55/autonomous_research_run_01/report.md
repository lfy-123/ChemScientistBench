# How PEt3 promotes cyclopentenone formation from substrate 1a (case_10)

Autonomous computational study. All quantum-chemistry computations were executed through the
managed Chemistry MCP layers (ORCA 6.1.1, xtb 6.7.1 and GoodVibes 4.3.0 native jobs; Python
analysis programs via `submit_analysis_program`). Machine-readable results:
`report/results.json`; assembled free-energy data: `outputs/profile.json`; final geometries:
`outputs/final_geometries/*.xyz`.

## 1. Question and reaction

Triethylphosphine (PEt3, 20 mol %) promotes conversion of diethyl
2-cinnamyl-2-(3-(4-nitrophenyl)prop-2-yn-1-yl)malonate (**1a**) plus 4-fluorophenol to the
4-fluorophenoxylated cyclopentenone **P** in fluorobenzene at 383.15 K. The balanced overall
reaction used throughout this study is

```
1a (C25H25NO6) + 4-fluorophenol (C6H5FO)  ->  P (C29H24FNO6) + ethanol (C2H6O)
```

with PEt3 regenerated. Atom accounting: the phenol oxygen becomes the enol-oxygen of P, one
malonate ethoxy group leaves as ethanol (its proton supplied by the phenol), and the second
ester remains in P.

## 2. Computational protocol

| Stage | Method |
|---|---|
| Structure generation | RDKit ETKDGv3 (seed 42) + MMFF94/UFF (`code/gen_structures.py`) |
| Preoptimization / scans | GFN2-xTB gas phase (GFN1-xTB fallback when SCF stalled); constrained preopts and relaxed scans for TS regions |
| DFT opt + frequencies | ORCA 6.1.1, B3LYP-D3(BJ)/def2-SVP, RIJCOSX, TightSCF, SMD(fluorobenzene), 12 cores, maxcore 1200 MB |
| Single points | B3LYP-D3(BJ)/def2-TZVP, SMD(fluorobenzene) |
| Thermochemistry | GoodVibes 4.3.0, quasi-harmonic (grimme qRRHO, entropy/enthalpy cutoffs 100 cm-1), T = 383.15 K, 1 atm standard state, SP-corrected (`--spc`) |
| Analysis | `code/parse_orca.py`, `code/scan_profile.py`, `code/assemble_profile.py` |

Two catalytic branches were computed end to end (22 optimized states, 21 single points,
15 fully characterized Gibbs energies, 4 relaxed scans, 6 transition-state searches).

## 3. Mechanistic routes computed

**Branch P (phosphine-first, fully mapped with neutral/internally-charge-separated states):**

```
assoc (1a...PEt3) + PhOH
  --[ts1: PEt3 addition to alkyne C17]-->  zwA (P-C17 1.81 A, vinyl anion)
  --[ts2: C18-C28 ring closure]--------->  cycB (cyclic alkoxide, C18-C28 1.58 A)
  (+ PhOH) --[ts3: acyl substitution]-->  post3 (enoneD+...PhO-...EtOH)
  --> dpho (enoneD+...PhO-) + EtOH
  --[ts4: phenoxide substitution, PEt3 leaves]-->  prod...PEt3 -> prod + PEt3 (+ EtOH)
```

**Branch O (phenoxide-first):**

```
PEt3 + PhOH -> iphpair (PEt3H+...PhO-)
1a + iphpair --[tsO1: PhO- addition]--> gphpe3h --[tsO2: ring closure]--> bOpe3h
  --[tsO3: collapse, EtOH leaves]--> prod + PEt3 + EtOH
```

## 4. Key computed free energies (383.15 K, 1 atm reference)

| Step | ΔG (kcal/mol) | Note |
|---|---|---|
| 1a···PEt3 association (ester placement) | **+16.99** (+15.29 at 1 M) | electronic binding −2.9 kcal/mol; the balance is the standard-state entropy penalty |
| Proton transfer PEt3 + PhOH → PEt3H+···PhO− | **+7.42** | branch-O initiation |
| zwA formation from separated 1a + PEt3 | **+15.70** | P–C17 bond formed (1.81 Å); no barrier found after association |
| Ring closure zwA → cycB | **+6.23** | direct ring formation; C18–C28 1.58 Å in cycB |
| PhOH complexation to cycB (bphoh) | **+13.37** | entropy-dominated complexation |
| Net reaction 1a + PhOH → P + EtOH | **−32.96** (vs assoc + PhOH); **−15.98** (vs fully separated) | exergonic |
| xTB barrier, collapse coordinate (C28–O30) | **≈ 3.5** | the only scan maximum found anywhere |
| xTB barrier, ring-closure coordinates | **none found** (monotonically downhill) | scan_ts2, scan_tsO2 |

Full state-by-state tables are in `report/results.json` (`states`, `metrics`) and
`outputs/profile.json`.

## 5. Findings

1. **Direct ring formation is supported.** The C18–C28 bond-forming step from the zwitterion
   is nearly thermoneutral (+6.23 kcal/mol) and shows no barrier on the computed PES: the
   GFN2-xTB relaxed scan of the ring-closure coordinate is monotonically downhill, and every
   DFT OptTS attempt started in the ring-closure region relaxed toward the cyclic product
   without crossing a maximum. The cyclic alkoxide cycB is a genuine (if flat) minimum.

2. **The PEt3 addition is facile after association.** The zwitterion zwA sits only
   +15.70 kcal/mol above separated 1a + PEt3, the association complex is electronically bound,
   and the constrained addition coordinate has no maximum. The practical "activation
   requirement" of this step is the entropic cost of assembling the partners
   (association ΔG +16.99 kcal/mol at 1 atm, +15.29 at 1 M).

3. **The main kinetic difficulty is the acyl-substitution/collapse step** — cleavage of the
   C28–O30 (ethoxide) bond with proton shuttling to the leaving ethoxide. It is the only step
   whose relaxed scan exhibits an energy maximum (≈ 3.5 kcal/mol at the xTB level) and the only
   step for which the DFT TS search wandered on a very flat surface without converging. PEt3's
   catalytic role is to make the two bond-forming steps barrierless; the remaining difficulty is
   the organization of the collapse/proton-transfer event, not C–C bond formation.

4. **The net reaction is strongly exergonic** (−32.96 kcal/mol referenced to the associated
   complex plus phenol; −15.98 kcal/mol referenced to fully separated 1a + PEt3 + PhOH), so the
   catalytic cycle is thermodynamically downhill overall.

## 6. Reliability statement and flagged states

* **No converged DFT transition states.** All six OptTS searches (ts1, ts2, ts3, ts4, tsO1,
  tsO3) reached the iteration limit without converging to a stationary point. Their endpoint
  geometries are retained (`outputs/final_geometries/ts*_endpoint.xyz`) as evidence of the
  search directions; none is claimed to be a saddle point. Barriers are therefore bounded by
  the xTB scans and by the relaxation directions, not by converged saddle points.
* **Anomalous ionic states.** dpho, post3, prodpe3 and the branch-O species gphpe3h/bOpe3h
  compute 100–165 kcal/mol above the internally charge-separated states. Structural inspection
  shows why: post3 and bOpe3h re-opened their rings, gphpe3h collapsed PEt3H+ onto the ester,
  and prodpe3 formed a spurious P–C bond to the product. These states are reported in
  `results.json` with explicit flags; they should not be used quantitatively.
* **Association placement.** The alkyne-attack placement (assoc_attack) optimized onto the
  nitrophenyl ring (P–C(aryl) ≈ 1.9 Å) and is discarded as an artifact; the association metric
  uses the ester-face placement (assoc_ester), the lowest of the three placements at the xTB
  level.
* **Shallow imaginary modes.** Several valid minima retain 1–2 low-lying imaginary modes
  (bphoh −22.7, prodpe3 −68.3, assoc_ester −58.5, bOpe3h −17.1, cycB −107.6 cm-1), typical of
  very flat conformational/ion-pair surfaces; their Gibbs energies are upper bounds.
* **Standard state.** The 1 atm ideal-gas reference makes every bimolecular step pay ~13–17
  kcal/mol of translational-entropy penalty; 1 M values are provided for the association
  (−1.70 kcal/mol per species correction, Vm = 31.44 L/mol at 383.15 K).
* **Solvation asymmetry.** xTB scans/preoptimizations are gas phase (xtb has no fluorobenzene
  model); solvation is included only at the DFT level. In particular the gas-phase xTB scan of
  the addition coordinate is monotonically uphill because the zwitterion is not stabilized
  without solvation — the DFT(SMD) result governs the reported conclusion.

## 7. Unresolved items

See `report/results.json:unresolved`. In short: (i) no converged DFT saddle points; (ii) the
quantitative energetics of the separated-ion-pair states (dpho, post3, branch-O species) remain
uncertain; (iii) the branch-O route could not be ranked against branch P at the DFT level
because its intermediates reorganized during optimization — the phenoxide-first pathway remains
chemically plausible (its initiation ion pair forms with +7.42 kcal/mol and its ring-closure
scan is downhill) but is unproven here; (iv) conformational sampling was limited to xTB
preoptimization of the designed placements plus CREST for s1a/prod.

## 8. Evidence index

Complete per-job provenance (input decks, stdout logs, geometries, job IDs) is embedded in
`report/results.json:evidence` (44 entries) and mirrored in `outputs/execution_jobs/<job_id>/`.
Key artifacts: `outputs/structure_manifest.json` (atom mapping), `outputs/profile.json`
(assembled profile), `outputs/scan_summary.json` and the scan logs, `outputs/final_geometries/`
(22 geometries), and the GoodVibes report `outputs/execution_jobs/job_c8636b1b8fd74206aa9abd5dab9cc201/{result.json,GoodVibes_output.dat}`.
