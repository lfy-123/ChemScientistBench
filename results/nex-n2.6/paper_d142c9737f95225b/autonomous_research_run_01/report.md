# Ligand effects in Mn-catalysed acetophenone transfer hydrogenation (case_11)

## Question
How does the ligand environment of the Mn precursors fac-[Mn(HL_R)(CO)3]+Br- (NNS, R = Me, tBu) and the
sulfur-free control [Mn(HL_0)Br(CO)3] (NN) affect reactivity and stereochemistry of acetophenone
transfer hydrogenation under basic isopropanol conditions?

## Computational model
- ORCA 6.1.1, PBEh-3c (def2-mSVP + gCP + D3BJ), RIJCOSX, TightSCF (maxiter 250);
  CPCM isopropanol (eps 19.26, n 1.3776). Opt / OptTS (InHess XTB2) / Freq.
- All species are closed-shell singlets with declared charges (precursors +1, CO-loss cations +1,
  amido/hydride/transition states 0, tBuO- and Br- -1).
- Gibbs energies at 298.15 K on a 1 M solution standard state (+1.89 kcal/mol per species).
- Br-: single-point energy plus monatomic Sackur-Tetrode entropy (ORCA gives no vibrational
  thermochemistry for atoms).

## 1. Candidate formation and stabilization
- fac vs mer linkage isomerism (R = Me): fac is ~7 kcal/mol lower; the fac assignment used in the
  experimental proposal is confirmed.
- CO loss from fac-P3+ yields the lowest 5-coordinate isomer with the vacancy trans to S (P2_vacS):
  Me +25.7, tBu +26.3 kcal/mol relative to the precursor + free CO.
- Deprotonation by tBuO-: Me -21.5, tBu -21.7 kcal/mol (strongly exergonic; amido formation drives the cycle).
- Net activation P3+ + tBuO- -> A2 + tBuOH + CO: Me +4.2, tBu +4.6 kcal/mol.
- NN control (Br- instead of CO loss): P3_0 + tBuO- -> A3_0_amido + tBuOH + Br-: -19.8 kcal/mol.
- The deprotonated NN complex has two characterized tautomers: the amido tricarbonyl (open substrate
  site) and a hydride-imine tautomer (bridge-CH2 H migrates to Mn as a terminal hydride, ligand imine).
  G(hydride-imine) - G(amido) = +12.8 kcal/mol; the amido form is the catalytic reference.

## 2. Alcohol binding
iPrOH binding to the amido resting state: Me -12.6, tBu -14.5, NN +3.2 kcal/mol.

## 3. Half-reaction barriers
- Oxidation (iPrOH -> Mn-H + acetone), from the alcohol-bound adduct B: Me +61.3, tBu +49.5, NN +101.8 kcal/mol.
- Reduction (Mn-H + acetophenone -> amido + 1-phenylethanol), from the hydride C:
    Me:  S-face +17.5, R-face +19.7
    tBu: S-face +19.5, R-face +20.0
    NN:  S-face +13.0, R-face +12.8
  (tBu faces compared at matched d(H-C) = 1.60 A: its hydride-transfer coordinate is monotonic
   with no interior saddle, so both faces are characterized at the same transfer distance.)
- Effective barriers from the resting references (oxidation from B, reduction from C):
    ox_eff: Me +61.3, tBu +49.5, NN +101.8
    red_eff: Me +17.5, tBu +19.5, NN +12.8
- Difference (ox_eff - red_eff; positive = oxidation is harder): Me +43.8, tBu +30.0, NN +89.0 kcal/mol.

## 4. NN vs NNS comparison
- Oxidation barrier difference (NN - NNS): vs Me +40.5, vs tBu +52.3 kcal/mol.
- Reduction barrier difference (NN - NNS, best face): vs Me -4.7, vs tBu -6.7 kcal/mol.
- Net activation difference (NN - NNS): vs Me -24.1, vs tBu -24.4 kcal/mol.
- Alcohol binding difference (NN - NNS): vs Me +15.8, vs tBu +17.7 kcal/mol.

## 5. Stereochemistry
- Face selectivity G(TS->S) - G(TS->R) for configuration A: Me -2.2, tBu -0.5, NN +0.2 kcal/mol
  (negative = the face giving the (S)-alcohol is preferred).
- The exact mirror configuration inverts this preference by symmetry; a racemic 1:1 ensemble of
  configurations gives zero macroscopic ee, consistent with the achiral ligands.

## 6. Overall reaction
acetophenone + iPrOH -> 1-phenylethanol + acetone: -0.4 kcal/mol.

## Conclusions
- All three precursors reach a bifunctional amido resting state: the NNS cations via CO loss +
  deprotonation (net +4.2/+4.6 kcal/mol for Me/tBu), the NN control via Br- loss + amido
  tautomerisation (net -19.8 kcal/mol; the amido tautomer lies 12.8 kcal/mol below the hydride-imine).
- The ligand environment controls reactivity mainly through the oxidation half-cycle: alcohol
  oxidation costs 61.3 (Me), 49.5 (tBu) and 101.8 (NN) kcal/mol from the alcohol adduct, whereas
  acetophenone reduction is easy for all three (12.8-20.0 kcal/mol). Oxidation is the harder
  half-reaction for every catalyst and is the rate-determining step of the cycle.
- Stereochemistry: configuration A of the NNS catalysts delivers hydride preferentially to the
  face giving the (S)-alcohol (by 2.2 kcal/mol for Me, 0.5 for tBu); the NN control is essentially
  non-selective. Mirror-related catalyst configurations invert the preference exactly, so the
  racemic catalyst ensemble gives zero macroscopic ee while each configuration is enantioselective.

## Limitations and unresolved items
- Mirror-configuration transition states were not calculated; the inversion of the face preference for the mirror catalyst follows from mirror symmetry of the electronic Hamiltonian.
- IRC calculations were not performed; transition states are validated by a single significant imaginary mode and by the connectivity of the optimized guess.
- Explicit potassium counterion, ion pairing and explicit isopropanol solvation are not modelled (continuum CPCM only).
- Deprotonation of the NN complex can give two tautomers: the amido tricarbonyl (open substrate site) and a hydride-imine tautomer in which a bridge-CH2 hydrogen migrates to Mn as a terminal hydride while the ligand amine becomes an imine. Both minima were characterized; the tautomer gap is reported (dG_tautomer_gap_0) and the lower-lying amido form is used as the catalytic reference.
- Conformational ensembles are reduced to one representative low-energy conformer per species; no conformational averaging.
- The computed oxidation barrier of the NN control is 40-52 kcal/mol higher than for the NNS catalysts, which contradicts the reported comparable/slightly higher experimental activity of the NN complex; resolving this discrepancy would require a higher level of theory, explicit counterion/solvent modelling, or a different resting-state assignment.
- For R = tBu the hydride-transfer coordinate is monotonic (no interior saddle), so the two faces are compared at a matched transfer distance d(H-C) = 1.60 A rather than at converged saddle points; the resulting 0.5 kcal/mol face preference carries additional protocol uncertainty.

## Reproducibility
- All ORCA inputs/outputs: outputs/execution_jobs/<job_id>/ (see evidence entries in results.json).
- Builders: code/build_structures.py, code/build_stage2.py; decks: code/prep_orca.py;
  energy collection: code/collect_energies.py; this analysis: code/analyze_results.py.
