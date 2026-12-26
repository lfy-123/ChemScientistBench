# Computational route

## 1. System and scope

Use `data/int1.smi` and `data/problem_definition.json` for the full N-allyl gem-difluoroenamine, C23H19F2N, 45 atoms including hydrogen. Retain its starting E allyl geometry and neutral singlet reference. Compare only the supplied bicyclic and imine product families. The thermal preparation context is toluene at 80 °C under N2; the requested free-energy model remains 298.15 K, 1 M in toluene.

## 2. Candidate routes and hypotheses

All following atom numbers refer to the substrate namespace in `data/problem_definition.json`. Construct explicit correspondence to each product graph; equal numbers in different namespaces are not a reaction mapping.

- **Crossed [2+2] candidate:** form C2–C19, reducing C2=C4 and C19=C20 to single bonds, to construct a diradical candidate with radical centers associated with C4 and C20. Consider alternative envelope arrangements, including equatorial/anti and axial/gauche phenyl orientations. Reorganization of the resulting conformer may precede C4–C20 closure to the supplied bicyclic connectivity; N11–C18 remains intact. Consider relevant closure stereoisomers within the product family without adding a quantitative diastereomer-ratio objective.
- **Concerted aza-Claisen candidates:** form C2–C20, break N11–C18, change C2=C4 to single and C4–N11 to double, and shift C19=C20 to C18=C19. Construct both imine configurations defined by the relative phenyl orientations at C=N; do not equate informal cis/trans names with CIP E/Z without checking the graph.
- **Stepwise imine candidate:** first form C2–C20 while reducing the two initial alkene bonds to create a cyclic diradical candidate; then investigate N11–C18 opening and bond reorganization to the imine family. Compare this option with the concerted imine candidates.

For the crossed addition, test an open-shell singlet (OSS) hypothesis against closed-shell singlet (CSS) and triplet alternatives at the relevant initial event/intermediate. Use CSS candidates for concerted rearrangement and an appropriate diradical description for stepwise candidates. These states and connectivity sequences are plans, not evidence that a minimum, saddle, continuous connection or preferred family has been established. Test whether radical delocalization and phenyl orientation help explain the calculated competition.

## 3. Scientific methods

Compare solution DFT paths for crossed addition and aza-Claisen rearrangement, including closed-shell, open-shell singlet and triplet descriptions where relevant. Combine geometry/frequency and reaction-connection evidence with refined energies and solution free-energy corrections. Identify the electronic state actually obtained and evaluate the broken-symmetry approximation where used.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Reference | Public enamine graph | Construct conformers and optimize/frequency-check the starting state | Common reference geometry and Gibbs zero |
| Candidate states | Independently constructed addition/rearrangement models | Locate minima and saddles with CSS, OSS or triplet treatment as appropriate; inspect wavefunctions | State-qualified local candidates |
| Route connection | Qualified candidates | Follow critical saddles in both directions; relax endpoints and resolve necessary conformational reorganization | Continuous supported routes to each family |
| Comparable Gibbs energies | Matched low-level structures, modes and electronic roots | Same-geometry high-level energy and low-level thermal correction | State and pathway heights relative to the common start |
| Competition | Supported routes for both families | Determine each route's highest necessary height and compare the supported alternatives | Overall barriers and electronic/bonding interpretation |

## 5. Validation and troubleshooting

Verify full molecular inventory, graph and stereochemistry at every claimed node. Require converged minima and relevant saddle modes; confirm connections by IRC/endpoints or equivalent evidence. Two structures with the same graph may be different conformers, and two differently named guesses may relax to one minimum. Establish the actual reorganization needed before assigning its energetic cost.

Multiplicity 1 does not distinguish CSS from OSS. Inspect spin densities, ⟨S²⟩ and stability. A stable broken-symmetry determinant is not necessarily spin-pure. If stabilization changes the root, reoptimize and recompute frequencies for that root before combining energies. An unstable restricted solution must be identified as a constrained electronic comparison. A triplet calculation alone does not connect to a singlet product.

If a path stalls, inspect chemical identity and electronic-state changes before adjusting numerical path controls. Distinguish a restricted scan maximum from a free saddle. For any consequential soft torsional mode, examine the displacement rather than imposing an arbitrary minimum imaginary-frequency magnitude. Document the candidate coverage and computational reasons for stopping a branch; do not declare a route established or excluded from a supplied label.

## 6. Analysis

For each state, form G = Erefined + Gcorr,geometry + ΔGstandard-state, with matching geometry and electronic root. Here, `Gcorr,geometry = G_geometry(T,p°) − E_geometry`, using the same molecular state, geometry and electronic treatment for both terms. The enthalpy correction `H_geometry − E_geometry` is a different quantity. Include the thermal correction once. The 1 atm to 1 M correction per species is RT ln(csolution/cgas), where cgas = p/(RT); it cancels in differences between these same-inventory unimolecular states. Apply it once, not separately to each barrier.

For supported route r, define Hr = maxk[Gk − G(start)] over the necessary transition/reorganization events on that route. A local barrier from an intermediate and a product reaction free energy are different quantities. For each family report the lowest overall barrier supported among the tested connected routes, including consequential reorganization. Define any signed family difference explicitly, for example Himine − Hbicyclic.

Use the actual state energies, bonding/spin evidence and connections to explain thermal formation and predict the favored family. Report what remains limited by conformer coverage, broken-symmetry treatment or unresolved steps. No fitted experimental preference or yield replaces the barrier comparison.
