# Molecular electronic evidence for the sensitization contrast of IR780, Cy1 and Cy2 and their triplet-energy compatibility with rubrene

## 1. Direct answer

**State-resolved energy diagram (vertical, at each sensitizer's S0 minimum, eV relative to the S0 electronic energy at that geometry; ORCA 6.1.1, TDDFT/RPA B3LYP/def2-SVP/CPCM(CHCl3)):**

| molecule | vertical S1 | vertical T1 | vertical T2 | S1 character | T1 character | T2 character |
|---|---|---|---|---|---|---|
| IR780 (C36H44ClN2+, q=+1) | 1.940 | 0.964 | 2.128 | HOMO→LUMO (0.983), f = 2.44 | HOMO→LUMO (0.985) | HOMO−1→LUMO (0.926) |
| Cy1 (C34H38ClI2N2+, q=+1) | 1.893 | 0.953 | 2.079 | HOMO→LUMO, f = 2.56 | HOMO→LUMO (0.979) | HOMO−1→LUMO (0.851) |
| Cy2 (C27H29N2O2Se2+, q=+1) | 1.900 | 1.038 | 2.123 | HOMO→LUMO, f = 2.75 | HOMO→LUMO (0.981) | HOMO−1→LUMO (0.867) |
| rubrene (C42H28, q=0) | 2.114 | 0.923 | 2.299 | 139a→140a (0.991), f = 0.21 | 139a→140a (0.948) | mixed |

These are **vertical Franck–Condon electronic energies**, distinct from (i) relaxed triplet gaps and (ii) experimental absorption maxima. T2 lies only 0.19–0.22 eV above S1 in every sensitizer and shares the LUMO acceptor orbital with S1, so a near-resonant ISC accepting triplet exists in all three.

**Electronic adiabatic T1 gaps (E(T1 minimum) − E(S0 minimum), same solvent treatment, electronic energy only, no ZPE/thermal correction):**

| molecule | adiabatic T1 (def2-SVP) | adiabatic T1 (def2-TZVP single point on SVP geometry) |
|---|---|---|
| IR780 | 1.033 eV | 1.037 eV |
| Cy1 | 1.021 eV | 1.026 eV |
| Cy2 | 1.062 eV | 1.072 eV |
| rubrene | 0.984 eV | 0.997 eV |

**Signed donor-minus-rubrene adiabatic T1 differences (matched definitions):** IR780 **+0.049 eV**, Cy1 **+0.037 eV**, Cy2 **+0.077 eV** (def2-TZVP bracket: +0.040 / +0.030 / +0.076 eV). All three donors sit **above** rubrene, so triplet energy transfer is endothermic but thermodynamically allowed for every sensitizer; the margins span only 0.04 eV across the series.

**Element-resolved participation in the relaxed T1 state (Mulliken triplet spin population, total spin = 2.000 in each case):**

| molecule | heavy-atom T1 spin population |
|---|---|
| IR780 | 0.0019 on Cl |
| Cy1 | 0.0136 on the two I (0.0065 + 0.0071) |
| Cy2 | 0.2362 on the two Se (0.1242 + 0.1120) |
| rubrene | none (C/H only) |

**Conclusion.** The sensitization contrast (ΦT = 7% < 9% < 23% for IR780 < Cy1 < Cy2) is *not* explained by triplet-energy compatibility: the three sensitizers are nearly isoenergetic in T1 (spread 0.04 eV) and all are marginally above rubrene. It is instead consistent with heavy-atom **participation in the low-lying triplet electronic state**, which increases monotonically (Cl 0.002 → I 0.014 → Se 0.236) in exactly the order of the observed yields — selenium carries about an order of magnitude more triplet spin density than iodine, and iodine far more than chlorine. Combined with the near-resonant T2 in all three, the electronic structure is permissive for ISC everywhere and the differentiator is the heavy-atom character of the T1 state. What this establishes for solution is **thermodynamic permissibility of triplet transfer for every sensitizer plus a mechanistic (not kinetic) discriminator**; it does not establish transfer rates, absolute ISC yields, or upconversion efficiency.

## 2. Action sequence, software, methods and parameters

| stage | tool / software | method | purpose |
|---|---|---|---|
| 3D generation | Chemistry Action `generate_3d_structure`, backend `rdkit` (jobs job_b2b94668…, job_904abeb…, job_7b0129ba…, job_7964d378…) | ETKDGv3, seed 20261204 | starting structures from the supplied mapped SMILES |
| pre-optimization | Chemistry Action `optimize_geometry`, backend `xtb` (batch batch_0210a3dd…) | GFN2-xTB, opt normal, declared charge/spin | DFT starting geometries (screening only; no reported energy from this level) |
| S0 optimization | native ORCA jobs (job_87e2277b…, job_aa028e2c…, job_d02881f0…, job_b3ee4d6f…) | B3LYP/def2-SVP, CPCM(Chloroform), TightSCF, Opt, RKS, charge/multiplicity declared in `* xyz` | S0 minima and energies |
| vertical excited states | native ORCA jobs, 8 jobs (singlet: job_3ed63e76…, job_91ea22aa…, job_f2ac5ada…, job_5cc5f663…; triplet: job_2420aecc…, job_455c95ea…, job_e4f21197…, job_58ba8b50…) | TDDFT full RPA (`tda false`), `nroots 8`, `triplets true/false`, etol/rtol 1e-6, at each S0 minimum | S1/T1/T2 vertical energies, oscillator strengths, orbital compositions |
| T1 optimization | native ORCA jobs (job_85d3af5d…, job_ca777f33…, job_ccfd7e65…, job_0e7db299…) | UKS B3LYP/def2-SVP, CPCM(Chloroform), multiplicity 3 (⟨S²⟩ = 2.008–2.009) | T1 minima and energies |
| basis sensitivity | native ORCA jobs, 8 single points (job_26aaa502…, job_808cd72c…, job_b9f7df7f…, job_170350a2…, job_16afcbe7…, job_774c4038…, job_6492b664…, job_d59de239…) | B3LYP/def2-TZVP/CPCM(Chloroform) on the SVP-optimized S0 and T1 geometries | sensitivity of the adiabatic gaps and margins |
| analysis | managed analysis program (job job_acf51c536f4041b99486eac62bb55409), runtime `core` | reads the collected ORCA results and writes the final diagram | energy diagram, margins, participation table |

All quantum jobs: 12 MPI processes (`%pal nprocs 12`), `%maxcore 3500`, within the 48-core / 200 GB task envelope. All molecules are the complete cations/neutral species without counterions; solvent is implicit CPCM chloroform (the experimental mixture is argon-saturated chloroform). Temperatures: 0 K electronic energies only. Charge and multiplicity were declared in every `* xyz` header (strict electronic-state policy).

## 3. Important intermediate results

- **Ground-state SCF energies at the S0 minima (Eh):** IR780 −1965.625799222775; Cy1 −2481.302451455394; Cy2 −6106.666102044231; rubrene −1615.165146104298 (from the converged `Opt` jobs).
- **T1 energies at the T1 minima (Eh):** IR780 −1965.587835768085; Cy1 −2481.264915646147; Cy2 −6106.627087005461; rubrene −1615.128973519638 (from the converged UKS triplet `Opt` jobs).
- **TZVP single points (Eh):** S0: −1967.395486882771 / −2483.006867975403 / −6108.674293147099 / −1616.875367733048; T1: −1967.357375104465 / −2482.969146196315 / −6108.634881633066 / −1616.838740980024.
- **T1 relaxation energies** (vertical T1 at S0 geometry minus adiabatic T1): 0.069 eV (IR780), 0.068 eV (Cy1), 0.024 eV (Cy2), 0.061 eV (rubrene) — Cy2's T1 relaxes least.
- **⟨S²⟩ checks:** UKS triplets 2.008–2.009; TDDFT singlet roots ⟨S²⟩ = 0.000 and triplet roots 2.000.
- **Convergence:** all 24 scientific native jobs terminated normally with SCF and (for optimizations) geometry convergence; TDDFT Davidson roots converged at etol 1e-6.
- **Element participation in the T1 state (Mulliken spin):** see table above; totals = 2.000.

## 4. Stoichiometric expressions and arithmetic

- Adiabatic T1 gap (per molecule) = (E_T1_min − E_S0_min) × 27.211386245988 eV/Eh.
  - IR780: (−1965.587835768085 − (−1965.625799222775)) × 27.211386 = 0.03796345469 Eh → **1.033 eV**
  - Cy1: (−2481.264915646147 − (−2481.302451455394)) × 27.211386 = 0.037535809247 Eh → **1.021 eV**
  - Cy2: (−6106.627087005461 − (−6106.666102044231)) × 27.211386 = 0.03901503877 Eh → **1.062 eV**
  - rubrene: (−1615.128973519638 − (−1615.165146104298)) × 27.211386 = 0.03617258466 Eh → **0.984 eV**
- Donor-minus-rubrene margin = T1_adia(donor) − T1_adia(rubrene), same level and definitions:
  - IR780: 1.033 − 0.984 = **+0.049 eV** (TZVP: 1.037 − 0.997 = +0.040 eV)
  - Cy1: 1.021 − 0.984 = **+0.037 eV** (TZVP: 1.026 − 0.997 = +0.030 eV)
  - Cy2: 1.062 − 0.984 = **+0.077 eV** (TZVP: 1.072 − 0.997 = +0.076 eV)

## 5. Interpretation — what the evidence does and does not establish

**Energy compatibility (required result 4).** Under matched definitions all three donors are *above* rubrene by 0.03–0.08 eV, so triplet–triplet energy transfer is endothermic but allowed for each sensitizer; no sensitizer is energetically excluded. The comparison is meaningful only at matched level — donor and acceptor errors do **not** cancel: B3LYP places rubrene's T1 at 0.984 eV whereas the experimental value is ≈1.14 eV, so the computed margins are biased low, while the sign of the cyanine donors' functional error is unknown. The 0.004–0.012 eV shifts from the def2-TZVP single points show that basis-set incompleteness does not control the comparison, but a 0.03–0.08 eV margin is smaller than the functional error. Each margin is therefore **conditionally compatible** (positive at both basis levels, consistent with endothermic-but-allowed transfer) rather than quantitatively resolved; the 0.04 eV spread among the three sensitizers cannot be used to rank them thermodynamically. What the comparison can establish in solution is permissibility, not a rate.

**Sensitization contrast (required result 3).** The observed ΦT ordering (7% < 9% < 23%) cannot be produced by the energy diagram: T1 differs by only 0.04 eV across the sensitizers and every donor has the same state pattern (T1 = HOMO→LUMO triplet, bright S1 = HOMO→LUMO singlet, T2 = HOMO−1→LUMO within 0.22 eV of S1). The discriminating molecular evidence is element-resolved *participation in the T1 electronic state*: 0.002 (Cl) → 0.014 (I) → 0.236 (Se) in the same order as ΦT. Two distinctions matter here: (i) **atomic identity** (Z = 17/53/34) is not the same as **participation in an electronic state** — the evidence is the computed spin density on those atoms in the T1 state, which is large only for Se because the frontier orbitals of Cy2's benzoselenazolium units actually contain Se character; (ii) **molecular electronic evidence** (state energies, orbital compositions, spin populations) is not a **kinetic rate** — no SOC matrix element or ISC rate was computed, so the heavy-atom mechanism is supported as the consistent electronic-structure explanation, not as a calculated rate constant. The three sensitizers also differ in molecular framework (they are not an atom-substitution series), so the correlation is mechanistic evidence rather than an isolated-variable control. The 557 nm emission under 830 nm excitation is consistent with rubrene triplet–triplet annihilation fed by the sensitizers, but does not by itself identify the sensitization mechanism.

## 6. Limitations

- Isolated-molecule CPCM(CHCl3) model; the measured system is 10 µM sensitizer + 1.5 mM rubrene in argon-saturated chloroform. Counterions, ion pairing, concentration and oxygen effects are absent from the model.
- B3LYP overestimates cyanine S1 vertical energies (1.89–1.94 eV computed vs ~1.5–1.6 eV experimental absorption) and underestimates rubrene T1; margins (+0.03 to +0.08 eV) are below the functional error, hence "conditionally compatible".
- The TZVP bracket tests basis sensitivity only; functional sensitivity (range-separated/double-hybrid) was not evaluated.
- Electronic adiabatic gaps only: no ZPE or thermal corrections (no frequency jobs), and stationary points were accepted from optimizer convergence without Hessian verification.
- Mulliken spin populations are basis-dependent partitionings; they are not SOC constants.
- One conformer per molecule (ETKDG seed 20261204). For IR780 the supplied mapped SMILES contains mutually inconsistent directional bond markers (it is unparseable by RDKit as given); an equivalent marker assignment giving the all-trans (E,E,E) polymethine geometry was used, preserving the atom-indexed graph and formula. Stereochemistry of Cy1, Cy2 and rubrene was preserved exactly as supplied.
- Vertical energies must not be compared with absorption maxima; the numbers reported here are vertical and relaxed electronic quantities.
- ΦT values (7/9/23%) are model-derived experimental summaries used as context to explain, not targets to reproduce.

## 7. Key output files

- `report/results.json` — structured research records (objects, methods, hypotheses, decisions, calculation records, quantities, claims, artifacts, conclusion).
- `outputs/analysis/energy_diagram.json` and `outputs/analysis/energy_diagram.csv` — final state-resolved diagram, adiabatic gaps, margins, participation (managed analysis job job_acf51c536f4041b99486eac62bb55409).
- `outputs/collected_quantum_results.json` — all ORCA energies, excitation data, spin populations and job IDs in one file.
- `outputs/vertical_excitations_tddft.json` — parsed TDDFT roots with orbital compositions and oscillator strengths.
- `outputs/t1_spin_populations.json` — Mulliken spin populations in the relaxed T1 states.
- `outputs/structures/{ir780,cy1,cy2,rubrene}_{s0,t1}_b3lyp.xyz` — optimized S0 and T1 geometries.
- `outputs/structures/*_s0_xtb.xyz`, `outputs/structures/*_rdkit_embed.xyz` — intermediate screening geometries.
- `code/*_s0_opt.inp`, `code/*_t1_opt.inp`, `code/*_s0_tddft_{singlet,triplet}.inp`, `code/*_{s0,t1}_tzvp.inp` — all native ORCA input decks.
- `code/analyze_energy_diagram.py` — the managed analysis program.
- `code/ir780_fixed.smi` — stereochemistry-corrected IR780 SMILES (all-trans polymethine).
- Native job directories: `outputs/execution_jobs/<job_id>/` (ORCA stdout/logs, GBW, optimized coordinates retained at their original paths).

## 8. Honesty statement on failures

Early failed attempts, all repaired and none affecting the final evidence: (i) two `generate_3d_structure` calls passed a molecule mapping instead of a plain SMILES string (backend_input_error); (ii) several structure-staging attempts via `.smi`/`.json` files that the structure preflight could not parse; (iii) the first analysis-program run failed on an empty oscillator-strength list (parser bug), fixed and re-run successfully. No required scientific calculation remains unresolved; SOC/ISC-rate quantities were never attempted because they are outside the required scope.
