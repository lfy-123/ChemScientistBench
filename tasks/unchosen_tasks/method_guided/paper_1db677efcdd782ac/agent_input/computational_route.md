# Computational route

## 1. System and scope

Use the H, cis-Me, trans-Me and trans-Ph molecular graphs in `data/molecules.json` and the conditions in `data/facts_and_conditions.json`. Remove one electron from each neutral starting graph to obtain the local radical-cation model: charge +1, doublet multiplicity. The required quantities are electronic ring-opening energies and barriers, cis/trans-Me stability comparisons, and a local test of Ph ring-closed stability.

## 2. Candidate routes and hypotheses

For each substrate, test opening of the cyclopropane C–C bond adjacent to the N-bearing ring carbon to form a distonic radical cation with an iminium unit and a carbon-centered radical. For the substituted rings, include the opening toward the substituent-bearing carbon. Keep the actual atom map and distinguish different bond choices from different conformations of the same opening route.

Compare relevant orientations of the cyclopropyl/iminium group relative to the amine scaffold. For cis-Me and trans-Me, build both relative configurations and their corresponding open forms; cis/trans labels describe ring substituents before opening, not a generic torsional label. Examine whether opening, rotation and reclosure offer a chemically consistent interconversion route. The original task asks for a stability-based explanation, not a complete interconversion-rate calculation.

For Ph, test closed-ring-start relaxation and, if needed, a relaxed C–C ring-closing profile from the open structure. Determine whether a local closed minimum is supported by these calculations. Do not assume the outcome or infer a universal opening behavior from one substrate.

## 3. Methods and conventions

| Stage | Method and conditions | Basis of the specification |
|---|---|---|
| Geometry and stationary-point validation | Unrestricted M06-2X/cc-pVDZ optimization and frequencies, isolated molecule, +1 doublet | Published ring-state level / public electronic-state boundary |
| Refined electronic energy | Unrestricted M06-2X/def2-TZVP at the optimized lower-level geometry | Published ring-state level |
| Ph local stability profile | Relaxed scan of the mapped closing C–C distance at M06-2X/cc-pVDZ, with all unconstrained coordinates optimized | Published diagnostic type |
| Quantities | High-level electronic ΔE and ΔE‡ for matched stationary points; low-level electronic profile identified separately | Explicit task and benchmark energy convention |

The published ring calculations used a different software implementation; an equivalent implementation of these functional/basis levels is acceptable with actual numerical settings disclosed. Choose the scan interval from independently constructed closed and computed open structures, and refine points where needed to resolve extrema. No target bond length, profile sign or fixed sampling count is prescribed. Thermal corrections, solvent models and additional environmental components are not part of the primary isolated-molecule electronic-energy comparison.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| State construction | Public graphs, atom maps and stereochemistry | Build closed and open radical-cation candidates and relevant conformers | Defined H/Me/Ph models |
| H/Me minima | This run's candidates | Optimize and frequency-check closed/open H, cis-Me and trans-Me states | Local minima and consistent stereochemical references |
| Opening barriers | Matched closed/open models | Locate ring-opening saddles and establish their endpoints; refine all stationary-point energies | H/Me ΔE and ΔE‡ |
| Ph stability | Independently built closed-ring starts and open candidates | Relax closed starts and, as needed, perform a relaxed closure profile | Actual local stability evidence |
| Comparison | Validated energies and mappings | Form common-reference Me comparisons and cross-substrate barrier differences | Evidence for interconversion and the generalization test |

## 5. Validation and troubleshooting

Check the +1/doublet state, electron count and spin contamination. Confirm the intended C–C change and iminium/radical connectivity from optimized structures rather than from input labels. Use convergence and frequencies to qualify minima and one relevant imaginary mode to qualify each saddle. Connect the saddle to the intended states using IRC or appropriate mode-displaced endpoint relaxation with sufficient supporting evidence.

If an IRC fails, distinguish accepted path segments from a completed connection and obtain valid endpoint evidence before claiming a pathway. If a proposed closed Ph structure opens during relaxation, retain its actual energies and geometry; supplement with a local profile when needed rather than inventing a closed-state energy. A constrained scan point is not an unconstrained minimum. Check conformer and numerical sensitivity for small energy differences and retain results that limit the conclusion.

## 6. Analysis and reporting

For every H/Me opening model, report ΔE_open = E_open − E_closed and ΔE‡_open = E_TS − E_closed in kcal/mol, using 627.509474 kcal mol−1 per Eh. Define the subtraction order for cross-substrate barrier differences. These are differences of local electronic barriers, not differences of absolute energies between different molecular formulas.

Use one declared Me electronic-energy zero for the open and closed cis/trans comparison. If a common saddle connects closed/open states, the reverse local barrier is E_TS − E_open; discuss reversibility within that supported route. Present Ph relaxation/profile evidence at its actual level, without replacing it by an invented high-level barrier.

Combine the numerical tendencies, barriers, state identities and Ph stability test to assess whether the same fast irreversible opening can be generalized across the supplied series. Distinguish local energetic accessibility from experimental rates, a complete interconversion mechanism or an electron-transfer trajectory. Retain the original reporting and native-evidence requirements.
