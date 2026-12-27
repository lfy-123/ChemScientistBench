# case_13 — Local N–C vs O–C bond-formation competition, quinoxalin-2(1H)-one + methyl 2-diazo-2-phenylacetate

**Question.** Under blue-LED (467 nm) photocatalyst-free conditions in CH2Cl2 at rt, which candidate connectivity — **P_N** (aryl-ester carbon bonded to quinoxalinone N1) or **P_O** (that carbon bonded to the carbonyl oxygen) — is favored by the *local* N–C vs O–C bond-formation competition?

**Answer.** The local competition favors **N–C bond formation → P_N connectivity**. On a common neutral triplet 1,2-radical-pair precursor (qxo-R• + •CH(Ph)CO2Me, N1–H transferred to the diazo carbon), the computed Gibbs barriers are

| quantity | value | definition |
|---|---|---|
| ΔG‡_N (entrance ref.) | **7.44 kcal/mol** | G(TS_N) − G(N-entrance complex) |
| ΔG‡_O (entrance ref.) | **9.29 kcal/mol** | G(TS_O) − G(O-entrance complex) |
| **ΔΔG‡ = ΔG‡_O − ΔG‡_N** | **+1.85 kcal/mol** | declared subtraction order; N favored (both entrance- and precursor-referenced) |
| ΔΔG‡ (B97-3c sensitivity) | **+9.4 kcal/mol** | sign robust, magnitude method-dependent |
| G(P_N) − G(P_O) | **−7.48 kcal/mol** | favored N-product also locally more stable |

Positive ΔΔG‡ means the O–C saddle is *higher*; the N-channel transition state lies lower by 1.85 kcal/mol at the consistent GFN2-xTB/GBSA(ch2cl2) level (≈23:1 site preference at 298.15 K from the splitting alone). The closed-shell P_N product is a verified minimum 7.5 kcal/mol below P_O. **Scope:** this establishes only the local bond-formation preference conditional on the triplet radical-pair model; it does not establish the photochemical generation of the active species, the spin-conversion rate, whole-reaction selectivity, or yield.

---

## 1. Models proposed and tested

1. **Primary (adopted): neutral triplet 1,2-radical pair** (C17H14N2O3, q=0, uhf=2) — quinoxalinon-2-yl N-centered radical (C8H5N2O, doublet) + diazo-derived α-ester carbon radical •CH(Ph)CO2Me (C9H9O2, doublet), after formal N2 extrusion from B and transfer of the N1–H to the diazo carbon. The transferred H (index H30) stays on C20 in *every* entrance, TS and product geometry (checked by connectivity analysis). Upstream formation of this species is an explicit model assumption, per the route.
2. **Rejected alternatives:** closed-shell singlet A + :C(Ph)CO2Me carbene coupling and singlet radical recombination. Relaxed singlet scans lie +65–79 kcal/mol above separated reactants and the UHF singlet of the pair collapses to the open-shell/diradical solution → not viable local routes at rt. (Screening batches, EV_screen.)

## 2. Action sequence actually executed (this run)

1. **Model construction** (managed RDKit program, job_53bcc9b11b2f4f5a8a6e05b0f29c64ff): closed-shell species from supplied mapped SMILES; radicals by explicit H-removal + radical-electron setting; atom maps 0–15 (host) / 16–35 (guest) recorded in `outputs/models/manifest.json`.
2. **Conformer/orientation screening** of the triplet pair for both channels without preassigning preference (GFN2-xTB/GBSA ch2cl2 batches batch_cd915f37…, batch_e43b13a4…, batch_628024634…): TP_N1–8, TP_O1–8, wide/asymptote references; clean encounter complexes rejection-sampled (all heavy–heavy interfragment contacts ≥2.45–2.7 Å) → `outputs/models_clean/ENC_*`, `outputs/models_pi2/EN2_*`.
3. **Relaxed 1-D bond scans** (pysisyphus, xtb/GFN2-xTB + GBSA(ch2cl2)): N-channel job_56b5675c…, lateral O-channel job_8e12900f…, π-facet N job_028f0c00…, asymptote job_7365291d… A head-on O scan produced C20–ring-C artifacts (spurious −27 kcal wells, diagnosed in job_3dc755fa…) and was **discarded**; the O channel was rebuilt with a lateral approach (C2–O1–C20 ≈ 110–115°) where only C20–O0 forms. Gas-phase wall comparison: N ≤ +4.2 vs O +6.6 kcal/mol — same ordering, measured not assumed.
4. **TS location** (rsprfo, calculated Hessians): N job_eced0b72… (converged, d(C20–N10)=1.957 Å); O job_00177246… (oscillating locator, accepted at max force 0.0014 Ha/bohr, d(C20–O0)=1.819 Å; independently validated by Hessian in step 6).
5. **Precursor reference**: separated pair constrained at N1···C20 = 6.50 Å (ENT geometry family from the same scans).
6. **Vibrational validation + thermochemistry** (native `xtb --gfn 2 --gbsa ch2cl2 --ohess tight`, E, ZPE and G from one calculation on one refined geometry): 9 jobs (TSN job_042807e7…, TSON job_3e549b1a…, ENTN job_c3d84799…, ENTO job_66f2acbe…, ASYM job_c84e6a97…, QXOR job_5db03774…, CARR job_2f7eba19…, PN job_7053f1ac…, PO job_5759e4a1…). All minima: 0 imaginary. Both TSs: **exactly one significant imaginary mode** and the mode displacement is the intended bond stretch (TS_N: −338.78 cm⁻¹, C20 0.194 Å / N10 0.149 Å; TS_O: −434.99 cm⁻¹, C20 0.197 Å / O0 0.156 Å; WBO at the forming bond 0.378 / 0.456).
7. **DFT sensitivity** (ORCA 6.1.1 B97-3c, CPCM dichloromethane, unrestricted): 7 single points on the *same refined geometries* (ASYM job_da16ee18…, ENTN job_2478abcc…, ENTO job_49613a6b…, TSN job_948e8b83…, TSON job_59892dc9…, PN job_e3497deb…, PO job_384059c1…); ⟨S²⟩ = 2.008–2.014 confirms clean triplet solutions; singlet products converge normally. Radical reference optimizations (qxo-R• −492.313620 Eh, carb-R• −498.578009 Eh; job_d8d1c08d…, job_02365084…).
8. **Thermochemical assembly** (managed analysis program job_eb9dc068…, `outputs/thermo_assembly.json`).

## 3. Thermochemical definition (one definition, no double ZPE)

For every state: **G = E_refined + G_corr**, with E_refined (TOTAL ENERGY) and G (TOTAL FREE ENERGY) taken from the *same* GFN2-xTB/GBSA(ch2cl2) `--ohess tight` calculation on the *same* refined geometry (G_corr = G − E, includes ZPE/thermal/entropy, quasi-RRHO, 298.15 K). Conversion 1 Eₕ = 627.509541 kcal/mol. Declared subtraction order: ΔΔG‡ = ΔG‡_O − ΔG‡_N, both referenced to the identical precursor state ASYM (the common precursor cancels; the difference is reference-invariant).

Refined GFN2/GBSA energies (Eₕ):

| state | E | G |
|---|---|---|
| ASYM (precursor, 3) | −61.531139 | −61.307995 |
| ENTN (3) | −61.540711 | −61.324270 |
| ENTO (3) | −61.540705 | −61.324282 |
| TS_N (3) | −61.529812 | −61.312423 |
| TS_O (3) | −61.526237 | −61.309474 |
| P_N (1) | −61.633931 | −61.411279 |
| P_O (1) | −61.621301 | −61.399353 |
| qxo-R• (2) | −29.566771 | −29.488823 |
| •CH(Ph)CO2Me (2) | −31.957125 | −31.840873 |

Arithmetic (kcal/mol):
- ΔG‡_N = (−61.312423 + 61.307995)·627.5095 = **−2.779** (precursor ref.); ΔG‡_O = (−61.309474 + 61.307995)·627.5095 = **−0.929**; **ΔΔG‡ = (−61.309474 − (−61.312423))·627.5095 = 0.002948·627.51 = +1.850**
- Entrance-referenced: ΔG‡_N = (−61.312423 + 61.324270)·627.51 = **7.435**; ΔG‡_O = (−61.309474 + 61.324282)·627.51 = **9.292**; ΔΔG‡ = **1.858** (ENTN/ENTO degenerate to 0.008 kcal/mol)
- Electronic only: ΔΔE‡ = (−61.526237 − (−61.529812))·627.51 = **+2.243**
- Products: ΔG(P_N − P_O) = (−61.411279 + 61.399353)·627.51 = **−7.483**; ΔG_rxn(N) = **−64.812**, ΔG_rxn(O) = **−57.328**
- B97-3c mixture (E_SP + GFN2 G_corr, geometry pairing explicit): ΔG‡_N = **7.844**, ΔG‡_O = **17.237**, **ΔΔG‡ = +9.393**; ΔG(P_N−P_O) = **−8.905**
- Pair binding: E(qxo-R•) + E(carb-R•) − E(ASYM) = (−29.566771 − 31.957125 + 61.531139)·627.51 = **+4.545 kcal/mol** (weakly bound constrained complex)

## 4. Chemical interpretation (from this run's evidence)

- At the N-channel TS the forming C20–N10 distance (1.96 Å) is longer than C20–O0 at the O TS (1.82 Å), yet the N saddle is lower — the aminyl N radical center of the quinoxalinon-2-yl radical carries the spin into the in-plane σ approach with less steric penalty: the guest reaches N1 along the bisector of C4–N1–C9a with the phenyl edge-on to the pyrazinone face, whereas the O-side lateral approach must pack the ester/phenyl against the benzene facet (entrance complex 3.4 Å RMSD apart from ENTN, both minima but different packing).
- The product term reinforces the kinetic preference: P_N (tertiary aminal-type N–C bond retained in the lactam, amide resonance preserved on the N-connected ring system per the verified graph) is 7.5–8.9 kcal/mol below P_O, in which the C–O bond converts the lactam carbonyl into an enol-imidate-type ether.

## 5. What the local comparison does and does not establish

**Establishes (computed):** on the declared triplet radical-pair precursor, the N–C first-order saddle lies 1.85 kcal/mol (consistent xTB level; ≥ +1.9 across electronic-energy and DFT-sensitivity variants) below the O–C saddle; both TSs validated (1 meaningful imaginary mode each, intended bond motion, clean endpoints); P_N is a validated closed-shell minimum matching the supplied P_N graph and is the more stable connectivity.

**Does not establish:** the 467 nm photochemistry generating the pair; the triplet→singlet spin-conversion rate; diffusion/cage and reversible-N2 steps; hence not the experimental product ratio or yield. The magnitude of ΔΔG‡ is method-dependent (1.9→9.4 kcal/mol) — only the sign is claimed robust.

## 6. Output paths

- Refined geometries: `outputs/states_freq/{ASYM,ENTN,ENTO,TSN,TSON,QXOR,CARR,PN,PO}_opt.xyz`, Hessian displacements `TSN_hess.xyz`, `TSON_hess.xyz`, spectra `*_vibspectrum.dat`
- Staged inputs: `code/xtb_freq/`, ORCA decks `code/orca/spb97/`, scripts `code/build_models.py`, `code/assemble_thermo.py`
- Assembly: `outputs/thermo_assembly.json` (job job_eb9dc068…/outputs/thermo/), maps `outputs/models/manifest.json`
- Native job logs: `outputs/execution_jobs/<job_id>/stdout.log` (ids above)
- Failed/rejected attempts retained: C–C artifact O scans (job_3dc755fa…), singlet coupling scans (+65–79 kcal, job_e4df3350…, job_319d64be…, job_91333d3b…), failed ORCA argv invocation (job_9e90956b… et al.), abandoned r2SCAN TightOpt (cancelled, >1 h), failed locator runs (job_6357800e…, job_ed260c6f…, job_47a0f360…)
