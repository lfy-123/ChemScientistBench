# SiN + isoprene → C5H7NSi + H: is the silicon–nitrogen ring target reachable, and by what mechanism?

Paper `paper_9455a82229de2427`. All numbers below come from managed ORCA 6.1.1 / xTB 6.7.1 jobs recorded in this
run; every file cited is listed with its SHA256 in `outputs/analysis/hashes.sha256` and in the `artifacts` array of
`report/results.json`.

## 1. Direct answer

**Yes.** The atomic‑H‑loss channel

```
SiN + C5H8 (isoprene)  ->  C5H7NSi (target, neutral singlet)  +  H
```

is exothermic by **−173.8 kJ/mol** at 0 K using E0 = E(electronic) + ZPE (−162.2 kJ/mol before the ZPE
correction), against the supplied observation of **−162 ± 27 kJ/mol**, and a complete connected mechanism exists
whose every stationary point lies below the separated reactants. At the supplied collision energy of
25 ± 1 kJ/mol no adiabatic barrier blocks the channel. The mechanism is

1. **barrierless N1–C4 association** of SiN with the isoprene C4 terminus, giving an open N‑adduct
   (0 K E0 −229.5 kJ/mol s‑trans, −230.5 kJ/mol s‑cis, −227.6 kJ/mol for a third relaxed conformer);
2. **diene rotation** to the s‑cis form (61.0 kJ/mol electronic torsion barrier in the adduct, versus
   29.1 kJ/mol for free isoprene);
3. **Si–C1 ring closure** through a first‑order saddle at −194.8 kJ/mol (imaginary mode −192.18 cm⁻¹),
   barrier 35.8 kJ/mol from the s‑cis adduct or 32.8 kJ/mol from the relaxed conformer, giving the ring
   minimum **Int2** at −217.1 kJ/mol;
4. **1,3‑hydrogen shift C4 → N** through the highest saddle of the path at −81.8 kJ/mol (imaginary mode
   −1470.75 cm⁻¹), barrier 135.3 kJ/mol, giving **Int3** at −332.8 kJ/mol with N–H 1.01 Å;
5. **hydrogen shift C1 → Si** through a saddle at −247.3 kJ/mol (imaginary mode −1026.63 cm⁻¹),
   barrier 85.5 kJ/mol, giving **Int4** at −367.7 kJ/mol with Si–H 1.50 Å and N–H 1.01 Å;
6. **Si–H bond fission**, endothermic by 193.9 kJ/mol, reaching the separated target + H asymptote at
   −173.8 kJ/mol.

Stoichiometry and arithmetic of the channel energy (all values from `energetics.json`):

```
reactants : E0(SiN)      = -344.08141115 Eh
            E0(isoprene) = -195.13220595 Eh
            sum          = -539.21361710 Eh        (common separated-reactant reference)

products  : E0(target)   = -538.78254100 Eh
            E0(H)        =   -0.49727169 Eh   (free atom, ZPE identically zero)
            sum          = -539.27981269 Eh

DeltaE0   = (-539.27981269) - (-539.21361710) = -0.06619559 Eh
          = -0.06619559 x 2625.4996 kJ/mol    = -173.8 kJ/mol

electronic-only:  DeltaEel = -0.06175760 Eh = -162.2 kJ/mol
ZPE correction  :  -11.6 kJ/mol
```

Atom balance (recomputed from the identity geometries, `stoichiometry.json`): 15 atoms / 59 electrons on both
sides, Si 1/1, N 1/1, C 5/5, H 8/8; the departing hydrogen is one of the eight isoprene hydrogens.

## 2. States, references and what the comparison means

* **Reactants.** SiN is the supplied neutral doublet diatomic (`X²Σ`), r(Si–N) = 1.573 Å, optimised and
  vibrationally characterised (0 imaginary modes). Isoprene is the supplied neutral singlet C5H8, optimised in its
  s‑trans form.
* **Target.** The supplied C5H7NSi connection graph was built and optimised as a neutral **singlet** (N–H 1.012 Å,
  Si–N 1.786 Å, Si–C1 1.837 Å, no imaginary modes). The identical constitution optimised as a **triplet** lies
  **216.4 kJ/mol** higher and has an imaginary mode (−100.02 cm⁻¹), so the supplied singlet assignment is the one
  consistent with the computed surface.
* **Reference.** Every relative energy in this report uses the same 0 K E0 reference E0(SiN) + E0(isoprene) =
  −539.21361710 Eh. Stationary points use E0 = E(electronic) + ZPE. **Relaxed‑scan points carry no ZPE** and are
  therefore quoted against the electronic‑only reference (−539.32923105 Eh); the two scales differ by about
  12 kJ/mol on this channel and are never mixed within a single comparison.
* **What the energy comparison does *not* mean.** Agreement of a computed 0 K energy difference with a channel
  energy derived from translational‑energy release is a compatibility check. It does not identify the detected
  isomer, and the computational model (composite meta‑GGA, harmonic ZPE, no relativistic, spin–orbit or thermal
  corrections) has no calibrated error bar for this system. The ±27 kJ/mol is an experimental uncertainty.

## 3. Action sequence (managed jobs only)

| stage | what was done | native level | job |
|---|---|---|---|
| reactants | SiN, isoprene opt+Freq; free H atom single point | UKS/RKS r2SCAN‑3c | `job_40e7a4e0…`, `job_764742a0…`, `job_202befd6…` |
| target | singlet and triplet opt+Freq | RKS/UKS r2SCAN‑3c | `job_6572e4c2…`, `job_75174759…` |
| prescreen | GFN2‑xTB optimisation of candidate entrances | xTB 6.7.1 | `job_a2564e69…` etc. |
| entrance | relaxed N1–C4 scans both directions (9 points each) | UKS r2SCAN‑3c LooseOpt | `job_c1dbadfb…`, `job_55caceca…` |
| conformers | adduct torsion scans; free‑isoprene torsion | LooseOpt scans | `job_cc87e77a…`, `job_2be7aec1…` |
| minima | Int1 (s‑trans), Int1 (s‑cis), Int2, Int3, Int4 opt+Freq | TightOpt + Freq | `job_6ff640ca…`, `job_f17023f7…`, `job_3aea6fb8…`, `job_1013209c…`, `job_3f9b4114…` |
| ring closure | Si–C1 closure and opening scans; OptTS+Freq | LooseOpt scan, OptTS | `job_376a32c8…`, `job_dcf0ce37…`, `job_05e2535b…` |
| H shifts | H14 C4→N and H8 C1→Si scans; OptTS+Freq ×2 | LooseOpt scan, OptTS | `job_a5e0801d…`, `job_567a70ff…`, `job_fd19adc2…`, `job_2c94235d…`, `job_fc8248f5…` |
| H release | Si–H exit scans from Int4 and from the target | LooseOpt scan | `job_36fed75d…`, `job_ebe0a1fd…` |
| IRC | three saddles, two directions each; second generation with 45 iterations | IRC | `job_cb1c145b…`, `job_03d02066…`, `job_e47fe0cf…`, `job_8497452f…`, `job_c401e40f…` |
| endpoint relax | relax the two open‑adduct IRC/scan endpoints | TightOpt + Freq | `job_568fe285…`, `job_5362dab8…` |
| fine scan | H8 scan 1.70→1.40 Å in 0.05 Å steps | LooseOpt scan | `job_bb793321…` |
| analysis | energetics, mechanism table, connection geometry, wave‑14 analysis, final table, stoichiometry | authored Python (`core`) | `job_5c6f917e…`, `job_9588cda9…`, `job_592fecd6…`, `job_55ca05e2…`, `job_02972a6f…`, `job_f5d94f49…` |

Method (all native jobs): ORCA 6.1.1, composite **r2SCAN‑3c** (r²SCAN meta‑GGA + D4 + gCP), `TightOpt`/`LooseOpt`
with `TightSCF`, `Freq` or `OptTS`+`Freq`, `IRC Direction both`, `%geom Scan` relaxed scans; charge 0 throughout;
doublets for all 15‑atom radicals (⟨S²⟩ 0.765–0.797), singlets for isoprene and the target. Temperature: 0 K
(stationary‑point E0), gas phase, isolated molecules.

## 4. Important intermediate results

* **Highest stationary point of the whole path** is the C4→N saddle at **−81.8 kJ/mol**, i.e. 81.8 kJ/mol *below*
  the separated reactants; every minimum lies lower still (deepest: Int4, −367.7 kJ/mol). The path is therefore
  adiabatically barrierless in the entrance direction — this is what makes it accessible at 25 kJ/mol.
* **Ring closure is not a barrier problem but a conformational one.** The ring‑closure saddle has a modest
  35.8 kJ/mol barrier from the s‑cis adduct, and the relaxed open conformer reached from both the ring‑opening scan
  and the ring‑closure backward IRC (−227.6 kJ/mol) sits only 2.9 kJ/mol above the s‑cis minimum, so the effective
  barrier is 32.8 kJ/mol.
* **The H8 (C1→Si) saddle needed a second attempt.** The first OptTS (`job_2c94235d…`) never converged; its
  −83.12 cm⁻¹ mode belongs to the starting geometry and is **not** used. A 0.05 Å scan located the switch between
  Si–H 1.50 Å (C1–H 1.27 Å) and 1.45 Å (C1–H 2.77 Å); restarting OptTS from that maximum with an explicit start
  Hessian converged to a genuine first‑order saddle at −247.3 kJ/mol with a single imaginary mode at
  −1026.63 cm⁻¹, H8 bridging C1 (1.567 Å) and Si (1.651 Å).
* **The last step is the bottleneck in practice.** Int4 is 367.7 kJ/mol below the reactants, so reaching the
  target + H asymptote costs 193.9 kJ/mol of internal energy. Exit scans from both Int4 and the target geometry rise
  monotonically with Si–H distance over 1.50–3.60 Å, and at 3.60 Å the remaining 14 atoms reproduce the optimised
  target to 0.005 Å (largest interatomic‑distance deviation), confirming that the asymptote is the target and not a
  rearrangement product.
* **Spin and connectivity bookkeeping.** Each intermediate retains all eight isoprene hydrogens plus the SiN unit
  (verified by covalent‑radius attachment tables for every species and every IRC endpoint). The hydrogen that
  leaves is the original C1 hydrogen (H8): on the path it moves C1→Si (Int4) and then departs from Si.

## 5. Evidence for the connections, and where the coverage stops

* **TS_ring**: OptTS+Freq converged (one imaginary mode); forward IRC converged to the Int2 side (Si–C1 2.02 Å);
  the backward IRC descends monotonically by 19 kJ/mol but hits the 45‑iteration ceiling at Si–C1 3.39 Å,
  N–Si–C1 63.5°. Relaxing that endpoint converges (no imaginary modes) to the same conformer as relaxing the
  ring‑opening scan endpoint (distance‑matrix rms 0.006 Å). **The saddle→minimum connection is therefore closed by
  saddle + IRC + endpoint relaxation, not by a converged IRC branch.**
* **TS_H_C4N**: both IRC branches are monotonic and reach the Int2 side (H14–N 2.07 Å) and Int3 side (H14–N 1.01 Å).
* **TS_H_C1Si_v2**: forward IRC converged to the Int3 side; the backward branch descends monotonically to Int4 but
  also stops at the iteration ceiling; its endpoint matches Int4 to 0.09 Å rms in the distance matrix.
* **Entrance**: the N1–C4 dissociation scan is monotonic with no maximum over 1.43–3.50 Å, so association is
  barrierless *within that window*; the 3.80 Å point is excluded because ORCA failed in PROPERTIES there. No
  entrance saddle was searched.
* **Failed / excluded evidence:** the first H8 OptTS (non‑converged) and its IRC, and a pysisyphus/xTB NEB for the
  open‑adduct→ring link (partial success, converged = False, intermediate images ≈360 kJ/mol above the reactants).
  Neither contributes any number to the path above; both are documented in `results.json`.
* **Not covered:** other C5H7NSi isomers and other entrance channels (Si‑bound adducts), a full conformer search,
  transition states for association, rates, lifetimes, branching fractions, temperature/pressure dependence, and
  any dynamical treatment of the 25 kJ/mol collision.

## 6. Interpretation limit

The observed channel fixes only the stoichiometry (atomic H loss) and the channel energy. The supplied target is a
defined object for a bounded mechanism investigation, not a measured assignment. What is established here is that
(a) the target + H channel has a computed 0 K energy compatible with the observation, (b) a continuous,
atom‑ and hydrogen‑conserving mechanism connects intact SiN + isoprene to that channel, and (c) every stationary
point on that mechanism is accessible at the supplied collision energy, with the deep Int4 well as the practical
bottleneck. It is **not** established that the detected C5H7NSi is this isomer, that other mechanisms do not
compete, or that the channel has a large branching fraction.

## 7. Files

* Machine‑readable results: `report/results.json` (15 models, 35 operations, 56 artifacts, 35 results,
  5 claims, 6 validations).
* Consolidated numerical evidence:
  `outputs/analysis/energetics.json`, `outputs/analysis/final_energetics_v2.json`,
  `outputs/analysis/mechanism_table.json`, `outputs/analysis/connection_geometry.json`,
  `outputs/analysis/wave14_analysis.json`, `outputs/analysis/stoichiometry.json`.
* Identity geometries: `outputs/analysis/identity/<model>.xyz`.
* Native inputs and outputs: `outputs/execution_jobs/<job_id>/input.inp` and `stdout.log`; generated decks under
  `outputs/execution_jobs/job_c2176544…/outputs/wave14_decks/`, `…/job_635543dd…/outputs/wave15_decks/`,
  `…/job_bf0abad4…/outputs/wave16_decks/`, `…/job_62cf8b75…/outputs/wave17_decks/`.
* Hashes of every cited file: `outputs/analysis/hashes.sha256` (paths in `outputs/analysis/cited_paths.txt`).
* Resources: 43 native engine starts (ORCA and xTB), 4 of them failed; 35.1 h summed native wall time,
  280.4 core‑hours.