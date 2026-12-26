# Computational route

## 1. System and scope

Use the full RuC22H16N5O4 composition of charge +1, the bda/two-pyridine ligands and NH3 from `data/systems.json`, plus the original facts and observations. Study local reactivity in MeCN at 298.15 K. Whole-cycle electrolysis, diffusion rates and global turnover are outside scope; the optional analogue is not a required survey.

## 2. Candidate routes and hypotheses

Construct a closed candidate with a contact/bond between the additional nitrogen and a bda carboxylate oxygen, and an open candidate in which that local N-O connection is released. Compare direct NH3 attack at the nitrogen in the closed form with local opening followed by NH3 approach/N-N formation. Track possible proton transfer from incoming NH3 to a mapped ligand oxygen. These are unranked candidate structures and routes, not statements of their stability or accessibility.

The closed/open complex and opening saddle retain RuC22H16N5O4+; direct NH3 addition/its saddle and the onward assembly retain RuC22H19N6O4+. Start with singlet candidates and examine triplet/open-shell alternatives when electronic evidence requires them. Keep total charge +1 through an internal proton transfer; changing a ligand's formal charge does not change the assembly's net charge.

## 3. Scientific methods

Use DFT stationary points, solution-refined free energies and reaction-connection analysis for the closed/open local structures and ammonia attack. Compare direct association with local opening and onward reaction using matched inventories and the specified standard state. Track ligand-associated nitrogen and proton relocation with total charge conserved.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Local candidates | Original inventory and closed/open plans | Build and characterize coordination/electronic-state candidates and separate NH3 | Local initial-state references |
| Direct attack | Closed candidate plus mapped NH3 | Locate and verify a direct N-N-forming saddle/connection | Direct-association Gibbs demand |
| Local activation | Closed/open candidates with unchanged inventory | Search and validate the N-O-opening connection | Unimolecular Gibbs activation demand |
| Onward reaction | Computed open candidate plus NH3 | Examine finite approach, N-N formation and product/proton-transfer connectivity | Onward electronic accessibility evidence |
| Ligand explanation | Computed geometries and electronic information | Identify how ligand contacts affect accessibility and proton relocation | Original local mechanistic comparison |

## 5. Validation and troubleshooting

Check composition, state and ligand mapping at every step. A formal oxidation label does not establish spin, and a converged open-shell trial may have changed character. Validate minimum/saddle claims using appropriate frequency and connection evidence. If a path changes protonation or coordination, identify and balance the actual state before comparing it.

Keep direct association and unimolecular activation references distinct. A finite electronic NH3-approach profile does not establish a Gibbs barrier everywhere, absence of a remote barrier or diffusion control. Preserve failures and the sampled domain; do not infer an untested connection from endpoint energies alone.

## 6. Analysis

Use `ΔG‡_open=G(TS_open)-G(A_closed)` and `ΔG‡_direct=G(TS_direct)-G(A_closed)-G(NH3)` under the same 1 M convention. Report any local alternative reference separately. For the onward path, define the electronic-energy zero and distinguish it from these Gibbs quantities.

Integrate the actual activation demands, finite onward connection and atom-resolved ligand/proton evidence. Explain what route is supported within the tested local model without assuming a winner or turning it into a full catalytic rate law.
