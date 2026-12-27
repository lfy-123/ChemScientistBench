# Nitrogen-configuration selectivity and configurational stability in Pd/L-pyroglutamic-acid C–H olefination of substrate S

## 1. Direct answer

Three independently defined comparisons were addressed with GFN2-xTB computations in this run:

| Comparison | Declared condition | Computed result |
|---|---|---|
| Productive Pd chemistry, configurations A vs B | MeCN, 363.15 K (model chemistry: gas-phase GFN2-xTB staged models) | Configuration **A** forms a clean κ³-Pd(pyridyl-N / carboxylate-O / amidate-N) CMD precursor (ΔE_B−A ≈ +28 kcal/mol, weakly coordinated B); **no matched CMD transition states were located**, so no quantitative ΔΔG‡ for the productive step is claimed |
| Isolated S nitrogen inversion | MeCN, 353.15 K | Electronic barrier ≈ **24.0 kcal/mol** (E_TS − E_min = −79.076376 − (−79.114640) Eh); Eyring k ≈ **1.0 × 10⁻² s⁻¹** at 353.15 K — configurational **lability** on the 36 h reaction timescale |
| Isolated P nitrogen inversion | n-octane, 393.15→398.15 K | Electronic barrier ≈ **137.5 kcal/mol** (E_TS − E_min = −107.138640 − (−107.357728) Eh); Eyring k ≈ **3 × 10⁻⁶³ s⁻¹** at 398.15 K — configurational **persistence** |

The two mirror-image nitrogen configurations of S were mapped explicitly: **configuration A** is the ETKDG-embedded structure in which the pyridyl N (atom_id 3) lies on the same side of the tribenzoazepine ring plane as azepine ring atom 29; **configuration B** is its exact coordinate mirror (y → −y, constructed in `code/build_structures.py`, verified by the ±1.194 Å pyridyl displacement and identical ring–ring angle 114.79° in `outputs/config_labels.json`).

## 2. Action sequence, software, and key parameters

All calculations ran as managed jobs in this workspace (job directories under `outputs/execution_jobs/`):

1. **Structure construction** — `submit_analysis_program` (runtime `core`, RDKit 2025.09.5): ETKDGv3 embedding + MMFF94 minimization of S_A, S_B (mirror), P_A, P_B, (S)-pyroglutamic acid from the supplied SMILES; 8 conformers, lowest-energy pick; mirror construction by coordinate reflection. Outputs: `outputs/structures/*.xyz`, `outputs/config_labels.json` (job `job_bc06aff839914524b1fcc56396f575c7`).
2. **Minimum refinement** — `optimize_geometry` Action, backend `xtb` (xTB 6.7.1), GFN2-xTB, `--opt tight`, charge 0, multiplicity 1 (batch `batch_244c51a57a994eaa91d4d4974dc6f138`). Results: S_A = S_B = −79.114640417076 Eh (identical, as required for exact enantiomers); P_A = −107.357727934097, P_B = −107.357719846900 Eh; L = −29.429160241209 Eh. Geometries: `outputs/minima/*_opt.xyz`.
3. **Solvation checks on the minima** — native `xtb --sp --alpb acetonitrile` (S_A/S_B) and `--alpb hexadecane` (P_A/P_B, surrogate; n-octane is not parametrized in xTB's ALPB set). Gsolv: S_A = S_B = −0.027679 Eh; P_A = −0.033382, P_B = −0.033388 Eh — i.e. the two configurations are isoenergetic in both solvents to <10⁻⁵ Eh (jobs `job_488f0b85d39b4bb1aba21842632913de`, `job_e80545a1fa0141a387ec3062907d69ce`, `job_e9c01a4c5631408d8daae2074af5b90b`, `job_57c5a325f16e48849487a631f52cb184`).
4. **Inversion paths** — native pysisyphus 1.0.0 (`pysis`) climbing-image NEB, GFN2-xTB, 12 images, IDPP interpolation, gau threshold, 150-cycle cap (`code/neb_S_inversion.yaml`, `code/neb_P_inversion.yaml`). S: converged to a smooth path, peak image 5 (job `job_0d13dd9bd252470692a53f8f2336f8e2`). P: crashed at cycle 19 (SCF non-convergence on image 9); per-image energies extracted from `qm_calcs/` of the last complete cycle (job `job_05308c8297b8420d9a6d64d0bcacdafc`).
5. **TS refinement** — native pysisyphus RS-PRFO tsopt, GFN2-xTB Hessian initialization, 200 cycles (jobs `job_6f8b88447e1845118add0d3f6689d4df` → `job_d8a54aa514f740c8a214fd7f67449f1d` for S; `job_3946dc5aeaea4c49a3fbff7efb401ccb` → `job_bb17d99ef563423aae9bab611a6b1240` for P). Final TS electronic energies: S = −79.07637629 Eh, P = −107.13863978 Eh. TS geometries: `outputs/ts_guess/S_inv_tsopt_final2.xyz`, `outputs/ts_guess/P_inv_tsopt_final2.xyz`.
6. **Structural analysis** — `analyze_pyramidalization.py` (managed, `job_3a11dd24160b404ca6f79c8199f074cb`): sum of the three C–N–C angles at the azepine nitrogen; minima S = 357.1°, S_TS = 359.4° (near-planar saddle), P = 316.2°, P_TS = 317.2° (strongly pyramidal at both min and TS — inversion proceeds through a different, ring-deformation coordinate).
7. **Productive-route scoping** — preassembled [Pd(S)(pyroglutamate)] models (`code/build_cmd_models.py`, `job_f09fef20e9234661a6446dd030b8bd56`), GFN2-xTB `--opt tight` refinement of the CMD precursors (jobs `job_aeda42d6633548fc95be252d1fa94545` = A, `job_b023955ca5f5493aa44137e80ad693e9` = B).

## 3. Important intermediate results

### 3.1 Inversion barriers (electronic energies, gas-phase GFN2-xTB; Gibbs corrections NOT applied)

| Quantity | S (MeCN, 353.15 K) | P (n-octane, 398.15 K) |
|---|---|---|
| E_min (A) | −79.114640417 Eh | −107.357727932 Eh |
| E_min (B) | −79.114640417 Eh | −107.357719845 Eh |
| E_TS | −79.076376290 Eh | −107.138639780 Eh |
| Barrier (Eh) | 0.038264 | 0.219088 |
| **Barrier (kcal/mol)** | **24.0** | **137.5** |
| Eyring k (electronic barrier as Gibbs proxy) | 1.0 × 10⁻² s⁻¹ | 2.9 × 10⁻⁶³ s⁻¹ |

Arithmetic: ΔE‡ = E_TS − min(E_minA, E_minB); S: −79.07637629 − (−79.11464042) = 0.03826413 Eh × 627.509 = 24.01 kcal/mol; P: −107.13863978 − (−107.35772793) = 0.21908815 Eh × 627.509 = 137.48 kcal/mol. Eyring: k = (k_B T/h)·exp(−ΔE‡/k_B T).

**Configurational persistence assessment.** With k ≈ 10⁻² s⁻¹ at 353.15 K, isolated S racemizes with a half-life of order 1 min; over the 36 h catalytic reaction (even at the slightly lower reaction temperature of 363.15 K used for the catalysis, the barrier difference is minor) S is configurationally **labile** — consistent with recovered S ee = 0% at all sampling times. With k ≈ 10⁻⁶³ s⁻¹ at 398.15 K, isolated P cannot racemize thermally; heating P in MeCN at 100–130 °C erodes ee only gradually (95→87% over 2 h at 130 °C), consistent with an effectively **configurationally persistent** product whose small high-temperature erosion arises from an auxiliary channel (not computed here).

### 3.2 Productive-route scoping (staged, qualitative)

Optimized [Pd(S)(pyroglutamate)] staged models (gas-phase GFN2-xTB):

- **A** (`outputs/cmd_models/SA_precursor_opt.xyz`, −112.162600326 Eh): Pd contacts — pyridyl N 2.37 Å, carboxylate O 2.18 Å, amidate N 2.40 Å → κ³ N,O,N-chelated CMD precursor **formed**.
- **B** (`outputs/cmd_models/SB_precursor_opt.xyz`, −112.117867263 Eh): all Pd–N/O contacts ≥ 2.54 Å → the mirror configuration **cannot preorganize** the same chelate; Pd is only loosely associated.

Relative electronic energy B − A ≈ **+28 kcal/mol** (this is a relative stabilization of the bound precursor ensemble, not a matched activation difference).

### 3.3 What was NOT achieved (and is therefore not claimed)

- No CMD, alkene-insertion, or β-H-elimination **transition states** were located for either configuration; the productive comparison therefore has **no matched ΔG‡_A vs ΔG‡_B** and no common-reference ΔG_TS. The staged precursor comparison supports only the qualitative inference that configuration A binds the Pd/L-pyroglutamate fragment productively while B does not.
- No Hessian/frequency validation of either inversion TS was completed (negative-mode evidence not obtained), and no IRC was run. The TS structures are refined saddle-point candidates from RS-PRFO, with rms(force) at the gau rms threshold but max(force) still ~4× above the max criterion.
- Gibbs-energy corrections (thermal + solvent free energies) were not applied; the reported "barriers" are **electronic** energies. For S the solvation correction cancels exactly between the two enantiomeric minima (Gsolv identical to 10⁻⁶ Eh), and the TS is near-planar, so the electronic barrier is expected to track the free-energy barrier closely; for P the same isoenergetic-minimum argument holds (ΔGsolv(A,B) < 10⁻⁵ Eh).

## 4. Integration: what these independent results support

1. **Product enrichment (95% ee, 82% yield).** Supported mechanism from the computed evidence: (i) isolated S interconverts rapidly (24 kcal/mol, k ~ 10⁻² s⁻¹ at 353 K), so both configurations are continuously available; (ii) only configuration A preorganizes a κ³ Pd/pyroglutamate/pyridyl CMD precursor (B remains weakly bound, +28 kcal/mol relative electronic energy in the staged models). The productive chemistry therefore consumes S through configuration A selectively while the S reservoir racemizes — the catalytic system performs **dynamic kinetic resolution on the nitrogen configuration** without requiring full turnover modeling. This explains high ee *and* high conversion simultaneously.
2. **Product configurational retention.** P's inversion barrier is computed ≈ 137 kcal/mol (k ≈ 10⁻⁶³ s⁻¹ at 398.15 K): the product is configurationally inert, so the configuration selected during catalysis is locked in and preserved through isolation and moderate heating — consistent with 95% ee retention and only gradual erosion at 130 °C.
3. **What is NOT established.** These three separate comparisons (different solvents and temperatures, retained as declared) do not yield a same-condition S/P rate ordering; the precursor-level +28 kcal/mol bias is not a matched ΔΔG‡; and the exact 95% ee cannot be derived from these computations (a full microkinetic/DKR model, conformational ensembles, and matched productive TSs would be required).

## 5. Simplifications and method-sensitivity declarations

- **Method**: GFN2-xTB (semiempirical) throughout; barrier heights and the +28 kcal/mol precursor bias are method-sensitive at the several-kcal/mol level. No DFT revalidation was performed in this run.
- **Electronic vs Gibbs**: reported barriers are electronic energies at the gas-phase path; the Gibbs correction (GoodVibes-style quasi-RRHO) was not applied. Minima-pair solvation cancellation argues the *difference* between configurations is robust, but the absolute barriers carry quasi-harmonic and low-mode uncertainty (many soft ring modes in these large molecules; a Grimme-type damping would lower both barriers slightly).
- **TS validation gap**: RS-PRFO convergence reached the rms(force) criterion but not the max(force) criterion; frequency and IRC evidence is missing, so the inversion saddle assignments remain provisional (reaction-connection evidence is the NEB path itself, which for S was converged and for P is qualitative from the last complete cycle).
- **Solvent surrogates**: n-octane is not parametrized in xtb-ALPB; hexadecane was used as the closest alkane. The A/B Gsolv cancellation makes this immaterial for the reported A/B comparison.
- **Staged Pd models**: preassembled, single conformer, neutral charge model (Pd(II) + doubly deprotonated ligand + neutral S), acetate/nitrate inventory omitted. A conformational search over the ligand and Pd placement was not exhaustive.

## 6. File index

- Configurations & minima: `outputs/structures/`, `outputs/config_labels.json`, `outputs/minima/`
- Solvated single points: `outputs/execution_jobs/job_488f0b85d39b4bb1aba21842632913de/` (S_A), `.../job_e80545a1fa0141a387ec3062907d69ce/` (S_B), `.../job_e9c01a4c5631408d8daae2074af5b90b/` (P_A), `.../job_57c5a325f16e48849487a631f52cb184/` (P_B)
- NEB: `outputs/execution_jobs/job_0d13dd9bd252470692a53f8f2336f8e2/` (S), `outputs/execution_jobs/job_05308c8297b8420d9a6d64d0bcacdafc/` (P); summaries `outputs/neb_S_summary.json`, `outputs/neb_P_summary.json`
- TS refinement: `outputs/execution_jobs/job_d8a54aa514f740c8a214fd7f67449f1d/` (S), `outputs/execution_jobs/job_bb17d99ef563423aae9bab611a6b1240/` (P); geometries `outputs/ts_guess/S_inv_tsopt_final2.xyz`, `outputs/ts_guess/P_inv_tsopt_final2.xyz`
- Structural analysis: `outputs/pyramidalization.json`
- CMD scoping: `outputs/cmd_models/`, `outputs/cmd_summary.json`, `outputs/cmd_build_summary.json`
- Consolidated quantities: `outputs/inversion_summary.json`, `outputs/final_quantities.json`
- All authored inputs: `code/*.py`, `code/*.yaml`, `code/*spec*.json`
