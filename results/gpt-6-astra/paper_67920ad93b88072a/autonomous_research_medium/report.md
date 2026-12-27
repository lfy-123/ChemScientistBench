# N-phenylbenzamidine + benzil + BF3·OEt2

The calculations support a BF3-assisted condensation/dehydration mechanism. BF3 activates one benzil carbonyl; the imine (=NH) nitrogen of neutral N-phenylbenzamidine adds, proton transfers give a diimine/hemiketal-like intermediate, and the N-phenyl nitrogen closes onto the second carbonyl. Loss of water and tautomerizing bond shifts produce the specified connectivity, O=C1–N(Ph)–C(Ph)=N–C1(Ph)2. Attack by the other amidine nitrogen, opposite ring-closing faces, and alternative carbonyl cleavage/reorganization are chemically possible, but no mapped transition states were located, so they are retained as competing hypotheses rather than ranked routes.

All structures were neutral singlets. RDKit 2025.9.5 generated 3D structures with fixed seeds. GFN2-xTB calculations used the Chemistry MCP toolbox: normal geometry optimizations for amidine, benzil, and product, followed by single-point energies for water and neutral BF3. The experimental 115 °C bath in toluene is reported as a condition; no thermal correction at that temperature was applied.

Converged electronic energies (hartree) were: amidine −39.767888596, benzil −43.139996106, product −77.927422205, water −5.069372037, and isolated BF3 −15.531848542. The balanced stoichiometry is:

`N-phenylbenzamidine + benzil → tetraphenyl imidazolone + H2O`

Using a common electronic-energy reference,

`ΔE = [E(product)+E(H2O)] − [E(amidine)+E(benzil)]`

`= [−77.927422205 − 5.069372037] − [−39.767888596 − 43.139996106] Eh`

`= −0.088909537 Eh = −55.8 kcal mol−1` (1 Eh = 627.5095 kcal mol−1).

Thus the balanced product-containing endpoint is strongly stabilized in this model. This endpoint value is distinct from any local barrier measured from a preceding intermediate; no pathway maximum or rate-determining step is claimed.

The supplied controls constrain the catalyst interpretation. With 5 mol% BF3·OEt2 the isolated yield is 64%; without BF3 only starting materials are recovered. DMAP lowers the yield to 30%, BHT leaves it nearly unchanged at 62%, and 4 Å molecular sieves raise it to 70%. Together these observations fit a Lewis-acid role for BF3 and a dehydration contribution from water removal; they do not constitute a kinetic law. The isolated BF3 xTB energy is an explicit molecular reference, while BF3-bound benzil/amidine complexes were not optimized, so binding and turnover energetics remain unresolved.

The principal limitation is the absence of a mapped condensed intermediate with the same atom inventory at both endpoints. The available double-ended path machinery requires atom-order-matched endpoints, whereas this reaction releases H2O. Consequently, the report provides actual converged minima and balanced endpoint energetics but does not invent a transition state, IRC, stereochemical barrier ordering, or quantitative branch fractions. Refinement should use atom-mapped intermediates, BF3-bound complexes, frequency corrections, and dispersion-corrected DFT in toluene.

Calculation artifacts are indexed in `report/results.json`; primary native results are in `outputs/execution_results/` and optimized structures in the listed `outputs/execution_jobs/` artifact paths.
