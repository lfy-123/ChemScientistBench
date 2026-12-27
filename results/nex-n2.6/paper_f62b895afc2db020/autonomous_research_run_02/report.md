# case_12 — Mechanism and diastereoselectivity of the thioxanthone-sensitized bicyclic ring expansion of substrate S

## 1. Question and approach

Substrate S (C16H18O3; cyclobutanone carbonyl C18=O19 with ring bond C5–C18, pendant alkene C7=C8, phenyl and ester substituents) is irradiated at 395 nm in DMSO with thioxanthone (TXO, C13H8OS) as sensitizer and forms a bicyclic product. The supplied product candidates differ in relative configuration (cis/trans). The questions addressed are: (1) how the reactive electronic state is reached, (2) which bond-forming/bond-breaking sequence produces the bicyclic connectivity, (3) which relative configuration is favored in **formation**, and (4) how the selectivity-determining precursor and electronic state connect to the observed pathway.

All quantum chemistry was performed at B3LYP-D3(BJ)/def2-SVP with RIJCOSX/def2/J in ORCA 6.1.1, gas phase, TightSCF, default DEFGRID2 grid. Singlet states are restricted (RKS), triplet states unrestricted (UKS, ΔSCF, charge 0, multiplicity 3 in every input deck). Vertical singlet excitations used TDA-TD-DFT (B3LYP/def2-SVP, PySCF) because ORCA 6.1.1 offers no `TDDFT` simple keyword. Mechanistic coordinates were mapped with constrained relaxed scans (`%geom Scan B i j = start,end,steps`) and the saddle points were refined with `OptTS` + Hessian/frequency. Every calculation ran through the managed Chemistry MCP layers (`submit_native_job` for ORCA, `submit_analysis_program` for parsing/consolidation); 43 jobs are recorded, 37 succeeded, 6 failed (all superseded; see §6).

**Energy bookkeeping (applies to every number below).** Electronic energies are ORCA `FINAL SINGLE POINT ENERGY` values including the D3(BJ) correction (scan `.dat` files omit D3 and were not used). Gibbs energies add ORCA harmonic thermochemistry at **T = 298.15 K, p = 1 atm**, with low-frequency modes treated harmonically (no hindered-rotor/quasi-harmonic correction). Each system is a **single molecule** (intramolecular reaction coordinate; no binding partners). The **common reference is the optimized ground-state substrate, E[S(S0)] = 0**; vertical quantities are referenced at the S0 (or, where stated, product/biradical) optimized geometry. Solvent: **gas phase** (the DMSO medium of the experiment is not modeled; see §6). Machine-readable values: `outputs/analysis/final_metrics.json`, with per-tag raw data in `outputs/orca/orca_results.json` and `outputs/tddft/tddft_results.json`.

## 2. Access to the reactive state (Required result 1)

| Quantity | Value | Definition |
|---|---|---|
| Photon 395 nm | 72.38 kcal/mol (3.139 eV) | E = 1239.84 eV·nm / λ |
| S: S1 vertical (TDA) | 95.04 kcal/mol (4.122 eV, 301 nm) | S0-optimized geometry |
| TXO: S1 vertical (TDA) | 83.13 kcal/mol (3.605 eV, 344 nm; dark n,π*, f≈10⁻⁷; bright π,π* at 5.08 eV) | S0-optimized geometry |
| TXO: E_T adiabatic / vertical | **64.24** / 68.96 kcal/mol | E[T1 opt] − E[S0 opt]; UKS ΔSCF |
| S: E_T adiabatic / vertical | **56.97** / 87.72 kcal/mol | E[T1 opt] − E[S0 opt]; UKS ΔSCF |
| Triplet energy transfer ΔE / ΔG | **−7.27** / −7.77 kcal/mol | E_T(S) − E_T(TXO); ΔG from 298.15 K Gibbs |

The substrate cannot absorb the 395 nm photon (its first singlet excitation is at 301 nm), while TXO absorbs in the near-UV/visible edge. TXO's adiabatic triplet energy (64.24 kcal/mol — consistent with the known ~65 kcal/mol sensitizer) lies above the substrate's (56.97 kcal/mol), so Dexter-type triplet–triplet energy transfer is exergonic by 7.27 kcal/mol (ΔG = −7.77 kcal/mol at 298.15 K). The substrate is thereby delivered to its **folded T1 state** (T1 geometry: C8···C18 = 3.42 Å, preorganized for carbonyl–alkene interaction; <S²> = 2.027, i.e., a clean triplet). Evidence: `outputs/orca/geom_s_t1.xyz`, job `job_eb208589…` (`s_t1.inp`); TDDFT: `outputs/tddft/tddft_results.json`, job `job_a150713e…`.

## 3. Bond changes, ring expansion, and the energy profile (Required result 2)

The cascade on the triplet surface (all values kcal/mol above S(S0) = 0, electronic):

| State | Energy | Barrier from previous | Evidence |
|---|---|---|---|
| S(S0) | 0.00 | — | `geom_s_s0.xyz` |
| T1(S) folded | 56.97 | — (populated by TET, §2) | `geom_s_t1.xyz` |
| **TS1** C8–C18 addition | 67.35 | **10.38** from T1 | `geom_ts1.xyz`, 1 imag. freq −392.64 cm⁻¹ |
| BR1 ketyl–alkene biradical | 52.95 | −14.40 from TS1 | scission-scan start (C18–C5 = 1.55 Å) |
| **TS2** C18–C5 β-scission | 55.53 | **2.58** from BR1 | `geom_ts2.xyz`, 1 imag. freq −457.52 cm⁻¹ |
| BR2_cis ring-expanded biradical | 40.11 | −15.42 from TS2 (BR1→BR2: −12.84) | `geom_br2_cis.xyz`, 0 imag. freq |
| BR2_trans | 39.59 | — | `geom_br2_trans.xyz`, 0 imag. freq |
| P_cis (after ISC + C5–C12 closure) | 3.24 | closure −36.87 from BR2_cis | `geom_p_cis_s0.xyz`, 0 imag. freq |
| P_trans | 22.38 | closure −17.22 from BR2_trans | `geom_p_trans_s0.xyz`, 0 imag. freq |

**Mechanism.** From T1, the alkene terminus C8 adds to the cyclobutanone carbonyl carbon C18 (TS1, +10.38 kcal/mol — readily accessible under sensitization) giving the ketyl–alkene 1,4-biradical BR1. BR1 then cleaves the cyclobutanone ring bond C18–C5 (β-scission, TS2 only +2.58 kcal/mol above BR1 — essentially barrierless), expanding the four-membered ring and producing the ring-expanded biradical BR2 (cyclopentanone-fused skeleton) 12.84 kcal/mol below BR1. Intersystem crossing to the singlet surface followed by C5–C12 radical-pair closure (C5–C12 = the new bond completing the bicyclic framework) gives the product. This is an oxa-di-π-methane-type triplet ring-expansion cascade: **new bonds C8–C18 and C5–C12, broken bond C18–C5**.

Validation: both transition states were located with `OptTS` and confirmed by Hessian analysis to be first-order saddle points (exactly one imaginary frequency each: −392.64 cm⁻¹ for TS1, −457.52 cm⁻¹ for TS2); BR1 (scan-derived), BR2_cis/trans, P_cis and P_trans are minima (0 imaginary frequencies); all optimizations converged with normal termination. The C8–C18 addition scan (`outputs/scans/scan_profiles_addition2.json`) and the C18–C5 scission scan (`outputs/scans/scan_profiles_scission.json`) bracket the same stationary points; the scission-scan endpoint (−845.100854 Eh) matches the independently optimized BR2_cis (−845.100840 Eh) to 1.4×10⁻⁵ Eh.

## 4. cis/trans formation preference (Required result 3)

The selectivity precursor is defined explicitly: **BR1, the common triplet ketyl–alkene biradical** reached after the C8–C18 addition from T1(S). Everything downstream branches from BR1.

1. **The productive scission delivers the cis-leading biradical.** The relaxed C18–C5 scission from BR1 descends into BR2_cis (endpoint = optimized BR2_cis). BR2_cis (40.11) and BR2_trans (39.59) are **near-degenerate** — trans is only 0.52 kcal/mol lower in electronic energy (0.38 kcal/mol in ΔG). Biradical stability therefore does **not** control selectivity.
2. **Both singlet closures are barrierless, so the closure step does not kinetically discriminate by barrier height.** The C5–C12 relaxed scans on the singlet surface (from the product side) are monotonic downhill for cis and show only a 0.36 kcal/mol ripple for trans (still below the biradical asymptote). Triplet-surface closure scans (cis_t/trans_t) climb toward the biradical region, supporting ISC-then-singlet-closure as the productive route.
3. **The driving forces favor cis decisively.** Closure from BR2_cis is exergonic by −36.87 kcal/mol versus −17.22 for BR2_trans; at the matched singlet-biradical coordinate (C5–C12 = 2.60 Å) the cis surface lies 1.19 kcal/mol below trans. The cis product is **19.13 kcal/mol (ΔG 20.15 kcal/mol) more stable** than the trans product (the trans framework forces the phenyl and ester substituents into severe steric clash; its computed ring-opening bound is also far lower, 16.50 vs 35.02 kcal/mol).

**Prediction: the cis bicyclic product is favored in formation.** The argument is explicitly a formation argument from the shared BR1 → BR2_cis channel (direct scission product, largest closure driving force) — it is not an inference from product stability alone, even though product stability (19 kcal/mol) reinforces the same conclusion. cis/trans assignment was verified numerically: the sign product of the two substituents (ester C3, phenyl C13) relative to the C5–C12–C19 ring plane is +1 for the cis candidate and −1 for the trans candidate in the optimized geometries.

## 5. Contrary pathways and their reconciliation (Required result 4)

- **Alternative addition mode (mode B, C7–C18).** The relaxed C7–C18 bond-formation scan on the triplet surface climbs monotonically to **86.33 kcal/mol** (29.4 kcal/mol above T1) with no stable intermediate (`outputs/scans/scan_profiles_mode_b.json`). Inaccessible from the sensitized triplet.
- **Direct Norrish-I α-cleavage (C18–C5 from T1).** The relaxed scan from the T1 minimum rises monotonically to **98.92 kcal/mol** (≈42 kcal/mol above T1) before collapsing onto the BR2 surface at long C18–C5 distances (`outputs/scans/scan_profiles_norrish1.json`). Direct α-cleavage is inaccessible; the ring expansion instead occurs only **after** C8–C18 addition (i.e., from BR1, where the same bond breaks behind a 2.6 kcal/mol barrier).
- **Paternò–Büchi / carbonyl [2+2]** would require singlet excited carbonyl chemistry; the substrate is populated in T1 by sensitization and the T1 geometry/addition scan shows biradical (stepwise) character (<S²> ≈ 2.03 throughout BR1/BR2), ruling out a concerted singlet cycloaddition.

These reconcile with the established pathway: the only low-energy exit from T1(S) is TS1 (addition), and the Norrish-I coordinate only reaches the same biradical surface after crossing a ≥40 kcal/mol hill, so it cannot compete.

## 6. Failed attempts, limitations, unresolved items

- ORCA jobs using the unavailable `Grid5`/`NoFinalGrid` keywords (TXO S0/T1, first attempts) failed with exit status 4 and were rerun with the default DEFGRID2 grid (`txo_s0_v2`, `txo_t1_v2` succeeded).
- ORCA native TDDFT jobs failed (no `TDDFT` simple keyword in ORCA 6.1.1); singlet excitations were computed with PySCF TDA in the programmable layer instead.
- An early structure-generation script and one parser submission failed (input-staging issues) and were superseded by successful reruns; the final parser run is `parse_orca_v4` (12 logs) and the consolidation run is `final_metrics_v2`.
- Unresolved: a numerical cis:trans ratio (needs nonadiabatic dynamics/ISC branching); BR2_cis↔BR2_trans interconversion barriers; explicit DMSO solvation; spin–orbit couplings; hindered-rotor treatment of low-frequency modes. Gas-phase energetics could shift absolute barriers by a few kcal/mol but are unlikely to reverse the 19 kcal/mol product gap or the pathway ordering.

## 7. Provenance index

- Consolidated metrics: `outputs/analysis/final_metrics.json` (job `job_7bee7d61…`, key `final_metrics_v2`)
- Parsed quantum results: `outputs/orca/orca_results.json` (job `job_3c4cc1e3…`, key `parse_orca_v4`); TDDFT: `outputs/tddft/tddft_results.json`
- Native inputs/outputs for all 21 ORCA calculations and the scan/TS/min jobs are listed with exact paths in `report/results.json` → `evidence[]`; geometries: `outputs/orca/geom_*.xyz`; scan profiles: `outputs/scans/scan_profiles*.json`
- Machine-readable claims/metrics/evidence with IDs: `report/results.json` (case_id `case_12`)
