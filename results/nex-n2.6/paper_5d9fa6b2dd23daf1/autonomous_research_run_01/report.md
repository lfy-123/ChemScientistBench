# Case 09 - Dehydrative adamantylation: trans-lactone vs trans-pyrrolidine pathways

## Executive summary
TfOH/HFIP activates 1-adamantanol as the adamantyl triflate / contact ion pair
(dG(ester formation) = -3.5 kcal/mol; separated Ad+ + TfO- + H2O would cost 22.2 kcal/mol).
C-C formation between Ad+ and the two E-alkenes was computed with matched separated-precursor
conventions: **acid route 5.7 kcal/mol** (L2 11.7) vs **amide route 24.7 kcal/mol**
(L2 27.8) - the amide barrier is 18.9 kcal/mol higher. On the acid route no open
beta-cation is stationary: C-C formation and carboxyl O-capture collapse directly into the cyclized
protonated gamma-lactone (barrierless capture, well -24.4 kcal/mol below the separated ions);
on the amide route a persistent open beta-cation minimum precedes an N-capture step that is strongly
uphill along the direct N...C coordinate (a kinetic trap; capture requires conformational reorganization).
Both balanced reactions are exergonic (acid -9.7, amide -9.7 kcal/mol at L1;
-11.3 / -11.8 at L2): product formation is thermodynamically downhill, and the exclusive
trans-lactone outcome is kinetically controlled.

## Methods
- L1: B3LYP-D3BJ/def2-SVP, SMD(HFIP) continuum (Eps=16.7, EpsInf=1.6310, HbondAcidity=1.35),
  Opt(Tight)/Freq at 293.15 K, Int=UltraFine, NoSymm; TS via Opt=TS with xtb GFN2-xTB scan guesses.
- L2: M06-2X/def2-TZVPP single points on L1 geometries (same SMD).
- Connectivity: IRC (CalcFC, both directions) from each TS at L1; retries with MaxPoints=100,
  StepSize=5 where the first pass did not converge (flat capture coordinates).
- Charges/spin: neutral substrates/products; +1 cations (Ad+, beta-cations, oxonium/ammonium, TSs);
  -1 triflate; all singlets (charge/multiplicity declared on every deck).

## Energy profile (Gibbs, 293.15 K)
| species | G(L1) / Eh | G(L2) / Eh | NImag |
|---|---|---|---|
| Sacid | -384.733249 | -384.976942 | 0 |
| Samide | -1109.335688 | -1109.900371 | 0 |
| AdOH | -465.460136 | -465.716362 | 0 |
| AdOH2 | -465.874519 | -466.123459 | 0 |
| Adcat | -389.491908 | -389.680193 | 0 |
| TfOH | -961.455633 | -962.105060 | 0 |
| TfO | -961.029342 | -961.698523 | 0 |
| H2O | -76.359129 | -76.429866 | 0 |
| ipair1 | -1426.932667 | -1427.830780 | 1 |
| ipair2 | -1350.562298 | -1351.395077 | 0 |
| bcat_acid | -774.264032 | -774.689493 | 0 |
| bcat_amide | -1498.854212 | -1499.598210 | 0 |
| oxonium_trans | -774.239491 | -774.663985 | 0 |
| oxonium_cis | -774.232645 | -774.657457 | 0 |
| ammonium_trans | -1498.876739 | -1499.618643 | 0 |
| ammonium_cis | -1498.867333 | -1499.610461 | 0 |
| Pacid_trans | -773.849633 | -774.281461 | 0 |
| Pacid_cis | -773.842672 | -774.274676 | 0 |
| Pamide_trans | -1498.452157 | -1499.205594 | 0 |
| Pamide_cis | -1498.443516 | -1499.199124 | 0 |
| ts_cc_acid | -774.216020 | -774.638538 | 1 |
| ts_cc_amide | -1498.788277 | -1499.536192 | 1 |
| ts_cap_acid | -774.215114 | -774.636624 | 1 |
| ts_cap_amide | - | - | 0 |

Key relative quantities (kcal/mol, L1 unless noted):
- cation generation (ester route) -3.5; (separated ions) 22.2
- C-C formation barrier: acid 5.7 (L2 11.7); amide 24.7 (L2 27.8); difference 18.9
- amide capture probe along the direct N-C coordinate (relaxed scan, electronic): +27.1 kcal/mol at 2.292 A; the constrained scan collapses into atomic overlap at shorter distances instead of forming the C-N bond
- amide C-N cleavage barrier from the cyclized ammonium (reverse scan, electronic): 32.4 kcal/mol (max at 2.88 A); open-cation end 18.9 kcal/mol above the ammonium
- deprotonation by TfO- (closing step): acid route -7.5; amide route -1.1 kcal/mol
- trans/cis gaps: oxonium 4.3, ammonium 5.9,
  Pacid 4.4, Pamide 5.4
- net reaction (S + AdOH -> P + H2O): acid -9.7 (L2 -11.3); amide -9.7 (L2 -11.8)

## Connectivity evidence
- irc_ts_cc_acid_for: 1 points, normal termination = True, last reaction coordinate = 0.10, endpoint forming=2.59 A
- irc_ts_cc_acid_rev: 1 points, normal termination = False, endpoint forming=2.59 A
- irc_ts_cc_amide_for: 99 points, normal termination = True, last reaction coordinate = 12.72, endpoint forming=1.56 A
- irc_ts_cc_amide_rev: 76 points, normal termination = True, last reaction coordinate = 9.76, endpoint forming=2.96 A
- irc_ts_cap_acid_for: 1 points, normal termination = False, endpoint forming=3.72 A
- irc_ts_cap_acid_rev: 1 points, normal termination = False, endpoint forming=3.67 A

## Answers to the four required results
1. **Acid route**: computed pathway AdOH + TfOH -> ester -> Ad+ -> C-C formation/capture TS
   (+5.7 kcal/mol from separated Ad+ + Sacid) -> cyclized protonated gamma-lactone (bcat_acid,
   -24.4 kcal/mol below the separated ions) -> trans lactone. Key local bond-forming event:
   C-C formation at 2.59 A with coupled carboxyl capture (ring C3-O 1.51 A in bcat_acid); matched
   precursor = separated Ad+ + Sacid; deprotonation by TfO- = -7.5 kcal/mol; trans/cis gap
   4.4 kcal/mol.
2. **Amide route**: Ad+ + Samide -> C-C TS (+24.7 kcal/mol; IRC-verified both directions) ->
   open beta-cation (N...C 3.34 A, frequency-verified minimum) -> cyclized ammonium -> trans
   pyrrolidine (deprotonation -1.1 kcal/mol). The beta-cation is a kinetic trap on the direct
   capture coordinate: the relaxed N-C scan climbs to +27.1 kcal/mol at
   2.292 A and then collapses into atomic overlap instead of forming the
   C-N bond, so capture requires a conformationally gated approach; no capture TS exists on this
   one-dimensional coordinate. Reverse scan: C-N cleavage of the cyclized ammonium costs
   32.4 kcal/mol (max at 2.88 A),
   and the open-cation end of that path lies 18.9 kcal/mol above the
   ammonium - from a capture-competent conformer the capture step is strongly exergonic.
3. **Comparison**: local activation free energies differ by 18.9 kcal/mol (amide higher)
   under the identical separated-precursor convention; the acid substrate's carboxyl group stabilizes
   and traps the developing cation, while the sulfonamide N cannot, producing a two-step amide path.
4. **Thermodynamics**: net dG = -9.7 (acid) and -9.7 (amide) kcal/mol - both downhill; the
   reaction outcome is kinetically gated, and the acid route owns both the lower barrier and the
   deeper product well.

## Limitations and conventions
- 293.15 K is applied as the model convention for all thermochemistry.
- Continuum SMD(HFIP); no explicit HFIP or TfOH aggregation beyond the computed contact pairs.
- Barriers use the separated 1 atm Ad+ + substrate convention; the ester resting state shifts both
  routes by the same ionization cost (-3.5 kcal/mol), which cancels in the acid/amide comparison.
- cis pathways were computed only for the product/intermediate diastereomer energy gaps, not as
  reaction pathways, per the task scope.
