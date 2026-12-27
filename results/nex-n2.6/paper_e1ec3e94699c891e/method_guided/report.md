# Molecular account of the luminescence and light-induced ROS behavior of YBL-OH, YBL and YOL

## Direct answer

The three dyes are **electronically homologous donor–π–acceptor cations**, and their shared
photobehavior follows from that shared architecture rather than from any single distinguishing
substituent:

1. **Shared excited-state origin.** In each cation the lowest singlet state S₁ is a single-dominant
   HOMO→LUMO excitation (configuration weight 0.91–0.92, NTO occupation ≈0.96) with an oscillator
   strength of 1.97–2.21 — an intense, long-wavelength (587–619 nm) donor→acceptor π→π*/charge-transfer
   transition. The HOMO resides on the triphenylamine (TPA) donor + linker + thiophene side
   (≈52 % donor, ≈28 % para-phenylene linker, ≈15 % thiophene–vinylene bridge, ≈5 % acceptor), the LUMO
   on the acceptor + bridge side (≈46–52 % N-heteroaromatic acceptor, ≈38–43 % bridge, ≈2 % donor).
   Moving an electron from the TPA end to the quinolinium/pyridinium end upon excitation produces a
   polar, charge-transfer-type S₁ whose emission is therefore strongly sensitive to the polarity and
   rigidity of the environment — the molecular prerequisite for the observed aggregation-sensitive
   (restriction-of-intramolecular-motion type) fluorescence enhancement in DMSO/ethanol mixtures.

2. **Shared structural motif.** At the optimized geometries the conjugated backbone
   (quinolinium/pyridinium–CH=CH–thiophene–C₆H₄–N) is essentially planar in all three dyes (all
   backbone torsions within 3.5° of planarity, trans vinylene), while the TPA group is a propeller:
   the donor nitrogen is planar-conjugated (angle sum 360.0°) but its two spectating phenyls are
   twisted ≈48–50° from the backbone plane. The propeller torsions are the dominant soft intramolecular
   degrees of freedom, so conformational restriction upon aggregation suppresses non-radiative decay —
   the classic RIM mechanism — in all three dyes alike.

3. **Shared ROS energetic propensity.** With a molecule-specific, IP-theorem-tuned
   long-range-corrected functional, the singlet–triplet gaps are small and nearly identical:
   ΔE_ST = E(S1) − E(T1) = **0.871 eV (YBL-OH), 0.889 eV (YBL), 0.917 eV (YOL)**, with T₁ at only
   1.11–1.19 eV. All three dyes therefore have a comparable energetic propensity to form a low-lying
   triplet state (and hence to sensitize ROS) under 470 nm illumination. **This is an energetic
   propensity only** — no intersystem-crossing rate, spin–orbit coupling, O₂ reaction pathway, or ROS
   yield is established by these calculations (see *Propensity vs. rate/yield* below).

4. **Differences are modest.** YOL (pyridinium acceptor) is blue-shifted by ≈0.1 eV relative to the two
   quinolinium dyes and has slightly more LUMO character on the bridge; the two quinolinium dyes are
   electronically indistinguishable. The N-alkyl tails are electronically decoupled from the π system
   (≤2.5 % of any frontier orbital); YBL-OH's hydroxy tail adds a tail-localized oxygen lone-pair
   orbital just below the π-HOMO that does not participate in S₁. The three dyes' differing behaviors
   in solution therefore most likely reflect their **environment** (aggregation state, phase
   localization) rather than different intrinsic electronic structures.

## What was computed

| Stage | Method | Key settings |
|---|---|---|
| Identity/structure | RDKit 2025.09.5 | SMILES from supplied identities; formula checks passed (C41H41N2OS⁺, C42H43N2S⁺, C38H41N2S⁺; charge +1, singlet); ETKDGv3 + MMFF94 3D |
| Geometry + minimum check | ORCA 6.1.1 | B3LYP-D3(BJ)/def2-SVP, gas phase, Opt Freq, TightSCF, RIJCOSX; 0 imaginary frequencies for all three |
| Torsion/RIM analysis | RDKit on optimized coordinates | TPA N angle sum, propeller phenyl twists, quinoline/pyridine–vinylene, vinylene–thiophene, thiophene–phenylene torsions |
| ω tuning | ORCA 6.1.1 custom LC-wPBE(ω)/def2-TZVP | `%method Exchange X_LRCPBE / Correlation C_PBE / LDAOpt C_PWLDA / RangeSepEXX true / RangeSepMu ω`; IP theorem ε_HOMO(ω) = −IP(ω), IP = E(+2) − E(+1) vertical ΔSCF; 5-point grid ω = 0.10–0.22 bohr⁻¹ + interpolation + verification at ω* |
| Excited states | ORCA 6.1.1 TDDFT/TDA, LC-wPBE(ω*)/def2-TZVP | 6 singlet + 4 triplet roots on the S₀ minima; NTOs for the lowest states |
| Spatial analysis | numpy on `orca_2json` exports | Mulliken gross populations per atom → five structural fragments (H assigned to nearest heavy atom); no cross-code electronic-structure mixing |

All electronic-structure quantities come from one code (ORCA 6.1.1); a cross-code check on H₂O showed
that PySCF's `lcwpbe` agrees on orbital energies (≈2 mEh) but not on total energies (≈0.16 Eh), so the
ΔSCF tuning and the wavefunction analysis were kept entirely within ORCA.

## Intermediate results

### Optimally-tuned range separation (IP theorem, LC-wPBE(ω)/def2-TZVP)

| dye | ω* (bohr⁻¹) | bracket | IP at ω* (eV) | ε_HOMO at ω* (eV) | \|f(ω*)\| residual (eV) |
|---|---|---|---|---|---|
| YBL-OH | 0.1511 | [0.13, 0.16] | 8.311 | −8.31 | 0.003 |
| YBL | 0.1503 | [0.13, 0.16] | 8.253 | −8.26 | 0.003 |
| YOL | 0.1542 | [0.13, 0.16] | 8.285 | −8.29 | 0.002 |

The near-linearity of f(ω) = ε_HOMO + IP over the grid and the ≤3 meV residuals at ω* validate the
per-molecule tuning.

### Low excited states (TDDFT/TDA, LC-wPBE(ω*)/def2-TZVP, vertical at the S₀ minima)

| quantity | YBL-OH | YBL | YOL |
|---|---|---|---|
| S₁ (eV / nm) | 2.012 / 616.2 | 2.002 / 619.4 | 2.109 / 587.8 |
| f(S₁) | 1.97 | 2.21 | 2.03 |
| S₁ character | HOMO→LUMO, w = 0.910 | HOMO→LUMO, w = 0.911 | HOMO→LUMO, w = 0.916 |
| S₂ (eV, f) | 2.999 (0.67) | 3.016 (0.76) | 3.183 (0.78) |
| T₁ (eV) | 1.141 | 1.113 | 1.192 |
| T₂ (eV) | 2.066 | 2.070 | 2.193 |
| **ΔE_ST (eV)** | **0.871** | **0.889** | **0.917** |
| KS HOMO–LUMO gap (eV) | 3.60 | 3.55 | 3.70 |

### Geometry (B3LYP-D3(BJ)/def2-SVP minima, 0 imaginary frequencies each)

| descriptor | YBL-OH | YBL | YOL |
|---|---|---|---|
| TPA N angle sum (deg) | 360.0 | 360.0 | 360.0 |
| TPA phenyl twists (deg) | 131.9 / 130.0 | 131.1 / 130.5 | 130.6 / 130.5 |
| quinoline/pyridine–vinylene (deg) | −1.1 | −0.6 | 176.5 (3.5° from planar) |
| vinylene–thiophene (deg) | −1.1 | 179.5 (0.5° from planar) | 178.6 (1.4° from planar) |
| thiophene–phenylene (deg) | −0.2 | −0.2 | −0.2 |
| vinylene dihedral (deg) | −179.8 (E) | 180.0 (E) | 178.7 (E) |

### Spatial character (Mulliken gross populations of the cation at ω*)

| share (%) | YBL-OH | YBL | YOL |
|---|---|---|---|
| HOMO on donor | 51.9 | 51.6 | 52.2 |
| HOMO on linker | 27.4 | 27.6 | 28.0 |
| HOMO on bridge | 15.3 | 15.2 | 15.1 |
| HOMO on acceptor | 5.3 | 5.4 | 4.6 |
| LUMO on acceptor | 52.0 | 51.8 | 46.2 |
| LUMO on bridge | 37.9 | 38.4 | 42.7 |
| LUMO on donor | 2.5 | 2.4 | 2.4 |
| tail in any frontier orbital (max) | ≤2.5 | ≤2.5 | ≤2.5 |
| HOMO–LUMO population overlap | 29.7 | 29.5 | 29.0 |

The S₁ hole sits on the donor/linker side and the particle on the bridge/acceptor side in all three
dyes — a donor→acceptor charge-transfer excitation that retains ≈29 % hole–particle co-location
(partial local π→π* character), which is why the transitions remain very bright despite their CT nature.

## Propensity vs. rate/yield

The small, nearly identical ΔE_ST values (0.87–0.92 eV) and low T₁ energies establish that all three
dyes are **energetically poised** for ISC and subsequent triplet chemistry: neither dye is
energetically excluded from ROS photosensitization, and no dye stands out as having a substantially
larger driving force. What these calculations **do not** establish is any rate or yield: ISC rates
require spin–orbit coupling matrix elements (formally forbidden in these light-atom systems except as
enabled by the heavy Br counter-ion, which was not included), triplet lifetimes, and O₂ encounter
dynamics; ROS quantum yields require the full triplet-state photochemistry. The observed light-dependent
DCFH signal at 470 nm is therefore *consistent with* the computed propensity for all three dyes, but
the computations do not explain *why the signals differ* between dyes — if they do — because that
difference must arise from rates, localization, or aggregation, which are outside the present scope.
The T₁ energies exceed the singlet-oxygen energy (≈0.98 eV) by only 0.13–0.21 eV, so Type-II energy
transfer is energetically allowed but only marginally.

## Limitations

- Gas-phase calculations; no PBS/DMSO/ethanol solvent, no ion pairs, no aggregates.
- Vertical excitations at S₀ minima only; no relaxed excited states, no emission/0–0 energies, no
  Stokes shifts, so computed wavelengths are not directly comparable to measured emission maxima.
- TDA with 6 singlet / 4 triplet roots; higher states and full response could shift values by
  ~0.05–0.1 eV.
- Mulliken populations are basis-set dependent; used qualitatively (fragment shares).
- ω* from linear interpolation over a 5-point grid (residual ≤3 meV).
- Single low-energy conformer per dye; the alkyl tails' conformational space was not exhaustively
  searched (π-system descriptors are insensitive to tail conformation).
- The Br⁻ counter-ions were not included; they could affect SOC-mediated ISC in reality.

## Unresolved questions

- Do the three dyes actually differ in ROS yield under the stated conditions, and if so, is the
  difference due to ISC rate (SOC environment near Br⁻), triplet lifetime, aggregation, or dye
  localization?
- What are the emission maxima and Stokes shifts (requires excited-state geometry optimization and
  solvated/aggregated models)?
- Does the YBL-OH tail hydroxyl (n(O) orbital just below the π-HOMO) play any role in aggregation or
  membrane anchoring that modulates its photophysics despite being electronically decoupled?

## Artifact index

All paths are relative to the workspace root. Key artifacts:

- Structures and identities: `code/build_molecules.py`,
  `outputs/execution_jobs/job_58b03b4b0aad401b84170ea01d1c7991/outputs/structures/build_report.json`
- Optimized geometries: `outputs/execution_jobs/job_bc3747952c944a459fdfd60f0d8904ad/orca_ybl_oh_optfreq.xyz`,
  `outputs/execution_jobs/job_2b3ca0029f094065a81fb9be9c250633/orca_ybl_optfreq.xyz`,
  `outputs/execution_jobs/job_ca5ba4ccb11343ed83926499e7601f8a/orca_yol_optfreq.xyz`
- Frequency confirmations (0 imaginary modes): stdout logs of jobs `job_c176876fff6a47da9b0ed3cb5d25fc45`
  (YBL-OH), `job_f02a68dd546b45fc8841dba93ada7e30` (YBL), `job_f81d03f2c286429f849fa8dbcfa77937` (YOL)
- Torsion analysis: `outputs/execution_jobs/job_f02e12d8c33044d18a16ad66fbf909b6/outputs/analysis/geometry_report.json`,
  `.../torsion_table.csv`
- ω tuning: `outputs/execution_jobs/job_d3854ccb10d74125a7d7637a2ba92b5f/outputs/analysis/tuning_summary.json`,
  `.../tuning_table.csv`; input decks generated by `code/generate_orca_decks.py` from `code/tuning_spec.json`
- TDDFT decks: `outputs/execution_jobs/job_15f5314cd3144bc28816632d9f2c4cff/outputs/tddft_inputs/`
- TDDFT outputs (stdout logs): jobs `job_9320b7d72d5e4eb98261a0e0a353eb91` (YBL-OH S),
  `job_38291c822f31444b91762d6ecf524110` (YBL-OH T), `job_a3052584d77047fabf9b4dff9376019e` (YBL S),
  `job_61ae595d5e9e4326b73eb7e817ef46d5` (YBL T), `job_cf7cfebe8e8941198b79392a07e54856` (YOL S),
  `job_42fbc97c4d594a7b88cde4ef076f9a42` (YOL T); dication verification SCFs: jobs
  `job_afeaa934b82641f0909ef8672a4ace38`, `job_fc6502ca03054a04a653ce9e19f34ece`, `job_febcccae8b884cf9ac6509daba83bdf2`
- Wavefunction exports: `outputs/execution_jobs/job_cf3d085cae7148688088190f245df64c/ybl_oh_w0.1511_tddft_singlet.json`,
  `outputs/execution_jobs/job_dcf0b74451874d0b8c122cc642adb0ad/ybl_w0.1503_tddft_singlet.json`,
  `outputs/execution_jobs/job_88cc0bb657ec4e3faf053745565bbdfb/yol_w0.1542_tddft_singlet.json`
- Final assembly: `outputs/execution_jobs/job_eee32fa980944085a0882cf0e56256be/outputs/analysis/final_analysis.json`,
  `.../excitations_table.csv`; analysis code `code/analyze_results.py`

Every scientific quantity above was produced by managed jobs (ORCA native jobs and sandboxed analysis
programs) that converged normally; no external network access was used.
