# Molecular account of the luminescence and light-induced ROS behavior of YBL-OH, YBL and YOL

**Question.** What molecular account connects the luminescence and light-induced ROS-related behavior of the three supplied styryl dyes?

**Supplied observations (not reproduced here, taken as given):** all three dyes show long-wavelength fluorescence that increases as the ethanol fraction rises from 0 to 99% in DMSO/ethanol mixtures (aggregation-sensitive emission), and all three produce a light-dependent total-ROS DCFH signal at 470 nm, 50 mW/cm², 5 μM dye, 10 μM DCFH in PBS.

---

## 1. Direct answer

The three dyes are bromide salts of **one shared donor–π–acceptor (D–π–A) cation family**: a neutral triarylamine donor (diphenylamino–phenyl) linked through thiophene and an (*E*)-vinylene bridge to a **cationic azinium acceptor** — quinolinium in YBL-OH and YBL, pyridinium in YOL. All computed vertical photophysics follows from this single architecture:

1. **Shared ICT emission chromophore.** In every dye the lowest bright singlet S1 is an intramolecular charge-transfer (ICT) ππ* excitation that is >97% HOMO→LUMO and moves ≈0.5 e from the diphenylamino donor to the azinium ring. Vertical S1 energies in implicit water (B3LYP-D4/def2-SVP TDA, at the optimized S0 geometries) are **1.917 eV (646.8 nm, f = 1.366) for YBL-OH, 1.889 eV (656.3 nm, f = 1.408) for YBL, and 2.101 eV (590.1 nm, f = 1.276) for YOL**. The large oscillator strengths and red excitation energies are the molecular basis of the shared long-wavelength fluorescence.

2. **The acceptor ring — not the tail — sets the ordering.** The fused benzo ring of quinolinium makes a stronger, more spatially localized electron sink: LUMO weight on the azinium fragment is ≈55% for YBL/YBL-OH vs ≈46% for YOL, and the acceptor gains −0.48 e in S1 vs −0.41 e for YOL. This lowers both S1 and T1 of the quinolinium dyes by ≈0.21 eV relative to pyridinium. The ordering **YOL > YBL-OH > YBL** is preserved with the range-separated CAM-B3LYP functional (S1 = 2.767 / 2.559 / 2.520 eV) and with the larger def2-TZVP basis (shifts ≤ 0.012 eV). By contrast, replacing the terminal CH3 of the nonyl tail with OH (YBL-OH vs YBL) changes S1 by only 0.028 eV and T1 by 0.035 eV, and the tail carries ≈ −0.01 e of the S1 charge transfer: **the OH group is electronically a spectator**. Any substantial experimental difference between YBL-OH and YBL must therefore originate in physical factors (hydrogen bonding, aggregation propensity, uptake), not in a different chromophore electronic structure.

3. **Aggregation-sensitive emission = restricted intramolecular rotation, competing with dark aggregate CT states.** Two physical-state models were computed:
   - *Rotor model*: rigidly twisting the azinium ring about the azinium(C4)–vinyl bond of YBL from the planar minimum to 90° costs only **6.50 kcal/mol on S0** (2.16 kcal/mol at 30°), but the S1 oscillator strength collapses from **1.406 to 0.025 (98% loss)** and S1 drops from 1.861 to 1.661 eV (CPCM ethanol). A low-barrier torsion thus converts the bright planar ICT state into a **dark twisted ICT state** — an efficient nonradiative funnel in fluid solution. Restricting this rotation in aggregates (high ethanol fraction) removes the funnel and restores emission: a restriction-of-intramolecular-motion (RIM/TICT) account of the observed AIE-type enhancement.
   - *Aggregate model*: a cofacial antiparallel YBL dimer (4.2 Å plane separation, 3.0 Å lateral offset, charge +2) shows a **bright monomer-like exciton state at 1.888 eV (f = 2.649**, ≈2× monomer, slightly blue-shifted by +0.027 eV) lying **above two dark inter-monomer charge-transfer states at 1.573 eV (f = 0.009) and 1.612 eV (f = 0.025)**, whose hole is delocalized 50/50 over the two monomers while the particle is ~88/12 localized (exciton/CT splitting 0.315 eV). Aggregation therefore also *creates* dark channels; the observed net enhancement indicates that rotor restriction dominates over aggregate CT quenching for these dyes in the stated experiment. The continuum solvent calculations support this partition: the water→ethanol S1 shift is only 0.026–0.032 eV, far too small to explain the emission change by medium polarity alone.

4. **Light-induced ROS: a shared, energetically allowed triplet channel — propensity, not rate.** The vertical T1 energies are **1.381 / 1.346 / 1.544 eV** (YBL-OH / YBL / YOL), all **above the 0.98 eV needed to sensitize O2(a¹Δg)**: T1 − 0.98 eV = **+0.401 / +0.366 / +0.564 eV** (B3LYP) and +0.672 / +0.641 / +0.835 eV (CAM-B3LYP). T2 lies above S1 by ≈0.22–0.23 eV, so T1 is the relevant lowest triplet. S1 sits 0.72 / 0.75 / 0.54 eV below the 470 nm pump photon (2.638 eV), so the pump populates the manifold above S1 with ample excess energy. The vertical singlet–triplet gaps ΔE(S1−T1) = 0.536 / 0.543 / 0.557 eV (B3LYP; 0.907 / 0.899 / 0.952 eV with CAM-B3LYP) are moderate — not the sub-0.1 eV gaps of engineered TADF emitters — so no claim of fast ISC is made. **All three dyes are energetically capable of triplet-mediated ¹O2 sensitization, with YOL having the largest driving force and YBL the smallest; this is consistent with the shared light-dependent DCFH response but establishes no ISC rate, triplet yield, or ROS quantum yield.** A difference in DCFH signal between dyes would not, by itself, establish distinct molecular ROS rate constants: the indicator convolves absorption, excited-state branching, O2 availability, indicator kinetics and aggregation/uptake.

**One-sentence account:** one ICT chromophore whose acceptor ring tunes the red emission and triplet energy, whose emissive state is switched off by a nearly free azinium–vinyl rotation (and by dark inter-dye CT states in cofacial contact) and switched back on by aggregation-induced restriction of that rotation, and whose lowest triplet lies safely above the ¹O2 threshold in all three dyes — a common energetic propensity for light-driven ROS generation, not a measured or computed rate.

---

## 2. Systems, correspondence and scope

| Dye | Cation (Br⁻ omitted as spectator) | Formula | Atoms | Acceptor | Tail |
|---|---|---|---|---|---|
| YBL-OH | (E)-1-(8-hydroxyoctyl)-4-[2-(5-[4-(diphenylamino)phenyl]thiophen-2-yl)ethenyl]quinolin-1-ium | C41H41N2OS⁺ | 86 | quinolinium | 8-hydroxyoctyl |
| YBL | 1-nonyl analog | C42H43N2S⁺ | 88 | quinolinium | nonyl |
| YOL | 1-nonyl pyridinium analog | C38H41N2S⁺ | 82 | pyridinium | nonyl |

Identities from `data/inputs/system.json`; SMILES transcription, formula, formal charge (+1) and (*E*)-vinylene stereo verified with RDKit (`outputs/execution_jobs/job_0f45a640bba041b1a46c07ded3517cd5/outputs/structures/dye_identity_and_conformers.json`).

**Physical-state correspondence.** All electronic-state calculations use charge +1, multiplicity 1 (dimer +2, singlet). S0 minima were optimized in CPCM(water) to correspond to the aqueous PBS ROS measurement; CPCM(ethanol) and CPCM(DMSO) single-environment calculations at the fixed water geometry represent the two mixture components; a gas-phase YBL calculation isolates the reaction-field effect. The DMSO/ethanol *mixture* and the aggregated state cannot be represented by a continuum, which is precisely why explicit rotor and dimer models were built. The bromide counterion is omitted as a spectator (its heavy-atom effect on ISC is not modeled — see limitations).

**Out of scope (not computed, no claims made):** quantitative ROS yields, ISC rates, spin–orbit couplings, O2 reaction pathways, bulk heating, therapeutic performance.

---

## 3. Action sequence, software and settings

All computation ran through managed MCP jobs (65 terminal jobs; job IDs below are workspace directories under `outputs/execution_jobs/`).

| Stage | Method / software | Key settings | Jobs |
|---|---|---|---|
| A. Identity + conformers | RDKit (managed analysis program `code/build_structures.py`) | ETKDGv3, 24 confs, seed 20261206; MMFF94s relaxation; Kabsch-RMSD diverse selection of 4/dye | job_0f45a640bba041b1a46c07ded3517cd5 |
| B. Conformer refinement | GFN2-xTB 6.7.1, `optimize_geometry` Action batch (12 items) | tight opt, charge +1, singlet | batch_58a0a0ecd30644f3b9173a1671d56ff1; winners job_71adcdee…, job_e885ec42…, job_239d05c3… |
| C. S0 DFT optimization | ORCA 6.1.1, `optimize_geometry` Action batch (3 items) | B3LYP-D4/def2-SVP, CPCM(water), TightOpt, MaxIter 400, 16 cores each | job_9c6f29e0… (YBL-OH), job_2a64ff1e… (YBL), job_36087b06… (YOL) |
| D. Fragments + aggregate models | numpy/RDKit managed program `code/fragments_and_models.py` | 6 chemical fragments/dye; torsion report; cofacial dimer (plane-fit SVD, 180° rotation, contact-maximizing offset search); rigid twist models 30/60/90° | job_d386fa52b09b47c7a36efbbf7cc1b0a7 |
| E. Vertical excitations | ORCA 6.1.1 native jobs, decks in `code/tddft_decks/` | TDA-DFT, RIJCOSX + def2/J, TightSCF; singlets NRoots 8 with UPOP/IROOTLIST 1; triplets IRootMult triplet NRoots 6; ETol/RTol 1e-6; B3LYP-D4/def2-SVP in water/ethanol/DMSO/gas; CAM-B3LYP-D4/def2-SVP (s+t, all 3 dyes); B3LYP-D4/def2-TZVP (s+t, YBL & YOL); dimer NRoots 10, CPCM(ethanol) | 30 native jobs (IDs in results.json artifact index) |
| F. MO/overlap export | `orca_2json` native jobs (`code/orca_json_conf.json`) | MOCoefficients, Basisset, S-Matrix | job_4a69a3da… (YBL), job_891a63c8… (YBL-OH), job_2c0071a1… (YOL), job_5b690ece… (dimer) |
| G. Spatial + state analysis | managed programs `code/parse_excited_states.py`, `code/analyze_aggregates.py` | Löwdin S0/S1 fragment Δq; Mulliken gross AO populations q_μ(i)=C_μi(SC)_μi; dimer hole/particle per-monomer weights from TDA amplitudes | job_9728425f… (monomers v2), job_ae5d21ec… (aggregates) |
| H. Consolidation | managed programs `code/final_consolidate.py`, `code/supplement_checks.py` | TZVP/CAM merges, derived descriptors, report-ready tables | job_1151c38b…, job_cdef632f… |

Resource envelope respected throughout: ≤48 cores, ≤200 GiB total reservations, 0 GPUs.

---

## 4. Key intermediate and final results

### 4.1 Ground states
GFN2-xTB ranking selected YBL-OH conf0 (−121.500330 Eh), YBL conf2 (−120.601266 Eh), YOL conf2 (−111.006735 Eh). DFT re-optimization converged for all three: **S0 energies −2167.476979 / −2131.601254 / −1978.150541 Eh** (B3LYP-D4/def2-SVP, CPCM water). The optimized chromophores are essentially planar: azinium(C4)–vinyl torsions 0.80° (YBL-OH), −2.80° (YBL), 179.93° (YOL, equivalent planar); vinylene dihedrals ≈180° (*E* retained). MMFF had suggested large (~70°) azinyl–vinyl twists; DFT corrected this — the planarity matters because it makes the twisted geometries *excursions*, not the minimum (`…/job_d386fa52…/outputs/analysis/v3/geometry_report.json`).

### 4.2 Headline excited-state table (B3LYP-D4/def2-SVP TDA, CPCM water, vertical)

| Quantity | YBL-OH | YBL | YOL | Unit |
|---|---|---|---|---|
| S1 | 1.917 | 1.889 | 2.101 | eV |
| S1 wavelength | 646.8 | 656.3 | 590.1 | nm |
| S1 f (length gauge) | 1.366 | 1.408 | 1.276 | — |
| T1 | 1.381 | 1.346 | 1.544 | eV |
| T2 | 2.139 | 2.113 | 2.330 | eV |
| ΔE(S1−T1) | 0.536 | 0.543 | 0.557 | eV |
| S1−T2 | −0.222 | −0.224 | −0.229 | eV |
| T1 − 0.98 eV (O2 a¹Δg) | **+0.401** | **+0.366** | **+0.564** | eV |
| S1 − 470 nm photon | −0.72 | −0.75 | −0.54 | eV |
| KS HOMO–LUMO gap | 2.074 | 2.034 | 2.278 | eV |

Source: `…/job_1151c38b…/outputs/analysis/final_table.csv`; per-state compositions in `…/job_9728425f…/outputs/analysis/v2/excited_state_summary.json`.

**Cross-checks** (`…/job_cdef632f…/outputs/analysis/final_with_supplement.json`):
- CAM-B3LYP: S1 = 2.559 / 2.520 / 2.767 eV; T1 = 1.652 / 1.621 / 1.815 eV; ΔEST = 0.907 / 0.899 / 0.952 eV. Ordering YOL > YBL-OH > YBL holds for both manifolds (explicit boolean checks true). T1 − 0.98 eV remains +0.64…+0.84 eV.
- def2-TZVP: YBL S1 1.885 (−0.004), T1 1.338 (−0.008); YOL S1 2.094 (−0.007), T1 1.532 (−0.012 eV). Basis convergence is excellent; YBL-OH TZVP not run (chromophore identical to YBL; remote tail spectator).
- The KS gap is *not* the physical observable: it changes by ~2 eV between functionals while the state ordering and CT character do not. Interpretation rests on the state energies and spatial decomposition, not the single gap.

### 4.3 Spatial electronic evidence (water, unrelaxed S1)

Fragment charge differences Δq = q(S1) − q(S0), Löwdin, summed over chemical fragments (e):

| Fragment | YBL-OH | YBL | YOL |
|---|---|---|---|
| NPh2 donors | +0.5016 | +0.5080 | +0.5129 |
| central phenyl | +0.2063 | +0.1999 | +0.1920 |
| thiophene | −0.0759 | −0.0789 | −0.1154 |
| vinylene bridge | −0.1373 | −0.1361 | −0.1679 |
| azinium acceptor | **−0.4843** | **−0.4829** | **−0.4082** |
| N-alkyl tail | −0.0104 | −0.0100 | −0.0133 |

(Values from `excited_state_summary.json`; the donor end — NPh2 plus its phenyl — loses ≈0.71 e, the acceptor end — azinium plus bridge and thiophene — gains it, and the tail is inert.) Frontier-MO spatial weights (Mulliken gross AO populations from exported C and S; YBL shown, others nearly identical): HOMO = 47.8% NPh2 + 26.4% central phenyl + 14.6% thiophene; LUMO azinium weight 0.547 / 0.546 / **0.463** — YOL's pyridinium is a weaker, less localized sink, with more LUMO density left on thiophene/vinylene. This is the spatial statement of the benzo-fusion effect, and it also shows the OH tail is absent from both frontier orbitals.

### 4.4 Solvent response (YBL, fixed geometry)
S1: gas 1.576 → ethanol 1.861 → DMSO 1.866 → water 1.889 eV. The transition blue-shifts by ~0.31 eV from gas to water (negative solvatochromism): the reaction field stabilizes the charge-localized cationic ground state more than the charge-separated ICT excited state. Water−ethanol differences remain only 0.026–0.032 eV across the three dyes. Meanwhile the *ground* state is strongly solvated (YBL S0: gas −2131.478396 Eh vs ethanol −2131.530883 Eh, ≈1.43 eV stabilization of the cation). Conclusion: the large ethanol-fraction emission enhancement cannot be a continuum-polarity S1 shift; it must involve aggregation/motion, motivating §4.5–4.6.

### 4.5 Rigid rotor scan (YBL, CPCM ethanol)

| Twist | S1 (eV) | f | ΔS0 (kcal/mol) |
|---|---|---|---|
| 0° (optimized) | 1.861 | 1.406 | 0 |
| 30° | 1.856 | 1.173 | 2.16 |
| 60° | 1.753 | 0.461 | 5.88 |
| 90° | 1.661 | 0.025 | 6.50 |

f(90°)/f(0°) = 0.018. The S1 minimum along this coordinate is twisted and dark; at room temperature the small S0 barrier allows large-amplitude torsional excursions that quench emission in fluid solution. Restriction of this rotation (aggregation, viscosity) restores the bright planar emission — the RIM/AIE mechanism. Source: `…/job_ae5d21ec…/outputs/analysis/aggregate_report.json`.

### 4.6 Cofacial dimer (YBL)2, charge +2, CPCM ethanol

| State | E (eV) | f | hole (m1/m2) | particle (m1/m2) | character |
|---|---|---|---|---|---|
| 1 | 1.573 | 0.009 | 0.50/0.50 | 0.88/0.12 | dark inter-monomer CT |
| 2 | 1.612 | 0.025 | 0.50/0.50 | 0.15/0.85 | dark inter-monomer CT |
| 3 | 1.817 | 0.090 | 0.50/0.50 | 0.63/0.37 | mixed |
| 4 | 1.888 | 2.649 | 0.50/0.50 | 0.33/0.67 | bright exciton-like |

Frontier MOs: HOMO/HOMO−1 (322/323) delocalized 50/50; LUMO/LUMO+1 (324/325) monomer-localized (92.6/7.4 and 6.9/93.1) — the orbital precondition for inter-monomer CT. The bright state carries ≈2× the monomer oscillator strength and is blue-shifted +0.027 eV (H-aggregate-like), but it is *not* the lowest state: two dark CT states lie 0.28–0.32 eV below it. In this idealized geometry the dimer would be weakly emissive; hence the observed aggregation *enhancement* is attributed primarily to rotor restriction (§4.5), with the dimer result establishing that aggregate dark-CT quenching is a real competing channel whose weight depends on packing geometry.

---

## 5. Established findings vs interpretations vs open questions

**Established by the calculations (robust to functional and basis checks):**
- Shared >97% HOMO→LUMO ICT S1 with ~0.5 e donor→acceptor transfer in all three cations; ordering YOL > YBL-OH > YBL for S1 and T1.
- Benzo-fusion (quinolinium) lowers S1/T1 by ≈0.21 eV vs pyridinium and localizes the LUMO more on the acceptor.
- OH-vs-CH3 tail substitution is electronically silent at the vertical-excitation level (≤0.035 eV; Δq_tail ≈ −0.01 e).
- T1 > 0.98 eV for all three at both B3LYP and CAM-B3LYP → ¹O2 sensitization energetically allowed; S1 < T2.
- Azinyl–vinyl twist is low-barrier on S0 and darkens S1 by ~98% at 90°.
- Cofacial contact produces dark inter-monomer CT states below a bright exciton state.
- Continuum water–ethanol S1 shifts are ≤0.032 eV.

**Interpretations connecting to the supplied observations (mechanistic, model-based):**
- The AIE-type emission rise with ethanol fraction is chiefly restriction of the azinyl–vinyl rotor; aggregate dark CT states compete but do not dominate under the observed conditions.
- The shared light-dependent DCFH signal is consistent with the common allowed T1→O2 energy-transfer channel; the computed driving-force ordering (YOL > YBL-OH > YBL) is a *propensity* ranking only.

**Not established / open:**
- No ISC rates, spin–orbit couplings, triplet yields, ROS quantum yields or O2 pathways were computed (out of scope); the moderate ΔEST values do not by themselves predict efficient triplet formation.
- No relaxed S1 minima or emission energies: fluorescence maxima and quantum yields are not predicted; vertical S1 is used only as the long-wavelength scale.
- The dimer is one idealized geometry and the twist a rigid scan; relaxed excited-state torsional potentials, larger/other packings, and nonadiabatic dynamics remain open.
- Whether YBL-OH's OH changes aggregation or uptake (H-bonding) is a physical question these electronic calculations cannot answer.
- Br⁻ ion pairing/heavy-atom effects on ISC are unmodeled.

---

## 6. Assumptions and limitations

1. Vertical TDA-DFT at fixed S0 geometries; TDA and B3LYP known to underestimate absolute CT energies (CAM-B3LYP raises S1 ~0.6 eV and ΔEST ~0.35 eV) — orderings and the T1 > 0.98 eV margin are robust, absolute values carry a few-tenths-eV functional uncertainty.
2. CPCM continuum only; PBS ionic strength, explicit H-bonding, and mixed-solvent structure not represented; pure-solvent continua stand in for the mixture components.
3. Bromide omitted as spectator counterion.
4. Idealized dimer (single cofacial geometry) and rigid twist scan; no excited-state relaxation or ensemble averaging.
5. The 0.98 eV O2(a¹Δg) threshold is the experimental gas-phase gap; solvent shifts of O2 energetics are neglected.
6. 0 K vertical electronic energies; no thermal/entropic corrections; ΔS0 twist costs are rigid-scan upper estimates of the relaxed barrier.
7. YBL-OH def2-TZVP not computed (justified by tail spectator evidence; CAM-B3LYP check was run for YBL-OH).

**Execution honesty record.** Two early structure-program versions failed (RDKit `GetBestRMS` signature; map sequence length) and were replaced by a Kabsch implementation (v3 succeeded). One ORCA optimization batch was rejected pre-execution for missing `optimization_convergence`/`max_steps` and resubmitted correctly. Two fragment/model program versions failed (missing hydroxyl key; empty rotation set / too-close dimer contact) and were fixed in v3. The first spectrum parser read velocity-gauge oscillator strengths; v2 bounds the electric-dipole block and is the cited version. Three first-attempt def2-TZVP native jobs were cancelled by a host restart and re-run under new submission keys after confirming their cancelled state. All cited evidence comes from successfully terminated jobs ("ORCA TERMINATED NORMALLY" asserted in every parser).

---

## 7. Evidence map (workspace-relative)

- Identities/conformers: `outputs/execution_jobs/job_0f45a640bba041b1a46c07ded3517cd5/outputs/structures/dye_identity_and_conformers.json`
- S0 minima: `outputs/execution_jobs/job_9c6f29e0056543c2ba353034ad9ef89f/outputs/optimize_geometry/orca/3a9b63647b4d/job.xyz` (YBL-OH), `outputs/execution_jobs/job_2a64ff1ee33c4470991435391011eda0/outputs/optimize_geometry/orca/9da6a4eb0497/job.xyz` (YBL), `outputs/execution_jobs/job_36087b06a6434144ba9b099febaf6381/outputs/optimize_geometry/orca/e1a75e59589a/job.xyz` (YOL)
- Geometry/fragment/model report: `outputs/execution_jobs/job_d386fa52b09b47c7a36efbbf7cc1b0a7/outputs/analysis/v3/geometry_report.json` (+ fragments_*.json, structures/v3/*.xyz)
- Monomer states + spatial decomposition: `outputs/execution_jobs/job_9728425fca2546a0ba975e552eac5bb2/outputs/analysis/v2/excited_state_summary.json`, `headline_energies.csv`
- Aggregate models: `outputs/execution_jobs/job_ae5d21ec014c40138243b9280860f6ab/outputs/analysis/aggregate_report.json`
- Consolidated tables: `outputs/execution_jobs/job_1151c38bb8684d579433629a6a2ba6a9/outputs/analysis/final_table.csv`, `final_consolidated.json`; `outputs/execution_jobs/job_cdef632fe89f468f9693419bf6c04ad5/outputs/analysis/final_with_supplement.json`
- Raw ORCA outputs: `outputs/execution_jobs/<job_id>/stdout.log` for every native job (full ID list in `report/results.json` → reproducibility.artifact_index)
- Analysis programs and input decks: `code/build_structures.py`, `code/fragments_and_models.py`, `code/parse_excited_states.py`, `code/analyze_aggregates.py`, `code/final_consolidate.py`, `code/supplement_checks.py`, `code/tddft_decks/`, `code/orca_json_conf.json`

Machine-readable hypotheses, investigations, evidence quantities, conclusions and limitations: `report/results.json` (schema `research-submission/v1-20261014`).