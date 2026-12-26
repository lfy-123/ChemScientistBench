# Computational route

## 1. System and scope

Use `data/molecules.json`, `data/precursor_definitions.json` and `data/facts_and_conditions.json` for the two condition sets, 1,2-dihydronaphthalene, 4-tert-butyliodobenzene, dippf and the styrene control. Keep a mapping between chemical numbering, molecular atom IDs and coordinates. The supplied α/β outcomes are observations to explain; they do not establish an active catalyst identity.

## 2. Candidate routes and hypotheses

Test the following coordination-state models without assuming which dominates solution:

- For access to olefin-bound states, compare neutral `(dippf)Pd(Ar)I` and the corresponding mono-oxidized ligand model `(dippf(O))Pd(Ar)I`. Construct bound states by opening one donor arm while retaining the ligand inventory. Test whether changing a P donor to P=O changes the binding/access cost.
- For competing insertion, compare a cationic `(dippf)Pd(Ar)+` environment and a neutral phenoxide-containing `(dippf(O))Pd(Ar)(OPh)` environment. In each, construct both α- and β-forming approaches, including relevant donor/olefin orientations and pseudoaxial/pseudoequatorial phosphine-substituent arrangements. The presence of phenoxide or an ionizable ligand can motivate a candidate; it does not prove its population or product preference.
- Use styrene on the matched cationic insertion model and compare its access/binding with the cyclic olefin on the same neutral mono-oxide/iodide environment. These comparisons test substrate dependence while separating binding from conditional insertion.

Relate each tested state to the actual precursor/additive inventory and identify missing oxidation, ionization or exchange information. Candidate states are finite mechanistic models, not a calculated speciation distribution. Optional alternative-state controls may test that limitation; they do not require completing a catalytic cycle.

A reduced aryl model replaces the para-tert-butylphenyl group by phenyl. If using this simplification, identify it explicitly and apply it consistently across all matched comparisons. Preserve the full experimental identities in the interpretation and justify the reduced model's relevance.

## 3. Scientific methods

Combine DFT geometries/frequencies and solution-refined energies for olefin access/binding and regioisomeric insertion in the different coordination environments. Use matched references for each control and balance ligand/ion inventories before relating profiles. Assess the reduced aryl model and each coordination-state comparison in relation to the full experimental system.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| State construction | Public molecular graphs and candidate coordination models | Build conformers and explicit atom/charge/component ledgers | Consistent independent geometries |
| Access | Free olefins, closed-donor neutral complexes and their bound counterparts | Optimize/frequency-check; measure donor opening and compute binding free energies | Access thermodynamics on matched inventories |
| Insertion competition | Olefin-bound cationic and phenoxide candidates | Locate α/β C–C-forming saddles and check endpoint identities | Paired conditional barriers |
| Styrene control | Same catalyst models with styrene | Repeat matched access and cationic insertion comparisons | Substrate contrasts with each substrate's own precursor |
| Composite energies and interpretation | Validated geometries, Hessians and single points | Assemble Gibbs quantities and relate access to conditional competition | Bounded explanations for the original three results |

## 5. Validation and troubleshooting

Check ligand oxidation, donor coordination, aryl/olefin identity and total charge. Ensure each minimum is converged and each saddle has one insertion-related imaginary mode. Validate the actual forming C–C bond and chemical endpoints by mode displacement, endpoint optimization or IRC as appropriate. Translate the insertion atom mapping to product connectivity; product numbering is not an atom-mapped reaction instruction.

Match each high-level single point with its own low-level geometry and correction. Diagnose soft-mode/conformer sensitivity before claiming a robust preference. Rebuild a coordination candidate if optimization loses a required ligand or changes composition. A scan peak is only a search aid until characterized; a barrierless assignment needs a computed profile. Do not join differently charged or differently ligated profiles by subtracting their bare total energies.

## 6. Analysis

Use `G = E_refined,solution + Gcorr_geometry` at the stated conditions. Here, `Gcorr_geometry = G_geometry(T,p°) − E_geometry`, using the same molecular state, geometry and electronic treatment for both terms. The enthalpy correction `H_geometry − E_geometry` is a different quantity. Include each thermal and standard-state contribution once. For each catalyst/substrate model, report both `ΔG‡_α = G_TSα − G_bound,ref` and `ΔG‡_β = G_TSβ − G_bound,ref`, using the same defined bound-state reference for that competition. Define `ΔΔG‡ = ΔG‡_β − ΔG‡_α`; separately identify conformer-local barriers if quoted.

For donor opening/binding, use `ΔG_access = G_bound − G_closed catalyst − G_free olefin`, or a fully balanced equivalent exchange. Report the mono-oxide-versus-diphosphine access contrast and the styrene-versus-cyclic-olefin contrast on their matched references. Compare insertion barriers between substrates through each substrate's own bound precursor; never subtract unlike-composition total energies.

Assess whether access costs and insertion discrimination jointly explain the supplied conditions. Distinguish support within a candidate state from proof that it is the predominant active species. Explain any conformation, crowding or electronic effects supported by actual calculations; do not infer exact rates, yield ratios or a full-cycle barrier from these local quantities.
