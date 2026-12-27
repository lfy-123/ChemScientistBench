# case_13: local N/O bond-formation competition

## Direct result

A common local **ion-pair model** was used: the N-deprotonated quinoxalinone ambident anion (charge −1, singlet) and methyl phenylglyoxylate-derived carbocation `COC(=O)[CH+]c1ccccc1` (charge +1, singlet), giving C17H14N2O3 at total charge 0 and singlet multiplicity. This is an explicit local precursor assumption; its formation from the diazo ester and blue light was not computed.

Using the same optimized nonbonded encounter complex as reference, the **validated N–C saddle has ΔG‡ = +5.739 kcal mol−1**. The lowest stationary O-approach candidate gives **+0.183 kcal mol−1**, but it is a very soft encounter-region saddle candidate, not a validated elementary O–C formation transition state. With the explicit subtraction order

> **G(O-approach candidate) − G(N–C transition state) = −5.556 kcal mol−1**,

this local model predicts **O approach to be kinetically favored over N–C bond formation**, with the O-side effective barrier being small or below numerical resolution. The best honest estimate is therefore **O favored, ΔG‡_O ≲ 1 kcal mol−1 on this particular encounter reference**, not a precisely resolved O–C activation energy.

The product minima give the opposite thermodynamic ordering: **P_N is more stable than P_O by 5.103 kcal mol−1**. Both are true minima. Thus, the calculations support **kinetic O connection but greater local stability of the N-connected product**. They do not establish the complete reaction's experimental selectivity or yield.

## 1. Molecular and electronic-state model

### Common precursor

* **A⁻:** `O=C1C=NC2=CC=CC=C2[N-]1`, the N-deprotonated quinoxalinone ambident anion, C8H5N2O⁻, charge −1, multiplicity 1. The Kekulé graph places the formal charge on the lactam N. Carbonyl-O attack is another resonance representation of this **same anion**, not a differently protonated or separately charged precursor.
* **C⁺:** `COC(=O)[CH+]c1ccccc1`, C9H9O2⁺, charge +1, multiplicity 1.
* **Ion pair:** C17H14N2O3, total charge 0, multiplicity 1. Both channels conserve composition: A⁻ + C⁺ → P_N or P_O.
* **Product states:** P_N `COC(=O)C(c1ccccc1)n1c(=O)cnc2ccccc21` and P_O `COC(=O)C(c1ccccc1)Oc1cnc2ccccc2n1`, both charge 0, singlet. One arbitrary enantiomer was embedded; no enantioselectivity is implied in achiral DCM.

This choice provides an identical composition, charge, spin state, method, and common encounter structure for N/O subtraction. It does **not** assert that a long-lived free carbocation is the experimentally dominant species. It is a deliberately local carbocation-like capture model for the bond-formation step.

### Alternative-state sensitivity checks

At the same r2SCAN-3c/SMD(DCM) electronic level, neutral lactam A lies 6.661 kcal mol−1 below its enol tautomer. For methyl phenylglyoxylate carbene, the triplet minimum lies 13.539 kcal mol−1 below the singlet minimum. These checks motivated caution about precursor identity and spin but do not constitute a complete photochemical or spin-conversion mechanism.

### Atom mapping

In the anion/cation reaction XYZ files, the anion occupies rows 0–15 and the cation rows 16–35. Carbonyl/O-attack atom = index 0, lactam/N-attack atom = index 10, and the reactive cation carbon = index 20. These correspond respectively to supplied A O1, A N11 and B C5. In the separately embedded product files, RDKit product-SMILES ordering is retained: the new bond is C4–N11 in P_N and C4–O11 in P_O. Their optimized bond lengths are 1.47250 Å and 1.43680 Å. Product graph checks give C17H14N2O3 and two fragments of 20 and 16 atoms when that new bond is removed.

## 2. Computational conventions

* Initial conformers: RDKit ETKDGv3, 12 candidates per structure, MMFF pre-optimization; best conformer selected.
* Screening: GFN2-xTB/ALPB and pysisyphus saddle searches where used.
* Final electronic structures: **ORCA 6.1.1, r2SCAN-3c**, including its method-defined basis and dispersion, with **SMD(dichloromethane)** implemented through CPCM/SMD. Tight optimization/SCF settings were used for the principal optimized states.
* Saddle optimization: pysisyphus 1.0.0 `rsirfo`; the principal N TS used `gau_loose` convergence, 120-cycle limit, xTB initial Hessian. The O24 candidate used the same protocol. A separate O-branch search used exact initial Hessian and did not converge.
* Frequencies: ORCA numerical Hessians at the final r2SCAN-3c/SMD(DCM) geometries. Independent mass-weighted mode analysis used `derive_vibrational_modes`.
* Thermochemistry: GoodVibes 4.3.0 at **298.15 K**, **1 mol L−1 solution standard state**, quasi-harmonic **Grimme entropy** and **Head–Gordon enthalpy**, each with a **100 cm−1 low-frequency cutoff**, global free-rotor inertia model, frequency and ZPE scale factors 1.0, no symmetry correction, imaginary frequencies retained.
* Electronic energies E are SCF total energies in Eh. QH-H and QH-G denote the corresponding quasi-harmonic enthalpy and Gibbs energy. Conversion used 1 Eh = 627.5094740631 kcal mol−1.
* All principal barrier differences use the **same optimized nonbonded encounter complex**, G = −990.973386271096 Eh. Separated-ion references are also reported to expose association stabilization.

GoodVibes cautions that enthalpic and entropic components cannot be safely separated when implicit solvation is used. Accordingly, QH-G is the principal metric; E and QH-H are sensitivity values, not independent experimental observables.

## 3. Energy inventory and explicit arithmetic

| State | SCF E / Eh | QH-H / Eh | QH-G / Eh | Native imaginary modes |
|---|---:|---:|---:|---|
| A⁻ | −492.643201287141 | −492.521021167313 | −492.558752702776 | none |
| C⁺ | −498.509717773105 | −498.341109394446 | −498.385022129486 | none |
| common nonbonded encounter | −991.204391897860 | −990.911466215556 | −990.973386271096 | none |
| N–C TS | −991.194826297715 | −990.903811190870 | −990.964240395370 | 268.15i cm−1 |
| O24 approach candidate | −991.204214283595 | −990.911328225397 | −990.973094436082 | no native imaginary mode; tiny 12.96i internal mode |
| O20 sensitivity candidate | −991.203360339862 | −990.910853809651 | −990.970650564320 | 7.16i native; 13.45i internal |
| O24 minus-displacement minimum | −991.204420249416 | −990.911537062065 | −990.973800809212 | none |
| O24 plus-displacement minimum | −991.204464829975 | −990.911532109525 | −990.973854052814 | none |
| P_N | −991.270576501822 | −990.976068402905 | −991.036303555755 | none |
| P_O | −991.261382948183 | −990.967311178745 | −991.028171023014 | none |

For separated ions:

```text
G_sep = −492.5587527027761 − 498.3850221294861
      = −990.9437748322622 Eh
G(encounter association) = −18.581 kcal mol−1
```

For N–C formation:

```text
ΔG‡_N = G(TS_N) − G(common encounter)
      = −990.9642403953701 − (−990.9733862710960)
      = +0.0091458757259 Eh = +5.739 kcal mol−1
ΔH‡_N = +4.804 kcal mol−1; ΔE‡_N = +6.003 kcal mol−1
G(TS_N) − G_sep = −12.842 kcal mol−1
```

The last value is **not a negative activation barrier**: it includes favorable ion association.

For the selected O24 candidate:

```text
ΔG_O24 = G(O24) − G(common encounter)
       = −990.9730944360823 − (−990.9733862710960)
       = +0.0002918350137 Eh = +0.183 kcal mol−1
ΔH_O24 = +0.0866 kcal mol−1; ΔE_O24 = +0.1115 kcal mol−1
G(O24) − G_sep = −18.398 kcal mol−1

ΔΔG(O24 − N TS) = G(O24) − G(TS_N)
                 = −5.556 kcal mol−1
```

Sensitivity, not new precision: O20 gives +1.717 kcal mol−1 relative to the same encounter. The two reoptimized O24-displaced nonbonded minima lie −0.260 and −0.294 kcal mol−1 relative to that encounter. The full O24/O20/displaced spread is 2.010 kcal mol−1. The two displaced minima are lower than O24, consistent with a shallow local saddle, but both remain nonbonded and therefore do not establish an O–C product-forming IRC.

For product stability:

```text
G(P_N) − G(P_O)
 = −991.0363035557547 − (−991.0281710230144)
 = −0.0081325327403 Eh = −5.103 kcal mol−1
ΔH(P_N − P_O) = −5.495 kcal mol−1
ΔE(P_N − P_O) = −5.769 kcal mol−1
ΔG_rxn(P_N, separated ions) = −58.063 kcal mol−1
ΔG_rxn(P_O, separated ions) = −52.959 kcal mol−1
```

## 4. Stationary-point and connectivity validation

### N channel: validated

The converged N TS has one chemically relevant native imaginary frequency, **268.15i cm−1**. Tiny additional negative values in the independent projected Hessian are numerical near-zero modes. Its N···C distance is 2.76801 Å, compared with 3.56157 Å in the encounter. Mass-weighted mode analysis gives an N···C relative-displacement norm of 0.10175 and projection 0.07313 in normal-mode units.

The DFT IRC finished endpoints have N–C distances **1.57787 Å** and **2.83070 Å**, consistent with N–C formation in one direction and return toward an encounter-side structure in the other. This is the required connectivity evidence; it is not merely a saddle-energy assignment.

### O approach: shallow encounter-region candidate, not a bond-formation TS

O24 has O···C = **3.10704 Å** and N···C = 3.36367 Å. Its principal independent imaginary mode is only 12.96i cm−1, with O···C relative-displacement fraction 0.195 and radial projection −0.00436. The largest displacements are elsewhere in the complex, so this is not a clean O–C stretching reaction mode. Native ORCA prints no imaginary mode for this geometry.

Opposite displacement along this soft mode followed by tight minimization produced two **nonbonded** minima (O···C = 3.11716 and 3.12462 Å), both with no native imaginary frequencies. This validates the local shallow encounter landscape, **not** an O–C bond-forming reaction path. Attempted IRC with the standard pysisyphus interface failed its imaginary-mode threshold check; custom signed thresholds did not cure the underlying 12.87 cm−1 root-selection issue. The failed runs are retained and are not counted as IRC validation.

The earlier short O-approach scan from the common encounter gives:

| constrained O···C / Å | 3.0 | 2.9 | 2.8 | 2.7 |
|---|---:|---:|---:|---:|
| E / Eh | −991.203914456229 | −991.205804601267 | −991.205571948645 | −991.205082228067 |

These points and the shallow O24/O20 structures support a low-energy O approach. Longer scans and a 2.8→1.9 Å continuation exhibit basin/channel switching and nonconvergence; their discontinuities are not treated as smooth barrier peaks. A further 120-cycle O-branch saddle optimization finished nonconverged, with final N–C = 1.48322 Å and O···C = 2.91225 Å, showing channel switching rather than rescuing an O–C TS.

### Original late O candidate: rejected for the requested elementary step

The original O candidate has O–C = 1.46049 Å and only a very small imaginary mode. Both IRC endpoints remain O-bonded (1.46165 and 1.45579 Å). Exact-Hessian refinement also did not converge and retained a small imaginary mode. Consequently its energy relative to an O-bonded minimum describes late reorganization, **not** nonbonded-to-bonded O–C activation, and it is not used for the reported N/O barrier subtraction.

### Products: validated minima and identity

P_N and P_O each have no native imaginary modes. Their product graphs and optimized new-bond lengths match the specified connectivities. Their 5.103 kcal mol−1 free-energy ordering is therefore a comparison of real local minima, not arbitrary SMILES energies.

## 5. Scope and unresolved issues

* The 467 nm LED, diazo activation, N2 loss, generation of the carbocation-like state, deprotonation/proton transfer, and any singlet–triplet crossing are upstream of this local model and were not established.
* The O-side number is an **effective local approach/association barrier estimate**. A fully converged elementary O–C saddle and an IRC connecting a nonbonded encounter to P_O were not obtained. Therefore the exact O activation free energy is not claimed.
* Sub-kcal/mol barriers are sensitive to conformer, numerical Hessian, implicit solvent, low-frequency entropy, and optimizer thresholds. The O20 versus O24 spread demonstrates this rather than supplying a converged uncertainty interval.
* One principal conformer/approach family was used; no exhaustive encounter-conformer ensemble or diffusion calculation was performed.
* Barrier comparisons alone do not yield full selectivity. Product ratios require precursor populations, competing pathways, cage/diffusion dynamics, possible reversibility, and downstream chemistry.
* The result does not predict the observed product identity, yield, or experimental N/O ratio. It predicts the ordering **within the declared local model**: O-favored initial connection, P_N more stable by 5.103 kcal mol−1.

## 6. Evidence map

Machine-readable state, metric, claim, and native-file references are in `report/results.json`. Central derived inventories are:

* `outputs/execution_jobs/job_5f71248f91d647dea04b57b2f9011f38/outputs/final_energy_inventory.json`
* `outputs/execution_jobs/job_3c42a7e71e20428c98dcd7a2b349e17f/outputs/final_connectivity_inventory.json`
* `outputs/execution_jobs/job_8f83aeb0c0654226857309322aaf6cdc/outputs/product_connectivity_validation.json`
* `outputs/execution_jobs/job_57ba4ba4de814fd2829ba932f01de83a/outputs/candidate_O_mode_analysis.json`
* `outputs/execution_jobs/job_7a4bdc2afde54a54add018bed1a971b9/outputs/orca_mode_check.json`

All quoted energies and distances originate from managed calculations. Failed and nonconverged attempts are explicitly identified and excluded from validated TS claims.
