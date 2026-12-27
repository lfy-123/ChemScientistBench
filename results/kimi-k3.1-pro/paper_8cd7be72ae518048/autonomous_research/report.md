# case_07: Heck regioselectivity investigation

## Scope and conclusion

The requested study concerns 1,2-dihydronaphthalene (S) and 4-tert-butyliodobenzene under (i) Pd(OAc)2/dippf/KOPh/n-Bu4NI and (ii) Pd(dba)2/dippf/DABCO without added iodide. The supplied outcomes are 91% beta product with beta/alpha = 45:1 for the first set and about 60% combined arylation yield with alpha/beta = 7:1 for the second. These observations are experimental inputs, not computed rates or fitting targets.

**The defensible computational result is limited to four free-organic minima and their product thermochemistry. The catalyst pathway is not validated.** Isolated beta product is lower than isolated alpha product by 5.212 kcal/mol in quasi-harmonic Gibbs energy at 373.15 K and 1 mol/L. This is a thermodynamic product-energy difference, not an insertion barrier and not an explanation of the observed kinetic reversal. No matched catalyst activation barriers or condition-specific binding free energies are available.

## Methods and common conventions

Free S, styrene, alpha product and beta product were optimized with ORCA 6.1.1 using PBE0-D3BJ/def2-SVP, RIJCOSX, TightSCF and SMD(diethyl ether). Frequencies were calculated at each optimized structure. GoodVibes 4.3.0 supplied thermochemistry at 373.15 K and 1 mol/L with unscaled frequencies and ZPE, Grimme quasi-harmonic treatment, and 100 cm^-1 entropy/enthalpy cutoffs. Energies below are Gibbs free energies rather than electronic energies unless explicitly identified as an initial geometric distance. The nominal experimental heating condition of 100 C is represented as 373.15 K.

The full dippf formula C22H36FeP2 was retained in attempted Pd models, including all eight Cp hydrogens. The aryl–Pd(II) cation charge is +1 and singlet. Olefin complexes of S and styrene contain 105 and 101 atoms respectively. Supplied atom-map labels do not equal chemical numbering: in S, map 1 is C4 and map 2 is C3. K+ and tetra-n-butylammonium were omitted as spectator counterions in local candidate models. This omission, single-conformer thermochemistry, continuum solvation and absence of an explicit ion atmosphere are material approximations.

## Established numerical results

The managed summary is `outputs/execution_jobs/job_8f46a0bad1974e3f8f89df196752fc82/outputs/summary.json`, linked by evidence `E_thermo` in `results.json`.

| State | SCF energy / Eh | QH Gibbs energy / Eh | lowest mode / cm^-1 | imaginary modes |
|---|---:|---:|---:|---:|
| S | -386.379325477213 | -386.2471881579229 | 133.66 | 0 |
| styrene | -309.076324053145 | -308.97927966240786 | 68.60 | 0 |
| P_alpha | -773.982906452337 | -773.676536774957 | 19.47 | 0 |
| P_beta | -773.991540118926 | -773.6848414734915 | 27.76 | 0 |

Using 627.509474 kcal/mol per hartree:

`G(P_beta) - G(P_alpha) = (-773.6848414734915 + 773.676536774957) * 627.509474 = -5.2118279964 kcal/mol.`

The subtraction order is **beta minus alpha**. All four free structures converged and have zero imaginary frequencies. Native inputs, outputs and optimized geometries are itemized under `E_S_optfreq`, `E_styrene_optfreq`, `E_alpha_optfreq` and `E_beta_optfreq`.

## Catalyst-state construction and rejection criteria

The latest complete premodels were produced by managed job `job_c0efaf46faa9465894e2fa8f4284cf5d`. An independent audit (`job_c41974a1b88447c29ddd9ac7b3c48aac`) verified exact inventories, one Fe and one Pd, two initial Pd–P distances of 2.320 A, a P–Pd–P angle of 93.012 degrees, Pd–Cipso = 2.030 A, and initial Pd–olefin distances of 2.444 A for S. These checks correct an important omission in the builder output, but they only describe constructed geometries.

The premodels still contain a 0.942 A close contact and are not stationary structures. Several earlier assemblies instead relaxed toward Pd–P separations around 4–5 A and therefore did not preserve the intended chelate. Such geometries were rejected. No energy from a malformed, dissociated or unconverged Pd model is used in the product metric above.

Subsequent constrained ORCA optimizations (`job_ee6b05bad2364433a03c2373ffac415c`, `job_b1eb57bfbb214b65857c7bdd4ea97f02`, `job_76212242d13340ac90407351e01fe66b`) retained selected Pd–ligand distances but did not converge and were canceled. Attempts to optimize Ar-to-C4 and Ar-to-C3 insertion structures (`job_1b22a96b582a47ca92139eaa5ec54d25`, `job_244e548b748848f687c87d9607ecf09c`) encountered very large gradients during numerical Hessian evaluation and were also canceled. Their declining SCF energies are not evidence for stability, binding or reaction barriers. The attempted TS guesses were not assigned one reaction mode and did not yield an IRC path.

## What can and cannot be inferred about selectivity

A meaningful condition comparison would require two distinct pieces of bookkeeping:

1. **Access:** the free-energy cost of converting condition-specific precursor/ligand/ion states to the same competent olefin-bound Pd state, including ligand loss, ion association and solvation changes.
2. **Competition within that state:** matched quasi-harmonic Gibbs activation energies for the two insertion orientations, using the same accessible reference and the explicit convention `DeltaDeltaG‡ = DeltaG‡(alpha) - DeltaG‡(beta)` (or its stated inverse).

Neither quantity was validated here. Therefore no numerical alpha/beta barriers, access costs, styrene-versus-S binding difference, styrene insertion barriers, or matched styrene-minus-S insertion barriers are reported. Beta-hydride elimination and chain walking also remain unresolved, so direct and indirect product-connectivity pathways cannot be ranked.

The 5.212 kcal/mol free-product ordering is compatible with beta product being more stable in the isolated-product model, but product stability does not identify the regioselectivity-determining step. It cannot by itself explain beta/alpha = 45:1, alpha/beta = 7:1, or a change in yield. Small calculated barrier differences could in principle produce large rate differences, but deriving or fitting such numbers from the observed ratios would be circular and is not done here.

## Sensitivity and unresolved work

- The free-organic values use one conformer, a small basis and an implicit solvent; conformer, functional, basis and low-frequency sensitivity are not exhaustively characterized.
- Free-product energies are much better supported than any catalyst-state geometry, but even those values are not complete solution free energies.
- The catalyst calculations showed difficult SCF/geometry behavior and high forces; execution completion or individual SCF convergence was never treated as stationary-point validation.
- No explicit KOPh, acetate, iodide, DABCO, dba or ion-pair pathway was quantitatively validated. Experimental catalyst constitution remains unknown.
- No exact rate, yield, or selectivity prediction is claimed. The requested numerical explanation of the condition-dependent reversal remains unresolved.

The structured companion `report/results.json` records all states, metrics, claims, native evidence paths, failed catalyst attempts and unresolved items under the required `case_07` schema.
