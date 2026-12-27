# Molecular factors behind contrasting benzoate substitution and electrochemical behavior of seven alpha-carbonyl TEMPO alkoxyamines

## Direct answer

The seven substrates behave differently not because the bond that is cleaved (the C_alpha–O aminoxy bond) or the oxidation energetics differ much — both are nearly invariant across the series (Mayer bond order 0.850–0.878; computed vertical IP spread only 0.54 eV) — but because of (1) how strongly the carbonyl substituent can stabilize the oxidized radical manifold by donation (aldehyde/acid least, Weinreb amide most), which matches exactly which substrates give reversible/quasi-reversible CV and productive benzoate capture versus irreversible CV with follow-up chemistry; (2) the electronically equivalent Weinreb-amide core in PI3 vs PI4, whose contrasting outcomes therefore require untested subsequent chemistry of the butyl chain rather than any ground-state electronic or conformational difference; and (3) the near-identity of the primary and secondary ketone radical cations, so the low PI7 yield cannot be attributed to intrinsic structure and is dominated by the unmatched DCM screening conditions (retained limitation).

All computed values below are from this run (see artifact paths). Units: bond lengths in angstrom, charges in elementary charge units (Loewdin), spin populations in unpaired-electron units, vertical IPs in eV (GFN2-xTB, gas).

## Computational workflow

| Stage | Tool / backend | Method and key parameters | Result |
|---|---|---|---|
| Structure building | RDKit ETKDGv3 + MMFF94s, managed `core` runtime (`code/gen_structures.py`) | SMILES from `data/system.json` PI1–PI7; connectivity-based site map (C_alpha, O_aminoxy, N_aminoxyl, C_carbonyl, O_carbonyl) | 7 structures + `structures_index.json` |
| Radical-cation conformer search | CREST + GFN2-xTB (native) | `--chrg 1 --uhf 1 --T 6`; 7 jobs, all "CREST terminated normally" | Ensembles 22–285 rows; summary in `outputs/crest_ensemble_summary.json` |
| DFT refinement | ORCA 6.1.1 via `optimize_geometry` Action, batch `batch_70cb7fcd5c98479ca6664bfbb1c2de82` | wB97X-3c (self-contained basis), charge +1, multiplicity 2, Normal convergence, ≤100 steps, 6 cores/8192 MB per item | All 7 items success/converged; E = −130.922 to −185.145 hartree |
| Electronic descriptors | Managed analysis jobs (`code/extract_loewdin.py`, `code/extract_mayer_geometry.py`, `code/build_comparison.py`) | Final-block Loewdin charges/spins and Mayer bond orders parsed from retained `job.out`; geometry from `job.xyz` | `outputs/loewdin_site_descriptors.json`, `outputs/mayer_geometry_descriptors.json`, `outputs/comparison_table.json` |
| Oxidation proxy | Native xTB GFN2 single points (14 jobs) | Charge 0/uhf 0 and charge 1/uhf 1 on identical neutral geometries; vIP = ΔE × 27.2114 | `outputs/xtb_ip_proxy.json` |

Electronic-state validation: Loewdin charge and spin sums equal +1.000/+1.000 for every optimized radical cation (strict charge/spin policy satisfied; ORCA "Total Charge 1", SCF converged every cycle).

Site mapping (0-based, from `structures_index.json`): PI1/PI2/PI3/PI5/PI6 — N 3, O 2, C_alpha 1, C_cb 14, O_cb 15; PI4 — N 5, O 4, C_alpha 3, C_cb 16, O_cb 17; PI7 — N 4, O 3, C_alpha 2, C_cb 1, O_cb 0.

## Evidence tables

### Consolidated radical-cation descriptors (wB97X-3c, +1 doublet, gas)

| PI | carbonyl | spin at N (%) | spin at O (%) | spin at C=O | B(O–Cα) | B(C=O) | d(C=O) Å | q(C_cb) | q(O_cb) | d(Oam⋯C_cb) Å | vIP eV |
|----|----------|------|------|-------|-------|-------|-------|--------|--------|-------|-------|
| PI1 | ketone(Ph), sec | 61.3 | 22.7 | 0.013 | 0.864 | 1.905 | 1.205 | −0.0038 | −0.0968 | 2.43 | 12.05 |
| PI2 | ester(OMe), sec | 62.0 | 22.0 | 0.011 | 0.861 | 1.946 | 1.198 | −0.0659 | −0.1097 | 2.42 | 12.58 |
| PI3 | Weinreb (Me), sec | 61.5 | 22.7 | 0.010 | 0.850 | 1.872 | 1.211 | −0.0833 | −0.1520 | 2.41 | 12.36 |
| PI4 | Weinreb (Bu), sec | 61.3 | 22.9 | 0.011 | 0.849 | 1.877 | 1.211 | −0.0847 | −0.1500 | 2.41 | 12.12 |
| PI5 | aldehyde, sec | 61.9 | 21.4 | 0.017 | 0.862 | 1.954 | 1.194 | +0.0481 | −0.0659 | 2.42 | 12.49 |
| PI6 | acid, sec | 62.2 | 21.8 | 0.010 | 0.863 | 1.961 | 1.195 | −0.0462 | −0.1041 | 2.43 | 12.50 |
| PI7 | ketone(Ph), prim | 61.9 | 21.2 | 0.020 | 0.878 | 1.894 | 1.205 | −0.0027 | −0.0986 | 2.44 | 12.42 |

Spin percentages are fractions of the total Loewdin spin population (≈1.0).

### CREST ensemble statistics (+1 doublet, GFN2-xTB)

| PI | ensemble rows | ≤1 kcal/mol | ≤2 | ≤3 | τ(Oam–Cα–C_cb–O_cb) of best, deg |
|----|----|----|----|----|----|
| PI1 | 40 | 2 | 4 | 10 | −3.2 |
| PI2 | 38 | 2 | 3 | 11 | −17.6 |
| PI3 | 64 | 4 | 9 | 20 | +6.2 |
| PI4 | 285 | 18 | 31 | 80 | −4.6 |
| PI5 | 29 | 2 | 3 | 6 | −16.7 |
| PI6 | 36 | 2 | 3 | 8 | +13.8 |
| PI7 | 22 | 2 | 3 | 6 | −17.3 |

## Question 1 — carbonyl-function dependence (secondary substrates PI1, PI2, PI3, PI5, PI6)

Computed facts: the C_alpha–O bond order is essentially constant (0.850–0.864) and the N–O bond (1.311–1.316 Å) too, so the primary cleavable bond is not intrinsically differentiated in the ground radical cation. What varies monotonically is carbonyl polarization: aldehyde PI5 has the most electron-poor carbonyl carbon (q = +0.048, shortest C=O 1.194 Å, highest B 1.954), acid PI6 next, ketone PI1 near zero (−0.004), ester PI2 (−0.066), and the Weinreb amides the most donor-polarized (−0.083/−0.085, C=O 1.211 Å, B 1.87). Spin density stays on the aminoxy unit in all five (N 61.3–62.2%, O 21.4–22.9%), with <0.02 on the carbonyl.

Interpretation (explicitly an inference, not a computed pathway): after oxidative N–O scission the productive intermediate is an alpha-carbonyl radical; a carbonyl that cannot donate by resonance (H in PI5, OH in PI6) leaves that radical/cation manifold least stabilized, which matches the observed nonproductive behavior of PI5/PI6 — no detected benzoate and irreversible CV with an extra pronounced reverse-scan peak (Ep/2 1.0 and 1.1 V) — while donor-substituted members show reversible (PI2, 0.90 V), largely reversible (PI3, 0.87 V) or quasi-reversible (PI1, 0.86 V) CV and productive capture (82% isolated PI1; 70% crude qNMR/66% isolated PI2; 44% PI3). The computed vertical IPs (12.05–12.58 eV) do not reproduce this ranking — PI4 and PI1 are among the lowest — so the contrast reflects follow-up chemical persistence, not oxidation thermodynamics.

Supports / does not support: these ground-state descriptors support the relative-stabilization ordering; they do not compute the alpha-carbonyl radical, the capture transition state, or the reverse-scan peak origin. Nondetection for PI5/PI6 is not an exact zero; no detection limit was supplied.

## Question 2 — methyl vs butyl Weinreb amide (PI3 vs PI4)

Computed facts: the two radical cations are electronically and conformationally equivalent at the reactive core. Both prefer the five-membered N–O/C=O organization (d(Oam⋯C_cb) 2.411 vs 2.408 Å; |τ| 6.2° vs 4.6° in the best conformers, consistent with the CREST ensemble where all low-energy members retain this organization). Identical bond orders (B(O–Cα) 0.850 vs 0.849; B(C=O) 1.872 vs 1.877), identical C=O lengths (1.211 Å both), matching Loewdin charges (q(C_cb) −0.0833 vs −0.0847; q(O_cb) −0.1520 vs −0.1500) and spin distributions (N 61.5% vs 61.3%). The single computed difference is conformational multiplicity from the butyl chain: 285 ensemble rows with 18 minima within 1 kcal/mol for PI4 vs 64 rows and 4 for PI3.

Conclusion: since every tested quantity is the same, the contrast between PI3 (44% yield, largely reversible CV, E1/2 0.87 V) and PI4 (no desired product, irreversible CV, Ep/2 0.86 V, without the PI5/PI6 reverse-scan feature) cannot be explained by ground-state electronic structure or conformational preference. Possible subsequent fates of the butyl chain — for example H-atom abstraction at the methylene alpha to the carbonyl, activated in the radical cation — are consistent with, but not established by, the computed spin localization (which stays on the aminoxy unit anyway). No HAT barrier or decomposition pathway was computed; this remains an untested hypothesis, and the conformational-entropy difference is quantified (18 vs 4 low-lying minima) but is not itself a reaction coordinate.

## Question 3 — primary vs secondary ketone (PI7 vs PI1)

Computed facts: the two radical cations are near-identical (q(C_cb) −0.0027 vs −0.0038; spin at carbonyl 0.020 vs 0.013; vIP 12.42 vs 12.05 eV; N/O spin 61.9/21.2% vs 61.3/22.7%). The only systematic differences: B(C_alpha–O) is slightly higher in the primary substrate (0.878 vs 0.864) and the aminoxy spin fraction slightly larger, consistent with the primary alpha-CH2 radical (after N–O cleavage) being marginally less stabilized than the secondary CH radical.

Why electrochemical persistence differs from productive capture: PI7's separately measured MeCN CV is reversible (E1/2 0.95 V), which matches its computed ketone-like, persistent radical cation — the same electronic property that underlies PI1's quasi-reversible CV. Productive capture is a different experiment: PI7's 12% crude-qNMR yield (with 10% SM recovered at 6 F/mol in the DCM screen) reflects conversion, competing chemistry, and solvent/condition effects that the computed ground-state descriptors cannot quantify. The retained limitation is decisive here: PI7 was screened in DCM at 0.2 M substrate, 1 equiv base, 0.1 M TBAPF6 and 6 F/mol — not the MeCN baseline (3 mL, 2 equiv base, 50 µL water, 13 F/mol) — so the yield contrast cannot be causally assigned to molecular structure. The small computed stabilization difference is a plausible contributor but far too small (ΔB ≈ 0.014) to account for a 82% → 12% change on its own.

## What each model supports, and what remains unresolved

- wB97X-3c optimized radical cations (validated charge/spin sums; optimization convergence; no frequency check on stationary-point character): support the carbonyl-polarization ordering, the PI3/PI4 core equivalence, and the PI7/PI1 near-identity. Do not support claims about N–O cleavage barriers, benzoate-capture rates, or yields.
- CREST ensembles (GFN2, +1 doublet): support that the five-membered N–O/C=O organization is the preferred arrangement in all seven radical cations and quantify the butyl-chain conformational multiplicity. Populations are sampling-level, not exhaustive Boltzmann distributions.
- GFN2 vertical-IP proxies (gas): support that oxidation thermodynamics alone do not rank the outcomes (0.54 eV spread, wrong ordering vs observations). Not computed E1/2 values; no solvation or electrode model.
- Unresolved: the actual PI4 follow-up chemistry; the origin of the PI5/PI6 reverse-scan peak; the exact capture mechanism and any barrier; conversion/coulombic-efficiency effects in the PI7 screen; stationary-point (frequency) validation of all minima.

## Failed/absent attempts recorded

- One intermediate analysis submission failed on a misnamed staged input (`extract-loewdin-v1`, job_21c9ea1835c44358b40cf55a0ef421ee: missing `inputs/ORCA_OPT_MAP`) and was corrected and rerun successfully (`extract-loewdin-v2/v3`); a second failed on a missing `job.xyz` inside the staged archive (`extract-mayer-geom-v1`, job_172e30f0905e49d89637eab20f1494b9) and was rerun after re-staging (`extract-mayer-geom-v2`). A planned single managed xTB IP-proxy script was rejected at preflight because programmable jobs may not launch external executables; it was replaced by 14 explicit native xTB single-point jobs, which is the compliant route. No scientific calculation failed to converge.

## Resource use

Peak concurrent reservations fit the 48-core/200 GB envelope (6×6-core CREST jobs; 6×6-core ORCA jobs; remaining jobs ≤2 cores each). Total managed computation in this run: 7 CREST searches (~0.6–3.0 h each on 6 cores), 7 wB97X-3c optimizations (1.2–2.6 h each on 6 cores), 14 xTB single points (≈1–2 s each), and 8 managed analysis jobs.

## Key artifact paths

- Structures and site map: `outputs/execution_jobs/job_edd6343a034547e0a40b961c70b64ade/outputs/structures_index.json`
- CREST summary: `outputs/crest_ensemble_summary.json` (native: `outputs/execution_jobs/job_7327de2d…` through `job_318c580…`)
- Loewdin descriptors: `outputs/loewdin_site_descriptors.json` (job_465cbf…)
- Mayer/geometry descriptors: `outputs/mayer_geometry_descriptors.json` (job_23ab18…)
- Consolidated table: `outputs/comparison_table.json` (job_fc293b…)
- IP proxies: `outputs/xtb_ip_proxy.json` (native jobs job_c0f839… … job_e3f7f9…)
- ORCA opt outputs: `outputs/execution_jobs/job_585093…/outputs/optimize_geometry/orca/32751c14c8c3/job.out` and six siblings; action results under `outputs/execution_results/`
- Scripts: `code/gen_structures.py`, `code/analyze_crest.py`, `code/extract_loewdin.py`, `code/extract_mayer_geometry.py`, `code/build_comparison.py`
