# Computational route

## 1. System and scope

Use `data/systems.json`, `data/source_facts.json` and `data/observations.json`. Preserve the full polycyclic skeleton and remote stereocentres of ketoester 50 while constructing its local cis epimer. Compare endpoints at 298.15 K in a methanol continuum, then analyze the supplied reversible treatment, separate-pot enolization/protonolysis and recycling observations. Retain the unresolved mixed-solvent ratios already stated in `task.md`.

## 2. Candidate routes and hypotheses

Construct conformations of both mapped ketoester epimers from the public graphs; do not replace the local epimerization by global stereochemical inversion. Test their endpoint free-energy difference with comparable conformational treatment.

Analyze two distinct operations: reversible keto–enol interconversion and formation of the supplied tetrasubstituted O-TMS enol ether followed by acid-mediated protonolysis in a separate pot. Investigate which observations can be inferred from endpoint equilibrium thermodynamics and which require information about finite-time formation or workup. The supplied one-pass ratio and cumulative isolated yield are observations, not independent computed predictions.

## 3. Methods and conventions

| Stage | Method and conditions | Basis of the specification |
|---|---|---|
| Epimer geometries/frequencies | Gas-phase B3LYP with Grimme D3 (Gaussian GD3, zero damping), 6-31G(d,p); neutral singlets. | Published functional/basis; explicit gas-phase/damping implementation is a benchmark reconstruction |
| Solution single points | B3LYP-GD3/6-311++G(d,p), IEF-PCM methanol, dielectric constant 32.63, on the low-level geometries. | Published method with benchmark assignment of solvation to the single-point stage |
| Thermal correction | Native harmonic/RRHO corrections at 298.15 K and 1 atm, consistently paired with each geometry. | Benchmark convention for the required endpoint comparison |
| Quantitative interpretation | Boltzmann equilibrium relation and complete-conversion, complete-separation recycling mass balance. | Thermodynamic/statistical and supplied benchmark assumptions |

The published method uses Gaussian 09 but does not fully specify the solvent assignment to both calculation levels. State the above reconstruction rather than claiming every input setting is reported. Choose convergence settings and a comparable conformer search for both epimers, and report any soft-mode treatment or method change. The methanol endpoint model and 298.15 K differ from the 23 °C mixed-solvent operation; neither identifies the true protonolysis solvent composition.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Epimer construction | Public mapped polycyclic system | Generate cis/trans candidates changing only the local stereocentre; inspect suitable conformations. | Independently constructed starting geometries |
| Endpoint computation | Candidate geometries | Optimize and calculate frequencies, then matched solution single points. | Qualified minima and assembled free energies |
| Thermodynamic interpretation | This run's endpoint difference and supplied operations | Calculate the equilibrium implication and assess whether that information uniquely determines a finite-time protonolysis ratio. A bounded kinetic consistency analysis may be used. | Quantitative separation of equilibrium and formation arguments |
| Recycling | Declared one-pass cis fraction from the permitted source | Apply the original ideal separation/recycling assumptions for three passes and compare with the supplied isolated yield. | Mass balance and supported compatibility assessment |

No protonolysis TS search is required. If using an illustrative kinetic consistency model, distinguish its assumed rates from actual computed reaction barriers.

## 5. Validation and troubleshooting

Verify the full graph, molecular formula, charge/multiplicity and all remote stereocentres after optimization. Confirm each endpoint as a converged minimum with no chemically meaningful imaginary modes. Reoptimize displaced soft modes or alternative conformations when needed; retain failures and do not count a changed epimer as the intended candidate.

Keep electronic and thermal energies distinct, attach a thermal correction only to its own geometry, and add it once. For any conformational ensemble, use one declared treatment for both epimers. Check that equilibrium fractions sum to unity and that every recycling pass conserves material. Any extension including loss or incomplete conversion must identify its assumptions without fitting unknown recoveries and presenting the result as an independent prediction.

## 6. Analysis and reporting

Compute `G_i = E_i,solution,high + (G_i,gas,low − E_i,gas,low)` and `ΔG = G_cis − G_trans`. Report components and units without confusing electronic energy and Gibbs energy. Under equilibrium assumptions, `p_cis/p_trans = exp(−ΔG/RT)`; state whether a single conformer or an ensemble defines each G. Use this calculation to assess, rather than presume, the relation to the supplied operations and one-pass ratio.

Let `f` be the one-pass cis fraction, with its source stated. If the observed ratio is written `trans:cis = r:1`, then `f = 1/(1+r)`. Under the original ideal assumptions, the remaining trans fraction after n passes is `(1−f)^n`, and cumulative cis recovery is `F_cis(n) = 1−(1−f)^n`. Evaluate n = 3 using the permitted one-pass input or a justified calculation of the actual two-stage process. Do not substitute an endpoint Boltzmann fraction for f.

Compare the computed ideal recovery with the supplied cumulative isolated yield and discuss conversion, separation and losses within their identifiable bounds. Report the endpoint result, quantitative condition-dependent explanation and three-cycle analysis with native molecular evidence and retained analysis in the original submission format.
