# Computational route

## 1. System and scope

Use the supplied S, tert-butyl acrylate, P, L-pyroglutamic acid and catalyst precursors in `data/molecules.json` and `data/precursor_definitions.json`. Keep the CF3 substitution pattern, P's E alkene and the ligand stereochemistry. Label the two nitrogen configurations of S as configuration A and configuration B with an explicit structural mapping; these labels are distinct from the reagent identifier A for the alkene.

Maintain three separate comparisons: productive Pd chemistry in MeCN at 363.15 K; isolated neutral S inversion in MeCN at 353.15 K; isolated neutral P inversion in n-octane at 398.15 K. The experimental observations remain those in `data/facts_and_conditions.json`.

## 2. Candidate routes and hypotheses

For each nitrogen configuration, investigate pyridyl-directed binding to a mononuclear Pd/L-pyroglutamate model, ligand-assisted concerted metalation/deprotonation (CMD) to an aryl–Pd intermediate, coordination rearrangement, alkene binding and insertion, and β-hydrogen elimination/product formation. Test both configurations through connected productive chemistry and determine which step distinguishes them. The proposed CMD route does not establish the controlling step or the preferred configuration.

A starting model for the CMD comparison is neutral singlet Pd(II) bound to doubly deprotonated pyroglutamate and neutral S. Track the transferred substrate H and the ligand protonation through CMD; balance acetate/proton inventory when relating this active model to the supplied precursors. Treat omitted spectator species consistently. Full catalyst reoxidation and turnover remain outside scope.

Follow the N,O-bound CMD precursor, transfer of the aryl H to the lactam oxygen, and the subsequent ligand tautomerization/coordination change before alkene binding. After insertion, examine the Pd–H intermediate and hydrogen transfer to the ligand carboxylate oxygen accompanying product formation. Establish these connections for both nitrogen configurations without assigning their relative accessibility in advance.

Separately construct mirror-related isolated S and P configurations and candidate nitrogen-inversion structures, allowing the accompanying ring deformation while preserving carbon connectivity. Establish each inversion connection independently of the productive catalyst-bound routes.

## 3. Scientific methods

Determine DFT stationary points and solution-refined free energies for the two productive configurations. Evaluate inversion of the isolated substrate and product separately under their respective media and temperatures. Compare local barriers and common-reference heights with the energy offsets of their preceding states included.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Configuration and catalyst models | Public graphs, ligand stereochemistry and precursor inventory | Construct both nitrogen configurations and comparable bound states; optimize minima | Mapped productive starting states |
| Productive routes | Each configuration's bound state | Locate CMD, insertion and elimination candidates with intervening minima and connections; include alkene as it enters | Key-state energies and complete productive connections for both configurations |
| Solvated free energies | Qualified productive geometries and frequencies | Compute MeCN refinement and 363.15 K corrections on balanced inventories | Local barriers and common-reference competition |
| Isolated S inversion | Independent neutral S configurations | Locate inversion saddle and connected minima; evaluate in MeCN at 353.15 K | S inversion barrier and state energies |
| Isolated P inversion | Independent neutral P configurations | Locate inversion saddle and connected minima; evaluate in n-octane at 398.15 K | P inversion barrier and state energies |
| Integration | The three separately defined comparisons | Assess enrichment and configurational persistence under their respective limits | Original final interpretation |

## 5. Validation and troubleshooting

Check atom maps, nitrogen configuration, ligand chirality, product E geometry, charge/spin and complete component inventory after every optimization. Qualify minima and one-mode saddles with convergence and frequencies. Verify productive and inversion connections through IRC or appropriately supported displaced-mode endpoint relaxation; a single negative mode or a short downhill segment alone does not identify both endpoints.

Keep each saddle paired with its own connected precursor. If two pathways begin from different bound conformers, calculate their relative free energies before using a common-reference transition-state comparison. If a weakly bound alkene or product dissociates, identify the resulting free components and their thermodynamic reference. Do not treat a separated-fragment reference construction as a bonded intermediate.

Diagnose shallow modes, geometry changes and low-frequency sensitivity without concealing failures. Isolated S/P inversion is not a calculation of metal-bound inversion, and different solvents/temperatures cannot be merged into one rate comparison.

## 6. Analysis

For each productive route report ΔG‡_A = G_TS,A − G_pre,A and ΔG‡_B = G_TS,B − G_pre,B. Define the common-reference separation ΔG_TS = G_TS,B − G_TS,A and distinguish it from ΔΔG‡_local = ΔG‡_B − ΔG‡_A = ΔG_TS − (G_pre,B − G_pre,A). Include the relative precursor populations or state the common-precursor assumptions when interpreting competition.

Balance the alkene and other free species in every profile sum. If a local reference changes after alkene association, calculate and report the offset that places both sections on the same inventory and reference; do not join arbitrarily zeroed local profiles. Report each isolated inversion barrier as G_TS − G_connected minimum at its own specified solvent and temperature, together with both state energies and the structural evidence.

Use these actual comparisons to explain product enrichment and configurational retention. Quantitative rate estimates, if made, must use their matching temperature and stated transition-state-theory assumptions. The three calculations alone do not establish exact ee, same-condition S/P rate ordering or a complete dynamic kinetic resolution model.
