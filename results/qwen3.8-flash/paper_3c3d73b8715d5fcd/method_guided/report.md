# case_04 - Rh-catalyzed cycloisomerization of an O-linked 1,7-allenene: P1/P2 network (computational reproduction)

## 1. Model and protocol
- Catalyst precursor [Rh(CO)2Cl]2 in 1,4-dioxane, 298.15 K, 1 M solute standard state, free CO 0.0085 M.
- All species are singlet, charge 0, even-electron (strict electronic-state policy).
- Geometries: xTB GFN2 screening -> ORCA 6.1.1 r2SCAN-3c Opt; minima validated by r2SCAN-3c Freq (0 imaginary modes for all 26 species); TSes by ORCA OptTS with Hessian restarts, validated by final-geometry Hessians (one reaction-relevant imaginary mode) and +/-0.45/0.75 amu^0.5 bohr displacement/relaxation connection tests (xTB and ORCA), endpoints identified by canonical Weisfeiler-Lehman heavy-atom graphs; IRC was not run and the scope of the displacement test is documented per section 5 of the route.
- Energies: G_i = E_high,gas + (E_low,SMD - E_low,gas) + Gcorr_low(T) + RT ln(C_i RT/p0), E_high = B3LYP-D3BJ/def2-TZVP gas single point, E_low = r2SCAN-3c; common reference 1/2 dimer + S; CO inventory differences carry explicit free CO at 0.0085 M (CO standard-state shift -2.825 kcal/mol vs 1 M; solute 1 M shift +1.894).

## 2. Connected P2 route (2-CO inventory)
S + 1/2 dimer -> t1/t5 pi-complexes (t5 -1.0) -> endo oxidative cyclometalation (C1-C7 bond; constrained-scan bound, +11.7 above I3 in the reverse direction; I3 - t5 = +3.9 G) -> rhodacycle I3 (+2.9) -> C-C reductive elimination through validated saddle TS_CC (1 imag -398.3 cm-1, local dG = 18.4 kcal/mol, overall 59.5 from the resting state) -> P2-pi complex I6 (-30.8) -> P2 + catalyst. S -> P2 reaction free energy -20.0. The cis-fused junction of P2 is present already in I6: junction H-C-C-H dihedral 3.9 (0.8) deg and same-face offsets 0.98/0.94 A - stereochemistry retained from the rhodacycle to free product (mirror image equally valid).

## 3. Connected P1 route (1-CO inventory after CO loss)
I3 -> I3_1co + CO is exergonic (-13.2 at 0.0085 M CO), so CO-lean conditions populate the 1-CO branch (I3_1co, -10.3). The kinetically demanding element is beta-H elimination: the validated saddle TS_bH (1 imag -254.0 cm-1; C7-O8/C7-H20/Rh1-H17 motion) sits +63.0 above I3_1co (local dG) and +52.7 in absolute network scale; constrained Rh-H scans rise monotonically (+12.4 -> +60.0) with no hydride minimum reached. Downstream, the H-reductive-elimination intermediate could not be validated (ORCA I4 reorganizes to an O-bound alkyl; TS_reH stayed a 4-imaginary saddle), so the P1 branch is quantified up to TS_bH; P1 itself is strongly exergonic (-24.7) and its complexes I5/I5_2co (-43.6/-54.4) are thermodynamic sinks.

## 4. Rate-determining and selectivity analysis
- Local barriers: OCM (scan bound, <= ~12 from I3 side / 46.6 from I3x side electronic), CC reductive elimination 18.4, beta-H elimination 63.0, O-attack 42.9 kcal/mol.
- Overall barriers (TS minus own-branch resting state, stated subtraction order): P2 59.5 (TS_CC - I3x); P1 63.0 (TS_bH - I3_1co); difference P1 - P2 = +3.5 kcal/mol.
- Common resting state I3x conversion: I3x -> I3_1co + CO costs +27.9, giving 90.9 vs 59.5, difference +31.4 kcal/mol; at 298.15 K even +3.5 corresponds to a ~3x10^2 preference for the P2 channel at equal inventory, and the CO-inventory term makes P1 accessible only when free CO drops far below 0.0085 M or an alternative hydride pathway operates.
- The kinetically demanding step of the whole network is the beta-H elimination on the 1-CO branch (TS_bH); for the dominant P2 branch it is C-C reductive elimination (TS_CC, overall 59.5).

## 5. Comparison with alternatives
Initial C-H oxidative addition (TS_OA): no first-order saddle after two OptTS restart rounds (3 imaginary modes); adduct I_OA +37.5 is above I3/I3x - disfavoured thermodynamically and unvalidated kinetically. Intramolecular nucleophilic attack (TS_Nuc, validated saddle): local 42.9 above I3, overall 84.0 from I3x; its plus-side endpoint is an off-cycle alkoxide graph (Rh-O6, C5-C9) - not a P1/P2 route. Metal-free ene (TS_ene): only +4.6 above S, but both displacement/relaxation endpoints return the starting allene graph at -426.3946/-426.3981 Eh, i.e. the thermal ene channel recycles S instead of giving P1, supporting a genuinely Rh-mediated cycloisomerization. Coordination/ligand exchange controls the branching: the 2-CO inventory funnels I3 to P2 via C-C reductive elimination, while CO dissociation to the 1-CO inventory is the precondition for the beta-H route to P1.

## 6. Validation summary
Minima: 26 species, 0 imaginary modes. TSes: six validated first-order saddles (TS_CC -398.3, TS_bH -254.0, TS_ene -122.7, TS_Nuc -168.8, TS_OCM_endo_r -273.7, TS_OCM_exo_r -179.0 cm-1) with mode compositions and displacement/relaxation connection tests reported; OCM saddles are documented as OFF-route (H-shift modes), their intended C-C coordinate bounded by 22 constrained relaxed scans (all terminal; some unconverged at MaxIter 150).

## 7. Conclusions
1. P2 forms by endo-OCM -> C-C reductive elimination on the 2-CO inventory; its overall barrier is 59.5 kcal/mol and cis-fusion is retained.
2. P1 requires CO loss (-13.2) and a kinetically demanding beta-H elimination (local 63.0); it is the network's rate-limiting element and its H-elimination successor steps remain unvalidated.
3. Branch overall barriers differ by +3.5 kcal/mol (P1 - P2, branch-internal) or +31.4 (common resting state); P2 is the kinetically preferred product, P1 is favoured only under CO-lean conditions, consistent with competition between the two connectivities.
4. C-H activation, nucleophilic attack and the metal-free ene path are excluded or disfavoured as routes to the observed products.

## 8. Limitations / unresolved
- The H-reductive-elimination step completing P1 (I4 -> I5) could not be validated: the r2SCAN-3c I4 minimum reorganized to an O-bound alkyl without Rh-H, and the OptTS attempt kept 4 imaginary modes. The P1 branch therefore stops at the validated beta-H-elimination saddle TS_bH.
- The converged OCM OptTS structures are first-order saddles but their imaginary modes describe H shifts / alkyl rearrangements; the true C-C-coupling OCM barrier is bounded only by constrained relaxed scans (endo <= 11.7 + reversal window from I3; exo <= 46.6 electronic).
- IRC paths were not run; connection evidence relies on the documented displacement/relaxation test (both directions, ORCA and xTB relaxation, graph identity), which cannot exclude shallow intermediate basins.
- Two connection optimizations (cc_p, nuc_m) terminated at the iteration limit (SCF converged, optimization unconverged); their graphs are treated as indicative only.
- Single-minimum free energies carry quasi-rigid-rotor entropy without solvent-reorganization correction beyond SMD; the 3.5 kcal/mol P1-P2 branch difference should be read as P2-favored with P1 competitive only under CO depletion, not as a quantitative selectivity ratio.
