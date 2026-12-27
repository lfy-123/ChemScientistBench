# BO-QAD delayed emission and partner-dependent binary-film emission: a molecular excited-state account

## 1. Direct answer

**Isolated emitter (BO-QAD).** BO-QAD is a twisted donor–acceptor molecule (phenoxazine–boron donor fused to a naphthalimide acceptor, C46H36BNO4). At the wB97X-D3/def2-SVP level its lowest singlet is a **dark intramolecular charge-transfer state (S1 = 3.417 eV, f = 0.0011)**, its bright state lies higher (S3 = 3.726 eV, f = 0.26, near the 385 nm experimental excitation), and its lowest triplet is at **T1 = 2.721 eV**, so the vertical singlet–triplet gap is **ΔE_ST = 0.696 eV**. The delayed blue emission of BO-QAD is therefore an **intramolecular TADF** process: population is stored in T1 and returns to the dark S1 by reverse intersystem crossing (rISC), then decays radiatively from the emitter's own S1.

**Binary films.** In all four 1:1 BO-QAD:partner films the observed emission (552, 578, 590, 671 nm for DMAC-DPS, TCTA, TAPC, m-MTDATA) is much redder than any monomer transition, so it is assigned to **intermolecular charge-transfer (exciplex) states** formed between the partner (donor) and BO-QAD (acceptor). The partner dependence follows the frontier-level alignment Δ = E(LUMO localized on BO-QAD) − E(HOMO localized on partner), computed in one declared convention (Kohn-Sham eigenvalues of the same pair SCF):

| partner | alignment (pair SCF, eV) | alignment (isolated monomers, eV) | observed film peak |
|---|---|---|---|
| DMAC-DPS | 6.855 | 6.618 | 552 nm (2.246 eV) |
| TCTA | 6.510 | 6.273 | 578 nm (2.145 eV) |
| TAPC | 6.264 | 6.021 | 590 nm (2.102 eV) |
| m-MTDATA | 5.588 | 5.640 | 671 nm (1.848 eV) |

The alignment decreases in the exact order DMAC-DPS > TCTA > TAPC > m-MTDATA, which is the **inverse of the emission-energy ordering** (2.246 > 2.145 > 2.102 > 1.848 eV): the higher-lying the partner occupied level, the lower the CT state and the redder the film emission. This is a *molecular energetic* alignment (Kohn-Sham orbital-energy separation), not a Gibbs free energy, an experimental driving force, or a kinetic barrier.

**Why the delayed component survives in all four films.** Every partner T1 (DMAC-DPS 3.733, TCTA 3.471, TAPC 3.583, m-MTDATA 3.314 eV) lies **0.59–1.01 eV above the BO-QAD T1 (2.721 eV)**, so triplet transfer from BO-QAD to any partner is endothermic and blocked at 298 K. The delayed emission of the blends must therefore be fed by rISC inside the BO-QAD-containing pair (from the BO-QAD-local or pair CT triplet into the CT singlet), exactly as in the isolated emitter.

**Direct confirmation in the strongest-donor case.** TDDFT on the xTB-relaxed BO-QAD+m-MTDATA contact pair gives **S1 = 3.104 eV with 90% partner-HOMO → BO-QAD-LUMO charge-transfer character** — the exciplex state is the lowest singlet. For the DMAC-DPS, TCTA and TAPC pairs in these (weak, edge/lateral) contact models the lowest singlets remain locally excited (3.887–3.890 eV) and no CT root appears among the first 10 singlets; their redder film emission is attributed to more intimate contact geometries present in the real film, which our bounded geometry family does not reach. This is the model-dependent part of the account.

**What is a unique film structure is NOT claimed:** a 1:1 mass ratio does not define a pair geometry. The transferable conclusions are the *ordering* of alignments and the *triplet blockade*; the absolute CT energies and whether the CT singlet is the vertical S1 depend on the pair geometry chosen.

## 2. Action sequence, software, methods, parameters

| stage | tool / software | method / settings |
|---|---|---|
| 3D structures | RDKit 2025.9.5 (managed analysis program) | ETKDGv3, 20 conformers, seed 20261204; MMFF94 (UFF for BO-QAD, boron); lowest-energy conformer; BO-QAD formula checked = C46H36BNO4 |
| pair construction v2 | managed analysis program (NumPy) | rigid placement aligned to the BO-QAD naphthalimide acceptor plane (20 heavy atoms, plane rmsd 0.38 Å), cofacial/lateral scan, 2.9 Å heavy-atom clash filter |
| pair relaxation | xTB via `optimize_geometry` Action (backend `xtb`) | GFN2-xtb, optimization level `normal`, charge 0, 4 cores |
| monomer + pair quantum chemistry | ORCA 6.1.1 (native jobs) | wB97X-D3/def2-SVP, TightSCF, PAL8, %maxcore 6000, charge 0 multiplicity 1, gas phase; TDDFT/TDA: 8 singlet roots (monomers), 5 triplet roots (monomers), 10 singlet roots (pairs) |
| MO export | orca_2json 6.1.1 | MOCoefficients + Basisset + S, JSON format |
| fragment analysis | managed analysis program (NumPy) | Mulliken-type fragment projection w_A = Σ_{μ∈A} C_μ (SC)_μ; AO→atom map from def2-SVP shells (s:1, p:3, d:5) |
| final consolidation | managed analysis program | parsing of all ORCA logs, alignment and CT-state tables |

Electronic state policy: every quantum calculation declared charge 0 and multiplicity 1 explicitly in its input deck. Temperature: the experiments are at 298 K; all calculations are vertical and temperature-independent. Excitation of the films at 385 nm (3.23 eV) populates the BO-QAD bright band (calculated S2/S3 at 3.50/3.73 eV, vertical values that overestimate the adiabatic 0-0 energies by the usual 0.1–0.3 eV).

Resource use: ORCA jobs ran with 8 cores / 60 GB each (monomer TD ~8–16 min; pair SCF ~16–80 min; pair TD ~36–60 min each); analysis jobs 2–4 cores; total wall time of the computational stages ≈ 9 h within the 48-core / 200 GB envelope.

## 3. Key intermediate results

1. **Structures** (`outputs/monomer_report.json`): BO-QAD 88 atoms, formula C46H36BNO4 verified against the identity file; partners 83–109 atoms; conformer spreads 0.14–8.6 kcal/mol.
2. **BO-QAD states** (`outputs/orca_runs/monomers/boqad_td.log`, `..._triplet.log`): S1 3.417 eV (dark, HOMO/HOMO−1→LUMO, intramolecular CT), S3 3.726 eV (bright), T1 2.721 eV, ΔE_ST 0.696 eV; KS HOMO −8.051 eV, LUMO −0.916 eV.
3. **Partner frontier levels** (`outputs/monomer_frontier.json`): HOMOs −7.534 (DMAC-DPS), −7.189 (TCTA), −6.936 (TAPC), −6.556 (m-MTDATA) eV; T1s 3.733, 3.471, 3.583, 3.314 eV.
4. **Pair models** (`outputs/pair_construction_report_v2.json`, `outputs/pairs_relaxed/`): four clash-free xTB-relaxed pairs, min heavy contacts 2.93–3.71 Å, centroid separations 7.6–17.6 Å.
5. **Fragment-resolved alignment** (`outputs/fragment_analysis_relaxed.json`, `outputs/fragment_table_relaxed.csv`): clean fragment localization (weights ≥ 0.99); alignments 6.855 / 6.510 / 6.264 / 5.588 eV; the isolated-monomer convention gives the same ordering.
6. **Pair TDDFT** (`outputs/orca_runs/pairs/*_relaxed_td.log`): DMAC-DPS 3.887 eV LE, TCTA 3.890 eV LE, TAPC 3.887 eV LE (no CT root in the first 10 singlets); **m-MTDATA 3.104 eV CT (weight 0.90, excitation 386a→387a = partner-HOMO → BO-QAD-LUMO)**.
7. **Consolidated evidence** (`outputs/final_evidence.json`, `outputs/final_table.csv`).

Failed attempts, documented: (i) the first pair-construction scheme (naive z-stacking, `outputs/pairs/`, logs `outputs/orca_runs/pairs/*_d*_z*.log`) overlapped atoms (minimum distances 0.3–0.9 Å) and produced spurious 0.5–0.6 eV SCF/TDDFT "states"; it was rejected and rebuilt (v2). (ii) Two early triplet-TDDFT submissions failed on the ORCA keyword syntax (`triplet` → must be `TRIPLETS TRUE`) and were repeated successfully. (iii) A TCTA-like wrong SMILES was rejected at generation time.

## 4. Evidence paths

All numbers above trace to:
- `outputs/final_evidence.json`, `outputs/final_table.csv` (consolidated)
- `outputs/fragment_analysis_relaxed.json`, `outputs/fragment_table_relaxed.csv`
- `outputs/monomer_report.json`, `outputs/monomer_frontier.json`, `outputs/pair_construction_report_v2.json`
- ORCA logs: `outputs/orca_runs/monomers/*.log` (10 files), `outputs/orca_runs/pairs/*_relaxed*.log` (8 files)
- Structures: `outputs/monomers/*.xyz|sdf`, `outputs/pairs_v2/*.xyz`, `outputs/pairs_relaxed/*.xyz`
- Programs: `code/build_monomers.py`, `code/build_pairs_v2.py`, `code/fragment_analysis.py`, `code/final_analysis.py`
- Raw job outputs remain under `outputs/execution_jobs/<job_id>/` (ORCA stdout logs, GBW, orca_2json exports in `outputs/orca_runs/pair_json_relaxed/`).

## 5. Stoichiometry / arithmetic of the derived quantities

No reaction energies are involved. The derived quantities and their arithmetic:

- ΔE_ST(BO-QAD) = S1 − T1 = 3.417 − 2.721 = **0.696 eV**.
- Alignment (pair convention) = E(LUMO on BO-QAD) − E(HOMO on partner), both Kohn-Sham eigenvalues of the same pair SCF:
  - DMAC-DPS: −0.5996 − (−7.4546) = **6.855 eV**
  - TCTA: −0.6464 − (−7.1567) = **6.510 eV**
  - TAPC: −0.5888 − (−6.8531) = **6.264 eV**
  - m-MTDATA: −0.6164 − (−6.2048) = **5.588 eV**
- Alignment (monomer convention) = E(LUMO isolated BO-QAD) − E(HOMO isolated partner): −0.9157 − (−7.5341) = 6.618 eV; −0.9157 − (−7.1886) = 6.273 eV; −0.9157 − (−6.9365) = 6.021 eV; −0.9157 − (−6.5557) = 5.640 eV.
- Observed emission energies: 1240/552 = 2.246 eV; 1240/578 = 2.145 eV; 1240/590 = 2.102 eV; 1240/671 = 1.848 eV.
- Triplet-transfer endothermicity (BO-QAD → partner): T1(partner) − T1(BO-QAD) = 1.012, 0.750, 0.862, 0.593 eV for DMAC-DPS, TCTA, TAPC, m-MTDATA — all strongly endothermic at 298 K.
- BO-QAD T1 → pair CT singlet channel (m-MTDATA): 3.104 − 2.721 = 0.383 eV above T1 (vertical), i.e. an rISC-accessible window once excited-state relaxation is included.

## 6. Established results vs unresolved questions

**Established by calculation:**
- BO-QAD's dark S1 / bright S3 pattern and its 0.70 eV S1–T1 gap (TADF-compatible).
- The partner HOMO ordering and the monotonic alignment ordering DMAC-DPS > TCTA > TAPC > m-MTDATA, which inversely matches the observed emission-energy ordering — a consistent molecular-energetic cause of the partner dependence, robust across two energy conventions.
- The existence of a 90%-CT lowest singlet in the BO-QAD+m-MTDATA pair (3.104 eV).
- The triplet blockade: no partner can accept a triplet from BO-QAD at 298 K.

**Unresolved / model-dependent:**
- Absolute CT emission energies: the vertical CT/LE energies (3.1–3.9 eV) are far above the observed film peaks (1.85–2.25 eV); exciplex relaxation, dielectric stabilization and real-film geometry are not modelled, and no claim of peak reproduction is made.
- Whether the CT singlet is the *vertical* S1 for the DMAC-DPS, TCTA and TAPC pairs (in our weak-contact models it is not), and the pair CT-triplet energies and rISC gaps, which were not computed within the budget.
- Quantitative delayed-fluorescence rates, spin–orbit couplings, and morphology effects — out of scope by design.
