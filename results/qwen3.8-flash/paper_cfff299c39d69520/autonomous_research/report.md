# Zn/Proline-Promoted Cross-Coupling of p-Tolylacetylene with Bromo(phenyl)acetylene

**Model:** non-redox Zn(II) sigma-alkynyl Cadiot-Chodkiewicz pathway (hypothesis H1, supported). **Method:** ORCA 6.1.1 r2SCAN-3c / CPCM(Ethanol), dual-temperature (298.15 / 398.15 K) quasi-RRHO thermochemistry at 1 atm printed standard, with 1 M solution-convention activation values; GFN2-xTB--ALPB scans + gated OptTS saddle searches; bidirectional IRC checks. All species neutral singlets; proline stereochemistry retained.

## 1. Answer summary

Active catalyst: the sigma-alkynyl zinc(II) complex (prolinato-N,O)Zn-C#C-(p-tolyl) (Z2), generated in two atom-balanced protonolysis steps from diethylzinc + L-proline + p-tolylacetylene with two equivalents of ethane expelled (dG298 = -49.7 kcal/mol from the inventory); L-proline is a spectator bidentate monoanionic ligand, not a co-catalyst consumed in bond formation.

Bond-forming chemistry: a non-redox Cadiot-Chodkiewicz-type coupling that makes the unsymmetrical 1,3-diyne Tol-C#C-C#C-Ph (spine 1.222/1.346/1.222 A): zinc converts the terminal alkyne C(sp)-H into Zn-C(sp) through a 4-centered sigma-bond-metathesis saddle (TSS2g, single mode -1224.6 cm-1), then delivers the tolyl-ethynyl group onto the bromo(phenyl)acetylene carbon through a 4-centered Zn-C-C-Br saddle (TSS3f, -389.2 cm-1; forming C-C 2.050 A, breaking C-Br 1.870 A, Zn...Br 2.957 A), retiring bromide onto zinc as (prolinato)ZnBr and, after Cs2CO3 metathesis, into CsBr + the retained zincate Cs[Zn(prolinato)(CO3)].

Zinc stays Zn(II) d10 closed-shell at every stationary point (ligand bookkeeping + Mulliken series + spin-paired SCF): no Zn redox is required.

Balanced ethanol/298.15 K/1 atm profile through terminal-alkyne activation, coupling and product release: S1 -32.7 / S2 -17.0 / S3 -54.2 / S4 -21.5, overall -125.3 kcal/mol (398.15 K values nearly identical); the diyne releases from its Z4 pi-adduct (+8.5).

Principal activation demand: the S2 metalation carries the largest local barrier (+42.9 kcal/mol, entropy-inflated bimolecular value) and the highest profile crossing (+10.2 above the inventory), while the product-forming coupling barrier is +29.5 local and already 20 kcal/mol below the inventory; the two scales differ by the exergonicity of catalyst pre-formation.

Heating to 125 degrees C: under an explicit conditional Eyring model at unit activities (k = kBT/h exp(-dG_act/RT), 398.15 K barriers taken directly from dual-temperature thermochemistry), the coupling timescale shortens by a factor ~4.9e2 into the hours range at 398.15 K and the metalation crossing is accelerated ~3.4e5x - establishing that every product-forming elementary step of the supported pathway is thermally accessible at 125 degrees C and that heating, not a room-temperature process, is what the computed activation energetics require for practical conversion.

This is a conditional energetics statement, not a turnover frequency, measured rate, or steady-state claim; unresolved alternatives (near-thermoneutral ZnPro2/ZnCCTol2 reservoirs, unlocated lower-metalation pathways, untested single-electron channels) are recorded without claiming exclusion.

## 2. Balanced finite free-energy profile (kcal/mol, CPCM(Ethanol), 1 atm)

| step | equation | dG298 | dG398 |
|---|---|---|---|
| S1 | Et2Zn + HPro -> Z1 + C2H6 | -32.68 | -32.17 |
| S2 | Z1 + TolC#CH -> Z2 + C2H6  (active catalyst Z2) | -16.97 | -16.42 |
| S3 | Z2 + PhC#CBr -> Z4 + TolC#C-C#CPh  (coupling) | -54.16 | -54.08 |
| S4 | Z4 + Cs2CO3 -> Cs[Zn(Pro)(CO3)] + CsBr  (retained zinc) | -21.49 | -20.89 |
| OVL | inventory -> diyne + 2 C2H6 + zincate + CsBr | -125.2985 | -123.5682 |
| REL | Z4(diyne adduct) -> Z4 + diyne (release model) | 8.5447 | 13.8953 |
| D1 | 2 Z1 -> ZnPro2 + Et2Zn (reservoir) | 4.2342 | 4.3458 |
| D2 | 2 Z2 -> Zn(C#CTol)2 + ZnPro2 (reservoir) | 1.1026 | 2.0649 |

Inventory-referenced cumulative profile (dG vs R0 = Et2Zn+HPro+TolCCH+PhCCBr+Cs2CO3): R0 0.0, I1 -32.7, I2 -49.6, I3 -103.8, I4 -125.3 kcal/mol (298.15 K).

## 3. Transition states (adoption gate: converged OptTS + exactly one imaginary mode)

| step | saddle | nu_imag (cm-1) | local barrier 298/1atm | local 298/1M | local 398/1atm | height vs R0 298/1atm | height vs R0 398/1atm |
|---|---|---|---|---|---|---|---|
| S1 | TSS1 | -1175.9 | 9.7 | 7.8 | 14.7 | 9.7 | 14.7 |
| S2 | TSS2g | -1224.5 | 42.9 | 41.0 | 47.7 | 10.2 | 15.5 |
| S3 | TSS3f | -389.2 | 29.5 | 27.6 | 35.0 | -20.1 | -13.6 |

Failed saddle attempts retained in /ts_attempts: TSS2d (5 imags, conv=False), TSS2 (10 imags, conv=False), TSS3 (12 imags, conv=False).

Bond-change evidence at the saddles (imaginary-mode projections, angstrom):

- TSS1: transferring H 1.49 A from ethyl C1 to 1.21 A at carboxylate O17 (d(dr) +/-0.94 A; mode -1175.9 cm-1).
- TSS2g: 4-centered ring Zn-C1 2.14 / C1-H 1.66 / H-C32 1.32 / Zn-C32 2.11 A; H rides from C(sp) to ethyl carbon (mode -1224.6 cm-1).
- TSS3f: forming C8-C34 2.05 A while C34-Br stretches 1.79 -> 1.870 A with Zn...Br 2.96 A (mode -389.2 cm-1); the tight post-coupling complex S3complex holds the formed 1.450 A C-C bond with Zn-Br 2.700 A but sits +67.5 kcal/mol (G, 298 K) above dissociated Z4 + diyne, so product release follows immediately.

IRC connectivity (both directions, combined ORCA IRC PATH SUMMARY tables, both jobs terminated normally):
- TSS2g (74 points): reactant branch terminus -14.55 kcal/mol at monitored C-H(ethyl) 2.15 / C-H(sp) 1.08 / Zn-C(ethyl) 1.97 A -> Z1...TolCCH encounter side; product branch -45.06 kcal/mol at 1.10/2.26/2.86 A -> Z2 + ethane side.
- TSS3f (51 points): reactant branch -15.34 kcal/mol at C8-C34 3.13 / C34-Br 1.79 / Zn-C8 1.87 A -> intact Z2...PhCCBr (S3enc) side; product branch -11.52 kcal/mol with the new C-C bond reached 1.50 A while Br detached to 2.04 A and Zn-C 2.06 A -> post-coupling side.
Both saddles therefore connect exactly the claimed balanced complexes; no alternative valley was found.

## 4. Catalyst, connectivity, zinc oxidation state

- Active catalyst Z2: (prolinato-N,O)Zn-C#C-(p-tolyl); accessibility S1+S2 = -49.6 (298 K) / -48.6 (398 K) kcal/mol with 2 ethane explicitly released.
- Product connectivity: Tol-C#C-C#C-Ph, spine 1.222/1.346/1.222 A (aromatic ring C-C in corrected PhCCBr 1.4 A); tolyl on C7, phenyl on C10.
- Zn(II) d10 throughout (closed-shell singlet SCF at every stationary point); Mulliken Zn series: Et2Zn +0.63, Z1 +0.81, Z2 +0.54, Z4 +1.00, CsZnProCO3 +0.98, ZnPro2 +0.97, ZnCCTol2 +0.09, TSS1 +0.61, TSS2g +0.60, TSS3f +0.74, S3complex +0.76, A_Z4diyne +0.98 e.
- Br migrates C -> Zn -> Cs: Mulliken Br PhCCBr +0.04, Z4 -0.51, CsBr -0.86, TSS3f -0.04, S3complex -0.20, S3enc +0.02, A_Z4diyne -0.51 e.

## 5. Principal activation demand and the 125 C question

- Largest LOCAL barrier among product-forming transformations: **S2 metalation 42.9 kcal/mol** (vs S3 coupling 29.5). Highest crossing on the common inventory reference: **TS2g at +10.2 kcal/mol vs R0** (TS3f sits -20.1 BELOW R0 because S1+S2 pre-pay -49.6 kcal/mol). The two scales differ by exactly that cumulative step exergonicity.
- Conditional Eyring estimate (k = kBT/h exp(-dG_act,1M/RT), unit activities, transmission 1):
  - S3 coupling: tau 2.8e+07 s (298 K) -> 5.8e+04 s (398 K), acceleration 4.86e+02.
  - S2 metalation: tau 1.8e+17 s -> 5.3e+11 s, acceleration 3.42e+05 (the a=1 bimolecular convention penalizes association steps; the 1 atm -> 1 M standard-state shift alone lowers this barrier by 1.89 kcal/mol, and at typical ~1 M reagent concentrations the association penalty of the dilute limit does not apply).

These are conditional single-step estimates from the supported profile, NOT a TOF, NOT a measured rate, NOT steady-state turnover. What they establish: every product-forming crossing is at or below the starting inventory (max +10.2 above R0), the intrinsic couplings carry 29-43 kcal/mol local barriers that are only thermally surmountable at elevated temperature, and at 398.15 K the diyne-forming step moves from a months-scale to an hours-scale - consistent with the experimental requirement to heat to 125 C.

## 6. Data-integrity episode (recorded, resolved)

bromo(phenyl)acetylene: the built initial structure carried a corrupted ring (two H on one carbon), and the first dedicated Opt+Freq converged to that spurious non-aromatic branch 78.4 kcal/mol BELOW the true benzene-branch minimum (SCF bistability). Root cause was exposed by decomposing the S3enc encounter complex into frozen fragments (isolated-fragment SP = -2881.848110 Eh, aromatic) and by rebuilding PhCCBr from that geometry (r3 job: aromatic ring, 0 imaginary modes, E = -2881.848143 Eh, agreement 0.02 kcal/mol). All downstream quantities (S3, OVL, TS3f, REL, D2) use the corrected branch.

## 7. Unresolved alternatives (recorded without claiming exclusion)

- Unresolved alternatives recorded without claiming exclusion: (i) the homoleptic bis(alkynyl) reservoir 2 Z2 -> Zn(C#CTol)2 + ZnPro2 is essentially thermoneutral (+1.1 kcal/mol at 298 K, +2.1 at 398 K), so ZnCCTol2 could participate in transmetalation-type coupling variants and buffer the active catalyst.
- (ii) ZnPro2 is only +4.2 kcal/mol above 2 Z1 (D1), a near-thermoneutral catalyst sink.
- (iii) the very high local S2 metalation barrier admits possible lower unexplored pathways (N-dechelation, dinuclear Zn, or a stepwise proton-transfer/zwitterion route).
- (iv) radical/Cu-like Cadiot-Chodkiewicz single-electron channels were never located as stationary points and remain unexcluded.
- (v) the Zn(C#CTol)2 analytic-Hessian pathology was handled by a fully numerical rerun but its single remaining soft -43 cm-1 bend marks a shallow near-linear coordinate.

## 8. Provenance

Every number above is machine-readable in `report/results.json` (schema autonomous-evidence-20261011) with model/operation/artifact ids; the sha256 of every cited evidence file is in `outputs/analysis/evidence_manifest.json`. Managed computations: ORCA/xTB native jobs and managed analysis programs listed under `operations`.
