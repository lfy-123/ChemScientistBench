# What controls productive benzoate substitution of the alpha-carbonyl TEMPO alkoxyamines PI1–PI7?

**Direct answer.** One-electron oxidation of every substrate — ketone, ester, Weinreb amide, aldehyde or acid, primary or secondary — produces the *same* reactive entity: an amine-centered radical cation (Loewdin spin on the piperidinyl N 0.63–0.67 e; ≤0.03 on Cα) that folds into the organized pseudo-five-membered N(piperidinyl)···O=C arrangement proposed in the route (N···O=C contact 2.41–2.68 Å vs 3.89–4.18 Å in the neutrals) while strengthening N–O and weakening/polarizing the Cα–O bond. Because that organization and that electronic structure are universal, they cannot be what discriminates productive substitution. The discrimination arises from three factors that our calculations quantify:

1. **Carbonyl functionality sets the oxidation thermodynamics.** Computed solution oxidation free energies ΔG_ox(MeCN) rank PI3 (5.075 eV) < PI1 (5.082) ≈ PI4 (5.083) < PI7 (5.146) < PI2 (5.159) ≈ PI5 (5.160) < PI6 (5.167 eV), reproducing the experimental potential order (Spearman ρ = 0.82). The aldehyde PI5 and acid PI6 — the only substrates with irreversible voltammetry *and* an additional reverse-scan peak (Ep/2 = 1.0 and 1.1 V, no product detected) — combine the highest oxidation cost with the strongest residual N–O bond (BO 1.124), the largest alkoxy-oxygen spin leakage (0.154) and the least organized cation geometry (φ2 = −49.5°, d(N···O=C) = 2.68 Å): a cation primed for follow-up chemistry rather than clean Cα–O heterolysis/benzoate capture.
2. **The methyl/butyl Weinreb-amide difference is not in the oxidized state.** PI3 (44% yield) and PI4 (none detected) have radical cations that are computationally indistinguishable — ΔΔG_ox = 0.008 eV, spin on Cα 0.032 vs 0.033, Cα–O bond order 0.822 vs 0.816, and the same conformational ensemble (>95% extended amide; ~5% folded minor conformer at 1.5–1.6 kcal/mol in both). The tested conclusion is that the yield divergence is *not encoded* in the one-electron-oxidized molecule; a plausible subsequent fate (steric shielding of Cα by the butyl chain during bimolecular benzoate capture, or a competing cation cleavage pathway) remains unproven because trapping transition states are outside the authorized scope.
3. **The primary ketone PI7 is both harder to oxidize and less pre-activated than its secondary analogue PI1**, and part of its low yield is conditions-driven (details below).

---

## 1. Systems and experimental observations

| ID | Substrate (α-carbonyl alkoxyamine) | Carbonyl | α-C substitution | Reported benzoate yield | Reported CV (MeCN, 250 mV/s) |
|----|-----------------------------------|----------|------------------|------------------------|------------------------------|
| PI1 | 1-phenyl-2-(TEMPO-oxy)propan-1-one | ketone | secondary (Me) | 82% isolated | quasi-reversible, E1/2 = 0.86 V |
| PI2 | methyl 2-(TEMPO-oxy)propanoate | ester | secondary (Me) | 70% qNMR / 66% isolated | reversible, E1/2 = 0.90 V |
| PI3 | N-methoxy-N-methyl-2-(TEMPO-oxy)propanamide | Weinreb amide | secondary (Me) | 44% | largely reversible, E1/2 = 0.87 V |
| PI4 | N-methoxy-N-methyl-2-(TEMPO-oxy)hexanamide | Weinreb amide | secondary (Bu) | none detected | irreversible, Ep/2 = 0.86 V, no reverse feature |
| PI5 | 2-(TEMPO-oxy)propanal | aldehyde | secondary (Me) | none detected | irreversible, Ep/2 = 1.0 V, pronounced reverse peak |
| PI6 | 2-(TEMPO-oxy)propanoic acid | acid | secondary (Me) | none detected | irreversible, Ep/2 = 1.1 V, pronounced reverse peak |
| PI7 | 1-phenyl-2-(TEMPO-oxy)ethan-1-one | ketone | **primary** (CH2) | 12% crude qNMR (+10% SM), **DCM screening** | reversible, E1/2 = 0.95 V (MeCN) |

Baseline electrolysis (PI1–PI6): 0.3 mmol substrate, benzoic acid 3 equiv, collidine 2 equiv, TBAPF6 0.3 mmol, H2O 50 µL, MeCN 3 mL, graphite/Pt, 15 mA, 13 F/mol. PI7 was screened in DCM (0.2 M, benzoic acid 3 equiv, collidine 1 equiv, TBAPF6 0.1 M, 15 mA, 6 F/mol) — **not matched conditions**.

## 2. Computational protocol

Executed through the researchchem MCP layers (native ORCA/CREST jobs + programmable analysis), following `computational_route.md`:

1. **Build** — RDKit ETKDGv3 (120 confs) + MMFF94s, formula-verified, roles assigned by connectivity (`code/build_structures.py`).
2. **Sample** — CREST iMTD, GFN2-xTB + ALPB(MeCN), 14 jobs: each substrate as +1 doublet and as neutral (`code/select_conformers.py` input stage).
3. **Select** — intact-linkage filter (r(N–O), r(Cα–O) < 1.9 Å), 10 kcal/mol window, heavy-atom Kabsch RMSD 0.75 Å clustering, torsional-diversity selection (≤4 cation conformers for the Weinreb amides, 3 otherwise; 1 neutral) → 30 refined structures.
4. **Refine** — ORCA 6.1.1, B3LYP-D3BJ/def2-SVP, RIJCOSX/def2-J, Opt+Freq, Loewdin charges/spins + Mayer/Loewdin bond orders (`code/parse_orca.py`). All 30 converged, **0 imaginary frequencies**, ⟨S²⟩ = 0.7546 max for doublets (ideal 0.75), 0.0 for neutrals.
5. **Solvate** — SMD(MeCN) single points at B3LYP-D3BJ/def2-TZVP RIJCOSX on the refined geometries (32 jobs, incl. SMD(DCM) for PI7's c0 pair); G_sol = E_SMD + [G_gas − E_gas]; 298.15 K Boltzmann averaging per solvent; **ΔG_ox = G_sol(cation) − G_sol(neutral) always within one solvent** (`code/final_analysis.py`).

## 3. Results

### 3.1 Oxidation universally creates the organized, Cα–O-activated cation

| substrate | d(N···O=C) neu → cat (Å) | φ1 cat (°) | φ2 cat (°) | BO(N–O) neu → cat | BO(Cα–O) neu → cat | q(Cα) cat (e) |
|-----------|--------------------------|-----------|-----------|-------------------|--------------------|---------------|
| PI1 | 4.077 → 2.414 | +9.4 | +17.5 | 0.909 → 1.074 | 0.910 → 0.830 | +0.066 |
| PI2 | 3.966 → 2.513 | −15.1 | +28.9 | 0.905 → 1.088 | 0.959 → 0.823 | +0.067 |
| PI3 | 3.888 → 2.432 | +12.9 | +15.4 | 0.912 → 1.075 | 0.952 → 0.822 | +0.070 |
| PI4 | 3.885 → 2.438 | −15.4 | −13.7 | 0.912 → 1.081 | 0.956 → 0.816 | +0.075 |
| PI5 | 4.054 → 2.680 | +15.9 | −49.5 | 0.904 → 1.124 | 0.931 → 0.847 | +0.044 |
| PI6 | 3.948 → 2.543 | +13.8 | −30.2 | 0.904 → 1.091 | 0.962 → 0.826 | +0.063 |
| PI7 | 4.181 → 2.415 | −13.1 | +22.7 | 0.907 → 1.055 | 0.951 → 0.890 | +0.076 |

(cation values are 298 K Boltzmann averages over the refined conformers; full per-conformer data in `outputs/execution_jobs/job_74c7b1df9d404e6ca777f07cce0939a4/outputs/analysis/summary_table.csv`.)

The spin density is on the piperidinyl nitrogen for all seven (0.630–0.665 e); Cα carries only 0.022–0.033 e and the entire side chain ≤0.005 e (even PI4's butyl chain). Oxidation is amine-centered; the carbonyl acts through thermodynamics and through how much Cα–O bond order survives (0.816–0.890), not through radical localization at the reacting carbon.

### 3.2 Oxidation thermodynamics vs experiment

| substrate | ΔG_ox min (eV) | ΔG_ox Boltzmann (eV) | exp. potential (V) | yield |
|-----------|---------------|----------------------|--------------------|-------|
| PI3 | 5.075 | 5.085 | 0.87 (E1/2) | 44% |
| PI1 | 5.082 | 5.090 | 0.86 (E1/2) | 82% iso |
| PI4 | 5.083 | 5.091 | 0.86 (Ep/2) | none |
| PI7 | 5.146 | 5.154 | 0.95 (E1/2) | 12% (DCM screen) |
| PI2 | 5.159 | 5.166 | 0.90 (E1/2) | 70%/66% |
| PI5 | 5.160 | 5.168 | 1.0 (Ep/2) | none |
| PI6 | 5.167 | 5.174 | 1.1 (Ep/2) | none |

Spearman ρ = 0.82. The absolute scale is reference-free; only the ordering is compared (E1/2 and Ep/2 are not the same observable).

### 3.3 Carbonyl-function dependence (required explanation 1)

The productive substrates (ketone PI1, ester PI2, Weinreb amides PI3/PI4) oxidize at or below ~0.90 V with reversible/quasi-reversible CV and ΔG_ox ≤ 5.16 eV; their cations show the largest Cα–O activation (ΔBO −0.08 to −0.14) at the lowest oxidation cost. The aldehyde PI5 and acid PI6 combine the *highest* ΔG_ox of the secondary series (5.160/5.167 eV; +0.078/+0.085 eV over PI1) with the highest reported Ep/2 (1.0/1.1 V), irreversible scans and a pronounced reverse-scan peak. The aldehyde cation additionally retains the strongest N–O bond of the series (BO 1.124), the largest O(alkoxy) spin population (0.154), the smallest Cα spin (0.022) and the most distorted organization (φ2 = −49.5°, d(N···O=C) = 2.68 Å). Together this is consistent with a cation that, once formed, preferentially undergoes unproductive follow-up chemistry (for the acid, additionally acid–base chemistry of COOH under the benzoic acid/collidine electrolyte) instead of the clean Cα–O heterolysis that delivers the α-carbonyl oxocarbenium to benzoate. A descriptor is not a barrier: these are thermodynamic/structural explanations, not computed rates.

### 3.4 Methyl vs butyl Weinreb amide (required explanation 2)

PI3 and PI4 are computationally the *same* cation: ΔΔG_ox = 0.008 eV (0.18 kcal/mol); spin(Cα) 0.032 vs 0.033; BO(Cα–O) 0.822 vs 0.816; q(Cα) 0.070 vs 0.075 e; d(N···O=C) 2.432 vs 2.438 Å; and near-mirror conformational ensembles — both >95% population in the extended-amide family (|φ3| = 147–167°) with a folded minor conformer (|φ3| ≈ 47°, O(am)···O(alk) 2.72 Å) at only 1.50–1.59 kcal/mol (~5%). The butyl chain adds neither a new conformational preference nor extra spin/charge burden (side-chain spin ≤0.02, charge +0.095 e summed over 13 atoms). **Tested finding:** the 44%-vs-nondetection divergence is not encoded in the one-electron-oxidized molecule. **Possible subsequent fate (not tested here):** steric shielding of Cα by the butyl group during bimolecular benzoate capture, or a competing cleavage channel — distinguishable only with trapping transition-state or reaction-network calculations, which are outside this study's authorized scope.

### 3.5 Primary vs secondary ketone (required explanation 3)

PI7 vs PI1: ΔΔG_ox = +0.064 eV (+1.5 kcal/mol) for the primary substrate, matching the +0.09 V experimental E1/2 shift (0.95 vs 0.86 V). PI7's cation keeps the most intact Cα–O bond of the whole series (BO 0.890 vs 0.830; ΔBO on oxidation −0.061 vs −0.080), i.e. the smallest pre-activation toward the bond that must break for substitution. Both effects push toward lower conversion, consistent with 12% crude-qNMR yield (10% SM remaining at only 6 F/mol) vs 82% isolated for PI1. **Condition limitation (retained):** PI7's yield came from a DCM screening (0.2 M, 6 F/mol, 1 equiv collidine, no specified water) that is not matched to the MeCN baseline; like-for-like SMD single points put PI7's ΔG_ox at 5.289 eV in DCM vs 5.146 eV in MeCN (+0.143 eV, +3.3 kcal/mol), so the screening solvent itself makes oxidation harder. PI7's clean reversible MeCN CV shows the cation is electrochemically well-behaved; the low yield is therefore part intrinsic (harder oxidation, stiffer Cα–O) and part protocol (unmatched DCM screen), and the two contributions cannot be separated with the supplied data.

## 4. Limitations

- No HAT or reaction-network calculations (out of scope): statements about follow-up cation chemistry are inferences, not computed barriers/rates.
- Implicit solvent (SMD); benzoate/benzoic acid/collidine/water/TBAPF6 not modeled explicitly.
- ΔG_ox compared with experiment by rank only (no reference-scale conversion); E1/2 and Ep/2 are different observables.
- Ensembles: ≤4 DFT-refined cation conformers + 1 neutral per substrate; harmonic gas-phase thermal corrections combined with SMD electronic energies.
- PI5/PI6 "none detected" is a nondetection without a supplied detection limit, not an exact zero.
- Loewdin/Mayer descriptors are method-dependent; NPA/NBO was unavailable in this environment.

## 5. Artifact map

| stage | artifact |
|-------|----------|
| structure building | `outputs/execution_jobs/job_276eb7bd5e13444f93081856c4b46358/outputs/structures/build_summary.json`, `code/build_structures.py` |
| CREST sampling (14 jobs) | `outputs/execution_jobs/job_<id>/crest_conformers.xyz` (all 14 listed in `results.json` → `reproducibility.artifact_index`) |
| conformer selection | `outputs/execution_jobs/job_17cb974f1a8c4935ade10b21e67373d5/outputs/conformers/selection_summary.json`, `outputs/.../outputs/orca_inputs/*_opt.inp`, `code/select_conformers.py` |
| DFT refinement + descriptors | `outputs/execution_jobs/job_d288e3ab568a44b88663fa1424b3ef60/outputs/analysis/orca_summary.json`, 30 native `stdout.log` files, `code/parse_orca.py` |
| SMD single points (32 jobs) | `outputs/execution_jobs/job_<id>/stdout.log` (all 32 in the artifact index), inputs `outputs/.../outputs/sp_inputs/*_sp*.inp` |
| final assembly | `outputs/execution_jobs/job_74c7b1df9d404e6ca777f07cce0939a4/outputs/analysis/final_results.json` and `.../summary_table.csv`, `code/final_analysis.py` |
| machine-readable submission | `report/results.json` (schema `research-submission/v1-20261014`) |
