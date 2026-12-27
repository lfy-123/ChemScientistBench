# PEt₃-promoted cyclopentenone formation

The calculations support **PEt₃ addition to the alkyne, followed by direct five-membered C–C ring formation**, and establish phenoxide addition and catalyst elimination as viable local steps. A balanced candidate route is substrate + 4-fluorophenol → cyclopentenone + ethanol, with PEt₃ regenerated. The requested balanced Gibbs energy is **−32.12 kcal mol⁻¹** at 383.15 K using the neutral substrate:PEt₃ association plus separate phenol reference. Direct cyclization has a **5.83 kcal mol⁻¹ local Gibbs barrier**; its saddle lies **7.20 kcal mol⁻¹ below** the competing phenol-to-C18 proton-transfer saddle on a common complete-inventory reference.

**The complete catalytic free-energy route is not established to the same standard as these local branches.** Ester cleavage lies in a numerically sensitive, nearly flat region, and the selected minima include different conformers whose interconversion barriers were not computed. Accordingly, a definitive overall kinetic bottleneck cannot be assigned. PEt₃ addition is the largest established activation requirement from separated starting reactants, **20.42 kcal mol⁻¹**, and is the leading initiation difficulty in the investigated model. This is not proof that it controls steady-state turnover.

## Molecular identities, balance and mapping

The supplied substrate is diethyl 2-cinnamyl-2-(3-(4-nitrophenyl)prop-2-yn-1-yl)malonate. Full supplied molecules were modeled; neither PEt₃ nor the aryl groups were truncated. All initial species are neutral singlets. C is a singlet cation; isolated ethoxide and phenoxide are singlet anions. Other complexes are overall neutral singlets. The cinnamyl E geometry is retained. One representative product configuration is modeled without an enantioselectivity claim.

\[
\mathrm{C_{25}H_{25}NO_6 + C_6H_5FO + C_6H_{15}P
\longrightarrow C_{29}H_{24}FNO_6 + C_2H_6O + C_6H_{15}P.}
\]

Both inventories contain C₃₇H₄₅FNO₇P. Ethanol is required for balance; omitting it gives an invalid reaction energy. The phenol oxygen becomes the product ether oxygen, while its proton supplies ethanol O–H. The ester ethoxy O/C/C atoms become ethanol.

| Chemical ring position | Substrate JSON atom ID | Product JSON atom ID |
|---|---:|---:|
| 1, quaternary carbon | 6 | 6 |
| 2, carbonyl carbon | 28 | 36 |
| 3, nitroaryl-bearing carbon | 18 | 26 |
| 4, phenoxy-bearing carbon | 17 | 17 |
| 5, methylene | 16 | 16 |

The new ring bond is substrate 18–28; the new ether bond is substrate 17–phenol 1. Substrate 28–30 breaks. Mechanism label P103 is catalyst JSON atom 3, not chemical ring position 103. XYZ row numbers vary by model: P is row 35 in A/B but row 32 in D. The complete mapping and row manifests are [reaction_atom_mapping.json](../outputs/reaction_atom_mapping.json) and [models_manifest.json](../outputs/models_manifest.json). Atom mapping was established in managed job `job_91dc8e692a154e769ca5f585910604f1`.

## Computational treatment

The dependency-ordered workflow was graph/balance construction → bounded conformer and GFN2 screening → DFT minima and relaxed scans → saddle refinement → modes, IRCs and endpoint relaxation → managed free-energy aggregation. Native ORCA 6.1.1 and xTB 6.7.1 calculations and authored analysis programs were all submitted through Chemistry MCP managed execution. Inputs, outputs, geometries and submission records remain under `outputs/execution_jobs/`. The evolving plan is [plan.md](plan.md).

ETKDGv3 generated up to 16 conformers for larger molecules and six for small molecules, with up to three retained larger-molecule MMFF94/UFF candidates. GFN2-xTB/ALPB benzene was a screening approximation only. Initial B97-3c/SMD fluorobenzene large-molecule optimizations frequently failed to converge or retained imaginary modes; these are excluded from the final Gibbs inventory. The retained calculations use **B97-3c, CPCM ε = 5.42, refractive index 1.465, Gaussian van der Waals cavity**, with TightSCF. Soft-mode refinements use VeryTightSCF and DEFGRID3. All use explicit charge and multiplicity. Resource requests were 4–12 cores for most quantum jobs; independent jobs ran concurrently within the 48-core envelope.

Reported G values use ORCA thermal corrections at **383.15 K, 1 atm**, with **quasi-RRHO interpolation at 100 cm⁻¹**. These combine CPCM electronic energies with ideal-gas translational/rotational thermal-reference terms. Frequencies were not scaled. Solvent parameters were held fixed at 383.15 K; CPCM lacks the SMD non-electrostatic solvation terms. No higher-level functional correction was completed. Low-frequency entropy, conformer selection and ion association are material uncertainties. A frequency-only calculation for Dlocal follows a separately converged optimization; its parser's `optimization_converged=false` is not an optimization failure.

A converged optimizer or normal program exit alone was never accepted as proof of a minimum or saddle. Minima used in the primary inventory have no imaginary frequencies. Accepted local saddles have one chemically assigned imaginary mode and IRC/endpoint evidence. Constrained scan energies are **electronic energies**, not Gibbs barriers; they do not establish barrierlessness or a globally minimum-energy route. Failed and timed-out jobs remain available and are not counted as validated stationary points.

## Association reference and balanced thermodynamics

The chosen neutral 1:1 association is the validated minimum from `job_0305d9fecde74d2cb91bc5202faf8844`, originally labeled `association_nitro`. The label describes a starting orientation, not the final binding motif. The final geometry is dominated by ethyl/arene contacts: shortest interfragment H···H distances 2.69 and 2.71 Å, C···H approximately 2.90 Å; the shortest P···substrate heavy-atom contact is 4.03 Å. The alkyne remains intact at 1.209 Å, with no interfragment covalent contacts. Both molecular graphs and E geometry pass mapping checks. Its lowest positive frequency is 11.05 cm⁻¹ and there are no imaginary frequencies.

Association candidates near alkyne, ester, nitro and phenyl regions were constructed with bounded orientation sampling, screened with xTB, then selected candidates refined with DFT. A different association had a G lower by about 0.22 kcal mol⁻¹ but retained a −9.65 cm⁻¹ mode; it was not substituted for the validated minimum. This supports a physically sensible low-energy reference within the bounded search, not a global conformational minimum. The geometry and native calculation are [input.xyz](../outputs/execution_jobs/job_0305d9fecde74d2cb91bc5202faf8844/input.xyz), [input.inp](../outputs/execution_jobs/job_0305d9fecde74d2cb91bc5202faf8844/input.inp) and [stdout.log](../outputs/execution_jobs/job_0305d9fecde74d2cb91bc5202faf8844/stdout.log). The [association analysis](../outputs/execution_jobs/job_6add5d09ec3e471fa9eecfa30abf0aab/outputs/association_thermo.json) contains the contact list, graph checks and reference arithmetic.

| Component | G / Eh |
|---|---:|
| Substrate | −1472.68229743 |
| PEt₃ | −578.71348805 |
| 4-Fluorophenol | −406.48970653 |
| Substrate:PEt₃ association | −2051.37677339 |
| Cyclopentenone | −1724.27073805 |
| Ethanol | −154.93344695 |

The complete initial inventory is association + phenol:

`Ginitial = −2051.37677339 − 406.48970653 = −2457.86647992 Eh`.

The complete final inventory is separated product + catalyst + ethanol:

`Gfinal = −1724.27073805 − 578.71348805 − 154.93344695 = −2457.91767305 Eh`.

`ΔG = (Gfinal − Ginitial) × 627.509474 = −32.12417408 kcal mol⁻¹`.

For separated substrate + catalyst + phenol, `Ginitial,separated = −2457.88549201 Eh` and `ΔGseparated = −20.19390748 kcal mol⁻¹`. Independently calculated association is **+11.93026660 kcal mol⁻¹**, so `ΔGassociation-reference = ΔGseparated − ΔGassociation`. The association is a potential-energy minimum despite an unfavorable association Gibbs energy under this thermal convention.

For conversion to a 1 M standard state, add `RT ln(0.08205736608 × 383.15) = 2.62536636 kcal mol⁻¹` per molecular component. The association-reference reaction has Δn = +1, giving **−29.49880772 kcal mol⁻¹ at 1 M**. Association has Δn = −1, giving **+9.30490024 kcal mol⁻¹ at 1 M**. The separated reaction has Δn = 0 and is unchanged. These are standard-state conversions, not a prediction of the reaction quotient at the supplied 0.1 M substrate/phenol and 20 mol% catalyst conditions.

## Route, local branches and energies

A chemically balanced candidate sequence is:

1. PEt₃ adds to proximal alkyne C17, generating vinylphosphonium/carbanion A with nucleophilic C18.
2. A adopts a ring-reactive conformation; C18 attacks ester carbonyl C28 to give tetrahedral five-membered B.
3. Phenol assists ethoxy departure and protonates the departing oxygen, yielding cyclic vinylphosphonium, phenoxide and ethanol in an ion-pair environment.
4. Phenoxide attacks C17 to give D; PEt₃ elimination restores the C17=C18 bond and releases the cyclopentenone.

Step 3 and the conformer/association connections have less complete validation than steps 1, 2 and 4. The sequence is balanced and chemically connected at the graph level, with computed profiles supporting the missing regions; it is not a fully validated single-conformer catalytic cycle.

The following complete inventories share the association + separate phenol zero. A/B and their saddles include separate phenol; D/contact/capture/release include separate ethanol. Phenol complexes and proton-transfer states already contain the entire inventory.

| State or inventory | G relative to initial / kcal mol⁻¹ |
|---|---:|
| Separated starting reactants | −11.93 |
| PEt₃-addition TS + phenol | +8.49 |
| A + phenol | −6.22 |
| Ring-reactive Aopen + phenol | −5.71 |
| Direct-ring TS + phenol | +0.11 |
| B + phenol | −6.44 |
| A:phenol | +3.80 |
| Proton-trapping TS | +7.32 |
| Protonated A/phenoxide | −1.17 |
| B:phenol | +2.63 |
| Soft cleavage candidate, fine grid | +5.60 |
| Leaving-group proton-transfer TS | −1.81 |
| Cyclic phosphonium/phenoxide/ethanol complex | −7.56 |
| Separated C⁺ + phenoxide + ethanol | −11.93 |
| Contact ion pair + ethanol | −16.33 |
| Phenoxide-capture TS + ethanol | −6.99 |
| Capture-connected Dlocal + ethanol | −8.97 |
| Lower-energy D + ethanol | −18.48 |
| Validated release TS + ethanol | −7.55 |
| Separated product + PEt₃ + ethanol | −32.12 |

Absolute state energies, definitions, component inventories and native provenance are in [results.json](results.json), the [energy table](../outputs/execution_jobs/job_6a36fdc60b9b487098c63f2fbb5fd4c0/outputs/final_energy_table.csv) and [managed aggregation](../outputs/execution_jobs/job_b1c6050170694c55bb9397f98c13cb92/outputs/route_energy_analysis.json).

### Direct ring formation

The direct-ring saddle has C18–C28 = 2.051 Å and one imaginary frequency, **−311.26 cm⁻¹**, dominated by that bond. Its IRC and relaxed endpoints connect the open conformer (C18···C28 = 2.723 Å) to tetrahedral B (C18–C28 = 1.566 Å). The ester ethoxy group and P–C bond remain attached. The local Gibbs barrier is **5.825 kcal mol⁻¹**, or **6.337 kcal mol⁻¹ relative to the selected extended A minimum**. The open conformer is only **0.512 kcal mol⁻¹** above A in G, although its interconversion barrier is uncomputed. B is nearly isoenergetic with A in G; ring formation alone is not the principal thermodynamic driving force.

Evidence: [ring saddle input](../outputs/execution_jobs/job_93870359b2ee481f8abc13f765d6ac2b/input.inp), [output](../outputs/execution_jobs/job_93870359b2ee481f8abc13f765d6ac2b/stdout.log), [geometry](../outputs/execution_jobs/job_93870359b2ee481f8abc13f765d6ac2b/input.xyz), [mode analysis](../outputs/execution_jobs/job_263807a1d2f24699b954efe881e157df/outputs/ring_TS_modes.json), [IRC](../outputs/execution_jobs/job_74ab7da51a8845139a251b97ffdc333e/input_IRC_Full_trj.xyz), and relaxed [open](../outputs/execution_jobs/job_ab1f6382bbf44fcd96010e0e1ee08aeb/input.xyz)/[closed](../outputs/execution_jobs/job_5cbcf0a91bcc40f49f377dfcc83c44c6/input.xyz) endpoints. The [reverse scan](../outputs/execution_jobs/job_6e8416846a4144798b787110afb6b447/outputs/ring_cpcm_profile.json) contains nine converged points and a 7.377 kcal mol⁻¹ electronic maximum above B; it stopped before completing the requested range. Its retained maximum was reused to locate the validated saddle.

### Competing proton trapping

Phenol protonation of C18 is a substantive competing reaction: the saddle has one **−974.94 cm⁻¹** mode, C18–H = 1.483 Å and O–H = 1.149 Å. The DFT IRC and endpoint relaxations show O–H cleavage and C18–H formation while the chain remains open. The selected A:phenol minimum gives a **3.519 kcal mol⁻¹** local-reference barrier, but association of phenol with A costs **10.021 kcal mol⁻¹** in this convention. Thus the activation requirement from A + separate phenol is **13.540 kcal mol⁻¹**, compared with **6.337 kcal mol⁻¹** for direct closure: a **7.203 kcal mol⁻¹** advantage for the direct-ring saddle. Comparing 3.52 directly with 5.83 would incorrectly compare different reactant inventories. The endpoint conformers differ from the selected thermochemical minima, so 3.52 is not an exact matched-endpoint barrier.

The proton-trapped state is 4.971 kcal mol⁻¹ below selected A:phenol. A separate GFN2 constrained cyclization scan of the protonated system led to a structure with a P–O bond as well as C–C and C–O changes; its TS search failed. That scan does not establish an alternative complete catalytic route. The branch comparison establishes a preference between the investigated direct closure and proton-trapping saddles; it does not exclude every proton-assisted or solvent-mediated pathway.

Evidence: [proton saddle](../outputs/execution_jobs/job_b487dc9218744931b5e113360b9a5c25/stdout.log), [mode analysis](../outputs/execution_jobs/job_ea878ebe13c64b5885c13054fb7b78f7/outputs/proton_TS_final_modes.json), [IRC analysis](../outputs/execution_jobs/job_adcf8a003be240bea534d186646d7693/outputs/proton_final_IRC.json), [endpoint bond changes](../outputs/execution_jobs/job_be0d826a441e4fe08ec6479fb5c2c8fd/outputs/proton_endpoint_changes.json), and [protonated cyclization screening](../outputs/execution_jobs/job_aad528134c5948a78d0a7b2a51b0ab4c/outputs/protonated_ring_summary.json).

### Ester cleavage and leaving-group protonation

The B:phenol relaxed C28–O30 scan has seven converged points. Its electronic maximum is **3.436 kcal mol⁻¹ above the first point**; later points show ethanol O–H formation and C28–O30 cleavage. It is incomplete and includes conformational changes, so this number is neither a Gibbs barrier nor proof of barrierlessness. The endpoint relaxation gives C28···O30 = 3.487 Å and a retained cyclic carbonyl skeleton.

The optimized cleavage candidate has only a −9.56 cm⁻¹ mode; refinement changes it to **−1.84 cm⁻¹**, with C28–O30 shifting from 2.055 to 1.991 Å. Its fine-grid G is +5.60 kcal mol⁻¹ on the common reference. This is a provisional flat-region stationary point, not a robustly established first-order saddle. A separately established leaving-group proton-transfer saddle has one **−164.83 cm⁻¹** mode and G = −1.81 kcal mol⁻¹ on the common reference. It is already below B:phenol in G, demonstrating that subtracting B:phenol from this later saddle does not give its local barrier. The immediately adjacent endpoint Gibbs energies have not been determined.

Evidence: [cleavage profile](../outputs/execution_jobs/job_edcd1705211f415a8f7e46abb659b7d4/outputs/ester_cpcm_profile.json), [fine-grid candidate](../outputs/execution_jobs/job_9d3adcf1fdbb4ce18952dd6cf30538ee/stdout.log), [leaving-group proton-transfer saddle](../outputs/execution_jobs/job_278b0b15514943b49ef969345f800a77/stdout.log), [mode analysis](../outputs/execution_jobs/job_49832e91248f44a285a18250844d507b/outputs/ester_PT_TS_modes.json), [IRC analysis](../outputs/execution_jobs/job_322a631e56554e6d9ac7d9dd59d3ec78/outputs/ester_PT_IRC.json), and [validated ethanol-containing ion-pair geometry analysis](../outputs/execution_jobs/job_df98fc4419d94bf1a6f7a23e7bb097f2/outputs/route_geometry_validation.json).

The separated C⁺ + ethoxide + phenol inventory lies at +10.17 kcal mol⁻¹; proton transfer to ethoxide is **−22.10 kcal mol⁻¹**. This illustrates why leaving-group protonation and ion pairing matter. These separated ionic energies are thermodynamic comparisons, not evidence that free ions are required mechanistic intermediates.

### Phenoxide incorporation and catalyst regeneration

Phenoxide capture has a validated contact minimum with C17···OAr = 2.557 Å and a saddle at 1.752 Å with one **−270.01 cm⁻¹** mode. The local G barrier is **9.342 kcal mol⁻¹**. IRC endpoint relaxation reaches the contact pair on one side and Dlocal on the other. Dlocal has no imaginary frequencies; capture into this conformer is uphill in G and its reverse barrier is **1.980 kcal mol⁻¹**. The lower-energy independently optimized D conformer is **9.512 kcal mol⁻¹** below Dlocal. Its interconversion pathway is not established.

The validated PEt₃-release saddle from lower-energy D has one **−108.63 cm⁻¹** mode, P–C17 = 2.614 Å and a **10.934 kcal mol⁻¹ local G barrier**. Its IRC and relaxed endpoints connect D with product plus noncovalently associated PEt₃. Atom-mapped graph checks confirm both supplied product and intact catalyst, with E geometry retained. A separate eight-point release scan starting from Dlocal reaches the same product connectivity; all points converge and the electronic maximum is **4.480 kcal mol⁻¹ above its starting point**. That scan includes conformer changes and supplies connectivity evidence, not a matched Gibbs barrier.

Evidence: [capture saddle](../outputs/execution_jobs/job_66b7170eed6c4d21b514a2f029abd934/stdout.log), [capture IRC](../outputs/execution_jobs/job_28af523114824a5ea2143bd1ce500fac/input_IRC_Full_trj.xyz), [capture-connected D frequency calculation](../outputs/execution_jobs/job_272659f33ee848c2a85ccb113f715c43/stdout.log), [release saddle](../outputs/execution_jobs/job_05d577c4f122454e86c77261157c84ca/stdout.log), [release IRC](../outputs/execution_jobs/job_0347d0695cce40f9a0f82db007aac9ca/input_IRC_Full_trj.xyz), [product/catalyst graph validation](../outputs/execution_jobs/job_29639962b65a436e903780d55fae9eda/outputs/dft_product_release_graph.json), and [Dlocal release profile](../outputs/execution_jobs/job_271bf9c7ca4942a891874610d6df2486/outputs/inner_release_profile.json).

## Kinetic and thermodynamic interpretation

PEt₃ creates the nucleophilic carbon needed for intramolecular acyl attack. Five-membered closure is locally accessible once the reactive conformation is reached. The competing proton-trapping saddle is higher on a common reference despite a small local barrier in its preassociated complex. Association entropy, conformation and protonation therefore strongly affect apparent accessibility. Phenoxide capture and catalyst elimination have finite computed barriers; neither is assigned barrierless.

Among established saddles, PEt₃ addition has the highest common-reference G, +8.49 kcal mol⁻¹ relative to association + phenol or +20.42 relative to separated starting reactants. Its saddle has one −111.12 cm⁻¹ mode, and DFT IRC/relaxation verifies intact reactants on one side and A on the other. However, local barriers measured from later low-energy states, the uncertain cleavage region, and uncomputed conformer interconversion prevent identifying a unique turnover-controlling step. No microkinetic model, concentration-dependent rate prediction or quantitative reproduction of the supplied 12 h observation is claimed.

The net transformation is strongly exergonic in the chosen model. Carbonyl re-formation, protonation of the ethoxy leaving group, product conjugation and release of separated molecules are consistent with this direction. The calculation does not decompose their individual energetic contributions. The association-reference value is more negative than the separated-reactant value because association itself is entropically unfavorable under the adopted reference.

## Validation limits and retained unsuccessful branches

The opposite P-addition regioisomer relaxed toward intact association; the nominal four-membered-ring model broke C6–C28 and is not a validated simple competing ring intermediate. A screening “unassisted ester” saddle instead connected ethoxy-transfer/ring-rearranged structures and was rejected as the desired elimination step. Native and external GFN2 ring Hessians were inconsistent; the final direct-ring conclusion rests on the DFT saddle and endpoints. Several searches exhausted iteration or wall-time limits, and their energies were excluded from stationary-point claims. Relevant retained analyses include [initial ORCA failures](../outputs/recovered_orca_analysis.json), [misassigned ester endpoint changes](../outputs/execution_jobs/job_875352b6989e491aaceec37c19f1eb36/outputs/endpoint_changes.json), and [failed tight screening ring IRC](../outputs/execution_jobs/job_8a08ad7f2c5840d5a54811e79bb3fe31/outputs/ring_tight_irc_summary.json).

The thermodynamic direction and the direct-ring/proton-trapping comparison are supported within B97-3c/CPCM and the bounded conformer model. A fully validated catalytic cycle with every local barrier, a definitive turnover bottleneck, and sensitivity to another electronic-structure/solvation model remain unresolved. The structured results preserve these limitations rather than converting partial profile evidence into a complete-route claim.

## Final connectivity checks

The soft cleavage IRC completed in both directions with 33 frames. One end has C28–O30 = 1.509 Å, phenol O80–H = 0.998 Å and a retained tetrahedral ring; the other has C28···O30 = 2.707 Å, ethanol O30–H = 1.038 Å and retained C18–C28 = 1.494 Å. Thus it supplies direct local connectivity evidence for phenol-assisted ethoxy departure, while the −9.56 to −1.84 cm⁻¹ grid dependence still prevents a robust numerical saddle classification. See [cleavage IRC analysis](../outputs/execution_jobs/job_1525330a01bd4509b6bf55038453a4da/outputs/cleavage_IRC.json) and [native trajectory](../outputs/execution_jobs/job_00b71cd53e434adfa6fc7d6e8b23e111/input_IRC_Full_trj.xyz).

The separate leaving-group proton-transfer path relaxed to an ethanol-containing endpoint with C28···O30 = 3.563 Å and O30–H = 1.007 Å, versus an earlier elongated-ester/phenol endpoint with C28···O30 = 2.301 Å and O80–H = 1.087 Å. These [product-side](../outputs/execution_jobs/job_0932da19df2646c3bf6e5872f62db24b/outputs/ester_PT_F_geometry.json) and [reactant-side](../outputs/execution_jobs/job_91abfdea976e4231a75485886bf250a7/outputs/ester_PT_B_geometry.json) checks establish local proton transfer, not endpoint thermochemistry.

The common-reference cleavage-region stationary-point estimate (+5.60 kcal mol⁻¹) is below PEt₃ addition (+8.49), but this ordering is conditional on the model and selected conformers. The soft mode, incomplete conformational connections, and absence of a complete kinetic network remain reasons not to identify a unique overall rate-controlling transformation.
