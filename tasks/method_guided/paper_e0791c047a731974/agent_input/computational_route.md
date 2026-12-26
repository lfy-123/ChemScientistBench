# Computational route

## 1. System and scope

Use IR780, Cy1, Cy2 and rubrene from the original identity files and the solution observations in `data/problem_context.json`. Preserve the complete +1 sensitizer chromophores and neutral rubrene, without counterions as specified. The comparison concerns low electronic states and triplet-energy compatibility, not a complete upconversion mechanism or absolute ISC/transfer rates.

## 2. Candidate routes and hypotheses

For each sensitizer investigate S0 and the vertical S1, T1 and T2 states, then obtain an independently relaxed triplet. Compute the corresponding S0/triplet pair for rubrene. Test whether energy separations and heavy-element/orbital participation can account for the supplied sensitization contrast, without assuming a particular ISC channel or a relation based on atomic number alone.

The sensitizers differ in framework as well as heavy elements.

## 3. Scientific methods

Compare ground states, low vertical singlet/triplet excitations and independently relaxed triplet energies, with orbital/electron-hole analysis. Evaluate rubrene with a corresponding molecular treatment. Keep vertical and adiabatic gaps distinct and identify the electronic description used for each state.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| S0 models | Original complete identities | Construct conformers, optimize and characterize ground states | Molecular references |
| Vertical manifolds | Sensitizer S0 geometries | Calculate and identify the requested singlet/triplet excitations | State-resolved vertical diagrams |
| Relaxed triplets | Triplet starts for all four molecules | Optimize and characterize comparable triplet states | Electronic adiabatic gaps |
| Electronic interpretation | Computed transitions and wavefunctions | Examine heavy-element and spatial participation alongside the gaps | Evidence about sensitization contrast |
| Donor/acceptor test | All four matched adiabatic gaps | Compute signed donor-minus-rubrene differences and assess their resolution | Original energy-compatibility conclusions |

## 5. Validation and troubleshooting

Check molecular charge, full graph, actual I ECP/Se basis and omitted-counterion convention. Track low-state character and root correspondence; a root index alone does not identify a physical state. Check unrestricted spin contamination, stability and relevant vibrational behavior before calling a triplet a minimum.

For a small compatibility margin, compare the requested electronic gap with a separately defined own-ZPE-corrected gap when available, and inspect state/geometry sensitivity. If method ambiguity affects the conclusion, choose a physically matched sensitivity comparison and distinguish fixed-geometry changes from independently relaxed state energies. Such tests do not bound all error. No fixed second-functional matrix or explicit SOC calculation is imposed.

## 6. Analysis

Use vertical gaps at each S0 geometry for the requested state diagram. Separately calculate `ΔE_T1,ad=E_T1(R_T1)-E_S0(R_S0)` for all four molecules and `margin_D=ΔE_T1,ad(D)-ΔE_T1,ad(rubrene)`. Keep every definition, solvent convention and correction explicit.

Assess each margin from actual computed evidence, not an assumption that donor and acceptor errors cancel. Relate state character and heavy-element participation to the observed contrast without equating them to molecular SOC matrix elements or kinetic rates.
