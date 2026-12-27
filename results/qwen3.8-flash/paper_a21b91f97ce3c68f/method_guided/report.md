# Conformational dependence of 119Sn–13C scalar coupling in three Bu3Sn heterocycles

Paper: `paper_a21b91f97ce3c68f` · Machine-readable record: `report/results.json` (ids used below refer to that file).

## Research question

What electronic factors explain the conformational dependence of tin–carbon scalar coupling across the three supplied heterocycles, and how far does a common explanation apply across the oxygen and sulfur scaffolds?

## 1. What was computed, in order

1. **Family construction** (`m_seeding`, `code/build_seeds.py`, managed RDKit job): 150 ETKDG frames per seed per scaffold, parsed with `removeHs=False` so the identity atom order of `data/pair_*_identity.json` is preserved; UFF pre-relax; frames binned axial/equatorial by |cos| between the C14→Sn vector and the 6-ring mean-plane normal (threshold 0.62). 12 seed frames per family (`outputs/structures/seeds/`, 36 files).
2. **Screening** (`m_xtb_screen`, batch `batch_50a985c547224f76a76c3593de1171f4`): GFN2-xTB optimization of all 36 frames; artifacts in `outputs/analysis/xtb_artifacts_v1.tar.gz`, selection summary `outputs/analysis/reps_summary.json` (`code/make_reps.py`).
3. **Reference geometries** (`m_orca_opt`, native ORCA 6.1.1, deck family `code/orca/opt_*.inp`): `! PBE0 x2c-SVPall X2C TightSCF AutoAux Opt Freq` on the six representatives (`outputs/structures/orca_opt/orca_*.xyz`). Five of six are strict minima (no imaginary frequencies). The first 13_ax minimum carried one −4.73 cm⁻¹ mode; a VeryTightOpt re-run (`job_159d423654d948c3a95e6b9212861640`) plus a single-geometry Freq validation (`job_d3c2c20e1fe842e99bf9aa3bc1c8d93b`, `code/orca_ssc/freq_13_ax_v2.inp`) leaves a −4.88 cm⁻¹ mode that is a C14–H rotation (mass-weighted components concentrated on H47/H48/C14, |d| 0.95/0.29/0.09) — away from the Sn–C14 bond. Final numbers for 13_ax use the v2 geometry; J changes by ≤0.34 Hz between v1 and v2.
4. **Coupling response** (`m_orca_ssc`, decks `code/orca_ssc/ssc_*.inp`, logs under `outputs/execution_jobs/<job>/stdout.log`): PBE0/x2c-TZVPall **X2C** all-electron response SS-SCC with
   `%eprnmr Nuclei = all Sn { ssall, ist = 119 }; Nuclei = 4,6,10,14 { ssall, ist = 13 }` and explicit `SpinSpinAtomPairs {4 3} {4 5} {4 9} {4 13}`, `PrintReducedCoupling true`. Isotopes: **¹¹⁹Sn (gₙ = −2.095) and ¹³C (gₙ = +1.405)** — the negative J sign for all pairs therefore corresponds to positive reduced coupling K (K printed alongside in 10¹⁹ T J⁻²).
   Relativistic treatment verified in every output header: `Relativistic Method ... X2C`, `Scalar-relativistic X2c transformation in RKB enabled`, `Response of the X2C decoupling matrix ... Included`, integrals annotated `YES(X2C)`.
5. **Electronic interpretation** (`m_g16_nbo`, decks `code/g16_nbo/nbo_*.com`): Gaussian 16 PBE0/Def2SVP `Pop=NBO` (built-in NBO 3.1) on the identical geometries — NPA charges and second-order donor→acceptor E(2) flows, atom-mapped (LP on O15/O19 or S16/S18 → BD*(Sn5–C14) vs the three BD*(Sn–Cbutyl)).
6. **Relativistic/implementation controls** (`m_controls`): X2C-off rerun on the 6_ax geometry at the identical basis and `%eprnmr` block (`code/orca_ssc/ssc_6_ax_nonrel.inp`, `job_55ebeb3d72c44ce3b05bf01f13b4e1ae`); CH₃–SnH₃ model with and without X2C (`job_8aa0f14f20504956b39ef3734d357559`, `job_1ad5e4cccaae4c79a589934321bd2347`). Rejected/failed attempts kept in the record: def2-ECP nonrel pilot (J ≈ −0.4 Hz — ECP removes the contact cusp; `calc_pilot_ecp`), unsupported `sss` keyword, ZORA comparison (no Sn functions in ZORA-def2-TZVP of this installation; `job_ddccfcc2e293410fa6f4d5624af9ff9d`).
7. **Analysis** (`m_analysis`): two managed analysis programs (`code/final_analysis.py` → `job_b8036461926648369f550c9607b8308d`; `code/final_analysis2.py` → `job_b94b604176954d47bf9505540288bc4e`) parse every SSC component table, NBO E2 table, frequency block and geometry, and emit the tables below (`outputs/analysis/final*/…` under the job trees).

## 2. Required result 1 — J comparison across the six conformers

All values ¹¹⁹Sn–¹³C **isotropic J in Hz** (signed, as printed; pairs: butyl carbons identity 4, 6, 10 and ring carbon identity 14). Source: `final_numbers.json` (job `job_b94b604176954d47bf9505540288bc4e`).

| conformer | J(Sn–C4) | J(Sn–C6) | J(Sn–C10) | J(Sn–C14 ring) | mean J_Bu (signed) | mean J_Bu (|·|) |
|---|---:|---:|---:|---:|---:|---:|
| 6_ax | −242.1 | −218.2 | −267.7 | −353.2 | −242.7 | 242.7 |
| 6_eq | −290.2 | −258.9 | −289.2 | −423.6 | −279.4 | 279.4 |
| 7_ax | −263.7 | −249.9 | −250.7 | −529.9 | −254.8 | 254.8 |
| 7_eq | −292.2 | −305.8 | −276.5 | −520.5 | −291.5 | 291.5 |
| 13_ax (v2 geom) | −344.4 | −259.6 | −261.1 | −304.4 | −288.4 | 288.4 |
| 13_eq | −274.7 | −272.9 | −270.1 | −221.6 | −272.6 | 272.6 |

Signed **axial − equatorial** contrasts (Hz), with the separate magnitude contrast |J_ax|−|J_eq| (all J are negative here, so signed and magnitude contrasts always differ in sign):

| scaffold | ΔJ C4 (signed / magnitude) | ΔJ C6 | ΔJ C10 | ΔJ ring | Δ mean J_Bu |
|---|---:|---:|---:|---:|---:|
| 6 | +48.1 / −48.1 | +40.7 / −40.7 | +21.5 / −21.5 | **+70.4 / −70.4** | +36.8 / −36.8 |
| 7 | +28.5 / −28.5 | +55.9 / −55.9 | +25.8 / −25.8 | **−9.4 / +9.4** | +36.7 / −36.7 |
| 13 | **−69.7 / +69.7** | +13.3 / −13.3 | +9.0 / −9.0 | **−82.9 / +82.9** | −15.8 / +15.8 |

Key facts: there is **no single-signed axial/equatorial J rule**. For the pyran (6) the equatorial ring coupling is larger in |J|; for the dioxane (7) the ring pair is nearly degenerate while the butyl mean still moves +36.7 Hz; for the dithiane (13) the ring and one butyl carbon reverse direction, and the three butyl carbons of 13 disagree in sign of their ax−eq contrast. Supporting energies (PBE0/X2C, Eh): 6_ax −6919.21187, 6_eq −6919.21375 (eq −1.2 kcal/mol); 7_ax −6955.08163, 7_eq −6955.09240 (eq −6.7); 13_ax(v2) −7602.83896, 13_eq −7602.84024 (eq −0.8).

## 3. Required result 2 — response decomposition (total ≠ FC)

Per-pair isotropic components (Hz; SD/FC cross term printed and zero throughout). Ring pair shown; full table for all 24 pairs in `ssc_parsed.json`/`final_numbers.json`.

| conformer | pair | J_total | FC | DSO | PSO | SD |
|---|---|---:|---:|---:|---:|---:|
| 6_ax | Sn–C14 | −353.2 | −345.3 (97.7 %) | −0.27 | +7.54 | −15.23 |
| 6_eq | Sn–C14 | −423.6 | −414.2 (97.8 %) | −0.27 | +7.23 | −16.44 |
| 7_ax | Sn–C14 | −529.9 | −515.1 (97.2 %) | −0.29 | +3.43 | −17.95 |
| 7_eq | Sn–C14 | −520.5 | −506.0 (97.2 %) | −0.30 | +3.48 | −17.70 |
| 13_ax | Sn–C14 | −304.4 | −298.6 (98.1 %) | −0.27 | +8.45 | −14.04 |
| 13_eq | Sn–C14 | −221.6 | −218.2 (98.5 %) | −0.26 | +11.11 | −14.17 |

The non-FC remainder (DSO+PSO+SD+SD/FC) is −3.3 to −14.8 Hz and is **conformation-selective** (e.g. ring PSO ax−eq: +0.3 (6), −0.1 (7), −2.7 Hz (13)), so the FC term alone does not carry the response; however every ax−eq **contrast** is >95 % FC-generated (e.g. 13 ring: FC −80.3 of −82.9 Hz). Reduced coupling K was printed alongside with the expected sign inversion (gn(¹¹⁹Sn)<0).

**Relativistic dependence of these numbers** (control runs): at the identical 6_ax geometry and x2c-TZVPall basis, removing X2C gives J = −816.7 / −763.1 / −872.1 / **−1055.1 Hz** (ratios 3.0–3.5×); the CH₃SnH₃ model moves −185.8 → −926.7 Hz (5.0×), with FC −182.7 → −920.8 Hz. The scalar-relativistic contraction of the Sn 5s density suppresses |FC|; all reported J are meaningful only under the declared X2C Hamiltonian. (Caveat: single, relativistically contracted basis family — indicative, not a quantitatively isolated relativistic contribution; ZORA cross-check failed for lack of Sn functions.)

## 4. Required result 3 — the lone-pair hypothesis, atom-resolved, across scaffolds

Geometry (X2C-DFT minima): axial C14→Sn vectors have |cos| 0.74–1.00 to the ring plane normal, equatorial 0.23–0.36. Ring d(Sn–C14): axial 2.202–2.221 Å vs equatorial 2.184–2.198 Å — axial ring bonds are consistently **longer**.

NBO second-order flows into the ring acceptor BD*(Sn5–C14) (kcal/mol, PBE0/Def2SVP NBO 3.1; per-row print threshold 0.5):

| conformer | LP→σ*(Sn–C14) | donor detail | all-donor σ*(Sn–C14) | LP→σ*(Sn–Cbutyl) | min\|180°−torsion(het–C14–Sn–Cbutyl)\| |
|---|---:|---|---:|---|---:|
| 6_ax | **10.68** | LP1 O19 2.84 + LP2 O19 7.84 | 35.79 | 0.52 (LP2→C4) | 37.1° |
| 6_eq | **0.00** | (none above threshold) | 28.63 | 1.60 (LP1→C6) | 0.8° |
| 7_ax | **8.08** | O15 0.64 + O19 7.44 | 31.92 | 2.42 (C4, C6) | 11.0° |
| 7_eq | **0.00** | none | 27.82 | 1.92 (C4, C10) | 29.4° |
| 13_ax | **4.65** | S16 2.33 + S18 2.32 | 39.43 | 6.23 (all three C) | 23.4° |
| 13_eq | **1.42** | LP2 S16 0.71 + LP2 S18 0.71 | 32.59 | 0.00 | 7.2° |

Interpretation (`h_axeq_lonepair` status *revised*, claims `c_lpgate`, `c_not_transferable`):

- **Supported part.** The antiperiplanar LP→σ*(Sn–C14) channel is real and conformation-gated for both oxygen scaffolds: in 6_ax/7_ax the ring-adjacent LP(2) is aligned with the axial Sn–C14 σ* and donates 8–11 kcal/mol, and that flow drops to zero (below threshold) in both equatorial O conformers, where the LP instead feeds σ*(Sn–Cbutyl) — the stereoelectronic (exocyclic-anomeric-type) gating works exactly as hypothesized and even picks the correct axial direction in 7 where the butyls sit antiperiplanar to different LPs. In 13 the same gating appears (4.65 ax vs 1.42 eq) but is much weaker — S lone pairs are softer/poorer σ-donors — and in 13_eq a different LP (in-plane) retains partial antiperiplanar contact.
- **Limit part.** A *common signed J response* is not obtained from this channel: LP flow increases ax>eq in all three scaffolds, yet ring J moves to *less* negative ax (6: +70.4 Hz), ~flat (7: −9.4 Hz) and *more* negative ax (13: −82.9 Hz). Across the six conformers r(|J_ring| vs E2_LP) = −0.02 (n = 6). The LP flow instead correlates with the ring bond lengthening (r(E2, d) = 0.95) — i.e. the hypothesis explains a **structural/electronic** response (σ* filling, longer/weaker ring C–Sn bond; NPA Sn charges shift by ≤0.07 e but not with a common ax/eq direction (6/7 ax smaller, 13 ax larger) whose translation into FC coupling changes scaffold-dependently: for C–O–C frameworks the equatorial geometry retains through-bond (σ-bond-path) contact polarization that keeps |J| large (and in 6_eq even larger than ax), whereas the soft sulfur scaffold collapses the equatorial FC term (−221.6 Hz is the smallest ring coupling computed) and shifts most of the conformational response onto the nearest butyl (C4, −69.7 Hz).
- **Verdict.** The antiperiplanar lone-pair → σ*(Sn–C14) picture is a valid, atom-mapped *component* of the conformational response in all three scaffolds but is not a transferable signed rule for ¹¹⁹Sn–¹³C coupling: it holds quantitatively for the O-ring gating of the donation itself, and fails as a universal predictor of the direction of ΔJ once the sulfur scaffold is included (hypotheses `h_bu_mean_ax_eq`, `h_total_ne_fc`, `h_family_pref` rejected as stated).

## 5. Conventions, validation and limits

- Charge 0, multiplicity 1 (closed-shell singlet) declared on every job; all six families sampled independently — no family preference assumed (`h_family_pref`: equatorial is in fact lower in energy for all three scaffolds at DFT level, by 1.2/6.7/0.8 kcal/mol).
- Identity mapping verified against `data/pair_*_identity.json` in every structure used (0-based: Sn = 4; butyl C = 3, 5, 9; ring C14 = 13). Atom-order-preserving parsing (`removeHs=False`) throughout.
- Minima validated by analytical frequencies (`calc_opt_*` validation strings); the single residual soft mode in 13_ax (−4.88 cm⁻¹, terminal H rotation) is documented and its J sensitivity bounded (≤0.34 Hz, `calc_ssc_13_ax_v1` kept as exploratory).
- Units: J in Hz (isotropic), components FC/SD/PSO/DSO + SD/FC cross as printed; K in 10¹⁹ T J⁻²; E(2) in kcal/mol; distances Å; energies Eh and kcal/mol as labelled.
- Main limitations: one representative per family (no Boltzmann averaging — none is claimed); single response basis (x2c-TZVPall) and one functional (PBE0; TPSS pilot differs strongly on the model); NBO at a different (NR, def2-SVP) level with a 0.5 kcal/mol row threshold, so "0.0" LP flows are lower bounds; gas phase; no spin–orbit; relativistic effect demonstrated only as X2C-on/off, not isolated quantitatively. Full list in `results.json → limitations`.

## 6. Evidence index (workspace paths)

| item | path |
|---|---|
| SSC decks / logs (6) | `code/orca_ssc/ssc_*.inp` · `outputs/execution_jobs/{job_56210e570e03446682e51dd188f5c10f, job_cc5effe3f95040acb7e3083f7d344505, job_7bf30ac6598f49c692abc342477ebce2, job_2eef4c7965cf474e994be8a206dc998c, job_b6051c25945f44a3be2c95641429b45b, job_beb8cf0740dd4285893d854238ecf41b}/stdout.log` |
| Opt+Freq logs | `outputs/execution_jobs/job_{95877e92…,59491896…,648cf1af…,286d2a12…,3a77a209…,d3c2c20e…,83df1053…}/stdout.log` |
| NBO logs | `outputs/execution_jobs/job_{3f3aa115…,2e5d0726…,1e77a100…,1fd2cf25…,ebc78779…,feca67ff…}/stdout.log` |
| Controls | `outputs/execution_jobs/job_{55ebeb3d…,8aa0f14f…,1ad5e4cc…,ddccfcc2…}/stdout.log`, `code/pilot_orca_ecp_ss.inp` |
| Structures | `outputs/structures/{seeds,xtb_reps,orca_opt}/…` |
| Analysis outputs | `outputs/execution_jobs/job_b8036461926648369f550c9607b8308d/outputs/analysis/final/{ssc_parsed,nbo_parsed,summary}.json`; `outputs/execution_jobs/job_b94b604176954d47bf9505540288bc4e/outputs/analysis/final2/{donor_report,final_numbers}.json` |
| Analysis code | `code/{build_seeds,make_reps,final_analysis,final_analysis2,build_results}.py` |
| SHA-256 registry | `outputs/analysis/artifact_hashes.json` |
