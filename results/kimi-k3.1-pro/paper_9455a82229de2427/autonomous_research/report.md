# SiN + isoprene: atom-mapped formation of the specified ring through H loss

## Conclusion

The specified neutral-singlet divalent-silicon C5H7NSi ring is **constitutionally and energetically compatible** with the observed H-loss channel. Its separated target + H channel has **Delta E0 = -210.34 kJ/mol** (electronic -199.40; ZPVE -10.94) relative to separated SiN + isoprene. The calculation is more exothermic than the supplied -162 +/- 27 kJ/mol measurement by 48.34 kJ/mol relative to its central value and lies below [-189, -135] kJ/mol; this is qualitative compatibility, not an exact quantitative match or unique product identification.

A bounded finite mechanism is supported:

**Si addition to C_A1 -> N-C_A5 ring closure -> H_A5a transfer C_A5-to-N -> H_A1b transfer C_A1-to-Si -> Si-H homolysis to target + H.**

The three internal bond-reorganization steps have DFT first-order saddles and bidirectional native IRC evidence. Entrance evidence combines a rigid DFT approach, a converged 10-image GFN2 NEB and a local DFT saddle/IRC. Release is supported by a completed 13-point DFT constrained scan approaching target + H; it is not labeled as a stationary release TS. Every located saddle lies below separated reactants on the electronic-energy reference, so none presents an electronic barrier above the supplied 25 +/- 1 kJ/mol entrance energy. This does not establish rates, branching fractions, or unique formation of this product.

## Models and atom mapping

All calculations use the isolated-gas **15-atom, 59-electron neutral-doublet full inventory**. SiN is a neutral doublet, isoprene a neutral singlet, the target a neutral singlet and departing H a neutral doublet. Energies use ORCA 6.1.1 r2SCAN-D4/def2-SVP; native pysisyphus 1.0.0 performs scans, RSIRFO saddle optimization and EulerPC IRC. GFN2-xTB is used only for screening/path generation unless explicitly identified.

Canonical rows are: 0 Si, 1 N, 2 C_A1 (target C3), 3 C_A2 (target C4), 4 C_Me (target C7), 5 C_A4 (target C5), 6 C_A5 (target C6), 7 H_A1a, 8 H_A1b, 9-11 methyl H, 12 H_A4, 13 H_A5a, 14 H_A5b. The 14-atom target omits row 8.

* H7 remains on C_A1; H9-H11 remain on methyl C; H12 remains on C_A4; H14 remains on C_A5.
* H13 moves from C_A5 to N and is the target N-H.
* H8 moves from C_A1 to Si and then separates as atomic H.
* The resulting target ring is Si-N-C_A5=C_A4-C_A2=C_A1-Si, with C_A2-C_Me and the specified hydrogen counts.

## Channel thermochemistry

Separated optimized fragment electronic energies are SiN = -343.922100379394 Eh, isoprene = -195.038890163324 Eh, target = -538.537727648680 Eh and H = -0.499209369870 Eh. Native ORCA harmonic ZPVEs are 0.00267989, 0.11268548, 0.11119714 and 0 Eh, respectively. The common separated-reactant E0 is -538.845625172718 Eh and separated target + H E0 is -538.925739878550 Eh.

The reported uncertainty attached to the experimental comparison is the supplied experimental error, **not** a fitted computational uncertainty.

## Stationary mechanism energies

All relative electronic energies use the same separated-fragment electronic reference (-538.960990542718 Eh). Internal-node E0 is not assembled unless a same-stage native ZPVE is listed; constrained scans are never mixed into this stationary table.

| Node | Electronic energy (Eh) | Electronic vs separated reactants (kJ/mol) | E0 vs separated reactants (kJ/mol) |
|---|---:|---:|---:|
| R_separated | -538.960990542718 | 0.00 | 0.00 |
| TS01_entrance | -538.969500549771 | -22.34 | -21.47 |
| I1 | -538.984912144072 | -62.81 | not assembled |
| TS12_cyclization | -538.977289948322 | -42.79 | -40.52 |
| I2 | -539.062460509244 | -266.41 | not assembled |
| TS23_NH_transfer | -538.999306719291 | -100.60 | -105.50 |
| I3 | -539.104713609032 | -377.34 | -365.81 |
| TS3P_SiH_transfer | -539.067914722852 | -280.73 | -281.70 |
| P1 | -539.115087290710 | -404.58 | not assembled |
| P_separated | -539.036937018550 | -199.40 | -210.34 |

Local electronic saddle heights above the IRC-connected left minima are TS12/I1 = 20.01, TS23/I2 = 165.81, and TS3P/I3 = 96.62 kJ/mol. These local heights are distinct from the negative common-reactant heights in the table.

## Native path evidence

### Entrance: Si addition

The rigid, unrelaxed DFT electronic approach is attractive from 15 to about 3 angstrom (-16.09 kJ/mol at 3.0 angstrom relative to the 15 angstrom rigid geometry), then rises to +2.07 kJ/mol at 2.5 angstrom. This is not E0 or a relaxed path. The converged GFN2 NEB (job_dd1fa01314104564b8b618646262f8d7, cycle 90) supplies associated-path screening; the corrected analysis retains all 10 images. The local DFT saddle (job_5cf631b26dce4e6db26d10d0e34ab253) has one -59.23 cm^-1 mode and is -22.34 kJ/mol relative to separated reactants. Its completed IRC (job_0c2f8d20270c4f3cbf8183f2ad75516d) reaches nearby associated adduct/conformer structures, **not infinitely separated reactants**.

### I1 -> I2: N-C ring closure

TS12 (job_44580e5200754d9cabb8cd15e52b9b56) has one -231.17 cm^-1 mode. Native IRC job_1b2e75839bf148c5a444bc71a52eb376 optimizes to I1-like (-538.98488937 Eh) and I2-like (-539.06243766 Eh) endpoints. Exact reoptimizations give I1 = -538.984912144072 Eh and I2 = -539.062460509244 Eh. This direct connection replaces the withdrawn original high-barrier candidate, whose DFT refinement had no imaginary mode.

### I2 -> I3: C-to-N hydrogen transfer

A completed 13/13-point DFT N1-H13 relaxed scan (job_2097a035e5814a3cb8c500c93352b35c; 2.10 to 0.95 angstrom) sampled the intended transfer. Refinement of its highest point produced TS23 (job_0bf02ca189664f5699a40b09a01c54a4) with one **-1802.31 cm^-1** mode and max Cartesian force 0.000443 hartree/bohr. The IRC reports cleavage of N1-H13 on one side and H13-C6 on the other. Optimized IRC endpoints in job_e606369594c848738e1e1762a5f3e59c are distinct: forward I2 = -539.05809552 Eh and backward I3 = -539.10468742 Eh. This is the validated replacement for the old candidate, not a reinterpretation of its failed IRC.

### I3 -> P1: C-to-Si hydrogen transfer

TS3P (job_31d60d6e294043dc963b0d8955288c21) has one -1012.88 cm^-1 mode. Native IRC job_4e0794d1c7da4bf2a204c18103242cfb connects I3-like and P1-like endpoints. Reoptimized P1 = -539.115087290710 Eh. H8 therefore becomes the Si-bound hydrogen before release.

### P1 -> target + H: Si-H homolysis

All 13 requested constrained DFT points converged in job_160bb1eaa8a244cb83d130fa709b609b. The profile is monotonically uphill over Si0-H8 = 1.46-4.50 angstrom and approaches the separated-product electronic asymptote. The last point is -0.89 kJ/mol relative to separated target + H (slightly below the separated-fragment sum) and 204.30 kJ/mol above P1, using electronic energies only.

| Si-H (angstrom) | Electronic energy (Eh) | Relative to first scan point (kJ/mol) |
|---:|---:|---:|
| 1.4600 | -539.114276119644 | 0.00 |
| 1.7133 | -539.106677063342 | 19.95 |
| 1.9667 | -539.085946790108 | 74.38 |
| 2.2200 | -539.066629054035 | 125.10 |
| 2.4733 | -539.054244288242 | 157.61 |
| 2.7267 | -539.047149217585 | 176.24 |
| 2.9800 | -539.043030153896 | 187.06 |
| 3.2333 | -539.040612942098 | 193.40 |
| 3.4867 | -539.039144975246 | 197.26 |
| 3.7400 | -539.038270149097 | 199.55 |
| 3.9933 | -539.037754343457 | 200.91 |
| 4.2467 | -539.037460098267 | 201.68 |
| 4.5000 | -539.037275234513 | 202.17 |

No sampled reverse maximum appears in this finite domain. Repeated candidate refinements, including job_5fc763e74d154d1b87f12cc59c3b7abf, found no imaginary mode and are not release-TS evidence. The scan supports product release but does not prove universal barrierlessness or replace an infinite-separation stationary path.

## Collision-energy interpretation and limitations

The entrance saddle and all three internal saddles are below separated reactants electronically. Their local barriers may be large, but the relevant common-reference energies remain negative. The proposed stationary sequence is therefore not blocked by a computed saddle above the available 25 +/- 1 kJ/mol entrance energy. Product formation is additionally exothermic by 210.34 kJ/mol at E0.

This conclusion is deliberately bounded:

* It is one finite route, not an exhaustive isomer, conformer, orientation or dynamics search.
* Entrance IRC has a finite associated domain; the NEB is GFN2 screening.
* Release evidence is a constrained DFT scan, not a validated release TS/IRC.
* A uniform E0 profile for all internal stationary nodes was not assembled; their tabulated barriers are electronic. The endpoint channel E0 is complete and native-ZPVE based.
* No rate coefficient, product yield, branching fraction, interstellar abundance or unique experimental product assignment is inferred.
* Computed E0 does not fall inside the supplied experimental one-sigma interval.

## Reproducibility and retained negative results

`report/results.json` links native configurations, logs, immutable scan results, structures, managed analyses and actual SHA256 hashes. `outputs/final_mechanism_analysis.json` contains the consolidated numerical record. The old N-H candidate and failed IRC (jobs job_6a2691355fe2471ba12b3b0146d4d4bf and job_6284f3fe11974b1d883b13216bd3c982), no-imaginary release candidates, partial GFN2 release scan (9/19 points), and failed first extractor are retained as such; none is relabeled as a successful connection.
