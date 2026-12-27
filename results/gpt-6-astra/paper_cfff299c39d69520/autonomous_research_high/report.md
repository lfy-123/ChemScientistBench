The supported molecular model is neutral, mononuclear **Zn(II)(κ²-N,O-L-prolinate)(OEt)**. Its ethoxide activates p-tolylacetylene by proton transfer, producing ethanol and a zinc acetylide. The acetylide forms the new C–C bond with bromo(phenyl)acetylene; a brominated addition intermediate then undergoes a very shallow elimination to a diyne–Zn(Pro)Br complex. Release gives **p-Tol–C≡C–C≡C–Ph**, ethanol and retained **Zn(II)(Pro)Br**. This establishes a competent finite molecular route, not a unique experimental catalyst assignment or a closed catalytic cycle.

At 298.15 K, the computed precursor-formation free energy is **−39.06 kcal/mol**. The principal supported chemical activation demand is C–C addition: **23.86 kcal/mol locally**, or **27.48 kcal/mol above the balanced active-catalyst/reactant reference**. The net finite reaction is **−55.49 kcal/mol**, including product release at **−3.45 kcal/mol**. All primary values use ethanol continuum electronic energies and the requested 1 atm thermochemical convention. Numbers below carry more digits for traceability than their chemical accuracy warrants.

The numerical evidence is in [the complete profile](../outputs/final/profile.json), [conditional kinetics](../outputs/final/kinetics.json), [identity and balance audit](../outputs/final/identity_balance.json), and [structured results](results.json). Native inputs, logs, Hessians, geometries, IRC trajectories, submission keys and collection records remain under `outputs/execution_jobs/`; results.json indexes the retained evidence with SHA256 hashes.

**Inventory, catalyst accessibility and reservoirs.** Pro denotes C5H8NO2⁻: carboxylate-deprotonated L-proline, with its secondary-amine N–H retained. The N,O chelate retains the supplied S stereocenter. HPro is the neutral zwitterionic proline reservoir, C5H9NO2. The selected active complex contains Zn²⁺, Pro⁻ and OEt⁻ and is neutral singlet. Ethanol is both continuum solvent and an explicit molecular proton/ethoxide reservoir when it appears in a balanced expression. The calculations do not equate the ideal molecular ethanol standard state with neat-solvent activity without conversion.

The independently optimized neutral mononuclear models include Zn(Pro)(Et), Zn(Pro)(OEt), Zn(Pro)2, Zn(Pro)(C≡C-p-Tol), and Zn(Pro)Br, together with Et2Zn, HPro, ethanol, ethane, both substrates and diyne. Balanced accessibility is:

| Expression | ΔG298, kcal/mol |
|---|---:|
| Et2Zn + HPro + EtOH → Zn(Pro)(OEt) + 2 C2H6 | −39.05534 |
| Et2Zn + 2 HPro → Zn(Pro)2 + 2 C2H6 | −57.29202 |
| Zn(Pro)2 + EtOH → Zn(Pro)(OEt) + HPro | +18.23668 |

The first expression accounts for both ethyl groups through protonolysis; no carbon or hydrogen disappears. These are thermodynamic formation energies, not computed precursor-formation activation barriers. The third expression is the proper comparison of mono- and bisprolinate species because their ligand inventories differ. Its positive free energy indicates a potentially important bisprolinate reservoir under ligand-rich conditions. Thus favorable formation of the active model from Et2Zn does **not** show that it dominates the equilibrated zinc population. Ligand activity, solvent activity, aggregation and exchange kinetics matter. No experimental reagent concentrations or ligand ratio were supplied, so no dominant-species fraction is claimed.

Cesium carbonate is retained unchanged on both sides of every expression in this chosen finite route. It therefore cancels exactly, with no carbonate free energy required. No Cs⁺, HCO3⁻, CO2 or free Br⁻ is silently created or removed. The alkyne proton goes to coordinated ethoxide; bromide ends on zinc. This finite-path model does not establish that carbonate is experimentally irrelevant: it could influence initial speciation, acid scavenging or regeneration outside the modeled path. No isolated charged ion reservoir is used. Ethane is treated as a separately solvated molecular species at the same convention; escape of ethane gas would change its activity and the precursor equilibrium.

**Connectivity and reaction evidence.** The atom-mapped reactants and graph edit are preserved in [mapping.json](../outputs/execution_jobs/job_406227cde5324bf68bd6023fa2240758/outputs/initial/mapping.json). R1 has the terminal carbon map 9, adjacent to map 8. R2 is Br101–C102≡C103–Ph104–109. The new bond is **C9–C102**; C9 loses its terminal H and C102 loses Br101. The product graph is `Cc1ccc(C#CC#Cc2ccccc2)cc1`, C17H12. Both the isolated product and the product fragment extracted from the IRC-connected zinc complex give this graph; the latter audit is [here](../outputs/execution_jobs/job_269f788da25e4a78ab52cfe70682cac8/outputs/connected_product_identity.json).

In the 47-atom coupling calculations, zero-based indices 17,18 correspond to C9,C8; 33 is Br101; 34,35 correspond to C102,C103. Distances below are in Å.

| Geometry | C17–C34 | C34–Br33 | Zn–Br33 | C17–C18 | C34–C35 |
|---|---:|---:|---:|---:|---:|
| Connected coupling encounter minimum | 3.946 | 1.790 | 3.805 | 1.225 | 1.212 |
| C–C addition saddle | 2.050 | 1.871 | 3.031 | 1.244 | 1.254 |
| Addition intermediate | 1.456 | 2.034 | 2.850 | 1.259 | 1.306 |
| Shallow elimination saddle, tightened | 1.440 | 2.083 | 2.735 | 1.254 | 1.299 |
| Connected product complex | 1.346 | 3.662 | 2.341 | 1.229 | 1.220 |

The addition saddle has one imaginary frequency, **−386.86 cm⁻¹**. Its backward IRC reaches the brominated C–C-bonded intermediate; the forward trace restores the separated alkynes and was followed by endpoint optimization. The latter IRC reached its iteration limit, so the claim rests on its chemically continuous trajectory **and** the converged endpoint minimum, not on a false claim that both addition IRC runs converged. The intermediate retains C–Br and has reduced alkyne bond order; it is not yet the final diyne.

The proton-transfer saddle has one imaginary mode, **−1211.53 cm⁻¹**. One IRC direction converged and the other reached its limit; both endpoints were subsequently optimized to minima. The hydrogen moves from terminal carbon to ethoxide oxygen while Zn–acetylide bonding develops. The connected reactant complex is used for the reported 14.25 kcal/mol local barrier; an earlier, higher-energy association conformer was superseded.

The elimination saddle has one soft imaginary mode, **−22.62 cm⁻¹**, retained after VeryTightSCF/TightOpt refinement. Its mode projects onto C–Br cleavage and Zn–Br formation: in one sign convention, normalized bond derivatives are −0.263 and +0.365 per Å maximum atomic displacement; reversing the mode gives elimination. Default-step IRC calculations converge in both directions, reaching the addition region and the product region. Both endpoint optimizations have zero imaginary modes. The backward optimized structure is within 0.10 kcal/mol of the previously optimized addition intermediate; their small geometric and thermochemical differences are retained explicitly below rather than silently merged.

This elimination connection deserves a narrower interpretation than the addition saddle. Its electronic surface is extremely shallow, and the default IRC displacement is substantial relative to that barrier. A much smaller initial displacement lowers the energy in the expected direction but triggers the loose IRC convergence threshold near the saddle. A subsequent tight, 40-step downhill continuation moves only slowly and does not converge. Tightening the stationary-point calculation preserves the saddle geometry and frequency, but **0.22 kcal/mol is below quantitative method accuracy**. The evidence supports a facile elimination route and a much larger addition demand; it does not support precise elimination kinetics. A further reduced-displacement/VeryTightSCF trace is documented in the final validation addendum.

Formal oxidation states follow ligand electron counting, not Mulliken or other atomic charges. Et2Zn starts with Zn(II) and two ethyl anions. Zn(Pro)(OEt), Zn(Pro)(acetylide) and Zn(Pro)Br each contain Zn(II), monoanionic prolinate and one further anionic ligand. Proton transfer and carbon–carbon addition redistribute bonds in the organic ligand system without introducing a two-electron metal oxidation step; the addition framework carries the compensating anionic charge, and elimination transfers that anionic ligand role to bromide. The final diyne is neutral. The computed route therefore supports **Zn(II) throughout**, rather than a demonstrated Zn(II)/Zn(IV) oxidative-addition/reductive-elimination cycle. This does not exclude untested redox, radical, multinuclear or ion-paired alternatives.

**Balanced finite free-energy profile.** Let A=Zn(Pro)(OEt), B=Zn(Pro)(C≡C-p-Tol), D=diyne and Z=Zn(Pro)Br. RC-H and PC-H are the associated proton-transfer reactant and B·EtOH product; RC-C is the B/R2 encounter complex; I and I′ are the two closely related optimized addition structures; PC is the IRC-connected Z·D complex. Every row below also contains the same unchanged Cs2CO3 formula unit. The common zero is **A + R1 + R2**, not Et2Zn or Zn(Pro)2.

| State inventory | G298 relative to A + R1 + R2, kcal/mol |
|---|---:|
| A + R1 + R2 | 0.00 |
| RC-H + R2 | +1.86 |
| TS-H + R2 | +16.12 |
| PC-H + R2 | −7.46 |
| B + EtOH + R2 | −5.35 |
| RC-C + EtOH | +3.62 |
| TS-C + EtOH | +27.48 |
| I + EtOH | +10.10 |
| I′ + EtOH | +10.01 |
| TS-elimination + EtOH | +10.23 |
| PC + EtOH | −52.04 |
| Z + D + EtOH | −55.49 |

Each state has the same total atoms and charge. There is no free-energy contribution from an unbalanced ligand or a missing leaving group. The complete inventories and unrounded values are in `/states` of [profile.json](../outputs/final/profile.json).

The successive thermodynamic changes are association +1.864; proton transfer −9.322; ethanol release +2.111; R2 association +8.967; C–C addition to I +6.482; small I→I′ adjustment −0.092; elimination to PC −62.049; product release −3.454 kcal/mol. Ethanol release is slightly uphill, but net activation to B + EtOH is downhill. C–C addition creates an uphill intermediate and is followed by strongly downhill elimination; overall exergonicity is not evidence for a small addition barrier. Product release is favorable in free energy but endothermic in the composite enthalpy (+10.25 kcal/mol), illustrating its entropy dependence at the stated convention. A separately prepared product-complex conformer is 0.84 kcal/mol lower than the connected PC; the primary release value consistently uses the connected PC. No conformer-interconversion saddle is claimed.

For any balanced expression, the arithmetic is

`ΔG298 = 627.5094740631 × Σνi [E(PBE0-D4/SMD)i + G(r2SCAN)i − E(r2SCAN)i]`.

Coefficients ν are positive for products. In particular,

`A + R1 + R2 → Z + D + EtOH`,

`ΔG = G(Z)+G(D)+G(EtOH)−G(A)−G(R1)−G(R2) = −55.49313 kcal/mol`.

The same result is the sum of the eight successive changes above. Precursor formation is a separate balanced expression; adding it cancels EtOH and A and yields `Et2Zn + HPro + R1 + R2 → Z + D + 2 ethane`. There is no claim that Z regenerates A. The low final energy is a property of this finite inventory change, not evidence for rapid or sustained catalytic turnover.

The local activation demands are **14.253 kcal/mol** for proton transfer, **23.862 kcal/mol** for C–C addition, and approximately **0.222 kcal/mol** for elimination. The addition height is `3.620 + 23.862 = 27.482 kcal/mol`; its local barrier is measured from RC-C, whereas its height includes formation of that complex from A and both reactants. Thus the highest supported chemical saddle on this finite reference is TS-C. Ligand association/dissociation are represented by endpoint free energies, not separately located kinetic bottlenecks. This comparison does not establish the energy span or rate-limiting step of an uncomputed catalytic cycle.

**Heating to 125 °C.** The cleanest kinetic illustration conditions on a preformed RC-C complex. Conventional transition-state theory gives `k(T)=κ kBT/h exp[−ΔG‡(T)/(RT)]`, with κ=1, no tunnelling or recrossing correction, and first-order escape rate `k[RC-C]`. Other reagent activities are irrelevant once that complex is specified; its population in a reaction mixture is not predicted. The computed local ΔG‡298 is 23.8617 kcal/mol.

| Assumption | k298, s⁻¹ | k398, s⁻¹ | Acceleration | Mean wait at 398 K |
|---|---:|---:|---:|---:|
| Hold ΔG‡ fixed at its 298 K value | 2.01×10⁻⁵ | 0.662 | 3.30×10⁴ | 1.51 s |
| Hold ΔH‡ and ΔS‡ fixed at their 298 K values | 2.01×10⁻⁵ | 0.372 | 1.85×10⁴ | 2.69 s |

At 298 K the mean wait is 49,831 s (about 13.8 h). The second extrapolation uses ΔH‡298=22.5022 kcal/mol and ΔS‡298=−4.5597 cal mol⁻¹ K⁻¹, giving an **assumed**, not independently calculated, ΔG‡398=24.3177 kcal/mol. Neither model includes temperature-dependent heat capacities, solvent response, speciation or conformational redistribution. Both explain why heating could make an otherwise slow elementary C–C event much faster. Neither predicts measured conversion, reaction time or steady-state TOF.

For completeness, using the **common height** instead requires a pre-equilibrium model with dimensionless R1, R2 and EtOH activities specified. With all three activities set to one, a conditional coefficient per active A is 4.46×10⁻⁸ s⁻¹ at 298 K. At 398 K it is 6.82×10⁻³ s⁻¹ if ΔG is held fixed, but only 7.64×10⁻⁶ s⁻¹ if ΔH/ΔS are held fixed. The corresponding acceleration factors are 1.53×10⁵ and 171.5. This large model dependence reflects association entropy and is a reason to avoid presenting the common-height estimate as an experimental rate. For nonunit activities this pre-equilibrium expression contains `a(R1)a(R2)/a(EtOH)`, and the amount of active A remains separately unknown.

**Methods, validation and limits.** All scientific construction, parsing and numerical analysis used observable managed jobs. RDKit ETKDG/MMFF supplied organic seeds and graph/stereo checks; metal coordination was an explicit hypothesis. ORCA 6.1.1 performed neutral-singlet optimizations, frequencies, NEB/TS searches, IRC traces and single points. Initial independent species were screened with r2SCAN-3c/SMD ethanol. Coupling surfaces used r2SCAN-3c/CPCM ethanol after difficult SMD optimization behavior; proton-transfer structures and isolated reservoirs retain SMD geometries/thermal corrections. Electronic refinement uniformly uses PBE0-D4/def2-TZVPP, def2/J, RIJCOSX, TightSCF and DEFGRID3 with SMD ethanol. The elimination validation uses VeryTightSCF/TightOpt. Native decks give exact thresholds, iterations and core allocations. The primary profile is therefore a composite SMD solution-energy profile with a disclosed mixture of lower-level SMD and CPCM thermal/geometry treatments, not a uniformly reoptimized hybrid-DFT surface.

ORCA thermochemistry uses 298.15 K, 1 atm and Grimme quasi-RRHO vibrational entropy with **100 cm⁻¹ reference frequency**. The printed **1 cm⁻¹ cutoff** is distinct from that entropy reference. Imaginary reaction modes are excluded from TS vibrational partition functions. The primary numbers include no 1 M correction. Conversion for each independent dissolved molecule is `G°1M=G°1atm+RT ln(R_Latm T×1M/1atm)`; at 298.15 K the correction is **+1.89433 kcal/mol per molecule**, and a reaction changes by Δn times that amount. Local unimolecular barriers are unchanged; association and release free energies shift. Standard states and activities must be converted together.

An entropy-only sensitivity calculation changes the Grimme reference from 100 to 50 or 150 cm⁻¹ while keeping structures and electronic energies fixed. The addition local barrier spans 23.84–23.95 kcal/mol, its common height 27.16–27.54, and net finite ΔG −55.59 to −55.33. This narrow numerical sensitivity is not a total uncertainty interval. Functional differences, coordination conformers, mixed continuum geometry treatment, explicit ethanol, aggregation and ion pairing can be larger. The low-level versus hybrid addition barriers are 20.94 versus 23.86 kcal/mol, already a several-kcal/mol method dependence. The shallow elimination demand is not numerically resolved to chemical accuracy.

Failed or nonconverged attempts remain in the evidence archive: overlapping initial metal seeds were replaced; small negative modes in initial isolated structures were followed and reoptimized; direct-substitution/NEB attempts and a constrained elimination scan were not used as validated barriers. The converged addition route redirected the investigation. Failed searches do not exclude direct substitution, alternative coordination, multinuclear zinc, radicals or different proton/base reservoirs. The native logs and final frequency blocks, rather than tool-level success labels, determined inclusion. Catalyst regeneration, cycle closure, steady-state kinetics and experimental catalyst identification remain unresolved by design.

**Final validation addendum.** The VeryTightSCF reduced-displacement IRC used an initial energy displacement of 0.05 mEh (versus the default 2 mEh), tighter gradient criteria and 50 steps. It did **not** converge within that limit. It nevertheless moves downhill from −5408.84350543 to −5408.84387083 Eh, lengthens C–Br from 2.124 to 2.238 Å, and shortens Zn–Br from 2.677 to 2.618 Å. This confirms the initial elimination direction but is not a second completed product connection. The full default-step forward/backward traces and optimized endpoint minima provide the completed connection; its sensitivity to a flat surface is explicitly retained. The tightened saddle is essentially unchanged (−22.62 versus −22.64 cm⁻¹; local composite barrier 0.222 versus 0.220 kcal/mol). See [confirmation audit](../outputs/execution_jobs/job_c7d0e150ddcd4a11922e622270da0e90/outputs/elimination_confirmation_audit.json), [native confirmation input/output](../outputs/execution_jobs/job_c689a951da1940939586afd8438007f8/), [tight saddle](../outputs/execution_jobs/job_a039fc1cf77c4db1b35773348f958976/), and [connected product minimum](../outputs/execution_jobs/job_cd6490afefd142c09655c971bf35cc7d/). The shallow elimination saddle is reported as a method-dependent finite-path feature, not a quantitatively resolved kinetic bottleneck.
