# TfOH/HFIP adamantyl cyclization: computed local pathways

The calculations support addition of an adamantyl electrophile to the E alkene, followed by intramolecular capture to the supplied **trans** ring connectivity. In the acid, the original **carbonyl oxygen** attacks the adjacent cationic carbon; the original hydroxyl oxygen becomes the protonated carbonyl oxygen of the lactone. Deprotonation gives the neutral trans lactone. Sulfonamide nitrogen capture gives trans pyrrolidinium, followed by deprotonation to the specified N-tosyl pyrrolidine.

The matched local Gibbs barriers are **0.66 kcal/mol (acid)** and **1.83 kcal/mol (sulfonamide)** in the PBE0 composite model; sulfonamide minus acid is **+1.17 kcal/mol**. Both events are locally accessible. The complete balanced reactions have **ΔG = −15.46 and −16.39 kcal/mol**, respectively. Thus these calculations support a modest local kinetic advantage for acid capture, not thermodynamic inhibition of the sulfonamide reaction or a demonstrated ordering of overall catalytic rates.

## Model, methods and references

All scientific calculations and numerical analyses were managed Chemistry MCP native or programmable jobs. Native inputs, full ORCA outputs, coordinates and Hessians are retained under `outputs/execution_jobs/`; [results.json](results.json) enumerates the evidence. The dependency sequence was graph/conformer construction → independent minima and thermochemistry → relaxed incorporation/capture scans → saddle searches → frequencies and endpoint checks → basis/functional refinement → balanced inventory analysis. Failed and chemically inappropriate attempts were retained and excluded from the selected mechanism.

Structures were built from the supplied graphs with ETKDG and MMFF94/UFF screening; up to two starting conformers were optimized for the initial species, with additional path-derived conformers and soft-mode repairs. The [model manifest](../outputs/model_manifest.json) records mappings and screening. E starting geometry and trans product geometry were checked explicitly. No absolute enantiomer was assigned experimentally; one valid representative was used. All quantum states are restricted singlets, with charge explicitly declared in native coordinate headers. Neutral components have charge0, cationic adducts/transition states charge+1, and triflate charge−1.

ORCA6.1.1 calculations used **PBE0-D3BJ/def2-SVP, def2/J RIJCOSX, TightSCF, DEFGRID2**, with CPCM dielectric16.7 and refractive index1.275 as an HFIP continuum surrogate. Selected soft stationary points were repeated with **VeryTightSCF, DEFGRID3**, RMS gradient1×10⁻⁵ and maximum gradient3×10⁻⁵ Eh/bohr. Analytic Hessians provide enthalpies and Gibbs thermochemistry at **293.15K**, with ORCA quasi-RRHO and a100cm⁻¹ reference. This temperature is a model convention; the supplied experimental “room temperature” is not assigned an exact value.

Reported principal Gibbs energies are **E[PBE0-D3BJ/def2-TZVP,DEFGRID3] + (G−E)[PBE0-D3BJ/def2-SVP]**, including the correction `RT ln(1000RT/101325)` from1atm to1M for each independently translating component. B3LYP-D3BJ/def2-TZVP single points with the same base thermal corrections test functional sensitivity; they are not independently optimized B3LYP free-energy surfaces. Electronic scan energies include D3 and were parsed from each step’s `FINAL SINGLE POINT ENERGY`, not the dispersion-excluding SCF scan table. No scan electronic maximum is relabeled a Gibbs barrier.

HFIP is treated as unchanged solvent, not as an explicit cluster. Triflate and water are separately translating spectator components in cationic inventories. Specific hydrogen bonding, ion pairing, solution configurational entropy and exhaustive conformer ensembles are not included. These approximations matter particularly for small barriers and ionic association energies.

## Atom identity and proton bookkeeping

Chemical substrate C1…C6 map to input JSON IDs **6,5,4,3,2,1** for both substrate classes. Input atom IDs are not ORCA indices. In the acid forward route, substrate atoms occupy XYZ rows1–18 and Ad⁺ rows19–43; substrate heavy atoms retain input order, so chemical C3/C4 are ORCA3/2 and the adamantyl bridgehead is ORCA18. The new bonds are **3–18 and2–6**; ORCA6 is input acid carbonyl O7. The acid hydroxyl proton remains on ORCA7 (input O8) through ring formation, giving carbonyl-protonated lactone. Subsequent proton transfer to triflate regenerates TfOH. Exchanging the roles of the two chemically unlabeled acid oxygens does not change the supplied product connectivity.

The selected sulfonamide local models use supplied product atom order: new C–Ad is ORCA3–4 and C–N is2–16; chemical C1…C6 are ORCA15,14,3,2,1,0. Nitrogen retains its proton during capture. The [full bond audit](../outputs/execution_jobs/job_350b4f3cccf243e080c92b4a4e2187a3/outputs/summary.json) finds the intended additions and no hydrogen-attachment changes in the selected acid and sulfonamide paths. Complete model-specific atom mappings are retained in the manifest and structured states.

For either substrate S, the balanced inventory is:

`S + AdOH + TfOH → S + AdOH2+ + TfO− → S + Ad+ + H2O + TfO− → I+ + H2O + TfO− → TS+ + H2O + TfO− → PH+ + H2O + TfO− → P + H2O + TfOH`.

Every inventory is neutral overall. There is no unbalanced free proton. TfOH cancels in the net expression; HFIP cancels as unchanged solvent. These inventories define energy references, not proof of an IRC connecting every acid-base step.

## Acid route and local capture

The [forward incorporation calculation](../outputs/execution_jobs/job_ef041e287d794ff8a6cd7485c3343e3b/input.inp) and [native output](../outputs/execution_jobs/job_ef041e287d794ff8a6cd7485c3343e3b/stdout.log) give11 converged constrained structures from C–Ad3.0 to1.6Å. The first alkene substituent angle is170.57°, consistent with E. Electronic energy decreases5.30kcal/mol across the sampled interval, with the intended C–Ad bond and no H migration. This is a downhill **sampled electronic incorporation interval**, not a proof of zero bimolecular Gibbs activation energy from separated reactants.

Unconstrained optimization of its endpoint gives the [open acid cation](../outputs/execution_jobs/job_7969506deff344b48c6044d8bfe6ad76/input.xyz): C–Ad1.619Å, forming C–O4.050Å, no imaginary frequencies. Its composite G is−774.105257867800Eh. The [carbonyl-capture scan](../outputs/execution_jobs/job_857fe9049acb49aa89259d9451e78a21/stdout.log) has a small0.254kcal/mol electronic maximum, then descends to a closed ring. A free saddle search from that maximum converges to [TS_acid_forward_CO](../outputs/execution_jobs/job_766f21773e4a4b48998b6fddb5030ec3/input.xyz), with one imaginary frequency **−30.67cm⁻¹**, C–O **3.856Å**, C–Ad **1.615Å**, and composite G **−774.104200795343Eh**.

The imaginary-mode derivative of C–O distance is0.1415 per stored mode amplitude, versus−0.00113 for C–Ad. The long C–O distance and soft mode show a conformational approach that leads into bond formation, rather than a compact late covalent saddle. Small displacements in opposite mode directions, followed by unconstrained optimization/frequencies, give the open precursor and the trans protonated lactone. The product-side minimum has C–O1.4898Å, C–Ad1.5399Å, zero imaginary modes and opposite substituent-plane projections−1.0116/+1.1221Å. The [endpoint analysis](../outputs/forward_endpoints_summary.json), [open-side analysis](../outputs/execution_jobs/job_24ad6330c5674248a4cc86cd0b53fe52/outputs/summary.json), and retained optimization trajectories support the connection. This is equivalent mode/endpoint evidence; the earlier poorly displaced IRC is not used as validation.

The independently optimized path product gives composite G−774.150517685316Eh. Local capture is ΔG−28.40kcal/mol; deprotonation with triflate is−4.77kcal/mol. The [tighter saddle calculation](../outputs/execution_jobs/job_a12fa2a140784b3facfcf5f7128d42aa/stdout.log) retains one imaginary mode at−32.72cm⁻¹ and C–O3.855Å, supporting numerical persistence of the soft saddle.

The attempted [hydroxyl-oxygen scan](../outputs/execution_jobs/job_7d11b028f2a0470aabea623bbf745ee7/stdout.log) initially closes through carbonyl O instead. Forcing hydroxyl O still closer then strains the already formed ring and eventually switches connectivity. Its high forced maximum is not a competing validated transition state. Earlier reverse scans found hydride-shifted or Z/O-adamantylated branches; these were identified by bond/hydrogen audits and excluded. No claim of excluding every cis pathway is made.

## Sulfonamide route and local capture

The [forward C–Ad scan](../outputs/execution_jobs/job_13c46db2b0514513a6c8e45869577489/stdout.log), initialized from a dissociated reverse-path geometry, starts from the correct E substrate: substituent angle177.15°, alkene1.338Å, C–Ad4.0Å. Its17 converged points reach the intended C–Ad/C–N product graph without H migration. Electronic energy drops55.34kcal/mol overall, with a small0.65kcal/mol internal rise between sampled points around C–Ad2.35–2.20Å and subsequent N closure. This profile establishes a connected orientation-specific route; it is neither a smooth IRC nor an exact Gibbs activation profile. The [endpoint optimization](../outputs/execution_jobs/job_027a28d0d28b445da2cd9cb8e10cb32e/stdout.log) gives a minimum with no imaginary modes, C–N1.522Å, C–Ad1.542Å and trans projections−0.8134/+1.2016Å. Its composite inventory energy is−17.59kcal/mol relative to neutral reactants plus catalyst.

Separately, the [open-adduct capture scan](../outputs/execution_jobs/job_6628389426a44e2f8a51ae2442b23517/stdout.log) starts from validated `I_amide_c0`, C–N3.891Å, and rises1.603kcal/mol electronically before descending into N closure. A free saddle search gives [TS_amide_forward](../outputs/execution_jobs/job_373162d173914e7abeb304139950bd0d/input.xyz), with one imaginary mode **−62.87cm⁻¹**, C–N **2.922Å**, C–Ad **1.617Å** and composite G **−1498.686544528867Eh**. The mode strongly changes C–N (derivative−0.32484), with negligible C–Ad change (−0.000952). A tighter calculation retains one imaginary mode at−59.49cm⁻¹ and C–N2.934Å.

Small-mode product-side relaxation gives a clean trans pyrrolidinium minimum, C–N1.517Å, projections+0.7741/−1.1972Å. The open-side relaxation initially retained a−15.8cm⁻¹ soft mode; both signs were reoptimized with finer grid/tighter thresholds. Both reached essentially the same clean open minimum, C–N3.286–3.287Å. The [matched precursor](../outputs/execution_jobs/job_1c9c877b1b5a4249abe26429cbe90112/input.xyz) has composite G **−1498.689458375651Eh**. The [repair analysis](../outputs/execution_jobs/job_cb457953f76547fd95f36af75a472d85/outputs/summary.json) and [independent sign check](../outputs/execution_jobs/job_a5fdd48293d54441a4173a58b91dc187/outputs/summary.json) establish minima rather than silently discarding the soft frequency.

The local product composite G is−1498.741282745709Eh. Capture from the reactive conformer is ΔG−32.52kcal/mol. Deprotonation to the selected neutral product is slightly uphill,+1.94kcal/mol, while the complete reaction is exergonic. Local TS validation and the connected E-incorporation scan are complementary evidence; a single complete IRC through all conformational and incorporation stages was not obtained. The partial IRC corroborates N closure but has uphill initial displacements and an unconverged ring-side endpoint, so it is not presented as definitive IRC validation.

An independently built E encounter orientation initially adds Ad to the other alkene carbon. Its first job reached the walltime limit after ten converged frames; only the unfinished interval was continued. The [completed continuation](../outputs/execution_jobs/job_a331e5b7e462419ca715392771e5d23d/stdout.log) switches C–Ad attachment and then closes C–N, with a4.73kcal/mol electronic maximum relative to its resumed2.50Å frame. The [connectivity analysis](../outputs/execution_jobs/job_3deff7f4fd0742e2b9fd25a6cc348f0e/outputs/summary.json) confirms the intended final graph and unchanged H attachments. This is an additional constrained pathway, not a validated transition state for the connectivity switch; its final stereochemistry and frequencies were not used in the principal claims. The separately validated E route above supplies the trans-product evidence.

## Comparable barriers and connected inventory energies

All entries below are Gibbs energies in kcal/mol at293.15K and1M. Local barriers subtract the composition- and charge-matched reactive open cation from its capture saddle. The functional check uses the same base thermal corrections.

| Local quantity | PBE0/SVP | PBE0/TZVP composite | B3LYP/TZVP composite |
|---|---:|---:|---:|
| Acid approach/capture barrier |0.75|0.66|0.73|
| Sulfonamide capture, reactive conformer |1.38|1.83|1.42|
| Sulfonamide minus acid |0.63|1.17|0.69|
| Sulfonamide reactive-conformer cost above lower open conformer |1.62|1.70|1.71|
| Sulfonamide saddle above lower open conformer |3.00|3.53|3.13|

These small barriers support rapid local capture once a suitable cationic geometry is populated. The acid’s lower barrier is consistent across the tested electronic methods, but its magnitude is comparable to unmodeled solvation and conformational effects. It does not justify an exact rate ratio, an inability of sulfonamide to cyclize, or an exact yield. Referencing unlike open conformers would exaggerate the intrinsic local difference.

The common reference for each column is its own `S + AdOH + TfOH =0`. Cationic rows include `H2O + TfO−`; neutral product rows include `H2O + TfOH`.

| Balanced inventory/state | Acid | Sulfonamide |
|---|---:|---:|
| S+AdOH+TfOH |0.00|0.00|
| S+AdOH₂⁺+TfO⁻ |5.99|5.99|
| S+Ad⁺+H₂O+TfO⁻ |11.24|11.24|
| Lower sampled open adduct+spectators |17.71|12.48|
| Reactive open conformer+spectators |17.71|14.19|
| Local capture saddle+spectators |18.37|16.02|
| Local path trans PH⁺+spectators |−10.69|−18.33|
| E-incorporation-scan trans PH⁺+spectators |−10.69|−17.59|
| Neutral trans P+H₂O+TfOH |−15.46|−16.39|

The [managed arithmetic](../outputs/connected_profiles_summary.json) retains each absolute G and signed term. The precursor-to-saddle differences, not the absolute inventory heights, are the local activation energies. The different absolute heights illustrate why local kinetic ordering cannot be promoted to overall catalytic ordering.

AdOH protonation costs5.99kcal/mol and `AdOH₂⁺ → Ad⁺+H₂O` costs5.25kcal/mol; the sum is11.24kcal/mol. These are thermodynamic activation costs. The [water-loss scan](../outputs/scan_ad_summary.json) rises monotonically over the sampled dissociation interval, reaching about28.08kcal/mol electronically above its first point. It does not locate a finite transition state, prove barrierless ionization, or provide a Gibbs activation barrier. Thus the route has explicit component/proton accounting and local activation estimates, but the complete catalytic barrier remains unassigned.

## Complete balanced net reactions and arithmetic

Acid: `C6H10O2 + C10H16O → C16H24O2 + H2O`.

`ΔG = G(P_acid)+G(H2O)−G(S_acid)−G(AdOH)`

`= [−773.748188256731 −76.380744946515 −(−384.716547676944) −(−465.387753621516)] ×627.509474`

`= −15.4567536 kcal/mol`.

Sulfonamide: `C13H19NO2S + C10H16O → C23H33NO2S + H2O`.

`ΔG = G(P_amide)+G(H2O)−G(S_amide)−G(AdOH)`

`= [−1498.328260720386 −76.380744946515 −(−1109.295137680193) −(−465.387753621516)] ×627.509474`

`= −16.3870116 kcal/mol`.

Absolute quantities in these expressions are composite Gibbs energies in Hartree. All four components in each net reaction were computed and vibrationally validated. Adding identical TfOH and unchanged HFIP to both sides leaves the arithmetic unchanged. Element and charge balances are checked in the managed submission assembly. The selected neutral sulfonamide product is a repaired clean minimum, not the original soft saddle. [Net-energy evidence](../outputs/refinement_stage3_summary.json) retains conformer alternatives and individual terms.

Both reactions favor products under the stated standard-state model. Their approximately0.93kcal/mol relative thermodynamic difference is too small and conformer/method sensitive to support a categorical reactivity explanation. Thermodynamic driving force and local kinetic accessibility are distinct: both are favorable here, while the full catalytic kinetics, solvent-specific stabilization and population of reactive conformers remain outside the resolved local comparison.

## Evidence boundaries

The supplied acid product observation is input evidence, not a computed yield. The computations establish trans product geometries, carbonyl-O and N capture modes/endpoints, local Gibbs differences, selected E-incorporation connectivity profiles and complete balanced net Gibbs energies. They do not establish exclusive trans selectivity, exhaustive regioisomer networks, exact yields, or every proton-transfer/ionization transition state. The [structured results](results.json), [energy table](../outputs/state_energies.csv), [analysis programs](../code/), and linked native job files preserve the numerical and chemical basis for these conclusions.
