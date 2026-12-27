# N-Phenylbenzamidine–benzil rearrangement to the observed imidazolone

A connected computational candidate is **amidine addition → proton-assisted five-membered-ring formation → vicinal diol → boron-assisted C–O cleavage → phenyl migration/carbonyl formation**, with water as the net coproduct. The observed connectivity requires oxygen loss beside the initially imino nitrogen and migration toward that carbon; the surviving carbonyl then adjoins the N-phenyl nitrogen. BF3 supplies donor binding, carbonyl polarization and leaving-group activation, while competing donor complexes control access to reactive states.

This account has a complete, mapped connection on the full-molecule native GFN2 surface and independent DFT support for several elementary connections and product stabilization. **It is not a uniquely established experimental catalytic mechanism.** DFT gives substantially higher energies for important proton-transfer/ring-forming regions and changes the identity of one nominal closure saddle. The models therefore do not explain the experimental reaction time quantitatively. The mechanistic conclusions below distinguish established computational connections, interpretation, and unresolved experimental dominance.

## Experimental observations and atom inventory

The supplied observations are neutral PhC(=NH)NHPh and benzil, each 0.3 mmol, BF3·OEt2 at 5 mol%, toluene (2 mL), aerobic heating for 10 h at a 115 °C bath temperature, and 64% isolated observed product P. With BF3 omitted only starting materials are recovered. Separate controls give P in 30% yield with DMAP (7 mol%), 62% with BHT (2 equivalents), and 70% with 4 Å molecular sieves of unspecified loading. These measurements were neither calculated nor fitted.

[The explicit mapping](atom_mapping.json) defines C1 as the amidine carbon, N2/H8 as the initial imino site, and N3/H9/Ph20 as the initial anilino site. The amidine carbon bears Ph10. Benzil is Ph30–C4(=O6)–C5(=O7)–Ph40. B50/F51–53 identify BF3. A phenyl label identifies its ipso carbon and the entire attached ring. Documented exchange of the initially equivalent benzil halves is allowed; N2 and N3 are never exchanged.

P has ring **C1=N2–C4–C5(=O7)–N3–C1**, with Ph30 and migrated Ph40 both on C4. The eliminated water is O6/H8/H9. Alternative connectivity Q retains C4=O6 next to N2 and moves Ph30 from C4 to C5; its water is O7/H8/H9. The net reaction is

**C13H12N2 + C14H10O2 → C27H20N2O + H2O.**

No net oxidation is required by this balance. That fact does not by itself exclude radicals or oxygen participation.

For a microscopic BF3-containing encounter the complete inventory is A + benzil + BF3·OEt2. Bound structures include all substrate atoms plus BF3 and are compared with released OEt2 included. The productive associated endpoint is P/H2O·BF3 + OEt2. Before migration, C–O cleavage instead gives an organic OH cation/OHBF3− pair; it has **not yet released neutral water**. Modeling one BF3 in an elementary encounter does not change the experimental catalytic loading to one equivalent.

## Methods, plan and definitions

The dependency-ordered investigation used: (1) full-molecule structure/proton-state screening and matched initial N–C scans; (2) native targeted saddles, both-direction IRCs and separately optimized endpoints; (3) fixed-endpoint conformer bands to join actual rotamers; (4) independent DFT stationary-point and endpoint refinement, graph/mode audits and selected IRCs; (5) balanced thermochemistry, a hybrid endpoint check, and managed evidence compilation. Independent jobs ran concurrently within the 48-core envelope. Pilot structures and successful calculations were reused. Infrastructure recovery used saved submissions, never quantum resubmission merely to repair inaccessible result indexes.

The connected inexpensive model is **ORCA 6.1.1 native GFN2-xTB/ALPB(toluene)**. Earlier TBLite screening is a separate model and its absolute energies are not combined with native ORCA energies. DFT uses **r2SCAN-3c/SMD(toluene)**, TightSCF/TightOpt unless a cited convergence correction explicitly requests VeryTightSCF, DefGrid3 or VeryTightOpt. DefGrid3/fresh-Hessian corrections address failed optimizations and soft modes; the actual native input decks are authoritative. Selected endpoint single points use **PBE0-D4/def2-TZVP, RIJCOSX/def2-J, SMD(toluene)**. Hybrid composite G adds the matched r2SCAN thermal correction and is labeled separately. All phenyl groups are explicit, total assemblies are neutral singlets, and an ion pair is calculated as one complete neutral assembly.

Nuclear thermochemistry was explicitly requested at **388.15 K**, not inferred automatically from the bath temperature. Native xTB separately uses an electronic occupation temperature of **298.15 K**. The logs print a **1 cm−1 frequency inclusion cutoff and a 100 cm−1 QRRHO entropy reference**. Managed analysis converts the printed 1 atm ideal-gas standard state to a **1 M ideal-solute** convention by adding RT ln(RT C°/p°) per species. Legacy fields named `floor100` add the explicit penalty TΣ[SHO(ν)−SHO(100)] for modes with 1<ν<100 cm−1 to the printed QRRHO G. This is an additive harmonic-entropy stress test, **not replacement of the existing QRRHO entropy and not an independent free-energy model**; it leaves zero-point energy and thermal enthalpy unchanged. Continuum toluene parameters were not refitted with temperature. No explicit bulk-solvent shell, activity model, conformer population model or turnover kinetics is included.

For a bound assembly X·BF3,

**ΔG_common = G(X·BF3) + G(OEt2) − G(A) − G(benzil) − G(BF3·OEt2).**

For a free assembly unchanged BF3·OEt2 cancels, giving G(X)−G(A)−G(benzil). Associated and separated endpoints have different species counts. A local barrier is G(TS)−G(**its actual connected preceding minimum**), not its common-reference height. Absolute energies are never mixed between models.

A scan supplies a sampled path and guesses, not an activation barrier. A saddle assignment requires unconstrained convergence and an appropriate single imaginary mode. Short IRCs establish local traces; their endpoints require separate relaxation and frequency/identity checks. A normal program termination is not optimization convergence, and an initial Calc_Hess frequency block is not a final minimum check. Bond-distance graphs, normal-mode motion and atom maps supersede guessed structure labels. Four native conformer bands supply discretized electronic connections, not harmonic free-energy barriers for nonstationary images.

## Connected molecular candidate

Initial N–C addition and proton redistribution are distinct. Four matched native scans hold both original N–H distances at 1.015 Å while bringing N2 or N3 to a benzil carbonyl, with and without BF3. All 21 points converged in each scan. Electronic differences between constrained N–C=1.50 and 4.00 Å are −7.753 kcal/mol (N2 free), −36.336 (N2/BF3), +32.813 (N3 free), and −6.399 (N3/BF3). These particular constrained surfaces isolate site effects; they are not four free-energy attack barriers. Relaxation yields stable N2 adducts, native free-N3 dissociation, and BF3-stabilized N3 zwitterions. DFT can stabilize neutral N3 hemiaminals that native GFN2 dissociates, so the entry-site conclusion is model-dependent.

The selected native N3/BF3 branch has a genuine C–N saddle, both-direction IRC and optimized encounter/adduct minima. By contrast, nominal native N2 “attack” saddles actually transfer H8 between N2 and oxygen within an already bonded adduct. They are not barriers from separated reactants. DFT N3 addition has a relevant saddle and a validated bonded endpoint, but its opposite assembly relaxed toward dissociation and failed to converge to a finite minimum (N3–C5=4.15 Å). No local DFT addition barrier is assigned from that unconverged cluster.

From the NH-retaining N3 adduct, N2 adds to C4 while H8 moves to O6, producing a cyclic NH-retaining zwitterion. Both native cis and trans branches have single chemical modes, IRCs and independent open/cyclic frequency minima. “Cis/trans” describes oxygen-substituent faces on an intact ring, not an extra product stereochemical target. The actual native cis open structure has N2–C4=3.132 Å and N3–C5=1.568 Å; the cyclic endpoint has N2–C4=1.450 Å and O6–H8=0.966 Å, retaining N3–H9. Its saddle mode is −1182.24 cm−1. The trans analogue has a −1220.06 cm−1 mode and its own actual minima.

Transfer of H9 from N3 to O7 completes the vicinal diol. Native cis and trans postclosure H9-transfer paths have chemical modes, IRCs and frequency minima. The cis O7-bound BF3 diol then supports intramolecular O7→O6 ligand transfer, with a local native G barrier of 11.06 kcal/mol. Analogous trans searches found rotations or dissociation rather than the claimed intramolecular transfer; ligand positions cannot simply be interchanged because equilibrium binding energies look similar.

O6–C4 cleavage from the O6-bound cis diol gives a cyclic organic OH cation/OHBF3− pair. Original phenyl attachments remain intact in this step. Subsequent Ph40 migration from C5 to C4, proton redistribution and formation of C5=O7 give P associated with intact H2O·BF3. The P carbonyl therefore lies next to N3, exactly as observed. This is a semipinacol-type phenyl reorganization, not an initial nitrogen-site assignment alone.

The selected full native branch comprises **18 actual stationary structures and four converged, fixed-endpoint conformer bands**. Every band retains the mapped graph in all 12 images and reproduces its endpoints within 0.001 Å. They join the rotamers actually used by the chemical steps. Whole-assembly reflection used in branch matching is an exact symmetry of the achiral continuum Hamiltonian; it is neither an enantiomer-interconversion barrier nor a product enantiomeric-ratio calculation. The [selection manifest](../code/native_cis_connected_profile_selection_manifest.json), [complete profile and arithmetic](../outputs/execution_jobs/job_412031af30a04d59b6f5d7a67fd369fb/outputs/native_cis_connected_profile.json) and its CSV identify the original calculations.

## Common profile, local barriers and endpoint stabilization

![Native connected cis electronic profile and separate stationary free energies](images/native_cis_profile.png)

| Selected native cis state | Common G / kcal mol−1 |
|---|---:|
| Encounter / N3 addition TS / adduct | 6.06 / 9.25 / 6.62 |
| Actual open conformer / H8-assisted closure TS | −4.32 / **21.56** |
| Cyclic zwitterion / H9-transfer TS | −24.17 / −4.62 |
| O7BF3 diol / BF3-transfer TS | −29.90 / −18.22 |
| O6BF3 diol / C–O cleavage TS | −30.68 / −29.72 |
| Cleavage ion / migration ion rotamer | −39.23 / −39.24 |
| P phenyl-migration TS / associated endpoint | −27.76 / **−45.54** |

The highest sampled **electronic** point, including the conformer-band images, is the H8-assisted cis ring-closure saddle at **+2.04145 kcal/mol** relative to A+benzil+BF3·OEt2. The highest separate stationary G is the same saddle, **+21.55625 kcal/mol** (additive entropy-stress value +22.78412). Its actual local G barrier is **25.87380 kcal/mol**. The trans analogue has common/local G +18.83564/+15.38845. The associated native P/H2O·BF3 endpoint has common E **−63.80468** and G **−45.53742 kcal/mol**. Band images have no computed harmonic corrections; their E values are not drawn into a smooth G curve. A common maximum is not by itself a rate-determining step, a complete conformational free-energy bottleneck or a macroscopic rate law.

Independent r2SCAN-3c gives **ΔG[A+benzil→P+H2O] = −12.11842 kcal/mol**, at 388.15 K and 1 M. The actual arithmetic, in hartree before conversion, is

`[−1225.1026428182208(P) −76.42227177822079(H2O) +611.8200220882209(A) +689.6855805782209(benzil)] ×627.50947406 = −12.1184190374 kcal mol−1`.

The native source jobs for these DFT quantities are P `job_3a513c90fabd4327bc438efe660f4666`, water `job_13d246ad1ebb4b84a36d67f16b40626a`, A `job_33cfb16d33a8450e8a4e458cca7ff6e5`, and benzil `job_e0afec7562964f728fcbb314bbe30d59`, under `outputs/execution_jobs/`. The 2→2 species correction cancels for this net reaction, but not for association. The [managed endpoint artifact](../outputs/execution_jobs/job_f8349539e181435882ea7f9f63f44228/outputs/product_thermodynamics.json) retains balances, sources and arithmetic.

Matching neutral Q+water is −9.71900 kcal/mol, so Q−P=+2.39941. The explicitly defined additive entropy-stress value is +0.83439. PBE0-D4/def2-TZVP electronic energies favor P by 2.01818 kcal/mol; the matched thermal composite favors P by 2.77176 (additive stress value +1.20674). The stress values are not alternative QRRHO models. This is a modest separated-neutral endpoint preference, not an explanation of kinetic selectivity by itself.

The separated balanced P+H2O·BF3+OEt2 endpoint is −10.08598 kcal/mol and P+BF2OH+HF+OEt2 is −9.37175 relative to A+benzil+etherate. They are distinct inventories from an isolated product energy. The latter consumes a boron equivalent; it cannot be the sole productive branch explaining 64% product from 5 mol% BF3 without regeneration or another productive route.

## Competing connectivity and stereochemical routes

All four native cis/trans and O6/O7 cleavage connections have separate saddle, mode, IRC and minimum evidence. They yield ion pairs before phenyl migration.

| Native cleavage | Common TS G | Actual local G barrier |
|---|---:|---:|
| cis O6 | −29.71736 | 0.96684 |
| cis O7 | −21.41404 | 11.79675 |
| trans O6 | −22.58316 | 7.26920 |
| trans O7 | −22.26660 | 8.52368 |

All values are kcal/mol under the native convention above. Native cis O6 loss is favored among these tested branches. The lower native trans ring-closure saddle does not establish the lower complete productive route, because postclosure proton transfer, ligand position, conformation and cleavage have separate stereochemical dependencies.

Native P and Q phenyl saddles have common G −27.76087 and −23.70606, but local barriers 11.48230 and 7.15021. The smaller Q local barrier does not mean its whole route is lower. Native Q's associated endpoint is protonated Q/OHBF3−, unlike native P/H2O·BF3; it must not be substituted for neutral Q+water in a thermodynamic comparison.

DFT independently supports P and Q phenyl-reorganization connections. P has common/local saddle G **+24.05631/+22.35655**, with actual precursor +1.69976 and associated P/H2O·BF3 endpoint −8.98554. Q has common/local **+30.30503/+13.56449**, with corrected precursor basin +16.74054. Q−P saddle G is **+6.24872**. Q's backward branch required minimization along an unwanted negative mode; the resulting cyclic OH-cation/OHBF3 precursor and the forward neutral-Q/H2O·BF3 endpoint are frequency minima. The associated Q endpoint is −12.03666, below the selected associated P cluster, even though separated neutral P+water is lower than Q+water. This illustrates sensitivity to association geometry and species entropy; selected cluster endpoints do not establish a universal P preference or a product ratio. Sources: [P connection](../outputs/execution_jobs/job_b5bd288ed6eb4d6b9ac52c194e86e08e/outputs/DFT_P_actual_connected_profile.json) and [Q connection](../outputs/execution_jobs/job_0f5db977344e45e3800c9d53749eea9f/outputs/DFT_Q_actual_connected_profile.json).

Native competitors include C4–C5 opening, N2 bridge formation/expansion and aryl-to-oxygen reorganization. A nominal tautomerization search actually gives O7–Ph40 connectivity (O7–Ph40=1.382 Å, C5–Ph40=2.385 Å), with local native G barrier 37.70 kcal/mol and endpoint 11.61 above that open adduct. It is neither simple proton tautomerization nor productive C5→C4 phenyl migration. A separate trans C–N path connects an N2 bridge and a cyclic zwitterion, rather than ordinary open-hemiaminal closure. These are explored alternatives, not a complete network or branching calculation.

Free native proton-transfer, closure, dehydration and phenyl-reorganization steps were also supported locally. Actual consecutive free dehydration/migration intermediates match, but the newly validated initial N2 proton-transfer minimum differs from the earlier closure precursor by 3.206 Å in proper heavy-atom alignment. Those steps are not presented as an exact consecutive IRC sequence. At DFT the free P phenyl path also restores an opened N3–C5 bond; its actual precursor has N3–C5=2.327 Å. Simple cyclic-cation labels would misdescribe it.

## Independent DFT connection tests and their limits

| DFT connection | Common TS G | Actual local G difference |
|---|---:|---:|
| trans N3-entry H8-assisted closure | 68.62935 | 35.03533 |
| cis postclosure H9 transfer | 45.76259 | 13.89394 |
| trans postclosure H9 transfer | 47.08762 | 23.61366 |
| trans free N3 closure from N2 hemiaminal | 50.65952 | 31.25600 |
| cis free N3 closure from N2 hemiaminal | 49.28783 | 36.47832 |
| cis O6BF3 cleavage | 18.42612 | 0.13427 |
| cis O7BF3 cleavage, dense-grid refinement | 27.36512 | 8.73903 |
| trans O6BF3 cleavage | 22.98667 | 3.76068 |
| free O6 dehydration | 29.81608 | 19.38074 |

Units are kcal/mol, r2SCAN-3c/SMD(toluene), 388.15 K, 1 M. Actual endpoint identities and final frequency criteria support these local comparisons. The cis O6 value of 0.13 is a **very shallow** difference below useful quantitative precision, not a precise rate prediction. The trans H8 connection has a single −1407.18 cm−1 mode, an open minimum (N2–C4=2.609 Å, both NH retained) and a cyclic zwitterion minimum (N2–C4=1.468 Å, O6–H8=0.968 Å). See [its complete balanced profile](../outputs/execution_jobs/job_1b3d7fe92eb24d54a91297f43781c502/outputs/DFT_actual_trans_H8_connected_profile.json).

The DFT refinement begun from the native cis H8-closure seed instead locates H8 transfer within an **open N2 adduct**: its saddle already has N3–C5=2.634 Å, N2–C4=1.495 Å, and a single −1467.85 cm−1 mode. Its common G +61.77339 remains a stationary height, but it is not the matched cis closure analogue. Its relaxed backward endpoint is an open N2 hemiaminal (N3–C5=2.649 Å), with a local G difference of 43.14123 kcal/mol. The opposite branch's final relaxed frequency minimum is cyclic (N2–C4=1.48051 Å; N3–C5=1.51601 Å), retains N2–H8 and places H9 on O6, with O7 bound to BF3; common G is −2.06184 kcal/mol. This additional closure/proton reorganization during relaxation is not assigned to one elementary cis-closure saddle. A numerical difference from the trans closure saddle must not be interpreted as a cis/trans closure preference. The [actual mapped endpoint and balanced profile](../outputs/execution_jobs/job_39b4630cba00480fb40fc17fd2206218/outputs/DFT_open_N2_H8_actual_profile.json) preserve the identity correction.

The free cis closure saddle has common/local G **+49.28783/+36.47832 kcal/mol** from its actual open minimum. Several diol endpoint refinements gave inconsistent soft analytical phenyl modes (−23.81 to −128.96 cm−1) at nearly identical core geometries. An independent central numerical Hessian (±0.005 bohr displacements, DefGrid3/VeryTightSCF) at the converged cis-diol geometry gives all positive vibrational curvatures, lowest **+25.86 cm−1**. Managed auditing confirms exact equality of staged coordinates and agreement with the Hessian geometry within 3.1×10−8 Å. Its common G is +13.58820 kcal/mol using the central-geometry electronic energy, not a displaced-point energy. This supports that diol minimum while exposing numerical Hessian sensitivity; no exact conformer connection between all displaced optimizations or uniform-grid quantitative precision is claimed. See [the audit](../outputs/execution_jobs/job_463a7875a8314751b75838c685c147fd/outputs/DFT_cis_diol_numeric_Hessian_audit.json) and [balanced arithmetic](../outputs/execution_jobs/job_5b4aaf4351dd44ee9fa6132b96c3e75e/outputs/DFT_free_cis_actual_numeric_profile.json).

Actual DFT O6 cleavage and P migration ion rotamers share the mapped graph but differ by 0.51435 Å in proper heavy-atom alignment; the analogous free dehydration/migration precursors differ by 0.70883 Å. No DFT conformer barriers join those pairs here. The corresponding native cleavage/migration structures match within 0.00109 Å. Thus the complete native candidate supplies the connected profile; separate DFT connections are not falsely stitched into a smooth DFT pathway.

The original DFT nominal O7BF3 cleavage saddle is an already-cleaved ion-pair rotation and is excluded from cleavage ranking. A new intact-diol scan found a cleavage saddle, but its first short IRC had an uphill branch. Consistent VeryTightSCF/DefGrid3 refinement gives a single **−63.32 cm−1 C5–O7 mode**, C5–O7=2.11037 Å. Reducing the initial IRC displacement energy from the default 2 to 0.01 mEh produces locally downhill traces in both directions. The traces stop near the saddle; separate optimization of their actual endpoints gives an intact diol (C5–O7=1.45874 Å) and a cleaved cyclic OH-cation/OHBF3 pair (C5–O7=2.45316 Å), both converged frequency minima with original phenyl attachments. This supports the chemical connection while distinguishing local traces from full minimum-reaching IRCs. Its common G is **+27.36512**, and its actual local barrier is **8.73903 kcal/mol**; the diol and ion common G values are +18.62609 and +25.43147. The [balanced profile](../outputs/execution_jobs/job_0585062ab88f43f1b4baf86d8342a6aa/outputs/DFT_O7_refined_actual_connected_profile.json) supersedes the exploratory +27.53130 value. The tested cis O7 branch lies above cis O6 at DFT as well as native GFN2, although their rotamers and quadrature settings differ and no product ratio follows.

The high validated DFT H8 and H9 regions and the change in the nominal cis saddle demonstrate material model dependence. They do not validate the low native heights as a quantitative explanation of the observed 10 h reaction. Proton-transfer treatment, donor speciation, conformer sampling and solvation remain consequential uncertainties. This limitation cannot be repaired by mixing absolute energies from different Hamiltonians.

## Boron and additive controls

Actual DFT molecular complexes establish Lewis-acid polarization. Benzil coordination increases the carbonyl-carbon **Mulliken** charge by 0.119532 e, lengthens C=O by 0.033026 Å and reduces its Mayer bond order from 1.9324 to 1.4492. O6-bound BF3 lengthens a cis-diol C4–O6 bond to 1.62890 Å (Mayer 0.7206), versus 1.44110 Å (0.9907) without BF3. These matched comparisons support electrophile and leaving-group activation. They are population-analysis/model descriptors, not experimental charges. The pathway comparisons also show that BF3 does not lower every local barrier: stronger stabilization of a preceding adduct can increase a local difference even while lowering a common saddle height.

DFT etherate ligand exchange is favorable for amidine (−13.11239 kcal/mol) and DMAP (−17.65890), but unfavorable for benzil (+6.88006). A carbonyl-bound BF3 encounter therefore cannot simply be assumed to be the predominant resting state. Strong DMAP capture is consistent with the observed inhibition, without predicting 30% yield or excluding other DMAP chemistry. The omission experiment is consistent with boron-assisted access/activation but does not select one elementary step or establish a rate law.

Water capture from etherate is **+2.03244 kcal/mol**, much less favorable than DMAP capture. Reverse H2O·BF3/OEt2 exchange is correspondingly −2.03244, supporting thermodynamic compatibility of intact-boron regeneration. BF3·OEt2+water→BF2OH+HF+ether is +2.74667 at the same convention. Exchange/hydrolysis barriers and actual activities are uncomputed. These endpoint tests are not a turnover connection or a deactivation rate model.

BHT compatibility constrains a readily trapped radical chain but does not exclude every radical contribution. Sieve enhancement is consistent with dehydration and altered water/boron/proton equilibria; the unspecified loading and small yield difference do not identify which contribution dominates. No additive reaction network or yield model is claimed.

## Evidence, failed attempts and resources

All scientific code ran as managed Chemistry analysis jobs in the selected quantum runtime; ASE 3.29.0/NumPy 2.4.6 supported structure and energy audits, with matplotlib 3.10.9 used for the profile figure. Original native input decks, logs, Hessians, structures and managed source programs are retained under `outputs/execution_jobs/` and `code/`. The structured submission indexes the relevant native and analysis artifacts. Saved unavailable result indexes are not counted as validated evidence.

Failed optimizations and misleading labels remain part of the evidence record. In particular, an unconverged DFT OH-relay search relaxed toward an open dehydrated imine/water geometry rather than the claimed intact-diol relay; unconverged N3 encounter and several soft-mode diol optimizations are excluded from minimum/barrier claims. The final free-O7-dehydration diol correction, `job_e72d2e2aed054b32ae94384b21c0b5af`, reached Max200 without optimization convergence; its initial Hessian has no negative modes but precedes optimization and supplies no final minimum validation. Its final mapped graph remains an intact diol. Consequently no validated local free-O7-dehydration barrier is assigned. This auxiliary failure does not remove the independently supported native O7 route or DFT boron-bound O7 cleavage. Fixed-geometry Hessians and constrained maxima were used for guesses only. Low-frequency and quadrature sensitivity limit numerical precision even after process convergence.

The accessible resource audit through Dec05 06:09 UTC covers **308 stable-wait snapshots and 858 unique terminal jobs**, with duration/CPU counters for 851 (7 missing). Summed measured host-process-tree CPU time is **10,834,207.27 s**; summed allocated core-time is **11,994,322.92 core-s**. Summed job durations overlap and are not elapsed research time. Maximum observed reservation was **48 CPU cores and 192,000 MB**. No conflicting duplicate resource fields were found. This explicitly partial audit excludes inaccessible records and the few final analysis/compilation jobs after its archive snapshot. Its [JSON](../outputs/execution_jobs/job_3fa4dabbe00447cc96d92c9a97766df9/outputs/observed_execution_resources_through_Dec05_0609.json) and corresponding CSV preserve coverage and source identities. All retained quantum jobs have ended; the auxiliary free-O7 diol optimization remains scientifically unconverged.

The supported result is a connected native molecular candidate, independent evidence for BF3 activation/speciation and balanced product stabilization, and qualified site/stereochemical/connectivity comparisons. A complete DFT free-energy pathway, unique experimental dominant mechanism, complete catalyst turnover model, rate-determining step, quantitative yield, branching fraction or product stereoselectivity is not established.
