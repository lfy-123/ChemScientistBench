# Computational route

## 1. System and scope

Use the partners, axial ligand enantiomer, indazole tautomer, substituted Cp ligand and observed product in `data/system.json` and `data/identities.json`. Keep the AgOTf/H2O/DCM conditions at 50 °C. Explain the supplied helicene skeleton and M helicity through calculated chemistry, including a controlled ligand-free comparison. The scope ends at the product-forming chemistry; complete precursor activation, catalyst regeneration and a turnover law are outside the task.

## 2. Candidate routes and hypotheses

Test substrate coordination followed by oxygen-assisted concerted metalation–deprotonation (CMD), alkyne coordination/insertion into the Ir–C bond, and C–N-forming reductive elimination. For the ligand-containing CMD candidates, coordinate the nitrile to Ir and test the phosphine-oxide oxygen as proton acceptor. Construct both M- and P-forming arrangements with the same supplied axial ligand. Test whether their hydrogen-bonding and steric environments explain discrimination; do not infer the energy ordering from the observed product.

For the ligand-free control, test triflate-assisted CMD with an explicitly balanced triflate inventory. Treat ligand/substrate association, triflate dissociation and subsequent ligand capture by silver as model-building options requiring an inventory ledger. On progressing to the alkyne-containing complex, account for ligand, AgOTf and proton-containing fragments on both sides. Continue the product-forming branch needed to explain the observed skeleton and compare local difficulties; a complete second catalytic cycle is not required.

Distinguish an Ir-bound annulated structure from a released neutral molecule. Determine the organic graph, remaining N–H bonds and charge of the computed endpoint before relating it to the supplied neutral product.

## 3. Scientific methods

Compare stationary points, solution electronic energies and quasi-harmonic free energies for ligand-containing and ligand-free activation and subsequent annulation. Use the same axial ligand in both helicity-forming arrangements. Apply consistent thermochemical definitions and reference components at the specified comparison conditions.

## 4. Calculation stages and dependencies

1. Compare substrate/ligand association with the Ir–Cp/triflate environment. Examine binding of substrate or nitrile ligand first, followed by triflate dissociation to a ligand-containing cationic assembly. Retain the same axial ligand enantiomer in both helicity-forming arrangements.
2. Compare C–H activation by the ligand phosphine-oxide oxygen with triflate-assisted activation in the ligand-free model. Follow the aryl carbon becoming Ir-bound and the destination of its H. Distinguish the transferred aryl H from the indazole N–H that may remain at later stages.
3. In the ligand-containing branch, compare the two substrate arrangements associated with M/P formation. Judge them from their connected chemistry and computed environment rather than reflecting the ligand to create the opposite channel.
4. Follow the exchange into the alkyne-containing assembly. Account for ligand capture by AgOTf and the proton/triflate-containing species; include the ligand–AgOTf/HOTf association in the outgoing ligand/silver/proton inventory. Compare complete inventory sums, not isolated Ir complexes of different composition.
5. Examine alkyne insertion and C–N-forming reductive elimination. Identify the organic graph, charge and residual N–H of the resulting bound species before relating it to the released neutral product. Compare the tested local difficulties and the preservation or loss of helicity selection without assuming a fully calculated regeneration cycle.

## 5. Validation and troubleshooting

Check molecular identities, axial handedness, atom/proton balance, charge and spin before comparing energies. A minimum requires no chemically meaningful imaginary frequency; a saddle requires one mode corresponding to the claimed C–H/O–H transfer, insertion or C–N closure. Establish decisive connections by IRC or justified displacement-and-reoptimization evidence, retaining the native outputs. A converged geometry with the wrong bond graph is a different species.

If a search returns an unrelated motion, revise the initial geometry or reaction coordinate and recompute the Hessian. Inspect low-frequency modes before applying quasi-harmonic corrections. Match each solution single point to its own frequency geometry. Keep failed searches and distinguish inventory-balanced association bookkeeping from a calculated association barrier.

Maintain one explicit correspondence between chemical atom IDs and coordinate indices throughout construction, path following and product extraction, including every transferred hydrogen. Assign M/P from the computed structures using a stated geometric convention independently of the observed product label, while retaining the same ligand enantiomer in the competing branches.

## 6. Analysis

Use `G = E_solution + (H_qh − E_geometry) − T S_qh`, including the 1 M correction once. Report energies and local activation free energies in kcal mol−1 with `ΔG‡_i = G(TS_i) − G(local reactant_i)`. For an association or exchange involving multiple species, use balanced sums of their free energies, rather than subtracting totals of different inventories.

Compare ligand effects through the difference between the two consistently defined local activation barriers. For stereochemistry, report `ΔΔG‡ = ΔG‡_P − ΔG‡_M` and explain the computed interactions without presupposing its sign. A two-channel estimate `k_M/k_P = exp(ΔΔG‡/RT)` is conditional on common precursors and kinetic assumptions; the supplied isolated-product ee is not that calculation.

Identify the largest tested local barrier and separately identify the stage supported as setting helicity. Determine the selection stage from the calculations. If discrimination arises before skeleton completion, assess whether subsequent chemistry preserves it; state any uncomputed release, exchange or reversibility limitation.
