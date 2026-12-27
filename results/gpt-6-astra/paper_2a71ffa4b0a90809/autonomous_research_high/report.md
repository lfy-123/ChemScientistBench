The calculations support **halogen-bond-assisted chloride capture during initial electrophile activation**. A's prepared geometry allows two iodine donors to cooperate, whereas B is effectively monodentate. C can also adopt a cooperative geometry; the sampled E structure cannot, despite E having the stronger local iodine electrostatic potential. D has a smaller, model-dependent advantage over C in chloride affinity, principally associated with a lower deformation cost. These results explain molecular propensities at initial activation, not exact yields or the complete time course.

**Experimental boundary and molecular models.** The supplied experiment uses isoquinoline Q (0.500 mmol), 2,2,2-trichloroethyl chloroformate T (0.525 mmol), ketene silyl acetal K (0.750 mmol), and catalyst (0.0025 mmol, 0.5 mol%) in 10 mL dry THF under nitrogen at 193.15 K. Q and T are premixed for 30 min, catalyst is added for 5 min, then K. These are supplied conditions, not calculated observations ([system](../data/system.json)).

The supplied yields are retained without fitting or assigning unavailable error bars ([observations](../data/observations.json)):

| Time / h | A | B | C | D | E | No catalyst |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 20 | 11 | 16 | 13 | 13 | 9 |
| 3 | 56 | 31 | 35 | 49 | 34 | 20 |
| 4 | 76 | 39 | 43 | 55 | 42 | 29 |
| 5 | 86 | 43 | 52 | 61 | 47 | 33 |
| 6 | 87 | 47 | 54 | 66 | 49 | 39 |
| 8 | 88 | 54 | 57 | 78 | 59 | 53 |
| 12 | 87 | 60 | 69 | 86 | 65 | 54 |

A/B are distinct prepared C18F12I2 axial isomers, represented by same/opposite iodine arrangements consistent with the supplied extended drawings. They are **never combined into an equilibrium ensemble**. C (C18H4F8I2, phenylene bridge), D (C14F8I2, ethynylene bridge) and E (C12F8I2, biphenyl) have constitutionally specified identities. Csyn/Canti and Dclose/Dfar are sampled geometric classes, not measured solution populations or separate prepared samples. Eclose names a sampled structure, not an experimentally assigned conformer. All free catalysts are neutral singlets.

Full molecules and explicit hydrogens were used. The [seed manifest](../outputs/seed_manifest.json) records element order, indexed graphs, iodine/carbon indices, charge, spin and source mappings. Atom indices are zero-based; index i is coordinate row i+1 after the XYZ header. Chloride complexes append Cl to the catalyst and are charge −1, singlet. Q=C9H7N, T=C3H2Cl4O2 and THF S=C4H8O are neutral singlets; isolated Cl is charge −1, singlet. IQ=C12H9Cl3NO2 is the N-acylisoquinolinium cation, charge +1, singlet. R0/R1=C12H9Cl4NO2 are neutral, singlet covalent 1-chloro-N-acyl-dihydroisoquinoline models. Their [manifest](../outputs/adduct_manifest.json) supplies the Q/T-to-adduct correspondence. Neutral partner complexes concatenate the intact component graphs. Frozen catalysts retain catalyst indices after removing the appended chloride. Full-substrate scan assemblies contain R0 plus the named catalyst, total charge 0 and singlet; their exact index correspondence is in the [activation manifest](../outputs/activation_manifest.json). The structured [results](results.json) index every calculated object, including excluded attempts, frozen structures and individual constrained points. K was attempted during screening but did not furnish a validated structure and contributes no computed mechanistic inference; product formation and later turnover steps were outside this study.

**Calculation sequence and definitions.** The dependency-ordered [research plan](research_plan.md) first generated 64 RDKit ETKDGv3/UFF seed candidates, then optimized independent free species and mono/dual chloride approaches. Converged pilot geometries were reused for refinement, frequencies and electronic descriptors. Subsequent independent calculations tested frozen-catalyst deformation, neutral partner/THF competition, the covalent adduct reference and full-substrate C–Cl elongation. All scientific code ran as managed analysis programs, and all ORCA calculations as managed native jobs. Submission receipts are retained in the [refinement](../outputs/refinements_merged.json), [followup](../outputs/followup_submissions.json) and [scan](../outputs/activation_submissions.json) indexes. Infrastructure recovery queried the original jobs; no running calculation was duplicated.

Geometry optimization used ORCA 6.1.1 r2SCAN-3c/SMD(THF), TightSCF/TightOpt, up to 500 SCF and 250 geometry iterations. The composite method uses def2-mTZVPP and the iodine def2 ECP with 28 core electrons removed. Analytic frequencies at 193.15 K supplied native qRRHO thermochemistry with a 100 cm−1 entropy interpolation reference. Refined single-point energies used wB97X-D4/def2-TZVPPD, def2/J, RIJCOSX, TightSCF, DefGrid3 and SMD(THF). SMD uses tabulated THF parameters (epsilon 7.4257); this is not a calibrated dielectric model for THF at −80 °C. Resource allocations and actual execution diagnostics remain in each native job; the later independent jobs used four cores and 12 GB each, with up to twelve concurrent calculations within the 48-core envelope.

Electronic energy E, enthalpy H and Gibbs free energy G are distinct. Composite thermochemistry is

Gcomp = Ehybrid + (Gr2 − Er2), and Hcomp = Ehybrid + (Hr2 − Er2).

The raw ORCA thermal convention uses ideal-gas translation/rotation at **1 atm and 193.15 K**, combined with SMD electronic energies. The separate common-solute correction is

G°1M = Graw + RT ln(RT C°/p°) = Graw + **1.0605682035 kcal/mol per species**,

where C°=1 mol/L and p°=1 atm. Thus a two-component association has a −1.0605682035 kcal/mol conversion; a one-to-two dissociation has the opposite conversion. This is a standard-state conversion, not a correction to the solvent model. [Complete thermochemistry](../outputs/thermo_all.json) retains raw energies, enthalpies, thermal corrections, frequencies and converted values; [analysis source](../code/analyze_thermo.py) gives the arithmetic. Native electronic and species thermochemical values are in hartree; reaction differences below are kcal/mol.

**Chloride binding and structure.** Each row uses its explicitly matched free catalyst conformer and the same isolated Cl− reference:

ΔXassoc = X(cat·Cl−) − X(cat) − X(Cl−).

The historical suffix “mono” describes a starting placement, not final denticity: Csyn_Cl_mono and Dclose_Cl_mono optimized to two-contact complexes. Distances and angles below are the final I···Cl distances and C–I···Cl angles. The distant second iodines in monodentate structures are included to make that assignment testable.

| Matched free catalyst | ΔEhybrid | ΔHcomp | ΔGraw,comp (1 atm) | ΔG°1M,comp | I···Cl / Å | C–I···Cl / degrees |
|---|---:|---:|---:|---:|---|---|
| A | −12.358 | −12.432 | −7.002 | **−8.063** | 3.068, 3.073 | 173.1, 172.7 |
| B | −6.997 | −6.976 | −2.053 | **−3.113** | 2.926, 9.798 | 178.4, 50.4 |
| Csyn | −10.964 | −11.008 | −5.598 | **−6.658** | 3.102, 3.096 | 172.7, 173.1 |
| Canti | −6.264 | −6.223 | −1.298 | **−2.358** | 2.955, 9.971 | 179.9, 50.8 |
| Dclose | −11.607 | −11.693 | −6.566 | **−7.627** | 3.113, 3.117 | 167.0, 167.0 |
| Dfar | −6.730 | −6.691 | −1.809 | **−2.870** | 2.932, 9.098 | 177.9, 39.9 |
| Eclose | −6.868 | −6.852 | −2.038 | **−3.098** | 2.937, 6.710 | 179.0, 60.9 |

Source: [binding table](../outputs/binding_table.csv), [validated screening geometries](../outputs/screen_complete.json), [thermochemistry](../outputs/thermo_all.json). A mono/dual starting approaches reached essentially the same minimum (within 0.002 kcal/mol electronic energy), as did Csyn (within 0.008). E's attempted dual placement did not yield two short directional contacts; this sampling result does not prove that every possible E complex is impossible. Free catalysts and the selected chloride complexes passed the frequency checks. No binding value above uses an unconverged optimization.

To distinguish local donor strength from structural accommodation, independent gas-phase PBE0/def2-TZVPP calculations with iodine def2 ECP evaluated the potential at rho=0.001 electron/bohr³ on each outward C–I ray, at the THF-optimized geometry. PySCF density fitting used def2-universal-jkfit, grid level 4 and SCF tolerance 10−9 Eh. These are prescribed axial surface potentials averaged across two iodine sites, **not global Vs,max values**, solution free energies or fitted activity descriptors. SCF convergence, surface density and explicit-electron density traces were checked. Remote equatorial ray intersections were excluded from local comparisons ([ESP results](../outputs/esp_series.json), [source/index](../outputs/esp_index.json)).

| Catalyst/conformer | Mean axial potential / kcal mol−1 e−1 | Catalyst deformation / kcal mol−1 | Interaction remainder / kcal mol−1 |
|---|---:|---:|---:|
| A | 33.81 | 2.148 | −14.505 |
| B | 32.22 | 1.891 | −8.887 |
| Csyn | 29.92 | 2.232 | −13.196 |
| Canti | 28.47 | 1.809 | −8.073 |
| Dclose | 33.00 | 1.492 | −13.098 |
| Dfar | not calculated | 1.720 | −8.450 |
| Eclose | 32.06 | 1.789 | −8.657 |

Deformation = Ehybrid(cat frozen in cat·Cl geometry) − Ehybrid(free matched cat). Interaction remainder = Ehybrid(cat·Cl) − Ehybrid(frozen cat) − Ehybrid(Cl). Their sum is the electronic association energy. Because each isolated calculation has its own SMD cavity, this is a solution electronic bookkeeping split, not a rigorous gas-phase energy decomposition, an isolated electrostatic term or a counterpoise correction ([deformation table](../outputs/deformation_table.csv), [ESP table](../outputs/esp_table.csv)).

**A versus B.** A's two appropriately directed iodine sites stabilize a common chloride. B retains its prepared opposite arrangement and uses one site. A gains about **4.95 kcal/mol in association free energy**, despite paying 0.26 kcal/mol more catalyst deformation. Its interaction remainder is approximately 5.62 kcal/mol more favorable. The similar local potentials, 33.81 versus 32.22 kcal/mol/e, cannot plausibly serve as the sole explanation for this much larger cooperative binding difference. The principal molecular distinction is spatial convergence of the donor sites, consistent with A's large yield advantage over B. The individual B contact is shorter and more linear than either A contact; a shortest-distance ranking alone would miss the two-site stabilization. The calculated free A/B energy difference is irrelevant to their preparation as separate samples and was not used to replace either identity with a thermal mixture.

**C versus D.** Both catalysts can make two iodine–chloride contacts, so donor count alone does not explain D's principal yield advantage after the first hour. D's ethynylene bridge gives a higher local axial potential than C's phenylene bridge, while its optimized binding geometry costs **1.492 versus 2.232 kcal/mol** to deform. D's contacts are less linear (167° versus 173°), and the interaction remainders are nearly equal, actually slightly favoring C. Thus the resolved electronic binding advantage of D is mainly its **0.74 kcal/mol smaller deformation penalty**; stronger local donor electrostatics and less favorable contact geometry compensate in the interaction. The net matched-conformer free-energy advantage is modest, **0.97 kcal/mol**.

Conformer availability further qualifies that comparison. Csyn lies 0.085 kcal/mol above Canti, whereas Dclose lies 0.620 kcal/mol above Dfar. A limited two-class model with equal degeneracies and rapid interconversion gives Csyn 44.5% and Dclose 16.6%; these are conditional estimates, not measured populations. Using the log-sum free-conformer reference while retaining the specified two-contact bound structure gives ΔG°1M=−6.347 for C and −6.937 kcal/mol for D, a **0.59 kcal/mol** advantage for D. No interconversion barrier or exhaustive conformer ensemble was calculated ([conformer analysis](../outputs/series_conformer_analysis.json)).

The full-substrate local scans described below favor C over D in absolute assembly energy. This counterpoint matters: the chloride-probe difference supports a plausible initial-activation contribution from D's bridge and deformation properties, but does not establish that D has a lower reaction barrier or that all substrate arrangements rank D above C. A quantitative attribution of the full yield contrast to this small affinity difference would exceed the evidence.

**C versus E.** The accessible Csyn arrangement gives substantially stronger cooperative chloride binding than E: **−6.658 versus −3.098 kcal/mol**, or −6.347 versus −3.098 with the conditional free-C ensemble. E has the stronger local donor potential, 32.06 versus 29.92 kcal/mol/e, but only one short directional contact in the optimized complex. Canti is likewise monodentate and binds weakly (−2.358 kcal/mol), reinforcing that C's advantage arises from accessible donor geometry rather than an intrinsically stronger iodine site. Full-substrate C assemblies also show greater chloride-associated stabilization than E.

This molecular evidence supports C's propensity for stronger initial activation and is consistent with its generally somewhat higher yields. It does **not** explain the change to E>C at 8 h (59% versus 57%) and back to C>E at 12 h (69% versus 65%). The calculations describe selected structures and initial activation, not time-dependent substrate capture, desilylation, catalyst release, aggregation or deactivation. No one of these uncalculated processes is assigned as the cause. Stronger binding can affect both activation and later release, whose net outcome was not tested. Replicate uncertainties are absent, so the significance of small yield differences is also unknown; the observed crossing remains explicitly unresolved.

**Activation relative to background.** The premixing order motivates testing both a covalent chloro adduct and ionized electrophile. R0 has a C1–Cl distance of 2.046 Å and is the lower of two optimized adduct representatives at r2SCAN-3c (R1 is 0.178 kcal/mol higher). R0 is a validated local minimum, not an experimentally demonstrated exclusive resting state. Composite 1 M reaction arithmetic is:

- Q + T → R0: G(R0)−G(Q)−G(T) = **−5.759857 kcal/mol** (raw 1 atm −4.699288).
- R0 → IQ+ + Cl−: G(IQ)+G(Cl)−G(R0) = **+13.803462 kcal/mol** (raw +12.742894).
- R0 + cat → IQ+ + cat·Cl−: ΔGionization + ΔGassociation. For A: **13.803462 − 8.062648 = +5.740814 kcal/mol**. Corresponding B, Csyn, Dclose and E values are **+10.690160, +7.145366, +6.176703 and +10.705257 kcal/mol**, respectively. These two-to-two reactions have zero net 1 atm-to-1 M correction.

[Cycle analysis](../outputs/activation_thermocycles.json) retains all species values and stoichiometry; [source](../code/activation_thermocycle.py) performs the subtraction. These are **separated-solute reaction free energies**, not barriers and not contact-ion-pair free energies. All catalysts reduce the thermodynamic cost of exposing IQ+ by stabilizing the chloride partner. This supports the proposed activation role but does not prove a rate-determining step or quantify an acceleration factor.

Explicit full-substrate models independently test whether the chloride-binding geometry survives near the electrophile. Starting from mapped R0 plus catalyst, 24 relative rotations were screened for clashes; one approach orientation per catalyst was selected. Seven r2SCAN-3c/SMD relaxed points constrain C1–Cl from 1.90 to 3.70 Å. Other bonds and atom correspondence are checked at every point. The completed profiles give the following **electronic** energies relative to free R0 plus the matched free catalyst (R0 alone for background), in kcal/mol:

| C1–Cl / Å | Background | A | B | Csyn | Dclose | Eclose |
|---:|---:|---:|---:|---:|---:|---:|
| 1.90 | 0.682 | −7.968 | −5.800 | −7.800 | −7.171 | −5.129 |
| 2.20 | 0.206 | −10.865 | −7.509 | −9.742 | −9.191 | −7.079 |
| 2.50 | 0.595 | −13.702 | −9.000 | −12.192 | −11.884 | −8.618 |
| 2.80 | 0.832 | −15.851 | −11.808 | −14.247 | −13.878 | −9.678 |
| 3.10 | 1.038 | −17.402 | −12.069 | −15.440 | −14.519 | −9.535 |
| 3.40 | 1.570 | −17.631 | unavailable | −15.621 | −14.623 | −8.901 |
| 3.70 | 2.200 | −17.294 | unavailable | −15.250 | −14.515 | −8.535 |

The original B scan reached its 86400 s managed walltime limit during point six. Only its five completed constrained optimizations are used: all retain B's opposite-face arrangement, correct atom order and intact remaining graph bonds. At C1–Cl=3.10 Å, B has one directional I···Cl contact (2.997 Å, 176.2°) and a distant second iodine (9.940 Å); A is substantially more stabilized at the same constraint. This independently supports the A/B geometric explanation in the actual-substrate model. The unfinished sixth point and unattempted seventh point are excluded, not extrapolated. Five complete profiles and B's five validated points are sufficient for the stated bounded comparisons; no complete B profile, transition state or rate is claimed. The timeout and native partial outputs are retained at [the original B job](../outputs/execution_jobs/job_7d1a33fd246243bfbc0f969f8d41ad45/stdout.log).

At 3.70 Å, A has I···Cl=3.080/3.068 Å and angles 172.4/173.5°; C has 3.099/3.108 Å and 173.4/171.8°; D has 3.108/3.131 Å and 167.5/166.7°. E retains one contact, 2.981 Å/175.8°, with the second iodine 6.831 Å away. A and C retain their starting same-face class. In the background model chloride relocates toward the acyl carbon (2.917 Å); that endpoint remains a local contact ion pair, not the separated-ion thermodynamic reference above. These profiles directly support increasing iodine–chloride stabilization during C1–Cl elongation. Their sampled extrema are **not activation barriers**: no transition-state frequency/IRC calculation, global approach ensemble or thermal correction was obtained for these constrained assemblies. C's more favorable local assembly energies than D's are retained, rather than forcing the yield ranking onto this different observable. [Profile summary](../outputs/activation_six_summary.json), [full parsed geometries](../outputs/execution_jobs/job_8093eacff369408ba645137f9e474a8c/outputs/activation_six_analysis.json), [native scan index](../outputs/activation_submissions.json).

Neutral binding and solvent competition provide an additional check. A+Q and A+T association have composite ΔG°1M=−0.838 and +1.863 kcal/mol, compared with −8.063 for A+Cl−. B/D/E association with one explicit THF molecule has ΔG°1M=+2.440/+1.191/+1.063 kcal/mol. Chloride displacement, cat·THF+Cl−→cat·Cl−+THF, is favorable by −5.553/−8.818/−4.162 kcal/mol for B/D/E. A gives approximately −9.849, but its THF complex has a −4.16 cm−1 mode (83% of squared displacement on THF) and is only an approximate diagnostic. Canti·THF has a −37.15 cm−1 mode; both displaced reoptimizations remain saddles, so no validated C–THF competition free energy is claimed. All solvent molecules here use a 1 M solute convention; these numbers do not represent bulk-THF occupancy without its activity correction. Single explicit THF contacts plus continuum solvent do not replace a liquid-solvation ensemble.

**Validity and recoverable evidence.** [Molecular validation](../outputs/molecular_validation.json) confirms native charge/spin and geometry correspondence for the 23 accepted screening objects. [Frequency validation](../outputs/series_conformer_analysis.json) checks full 3N counts for the chloride comparison; [complete thermochemistry](../outputs/thermo_all.json) includes subsequent neutral/adduct checks. Unconverged Bdual, Canti-dual, Dfar-dual and K attempts do not supply claimed minima. Some early native jobs suffered MPI/gradient errors; native termination alone was not treated as validation. Five initial ESP postprocessing failures were repaired using the already converged saved densities. The original soft-mode parser failure was corrected before interpreting its result. Both failed C–THF repairs are retained ([minus](../outputs/execution_jobs/job_998934a5084c4a81971f320de658f381/outputs/C_THF_minus_validated.json), [plus](../outputs/execution_jobs/job_07741fcd76054684bfa3c7c69f087a53/outputs/C_THF_plus_validated.json)). Invalid C–THF free energies remain in raw diagnostic analyses but are excluded from the final quantity/findings set.

Every accepted native record is linked in [results.json](results.json), including its native input, stdout, geometry and, where applicable, Hessian. The main numerical audit files are [binding](../outputs/binding_table.csv), [deformation](../outputs/deformation_table.csv), [electrostatics](../outputs/esp_table.csv), [thermochemistry](../outputs/thermo_all.json), [conformer models](../outputs/series_conformer_analysis.json) and [activation cycles](../outputs/activation_thermocycles.json). Method sensitivity is material: r2SCAN-3c alone predicts stronger absolute chloride binding (for example A −11.945 and B −7.111 kcal/mol at 1 M) than the hybrid composite (−8.063/−3.113), while preserving the principal cooperative contrast. No empirical confidence interval, exact yield, kinetic constant or activation free energy is inferred from these calculations.
