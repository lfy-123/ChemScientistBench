# Adamantyl cyclization of the E acid and E sulfonamide

Both substrates have computed routes to the specified trans ring connectivity through C3–adamantyl bond formation and intramolecular capture at C4. **O-capture and N-capture are both facile in the local cation model**: their validated composite local activation Gibbs energies are **1.094 and 0.835 kcal/mol**, respectively. The corresponding connected open-adduct → protonated-ring reaction Gibbs energies are **−8.941 and −25.393 kcal/mol**. The balanced neutral reactions, substrate + adamantan-1-ol → trans product + water, give **−16.730 kcal/mol for the acid** and **−17.750 kcal/mol for the sulfonamide**.

The **acid E-encounter → open adduct** connection has ΔG‡ **1.697 kcal/mol from its encounter**, or **10.556 kcal/mol from separated substrate + Ad⁺**. A validated conformational interchange connects that open basin to O-capture. The **sulfonamide E-encounter → trans cyclic cation** branch has ΔG‡ **1.138 kcal/mol from its encounter**, or **7.513 kcal/mol from separated substrate + Ad⁺**. These local heavy-atom pathways, capture barriers and balanced net energies complete the comparison for the declared model. Alcohol activation and product proton-transfer barriers remain outside its scope.

All values use the **293.15 K model convention**, continuum HFIP approximation and 1 M molecular-solute standard states defined below. This is not a full catalytic activation profile or a prediction of rates or yields.

## Molecular identities and connectivity

The complete supplied substrates, adamantane cage and tosyl group are retained. Chemical chain **C1–C6 corresponds to supplied atom_id 6, 5, 4, 3, 2, 1**, respectively, in both substrates. Chemical C3 is therefore substrate atom_id 4 and chemical C4 is atom_id 3. The new C–C bond joins C3 to the bridgehead corresponding to adamantan-1-ol atom_id 2. Ring closure joins C4 to acid OH oxygen atom_id 8 or sulfonamide nitrogen atom_id 7.

The acid product ring is **O–C(=O)–CH₂–CH(Ad)–CH(ethyl)**. The sulfonamide ring is **N(Ts)–CH(ethyl)–CH(Ad)–CH₂–CH₂**. Ethyl and adamantyl are trans. One representative of each enantiomeric pair was modeled; no absolute experimental configuration or enantioselectivity is inferred.

Combined XYZ indices are zero based and distinct from chemical numbering and atom_id: **C3 = 3, C4 = 2** in both models; acid O = 7 and Ad bridgehead = 8; sulfonamide N = 6 and Ad bridgehead = 17. [Model manifest](../outputs/model_manifest.json) and the [model SDF files](../outputs/models/P_acid.sdf) preserve ordering and graphs; the [sulfonamide product SDF](../outputs/models/P_amide.sdf) retains the full tosyl group.

TfOH activation is represented locally by Ad⁺. Alkene attack forms C3–Ad, giving an open adduct with an electrophilic C4 region; O or N capture then closes the five-membered ring. Formal proton removal gives the neutral product. The acid open adduct is delocalized: C3–Ad = 1.65218 Å, C3–C4 = 1.43388 Å, with Mayer orders 0.5403 and 1.1516. A strictly localized secondary-carbocation description is therefore too strong. The demonstrated sulfonamide addition branch reaches a cyclic cation directly on downhill optimization; it does not establish whether the trajectory is dynamically concerted. A separate open sulfonamide minimum has its own validated capture path.

## Computational sequence, states and definitions

The [dependency-ordered plan](plan.md) separated screening, refinement, validation and final analysis. Managed RDKit ETKDGv3/MMFF screening generated selected full-molecule conformers. Independent managed **ORCA 6.1.1** optimizations/Hessians used **r2SCAN-3c/CPCM**, initially TightSCF/TightOpt. Saddle searches used relaxed scans, NEB-TS and OptTS. Refinements used **VeryTightSCF, TightOpt or VeryTightOpt, DefGrid3**. Opposite reaction-mode displacements followed by unconstrained optimization and Hessians tested chemical connectivity; incomplete IRCs and incorrect saddles were rejected. Pilot structures and valid calculations were reused.

Electronic refinement used **ωB97X-D4/def2-TZVP, def2/J, RIJCOSX, TightSCF, CPCM** single points:

`Gcomp = E(ωB97X-D4) + G(r2SCAN-3c) − E(r2SCAN-3c)`.

Neutral species have q = 0, combined local cationic systems q = +1; **all are closed-shell singlets**. The [complete minima audit](../outputs/complete_minima_audit.json) validates 11 initial reference minima, their graph assignments, charge/spin, zero negative modes and matching Hessian/XYZ geometries. The neutral acid and sulfonamide products have C3–Ad/C4–heteroatom distances of 1.54685/1.47097 Å and 1.54637/1.49986 Å, respectively, with the supplied trans connectivity.

CPCM uses assumed HFIP parameters **ε = 16.7, refractive index = 1.275**. No explicit HFIP, TfO⁻, ion pair or catalyst cluster is included. AdOH ionization and proton-transfer transition states are outside the local model. Hydronium serves only balanced proton bookkeeping, not a prediction of the actual HFIP proton carrier. No substrate heavy-atom group is truncated. Selected conformers do not constitute a converged solution ensemble.

Thermochemistry uses **293.15 K**, Grimme QRRHO entropy interpolation at **100 cm⁻¹**, harmonic ZPE/enthalpy and native low-frequency cutoff **1 cm⁻¹**. Projected translations/rotations and the saddle reaction mode are excluded appropriately. Every molecular component, including water, has a **1 M solute standard state**:

`G(1 M) = G(1 atm) + RT ln(RT C°/p°)`.

The balanced neutral reactions have two molecular components on each side, so this conversion cancels. Local capture barriers are unimolecular differences. Separated substrate + Ad⁺ barriers include association entropy and are distinct from encounter-referenced barriers. Experimental “room temperature” is not assigned an exact numerical temperature.

Both O/N capture comparisons use fine-grid saddles and endpoints. Original neutral/net references and the sulfonamide addition thermochemistry retain the initial grid: native logs report IntAcc 4.388/Lebedev-302, versus fine-grid IntAcc 4.959/Lebedev-590. Small differences must be interpreted with this residual inconsistency and the broader method/solvation uncertainty. [Methods and scope](methods_and_scope.md) gives further details.

All scientific parsing, geometry analysis and arithmetic ran as observable managed programs in the single **core** runtime, with **NumPy 2.4.6** and **RDKit 2025.9.5** when needed. Named JobContext inputs/outputs, native decks, logs, geometries, Hessians, submission requests and collection receipts remain in cited job directories. [Path-validation notes](path_validation_notes.md) retain failed/rejected candidates and incomplete trajectories.

## Balanced net reaction energies

For each class the stoichiometry is:

**S + AdOH → P_trans + H₂O**.

Composite G(1 M) terms are in hartree; **1 Eh = 627.5094740631 kcal/mol**.

Acid:

`[−775.0146986758912 + (−76.47735832471314)] − [−385.30195200366313 + (−466.1634440420821)] = −0.02666095485903952 Eh = −16.73000176 kcal/mol`.

Sulfonamide:

`[−1500.27313783394 + (−76.47735832471314)] − [−1110.5587659952632 + (−466.1634440420821)] = −0.02828612130770125 Eh = −17.74980911 kcal/mol`.

| Balanced net reaction | r2SCAN-3c ΔG | Composite ΔG |
|---|---:|---:|
| Acid + AdOH → trans lactone + H₂O | −14.641 | −16.730 |
| Sulfonamide + AdOH → trans pyrrolidine + H₂O | −15.050 | −17.750 |
| Sulfonamide minus acid | −0.409 | −1.020 |

Units are kcal/mol. [Full terms and source states](../outputs/both_reaction_energies.json) and [state-energy table](../outputs/both_state_energies.csv) provide the arithmetic, electronic energies, enthalpies and Gibbs energies. The final structured [results](results.json) identify the native optimization/Hessian and hybrid-SP evidence for each component.

## Validated O- and N-capture comparison

For each connected open adduct **I⁺ → PH⁺**, the component inventory and charge are unchanged:

`ΔG‡forward = G(TS) − G(I⁺)`; `ΔGlocal = G(PH⁺) − G(I⁺)`.

| Fine-grid local capture | ΔG‡ forward | ΔG local | ΔG‡ reverse |
|---|---:|---:|---:|
| Acid O-capture → trans protonated lactone | 1.0941 | −8.9405 | 10.0346 |
| Sulfonamide N-capture → trans protonated pyrrolidine | 0.8351 | −25.3927 | 26.2278 |
| N minus O | −0.2590 | −16.4522 | — |

Units are kcal/mol, composite Gibbs energies. At the r2SCAN-3c level the forward barriers are 1.8971 and 0.4661 kcal/mol; this method dependence reinforces the limited significance of the small barrier ranking. [Complete common-method capture analysis](../outputs/both_capture_fine_connected_energies.json) and [state energies](../outputs/both_capture_fine_connected_states.csv) retain all subtraction terms and both electronic methods.

For acid, the fine saddle has **one imaginary mode, −166.93164 cm⁻¹**, C3–Ad = 1.60563 Å and C4–O = 2.12667 Å. Opposite mode displacements yield an open minimum (1.66316/2.53534 Å) and trans cyclic minimum (1.55131/1.53397 Å). Both have zero negative frequencies and Hessian/XYZ agreement within 2.6×10⁻⁸ Å. The cyclic ethyl/Ad face projections are +1.01547/−1.05546 Å. No unintended short heavy-atom contacts or hydrogen-parent changes occur. The fine-mode sign is arbitrary: minus is open and plus is cyclic.

Acid arithmetic:

`[−775.369358734845 − (−775.3711023232589)] × 627.5094740631 = 1.09411825 kcal/mol`;

`[−775.385349940749 − (−775.3711023232589)] × 627.5094740631 = −8.94051496 kcal/mol`.

| Acid evidence | Native input / output | Geometry / full audit |
|---|---|---|
| O-capture saddle | [input](../outputs/execution_jobs/job_03534a0e22264e40b0f56467766aaea7/ts.inp), [log](../outputs/execution_jobs/job_03534a0e22264e40b0f56467766aaea7/stdout.log) | [XYZ](../outputs/execution_jobs/job_03534a0e22264e40b0f56467766aaea7/ts.xyz), [Hessian](../outputs/execution_jobs/job_03534a0e22264e40b0f56467766aaea7/ts.hess), [mode audit](../outputs/acid_capture_fine_audit.json) |
| Open endpoint | [input](../outputs/execution_jobs/job_109110bdfc5e42b8ab39a3338256373c/minus.inp), [log](../outputs/execution_jobs/job_109110bdfc5e42b8ab39a3338256373c/stdout.log) | [XYZ](../outputs/execution_jobs/job_109110bdfc5e42b8ab39a3338256373c/minus.xyz), [audit](../outputs/acid_capture_minus_fine_final_audit.json) |
| Trans cyclic endpoint | [input](../outputs/execution_jobs/job_2b319e4c246542df92af44d92b404395/plus.inp), [log](../outputs/execution_jobs/job_2b319e4c246542df92af44d92b404395/stdout.log) | [XYZ](../outputs/execution_jobs/job_2b319e4c246542df92af44d92b404395/plus.xyz), [audit](../outputs/acid_capture_plus_fine_final_audit.json) |

[Acid SP geometry matching](../outputs/acid_fine_capture_sp_geometry_check.json) verifies the cyclic single point uses the final endpoint. Hybrid logs are [saddle](../outputs/execution_jobs/job_db864d2a45b04b3e85484441dfd6c872/stdout.log), [open](../outputs/execution_jobs/job_740bdd89c21f49558011cb43e797808b/stdout.log), and [cyclic](../outputs/execution_jobs/job_f8c67dafac404c7cbafdc1ca7c2bb037/stdout.log). [Acid-only capture arithmetic](../outputs/acid_capture_fine_connected_energies.json) reproduces the independently validated original-grid forward barrier of 1.0922 kcal/mol.

For sulfonamide, the fine capture saddle has **one imaginary mode, −15.29962 cm⁻¹**, with C4–N mode-distance derivative −0.15724, C3–Ad = 1.66670 Å and C4–N = 3.45587 Å. Its minus endpoint is an open minimum (1.65626/3.66321 Å), while plus is a trans N-protonated ring (1.55054/1.53250 Å). Both have zero negative frequencies and Hessian/XYZ agreement within 2.8×10⁻⁸ Å. Cyclic face projections +0.53420/−0.27934 Å are opposite; N–H is retained and no hydrogen transfer or unintended heavy-atom contact occurs. Thus the soft mode has a demonstrated chemical capture connection.

Sulfonamide arithmetic:

`[−1500.6264375017172 − (−1500.6277682803832)] × 627.5094740631 = 0.83507622 kcal/mol`;

`[−1500.668234164992 − (−1500.6277682803832)] × 627.5094740631 = −25.39272597 kcal/mol`.

| Sulfonamide evidence | Native input / output | Geometry / full audit |
|---|---|---|
| N-capture saddle | [input](../outputs/execution_jobs/job_137bc0b5127141c18064aefc66833262/ts.inp), [log](../outputs/execution_jobs/job_137bc0b5127141c18064aefc66833262/stdout.log) | [XYZ](../outputs/execution_jobs/job_137bc0b5127141c18064aefc66833262/ts.xyz), [Hessian](../outputs/execution_jobs/job_137bc0b5127141c18064aefc66833262/ts.hess), [mode audit](../outputs/amide_capture_fine_audit.json) |
| Open endpoint | [input](../outputs/execution_jobs/job_d7fa24de369c47c1bec6634733eafc92/minus.inp), [log](../outputs/execution_jobs/job_d7fa24de369c47c1bec6634733eafc92/stdout.log) | [XYZ](../outputs/execution_jobs/job_d7fa24de369c47c1bec6634733eafc92/minus.xyz), [audit](../outputs/amide_capture_minus_fine_final_audit.json) |
| Trans cyclic endpoint | [input](../outputs/execution_jobs/job_aca3119b28b84f94a01bf1c4d2b89785/plus.inp), [log](../outputs/execution_jobs/job_aca3119b28b84f94a01bf1c4d2b89785/stdout.log) | [XYZ](../outputs/execution_jobs/job_aca3119b28b84f94a01bf1c4d2b89785/plus.xyz), [audit](../outputs/amide_capture_plus_fine_final_audit.json) |

[SP geometry matching](../outputs/amide_fine_capture_sp_geometry_check.json) confirms the final cyclic geometry. Hybrid logs are [saddle](../outputs/execution_jobs/job_269fd3e287ef496480cd935258aa9570/stdout.log), [open](../outputs/execution_jobs/job_79dc59adf7c14826b54f710b3701d75d/stdout.log), and [cyclic](../outputs/execution_jobs/job_ae00241882b943cd9c4d2173f3a845d2/stdout.log).

## Entrance and conformational connections

The sulfonamide addition saddle has **one −49.14264 cm⁻¹ mode**, C3–Ad 2.25415 Å, C3–C4 1.36065 Å and C4–N 3.50184 Å. Opposite-mode endpoints are an intact E encounter (C3–Ad 2.59377 Å, C3=C4 1.34880 Å, substituent cosine −0.97278) and a trans cyclic cation (1.55032/1.53239 Å). Both endpoint Hessians have zero negative modes. The [saddle audit](../outputs/amide_addition_final_audit.json), [E endpoint](../outputs/amide_addition_minus_audit.json), [trans endpoint](../outputs/amide_addition_plus_final_audit.json), and [native saddle log](../outputs/execution_jobs/job_83659b4dff734728b2c35637affde0fb/stdout.log) establish that connection.

Composite G values are −1500.6219561521943 Eh (encounter), −1500.6201428661932 Eh (saddle), and −1500.6680294887142 Eh (connected cyclic cation). Subtractions give **1.13785414 kcal/mol** forward, **−28.91145517 kcal/mol** local reaction, and **30.04930931 kcal/mol** reverse. Relative to separated S_amide + Ad⁺, the saddle is **7.51296060 kcal/mol**. [Full arithmetic](../outputs/amide_connected_final_energies.json) is supplied. The connected cyclic conformer is 8.71147 kcal/mol above independently selected PH_amide; their interconversion barrier was not computed. The separate open-cation capture branch does not establish that open minimum as an intermediate on the direct addition branch.

For acid, an independent eight-internal-image NEB-TS search between validated E-encounter and open-adduct minima gives the final addition saddle. It has **one −50.48405 cm⁻¹ mode**, next positive +26.92870 cm⁻¹, C3–Ad **2.38130 Å**, C3–C4 **1.35525 Å** and C4–O **3.30704 Å**. The normalized mode derivatives are +0.48921 for C3–Ad, +0.18584 for C4–O and −0.02316 for C3–C4. Hessian and XYZ agree after alignment within 2.8×10⁻⁸ Å. The [native input](../outputs/execution_jobs/job_8260b5f8385c49dfba1d22b3915c715a/neb.inp), [log](../outputs/execution_jobs/job_8260b5f8385c49dfba1d22b3915c715a/stdout.log), [XYZ](../outputs/execution_jobs/job_8260b5f8385c49dfba1d22b3915c715a/neb.xyz), [Hessian](../outputs/execution_jobs/job_8260b5f8385c49dfba1d22b3915c715a/neb.hess) and [full mode audit](../outputs/acid_entrance_neb_final_audit.json) preserve the evidence. The final saddle uses its own [hybrid input](../outputs/execution_jobs/job_d52a8bbfc421434b99c87abe58c9cfac/sp.inp) and [hybrid log](../outputs/execution_jobs/job_d52a8bbfc421434b99c87abe58c9cfac/stdout.log).

Opposite finite displacements along this final mode, +0.50 and −0.20 Å maximum atomic displacement, followed by unconstrained optimization and frequencies, reach **an intact E encounter** (C3=C4 1.34653 Å, C3–Ad 2.61165 Å, C4–O 3.45914 Å, substituent cosine −0.976274) and **an open adduct** (C3–Ad 1.65306 Å, C3–C4 1.43362 Å, C4–O 2.75439 Å). Both have zero negative modes, matching Hessian geometries, preserved hydrogen parents and no unintended heavy-atom contacts. The [reactant native input](../outputs/execution_jobs/job_066c2ee23abd455986211ee6e3b44727/reactant.inp), [reactant log](../outputs/execution_jobs/job_066c2ee23abd455986211ee6e3b44727/stdout.log), [reactant XYZ](../outputs/execution_jobs/job_066c2ee23abd455986211ee6e3b44727/reactant.xyz), [product native input](../outputs/execution_jobs/job_1333cf4ea94747858022f3fe4f2b004d/product.inp), [product log](../outputs/execution_jobs/job_1333cf4ea94747858022f3fe4f2b004d/stdout.log), [product XYZ](../outputs/execution_jobs/job_1333cf4ea94747858022f3fe4f2b004d/product.xyz), [combined audit](../outputs/acid_final_entrance_endpoint_audit.json) and [basin comparison](../outputs/acid_final_entrance_endpoint_comparison.json) establish those assignments. The open endpoint matches the independently validated addition-open minimum within 0.00217 Å heavy-atom RMSD.

The retained [NEB images](../outputs/execution_jobs/job_8260b5f8385c49dfba1d22b3915c715a/neb_MEP.allxyz) show C3–Ad shortening continuously from 2.62563 to 1.65294 Å, with no hydrogen-parent change. Their endpoints match the intended minima within 7×10⁻⁷ Å. [Path-image analysis](../outputs/acid_entrance_path_audit.json) and [distance table](../outputs/acid_entrance_path_images.csv) provide independent support for the assignment. NEB-TS switched to saddle optimization before tight whole-band force convergence: this is discrete path support, not a completed IRC or a fully force-converged MEP. The reported barrier comes from the final stationary saddle and validated minima, not the nonstationary image maximum. The earlier nearby refined saddle, stalled IRCs and small-displacement failures remain historical diagnostics.

The final directly connected E endpoint has composite G **−775.3611843953692 Eh**; the final saddle is **−775.3584794161211 Eh**; the final open endpoint is **−775.371794035704 Eh**. The E endpoint is 0.04078 Å heavy-atom RMSD from the earlier E reference. Both final endpoints therefore use their own hybrid single points and native thermal corrections: [E endpoint SP input](../outputs/execution_jobs/job_39ca59896c764052897a2b782a29dea9/sp.inp), [E endpoint SP log](../outputs/execution_jobs/job_39ca59896c764052897a2b782a29dea9/stdout.log), [open endpoint SP input](../outputs/execution_jobs/job_2855069139444776991b0500d956dd0b/sp.inp) and [open endpoint SP log](../outputs/execution_jobs/job_2855069139444776991b0500d956dd0b/stdout.log). [Full energy arithmetic](../outputs/acid_final_entrance_energies.json) and [state table](../outputs/acid_final_entrance_states.csv) give:

`ΔG‡encounter = [−775.3584794161211 − (−775.3611843953692)] × 627.5094740631 = 1.69740011 kcal/mol`;

`ΔG‡separated = [−775.3584794161211 − (−385.30195200366313) − (−390.0733495357471)] × 627.5094740631 = 10.55604174 kcal/mol`;

`ΔGaddition = [−775.371794035704 − (−775.3611843953692)] × 627.5094740631 = −6.65764983 kcal/mol`.

The reverse barrier is **8.35505 kcal/mol**. The original [E-minimum graph and charge](../outputs/acid_E_encounter_graph.json), [E-minimum audit](../outputs/acid_E_encounter_final_audit.json) and [open-minimum audit](../outputs/acid_refined_open_audit.json) retain the earlier basin validation.

The acid addition-open and capture-open basins are connected independently. A fine-grid NEB-TS saddle has one **−33.62715 cm⁻¹** mode; opposite displacements give validated open minima matching the addition and capture basins, heavy-atom RMSD **0.00328 and 0.01336 Å** to prior endpoints. [Saddle audit](../outputs/acid_open_conformer_saddle_audit.json), [NEB log](../outputs/execution_jobs/job_05304e27f3204b3a8dce86d37bab36bf/stdout.log), [plus audit](../outputs/acid_conformer_plus_final_audit.json), [minus audit](../outputs/acid_conformer_minus_final_audit.json) and [basin comparison](../outputs/acid_conformer_endpoint_comparison.json) establish the link. The final fine O-capture open endpoint also matches this conformational endpoint: [fine-grid basin comparison](../outputs/acid_fine_capture_basin_comparison.json).

Composite G values −775.3717710932472, −775.3709783788512 and −775.371102250305 Eh for addition-like open, saddle and capture-like open give **0.4974 kcal/mol forward**, **0.0777 reverse**, and **+0.4197 kcal/mol** conformer ΔG. [Full arithmetic](../outputs/acid_conformer_connected_energies.json) is supplied. These very small barriers are below expected computational uncertainty.

## What the energetics support

The computed trans ring connectivity is chemically accessible for both classes. The N/O capture barrier difference of **−0.259 kcal/mol** is too small to support a robust intrinsic kinetic distinction. N-capture is **16.452 kcal/mol more exergonic** for the connected protonated-state conformers. This substantial difference is distinct from the nearly equal balanced neutral net energies.

On the common separated **S + Ad⁺** reference, the addition saddle is **3.043 kcal/mol lower for sulfonamide**; the encounter-referenced difference is only **0.560 kcal/mol**. [Common-definition comparison](../outputs/final_local_energy_comparison.json) and [comparison table](../outputs/final_local_energy_comparison.csv) preserve these subtractions. These selected local paths offer no evidence for an intrinsically blocked sulfonamide C–C addition or N-capture. They do not establish an overall catalytic kinetic ordering, because alcohol activation, substrate protonation, ion pairing and proton release can alter the relevant resting-state reference and barriers.

Balanced proton bookkeeping makes the compensation explicit:

1. `AdOH + H₃O⁺ → Ad⁺ + 2 H₂O`.
2. `S + Ad⁺ → PH⁺`.
3. `PH⁺ + H₂O → P + H₃O⁺`.

Their sum is the neutral net reaction. Using independently selected PH minima, composite values are:

| Bookkeeping reaction | Acid | Sulfonamide |
|---|---:|---:|
| S + Ad⁺ → PH⁺ | −7.388 | −31.248 |
| PH⁺ + H₂O → P + H₃O⁺ | −10.129 | +12.711 |

Units are kcal/mol. The balanced protonated-product exchange favors the sulfonamide by **23.860 kcal/mol**, while its proton release is less favorable by **22.840 kcal/mol**. [Complete protonation comparison](../outputs/protonation_comparison.json) retains terms and provenance. These selected minima differ from some directly connected cyclic endpoint conformers; the table is a thermodynamic comparison, not a claim of barrierless conformer interchange.

The calculations therefore support protonated-state stabilization, proton release and speciation as plausible contributors to a reactivity difference. They do not support explaining a large contrast solely by neutral-product thermodynamics or by an intrinsically inaccessible N-ring closure. Actual HFIP protonation populations, catalyst resting states and overall kinetic ranking remain uncomputed. No quantitative sulfonamide reactivity contrast was supplied, and none is inferred. Explicit ion pairing, HFIP hydrogen bonds and conformer populations could change the shallow local barriers. Exhaustive cis exclusion, a complete 1,1/1,2 network and exact yields were outside scope.

[Structured results](results.json) distinguish validated metrics, superseded candidates and unresolved work. The native files and managed analyses cited above are the evidence; successful job termination alone was not treated as chemical validation.
