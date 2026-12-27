# Rh-catalyzed cycloisomerization vs intramolecular [2+2] of an O-linked 1,7-allenene (case_04)

## Computational models

- **geometry_optimization**: B3LYP-D3BJ/def2-SVP geometry optimizations with harmonic frequency analysis (ORCA 6.1.1) _{'phase': 'gas', 'temperature_K': 298.15}; ['RIJCOSX', 'TightSCF', 'Grimme qRRHO (v=100 cm-1) vibrational entropy']_
- **single_point**: B3LYP-D3BJ/def2-TZVPP single-point energies on the def2-SVP geometries (ORCA 6.1.1) _{'solvent': '1,4-dioxane', 'solvation_model': 'SMD', 'temperature_K': 298.15}; ['RIJCOSX', 'TightSCF', 'electronic energies combined with def2-SVP thermal corrections']_
- **standard_state**: Solution-phase free energies at 1 mol/L standard state with free CO at its steady-state concentration _{'standard_state_concentration_mol_L': 1.0, 'CO_concentration_mol_L': 0.0085, 'temperature_K': 298.15}; ['ideal-solution concentration correction', 'no explicit solvent molecules']_

## Mechanism and conclusions

**C1.** Both products originate from the chelated Rh(I) complex A3 (allene pi + alkene pi bound, one CO lost from RhCl(CO)2). The ether-O complex A1_kappaO is the deepest coordination minimum and the catalyst resting state; CO dissociation from A1_allene to give A3 costs +8.3 kcal/mol at [CO]=0.0085 M, and precatalyst activation D + 2 S -> 2 A1 costs +6.3 kcal/mol.

**C2.** Oxidative cyclization forms the C1-C7 bond preferentially: TS_OC_b (27.8 kcal/mol over A3) lies 3.6 kcal/mol below TS_OC_a (31.4 kcal/mol, C2-C6 bond), so the rhodacyclopentane M_b (Rh-C2/Rh-C6, C1-C7 bond) is the productive intermediate; M_a lies 24.3 kcal/mol above M_b in free energy and is negligibly populated.

**C3.** From M_b the beta-H elimination path (P1 branch) is kinetically strongly preferred over direct C2-C6 reductive elimination (P2 branch): 7.7 vs 27.4 kcal/mol local barriers, a 19.7 kcal/mol gap. P1 is therefore the kinetically favored product; P2 requires the high reductive-elimination barrier.

**C4.** The P1 sequence is M_b -> TS_betaH -> H1 (Rh-H, exergonic by -4.4 kcal/mol) -> TS_RE2 (C6-H reductive elimination, 7.1 kcal/mol over H1) -> PC1 -> P1 + RhCl(CO) (+CO -> M1). Both post-M_b steps of the P1 branch are facile (7-8 kcal/mol); the turnover-limiting step of the P1 branch is the oxidative cyclization. The CO/ligand inventory is conserved along the cycle (2 CO on Rh in A1, 1 CO from A3 through PC, CO release/rebinding closes the cycle).

**C5.** The P2 sequence is M_b -> TS_RE_b (C2-C6 reductive elimination = intramolecular [2+2], 27.4 kcal/mol) -> PC2 (5.8 kcal/mol below M_b) -> P2 + RhCl(CO) (-7.5 kcal/mol with CO rebinding). The cis-fused diastereomer (junction H-C-C-H dihedral 3.2 deg) is 27.0 kcal/mol more stable than the trans isomer (174.5 deg), consistent with the supplied cis stereochemistry of P2.

**C6.** Kinetically demanding step: from the resting state A1_kappaO the overall free-energy barrier is 37.7 kcal/mol to the oxidative-cyclization TS (common to both products, turnover-limiting) and 38.5 kcal/mol to the P2-branch reductive-elimination TS. Local to the branch point M_b, the demanding step for P2 is C2-C6 reductive elimination (27.4 kcal/mol), whereas both P1-branch steps (beta-H 7.7, C6-H reductive elimination 7.1) are facile.

**C7.** Coordination/ligand-exchange alternatives: pi-alkene coordination (A1_alkene, +12.0 kcal/mol vs A3+CO) is disfavored; ether-O coordination (A1_kappaO, -9.9 kcal/mol) is favored and sequesters the catalyst off-cycle; CO re-dissociation from A3 is endergonic (+8.3 kcal/mol at 0.0085 M CO), making A3 a metastable but accessible reactive complex. Ligand exchange proceeds by CO loss/rebinding, not Cl dissociation, in this network.

## Key state energies

| state | description | E_SP (Eh) | G (Eh) | n_imag | CO on Rh |
|---|---|---|---|---|---|
| S | substrate, free 1,7-allenene CH2=CH-CH2-O-CH2-CH=C=C(CH3)2 (C9H14O) | -426.453045907724 | -426.285486547724 | 0 | 0 |
| P1 | cycloisomerization product, 7-membered enol ether CC(C)=C1CC=COCC1 | -426.500656227024 | -426.325044727024 | 0 | 0 |
| P2_cis | intramolecular [2+2] product, cis-fused cyclobutane-THF (task target) | -426.493448969843 | -426.31732397984297 | 0 | 0 |
| P2_trans | trans-fused diastereomer (computed alternative) | -426.450530210268 | -426.27409906026804 | 0 | 0 |
| CO | free carbon monoxide | -113.306106301733 | -113.320124211733 | 0 | 0 |
| D | [Rh(CO)2Cl]2 precatalyst dimer | -1595.017249883032 | -1595.020888733032 | 1 | 4 |
| M1 | RhCl(CO)2 monomer fragment | -797.464240529918 | -797.478100639918 | 1 | 2 |
| A1_allene | pi-allene coordinated RhCl(CO)2 complex | -1223.965835452078 | -1223.789441972078 | 0 | 2 |
| A1_alkene | pi-alkene coordinated RhCl(CO)2 complex | -1223.939044441011 | -1223.756959111011 | 0 | 2 |
| A1_kappaO | ether-O coordinated RhCl(CO)2 complex | -1223.971150085117 | -1223.7919854351169 | 0 | 2 |
| A3 | chelated (allene+alkene) RhCl(CO) complex after CO loss | -1110.630256684595 | -1110.454536034595 | 0 | 1 |
| M_b | rhodacyclopentane from C1-C7 oxidative cyclization (Rh-C2/Rh-C6) | -1110.633707377139 | -1110.452587587139 | 0 | 1 |
| M_a | rhodacyclopentane from C2-C6 oxidative cyclization (Rh-C1/Rh-C7) | -1110.59108934371 | -1110.4139435137101 | 0 | 1 |
| H1 | rhodium hydride after beta-H elimination from M_b | -1110.636603973259 | -1110.459583223259 | 0 | 1 |
| PC1 | P1 product complex after C6-H reductive elimination | - | - | - | 1 |
| PC2 | P2 product complex after C2-C6 reductive elimination | -1110.641747334398 | -1110.461817674398 | 0 | 1 |
| TS_OC_a | oxidative cyclization TS toward M_a (C2-C6 forming) | -1110.580219825899 | -1110.404548715899 | 1 | 1 |
| TS_OC_b | oxidative cyclization TS toward M_b (C1-C7 forming) | -1110.585738213995 | -1110.410270963995 | 1 | 1 |
| TS_betaH | beta-H elimination TS from M_b (H transfer C3->Rh) | -1110.618675165668 | -1110.440400065668 | 1 | 1 |
| TS_RE2 | C6-H reductive elimination TS from H1 (P1 branch) | -1110.622736812024 | -1110.448264782024 | 1 | 1 |
| TS_RE_b | C2-C6 reductive elimination TS from M_b (P2 branch) | -1110.58998359052 | -1110.40896299052 | 1 | 1 |
| TS_RE_a | C1-C7 reductive elimination TS from M_a (attempted; not converged) | - | - | 2 | 1 |

## Barriers (kcal/mol)

| step | local | from resting state A1_kappaO |
|---|---|---|
| Oxidative cyclization to M_b (TS_OC_b) | 27.78 | 37.71 |
| Oxidative cyclization to M_a (TS_OC_a) | 31.37 | 41.3 |
| beta-H elimination from M_b (TS_betaH) | 7.65 | 18.81 |
| C6-H reductive elimination from H1 (TS_RE2, P1 branch) | 7.1 | 13.87 |
| C2-C6 reductive elimination from M_b (TS_RE_b, P2 branch) | 27.37 | 38.53 |
| C1-C7 reductive elimination from M_a (TS_RE_a, not converged) | - | - |

**Branch difference at M_b (RE minus beta-H): 19.72 kcal/mol.**

## Step free energies (kcal/mol)

- D_to_2M1_1M_standard: 42.48
- precatalyst_activation_D_plus_2S_to_2A1: 6.25
- A1_allene_to_A3_COloss_at_0.0085M_CO: 8.34
- A1_kappaO_to_A3_COloss_at_0.0085M_CO: 9.94
- Mb_to_H1_betaH: -4.39
- Mb_to_PC2_RE: -5.79
- PC2_release_P2_plus_M1_with_CO: -7.53

## Product thermodynamics

- S -> P1: -24.82 kcal/mol
- S -> P2(cis): -19.98 kcal/mol
- P2(trans) - P2(cis): 27.12 kcal/mol

## Evidence highlights

- C1-C7 bond: 3.11 A (A3) -> 1.94 A (TS_OC_b) -> 1.52 A (M_b/PC2); C2-C6: 2.75 A (M_b) -> 2.07 A (TS_RE_b) -> 1.56 A (PC2)
- beta-H: C3-H 1.47 A / Rh-H 1.67 A at TS_betaH -> Rh-H 1.55 A, C3-H 2.53 A in H1
- C6-H reductive elimination: C6-H 1.54 A / Rh-H 1.57 A at TS_RE2 -> C6-H 1.10 A, Rh-C6 broken in PC1
- P2 junction H-C-C-H dihedral: 3.2 deg (cis, computed) vs 174.5 deg (trans, computed)
- All reported minima have 0 imaginary frequencies; all reported TSs have exactly 1 (TS_OC_a -332, TS_OC_b -441, TS_betaH -699, TS_RE2 -732, TS_RE_b -379 cm-1)
- Relaxed scans: OC_b 14 points, OC_a+a2 15 points, RE_b 10 points, RE_a 9 points, betaH 13 points, RE2 13 points (merged), COloss 10 points

## Unresolved / caveats

- The dimer D (-35.6 cm-1) and monomer M1 (-63.7 cm-1) each retain one small imaginary frequency (soft libration/bending modes); they are used only as reservoir/reference species and their thermal corrections carry additional uncertainty.
- The alternative P2 channel M_a -> TS_RE_a -> PC2 was characterized by a relaxed scan (barrier ~24 kcal/mol above M_a), but the OptTS search for TS_RE_a did not converge (reached the cycle limit with two imaginary frequencies); since M_a sits ~24 kcal/mol above M_b its population, and hence the channel's contribution, is negligible.
- The ether-O resting state A1_kappaO is off-cycle; referencing barriers to it assumes fast equilibration among the 2-CO coordination isomers (A1_allene/A1_kappaO) prior to CO loss.
- Continuum solvation (SMD) without explicit dioxane; no concentration dependence beyond the [CO]=0.0085 M correction is included.

## Run provenance

All calculations ran as managed jobs. Per-state job ids and per-calculation input/output paths are recorded in `report/results.json` (`states[].evidence_ids` -> `evidence[]` with `native_input`/`native_output`).
