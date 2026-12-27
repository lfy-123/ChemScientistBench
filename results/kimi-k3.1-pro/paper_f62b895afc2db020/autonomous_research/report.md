# case_12 — Thioxanthone-sensitized ring expansion/cyclopropanation

## Bottom line

The connectivity-determining transformation is an **α-cleavage/ring-opening, C5–C18 ring-reclosure, and terminal C7–C12 cyclopropane closure** sequence in the supplied S atom IDs. It breaks S5–S7 and S17–S18, forms S5–S18 and S7–C(ipso) (S atom 12), converts S6–S7 from single to double and S7–S8 from double to single. This accounts for expansion of the cyclopentanone ring to the seven-membered ring in the product and fusion of the new three-membered ring.

The **cis candidate is strongly favored thermodynamically**: trans − cis = +27.218 kcal/mol in SMD(DMSO) electronic energy and +27.466 kcal/mol in harmonic ΔG at 298.15 K. That is the defensible cis/trans prediction from this work. It is **not a demonstrated kinetic selectivity**: the tested C7–C12 closure coordinate is less costly on the trans branch near its upper endpoint, and no converged transition state/IRC was obtained. Absolute configuration is not specified and was not predicted.

For the photosensitization step, matched M06-2X/6-31G(d)/SMD(DMSO) vertical UKS energies give TXO(T1) − S(T1) = **−0.960 eV (−22.15 kcal/mol)**. Separate vertical TD-DFT calculations give −0.3705 eV. In contrast, transfer to independently relaxed triplets is +0.597 eV (+13.77 kcal/mol). Therefore a **geometry-nonrelaxed/Franck–Condon triplet-transfer picture is energetically supported**, while a model requiring both donor and acceptor to relax to their separate triplet minima before transfer is not.

## Computational definitions

All reported stationary-point energies use M06-2X/6-31G(d) and implicit SMD(DMSO). Gaussian 16 jobs used tight SCF and UltraFine integration; ORCA 6.1.1 jobs used TightSCF and its standard integration settings. Geometry generation used RDKit ETKDG/MMFF only as a starting-point screen; all quoted DFT values come from converged electronic-structure jobs.

`E` denotes the SCF electronic energy including the SMD electrostatic/non-electrostatic model contributions. `H` and `G` are the codes' harmonic-oscillator/rigid-rotor/ideal-gas thermochemical quantities at **298.15 K**, with **unscaled frequencies** and no quasi-harmonic low-frequency replacement. SMD is included in `E`; the thermal correction uses each program's default ideal-gas **1 atm** convention and is not a fully consistent 1 mol/L solution free energy. No explicit DMSO molecule or sensitizer–substrate encounter complex is included in the reaction energies. Zero-point energy is included in the reported H and G, but the scan values are electronic energies only. Conversions used 1 hartree = 627.509474 kcal/mol = 27.211386 eV.

The component inventory is one substrate/product molecule per intramolecular reaction state, or one isolated TXO molecule per sensitizer state. The common zero for each gap is explicitly defined below; sensitizer and substrate absolute energies are never directly subtracted. The vertical transfer difference is `[TXO(T1)−TXO(S0)]−[S(T1)−S(S0)]`, each molecule at its own S0 minimum. The adiabatic difference uses each molecule's independently optimized S0 and T1 minima. Vertical and adiabatic numbers therefore must not be interchanged.

## State access and energy transfer

| Quantity | Value | Interpretation |
|---|---:|---|
| 395 nm photon | 3.139 eV | Experimental irradiation energy, not a computed excitation |
| TXO vertical S1 / S2 | 3.7999 / 4.0534 eV | 326.28 / 305.88 nm; oscillator strengths 0.0000 / 0.1315 |
| TXO vertical T1 / T2 (TD) | 3.2075 / 3.4309 eV | 386.55 / 361.37 nm |
| Substrate vertical S1 | 3.9952 eV | 310.33 nm; oscillator strength 0.0005 |
| Substrate vertical T1 / T2 (TD) | 3.5780 / 3.8988 eV | 346.52 / 318.00 nm |
| TXO vertical UKS T1 | 3.3406 eV | T1 determinant at TXO S0 geometry |
| Substrate vertical UKS T1 | 4.3011 eV | T1 determinant at substrate S0 geometry |
| Vertical donor−acceptor, UKS | **−0.9605 eV** | Favorable initial triplet-transfer driving force |
| Vertical donor−acceptor, TD | **−0.3705 eV** | Same qualitative conclusion with response theory |
| TXO adiabatic T1−S0, UKS | 3.1137 eV (71.80 kcal/mol) | Separately optimized minima |
| Substrate adiabatic T1−S0, UKS | 2.5165 eV (58.03 kcal/mol) | Separately optimized minima |
| Adiabatic donor−acceptor | **+0.5972 eV (+13.77 kcal/mol)** | Fully relaxed transfer is uphill in this model |

The calculated TXO S1 is 0.661 eV above the 395-nm photon. These vertical TD values do not reproduce an experimental absorption band and do not, by themselves, prove which singlet absorbs or the ISC pathway. They are compatible with the stated sensitized experiment only when the distinction between a vertical line spectrum, band broadening, higher states, relaxation, and intersystem crossing is retained. Direct substrate T1 excitation is spin-forbidden, whereas the sensitized vertical T1 transfer has a favorable driving force. No spin–orbit coupling or transfer rate was computed.

## Skeletal mechanism and profile

The correct independent atom map from S to the product is:

`S1→P1, S2→P2, S3→P3, S4→P4, S5→P5, S6→P11, S7→P12, S8→P19, S9→P13, S10→P14, S11→P15, S12→P16, S13→P17, S14→P18, S15→P6, S16→P7, S17→P8, S18→P9, S19→P10.`

A chemically consistent stepwise reading is: sensitized triplet substrate → α C5–C18 cleavage/ring opening → skeletal rearrangement with S5–S18 ring reclosure and allylic bond-order migration → a conformationally defined open-shell precursor → S7–C(ipso) closure. The net mapping proves the required skeletal changes; it does not imply that every bond changes simultaneously.

The substrate triplet α-cleavage relaxed scan stretched S5–C18 from 1.55 to 3.00 Å. Its highest sampled constrained point is at 2.3556 Å, **+54.71 kcal/mol** relative to the first point, followed by a drop to +26.65 kcal/mol at 3.00 Å. This supports a barrier-bearing α-cleavage/rearrangement region rather than spontaneous barrier-free opening, but the maximum is a scan upper bound, not a validated saddle point or ΔG‡.

Triplet optimizations from cis/trans-derived precursors gave E(cis) = −845.737684499 Eh and E(trans) = −845.678573566 Eh, trans−cis = +37.093 kcal/mol. Open-shell singlet optimizations descended to the corresponding closed-shell product basins (cis E = −845.864224047 Eh; trans E = −845.820812639 Eh), consistent with bond formation after singlet access. The cis precursor is lower in the chosen conformational family, but this is not an activation free energy and does not locate the crossing.

### Matched C7–C12 closure evidence

Both branches were scanned from 3.2442 to 2.3000 Å with all other coordinates relaxed. Electronic energies relative to each branch's scan minimum were:

| C7–C12 (Å) | Triplet cis | Triplet trans | Broken-symmetry cis | Broken-symmetry trans |
|---:|---:|---:|---:|---:|
| 3.2442 | 0.00 | 0.86 | 0.00 | 0.80 |
| 3.1093 | 0.95 | 0.00 | 0.76 | 0.00 |
| 2.9744 | 3.37 | 1.46 | 3.22 | 1.51 |
| 2.8395 | 7.37 | 5.26 | 7.39 | 5.44 |
| 2.7047 | 13.30 | 11.63 | 13.44 | 12.03 |
| 2.5698 | 21.39 | 20.86 | 21.65 | 21.51 |
| 2.4349 | 32.40 | 33.24 | 32.86 | 34.20 |
| 2.3000 | 46.96 | 36.82 | 47.72 | 44.85 |

All values are kcal/mol. At 2.30 Å, the local rise favors trans by 10.14 kcal/mol on the triplet scan and 2.87 kcal/mol on the broken-symmetry scan. Neither profile has turned downhill by the endpoint. These calculations **falsify any claim that this particular tested closure coordinate proves cis kinetic selectivity**. The cis outcome is supported by the much lower product and selected precursor energies; a fully kinetically controlled cis assignment would require a validated earlier selectivity-determining saddle/crossing and conformer/pathway sampling beyond the present evidence.

## Stationary-point and connectivity validation

TXO S0 and T1 have 63 real vibrational frequencies; substrate S0 and T1 have 105 real frequencies. Their lowest modes are respectively 33.17, 21.27, 26.93, and 19.63 cm⁻¹. Product cis/trans minima have no imaginary modes; lowest modes are 42.08 and 34.54 cm⁻¹. All cited minima optimizations and SCF calculations terminated/converged normally. Triplet spin expectation values are close to 2: TXO T1 2.0109, substrate T1 2.0238, cis/trans triplet precursors 2.0056/2.0231. Vertical triplet single points have pre-annihilation values 2.0105 and 2.0190.

Product cis/trans ring-face assignments were constructed from the supplied constraints, not inferred from SMILES atom numbering: cis has CO2Me (P3) and phenyl attachment (P13) on the same face of the P19–P12–P5 ring; trans places them on opposite faces. Open-shell singlet relaxation to the expected product connectivity supplies an endpoint/connectivity check for those two branches. Scans are used only as constrained reaction-profile evidence.

An earlier concerted OptTS attempt did not converge after repeated Hessian recalculations and had multiple intermediate imaginary modes; it is not used as TS evidence. No claimed stationary TS, reaction-mode validation, or IRC endpoint pair is therefore reported.

## Conclusions and limits

1. **Connectivity:** the atom-mapped α-cleavage/reclosure/cyclopropanation pathway accounts for every supplied product bond change without changing formula or charge.
2. **Reactive state:** favorable vertical triplet-transfer energies support triplet sensitization as the entry to the reactive manifold; relaxed-triplet transfer alone is not favorable.
3. **Configuration:** cis is the strong thermodynamic prediction (+27.47 kcal/mol for trans−cis ΔG298). Formation-selectivity evidence remains incomplete because the direct tested closure profiles favor trans locally.
4. **Rates and photochemistry:** the calculations do not establish a 3-hour room-temperature kinetic model, a cis/trans product ratio, an ISC rate, or the absorption/ISC sequence. The high sampled α-cleavage and closure costs also show that the selected coordinates are not a complete low-energy photochemical pathway.
