# How [FeIII(O2)(12-TMC)]+ initiates oxidation of N,N-dimethylaniline

## Direct answer

- **Mechanism.** The side-on high-spin (S = 5/2) [FeIII(O2)(12-TMC)]+ starts DMA oxidation by **hydrogen-atom abstraction (HAT) from an N–CH3 C–H bond to one peroxo oxygen**, inside an oxidant·DMA encounter complex.
  - The HAT transition state is a validated first-order saddle: one imaginary mode at −1818.5 cm⁻¹, 97 % H motion.
  - ΔG‡(213.15 K) = **+21.9 kcal/mol** from the reactant complex (RC).
  - Relative to separated reactants at 1 M, the TS lies at **+25.6 kcal/mol**.
  - Electronic values: ΔE‡ = 24.9 kcal/mol from the RC and 18.7 kcal/mol from separated reactants.
  - Level: B3LYP-D3BJ/def2-TZVP, CPCM(MeOH), on def2-SVP geometries.
- **Rejected alternatives.**
  - Outer-sphere electron transfer: ΔG = **+41.4 kcal/mol**. This reaction energy is itself a lower bound on any ET barrier.
  - Concerted O-atom transfer to N (N-oxide): the relaxed N–O scan passes through a point **28.6 kcal/mol above the RC** (electronic). That is already higher than the HAT TS on the same scale (24.9).
- **Origin of the reactivity.** The oxidant is not a strong one-electron acceptor. It reacts because its O2 unit carries O-centred radical character:
  - About one unpaired electron sits on O2 (Löwdin spin +0.51 on each O), aligned with high-spin Fe (spin 3.77).
  - O–O = 1.37 Å, which is superoxo-like.
  - So the complex behaves as FeIII-peroxo ↔ FeII-superoxo, and a peroxo O abstracts H• like an oxyl radical.
- **Initial outcome.** The first product is an **α-aminoalkyl radical, PhN(CH3)CH2•**, hydrogen-bonded to a high-spin **FeII–OOH**.
  - It is uphill: ΔG = +17.0 kcal/mol relative to the RC and +18.6 kcal/mol for the separated products.
  - A direct OH "rebound" to a carbinolamine was not found.
  - This step is clearly separate from the strongly exergonic N-demethylation products, PhNHCH3 + CH2O (overall ΔG = −39.6 kcal/mol). Those require further steps that were not computed.

## Models, states and balance

- **Reference.** All relative energies use one balanced reference: [Fe(O2)(12-TMC)]+ (C12H28FeN4O2, charge +1, S = 5/2) + DMA (C8H11N, singlet). Total composition C20H39FeN5O2, charge +1.
- **Inputs.** Encounter structures were built from `data/iron_peroxo.xyz` and `data/dma.xyz` with `code/assemble_encounter.py`. All 67 atoms are retained.
- **Atom numbering** (0-based, ORCA): Fe 1, peroxo O 32/33, DMA N 47, attacked methyl C 54, transferred H 60.
- **Spin states.**
  - Oxidant: S = 5/2 is the lowest. S = 3/2 is +1.2 kcal/mol (ΔG, 213 K; ΔE −0.3). The S = 1/2 structure kept two imaginary modes and was discarded.
  - HAT TS: the S = 5/2 and S = 3/2 TSs are isoenergetic (ΔΔE 0.02, ΔΔG 0.00 kcal/mol). The quartet is the ferrimagnetic counterpart, with DMA spin −0.65. No spin crossing is needed, so the S = 5/2 surface is used throughout.
  - Fe(II) species (S = 2) are high spin. The Fe-oxo used for the OAT/hydroxylation references is a sextet; its quartet is 2.8 kcal/mol higher (SVP).
- **Balanced reactions** (definitions in `code/configs/thermo_reactions.json`):
  - ET: [Fe(O2)]+ + PhNMe2 → [Fe(O2)]0 + PhNMe2•+
  - HAT: [Fe(O2)]+ + PhNMe2 → [Fe(OOH)]+ + PhN(CH3)CH2•
  - OAT: [Fe(O2)]+ + PhNMe2 → [Fe(O)]+ + PhN(O)Me2
  - Hydroxylation: [Fe(O2)]+ + PhNMe2 → [Fe(O)]+ + PhN(CH3)CH2OH
  - Release: PhN(CH3)CH2OH → PhNHCH3 + CH2O
  - All are atom- and charge-balanced (C20H39FeN5O2, +1).

## Methods and action sequence

All work used managed tools: ORCA 6.1.1 via `submit_native_job`, and analysis scripts via `submit_analysis_program` in the `core` runtime.

1. **Assemble encounters.** Built rigid encounter structures (`code/assemble_encounter.py`).
2. **Optimize and characterize all species** (`code/orca/*.inp`):
   - Level: UKS/RKS B3LYP-D3BJ/def2-SVP, def2/J RIJCOSX, CPCM(Methanol), DefGrid2, TightSCF.
   - Every minimum has 0 imaginary frequencies. Two spurious small modes (DMA•+, N-methylaniline) were removed by displacing along them and re-optimizing with VeryTightOpt.
3. **Locate the HAT TS.**
   - Relaxed scans were too slow and were cancelled. Instead: constrained-optimization guess → OptTS (sextet and quartet).
   - Analytic Hessians on 8 MPI ranks; 16-rank runs exceeded the memory limit.
4. **Check TS connectivity.** Displaced the TS ±0.3 Å along the imaginary mode (`code/displace_ts_mode.py`) and optimized each side.
   - + side → product complex (PC), confirmed by its Hessian (0 imaginary, lowest 20.1 cm⁻¹).
   - − side → reactant-like basin: C–H 1.103 Å, O–H 2.405 Å, side-on O2 restored, 1.1 kcal/mol above the RC. I stopped this run after 27 cycles, before full convergence, to free cores.
5. **Probe the OAT channel.** Relaxed N47–O32 scan at 2.30, 1.95 and 1.60 Å (LooseOpt), starting from a relaxed N–O 2.70 Å encounter.
6. **Test rebound.** Relaxed C54–O32 scan from the PC, 2.60 → 1.50 Å.
7. **Improve electronic energies.** def2-TZVP single points on all stationary points and OAT scan points.
   - Two dielectrics bracket the 1:1 TFE/MeOH mixture: CPCM(Methanol, ε 32.6) and CPCM(ε 26.726, n 1.2907; 2,2,2-trifluoroethanol).
   - **Why implicit solvent:** both components are polar protic and their dielectric constants are similar. Explicit H-bonding, for example TFE to the peroxo, is **not** modelled.
8. **Thermochemistry** (`code/thermo_analysis.py`):
   - Temperatures: **213.15 K** (experimental) and 298.15 K.
   - G = E(TZVP) + G_corr(SVP).
   - G_corr = ZPE + RRHO thermal enthalpy − T·S, with Grimme quasi-RRHO vibrational entropy (ω0 = 100 cm⁻¹), σ = 1, and S_el = R ln(2S+1).
   - 1 mol/L standard state: add RT ln(RT/P°) to each species. That is +1.21 kcal/mol at 213 K and +1.89 kcal/mol at 298 K.
   - Imaginary TS modes are excluded.
   - ΔE = electronic only; ΔH = E + H_corr; ΔG = E + G_corr.
9. **Charge and spin analysis.** Distances and Löwdin charges/spins (`code/geom_spin_analysis.py`).

## Key results

Level: TZVP-CPCM(MeOH)//SVP, kcal/mol. Source: `outputs/analysis/thermo_tz_Methanol.csv`. The TFE-dielectric values in `thermo_tz_TFE.csv` differ by ≤ 0.3.

| Quantity (reference) | ΔE | ΔH 213 K | ΔG 213 K | ΔG 298 K |
|---|---|---|---|---|
| ET, separated (reactants) | 42.96 | 41.93 | 41.41 | 41.21 |
| HAT, separated products (reactants) | 19.83 | 18.79 | 18.63 | 18.55 |
| OAT → N-oxide + Fe=O (reactants) | 2.49 | 3.61 | 4.87 | 5.31 |
| RC formation (reactants) | −6.21 | −4.80 | 3.66 | 7.20 |
| HAT TS S=5/2 (RC) | 24.93 | 20.98 | 21.89 | 22.17 |
| HAT TS S=5/2 (reactants) | 18.72 | 16.18 | 25.55 | 29.38 |
| HAT TS S=3/2 (reactants) | 18.74 | 16.11 | 25.55 | 29.42 |
| PC (RC) | 17.57 | 16.60 | 17.00 | 17.11 |
| PC → separated HAT products (PC) | 8.48 | 6.98 | −2.03 | −5.75 |
| C–H BDFE of DMA methyl | 93.85 | 86.40 | 82.54 | 81.04 |
| O–H BDFE of Fe–OOH | 74.02 | 67.61 | 63.91 | 62.48 |
| Hydroxylation → carbinolamine + Fe=O (reactants) | −43.40 | −41.38 | −40.85 | −40.64 |
| Carbinolamine → PhNHMe + CH2O | 12.43 | 8.94 | 1.26 | −1.76 |
| Overall → PhNHMe + CH2O + Fe=O (reactants) | −30.97 | −32.44 | −39.60 | −42.40 |

**Worked example of the arithmetic** (HAT TS vs RC, 213.15 K, 1 Eh = 627.509 kcal/mol):
- Electronic energies (TZVP-MeOH): E(TS) = −2473.099913 Eh; E(RC) = −2473.139641 Eh.
  - ΔE = 0.039728 × 627.509 = **24.93 kcal/mol**.
- Free-energy corrections: G_corr(TS) = 0.554397 Eh; G_corr(RC) = 0.559237 Eh.
  - ΔG = (0.039728 − 0.004840) × 627.509 = **21.89 kcal/mol**.

**Imaginary modes.** All minima have 0 imaginary frequencies. TS(S=5/2) has one at −1818.5 cm⁻¹; TS(S=3/2) has one at −1698.1 cm⁻¹.

**OAT scan** (electronic only; ΔE relative to the RC, TZVP-MeOH; job IDs in `outputs/analysis/job_map.md`):

| N–O (Å) | ΔE (kcal/mol) |
|---|---|
| 2.70 | 2.7 |
| 2.30 | 10.6 |
| 1.95 | 28.6 |
| 1.60 | 4.1 |

- At 1.60 Å the O–O bond has cleaved (2.91 Å) and the structure is Fe–oxo (Fe–O 1.73 Å, O spin 0.74) plus an Fe-bound N-oxide.
- These are constrained scan points, not a located saddle point. Any path from N–O 2.30 to 1.60 Å must cross N–O = 1.95 Å. So, if the relaxed point there is the lowest structure at that N–O distance, the OAT barrier along this approach is at least about 28.6 kcal/mol. That exceeds the validated HAT TS at 24.9.
- OAT thermodynamics depend strongly on the basis set: ΔE is 12.4 at SVP and 2.5 at TZVP. The kinetic ordering is the same at SVP (27.8 vs 24.1).

**Electronic-structure evidence** (`outputs/analysis/geom_spin.json`, Löwdin):

| Quantity | Free oxidant | RC | TS | PC |
|---|---|---|---|---|
| O2-unit spin | 1.01 | 0.99 | 0.49 | 0.20 |
| DMA-fragment spin | – | 0.00 | 0.66 | 0.96 |
| DMA-fragment charge | – | ≈ 0 | +0.21 | +0.13 |
| Fe spin | 3.77 | 3.78 | 3.67 | 3.66 (high-spin FeII) |
| O–O (Å) | 1.37 | 1.37 | 1.44 | 1.47 |
| C54–H60 (Å) | – | 1.10 | 1.38 | 1.98 |
| O32–H60 (Å) | – | 2.38 | 1.21 | 0.99 |
| N47–C54 (Å) | – | 1.454 | 1.400 | 1.380 |

- One electron and one proton move together to the O2 unit (O–O lengthens toward hydroperoxo 1.47 Å). This is a radical HAT with partial charge transfer at the TS, not a stepwise ET–PT: the separated ET intermediate lies 41 kcal/mol up.
- In the PC the substrate radical sits on C54 (spin 0.57) and is delocalised onto N47 (0.20). The C–N bond has partial double-bond (iminium-like) character.
- The driving force is limited because the Fe(OO–H) bond (BDFE 63.9) is weaker than the methyl C–H bond (82.5), which explains why HAT is uphill (+18.6).

**Rebound scan** (SVP, ΔE relative to the PC):

| C–O (Å) | ΔE (kcal/mol) |
|---|---|
| 2.60 | 2.4 |
| 2.325 | 11.8 |
| 2.05 | 10.2 |
| 1.775 | 41.0 |
| 1.50 | 11.4 |

- At 2.05 Å the H moves back onto C (reverse HAT): DMA spin goes to 0 and the O2 unit spin returns to 0.99.
- At 1.50 Å the C–N bond breaks (N–C 3.19 Å).
- No low-barrier collapse of the radical pair to the carbinolamine was found. The hydroxylation/N-demethylation products are very exergonic thermodynamically, but they need subsequent steps that this study did not resolve.

## Interpretation and limitations

- **What is robust:** the mechanistic ranking HAT < OAT ≪ ET. It holds at both basis sets, both dielectrics, and both temperatures.
- **The absolute barrier is too high for the experiment.** ΔG‡ = 21.9 kcal/mol at 213 K gives k ≈ 1.6×10⁻¹⁰ s⁻¹ (Eyring), but the reaction is observed at 213 K.
  - Likely causes, which I did not test: B3LYP overestimating the barrier, missing H-tunnelling (−1818 cm⁻¹ mode), implicit solvation without TFE H-bond activation, and sampling only one RC conformer.
- **Not done:**
  - No OAT saddle point was optimized; only scan bounds.
  - The reactant-side relaxation was stopped before convergence.
  - Later steps of the radical (e.g. oxidation to the iminium ion, or O2-derived routes to the carbinolamine) were not computed.
  - No functional or multireference benchmark.
- **Infrastructure.** Two Hessians failed on memory and were rerun on fewer ranks. Cancelled scans and TS guesses are listed in `outputs/analysis/job_index.txt`. One early cancelled scan (`job_eb339f1e…`) has a missing result index; it contributes no evidence.

## Output paths

| Content | Path |
|---|---|
| Structured results | `report/results.json` |
| Job/species map | `outputs/analysis/job_map.md` |
| Thermochemistry | `outputs/analysis/thermo_{tz_Methanol,tz_TFE,svp}.{csv,json}` |
| Geometry/spin analysis | `outputs/analysis/geom_spin.json` |
| Stationary structures | `outputs/structures/stationary/` |
| Hessians | `outputs/hessians/` |
| OAT scan | `outputs/structures/oat_scan/` |
| Rebound scan | `outputs/structures/rebound_scan/` |
| TS-mode displacements | `outputs/structures/irc_displaced/`, `outputs/structures/irc_minus/` |
| Native outputs | `outputs/execution_jobs/<job_id>/stdout.log` |
| Inputs and scripts | `code/` |
