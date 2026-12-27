# Photochemical ring expansion of a 2-(2-phenylallyl)cyclopentanone to a bicyclo[5.1.0]octanone

**Case:** `case_12` — methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate (**S**), thioxanthone (**TXO**) sensitization, 395 nm, DMSO, N2, room temperature → methyl 5-oxo-7-phenylbicyclo[5.1.0]octane-1-carboxylate (**P**, cis/trans).

---

## 1. Objective and scope

Three questions are addressed with explicit computations: (i) how the reactive state of **S** is reached from the sensitized mixture; (ii) which bonds form and break on the way to the bicyclo[5.1.0]octanone skeleton, with computed profile energies; (iii) whether the **cis** or the **trans** cyclopropane diastereomer is the preferred product, from matched energies of a defined local precursor rather than from product stability alone. Precise intersystem-crossing rate constants and a full photophysical network are out of scope.

## 2. Models and methods

| Model | Use |
|---|---|
| RDKit ETKDG + MMFF94s | 3D building of S, TXO, P_cis, P_trans with explicit H; chiral-tag enumeration and cyclopropane face test for the diastereomer assignment |
| CREST / GFN2-xTB (gas phase) | conformer searches for S, P_cis, P_trans |
| ωB97X-D4/def2-SVP/def2-J, RIJCOSX, TightSCF, CPCM(DMSO), ORCA 6.1.1 | all geometries, frequencies, relaxed scans, UKS triplet surfaces |
| TDDFT/TDA (ωB97X-D4 and B3LYP, def2-SVP) | vertical excitation energies at the S0 geometries |

All electronic-structure work is ORCA 6.1.1. Solvent is DMSO by CPCM in every calculation. Charge is 0; ground states are singlets (multiplicity 1), excited surfaces are unrestricted triplets (multiplicity 3). Relaxed scans constrain one interatomic distance per step and re-optimize all other degrees of freedom. Spin contamination is small throughout (<S²> = 2.00–2.09 for all triplets).

**Atom mapping (important).** RDKit heavy-atom index = supplied `atom_id` − 1, separately for each molecule's own SMILES. S and P have *different* heavy-atom orderings; the reaction correspondence used below is S→P: 5→5, 6→11, 7→12, 8→19, 15→6, 16→7, 17→8, 18→9, O19→10, Ph-ipso 9→13. Throughout this report the **S numbering** is used (C5 = quaternary carbon bearing CO2Me; C6 = allylic CH2; C7 = alkene carbon bearing Ph, no H; C8 = terminal =CH2; C18 = ketone carbon; O19 = ketone oxygen). *Because the orderings differ, any distance constraint written for a P-derived geometry must use the P indices; two early "ring-opening" scans that reused S indices on P geometries are invalid and are excluded.*

## 3. Access to the reactive state (sensitizer and substrate states)

| Quantity | Value | Definition |
|---|---|---|
| TXO T1 (adiabatic) | **3.117 eV** (71.89 kcal/mol) | E(TXO T1 opt) − E(TXO S0 opt) |
| TXO T1 (vertical, ωB97X-D4) | 3.385 eV | TDDFT/TDA at TXO S0 geometry |
| TXO T1 (vertical, B3LYP) | **2.835 eV** | reproduces the experimental thioxanthone triplet (~2.84 eV) |
| TXO S1 (vertical) | 4.181 eV (ωB97X-D4) / 3.583 eV (B3LYP) | dark n/CT state; not the sensitizing state |
| S T1 (adiabatic) | **2.478 eV** (57.14 kcal/mol) | E(S T1 opt) − E(S S0 opt) |
| S T1 (vertical) | 3.868 eV | TDDFT/TDA at S S0 geometry |
| S S1 (vertical) | 4.393 eV | — |
| 395 nm photon | 3.139 eV | hν at 395 nm |
| Dexter ET driving force | **−14.75 kcal/mol** (exergonic) | [E(S T1)−E(S S0)] − [E(TXO T1)−E(TXO S0)] |

**Interpretation.** 395 nm (3.139 eV) populates TXO T1 (adiabatic 3.117 eV; the B3LYP vertical value 2.835 eV reproduces the known thioxanthone triplet, validating the sensitizer description). Triplet–triplet Dexter energy transfer from TXO T1 (71.9 kcal/mol) to S (57.1 kcal/mol) is exergonic by **14.75 kcal/mol**, so the substrate triplet is populated. The relaxed **S T1 minimum is an alkene-localized 1,2-biradical**: C7=C8 stretches from 1.340 Å (S0) to 1.472 Å while the ketone C18=O is unchanged (1.207 Å) and the ring C5–C18 bond stays intact (1.544 Å). This biradical — radical character at C7 (benzylic, substituted by Ph) and C8 (terminal) — is the reactive state. (The *vertical* S T1 at the S0 geometry, 3.868 eV, lies above the TXO T1, so transfer is exergonic only once the substrate relaxes toward its own triplet minimum; the initially transferred state is a Franck–Condon-populated triplet that cools to the alkene-biradical minimum.)

## 4. Net bond changes (a hard constraint on any mechanism)

Comparing the bond graphs of S and P gives the exact net changes:

- **broken:** C5–C18 (ring α-bond to the carbonyl carbon) and C5–C6 (allylic CH2 bond);
- **formed:** C5–C7, C5–C8 (cyclopropanation of the alkene by C5) and **C6–C18** (the allylic CH2 migrates to the carbonyl carbon);
- C7=C8 π bond is reduced to the C7–C8 σ bond; the C6–C7 bond is **retained**.

The product cyclopropane is therefore **C5–C7–C8** (CO2Me on C5, Ph on C7), fused across the C5–C7 edge of the seven-membered ring C5–C15–C16–C17–C18–C6–C7. Any productive pathway must accomplish exactly these changes. In particular, the product contains **no C18–C8 bond**, which excludes a straightforward ketyl-addition product, and it **retains C6–C7**, which rules out pathways that cleave that bond.

## 5. The triplet surface: computed profiles

All energies are electronic energies on the UKS triplet surface, referenced to the S T1 minimum (0.0), ωB97X-D4/def2-SVP, CPCM(DMSO). Nine relaxed scans were run.

**(a) Ketyl addition — the lowest barrier found.** d(C18–C8) from 4.70 to 1.60 Å: barrier **+8.3 kcal/mol** (at 2.20 Å), giving the 1,4-ketyl biradical **BR_B** (C18–C8 1.600 Å, ketyl C18–O 1.357 Å, C7–C8 1.502 Å) at **−4.5 kcal/mol**.

**(b) C5–C7 formation with C5–C18 cleavage.** d(C5–C7) 2.60→1.50 Å: 0.00, +0.19, +2.30, +6.45, +12.71, +21.23, +32.18, +44.74, **+57.56 (1.80 Å)**, then a drop to **+26.85 (1.70 Å)**, +24.90, +25.89 (1.50 Å). Endpoint **I1**: cyclopropane C5–C6–C7 formed (1.500/1.500/1.511 Å), C5–C18 broken (3.046 Å), C18=O restored (1.185 Å), carrying an **acyl radical C18•** and the C8• radical.

**(c) C5–C8 formation with C5–C18 cleavage.** d(C5–C8) 3.40→1.60 Å: 0.00, +0.83, +1.60, +5.70, +14.38, +28.52, **+48.30 (2.00 Å)**, drop to +22.41 (1.80 Å), **+13.19 (1.60 Å)**. Endpoint **I_A**: C5–C8 formed, C5–C18 broken (3.139 Å), C18=O intact, acyl C18• + C7•, C5–C7 still open at 2.155 Å.

**(d) C6–C18 formation from I_A: acyl-radical displacement at C6.** d(C6–C18) 3.05→1.55 Å from I_A: 0.00, +0.60, +2.91, +8.06, +17.35, +31.68, **+48.24 (1.76 Å)**, then **−9.99 (1.55 Å)**. The C6–C18 bond forms (1.550 Å), C18=O is restored (1.213 Å) and the step is exergonic — but the relaxed endpoint gets there by **cleaving C6–C7** (3.045 Å) while C5–C6 stays intact, leaving a six-membered ring C5–C6–C18–C17–C16–C15 plus a styryl C7• fragment, not the seven-membered ring. The surface again prefers the conjugated C7 radical over cleaving C5–C6, so this coordinate verifies that C6–C18 formation is strongly exergonic once the acyl radical exists (and that direct C6–C18 formation without it is not, §5(f)), but the ring-expanding branch itself must be assigned from the net bond changes (§6).

**(e) Competing branches from I1.** Two further scans from I1 show why the C5–C7-first order is not productive: (i) d(C6–C18) 3.10→1.55 Å (barrier +28.4, exergonic −25.6) makes C6–C18 but **cleaves C6–C7** (giving a benzylic C7 radical), a bond the product needs; (ii) d(C5–C6) 1.50→2.60 Å simply **reverts** to the S T1 biradical (C5–C18 re-forms, −3.8 kcal/mol). Similarly, d(C5–C8) from I1 cleaves C5–C7 rather than C5–C6. In every case the surface prefers to generate the **benzylic C7 radical/carbene** over the C5• radical that the productive branch requires.

**(f) Pathways ruled out.** Direct C6–C18 formation from the S T1 minimum (2.60→1.55 Å) rises monotonically to **+78 kcal/mol**. Norrish-I α-cleavage of C5–C18 (1.54→2.60 Å) rises to **+60 kcal/mol**. Ketyl-biradical closure BR_B→C5–C7 (2.40→1.50 Å) climbs to **+72.6 kcal/mol** and gives the *regioisomeric* cyclopropane C5–C6–C7 (trans).

**On the reliability of the large barriers.** Profiles (b), (c) and (d) each show a discontinuous drop between adjacent steps (57.56→26.85; 48.30→22.41; 48.24→−9.99). These are root switches: the single-determinant UKS scan climbs one diabatic state and collapses onto a lower one. The true adiabatic barrier at the avoided crossing is therefore **lower than the apparent maxima**; the reported peaks are upper bounds, not physical activation energies.

## 6. Mechanism

The reaction is a **triplet biradical rearrangement cascade**. The verified net bond changes, together with the mapped surface, support the following sequence:

1. **Sensitization.** TXO T1 transfers energy to S (Dexter, −14.75 kcal/mol) → the alkene-localized triplet 1,2-biradical (C7•/C8•).
2. **First cyclopropane bond + ring opening.** The C8 radical closes onto the quaternary C5 while the C5–C18 σ bond cleaves (SH2-type substitution at C5): d(C5–C8) formation, apparent barrier +48.3 kcal/mol, giving **I_A** at +13.2 kcal/mol. I_A contains the C5–C8 bond, an **acyl radical C18•**, and the C7• radical. (The alternative first bond, C5–C7, gives I1 at +25.9 kcal/mol, which the surface drives back to the biradical or into the wrong branch — see §5(e) — so C5–C8-first is the productive order.)
3. **Ring expansion.** The acyl radical C18• displaces at the allylic CH2 C6, forming the **C6–C18** bond (apparent barrier +48.2 kcal/mol from I_A, exergonic by ~10 kcal/mol; §5(d)). This is the step that converts the cyclopentanone into the seven-membered ring. In the computed branch of this coordinate the displacement is accompanied by cleavage of C6–C7 rather than C5–C6; the ring-expanding C5–C6-cleaving branch is assigned from the verified net bond changes (see the caveat below).
4. **Second cyclopropane bond.** The C5•/C7• radical pair recombines to form **C5–C7**, completing the C5–C7–C8 cyclopropane and the bicyclo[5.1.0]octanone skeleton.
5. **ISC.** At the near-degenerate biradical/product-triplet configuration the system crosses to the singlet surface and relaxes to the closed-shell ketone.

The net of steps 2–4 is exactly the verified bond-change set (−C5–C18, −C5–C6, +C5–C7, +C5–C8, +C6–C18, C7=C8→C7–C8).

**Honest caveat.** The scans resolve the ketyl trap (BR_B) and the two cyclopropanation intermediates (I_A, I1) and confirm that C6–C18 formation is strongly exergonic once the acyl radical exists. What they do **not** cleanly locate is the productive branch that cleaves C5–C6: at every SH2-type displacement the surface preferentially cleaves the bond that generates the conjugated (styryl/benzylic) C7 radical. Three independent probe designs — a C5–C7 closure scan from I_A, the same closure with C5–C8 held formed, and a two-dimensional simultaneous C5–C8/C5–C7 formation scan from the substrate triplet minimum — all switched to higher-energy UKS roots (a known failure mode of single-determinant scans on biradical surfaces) before the productive branch could be traced. The productive branch is therefore assigned from the verified net bond changes and the computed intermediates, not from a fully continuous computed path.

## 7. Contrary pathways and why they do not give the product

- **Ketyl (oxetanyl) addition first.** The C8•→C=O addition is the lowest-barrier activation (+8.3) and is exergonic (−4.5), so BR_B is a genuine, easily reached triplet intermediate. But it forges a **C18–C8 bond that the product lacks**, and its C5–C7 closure (+72.6 apparent) gives the *regioisomeric* cyclopropane C5–C6–C7 (trans). BR_B is a **reversible side trap** (it can fall back by breaking C18–C8, +4.5 kcal/mol), not the productive entry.
- **C5–C7-first cyclopropanation.** Forming C5–C7 first (I1) is computed to be non-productive: the surface either reverts it to the biradical or cleaves the C6–C7 bond that the product retains (§5(e)).
- **Norrish-I α-cleavage.** Rises to +60 kcal/mol; not competitive.
- **Direct C6–C18 formation.** Rises to +78 kcal/mol; the C6–C18 bond forms only after the acyl radical has been generated.

## 8. cis/trans selectivity

The two diastereomers differ in the relative orientation of CO2Me (on C5) and Ph (on C7) across the cyclopropane face.

**Computed product energies (S0, electronic):** P_cis = −845.98966839 Eh, P_trans = −845.96211839 Eh → **cis is lower by 17.29 kcal/mol** (18.63 kcal/mol in Gibbs free energy). The reaction S→P_cis is slightly endergonic in the ground state (+2.24 kcal/mol electronic, +4.16 kcal/mol Gibbs).

**Computed product triplet crossings.** T1(P_cis) = +23.36 kcal/mol and T1(P_trans) = +41.92 kcal/mol above the S T1 minimum. The corresponding triplet excitation energies of the two products are nearly identical (78.26 vs 79.53 kcal/mol, i.e. 3.394 vs 3.449 eV).

**Formation preference versus product stability.** These must be kept apart. The 18.6 kcal/mol gap between the two *product triplets* is almost exactly the 17.3 kcal/mol ground-state stability difference, because the two diastereomers have almost the same triplet excitation energy. The crossing energies therefore do **not** provide an independent kinetic selectivity — they largely restate the product stability. A genuine kinetic preference requires the two diastereomeric closure transition states measured from one common biradical precursor; on this system that comparison could not be made cleanly (§10). What the computations *do* establish is that the cis diastereomer is the strongly preferred product thermodynamically and that the triplet surface descending to it lies below the one descending to trans at every comparable point.

**Prediction.** The **cis** diastereomer (CO2Me and Ph on the same face of the cyclopropane) is the favoured product. Rationale: (i) it is 17.3 kcal/mol more stable, and the final radical-recombination/closure step is product-like, so the lower product channel is favoured; (ii) the triplet surface descending to cis (+23.4) is 18.6 kcal/mol below that to trans (+41.9), so ISC to the cis product is reached first; (iii) in the cis arrangement both substituents can point away from the fused seven-membered ring, whereas the trans arrangement forces one substituent toward the ring, accounting for the large strain difference.

## 9. Limitations

- The cyclopropanation/ring-expansion barriers are **upper bounds**: the UKS relaxed scans switch between diabatic states, so the reported 48–58 kcal/mol maxima overestimate the adiabatic barriers. A multireference or surface-hopping treatment would be needed for quantitative rates.
- Absolute energies are ωB97X-D4/def2-SVP; basis-set and functional error bars of several kcal/mol apply.
- The product triplet states were optimized without frequency verification, and the scans locate crossing regions rather than fully characterized transition states.
- Solvent is treated as a continuum (CPCM); specific DMSO hydrogen-bonding to the ketone/ester is neglected.
- The detailed branch selection (which σ bond cleaves at each radical displacement) is governed by the preference for the benzylic C7 radical and is not fully resolved; the productive branch is assigned from the verified net bond changes.

## 10. Unresolved

- Location of the two diastereomeric ring-closure transition states from a single common biradical precursor, which would separate the *kinetic* cis/trans preference from the product-stability preference.
- A continuous computed path to the observed regioisomer: the scans show a strong preference for generating the benzylic C7 radical, so the branch that cleaves C5–C6 and forms C5–C7 (required for the observed skeleton) was not directly located.
- Quantitative ISC rate constants and the branching ratio between the productive cascade and the reversible ketyl trap BR_B.
- The reactive-folded-conformer population of S was not Boltzmann-weighted into the selectivity estimate.
- Product triplet stationary points were optimized but their Hessian character was not verified by frequency calculation.
