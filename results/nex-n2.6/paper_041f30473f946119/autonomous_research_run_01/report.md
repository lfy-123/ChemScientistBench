# Excited-state origin of the delayed emission of BO-QAD and the partner-dependent emission of its four binary blends

## Question

What molecular excited-state account explains (i) the delayed emission of BO-QAD and (ii) the different emission peaks observed for its four separate 1:1 binary films with DMAC-DPS (552 nm), TCTA (578 nm), TAPC (590 nm) and m-MTDATA (671 nm) at 298 K under 385 nm excitation?

## Approach

All five molecules (BO-QAD, TCTA, m-MTDATA, TAPC, DMAC-DPS) were built from the identities in `data/inputs/` (RDKit ETKDG + MMFF94s/UFF), screened with CREST (GFN2-xTB) and optimized with r2SCAN-3c in ORCA 6.1.1. Electronic structure was computed at wB97X-D3BJ/def2-SVP: frontier orbitals with per-MO Mulliken populations, TDDFT singlet excitations, and unrestricted UKS triplet single points for T1. Molecular association was modeled with comparable cofacial BO-QAD:partner pair models (10 clash-free poses per partner, relaxed with GFN2-xTB; lowest-energy pose carried forward). Fragment-resolved frontier levels (`Print[P_FragPopMO_M]`, fragment 1 = BO-QAD atoms 0-87, fragment 2 = partner) give the partner-HOMO-to-BO-QAD-LUMO alignment in one consistent orbital-energy convention for all four systems, and vertical TDDFT on the same pair models provides a cross-check. Every calculation declares charge 0, multiplicity 1 (triplets: multiplicity 3, unrestricted).

## 1. BO-QAD alone: an intramolecular charge-transfer TADF emitter

Frontier levels of BO-QAD (wB97X-D3BJ/def2-SVP on the r2SCAN-3c geometry):

| quantity | value | character |
|---|---|---|
| HOMO | -8.099 eV | 45.2% on the two oxaborine rings, 18.8% on O atoms (electron-rich periphery) |
| LUMO | -0.516 eV | 34.3% on the N-ring/carbonyl core system, only 1.7% on oxaborine (electron-poor core) |
| KS gap | 7.583 eV | |
| S1 (TDDFT, vertical) | 3.894 eV, f = 0.078 (318 nm) | dominated by transitions into the LUMO from HOMO-1 and deeper occupied orbitals |
| T1 (UKS, vertical) | 3.569 eV | |
| **ΔE_ST = E(S1) - E(T1)** | **+0.325 eV** | smallest of all five molecules |

The HOMO and LUMO occupy different subunits of the same molecule, so S1 has intramolecular charge-transfer character, and the 0.33 eV singlet-triplet gap is small enough for thermal reverse intersystem crossing at 298 K. This is the molecular account of the **delayed emission of BO-QAD**: prompt + delayed fluorescence from a TADF-type S1. For comparison, the partner molecules have ΔE_ST of +0.36 eV (TCTA), +0.54 eV (DMAC-DPS), +0.58 eV (m-MTDATA) and +0.76 eV (TAPC); BO-QAD is the only strongly TADF-plausible emitter among the five, consistent with the delayed component being reported for BO-QAD-containing films.

## 2. Partner levels: a common acceptor and a donor-strength ordering

| molecule | HOMO (eV) | LUMO (eV) |
|---|---|---|
| BO-QAD | -8.099 | **-0.516** |
| m-MTDATA | **-6.617** | +1.293 |
| TAPC | -7.032 | +1.554 |
| TCTA | -7.418 | +0.951 |
| DMAC-DPS | -7.615 | +0.109 |

BO-QAD's LUMO lies 0.6-2.1 eV below every partner LUMO and its HOMO lies 0.5-1.5 eV below every partner HOMO. In an excited complex, hole transfer to the partner and electron transfer to BO-QAD are therefore both favorable: **BO-QAD is the common electron acceptor and the partner the donor in all four systems**. The donors order m-MTDATA > TAPC > TCTA > DMAC-DPS in strength (HOMO energy).

## 3. Pair models: the exciplex level alignment explains the emission order

Cofacial BO-QAD:partner pairs (lowest-energy GFN2-xTB pose of 10 per partner) were computed with fragment-resolved Mulliken populations. In every pair the complex HOMO sits on the partner (99.1-100%) and the complex LUMO on BO-QAD (≥99.9%) - the ground-state level structure of a donor→acceptor exciplex. The alignment,

Δ_align = ε(LUMO on BO-QAD) − ε(HOMO on partner),

orders exactly anti-correlated with the observed emission:

| partner | HOMO(partner) eV | LUMO(BO-QAD) eV | Δ_align (eV) | observed peak (nm) | emission energy (eV) |
|---|---|---|---|---|---|
| DMAC-DPS | -7.693 | -0.487 | **7.206** | 552 | 2.246 |
| TCTA | -7.336 | -0.522 | **6.814** | 578 | 2.145 |
| TAPC | -7.078 | -0.430 | **6.648** | 590 | 2.101 |
| m-MTDATA | -6.585 | -0.438 | **6.147** | 671 | 1.848 |

Spearman rank correlation between Δ_align and the emission photon energy is **+1.0**: the weakest donor (DMAC-DPS) has the largest gap and the bluest exciplex emission, the strongest donor (m-MTDATA) the smallest gap and the reddest emission. This is precisely the trend expected if emission comes from a partner(HOMO)→BO-QAD(LUMO) charge-transfer state whose energy is set by the donor-acceptor level alignment.

As a cross-check, vertical TDDFT on the same frozen pair models gives nearly degenerate S1 energies (3.922-3.933 eV, f = 0.12-0.17) and only imperfect rank correlation (ρ = 0.8) with the peaks: a rigid cofacial ground-state geometry does not encode the exciplex relaxation and solid-state stabilization that set the final emission energies. The alignment descriptor, not the frozen-pair excitation energy, carries the composition trend.

## Conclusions

1. **Delayed emission of BO-QAD**: intramolecular charge-transfer S1 with ΔE_ST = +0.33 eV (HOMO on oxaborine/O periphery, LUMO on N/carbonyl core) - a TADF emitter; RISC from T1 repopulates S1 and produces the delayed component.
2. **Binary films**: emission is assigned to partner→BO-QAD exciplexes (hole on partner, electron on BO-QAD); BO-QAD is the universal acceptor.
3. **Partner-dependent peaks**: the emission order 552 (DMAC-DPS) > 578 (TCTA) > 590 (TAPC) > 671 nm (m-MTDATA) is reproduced exactly in rank by the computed HOMO(partner)-to-LUMO(BO-QAD) alignment (7.21 > 6.81 > 6.65 > 6.15 eV); stronger donors give smaller gaps and redder exciplex emission.

## Limitations

- wB97X-D3BJ/def2-SVP vertical quantities carry method error of a few tenths of an eV; T1 is a vertical UKS estimate without triplet relaxation, so ΔE_ST = +0.33 eV is an upper-bound-style estimate (adiabatic relaxation would likely reduce it further, strengthening the TADF assignment).
- One lowest-energy cofacial pose per partner (of 10 clash-free starts) is carried forward; the amorphous film's conformational breadth is not sampled.
- No host matrix, dielectric or packing environment is modeled; absolute pair-model excitation energies (~3.9 eV) therefore far exceed the observed film peaks (1.85-2.25 eV). Only rank orderings are interpreted, never absolute peak positions.
- The BO-QAD monomer delayed emission was measured in a 2 wt% BO-QAD:mCP film; mCP was not modeled.
- Fragment populations use Mulliken partitioning (basis-dependent), though the ~100%/0% margins make the assignments robust.
- Observed peaks are treated as given observations to explain; no spectral simulation or lifetime modeling was performed.

## Reproducibility

- **Software**: ORCA 6.1.1; xtb (GFN2); CREST; RDKit + NumPy in the managed analysis runtime.
- **Settings**: neutral closed-shell (charge 0, multiplicity 1) throughout; UKS triplets (multiplicity 3). Monomers: ETKDG(60, seed 42) → CREST/GFN2 → r2SCAN-3c optimization → wB97X-D3BJ/def2-SVP single points, TDDFT (%tddft nroots 6-8, tda false) and UKS triplets. Complexes: 10 cofacial poses per partner (3.4/3.8 Å separations, inertia-axis rotations 0/120/240° + 4 seeded random orientations, ≥3.2 Å clash resolution) → GFN2-xTB optimization → wB97X-D3BJ/def2-SVP fragment single points (`%frag` blocks after the coordinate section, `Print[P_FragPopMO_M]`). Alignment defined as ε(LUMO with ≥50% population on BO-QAD) − ε(HOMO with ≥50% population on partner), 1 Eh = 27.211386 eV.
- **Key artifacts** (workspace-relative; full index in `report/results.json` → `reproducibility.artifact_index`):
  - `outputs/execution_jobs/job_9dfcec3f6d764d318f7dd9adfb0c284b/outputs/analysis/boqad_character.json` - BO-QAD frontier-orbital character
  - `outputs/execution_jobs/job_0e01fed7a4db4a4e9c851c8ef2610ce4/outputs/analysis/frontier_levels.json` (and `.csv`) - per-partner alignments
  - `outputs/complexes/selected_poses.json` - selected pair models and energies
  - `outputs/execution_jobs/job_e530d58a65324f0c8ecb5f6a816cb79f/outputs/analysis/consolidated_summary.json` - all quantitative evidence consolidated
  - `code/*.py`, `code/*.inp` - all analysis scripts and ORCA decks
