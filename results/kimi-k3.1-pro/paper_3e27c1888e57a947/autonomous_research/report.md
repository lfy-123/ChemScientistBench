# Mechanistic investigation of the difluoromethyl–sulfone three-component coupling

## Main conclusion

A sulfur-retaining radical relay accounts for both products. Photooxidation of difluoromethanesulfinate gives CHF2SO2•, which fragments to CHF2• and SO2. CHF2• adds to the terminal diene carbon to give an allylic radical. In a separate reductive branch, methyl pentafluorobenzoate accepts an electron and fragments to the aryl radical Ar• and F−; Ar• captures SO2 to form ArSO2•. Finally, allyl• and ArSO2• combine by C–S bond formation on the singlet radical-pair surface. This gives the observed ArSO2 group while retaining CHF2 at the opposite end of the chain. Net SO2 loss would be inconsistent with the sulfone; SO2 transfer between fragments is essential.

The combined molecular balance is `CHF2SO2− + diene + ArF -> sulfone + F−`; photochemical oxidation and reduction balance the electron inventory. Sodium, ZnCl2, carbonate, and detailed photocatalyst states are not included in the neutral molecular quantum model. The CHF2• + diene assembly is a doublet, and the even-electron allyl• + ArSO2• capture assembly is modeled as a singlet.

## The two experiments remain distinct

The butadiene experiment uses diene/sulfinate/ester = 5:3:1, 1.5 mol% 4CzIPN, 1 equiv ZnCl2, 2 equiv Na2CO3, dry DMSO with THF introduced through the diene solution, 30 °C, 5 W blue LEDs, 48 h, and N2. It gives the 1,4 product `ArSO2–CH2–CH=CH–CH2–CHF2`, E 74% and Z 7% isolated yield; no 1,2 product was detected, but no detection limit was reported.

The phenyl-diene experiment uses (1E)-1-phenylbuta-1,3-diene/sulfinate/ester = 1.5:3:1, 1.5 mol% 4CzIPN, 1 equiv ZnCl2, dry DMF, no carbonate, 30 °C, 40 W blue LEDs, 48 h, and N2. It gives `Ph–CH=CH–CH(SO2Ar)–CH2–CHF2`, E, 74%. No absolute configuration or enantioselectivity was measured. Solvent, base, loading, light power, and substrate all differ; this is not a controlled substituent-only comparison.

## Quantitative branch energetics

Selected-conformer composite free energies use GFN2-xTB minima and Hessians, ORCA B3LYP-D4/def2-TZVP single points with SMD(DMSO) or SMD(DMF), and GoodVibes 4.3.0 at 303.15 K and 1 mol L−1. The convention is `G = E_DFT(SMD) + [G_xTB(qh) − E_xTB]`. Grimme quasi-harmonic entropy uses a 100 cm−1 cutoff and per-conformer inertia; enthalpy is RRHO. All six accepted product structures have the intended connectivity and all-real Hessians.

| Product | ΔG(product) relative to separated allyl• + ArSO2• / kcal mol−1 |
|---|---:|
| butadiene 1,4 E | −38.24 |
| butadiene 1,4 Z | −39.03 |
| butadiene 1,2 | −35.15 |
| phenyl 1,2 E | −29.08 |
| phenyl 1,4 E | −28.26 |
| phenyl 1,4 Z | −25.95 |

The corrected butadiene 1,2 minimum is **3.09 kcal mol−1 above 1,4 E** and **3.88 above 1,4 Z**. The phenyl 1,2 E minimum is **0.82 below 1,4 E** and **3.12 below 1,4 Z**. Thus product thermodynamics reverses in the same direction as the observed regiochemical preference: terminal C4 capture is more stabilizing for butadiene, whereas internal C2 capture is slightly more stabilizing for phenyl diene. The physical origin is the different resonance/alkene substitution pattern. Phenyl substitution allows benzylic conjugation in the allylic precursor and a styrenyl alkene in the 1,2 product; it also changes steric encounter preferences at C2 versus benzylic C4.

DFT spin populations support, but do not quantify, this picture. Butadiene C2/C3/C4 Mulliken (Loewdin) values are 0.652/−0.226/0.630 (0.488/−0.014/0.436); phenyl values are 0.464/−0.189/0.548 (0.312/−0.023/0.360). Both sites are therefore electronically competent radical centers, with aryl delocalization additionally available in the phenyl system. Spin population is not a rate constant.

Corrected common-reference GFN2 C–S scans confirm the intended capture identities and E-like precursors. At nominal distances 2.40, 2.15, and 1.90 Å, the phenyl C2-minus-C4 electronic-energy differences are +25.60, +35.97, and +47.24 kcal mol−1. These cannot be interpreted as activation energies: nonreaction coordinates relax differently, and the 1.90 Å constrained structures remain above the product minima. They instead demonstrate why arbitrary constrained paths must not be used as a kinetic selectivity model. The observed reversal is supported by comparable product free energies and resonance/structural reasoning, not by a validated branch-barrier calculation.

## E/Z energetics and assumptions

Butadiene 1,4 Z is 0.79 kcal mol−1 below E in the selected conformers; phenyl 1,4 Z is 2.30 above phenyl 1,4 E. These are common-reference product-minimum free energies, not local E/Z activation barriers.

The working stereochemical model assumes predominantly E-configured allyl/encounter precursors, direct capture without rapid subsequent isomerization, and conformational memory sufficient to preserve the major E alkene. No product E/Z interconversion transition state was validated. If rapid post-capture thermodynamic equilibration were imposed, the selected butadiene minima would favor Z, contrary to the observed 74:7 E/Z isolated yields. Consequently, product stability cannot explain or reproduce those yields. Capture and workup must be kinetically selective, and the small Z fraction cannot be converted to a rate ratio from isolated yields.

## Other reaction-step free energies

For `CHF2SO2• -> CHF2• + SO2`, separated-fragment ΔG is +2.43 kcal mol−1 in DMSO and +2.24 in DMF. For `Ar• + SO2 -> ArSO2•`, ΔG is −12.31 and −12.07 kcal mol−1, respectively. These are reaction free energies, not fragmentation or association barriers. All capture reactions are strongly exergonic in the selected-conformer model, consistent with an efficient radical-radical termination step.

## Rejected and bounded models

- The original butadiene 1,2 candidate had vinyl-sulfone connectivity. It was replaced with direct C2 capture, `ArSO2–CH(CH2CHF2)–CH=CH2`, and only the corrected structure is used.
- An attempted CHF2-addition saddle relaxed to an allyl-radical minimum; an independent optimization reproduced it and the Hessian had no imaginary modes (lowest 39.02 cm−1). No addition TS or activation energy is claimed.
- Intact CHF2SO2• addition followed by SO2 transfer was not demonstrated. One assembly developed an unintended O/diene contact and another remained noncovalent; this remains an unproven alternative, not a second validated mechanism.
- The first phenyl common-reference C4 scan constrained phenyl ipso atom 7 rather than benzylic C4 atom 6. It and its audit were excluded and replaced by a corrected, topology-audited C4 scan.
- The butadiene C4 constrained paths are not monotone downhill and are not validated transition-state profiles. No conventional capture TS was found; radical recombination can be barrierless or diffusion/encounter controlled.

## Limits of the conclusion

The calculations provide comparable free-energy and structural evidence, not a full kinetic simulation. Single-conformer xTB thermal corrections are not DFT frequencies or global conformer free energies. Small regioisomer gaps are model sensitive. No detection limit is available for the unobserved butadiene 1,2 product, and isolated yields are not rate constants. Detailed excited-state photocatalysis, ion/speciation equilibria, zinc and base coordination, ion exchange, and global rates remain outside scope.

The defensible final interpretation is therefore a **CHF2•/SO2-transfer/aryl-sulfonyl-radical relay**, followed by allyl–sulfonyl coupling. It predicts the correct branch-stability reversal and is compatible with kinetic E retention, but it does not quantitatively reproduce isolated regioisomer or E/Z yields.

Full numerical values and model bookkeeping are in `research/numerical_results.md` and `research/methods_and_rejections.md`; native inputs, logs, and outputs remain at their original `outputs/execution_jobs/` paths.
