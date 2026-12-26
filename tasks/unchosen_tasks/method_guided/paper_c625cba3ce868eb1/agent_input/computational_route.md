# Computational route

## 1. System and scope

Use the molecular graphs in `data/systems.json` and the conditions and observations in `data/source_facts.json` and `data/observations.json`. The required molecular model is neutral, singlet (R,E)-4. Its NBS experiment concerns a 3/4 mixture in DCM; the mixture yield is not a yield for isolated (R,E)-4. Compound 7 is an optional calculated comparator, with its supplied enzyme experiment retained as contextual evidence. The task asks for a local electronic/structural explanation, not an enzyme cycle or a kinetic mechanism.

## 2. Candidate routes and hypotheses

Test whether the molecular electrostatic potential (MEP) and fitted charges distinguish the two alkene sites and support a bounded explanation of their response to electrophilic bromine. In the `compound_4_R` namespace, the alkene is C2=C4, the alcohol is O21–H22, and the hydroperoxide is O23–O24–H25. Compare the two possible local outcomes: bromination at C2 with alcohol capture at C4, and bromination at C4 with capture at C2. Verify the respective ring sizes from the graph: O21–C18–C15–C9–C6–C4 closes a six-membered ring; extending that path to C2 closes a seven-membered ring. These are competing connectivity models, not validated reaction trajectories.

Assess whether any calculated site bias is robust enough to connect to these outcomes. If calculating 7, compare its alkene C8=C10 using its own namespace. Treat hydroperoxide substitution, branching, stereochemistry and experimental environment as possible confounders when interpreting the comparison.

## 3. Methods and conventions

| Stage | Method and conditions | Basis of the specification |
|---|---|---|
| Reference molecular model | B3LYP/CBSB7 geometry optimization and harmonic frequencies, C-PCM water; neutral singlet | Published method |
| Electronic descriptors | MEP and Merz–Kollman ESP-fitted atomic charges at the same level on the optimized geometry | Published method |
| Optional experimental-medium sensitivity | When needed to support extrapolation to the NBS medium, repeat relevant calculations using C-PCM DCM with the same electronic method and charge fit | Benchmark sensitivity control, not a separate required result |

CBSB7 denotes the basis used with B3LYP, not a full composite CBS-QB3 energy calculation. No extra dispersion correction is specified. Record the actual integration grid, convergence settings, ESP sampling/radii, fitted atoms and software implementation; these numerical details are not fully fixed by the published method. Use consistent settings for comparisons and distinguish all-atom charges from charges with hydrogens summed into heavy atoms. No precise experimental temperature is supplied; the electronic descriptors do not require assigning one.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Identity and construction | Public graphs | Build plausible R/E conformers and verify OH/OOH identity and alkene-site mapping | Independent starting geometries and atom correspondence |
| Molecular minima | Constructed conformers | Optimize and obtain frequencies in water; inspect relevant conformational alternatives if the local explanation depends on geometry | Valid molecular minimum or minima |
| Site descriptors | Valid minima | Calculate MEP and MK charges with a common convention; examine both alkene sites | Numerical site comparison and potential maps |
| Conditional medium sensitivity | Corresponding molecular models, if the interpretation needs this control | Calculate the same observables in DCM | Evidence for the extent of solvent dependence |
| Interpretation | Computed descriptors and public graphs/observations | Connect site response to both possible ring closures; optionally calculate 7 at the same levels | Bounded molecular explanation and comparison limits |

## 5. Validation and troubleshooting

Check SCF and geometry convergence, preservation of the full graph and R/E configuration, and absence of genuine imaginary modes for claimed minima. For a spurious soft mode, inspect its displacement and refine optimization/grid settings before using the structure. Verify charge conservation and fit quality. If the inferred bias depends on ESP sampling or a single conformation, disclose that sensitivity and examine the relevant alternative; do not select settings to force a preferred trend.

NBS supplies electrophilic bromine: bare bromide is not an equivalent response model. MEP is a potential, and an atomic charge is a fitted descriptor; neither is an activation energy. Relate descriptors to a physical site-response argument and to the mapped ring outcomes. A short intramolecular distance alone does not establish selectivity. TS searches and IRC calculations are not required for this bounded reactant-property explanation.

## 6. Analysis and reporting

Report each mapped-site charge in units of e, define the signed difference as Δq4 = q(C2) − q(C4), and show MEP values with units and a common plotting convention. If 7 is computed, define Δq7 = q(C8) − q(C10) separately; any magnitude ratio must state its numerator and denominator and its sensitivity when the denominator is small. If both solvents are calculated, separate water and DCM results. Explain the limits of transferring a water-continuum calculation to the NBS experiment.

Use the calculated site differences and their physical interpretation to assess the supplied ring preference; do not infer a rate, barrier or product ratio from a charge difference. Explain which structural and experimental comparisons support the molecular interpretation and which do not isolate a cause. Keep the NBS mixture yield and the enzyme observations separate. Submit the original required report and results with native inputs, outputs, geometries, maps and descriptor analyses from this run.
