# case_08: Ni/PyBOX-promoted benzothiazole–bicyclobutane cycloaddition

## Scope and conclusion

This report distinguishes supplied observations from results calculated in this run. The supplied experiment is 75% NMR yield and 92.5:7.5 er at 25 °C in CHCl3, using 0.15 mmol A, 0.10 mmol B, 10 mol% Ni(OTf)2 and 12 mol% (S,S)-tert-butyl PyBOX for 12 h under N2. The supplied product leaves the absolute configuration at atom P27 undefined.

The calculations support a coordination model in which tridentate PyBOX, bidentate B and one triflate oxygen occupy the Ni coordination sphere, while A approaches that assembly. They also support two local bond-reorganization steps: (i) A6–B11 (P27–P11) bond formation coupled to B9–B11 opening, and (ii) A7–B9 (P19–P9) closure, with the B9–B10–B11 and B9–B18–B11 bridges retained. A singlet R-labelled first saddle and a triplet S-labelled closure saddle have reaction-mode and IRC evidence.

**A complete productive R pathway and a complete productive S pathway were not established on one spin surface with a common reference. Therefore no defensible full-path ΔG‡R, ΔG‡S, full-path ΔΔG‡, calculated er, or favored experimental P27 absolute configuration is reported.** Formal CIP labels on incomplete intermediates or on structures after imposing the supplied product graph are not substitutes for endpoint-validated enantiomer-forming pathways.

## Models, atom mapping and conventions

The full assembly contains Ni + ligand L + B + one OTf + A (106 atoms), total charge +1. Singlet (multiplicity 1) and triplet (multiplicity 3) calculations were kept separate. The initial coordination seed had Ni-donor distances L9 1.866, L16 1.844, L24 1.865, B8 1.862, B5 1.823 and OTf4 1.787 Å; this is a constructed coordination model, not proof of the speciation or catalyst resting state.

The supplied mapping gives A6→P27 and A7→P19; B atom numbers are retained in P. The required product changes are formation of A6–B11/P27–P11 and A7–B9/P19–P9 and cleavage of B9–B11. B9–B10–B11 and B9–B18–B11 remain bonded. A connectivity that instead breaks B10–B11 and retains B9–B11 is a different product and was excluded.

Geometries, relaxed scans, saddle searches, exact Hessians and EulerPC IRC calculations used GFN2-xTB with explicit charge and multiplicity. Single-point refinement used ORCA 6.1.1 r2SCAN-3c with CPCM(chloroform), on the xTB geometries. These are not DFT-optimized stationary points and the frequencies are not DFT frequencies.

GoodVibes 4.3.0 supplied 298.15 K thermochemistry at a 1 mol L−1 solution standard state: Grimme quasi-harmonic entropy and Head–Gordon enthalpy, each with a 100 cm−1 cutoff; frequency and ZPE scale factors 1.0; no symmetry correction; imaginary frequencies below 20 cm−1 inverted. The underlying xTB frequencies/electronic energies are gas-phase values, so the resulting Gibbs model is not a fully consistent solvent-phase treatment. The DFT-corrected Gibbs convention is

G_corr = E_DFT(CPCM chloroform) + (G_qh,xTB − E_xTB).

The conversion used is 1 Eh = 627.5094740631 kcal mol−1. All energy differences below use 298.15 K and the stated local states. Local barriers from different approach minima are not automatically a common-reference enantioselectivity comparison.

## Established local connectivity and validation

### Singlet, R-labelled first C–C bond formation

The targeted RSIRFO optimization converged at E_xTB = −180.48315759 Eh. The saddle has one significant imaginary mode at 589.5527i cm−1. At the TS, A6–B11 = 2.0536 Å, A7–B9 = 3.6908 Å and B9–B11 = 1.8219 Å. The normalized bond projections in that imaginary mode are A6–B11 −0.32628, A7–B9 +0.02195 and B9–B11 +0.21672: the dominant reaction motion is first C–C bond formation coupled to central-bond opening, not final closure.

IRC endpoint optimization gives an open approach minimum (A6–B11 = 3.0164 Å, B9–B11 = 1.6173 Å) and a C–C-bound/ring-opened intermediate (A6–B11 = 1.56165 Å, B9–B11 = 2.07761 Å, A7–B9 = 3.6610 Å). A repeated optimization of the other IRC end reproduced the C–C-bound minimum (unmapped-alignment RMSD 0.00185 Å). The C–C-bound endpoint has no significant imaginary frequency. Formal product-graph CIP at the TS is P9 S, P11 S, P27 R, but this labels the branch only; it does not prove productive final closure.

Relative to its **own open approach minimum**, the local first-step barriers are 44.6150 kcal mol−1 (xTB quasi-harmonic G) and 50.8593 kcal mol−1 (DFT-corrected quasi-harmonic G). The physically forward open-minimum → C–C-bound-intermediate free-energy changes are +20.0836 and +32.5584 kcal mol−1, respectively. The saved comparison program evaluated the reverse subtraction (intermediate minus open minimum), hence the negative values in its output; the signs above are corrected explicitly here without changing the underlying energies.

### Singlet, nominal S first step

The nominal S first saddle has A6–B11 = 1.7171 Å, A7–B9 = 3.8663 Å and B9–B11 = 2.1237 Å. Its large imaginary mode is 320.0554i cm−1, with residual imaginary values 17.8308i and 1.1735i cm−1. The forward endpoint has no significant imaginary frequencies and is C–C-bound/ring-opened (A6–B11 = 1.4882 Å, A7–B9 = 3.6912 Å, B9–B11 = 2.1198 Å).

The saved barrier calculation used this forward C–C-bound intermediate, rather than a distinct open approach minimum, as its reference. It therefore gives an **intermediate-to-TS reverse local barrier**, not a forward first-step activation barrier: 71.3043 kcal mol−1 (xTB qh-G) and 88.2076 kcal mol−1 (DFT-corrected). These numbers are retained as actual differences but must not be compared as forward barriers with the R open-minimum result.

For transparency, subtraction of the saved local differences gives ΔΔG_local = ΔG_local,S − ΔG_local,R = +26.6892 kcal mol−1 (xTB) and +37.3483 kcal mol−1 (DFT-corrected). These values mix different reference-state definitions and are **diagnostic only**; they are not enantioselectivity barriers and are not converted to er. The structural contrast is that the R TS is earlier along A6–B11 formation (2.0536 Å) than the nominal S TS (1.7171 Å), but the mismatched references and absent validated closures prevent a causal steric/electronic selectivity assignment.

### Triplet final closure

A triplet closure TS has one significant imaginary mode at 455.0808i cm−1. Its A7–B9 projection is +0.36349, versus +0.01294 for A6–B11 and +0.03227 for B9–B11. TS distances are A6–B11 = 1.5471 Å, A7–B9 = 1.8929 Å and B9–B11 = 2.0388 Å. IRC/optimized endpoints connect an open intermediate to a closed structure with A6–B11 = 1.5400 Å, A7–B9 = 1.5210 Å and B9–B11 = 2.0157 Å. B9–B10 = 1.5444, B10–B11 = 1.5482, B9–B18 = 1.5710 and B11–B18 = 1.5328 Å in that product, demonstrating retention of both required bridges. Formal product-graph CIP is P9 R, P11 R, P27 S.

The local triplet closure barrier from the optimized open endpoint is 22.3145 kcal mol−1 (xTB qh-G) and 25.9221 kcal mol−1 (DFT-corrected). The closed-minus-open DFT-corrected step free energy is +25.3969 kcal mol−1. This endergonic local closure is a property of the selected complex/model, not an experimental yield prediction. This validated triplet closure has not been connected to a validated triplet first-bond-forming saddle.

A newer triplet RSIRFO candidate converged at E_xTB = −180.55403137 Eh and has imaginary frequencies 894.2880i, 10.8013i and 0.0194i cm−1; its qh-G is −179.8410413144 Eh. No mapped mode assignment, IRC connectivity or DFT single point was completed for this candidate. It is consequently not used in any barrier or pathway conclusion.

## Comparison with supplied er

Under the simple assumption of two competing, rate-determining channels with a common reference and 100% kinetic control, the supplied 92.5:7.5 er corresponds to

G_major − G_minor = RT ln(0.925/0.075) = 1.4885032713 kcal mol−1

at 298.15 K (RT = 0.5924849497 kcal mol−1), with major minus minor explicitly positive. This is a conversion of a **supplied observation**, not a computed selectivity. The experimental major configuration is unknown. No calculated er or uncertainty interval is defensible because neither complete competing path nor a common-reference rate-determining TS pair was validated. The large local diagnostic differences above must not be described as disagreement with experiment: they do not measure the same quantity. No numerical uncertainty bound can be obtained from the present path coverage; model-form uncertainty additionally includes xTB stationary points, hybrid DFT/xTB thermochemistry, incomplete conformational/speciation sampling and the chosen low-frequency treatment.

## Rejected branches and unresolved questions

- The older R candidate (268.787i cm−1) did not progress to A6–B11 bond formation on IRC and was rejected; it is distinct from the validated 589.553i cm−1 saddle.
- A nominal S closure candidate had A7–B9 = 2.683 Å, only 30.006i and 4.363i cm−1 modes with negligible A7–B9 projections, and no meaningful closure along IRC. Refined S searches either failed to converge or produced only very small imaginary modes; none is a validated closure TS.
- R closure searches did not produce an endpoint-validated supplied-product path. One scan reached B10–B11 = 2.7349 Å while retaining B9–B11 = 1.5332 Å: wrong connectivity. Another targeted native search failed, and some S searches encountered xTB/parser failures. These outcomes were not replaced with guessed barriers.
- The old TS2 follows B10–B11 cleavage rather than the required B9–B11 cleavage and is excluded from R/S selectivity analysis.
- Complete productive singlet-R and singlet-S closure pathways, a spin-consistent common-reference R/S comparison, and the connection of the new triplet candidate to the validated triplet closure remain unresolved.
- Accordingly, the favored P27 absolute configuration, full-path ΔΔG‡, calculated er, quantitative experimental agreement and numerical uncertainty bounds remain unresolved.

All numerical values and paths referenced here are represented with explicit evidence IDs in `results.json`. Native inputs/outputs and mapped audit files are retained in the referenced workspace paths.
