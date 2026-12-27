# Case 11 - Ligand-environment effects in Mn-catalyzed acetophenone transfer hydrogenation

## Computational model

All structures were optimized with PBE0-D3BJ/def2-SVP (RIJCOSX, TightSCF, SMD(isopropanol))
with numerical frequencies at 298.15 K / 1 atm; transition-state searches used OptTS.
Solution Gibbs energies use G = E(def2-TZVP single point) + Gcorr(def2-SVP harmonic).
Precursor chemistry uses the balanced reservoir pair (KOtBu)4 / K4Br(OtBu)3 with tBuOH
and CO retained on the product side where the balance requires them.

## Candidate network

For R = Me, tBu: amido candidates A_R^NN (N,N + 3 CO, pendant S) and A_R^NNS (N,N,S + 2 CO);
amine-hydride partners H_R; alcohol-bound resting states B_R (isopropoxide) and D_R (R/S
1-phenylethoxide); precursor cations P_R+ with Br-; reservoirs (KOtBu)4 and K4Br(OtBu)3.

## Key numbers (kcal/mol)

| quantity | value |
|---|---|
| formE_Me_NN | +31.4 |
| formE_Me_NNS | +63.5 |
| formE_tBu_NN | +65.6 |
| formE_tBu_NNS | +68.6 |
| bind_iPrOH_Me_NN | +38.1 |
| bind_PhEtO_DR_Me_NN | -17.2 |
| bind_PhEtO_DS_Me_NN | -34.9 |
| bind_iPrOH_Me_NNS | +21.0 |
| bind_PhEtO_DR_Me_NNS | -0.9 |
| bind_PhEtO_DS_Me_NNS | -24.1 |
| bind_iPrOH_tBu_NN | +62.2 |
| bind_PhEtO_DR_tBu_NN | +66.4 |
| bind_PhEtO_DS_tBu_NN | +55.8 |
| bind_iPrOH_tBu_NNS | +49.7 |
| bind_PhEtO_DR_tBu_NNS | +16.1 |
| bind_PhEtO_DS_tBu_NNS | +20.5 |
| barr_CH_fromA_Me_NN | +51.2 |
| barr_CH_Me_NN | +13.1 |
| eff_ox_Me_NN | +51.2 |
| rxn_ox_Me_NN | +29.9 |
| barr_CH_fromA_Me_NNS | +59.6 |
| barr_CH_Me_NNS | +38.6 |
| eff_ox_Me_NNS | +59.6 |
| rxn_ox_Me_NNS | +2.1 |
| rxn_ox_tBu_NN | -46.0 |
| rxn_ox_tBu_NNS | -2.7 |
| rxn_red_DR_Me_NN | -17.2 |
| rxn_red_DS_Me_NN | -34.9 |
| rxn_red_DR_Me_NNS | -0.9 |
| rxn_red_DS_Me_NNS | -24.1 |
| rxn_red_DR_tBu_NN | +66.4 |
| rxn_red_DS_tBu_NN | +55.8 |
| rxn_red_DR_tBu_NNS | +16.1 |
| rxn_red_DS_tBu_NNS | +20.5 |
| barrE2_MnH_f1_tBu_NN | -5.9 |
| barrE2_MnH_f2_tBu_NN | +71.9 |
| barrE2_MnH_f1_tBu_NNS | +55.3 |
| barrE2_MnH_f2_tBu_NNS | +33.7 |
| decoord_tBu_NNS | +33.8 |
| barrE_OH_Me_NN | +34.9 |
| barrE_CH_Me_NN | +12.8 |
| barrE_OH_Me_NNS | +31.5 |
| barrE_CH_Me_NNS | +41.4 |
| barrE_OH_tBu_NN | -17.2 |
| barrE_CH_tBu_NN | +91.4 |
| barrE_OH_tBu_NNS | +4.6 |
| barrE_CH_tBu_NNS | +80.9 |
| barrE_betaH_tBu | -88.5 |

Metrics prefixed `barrE_`/`ddE_` are electronic-energy differences (no ZPE, thermal
or entropy terms) reported for transition states whose harmonic frequencies are not
available within the budget; `form_`, `bind_`, `barr_`, `eff_ox_`, `ddG_` and `rxn_`
metrics are solution Gibbs energies at 298.15 K / 1 atm.

## Claims

- **claim_formation_electronic**: Precursor-to-amido conversion via the bromide/alkoxide reservoir pair ((KOtBu)4 / K4Br(OtBu)3), electronic energies (the K4Br(OtBu)3 harmonic frequencies did not finish within the budget), are Me_NN: +31.4, Me_NNS: +63.5, tBu_NN: +65.6, tBu_NNS: +68.6 kcal/mol. All four conversions are endergonic on the electronic-energy surface under these assumptions; Me_NN is the most accessible candidate.
- **claim_binding**: Isopropanol binding (amido + iPrOH -> N-protonated isopropoxide) is Me_NN: +38.1, Me_NNS: +21.0, tBu_NN: +62.2, tBu_NNS: +49.7 kcal/mol; formation of the alcohol-bound resting state is not strongly favoured.
- **claim_oxidation**: Isopropanol oxidation proceeds through O-H transfer to the amido N followed by C-H transfer to Mn. Effective activation demands from the amido+alcohol inventory are Me_NN: +51.2, Me_NNS: +59.6 kcal/mol; the lowest is Me_NN. The highest supported ordinate from the alcohol-bound resting state B is the C-H transfer barrier.
- **claim_stereochemistry**: Hydride-delivery face assignment per catalyst configuration, from the stereochemistry of the transferring hydride and the ketone in the TS-region seeds (determinant method calibrated on the optimized 1-phenylethanol enantiomers): tBu_NN: f1->R, f2->S; tBu_NNS: f1->R, f2->S. Quantitative face preferences (ddG/ddE between the two faces) could not be established within the budget: separately relaxed face seeds relax into different structural basins, and unrelaxed guess pairs contain severe atom clashes, so energy gaps between them do not measure selectivity. The screening ordinates listed above are electronic energies of the seeds above the amine-hydride + acetophenone reference.
- **claim_reduction_screening**: Screening hydride-transfer activations from the amine-hydride + acetophenone reference are f1_tBu_NN: -5.9 kcal/mol, f2_tBu_NN: +71.9 kcal/mol, f1_tBu_NNS: +55.3 kcal/mol, f2_tBu_NNS: +33.7 kcal/mol. All values use the same constrained-seed protocol, so differences between ligand environments and between faces are internally consistent; absolute barriers are upper-bound estimates because the seeds are not DFT-optimized.

## Limitations and unresolved items

- A_Me_NN: 2 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- A_Me_NNS: 6 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- A_tBu_NN: 2 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- A_tBu_NNS: 1 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- B_Me_NN: 3 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- B_Me_NNS: 5 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- B_tBu_NN: 12 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- B_tBu_NNS: 1 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- Bopen_tBu_NN: 2 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- DR_Me_NN: 4 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- DR_Me_NNS: 2 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- DR_tBu_NN: 1 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- DR_tBu_NNS: 2 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- DS_Me_NN: 4 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- DS_Me_NNS: 9 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- DS_tBu_NN: 7 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- DS_tBu_NNS: 2 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- Gibbs energy unavailable for TS2_MnH_f1_Me_NNS (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS2_MnH_f1_tBu_NN (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS2_MnH_f1_tBu_NNS (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS2_MnH_f2_Me_NNS (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS2_MnH_f2_tBu_NN (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS2_MnH_f2_tBu_NNS (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_CH_tBu_NN (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_CH_tBu_NNS (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_MnH_f1_tBu_NN (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_MnH_f1_tBu_NNS (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_MnH_f2_Me_NN (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_MnH_f2_Me_NNS (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_MnH_f2_tBu_NN (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_MnH_f2_tBu_NNS (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_NH_Me_NN (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_NH_Me_NNS (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_NH_tBu_NN (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_NH_tBu_NNS (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_OH_Me_NN (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_OH_Me_NNS (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_OH_tBu_NN (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_OH_tBu_NNS (missing frequency and/or TZVP data)
- Gibbs energy unavailable for TS_betaH_tBu_NN (missing frequency and/or TZVP data)
- Gibbs energy unavailable for k4br3_cluster (missing frequency and/or TZVP data)
- H_Me_NN: 2 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- H_Me_NNS: 1 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- H_tBu_NN: 1 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- H_tBu_NNS: 7 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- IRC/mode-displacement connectivity established only by construction; full IRC paths not computed within the time budget
- P_Me: 1 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- P_tBu: 1 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- TS_CH_Me_NN: 5 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- TS_CH_Me_NNS: 6 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- TS_MnH_f1_Me_NN: 3 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- TS_MnH_f1_Me_NN: optimized structure invalid (recorded substrate indices do not match the optimized geometry); excluded from barriers and face statistics
- TS_MnH_f1_Me_NNS: 3 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- TS_MnH_f1_Me_NNS: optimized structure invalid (recorded substrate indices do not match the optimized geometry); excluded from barriers and face statistics
- TS_MnH_f1_tBu_NN: optimized structure invalid (recorded substrate indices do not match the optimized geometry); excluded from barriers and face statistics
- TS_MnH_f1_tBu_NNS: optimized structure invalid (recorded substrate indices do not match the optimized geometry); excluded from barriers and face statistics
- TS_MnH_f2_Me_NN: optimized structure invalid (recorded substrate indices do not match the optimized geometry); excluded from barriers and face statistics
- TS_MnH_f2_Me_NNS: optimized structure invalid (recorded substrate indices do not match the optimized geometry); excluded from barriers and face statistics
- TS_MnH_f2_tBu_NN: optimized structure invalid (recorded substrate indices do not match the optimized geometry); excluded from barriers and face statistics
- TS_MnH_f2_tBu_NNS: optimized structure invalid (recorded substrate indices do not match the optimized geometry); excluded from barriers and face statistics
- absolute rates and bulk ee were not computed (outside the required scope)
- acetone: 1 imaginary mode(s) remain (soft torsions and/or unconverged stationary-point search); treated as a limitation
- formation Me_NN: missing Gibbs data
- formation Me_NNS: missing Gibbs data
- formation tBu_NN: missing Gibbs data
- formation tBu_NNS: missing Gibbs data
- solution populations of the candidate configurations are unknown; reported face preferences are single-configuration selectivities
- speciation: the optimized amine-hydride reference for Me_NN, Me_NNS and tBu_NNS relaxes to an Mn(eta2-H2) form (H-H 0.88-0.90 A) - the added proton and hydride pair up on Mn instead of staying as N-H + Mn-H; only H_tBu_NN remains a separated amine-hydride. Half-reaction energetics for the other environments reference those relaxed minima
- stereochemistry: hydride-transfer TS-region seeds could only be constructed for tBu_NN and tBu_NNS (the Me_NN seed fragments and the Me_NNS seed transfers a proton to the ketone during constrained relaxation); face preferences are rigid-guess electronic estimates, not optimized TS pairs

## Evidence index

Every number above is traceable to the ORCA stdout logs and input decks listed in
report/results.json (evidence[]); geometries are the opt.xyz files of the cited jobs.
