# Triplet-to-S1 connection in Ph-mP, Na-mP, An-mP and Py-mP: vertical molecular electronic evidence

**Paper:** paper_b5c446c7067dd511
**Question:** How can triplet excitation connect to the lowest singlet excited state S1 in the four supplied molecules at the level of molecular electronic evidence, and how does aromatic substitution affect that account?
**Scope:** isolated molecules; vertical electronic states at each molecule's own S0 reference geometry; no relaxed/excited-state geometries, no solvent/solid-state modeling, no spin–orbit couplings (SOC), no rates, no kinetics, no device or quantum-yield claims.

---

## 1. Direct answer

At each molecule's own S0 minimum (B3LYP-D3BJ/def2-SVP, ORCA 6.1.1, isolated molecule), vertical TDA-PBE0/def2-SVP response (PySCF 2.13.1, independently reproduced by ORCA 6.1.1 to ≤0.001 eV) gives:

| Quantity (vertical, eV unless noted) | Ph-mP | Na-mP | An-mP | Py-mP |
|---|---|---|---|---|
| E(S1) | 3.649 | 3.606 | 3.274 | 3.284 |
| f(S1), length gauge (dimensionless) | 1.037 | 0.923 | 0.324 | 0.899 |
| E(T1) | 2.780 | 2.765 | 1.993 | 2.263 |
| E(S1) − E(T1) | 0.869 | 0.841 | 1.281 | 1.021 |
| S1 inter-group CT fraction (3-group Ω, dimensionless) | 0.230 | 0.414 | 0.673 | 0.629 |
| T1 inter-group CT fraction | 0.150 | 0.181 | 0.084 | 0.120 |
| Ar–bridge interplanar twist at S0 (deg) | 35.3 | 55.2 | 71.1 | 53.8 |

**The triplet-to-S1 connection is not a direct T1→S1 step.** T1 lies 0.84–1.28 eV below S1 and is a low-CT local excitation (predominantly core-local for Ph, core/acene-mixed for Na, acene-local for An/Py). Instead, **each molecule possesses a higher triplet Tn of mixed local/CT character within ~0.1 eV of S1 that shares the core hole/electron space with S1** — the electronically plausible mediator of a triplet→S1 (RISC-type) connection, reached from T1 by internal conversion up the triplet ladder:

| Mediating triplet (TDA-PBE0/def2-SVP) | Ph-mP | Na-mP | An-mP | Py-mP |
|---|---|---|---|---|
| State (index within the 8-root triplet set) | T4 | T5 | T3 | T3 |
| E(Tn) / eV | 3.549 | 3.607 | 3.252 | 3.211 |
| Signed gap E(S1) − E(Tn) / eV | **+0.100** (Tn below S1) | **−0.0012** (essentially degenerate; Tn marginally *above* S1) | **+0.022** (below) | **+0.072** (below) |
| Character (5-fragment Ω) | LE(phenanthrene) | LE(phenanthrene) | HLCT(mixed) | HLCT(mixed) |
| Inter-group CT fraction | 0.102 | 0.068 | 0.289 | 0.169 |

The Na-mP resonance is degenerate to within 1.2 meV at this level; the sign is reported honestly and no exact degeneracy is claimed — the same-character state shifts by up to ~0.15 eV across B3LYP-TDA and full TDDFT (Section 5).

**Effect of aromatic substitution (general relationship, not a fine ordering):** enlarging the appended acene (phenyl → naphthyl → anthracenyl/pyrenyl) (i) lowers S1 by ~0.37 eV and strongly increases its charge-transfer admixture (CT3 0.23 → 0.41 → 0.67/0.63), pulling S1 electron density onto the acene (electron population on Ar: 0.19 → 0.46 → 0.93/0.80) while the hole stays predominantly on the phenanthrimidazole core for Ph/Na and becomes shared core/acene for An/Py; (ii) drops the acene-localized T1 steeply (2.78 → 1.99/2.26 eV), widening the S1–T1 gap; (iii) leaves a near-S1 mediating triplet in place in every molecule, so the substitution tunes the CT admixture and the triplet ladder **without removing the Tn↔S1 electronic connection**. An-mP and Py-mP are qualitatively equivalent at this level (S1 within 0.01 eV; CT3 0.67 vs 0.63); **no fine ordering between them is supported**. S1 retains substantial oscillator strength across the series (0.32–1.04), with An-mP the least bright.

These statements establish **electronic-structure possibility** (state alignment + shared spatial character), not kinetic dominance: no SOC matrix elements or rates were computed (out of scope).

---

## 2. Systems, reference geometries, and fragment definitions

The four identity files (`data/{Ph,Na,An,Py}-mP_identity.json`) contain atom/bond graphs with atom maps but **no coordinates**. Structures were therefore generated, not assumed:

- Molecules: Ph-mP C34H24N2 (60 atoms), Na-mP C38H26N2 (66), An-mP C42H28N2 (72), Py-mP C44H28N2 (74); all neutral, closed-shell singlet S0. Each is a phenanthro-imidazole (phenanthrimidazole) core bearing an N-(4-methylphenyl) group, a bridge phenyl at the imidazole C2, and the appended aromatic group (phenyl / naphthalen-2-yl / anthracen-9-yl / pyren-1-yl) on the bridge.
- Atom order in every geometry file equals the supplied `atom_id` order (1-based); no atoms added or removed.
- **Five-fragment partition derived from the bond graph** (`outputs/fragments.json`): `Ar` (appended acene, BFS over fused aromatic carbons from the bridge), `bridge` (phenyl linking Ar to the imidazole C2), `imidazole`, `phenanthrene` (fused remainder), `NAr` (N-tolyl incl. methyl). Hydrogens are assigned to their heavy-atom fragment. Fragments are disjoint and cover all atoms.
- **Three-group aggregation** used for the headline CT numbers: `core` = bridge + imidazole + phenanthrene (one conjugated unit; intra-core CT is polarization, not inter-group charge separation), `Ar`, `NAr`. CT3 ≡ 1 − (Ω_core→core + Ω_Ar→Ar + Ω_NAr→NAr) on the trace-normalized Ω matrix.
- S0 geometries: `outputs/{Ph,Na,An,Py}-mP_s0_b3lyp.xyz` (ORCA optimizations converged, "THE OPTIMIZATION HAS CONVERGED"; no frequency check — see limitations). All vertical states of a molecule are computed at **its own** S0 geometry; no cross-molecule geometry sharing.

## 3. Action sequence, software, methods and parameters

All scientific computation ran as observable managed jobs (native software jobs, predefined-Action batch items, and programmable analysis jobs with declared named inputs/outputs). No unmanaged interpreter was used for scientific work.

| Stage | Software / runtime | Method & key parameters | Managed job IDs |
|---|---|---|---|
| 1. Structure prep | RDKit 2025.09.5, `core` runtime, `code/prep_structures.py` | Graph rebuild from identity files; canonical-SMILES identity check vs stripped `mapped_smiles` (all four match); ETKDGv3, 8 seeds (1000–1007), MMFF94 minimization (maxIts 2000), lowest-energy seed kept; graph-derived fragments | `job_cdb494e1eba042ed863c9ca76b64bc15` |
| 2. Pre-optimization | xTB via predefined Action `optimize_geometry` (batch) | GFN2-xTB, optimization_level normal, charge 0, 0 unpaired electrons | batch `batch_1f79ca2130d042e4aeb2f7be1b0d3aa9`; items `job_97bbca5b…` (Ph), `job_1804b114…` (Na), `job_19286a9e…` (An), `job_d9368c1f…` (Py) |
| 3. S0 reference geometry | ORCA 6.1.1 native jobs, decks `code/orca_opt_{m}.inp` | `! B3LYP D3BJ def2-SVP def2/J RIJCOSX Opt TightSCF`; `%pal nprocs 12` (Py 8, matching its 8-core request after a rejected 12-core deck); `%maxcore 3000`; SCF/geom MaxIter 300 | Ph `job_849e7840fe324d75b54b979007730534`, Na `job_a7d8f6df45db463cba58a6d4ca3783cc`, An `job_4cace384c1bb459ea2bc84362032bc0f`, Py `job_0ed4e51381374eb2be30b66cc3e51136` |
| 4. Vertical response + spatial analysis (primary) | PySCF 2.13.1, `quantum` runtime, `code/td_analysis.py` | RKS PBE0/def2-SVP, density_fit, grids level 3, conv_tol 1e-9; TDA (`mf.TDA()`), `td.singlet` True/False, 8 singlet + 8 triplet roots, conv_tol 1e-6; length-gauge oscillator strengths; per-root normalized hole/electron Mulliken fragment populations and dominant configurations (w_ia = 2x², Σw = 1) | Ph `job_6502e2221af1468d9738b36efa2b10a3`, Na `job_333da3e129cf405790471f9811f80b9f`, An `job_a1cf2aae516443d8ba35e22b51714bae`, Py `job_63208d42fdd942a1be40b0f7da0c171e` |
| 5. Corrected CT numbers | PySCF, `code/omega_fix.py` | TheoDORE-style 1TDM Ω from saved amplitudes (definition in §4); SCF recomputed and asserted equal to saved E0 within 1e-6 Ha | Ph `job_a8fe06607b3d4e6e9ef9d1c27043ecb1`, Na `job_839c8ed30a07473da224332e6055531c`, An `job_0d1e30406afc4c4ea9f5d805dd80f6ed`, Py `job_06f6a20ba2d64c3db7014df65148f738` |
| 6. Independent code cross-check | ORCA 6.1.1, `code/orca_tda_{m}.inp` | `! PBE0 def2-SVP def2/J RIJCOSX TightSCF`; `%tddft NRoots 10, TDA true, Triplets true, MaxDim 100` | Ph `job_242ea87fbe364638bace0f57bbcb3cc8`, Na `job_396ff84043e94daa834f38a1403418b7`, An `job_6d9c6cfb693a4677b34d69ba0fc5bd50`, Py `job_239be5ae4dad443aaf7a16718c5139f9` |
| 7. Functional check | ORCA 6.1.1, `code/orca_tda_b3lyp_{m}.inp` | B3LYP-D3BJ/def2-SVP TDA, 10+10 roots | Ph `job_ebf369dd094643c5a6967f30fe40f3db`, Na `job_85ccb1b9bf6247cebc60504f2902ed6a`, An `job_2c59f3cdbe13420fbd3c441cf243b6b5`, Py `job_ff2c6a93a6da495a9d48e482c8c6019d` |
| 8. Response-level check | ORCA 6.1.1, `code/orca_tddft_{m}.inp` | PBE0/def2-SVP **full TDDFT** (TDA false), 10+10 roots | Ph `job_c5452510d8e844e196513815027b0fc0`, Na `job_8e3fa02b186b40b9a03e50fba34d549b`, An `job_80a0cefce5a14468a7285b71b121ef2d`, Py `job_f57504d677b94e2a9ecf0051a52acef2` |
| 9. Higher-root interference check | ORCA 6.1.1, `code/orca_tda16_{m}.inp` | PBE0/def2-SVP TDA, **16 singlets + 16 triplets** | Ph `job_9f1a36ed66f14090bf1a2c340e1ac3c9`, Na `job_f7347098fc9244fa973b9aae76c593cb`, An `job_2ae0215958c748819cfdfda10e83db82`, Py `job_ff3dbf28533d4991b794501bc8e03151` |
| 10. Log parsing | `core` runtime, `code/parse_orca_states.py` | Mechanical extraction of STATE/configuration/absorption blocks; length-gauge fosc only (velocity block explicitly skipped); states keyed by (manifold, index) | final: `job_6ec59b54bdc1491491e8bcf35b5d3ce8` (12 standard logs), `job_8a1257b54c864fc6a7edd70a9f43cee2` (4 extended logs) |
| 11. Synthesis | `core` runtime, `code/synthesize.py` | Merge PySCF+Ω (energy consistency <1e-6 eV), character labels, near-S1 triplet lists, cross-method tables, SVD plane-normal fragment angles | final: `job_21c9df3ef2e34953804d931e6d0f6abc` |
| 12. Submission assembly | `core` runtime, `code/assemble_results.py` | Builds `report/results.json` with real SHA-256 for every artifact | v1 `job_8541848757054a12970e6da29e42b97c`, v2 `job_bb6878cfc3434b80820043cc3d11c4f3`, final v3 `job_748f8192d7854f4692a3d9e84ac16369` |
| 13. Resource accounting | `core` runtime, `code/aggregate_resources.py` | Sums durations/CPU/cores over all 52 saved `status.json` records | `job_fb7883fc55744d3c9233fd0e2bc48dd3` |

Failed/cancelled attempts (kept distinct, §8): PySCF v1 `job_a9749f59…`, `job_7c48793b…`, `job_d24f0af6…`, `job_5f00b415…`; PySCF v2 `job_444f285b…` (failed) and cancelled siblings `job_63402367…`, `job_1e7c36ed…`, `job_ec0a7ab4…`; withdrawn parser outputs from `job_e32a66c0…` (v2) and `job_4fdb6f89…` (v4); superseded synthesis `job_6a43daf5…`.

## 4. Spatial-excitation definitions (explicit, normalized)

For each root with TDA amplitudes x (full TDDFT: t = x + y):

- **Configuration weights:** w_ia = 2x_ia² (TDA) or 2(x_ia² − y_ia²) (TDDFT), clipped at 0 and normalized to Σw = 1. Hole/electron fragment populations are Mulliken AO partitions of the weighted hole/electron densities; each sums to 1.
- **Charge-transfer numbers (final, corrected definition):** one-particle transition density matrix D_t = √2 · C_occ · t · C_virᵀ; Ω[A,B] = Σ_{μ∈A, ν∈B} (D_t S)_{μν} (S D_tᵀ)_{νμ}; Ω_norm = Ω / Tr(Ω); CT = 1 − Σ_A Ω_norm[A,A]; CT3 uses the 3-group aggregation of §2. Tr(Ω) before normalization was 0.77–0.94 (Mulliken leakage), so CT fractions are **partition-relative descriptors** (indicative uncertainty ~±0.1), not calibrated percentages.
- **Character labels (descriptive thresholds, applied uniformly):** LE(X) if Ω_norm[X,X] ≥ 0.5; CT(D→A) if the largest off-diagonal block ≥ 0.25; otherwise HLCT(mixed).
- **State correspondence across methods/geometries was tracked by dominant configurations and fragment populations, never by root number or proximity to a desired energy.** Example: the Ph mediating triplet is the phenanthrene-local state dominated by the deep-hole→LUMO+9 configuration (PySCF hole index 3 from HOMO; ORCA MO 110→130) in PBE0-TDA, B3LYP-TDA and full TDDFT alike, even though its root index changes (T4 in TDA, T6 in full TDDFT).
- An earlier Ω implementation built from *separate* hole and electron densities was found to give Tr(Ω) ≈ −1.06×10⁻⁵ (occupied/virtual orthogonality) and unphysical CT values; it was **withdrawn** and replaced by the 1TDM definition above (rejected hypothesis `h_omega_he`, withdrawn claim `c_withdrawn` in results.json).

## 5. Evidence tables

### 5.1 S1 spatial character (TDA-PBE0/def2-SVP, 1TDM Ω)

| S1 descriptor | Ph-mP | Na-mP | An-mP | Py-mP |
|---|---|---|---|---|
| Ω core→core | 0.756 | 0.538 | 0.079 | 0.231 |
| Ω core→Ar | 0.159 | 0.342 | 0.640 | 0.568 |
| Ω Ar→Ar | 0.013 | 0.047 | 0.248 | 0.139 |
| CT3 (inter-group) | 0.230 | 0.414 | 0.673 | 0.629 |
| Hole population: core (incl. bridge) / Ar | 0.95 / 0.045 | 0.92 / 0.073 | 0.50 / 0.497 | 0.69 / 0.311 |
| Electron population: Ar | 0.187 | 0.459 | 0.932 | 0.799 |
| Dominant configuration weight (HOMO→LUMO) | 0.906 | 0.936 | 0.909 | 0.938 |
| 5-fragment label | HLCT(mixed) | HLCT(mixed) | CT(imidazole→Ar) | CT(imidazole→Ar) |

S1 is a single-configuration-dominated, bright hybrid local/CT state throughout: the hole stays on the phenanthrimidazole core for Ph/Na, becomes shared core/acene for An/Py, and the electron increasingly occupies the appended acene. The N-tolyl group is a spectator for S1 (Ω core→NAr ≤ 0.03); it accepts charge only in higher, weak singlets (e.g. Ph S3/S4 at 4.05/4.08 eV, CT3 ≈ 0.8/0.7, f ≈ 0.07/0.03).

### 5.2 T1 spatial character

| T1 descriptor | Ph-mP | Na-mP | An-mP | Py-mP |
|---|---|---|---|---|
| Ω core→core | 0.828 | 0.447 | 0.003 | 0.019 |
| Ω Ar→Ar | 0.023 | 0.372 | 0.914 | 0.860 |
| CT3 | 0.150 | 0.181 | 0.084 | 0.120 |
| Character | predominantly core-local (HLCT label) | core/acene-mixed (HLCT label) | LE(Ar) anthracene-local | LE(Ar) pyrene-local |

For An/Py, T1 is essentially the acene's own local triplet (same HOMO/HOMO−1 → acene-LUMO configurations as the acene-local S2/S3 states), which is why it drops so steeply with acene size while S1 (core→acene CT) drops much less.

### 5.3 Full vertical singlet ladder (TDA-PBE0/def2-SVP; E in eV, f dimensionless)

| n | Ph E / f | Na E / f | An E / f | Py E / f |
|---|---|---|---|---|
| S1 | 3.649 / 1.037 | 3.606 / 0.923 | 3.274 / 0.324 | 3.284 / 0.899 |
| S2 | 3.830 / 0.041 | 3.834 / 0.008 | 3.488 / 0.152 | 3.650 / 0.318 |
| S3 | 4.046 / 0.070 | 3.998 / 0.016 | 3.759 / 0.147 | 3.772 / 0.061 |
| S4 | 4.076 / 0.031 | 4.080 / 0.001 | 3.829 / 0.046 | 3.810 / 0.022 |
| S5 | 4.214 / 0.004 | 4.129 / 0.224 | 3.908 / 0.009 | 3.921 / 0.143 |
| S6 | 4.420 / 0.112 | 4.246 / 0.054 | 3.927 / 0.214 | 4.046 / 0.001 |
| S7 | 4.586 / 0.003 | 4.328 / 0.018 | 4.089 / 0.003 | 4.083 / 0.116 |
| S8 | 4.672 / 0.609 | 4.427 / 0.003 | 4.113 / 0.114 | 4.143 / 0.037 |

### 5.4 Triplet ladder and signed S1−Tn gaps (TDA-PBE0/def2-SVP; gap = E(S1)−E(Tn), positive ⇒ Tn below S1)

| n | Ph E / gap | Na E / gap | An E / gap | Py E / gap |
|---|---|---|---|---|
| T1 | 2.780 / +0.869 | 2.765 / +0.841 | 1.993 / +1.281 | 2.263 / +1.021 |
| T2 | 3.202 / +0.447 | 2.919 / +0.687 | 2.869 / +0.405 | 2.811 / +0.472 |
| T3 | 3.389 / +0.260 | 3.268 / +0.338 | **3.252 / +0.022** | **3.211 / +0.072** |
| T4 | **3.549 / +0.100** | 3.400 / +0.206 | 3.391 / −0.117 | 3.391 / −0.108 |
| T5 | 3.730 / −0.081 | **3.607 / −0.0012** | 3.425 / −0.151 | 3.420 / −0.137 |

Bold = the near-S1 mediator selected by character + energy (not by index). The table shows T1–T5; T6–T8 (3.43–3.63 eV) are listed with characters in `outputs/research_summary.json` and `report/results.json`. The mediator quoted in §1 is the closest same-character state to S1. The 16-root ORCA check shows the 9th triplet at 4.049 (Ph), 3.944 (Na), 3.724 (An), 3.662 (Py) eV — all above the S1 region: **no additional near-resonant triplet is hidden beyond the 8-root set**.

### 5.5 Cross-method / cross-code checks (same S0 geometries)

| S1 energy (eV) | PySCF TDA-PBE0 | ORCA TDA-PBE0 | ORCA TDA-B3LYP-D3BJ | ORCA full-TDDFT PBE0 |
|---|---|---|---|---|
| Ph-mP | 3.6491 | 3.649 | 3.527 | 3.565 |
| Na-mP | 3.6061 | 3.606 | 3.457 | 3.539 |
| An-mP | 3.2741 | 3.274 | 3.092 | 3.160 |
| Py-mP | 3.2836 | 3.283 | 3.122 | 3.225 |

| T1 energy (eV) | TDA-PBE0 | full-TDDFT PBE0 | Δ(TDA−full) |
|---|---|---|---|
| Ph-mP | 2.780 | 2.500 | +0.280 |
| Na-mP | 2.765 | 2.418 | +0.347 |
| An-mP | 1.993 | 1.589 | +0.404 |
| Py-mP | 2.263 | 1.886 | +0.377 |

- PySCF vs ORCA at identical method/basis/geometry agree to ≤0.001 eV for S1/T1 (independent implementations, RIJCOSX vs density_fit) — the primary numbers are code-independent.
- Full TDDFT lowers triplets by up to ~0.40 eV (TDA triplet overestimation); singlets shift by ≤0.12 eV. S1 character (dominant configuration, brightness ordering) is unchanged.
- Mediator persistence with character tracking: Ph T4 (3.549, phenanthrene-local) → B3LYP T4 3.515 vs S1 3.527 (gap +0.012); full-TDDFT T6 3.572 vs S1 3.565 (gap −0.007, same deep-hole→LUMO+9 character). Na T5 → B3LYP T5 3.557 vs S1 3.457 (+0.100); full-TDDFT T5 3.430 vs S1 3.539 (+0.109). An T3 → B3LYP T3 3.139 vs S1 3.092 (−0.047); full-TDDFT T4 3.157 vs S1 3.160 (+0.003). Py T3 → B3LYP T3 3.178 vs S1 3.122 (−0.056); full-TDDFT T4 3.318 vs S1 3.225 (−0.093). **A near-S1 triplet of shared character survives every method change, but its exact signed gap moves within roughly ±0.15 eV — hence "near-resonant", not "degenerate".**

### 5.6 Geometry descriptors (S0, SVD plane normals of heavy-atom fragments, folded to 0–90°)

| Angle (deg) | Ph-mP | Na-mP | An-mP | Py-mP |
|---|---|---|---|---|
| Ar vs bridge | 35.27 | 55.23 | 71.10 | 53.80 |
| bridge vs imidazole | 22.65 | 23.98 | 25.50 | 23.46 |
| imidazole vs phenanthrene | 2.01 | 1.97 | 2.16 | 1.95 |
| NAr vs imidazole | 76.91 | 77.12 | 76.07 | 76.87 |

The phenanthrimidazole core is planar (~2°); the N-tolyl is nearly orthogonal (~77°, consistent with its spectator role); the Ar–bridge twist grows with acene size (steric), modulating but not reversing the CT trend (An at 71° still has the largest CT3).

## 6. Pathway account (electronic evidence, not kinetics)

1. **T1 is the wrong partner for S1.** Vertical S1−T1 gaps of 0.84–1.28 eV, plus T1's low inter-group CT (0.08–0.18) and, for An/Py, its purely acene-local character (Ω_Ar→Ar 0.91/0.86), mean a direct T1→S1 spin flip would connect states that differ both strongly in energy and in spatial character. Energy proximity alone was not used to assign any correspondence.
2. **A higher triplet Tn is the electronically plausible mediator.** In every molecule a triplet lies within ~0.1 eV of S1 (§1 table) and shares the core hole/electron space with S1 (Ph/Na: phenanthrene-local with CT3 0.10/0.07; An/Py: HLCT with CT3 0.29/0.17). The Tn↔S1 pair therefore has both near-resonance and overlapping spatial character — the two ingredients a spin-flip step needs at the electronic-structure level. The triplet ladder (T1 → T2 → … → Tn, all below or near S1) provides the internal-conversion route from the triplet manifold's bottom to the mediator.
3. **Substitution tunes, but does not break, this picture.** Larger acenes stabilize the acene-local T1 (deepening the trap at the bottom of the ladder) and increase S1's CT admixture, while the near-S1 mediator persists in all four molecules. The general relationship is: *acene size controls the T1 depth and the S1 CT fraction; the Tn↔S1 electronic connection is a robust feature of the phenanthrimidazole framework.* An vs Py differences (S1 3.274 vs 3.284 eV; CT3 0.673 vs 0.629; f 0.32 vs 0.90) are at or below the method spread and are **not** claimed as a fine ordering.
4. **Boundary of the claim.** Whether this channel is kinetically dominant requires SOC matrix elements, relaxed geometries and rates — explicitly out of scope. The account above is what the vertical molecular electronic evidence supports.

## 7. Important intermediate tool results and corrections

- **Identity verification:** rebuilt graphs reproduce the stripped mapped SMILES for all four molecules (`identity_smiles_match: true`, `outputs/prep_summary.json`); MMFF screening energies 161.8/182.4/200.5/209.7 kcal/mol (seeds 7/0/6/3 retained).
- **GFN2-xTB pre-optimization:** all four converged; energies −90.9366/−100.5308/−110.1208/−114.4363 Ha (screening only; superseded by DFT).
- **ORCA S0 optimizations:** normal termination + optimization converged for all four (logs staged as artifacts `art_s0log_*`).
- **PySCF SCF:** PBE0/def2-SVP E0 = −1416.9855222 (Ph, 624 basis functions) etc.; all SCF and all roots converged; corrected-Ω jobs re-ran SCF and asserted |ΔE0| < 1e-6 Ha against the saved values.
- **Ω defect found and fixed:** v2 output showed Tr(Ω) ≈ −1.06e−5 and CT ≈ 2145 for Ph — diagnosed as the hole/electron-density product being zero by occupied–virtual orthogonality. The three sibling v2 jobs were cancelled, the definition replaced by the 1TDM form, and all CT numbers recomputed from saved amplitudes. Final Tr(Ω) = 0.77–0.94 (Mulliken leakage), normalized to 1.
- **Parser defects found and fixed:** v2 read the velocity-gauge absorption block (Ph S1 f = 0.243 instead of 1.037); v4 let full-TDDFT triplet roots overwrite singlets (S1 misreported as 2.5 eV) because TDDFT logs restart STATE numbering per manifold. Final parser (v5) keys states by (manifold, index) and stops at the velocity header; all 16 logs re-parsed.
- **ORCA resource rejection:** the Py S0 deck initially requested nprocs 12 against an 8-core job limit (`orca_cpu_mismatch`); deck corrected to nprocs 8 and resubmitted under a new key (`orca-s0opt-Py-v2`).
- **Extended-root check:** 16+16-root TDA runs confirm roots 9–16 lie above the S1 region (§5.4).

## 8. Failed, withdrawn and final claims (kept distinct)

- **Failed (5):** PySCF v1 ×4 (Ω array-shape broadcast error after roots had converged; no output written), PySCF v2 Ph (numpy int64 JSON serialization failure; same run exposed the Ω≈0 defect). Traceback preserved: `outputs/execution_jobs/job_444f285b2d09497ebbe68c84c49896b2/stderr.log`.
- **Cancelled (3):** PySCF v2 Na/An/Py, cancelled after the Ph defect was diagnosed.
- **Withdrawn outputs:** hole/electron-density Ω numbers (v1/v2); parser v2 fosc values; parser v4 full-TDDFT state tables; synthesis v1/v2 built on them. **No final number derives from any of these.**
- **Final:** v3 PySCF analyses + corrected 1TDM Ω + parser v5 + synthesis v3, cross-checked by ORCA (two functionals, two response levels, two root counts). In `report/results.json` these are records `r_td_*`, `r_om_*`, `r_orca_*`, `r_parse`, `r_synth`; claims `c_states`, `c_s1char`, `c_t1local`, `c_tn`, `c_series` (supported) and `c_withdrawn` (withdrawn); rejected hypothesis `h_omega_he`.
- **Wording corrections applied in the final assembly (v3):** the Na T5 gap is reported with its true sign (−0.0012 eV, essentially degenerate/marginally above S1) rather than "0.001 eV below"; S1/T1 character statements were aligned to the computed populations (An/Py S1 hole is shared core/acene, not purely core; Na T1 is core/acene-mixed, not purely core-local).

## 9. Limitations

1. Vertical energies only at S0 geometries: no excited-state relaxation, 0-0 energies, adiabatic gaps or emission; solution/solid-state observations are context, not modeled.
2. TDA overestimates triplet energies vs full TDDFT by up to ~0.40 eV; near-resonant Tn−S1 gaps carry a method spread of ~±0.15 eV. Exact degeneracy (notably Na) is not claimed.
3. def2-SVP basis and global hybrids (PBE0, B3LYP-D3BJ); CT-state energies can shift with range-separated functionals or larger bases; no such calibration performed.
4. Mulliken AO partition: 6–23% of the 1TDM norm leaks outside the fragment sum; CT fractions are partition-relative (±~0.1), and LE/CT/HLCT labels depend on the stated thresholds.
5. One ETKDG-derived conformer per molecule; the Ar–bridge torsion (35–71°) was not scanned; no frequency calculation verified the S0 minima.
6. No SOC, nonadiabatic couplings, rates or dynamics: the pathway account is electronic possibility, not kinetic dominance; no device/quantum-yield prediction.
7. The mediating Tn index differs per molecule (T3–T5); correspondence was established by character, and higher-root checks bound but do not exhaust the state space above 16 roots.

## 10. Resource usage (measured)

Aggregated by managed job `job_fb7883fc55744d3c9233fd0e2bc48dd3` from all 52 saved `outputs/execution_jobs/*/status.json` records (44 success, 5 failed, 3 cancelled):

- Sum of per-job durations: **102 266.5 s**; elapsed span first start → last finish: 39 360.1 s.
- Allocated core-hours (requested cores × duration): **280.67**; actual sampled CPU (user+system, host process tree): **247.384 core-hours**.
- Total engine starts including the aggregation job and the two final re-assembly jobs: **55** (the three ~1 s bookkeeping jobs are excluded from the summed wall/core-hour figures).
- Detail: `outputs/resource_usage.json`.

## 11. Output files and provenance

**Deliverables**
- `report/results.json` — structured submission record (4 objects, 9 methods, 37 calculation records, 36 quantities, 6 hypotheses, 5 decisions, 6 claims, 58 artifacts with real SHA-256, conclusion, resources, limitations, failure report). Final assembly job `job_748f8192d7854f4692a3d9e84ac16369`.
- `report/report.md` — this report.

**Primary data (workspace `outputs/`)**
- `outputs/fragments.json`, `outputs/prep_summary.json` — partition + identity verification
- `outputs/{Ph,Na,An,Py}-mP_etkdg.xyz`, `outputs/{m}_s0_b3lyp.xyz` — starting and S0 reference geometries
- `outputs/td_{m}_PBE0_def2SVP_tda.json` (+ `_raw.json`) — PySCF vertical states, f, populations, amplitudes
- `outputs/omega_{m}_PBE0_def2SVP_tda.json` — corrected 1TDM Ω matrices
- `outputs/orca_states_all.json`, `outputs/orca_states_tda16.json` — parsed ORCA cross-checks
- `outputs/research_summary.json` — consolidated tables behind §§1, 5, 6
- `outputs/resource_usage.json` — measured resource accounting
- `outputs/execution_jobs/<job_id>/` — every managed job's inputs, logs, status and outputs (full provenance, including failed/cancelled attempts)

**Code (workspace `code/`)**
- `prep_structures.py`, `td_analysis.py`, `omega_fix.py`, `parse_orca_states.py`, `synthesize.py`, `assemble_results.py`, `aggregate_resources.py`
- ORCA decks: `orca_opt_{m}.inp`, `orca_tda_{m}.inp`, `orca_tda_b3lyp_{m}.inp`, `orca_tddft_{m}.inp`, `orca_tda16_{m}.inp`

All quantities in this report are traceable to the named managed jobs and artifacts; nothing was invented to fill gaps, and withdrawn results are labelled as such.