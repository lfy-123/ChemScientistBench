# Initial oxidation of N,N-dimethylaniline by side-on [FeIII(O2)(12-TMC)]+

## Conclusion

The calculations support **methyl C–H activation as the only chemically resolved initial oxidation channel among those tested**, with a strongly uphill GFN2-xTB/ALPB(methanol) electronic-energy profile leading to a hydroperoxo/oxygenated-iron partner and a DMA-derived, N–C-activated radical fragment. This is the best-supported initial chemistry, **not a fully validated kinetic proof**: no first-order saddle connected to both endpoints was established. Direct N/O approach does not produce a clean DMA radical-cation state, and para-ring oxygen approach relaxes without a persistent short O–C bond. The eventual N-methylaniline/formaldehyde products are experimental context and were not computed here.

## Models, balance, and conventions

The complete 47-atom Fe-peroxo complex and 20-atom DMA molecule were retained in every reactive model. The combined formula is C20H39FeN5O2+ (67 atoms), total charge +1. Oxidant atom indexing is zero based: Fe1, peroxo O32/O33; DMA N47, ring C48–C53 (para C53), methyl C54/C55 and transferring H60. No encounter coordinates were supplied; five independent placements were generated (two methyl approaches, N approach, para approach, and 8 A separation).

The starting oxidant was computed in doublet, quartet, and sextet states. DFT used B3LYP-D3BJ/def2-SVP with CPCM(methanol), and exploratory/path calculations used GFN2-xTB with ALPB(methanol), charge +1 and doublet for the reactive model. CPCM(methanol) and ALPB(methanol) are solvent approximations, not a validated representation of experimental 1:1 trifluoroethanol/methanol. No ZPVE, thermal, concentration, or entropy corrections were applied. Energies below are **uncorrected electronic energies**, not enthalpies, Gibbs free energies, or measured rates. The common DFT reference is one optimized sextet Fe-peroxo plus one optimized singlet DMA, Eref = -2471.631298215555 hartree; 1 hartree = 627.5094740631 kcal/mol.

## Oxidant reactivity

The isolated sextet is the lowest of the optimized spin states: E(sextet) = -2105.877651133752, E(quartet) = -2105.876802347147, E(doublet) = -2105.85822559485 hartree. Sextet/quartet structural changes are substantial: Fe1–O32/Fe1–O33 = 1.986/1.988 versus 1.855/1.853 A, and O–O = 1.373 versus 1.409 A. Sextet final <S**2> = 8.764019 and Fe/O32/O33 Loewdin spins = 3.767735/0.506806/0.506917; quartet values are 3.901529 and 2.980571/-0.080752/-0.079945. The peroxo fragment has negative Loewdin charge on both oxygens. This computed spin-dependent electronic/structural flexibility, rather than an assumed single spin surface, is the evidence for its reactive behavior. It does not itself determine the fastest pathway.

## Mechanism comparison

### Methyl H-atom transfer

The DFT methyl-approach doublet is at +1.253 kcal/mol relative to Eref. Its C54–H60 and O33–H60 distances remain 1.105 and 2.607 A, N–C bonds are 1.452/1.450 A, and DMA Loewdin charge/spin are +0.0137/-0.000264. It is therefore an **encounter complex**, not a transferred-H product.

The atom-balanced xTB product was built by moving H60 internally from C54 to O33. Fully ALPB-relaxed endpoints have Ereactant = -88.326500587293 and Eproduct = -88.273792742126 hartree: DeltaE = **+33.075 kcal/mol**. The product changes C54–H60 from 1.091 to 3.959 A and O33–H60 from 2.179 to 0.968 A; N47–C54 contracts from 1.449 to 1.355 A, Fe1–O33 lengthens from 1.769 to 2.109 A, and O–O lengthens from 1.331 to 1.410 A. This supports a hydroperoxo species plus a dehydrogenated, amine-radical-like substrate fragment with strengthened N–C character, not direct electron-only oxidation or immediate N-demethylation. A harmonic ALPB Hessian at the encounter has no imaginary mode (lowest real frequency 5.28 cm-1). The product has one small negative entry at -3.23 cm-1, so its minimum character is not rigorously established.

A converged nine-image growing-string path between these separately relaxed endpoints has its highest image at index 5, **38.176 kcal/mol above the reactant**, only **5.102 kcal/mol above the path product**. The highest-image geometry is already product-like: C54–H60 = 2.807 A and O33–H60 = 0.960 A. Its ALPB Hessian has negative frequencies at -479.25, -54.63, and -26.84 cm-1 and is not a stationary first-order saddle. A refinement of this image converged as an optimizer, but that alone is not saddle validation. Accordingly, 38.176 kcal/mol is a **path-profile upper-energy feature**, not a validated activation barrier. Mechanical path validation confirmed endpoint agreement (RMSD about 2.7e-9 A) and consecutive-image continuity (maximum 0.0948 A), but reported a charge/multiplicity consistency failure despite explicit +1/doublet frame records. That inconsistency is retained as a validation limitation; the path is not promoted to a proven connected TS pathway.

### Electron transfer / N-centered oxidation

The isolated DMA vertical and adiabatic ionization energies are 115.141 and 113.827 kcal/mol (4.993 and 4.936 eV), respectively. These are not coupled Fe-peroxo/DMA electron-transfer reaction energies. The optimized N-approach doublet is at +21.471 kcal/mol versus Eref, but Fe–O distances are 4.371/4.379 A, O–O = 2.812 A, and O33–N47 = 2.459 A. Its DMA Loewdin charge/spin are +0.1422/-0.0882, not the approximately +1/spin-doublet signature expected for a clean DMA radical cation. The N-approach sextet is at +36.007 kcal/mol with similarly disrupted Fe–O coordination and DMA charge -0.000964. Neither supplies a clean, coupled ET product state. Therefore direct outer-sphere ET/N-centered oxidation is **not established as energetically favored** by these models.

A separately optimized neutral Fe-peroxo fragment has energy -2105.981905998557 hartree in a charge-0, quintet calculation. This provides a possible reduced partner, but no spin-pure and structurally compatible full ET state was established from it; no numeric ET reaction free energy is claimed.

### Direct aromatic oxygen attack

The para-approach DFT doublet converged to -2471.621402384112 hartree, **+6.210 kcal/mol versus Eref**, but the final O33···para-C53 separation is about 4.49 A (no compact O–C adduct). Earlier xTB para relaxation likewise ended at 3.287 A without a short covalent O–C bond. Incomplete O–N/O–H/O–C scans cannot provide barriers. Direct aromatic O attack is therefore **unsupported as a productive initial pathway in the explored models**, not universally disproven.

## Chemical outcome and scope

Before final fragment release, the resolved HAT product is an oxygen-protonated/reduced-iron-side species associated with an N-methyl-dehydrogenated DMA radical fragment; N–C contraction indicates activated N–methyl bonding. It should not be called a DMA radical cation, a proven iminium, formaldehyde, or N-methylaniline. Subsequent proton/electron transfer, iminium formation, hydrolysis, and N-methylaniline/formaldehyde release remain unmodeled.

## Limitations and failed/partial work

- No validated DFT activation barrier, first-order HAT saddle, or endpoint-connected IRC was obtained. The reported xTB maximum is not an activation free energy.
- No DFT frequency calculation establishes full-system DFT minima; the isolated spin-state energies are optimized electronic energies only.
- Full DFT optimizations from the xTB candidate and product remained unfinished at the research cutoff. The full HAT sextet ORCA optimization terminated normally but did not converge geometrically after its cycle limit. The para sextet optimization was cancelled and has no validated final state.
- The failed xcontrol solvation attempt did not enable ALPB; only explicit `--alpb methanol` calculations are used for the ALPB conclusions.
- Experimental conditions (0.50 mM oxidant, 10 mM DMA, 213 K, 1:1 trifluoroethanol/methanol) are context, not simulated thermodynamic conditions. No direct rate, product-yield, or experimental solvent-mixture calibration is claimed.

## Evidence pointers

Quantitative values and provenance are listed in `report/results.json`. Principal evidence is the DFT extraction (`job_76a055be8fc149e8852ecfdb1d462a26`), endpoint/path extraction (`job_bcc346049f594633a98e6d1ce6cae1e7`), nine-image path (`job_3deb5fe2c2e744cf82fca255fe456271`), para-approach result (`job_864357e6afeb40cfaf624cf49e459f25`), and ALPB frequency files for the encounter, product, highest image, and earlier candidate. All are retained in their managed workspace paths.
