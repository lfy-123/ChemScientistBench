# Molecular explanation of backbone substitution effects in PM6-derived donor segments

**Research mode:** autonomous_research · **Date:** 2026-12-11
**Question:** What molecular explanation connects the specified backbone substitution (terminal BDD → 3T-CN) to the changes in donor electronic behavior and aggregation tendency? Which effects belong to the constituent units, and which arise when those units are incorporated into the PM6-derived backbone?

---

## 1. Direct answer

Replacing the terminal **BDD** unit by **3T-CN** in the matched four-unit segment
`BDT-F–BDD–BDT-F–X` changes the donor's electronic behavior only **marginally**, and the
main molecular-level effect is **conformational at the terminal junction**, not electronic:

1. **Donor levels are preserved.** HOMO −4.772 → −4.785 eV, vertical IP 5.637 → 5.662 eV,
   LUMO −3.338 → −3.340 eV, vertical EA 2.359 → 2.328 eV, gap 1.433 → 1.445 eV
   (r²SCAN-3c). Every change is ≤ 0.03 eV — at the resolution limit of the method.
2. **The unit-intrinsic acceptor difference is converted into a redistribution.** In isolation,
   3T-CN is a weaker acceptor than BDD (LUMO −2.838 vs −2.973 eV; EA 1.057 vs 1.270 eV).
   In the chain, the LUMO weight on the fourth unit drops from 28.9 % (BDD) to 12.4 % (3T-CN)
   while the LUMO concentrates on the remaining BDD unit (47.2 % → 62.6 %); the chain LUMO
   energy stays put. The HOMO remains delocalized over all four units in both chains
   (largest share on the central BDT-F(3), ≈ 39–40 %).
3. **The junction softens and twists.** BDT-F–BDD is rigidly planar-anti
   (dihedral 179.7°, scan minimum 180°, barrier 5.82 kcal/mol, syn planar only 0.60 kcal/mol up).
   BDT-F–3T-CN is much softer (barrier 3.96 kcal/mol) with two shallow minima — a twisted
   ≈ 30° minimum and the anti-planar region only 0.54 kcal/mol higher; the optimized chain
   adopts a 163° twisted junction. The molecular origin is steric: the 3T-CN outer ring carries
   a 4″-alkyl substituent (methyl here; n-octyl in the material) ortho to the junction bond,
   whereas the BDD thienyl junction carbon carries only hydrogen.
4. **Aggregation proxy.** Cofacial dimers of the two chains bind strongly at GFN2-xTB
   (−139.8 vs −118.7 kcal/mol; per atom −0.96 vs −0.86; terminal-ring separations 3.29 vs
   3.44 Å). Because the two chains differ in size, the raw difference mainly tracks contact
   area; the substitution's aggregation effect is best read as a change of the **pre-organized
   planar π-surface** (rigid planar vs soft locally twisted junction), not of the stacking
   strength per contact.

**Proposed (not calculated) bulk implication:** PM6-CN-type compositions should keep PM6-like
donor energetics while differing in solid-state packing — the softer, partially twisted
3T-CN junction reduces the rigidity of the planar π-surface available for cofacial aggregation.

---

## 2. Computational objects

Exactly as specified in `data/inputs/system.json` (build manifest:
`outputs/execution_jobs/job_d35869ac4843442fa0880ad90a3dbc76/outputs/build_manifest.json`):

| object | composition | atoms | role |
|---|---|---|---|
| `bdtf_control` | BDT-F, C₂₀H₁₂F₂S₄ | 38 | donor unit control |
| `bdd_control` | BDD, C₂₀H₁₂O₂S₄ | 38 | strong-acceptor unit control |
| `tcn_control` | 3T-CN, C₁₅H₁₁NS₃ | 30 | weak-acceptor unit control |
| `chain_bdd` | BDT-F–BDD–BDT-F–BDD, C₈₀H₄₂F₄O₄S₁₆ | 146 | PM6-like segment |
| `chain_tcn` | BDT-F–BDD–BDT-F–3T-CN, C₇₅H₄₁F₄NO₂S₁₅ | 138 | substituted segment |

Side chains (2-ethylhexyl, n-octyl) replaced by **methyl**; free backbone ends capped with **H**.
Connection sites: BDT-F 2,6 positions; BDD thienyl 5-positions; 3T-CN via its 5″ end to the
third BDT-F, unprimed 5 end H-capped. The terminal junction (3rd BDT-F → 4th unit) is the
comparison target; both chains share the identical BDT-F–BDD–BDT-F prefix.

---

## 3. Methods and action sequence

| # | step | tool / backend | parameters |
|---|---|---|---|
| 1 | build molecules | managed RDKit program (`code/build_molecules.py`, runtime `core`) | explicit Kekulé graphs → sanitization → AddHs; ETKDGv3 + MMFF94s conformers |
| 2 | conformer screening | managed tblite program (`code/xtb_stage.py`, runtime `quantum`) | GFN2-xTB, ASE LBFGS, fmax 0.02 eV/Å, accuracy 1.0 |
| 3 | geometry optimization | Action `optimize_geometry`, backend `orca` (ORCA 6.1.1) | r²SCAN-3c (def2-mTZVP + D4 + gCP included), charge 0, mult 1, TightSCF, Normal convergence, 8 cores (units) / 16 cores (chains) |
| 4 | junction torsion scans | native ORCA jobs (`code/orca_inputs/scan_chain_*.inp`) | r²SCAN-3c Opt TightSCF, `%geom Scan D 63 62 98(95) 9x(94) = 180,0,13`, 16 cores |
| 5 | orbital analysis | `orca_2json` (MOCoefficients + Basisset + S) + managed program (`code/orbital_analysis.py`) | HOMO/LUMO energies; Mulliken gross-population composition per unit |
| 6 | IP / EA | Action `calculate_energy` batches, backend `orca` | r²SCAN-3c single points, cation/anion (±1, doublet) at neutral optimized geometries |
| 7 | dimers | managed tblite program (`code/dimer_stage2.py`) | cofacial dimers of the DFT-optimized chains, GFN2-xTB relaxed, fmax 0.05 eV/Å |

All electronic-structure results are gas-phase, 0 K, at the **r²SCAN-3c** level; GFN2-xTB is
used only for screening and the stacking proxy. Dihedral definitions (0-based atom indices):
chain_bdd 63-62-98-97, chain_tcn 63-62-95-94.

---

## 4. Key results

### 4.1 Unit controls (isolated units)

| quantity | BDT-F | BDD | 3T-CN |
|---|---|---|---|
| HOMO (eV) | **−5.000** | −5.193 | −5.228 |
| LUMO (eV) | −2.365 | **−2.973** | −2.838 |
| gap (eV) | 2.635 | 2.221 | 2.389 |
| vertical IP (eV) | **6.671** | 6.864 | 7.012 |
| vertical EA (eV) | 0.709 | **1.270** | 1.057 |

BDT-F is the electron donor (highest HOMO, lowest IP). **BDD is the strongest acceptor**
(deepest LUMO, highest EA); **3T-CN is a weaker acceptor** than BDD (LUMO 0.135 eV higher,
EA 0.213 eV lower) and slightly more electron-rich (IP 0.148 eV higher).

### 4.2 Incorporation into the four-unit backbone

| quantity | chain_bdd | chain_tcn | Δ (tcn − bdd) |
|---|---|---|---|
| HOMO (eV) | −4.772 | −4.785 | −0.013 |
| LUMO (eV) | −3.338 | −3.340 | −0.002 |
| gap (eV) | 1.433 | 1.445 | +0.012 |
| vertical IP (eV) | 5.637 | 5.662 | +0.025 |
| vertical EA (eV) | 2.359 | 2.328 | −0.031 |

**Frontier composition** (Mulliken gross population, % per unit, units 1–4):

| chain | HOMO 1/2/3/4 | LUMO 1/2/3/4 |
|---|---|---|
| chain_bdd | 11.5 / 30.6 / 38.6 / 19.3 | 0.4 / **47.2** / 8.3 / **28.9** |
| chain_tcn | 11.7 / 30.5 / 39.7 / 18.2 | 0.3 / **62.6** / 7.6 / **12.4** |

The HOMO is delocalized over all four units in both chains — the donor behavior is a
**backbone property**, so the terminal substitution barely moves it. The LUMO is acceptor-localized;
replacing BDD(4) by the weaker 3T-CN pushes LUMO density onto BDD(2) instead of shifting the
LUMO energy. This is precisely the "unit-intrinsic vs incorporated" contrast: the isolated-unit
LUMO difference (0.135 eV) does **not** appear as a chain LUMO shift (0.002 eV).

### 4.3 Terminal-junction torsion profiles (r²SCAN-3c relaxed scans, 13 points each)

| quantity | BDT-F–BDD junction | BDT-F–3T-CN junction |
|---|---|---|
| minimum | 180° (planar anti) | ≈ 30° (twisted); 180° only 0.54 kcal/mol higher |
| optimized dihedral | +179.7° | −163.2° (17° twisted) |
| rotational barrier (at 90°) | **5.82 kcal/mol** | **3.96 kcal/mol** |
| syn planar (0°) | 0.60 kcal/mol | 2.5 kcal/mol |

Both junctions prefer near-anti arrangements, but the 3T-CN junction is **softer** and its
minimum is **twisted**. The steric origin: at the 3T-CN junction, the 4″-alkyl substituent on
the outer thiophene ring sits ortho to the coupling bond and clashes with the BDT-F junction
hydrogen; in BDD the corresponding thienyl carbon carries only H. (Full scan tables:
`outputs/execution_jobs/job_fb022817f390459fbc72f806d077f186/outputs/scan_profiles.json`.)

### 4.4 Cofacial dimer stacking proxy (GFN2-xTB on r²SCAN-3c geometries)

| quantity | chain_bdd | chain_tcn |
|---|---|---|
| interaction energy | **−139.8 kcal/mol** | −118.7 kcal/mol |
| IE per atom | −0.96 | −0.86 |
| terminal-ring separation | 3.29 Å | 3.44 Å |
| min interchain contact | 2.44 Å (H···H) | 2.32 Å (H···H) |

Both stacked states are dispersion-dominated and physically reasonable (only H···H contacts
below vdW distance). The raw IE difference largely tracks the different contact area
(the BDD chain has 8 more atoms), so the dimer numbers are a **qualitative** proxy:
the substitution changes the conformational pre-organization of the stacking surface
(rigid planar vs soft twisted junction), not the intrinsic stacking strength per contact.

---

## 5. What belongs to the units and what to the backbone

- **Unit-intrinsic (measured on isolated units):** BDT-F is the donor; BDD is the stronger
  acceptor; 3T-CN is the weaker acceptor. These ordering predictions from isolated units
  are correct and transfer.
- **Backbone-emergent (visible only in the incorporated segment):** the near-invariance of the
  chain frontier levels under the substitution (≤ 0.03 eV), the delocalization of the HOMO over
  all four units, and the redistribution (not shift) of LUMO density. None of these can be
  inferred from the isolated units alone.
- **Junction-emergent (requires the coupled segment):** the torsional stiffness and planarity
  of the terminal junction — a property of the *bond between* units, not of either unit alone.

---

## 6. Failed and superseded attempts (recorded honestly)

- **GFN2-xTB constrained scans (ASE FixInternals)** failed repeatedly for these 146-atom
  systems (non-converged constraint adjustment; one distorted-geometry point +104 kcal/mol).
  Replaced by native ORCA r²SCAN-3c relaxed scans (13/13 converged points per chain).
- **Dimer generation v1** (`job_6fff77841b7e465eba23539bbbe74828`) started from unrelaxed xTB
  monomers and used an ill-defined stacking plane for the twisted 3T-CN junction; discarded and
  replaced by v2 built on the r²SCAN-3c optimized chains (`job_2bb64457707041d987fcea4152c5511f`).
- GFN2-xTB HOMO/LUMO values from tblite's low-level interface were not usable in this build;
  orbital analysis was done exclusively from ORCA wavefunctions.

## 7. Resource use

ORCA r²SCAN-3c optimizations: 5 (8–16 cores each). Relaxed scans: 2 × 13 points (16 cores).
ΔSCF single points: 10. orca_2json exports: 5. GFN2-xTB: conformer screening (5 molecules),
dimer relaxation (2 dimers, 8 cores). All within the 48-core / 204800 MB task budget;
no GPU used.

## 8. Limitations

1. **Side chains**: methyl placeholders (per task convention); real 2-ethylhexyl/n-octyl chains
   affect packing and solubility and are not represented.
2. **Finite segments**: only the two exact 4-unit segments; the random-sequence compositions
   PM6-CN-x (x = 5–20 %), sequence statistics, and infinite-chain limits are not sampled.
3. **Method accuracy**: r²SCAN-3c gives reliable *relative* trends; absolute HOMO/LUMO/IP/EA
   values carry ~0.1–0.3 eV uncertainty. IP/EA are vertical (no ionic relaxation).
4. **Stacking proxy**: GFN2-xTB overbinds π-stacking (≈ factor 2), and the two chains differ
   in atom count, so dimer IEs are qualitative only.
5. **Conformer sensitivity**: chain_tcn has two shallow junction minima (−163° optimized;
   ≈ 30° in the scan, 0.49 kcal/mol lower); reported chain_tcn levels refer to the −163° conformer.
6. **Scope**: bulk aggregation free energies, morphology, polymer entropy, and device metrics
   were explicitly out of scope; the bulk-level statement in §1 is a proposal, not a calculation.

## 9. Evidence index

All paths are workspace-relative; the full artifact index with job provenance is in
`report/results.json` → `reproducibility.artifact_index`. Key files:

- build manifest & structures: `outputs/execution_jobs/job_d35869ac4843442fa0880ad90a3dbc76/outputs/`
- xTB screening: `outputs/execution_jobs/job_73698a548ce84c10bede876c6ac6e1b6/outputs/xtb_results.json`
- r²SCAN-3c optimizations: `outputs/execution_results/<sha>.json` (5 files, listed in results.json)
- torsion scans: `outputs/execution_jobs/job_cc840432581440758ab511f351de6db6/stdout.log`,
  `outputs/execution_jobs/job_70e4f3c3063849549bcc6f9f24b2703a/stdout.log`,
  parsed profiles `outputs/execution_jobs/job_fb022817f390459fbc72f806d077f186/outputs/scan_profiles.json`
- orbital exports: `outputs/execution_jobs/job_{8307b257,475bd055,a278bf22,a0165e3e,18ae9cd0}*/job.json`
- orbital/IP-EA summary: `outputs/execution_jobs/job_d3c8ac22d7ea46c5a6a63a71981af3c0/outputs/orbital_summary.json`
- ΔSCF energies: `outputs/execution_results/<sha>.json` (10 files, listed in results.json)
- dimers: `outputs/execution_jobs/job_2bb64457707041d987fcea4152c5511f/outputs/dimer_results2.json`
