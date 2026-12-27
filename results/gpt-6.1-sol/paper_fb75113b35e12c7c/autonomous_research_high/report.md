# Methanethiolate addition to PI1 and PI2 in chloroform

## Answer and interpretation

The calculations do **not** establish a unique kinetic monoaddition site for PI1. C21 (beta-prime) gives the lowest tested open anion, whereas the lowest simple neutral products are C4–S/C5–H and C5–S/C4–H. Their order changes with the treatment of low-frequency entropy. Initial sulfur attachment, protonation and subsequent enolate closure must therefore be distinguished. A carbon-cyclized neutral product is lower still, but this endpoint ranking is not proof that it forms preferentially.

PI2 has stronger support for cyclization than PI1: the tested C2–S adduct closes through **C5–C21**, not through the site of sulfur attack. Its local closure barrier is lower and its anionic closure is exergonic in both electronic models. Direct C21 sulfur addition is also supported for PI2. A competing neutral oxygen cycle, **O26–C4 with sulfur at C21 and proton at C5**, is favorable relative to simple products; its unprotonated analogue opens, but a proton-coupled PI2 route remains unvalidated in the present calculations.

A second MeSH addition to PI1 is thermodynamically competitive for some connectivities. In particular, addition at C4 to a C21–S/C20–H mono-adduct gives a two-sulfur product with ΔG° = −3.92 kcal/mol (r2SCAN-3c) or −5.22 kcal/mol (hybrid electronic correction). This does not determine its rate or observed fraction. All conclusions below concern the declared computational model; no measured distribution or acid workup is supplied.

## Structures, electronic states and references

The supplied graphs and surviving alkene stereochemistry were retained. C2=C3 is Z and C4=C5 is E in the reactants. C2, C5 and C21 correspond to the supplied alpha, delta and beta-prime candidate labels. C3 and C4 were independently investigated as additional sulfur sites. Ring-enone atoms are C20=C21; carbonyls are C24=O25 in PI1 and C25=O26 in PI2. `Sx/Hy` denotes a bond from methylthio sulfur to mapped carbon x and the newly added proton at y. It does not imply a mechanistic order beyond the explicitly tested route.

All states are closed-shell singlets. Substrates, MeSH and protonated products have charge 0; MeS−, monoaddition anions and their transition structures have charge −1. Chloroform is represented by SMD. There is no explicit counterion, ion-pair equilibrium or externally imposed proton activity. MeSH/MeS− is the proton reservoir used for balanced thermochemistry. No free solvated H+ energy is used.

The comparisons are:

- Initial addition: PI + MeS− → A−.
- Proton transfer: A− + MeSH → P + MeS−.
- Net neutral monoaddition: PI + MeSH → P.
- Direct second addition: P + MeSH → D, preserving the original C–S bond and the original proton attachment.

These have different reference compositions. Neutral and anionic absolute energies are never directly ranked against one another. The 1 M convention defines standard chemical potentials, not an experimental concentration or a product ratio.

## Methods and validation

Mapped candidate graphs included five sulfur sites, alternative protonation positions, enolate oxygen closures onto C2/C4, small carbon closures and C5–C21/C2–C21 closures. ETKDGv3 generated up to 36 conformers per enumerated stereoisomer; equivalent enantiomer pairs were removed in the achiral medium. MMFF94 and gas-phase GFN2-xTB/TBLite were selection filters, not the final solvent model. The primary screen contained 455 candidates, with 449 valid screened structures. Independent ORCA 6.1.1 optimizations and Hessians used r2SCAN-3c, TightSCF, TightOpt, SMD(chloroform), 298.15 K. The primary stage refined 88 selected structures; later stages added anions, double adducts and routes.

Minima require converged geometry, a Hessian with no imaginary mode below −10 cm⁻¹ and the claimed covalent connectivity. Sulfur–carbon and closure distances were checked explicitly; candidate filenames do not establish connectivity. The independent neutral-product audit matched all 68 inspected graphs and proton attachments. An optimized nominal O4 cyclic anion that opens is counted as an open enolate conformer; PI1 proton-coupled O4 was later validated separately by a first-order saddle and two-sided IRC. Loose sulfur complexes are excluded from covalent-adduct rankings. Process termination alone is not counted as geometry convergence.

The main electronic sensitivity calculation is ωB97X-D3/def2-TZVPD with RIJCOSX/def2-J and SMD(chloroform), evaluated on the r2SCAN structures. Hybrid free energies use the same r2SCAN thermal correction. This tests electronic-model sensitivity and diffuse-basis effects together; it is not a fully independent hybrid geometry search.

Free energies use ASE ideal-gas RRHO terms at 298.15 K and 1 atm, with +RT ln(RT C°/p°) = **1.89433 kcal/mol per molecular species** for 1 M. The primary values use a 100 cm⁻¹ floor on vibrational entropy only; 50 cm⁻¹ and unmodified RRHO are reported as sensitivity checks. ZPE and thermal vibrational energies retain their original frequencies. Symmetry numbers are 1. These are selected-conformer free energies, not exhaustive solution ensemble or exact hindered-rotor free energies.

Relaxed scans constrain one distance and report finite electronic-energy curves. They are not exact Gibbs barriers. Candidate saddles were optimized and frequency checked; IRCs and endpoint reoptimizations test connections. Any incorrect reactant stereochemistry, changed sulfur attachment or unconverged calculation limits the associated route claim.

## Endpoint preferences

The following neutral energies are relative to the lowest tested **C2–S, C5–C21 carbon-cycle, H20** endpoint within each substrate. All entries are kcal/mol, G° at 298.15 K and 1 M. The electronic-model columns share the r2SCAN thermal correction.

| Neutral connectivity | PI1 r2SCAN | PI1 hybrid | PI2 r2SCAN | PI2 hybrid |
|---|---:|---:|---:|---:|
| S2, C5–C21 closure, H20 | 0.000 | 0.000 | 0.000 | 0.000 |
| S4/H5 simple | 6.340 | 8.926 | 5.480 | 8.195 |
| S5/H4 simple | 6.928 | 9.365 | 6.732 | 9.602 |
| S5/H2 simple | 7.452 | 9.566 | 9.213 | 10.229 |
| S2/H3 simple | 8.171 | 9.692 | 9.307 | 11.263 |
| S21/H20 simple | 9.418 | 13.092 | 9.188 | 13.813 |
| S2/H5 simple | 9.800 | 11.272 | 10.776 | 11.526 |
| S21, Ocarbonyl–C4 closure, H5 | 10.453 | 14.613 | 2.490 | 6.668 |

Other tested neutral connectivities are documented in the full thermochemical tables. At r2SCAN, PI1 S3/H2 is 8.688; S2/H21 is 13.477; C20–C2 and C20–C4 small carbon cycles are 14.279 and 24.570; S21/C20–C5 closure is 15.951; the S5/C4–C21 and S5/C2–C21 four-member cycles are 17.427 and 19.878; O25–C2 is 25.986. For PI2, the corresponding values are 15.336, 16.200, 13.726, 26.628, 18.525, 16.144, 19.206 and 15.915. These are distinct graphs, not alternative labels for the lowest carbon cycle.

Within PI1 simple neutral products, C4/H5 is only 0.588 below C5/H4 using the primary entropy model (0.440 with hybrid electronics). Ordinary RRHO instead favors C5/H4 by 1.191; the 50 cm⁻¹ floor makes them essentially degenerate (C5 lower by 0.006). Thus the appropriate PI1 simple-product assignment is **unresolved C4/H5 versus C5/H4**, rather than a precise preferred site. This is separate from the C21 preference of the tested open anions.

Relative to the best tested open S21 anion, PI1 S2 anions lie 4.219–5.374 kcal/mol higher, S5/H2-type anion 8.102 higher, and S4/H5-type anion 12.958 higher. For PI2 the best S2 anion is 3.809 higher, the reactive S2/H21-type conformer is 4.757 higher, S5 anions are 4.160–7.537 higher, and S4 is 12.393 higher. The H labels on anions identify their valence/charge-localization starting representations, not an added proton. The nominal PI2 O4-anion optimization found an open S21 conformer **6.946 kcal/mol lower** than the original S21 conformer. This improvement was incorporated in both the r2SCAN and hybrid comparisons.

## Formation routes and ring-size contrast

For the C2–S pathway, the subsequent enolate closes at C5–C21 to make a new five-membered carbon ring. The first-order saddles have one imaginary mode (PI1 −300.21 cm⁻¹; PI2 −235.73 cm⁻¹) and closure distances 2.276 and 2.374 Å. The unstable-mode projections on that bond are substantial (absolute values 0.697 and 0.669). Relative to their selected reactive S2 anions, ΔG‡ is **23.104 for PI1 and 17.852 for PI2**; hybrid corrected values are **26.433 and 21.920**. Closure thermodynamics are **+2.911/−0.542** for PI1 (r2SCAN/hybrid), versus **−3.546/−5.887** for PI2. PI1 closure is therefore method-dependent in sign; PI2 closure remains favorable. This is evidence for easier and more thermodynamically persistent carbon cyclization in PI2, conditional on reaching the C2 adduct.

The 23.10 versus 17.85 comparison is a transition-structure height relative to selected low C2-adduct conformers. Endpoint refinement shows that PI2's IRC actually connects a higher-energy open conformer: it lies12.098 kcal/mol above the selected S2/H21-type reference. The elementary closure barrier from that connected minimum is5.754 kcal/mol (hybrid9.505), and the connected closed minimum is15.546 kcal/mol lower. Both endpoints are frequency minima, with C5–C21 distances3.214 and1.560 Å; the closed minimum matches the original cycle within0.099 kcal/mol. Proton-host and C2-configuration audits match. Conformational access to this reactive geometry is a separate requirement, so17.852 must not be described as an IRC-validated elementary local barrier from the low conformer.

Relative to separately solvated PI + MeS−, the carbon-closure transition structures lie17.636 kcal/mol (PI1) and15.530 (PI2); hybrid values are25.536 and23.477. These balanced heights retain a smaller PI2 advantage. They still do not prove that the complete formation route avoids a higher conformational or initial-addition bottleneck. No product selectivity is computed by applying Boltzmann weights to final neutral minima.

An alternative PI1 S5-adduct closure at C2–C21 gives a four-membered ring. Its candidate first-order saddle has −371.59 cm⁻¹, C2–C21 = 2.122 Å and ΔG‡ = **35.032 kcal/mol** relative to the matching S5/H2-type anion. This high barrier and the high product energy disfavor this particular closure compared with the five-member carbon route. It does not rule out every conceivable route from an S5 adduct.

The oxygen route is structurally different. Neutral O4 cycles contain S21 and O25–C4 (PI1) or O26–C4 (PI2), with the newly added proton at C5. Their putative unprotonated cycles do not persist. Release optimizations from short O–C scan structures give valid open minima, O···C4 = **2.674 Å for PI1 and 2.394 Å for PI2**, with lowest positive modes 22.38 and 23.52 cm⁻¹. Consequently, a low-energy neutral O4 product cannot be equated with barrierless enolate O closure. Protonation and O closure must be considered together.

Direct PI2 sulfur attack at C21 has a first-order saddle with −78.74 cm⁻¹ and S···C21 = 2.687 Å. Its IRC recovers the supplied reactant Z/E geometry on one side and a covalent C21 adduct on the other; endpoint optimization confirms a minimum with C21–S = 1.893 Å and lowest mode 31.96 cm⁻¹. The standard-state Gibbs barrier relative to separately solvated PI2 + MeS− is **5.446 kcal/mol** at r2SCAN but **16.435** with hybrid electronics. The electronic saddle is submerged (ΔE = −5.803). The large method change prevents a precise rate prediction.

The addition scans also test alternatives. PI2 C2 reverse addition restores the supplied Z/E substrate and shows a continuous relaxed path with no interior electronic maximum on the sampled interval. C5 scans for both substrates are shallow (sampled rises 1.689 and 1.791 kcal/mol). C4 scans have small interior maxima, but finite scan excursions are not free-energy barriers. These alternatives preclude assigning C21 as a unique kinetic winner solely from its lower anion energy.

Two PI1 reverse scans are unsuitable for direct selectivity claims: C21 dissociation switches sulfur attachment to C2 at the final point (C2–S = 1.946 Å), and the C2 reverse scan returns an E2,3 reactant rather than the supplied Z2,3 structure. Forward C2 scans from both faces of the specified Z geometry were added to resolve this ambiguity. A nonconverged PI1 C21 saddle search is not counted as a validated barrier.

## Second MeSH addition to PI1

The incremental free energy is **ΔG°₂ = G°(D) − G°(P) − G°(MeSH)**. The comparison retains the first sulfur site and original proton attachment; atom balance alone is insufficient to call a rearranged double adduct a direct second addition.

| Starting mono-adduct → double-adduct connectivity | r2SCAN G100 | hybrid G100 |
|---|---:|---:|
| S21/H20 → S4,S21/H5,H20 | −3.923 | −5.215 |
| S4/H5 → S4,S21/H5,H20 | −0.845 | −1.049 |
| S2/H3 → S2,S5/H3,H4 | −5.001 | −5.066 |
| S21/H20 → S3,S21/H2,H20 | +3.094 | +1.735 |
| S21/H20 → S2,S21/H5,H20 | +4.182 | +0.984 |

For the first line, the primary absolute terms in hartree are −1756.8521673400753 − (−1318.2072071625644) − (−438.638708826713), multiplied by 627.5094740631 kcal mol⁻¹ hartree⁻¹, giving **−3.9227818514 kcal/mol**. The corresponding RRHO and 50 cm⁻¹ values are −5.085 and −4.725. Thus this particular second addition remains favorable under the tested thermal and electronic changes. From the lowest simple C4 product, the smaller favorable increment is less secure against untested conformer/solvent corrections. Positive increments for other retained-site connectivities show that double addition is not uniformly favored.

The tested double endpoints were frequency and connectivity checked. Two S5/S21 optimizations exhausted their geometry-step limits without Hessians and were excluded; one was restarted with exact Hessians. No second-addition transition state or concentration-dependent kinetic model was calculated. These data support thermodynamic competitiveness, not a fast reaction, a large fraction or a predicted yield.

## Reliability and limitations

The most robust observations are connectivity-dependent: the neutral C5–C21 carbon cycle is lower than the tested simple products in both ring sizes, PI2 O4 is lower than its simple products, the unprotonated O4 structures open, and some PI1 second additions are exergonic. The PI1 simple C4/C5 order is demonstrably fragile. The carbon-closure transition-height difference above the selected low C2 conformers stays **4.51–5.25 kcal/mol** between the two electronic models and entropy variants, whereas the absolute PI2 initial C21-addition barrier changes by **10.99 kcal/mol**. This supports a relative transition-height trend more strongly than a unique initial-site prediction or absolute rate; the conformer qualification above limits its interpretation as competing elementary kinetics.

PI1 O4 lies 4.11–5.69 kcal/mol above the best simple product in the primary/hybrid models; PI2 O4 lies 2.99–1.53 below it. Carbon-cycle versus O4 ordering remains unchanged, but the PI2 gap changes from 2.49 to 6.67 kcal/mol. These shifts justify retaining competing cyclic connectivities and explicitly testing formation routes. They do not provide a calibrated statistical error bar.

MeSH protonation of the best S21 anion is endergonic at standard state: PI1 +11.689 kcal/mol at r2SCAN or +4.890 hybrid; PI2 +7.625 or +0.499. Neutral product energies therefore cannot be interpreted as an established thermodynamic-control distribution under an unspecified acid/base composition. An acidic workup, counterion or a different thiol/thiolate activity could alter the accessible neutral products, but none is assumed here.

Limitations include selected conformers rather than exhaustive solution ensembles; no explicit counterions or chloroform molecules; harmonic/entropy-floor approximations; hybrid single points rather than hybrid reoptimization; incomplete coverage of attack orientations and proton shuttles; and no experimentally specified concentrations. Finite scans establish only their observed paths. Failure to locate a route is not proof that every route is inaccessible. The final conclusions distinguish validated connections, suggestive scan paths and unresolved formation competition.

## Evidence and reproducibility links

The full numerical tables include absolute hartree terms, selected stereoisomer/conformer identities, mapped SMILES and native job identifiers: [thermochemical tables](../outputs/execution_jobs/job_92ed3f0c27324c2cac278c436545ccb5/outputs/final_thermochemistry_tables.json), [balanced profiles](../outputs/execution_jobs/job_971c32f1c2ac45439cd8d89471e3ccf2/outputs/complete_profiles.json), [quantitative sensitivities](../outputs/execution_jobs/job_64037a4ad01d48599cc4132b989bbace/outputs/quantitative_robustness.json), and [TS sensitivity](../outputs/execution_jobs/job_af1721fa62e1411dbdfd97195db11a8a/outputs/barrier_sensitivity.json).

Native evidence is retained at the original managed-job paths, including:

- PI1 lowest neutral carbon cycle: [input](../outputs/execution_jobs/job_b68d0f4874cd439a83f653bf74c5a49d/input.inp), [output](../outputs/execution_jobs/job_b68d0f4874cd439a83f653bf74c5a49d/stdout.log), [geometry](../outputs/execution_jobs/job_b68d0f4874cd439a83f653bf74c5a49d/input.xyz), [Hessian](../outputs/execution_jobs/job_b68d0f4874cd439a83f653bf74c5a49d/input.hess).
- PI2 lowest neutral carbon cycle: [output](../outputs/execution_jobs/job_f303948975394d1282333c6e5a0e6345/stdout.log), [geometry](../outputs/execution_jobs/job_f303948975394d1282333c6e5a0e6345/input.xyz), [Hessian](../outputs/execution_jobs/job_f303948975394d1282333c6e5a0e6345/input.hess).
- PI1 carbon-closure saddle: [input](../outputs/execution_jobs/job_a583123ea2aa44dc9415411555daf518/input.inp), [output](../outputs/execution_jobs/job_a583123ea2aa44dc9415411555daf518/stdout.log), [geometry](../outputs/execution_jobs/job_a583123ea2aa44dc9415411555daf518/input.xyz), [Hessian](../outputs/execution_jobs/job_a583123ea2aa44dc9415411555daf518/input.hess).
- PI2 carbon-closure saddle: [output](../outputs/execution_jobs/job_a4370e505c354ddda40c79765781f00b/stdout.log), [geometry](../outputs/execution_jobs/job_a4370e505c354ddda40c79765781f00b/input.xyz), [Hessian](../outputs/execution_jobs/job_a4370e505c354ddda40c79765781f00b/input.hess); [IRC output](../outputs/execution_jobs/job_c5f4fad323cd4c69b5916c92ec5d82cd/stdout.log).
- PI2 C21-addition saddle and connection: [saddle output](../outputs/execution_jobs/job_bf9244c6e65e49f1905e78b41bc276cc/stdout.log), [IRC](../outputs/execution_jobs/job_e023e48709044e9f8dc374be1ba32515/stdout.log), [product minimum output](../outputs/execution_jobs/job_a852430a494d41e2bbfd86910d3446f2/stdout.log).
- O4-anion release tests: [PI1](../outputs/execution_jobs/job_a8819c3d49554867bf5bef476c02b9cf/stdout.log), [PI2](../outputs/execution_jobs/job_93c2eed219c14f2aa56340a87d9fa68d/stdout.log).
- PI2 O4 proton-coupled TS attempt (inconclusive, nonconverged OptTS): [input](../outputs/execution_jobs/job_ba9d0fced3cd40f2a2d500e95136b828/input.inp), [output](../outputs/execution_jobs/job_ba9d0fced3cd40f2a2d500e95136b828/stdout.log), [final Hessian](../outputs/execution_jobs/job_ba9d0fced3cd40f2a2d500e95136b828/input.hess).
- Reservoir reference: [MeSH output](../outputs/execution_jobs/job_f325f70970cb480d892a6c89f34a2880/stdout.log). All other endpoint native jobs are indexed by the thermochemical tables and [results.json](results.json).

The [research plan](../research/plan.md), [method/correction log](../research/method_notes.md), [evidence index](../research/evidence_index.md), job manifests under `research/`, and complete programs under `code/` document the action sequence and retained pilot reuse. All scientific parsing, thermochemistry and sensitivity calculations used managed analysis jobs; native ORCA calculations were managed jobs. Convenience archives do not replace the original native files.

## Resource use and failed work

The resource envelope was48 logical cores,204800 MiB memory and no GPU. Independent ORCA jobs normally used4 cores and8000 MiB, up to12 simultaneous jobs. Runtime measurements show real multicore use; for example the failed PI1 proton scan used18768.0 s elapsed and67778.4 sampled CPU seconds. An archived, deduplicated sample of184 terminal-job receipts records400.76 CPU hours and110.35 summed job-wall hours, with maximum observed process-tree RSS26214.8 MiB. This sample is a lower-bound accounting snapshot, not the complete final ledger; see [resource summary](../outputs/execution_jobs/job_7f18f14989184c3098c32add73e7d02f/outputs/resource_usage_summary.json).

Failures are retained and excluded from claims where appropriate. These include an initial threaded TBLite crash, a rejected ORCA pilot with extended-XYZ columns, geometry-limit double-adduct optimizations, a nonconverged PI1 C21 saddle, one incomplete O2 scan, and explicit proton scans that exceeded geometry limits. Parser failures were corrected and analysis rerun using the same native calculations. The correction log distinguishes technical failures from scientific changes of connectivity. In particular, a cross-isomer second-addition difference and a mismatched S5 saddle reference were corrected before interpretation.

The PI2 carbon-connection qualification is supported by the [endpoint Hessian/energy analysis](../outputs/execution_jobs/job_2581ec65807743cb9edbfa5b72cf7bce/outputs/carbon_endpoint_analysis.json), [proton/conformer audit](../outputs/execution_jobs/job_41576a4dcbc344f3811d63ff539b5b17/outputs/carbon_connection_audit.json) and [hybrid connected-barrier analysis](../outputs/execution_jobs/job_de9cbbf9d3854275ae7e41ba49550d10/outputs/connected_hybrid_analysis.json). Native endpoint outputs: [closed](../outputs/execution_jobs/job_3906d96922834c62a7b615be5d642195/stdout.log), [open](../outputs/execution_jobs/job_7e430c1d20c3414abf5896085b08833a/stdout.log).

The completed forward PI1 C2 scan starts from the supplied Z/E reactant-side geometry and reaches a C2–S bond of1.850 Å. Its sampled electronic maximum is6.405 kcal/mol above the first3.65 Å point, with net scan descent3.081 kcal/mol. This repairs the reverse-scan stereochemical ambiguity at the level of a finite relaxed path; it does not establish an exact Gibbs barrier. [Geometry audit](../outputs/execution_jobs/job_1f4531a18a98481082dbf48a15be1fe6/outputs/PI1_forward_geometry_summary.json).

C4-addition saddles and IRCs now support competing simple-addition routes for both substrates. PI1 has one imaginary mode−29.60 cm⁻¹, C4–S1.995 Å and ΔG‡7.829 kcal/mol (hybrid12.429); PI2 has−98.51 cm⁻¹, C4–S2.202 Å and ΔG‡6.914 (hybrid15.660). These are referenced to separated PI + MeS−. Both IRCs converge on each side and retain parent Z/E where the alkene survives. Their near endpoints have C4–S1.966/2.354 Å for PI1 and1.988/2.628 Å for PI2. Product-side reoptimization is used to distinguish covalent minima from loose complexes. [Saddle analysis](../outputs/execution_jobs/job_775b15d1f96847e8b3d8eee579c68e70/outputs/site4_ts_analysis.json), [IRCs](../outputs/execution_jobs/job_7e8749f755514e52aa9c286fb6b6e7a2/outputs/site4_irc_analysis.json).

For PI2, r2SCAN favors C21 over C4 initial attack by1.469 kcal/mol; hybrid electronics favors C4 by0.775 kcal/mol. This reversal is direct quantitative evidence that initial-site selectivity is unresolved within the tested models, even though both routes have computational support. The carbon-cycle endpoint preference must not be used to erase this competition.

The matched connected-endpoint comparison is:

| Quantity, kcal/mol | PI1 r2SCAN | PI1 hybrid | PI2 r2SCAN | PI2 hybrid |
|---|---:|---:|---:|---:|
| Connected open conformer above selected low S2 reference | 7.782 | 7.997 | 12.098 | 12.415 |
| Elementary closure barrier from connected open minimum | 15.322 | 18.435 | 5.754 | 9.505 |
| Closed anion minus connected open minimum | −4.869 | −8.539 | −15.546 | −18.303 |

For hybrid reaction energies the original low closed-anion geometry is used; it differs from the reoptimized IRC closed endpoint by only0.001 kcal/mol (PI1) or0.099 (PI2) at r2SCAN G100. These differences are small beside the closure trend. Both connected open and closed endpoints are converged frequency minima; the anion H-host audit confirms no proton migration. [PI1 connection audit](../outputs/execution_jobs/job_5dda42e68dc147089eb1789c14be01e5/outputs/PI1_carbon_connection_audit.json), [PI1 hybrid connection](../outputs/execution_jobs/job_1725e5c9888647debf4647f208fc7243/outputs/PI1_connected_hybrid_analysis.json).

Thus PI1's tested carbon closure is slower locally and less favorable relative to lower open conformers than PI2's, although it is accessible from its connected reactive conformation. Simple C4/C5 routes remain credible competitors. PI2 supports carbon cyclization once the reactive C2 conformer is reached, while C21 and C4 simple addition remain competing initial branches. An exclusive PI1-simple/PI2-cyclic product dichotomy is not established by these data.

## Final route updates and direct answer

The final route checks refine the formation interpretation. For PI1, simple proton transfer from MeSH to the S21 anion has a first-order saddle at −1016.9 cm−1 and a separated-reference ΔG‡ of 22.688 kcal/mol (r2SCAN G100). Its IRC converges in both directions. The product-side endpoint has C20–H = 1.110 Å, S–H = 2.663 Å and C21–S = 1.833 Å; the other endpoint has C20–H = 2.511 Å, S–H = 1.355 Å and C21–S = 1.890 Å. Thus it connects C21 sulfur addition/protonation with the C20-protonated simple product under the MeSH/MeS− reservoir. The local product-side barrier is 5.079 kcal/mol. The separated-reference height is the appropriate balanced quantity for comparing to PI1 + MeS− + MeSH; it is not a measured rate.

A repaired PI1 proton-coupled O4 saddle has one imaginary frequency, −692.0 cm−1, and ΔG‡ = 22.700 kcal/mol from the same separated S21 anion + MeSH reference. Its two-sided IRC reaches the intended cyclic graph: O25–C4 = 1.494 and 1.632 Å, C21–S = 1.864 and 1.868 Å, with the supplied Z2,3/E4,5 alkene stereochemistry retained. The O4 cyclic class is therefore route-supported for PI1. Its endpoint remains 4.113 kcal/mol (r2SCAN G100) or 5.687 kcal/mol (hybrid) above the best PI1 simple product, so endpoint stability favors simple PI1 products even though both proton routes are accessible. The proton-route saddle competition is weak: O4 minus simple is +0.012 kcal/mol at r2SCAN G100 and +0.726 kcal/mol with hybrid electronics.

C2 carbon-cyclization access was also checked independently. Terminal-enolate torsion scans preserve C2–S and proton hosts; their finite electronic rises are 9.905 kcal/mol for PI1 and 3.986 for PI2. Constrained reverse scans recover the supplied Z2,3/E4,5 geometry, with rises of 6.836 and 4.855 kcal/mol. These are finite relaxed electronic paths. They support possible access to the C2 branch, while the validated local C5–C21 closure barriers remain 15.322 (PI1) and 5.754 (PI2) kcal/mol at r2SCAN. A dedicated PI2 O4 proton-coupled OptTS/Freq job terminated normally but did not converge its geometry optimization; its final Hessian had one large negative mode (−841.82 cm−1) only after a sequence of nonstationary optimization geometries. It is therefore an inconclusive TS attempt, with no IRC or barrier value admitted as evidence. PI2 O4 stability and unprotonated O4 opening remain endpoint/route-qualified rather than IRC-validated.

The resulting assignments are: PI1 simple neutral monoaddition is unresolved between C4–S/C5–H and C5–S/C4–H (0.588 kcal/mol apart at primary G100; 0.440 hybrid; 1.191 in unmodified RRHO; 0.006 with a 50 cm−1 floor). PI1 also has a lower C2/C5–C21 carbon-cycle endpoint and a higher but accessible C21/O25–C4 cyclic endpoint. PI2 has a lower C2/C5–C21 carbon cycle and a favorable C21/O26–C4 endpoint, but C4 and C21 initial sulfur-addition barriers reverse order between r2SCAN and hybrid electronics; a unique PI2 formation winner is unresolved. The second PI1 MeSH addition remains thermodynamically competitive for retained-site connectivities, especially S21/H20 → S4,S21/H5,H20 (−3.923 kcal/mol r2SCAN; −5.215 hybrid), without implying a rate or product fraction.
