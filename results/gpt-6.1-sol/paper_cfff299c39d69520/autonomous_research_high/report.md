# Zn/Proline-Promoted Diyne Coupling

## Answer

The atom-mapped bond-forming product is the unsymmetrical 1,3-diyne **p-Tol-C≡C-C≡C-Ph** (C17H12; SMILES `Cc1ccc(C#CC#Cc2ccccc2)cc1`). The mapped new bond joins R1 atom 9, the formerly terminal alkyne carbon, to R2 atom 102, the carbon originally bonded to Br. Both C≡C units remain. The terminal hydrogen is transferred to the ethoxide reservoir to make ethanol; bromine is retained by zinc. This is a zinc-acetylide/alkynyl-bromide coupling model with C–C addition followed by bromide transfer/product release. The DFT C–C addition saddle and its forward downhill connection to a C–C-bonded intermediate are supported. A distinct, validated C–Br elimination saddle and a complete connected path to product release were not obtained, so the full microscopic sequence and its highest barrier remain unresolved.

The selected accessible catalyst model is neutral, singlet **Zn(Pro)(OEt)**, with proline bound as the monoanionic carboxylate and a neutral N donor. From the supplied inventory the balanced formation equation is

`Et2Zn + HPro + EtOH -> Zn(Pro)(OEt) + 2 C2H6`,  ΔG298 = **−56.066 kcal mol−1**.

This is a calculated thermodynamic accessibility for this chosen monomeric model, not a speciation distribution or a formation rate. We did not exhaustively compare zinc aggregates, alternative proline binding states, or Cs2CO3 participation. Carbonate and two cesium ions are retained as unchanged spectator reservoir in the chosen finite pathway and are omitted from the balanced changing-species equations.

## Free-energy profile

All values are Gibbs free energies in kcal mol−1 at 298.15 K and 1 atm, calculated with r2SCAN-3c and SMD ethanol; ORCA quasi-RRHO thermochemistry was used. The common zero is separated `Zn(Pro)(OEt) + R1 + R2`, with all species neutral singlets in the calculation. Ethanol is explicitly carried after deprotonation. These endpoint/minimum energies form a balanced thermodynamic profile; the dotted C–Br step denotes the unresolved connection, not a validated barrier.

| State or transformation | ΔG relative to common zero | Evidence status |
|---|---:|---|
| Zn(Pro)(OEt) + R1 + R2 | 0.000 | balanced reference |
| Proton-transfer reactant complex, Zn(Pro)(OEt)···H-C≡C-Tol | −1.251 | optimized minimum |
| Proton-transfer saddle | +15.188 | one imaginary mode, −1198 cm−1; mode transfers H from C to O |
| Zn(Pro)(C≡C-Tol)···EtOH product complex | −8.619 | optimized minimum |
| Separated Zn(Pro)(C≡C-Tol) + EtOH relative to Zn(Pro)(OEt)+R1 | −0.050 | balanced deprotonation/ligand exchange |
| C–C approach complex, Zn(Pro)(C≡C-Tol)···Br-C≡C-Ph + EtOH | +8.136 | optimized minimum; association costs 8.19 from separated active reagents |
| C–C addition saddle + EtOH | +27.276 | one imaginary mode, −439.97 cm−1; forming C–C distance 2.063 Å |
| C–C-bonded addition minimum + EtOH | +9.264 | optimized minimum; new C–C 1.449 Å, C–Br 2.087 Å, Zn–Br 2.639 Å |
| Proposed Zn(Pro)Br···diyne release adduct + EtOH | −50.806 | optimized minimum, zero imaginary modes; endpoint thermodynamics only |
| Zn(Pro)Br + free diyne + EtOH | −59.073 | balanced finite-path net endpoint |

The isolated acid-base equation is `Zn(Pro)(OEt) + H-C≡C-Tol -> Zn(Pro)(C≡C-Tol) + EtOH`, ΔG = −0.050 kcal mol−1. Its modeled complexed product is much lower, reflecting ethanol association in that minimum. The coupling/product-exchange equation is `Zn(Pro)(C≡C-Tol) + Br-C≡C-Ph -> Zn(Pro)Br + p-Tol-C≡C-C≡C-Ph`, ΔG = −59.022 kcal mol−1. The full finite net equation from the active-species reference is therefore

`Zn(Pro)(OEt) + H-C≡C-Tol + Br-C≡C-Ph -> Zn(Pro)Br + p-Tol-C≡C-C≡C-Ph + EtOH`,  ΔG = **−59.073 kcal mol−1**.

From the precatalyst inventory the corresponding finite net is

`Et2Zn + HPro + EtOH + H-C≡C-Tol + Br-C≡C-Ph -> Zn(Pro)Br + diyne + 2 C2H6`,  ΔG = **−115.139 kcal mol−1**.

The release-adduct-to-separated-products free energy is −8.267 kcal mol−1. Product geometry refinement and the release-adduct optimization support this endpoint and Zn–Br bonding (2.280 Å); a release transition path was not calculated. The very exergonic net reaction does not determine a kinetic barrier.

## Activation demand and heating

The proton-transfer local barrier from its preassociated complex is **16.439 kcal mol−1**, with a common-reference saddle height of +15.188 because the complex lies at −1.251. The C–C addition local barrier from its preassociated encounter complex is **19.140 kcal mol−1**. Its common-reference height is **+27.276**, 8.136 kcal mol−1 above the reference, because forming the encounter complex costs 8.136. Thus, among the two validated product-forming saddles, C–C addition has the larger local barrier and the highest supported activation height in this finite model. This is not an energy span for a full catalytic cycle or proof of a steady-state rate-limiting step. C–Br cleavage/elimination remains unvalidated and could change the ranking.

For temperature interpretation, a conditional unimolecular Eyring estimate was made for the preassociated C–C addition complex, using unit transmission coefficient and the 19.140 kcal mol−1 local ΔG‡. With that ΔG‡ held fixed, k = (kBT/h) exp(−ΔG‡/RT) gives **5.80×10−2 s−1 at 298.15 K** and **2.59×10² s−1 at 398.15 K** (125 °C), a ratio of **4.46×10³**. This estimate assumes the reactive complex is already formed at unit standard activity; it omits bimolecular association, concentration effects, conformer/speciation populations and any change in ΔG‡ with temperature. 398 K thermochemistry was not calculated. The illustration shows that a barrier near 19 kcal mol−1 can be much more accessible under heating; it is not a measured reaction rate or a catalytic turnover frequency.

## Chemical interpretation and methods

Atom mapping and RDKit graph edits identify map9–map102 as the new bond, retaining map8≡9 and map102≡103. Geometry/frequency calculations used neutral singlet models. L-proline stereochemistry was assigned from optimized coordinates and retained as S in HPro, Zn(Pro)(OEt), Zn(Pro)(C≡C-Tol) and Zn(Pro)Br. The unmapped diyne is achiral. Formal oxidation states were assigned by ligand electron accounting, not atomic partial charges: zinc is Zn(II) in the isolated precatalyst and the proposed endpoint complexes, with prolinate− and the exchanging ethoxide/acetylide/bromide anion; the C–C coupling model requires no Zn redox change. This is a chemically balanced assignment of the chosen route, not a claim that all transient electronic structures were exhaustively characterized.

Screening used GFN2-xTB only to generate candidate geometries. Refinement used ORCA 6.1.1, r2SCAN-3c, SMD ethanol, TightSCF/TightOpt and numerical frequencies at 298.15 K; key transition structures used VeryTightSCF/DEFGRID3. The C–C saddle has one substantial imaginary mode; its two-sided displacement optimizations led back toward reactant complex and forward to the addition minimum. The proton-transfer saddle has a single large imaginary mode with the expected C–H shortening/O–H lengthening displacement, although downhill endpoint validation was not conclusive. The C–Br TS searches instead relaxed toward the addition minimum or gave nonstationary/multimode geometries; a relaxed scan terminated after two points. No scan maximum or failed saddle was used as an activation barrier.

Native input decks, optimized geometries, Hessians, complete logs, analysis programs and execution receipts are retained under `outputs/execution_jobs/`; the mapped structure and identity audit are in the identity-audit job directory. The core numerical extraction is in [final_profile_kinetics.py](../code/final_profile_kinetics.py); its managed output is `outputs/execution_jobs/job_c5fe515612e842e0b9e506f8a91f74ce/outputs/final_profile_kinetics.json`. Input identity and atom balance are in `outputs/execution_jobs/job_4ca6c74b7d15495ab53cbc27064a2e2c/outputs/identity_audit.json`. Stationary-point audits are retained in the associated audit job output directories referenced by `report/results.json`.

The result is marked **partial** because no validated C–Br elimination saddle or fully connected finite reaction path through release was obtained. Alternative zinc aggregation, carbonate involvement, catalyst regeneration, solvent activity effects and temperature-dependent thermochemistry remain outside the supported conclusions.
