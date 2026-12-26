# Computational route

## 1. System and scope

Construct comparable unfunctionalized and covalently carboxylated single-walled carbon nanotube interfaces with water, using the common chemical identities. Keep the comparison at the molecular interface level. The energetic baseline uses four water molecules per combined interface; choose representative tube geometry, termination and functionalization placement consistently.

## 2. Candidate routes and hypotheses

Test whether functionalization changes water association and where the electronic response to water contact occurs. Consider appropriate interfacial water arrangements without assuming which surface binds more favorably or a net charge-transfer direction. Establish the comparison with matched models; systematic size or coverage scans are not an extra requirement.

## 3. Scientific methods

Use a first-principles electronic-structure treatment including dispersion for the surfaces, isolated water and combined interfaces. A periodic representation must separate unintended periodic images and treat the intended tube periodicity consistently. Relax the structures needed for the adsorption-energy comparison. Examine interface-induced electronic redistribution using a density difference or equally informative spatial evidence, preserving the definition and identity of its fragments.

## 4. Calculation stages and dependencies

| Stage | Input | Scientific purpose | Output used next |
|---|---|---|---|
| Matched model construction | Common surface and water identities | Separate functionalization from unintended changes of composition or boundaries | Two comparable interface models |
| Structural relaxation | Bare surfaces, water and combined interfaces | Obtain structural and energy references for water association | Relaxed references and combined structures |
| Adsorption comparison | Corresponding converged energies | Compare association under the same energy definition | Per-water adsorption energies |
| Interface electronic analysis | Actual relaxed interface geometry | Isolate response induced by surface-water interaction using correctly mapped fragments | Spatial electronic-response evidence |
| Joint interpretation | Energetic and spatial evidence | Test how the interface interactions connect the two results | Bounded molecular explanation |

## 5. Validation and troubleshooting

Check composition, charge, geometry convergence and relevant boundary conditions. Per-water normalization does not automatically correct different coverage, water-cluster effects or different reference states. For density differences, verify every water/COOH/surface atom assignment against the final interface, and check compatible electron counts and numerical representations. A wrong fragment assignment invalidates the difference even when its calculation terminates normally. Do not require unrelated device simulations or broad model scans when the matched comparison is valid.

## 6. Analysis

Define adsorption energy per water as E_ads = [E(surface + n H2O) - E(surface) - n E(H2O)] / n, with n=4 for the disclosed baseline. Use the corresponding relaxed reference systems and a consistent electronic-energy convention. State which physical quantity is actually compared: a frozen-fragment interaction energy is not automatically the same as adsorption relative to independently relaxed references.

For a density-difference analysis use Delta_rho = rho(interface) - rho(surface, frozen) - rho((H2O)n, frozen). The surface and the entire water fragment retain their coordinates from the same interface geometry. Use a common cell/grid or compatible density representation, and define the electron-number or charge-density sign convention. Do not replace the water fragment by a mixture containing functional-group atoms.

Locate and interpret the spatial response at the interacting interface, then relate it to the adsorption comparison. Separate local accumulation/depletion, net fragment charge transfer and charge-separation efficiency; they are different observables. Static binding and density evidence support only the corresponding molecular account, not adsorption kinetics or whole-device output.
