# Visible-light fluoroalkylation–sulfonylation: computed mechanism and selectivity

## Direct answer

The specified product is most consistently formed by a photoredox radical relay. Sodium difluoromethanesulfinate supplies a CHF2/SO2 radical pair after single-electron activation and fragmentation. CHF2 radical addition to the diene gives a delocalized allylic carbon radical. SO2 trapping gives an alkyl-sulfonyl radical, and reduction gives the corresponding alkyl sulfinate anion. That sulfinate displaces fluoride from methyl 2,3,4,5,6-pentafluorobenzoate by nucleophilic aromatic substitution (SNAr), producing the connected polyfluoroaryl sulfone and fluoride. The molecular inventory used for the ground-state bookkeeping is

`CHF2SO2^- + diene + ArF -> ArSO2(diene-CHF2) + F^-`.

The photon, photocatalyst turnover, sodium pairing, ZnCl2, carbonate and detailed solution speciation are not part of that ground-state sum. No extra oxidation after SNAr is required by the balanced electron inventory.

The butadiene preference is supported most directly by common-reference formation free energies for SO2 capture from the same allylic radical plus SO2. At 303.15 K and 1 M in SMD DMSO, r2SCAN-3c gives

- 1,4-E: +2.4195 kcal mol^-1
- 1,4-Z: +4.0820 kcal mol^-1
- 1,2: +5.4377 kcal mol^-1.

Thus 1,2 - 1,4-E = +3.0182 kcal mol^-1 and 1,4-Z - 1,4-E = +1.6625 kcal mol^-1. Hybrid endpoint composites preserve the ordering, with Z - E = 1.9114 and 1,2 - E = 4.0294 kcal mol^-1. The physical interpretation is that C4 capture gives the less crowded connectivity and an internal C2=C3 alkene, while the E arrangement reduces crowding between the CHF2 and sulfonyl-bearing termini. These values are formation/product free energies, not measured rate constants.

A separate gas-phase wB97X-D4 comparison used one optimized neutral-doublet allylic radical plus singlet SO2 as a common reference. The optimized E and Z candidate saddles each have one final imaginary mode (−307.55 and −268.81 cm^-1, respectively). The local barriers after the 1 atm-to-1 M correction are 7.1643 kcal mol^-1 (E) and 6.8935 kcal mol^-1 (Z), so the local saddle comparison actually favors Z by 0.2708 kcal mol^-1. The E IRC has normal forward and backward branches: one branch lengthens C–S from about 2.34 to 2.72 Å, and the other contracts it from about 2.23 to 1.86 Å. This is directional evidence for a capture path, although the finite IRC branches do not prove fully optimized separated and product minima. The Z IRC reached a forward C–S contraction from 2.24 to 1.86 Å but stopped during a later SCF-guess step; it is therefore partial pathway evidence only. Consequently, the observed E preference is not explained by a lower local E activation barrier in this gas model. It is consistent with lower E product/formation free energy if capture is reversible or if a later equilibration step is accessible, but rapid precursor equilibration and product equilibration were not established.

For the terminal-phenyl diene, the specified product is the 1,2 connectivity, Ph-CH=CH-CH(SO2Ar)-CH2-CHF2. C2 capture retains the styrene-like Ph-C4=C3 conjugation. The competing 1,4 connectivity puts sulfur at the phenyl-bearing C4, makes that carbon sp3 and moves the alkene to C2=C3. In DMF, the anionic capture values are nearly tied (1,2 = −21.0241; 1,4-E = −20.9570 kcal mol^-1), while the hybrid composite favors 1,2 by 2.1937 kcal mol^-1. Conjugation therefore provides a molecular explanation for the reversal, with the caveat that the comparison also changes solvent, base/ion pairing, diene loading and illumination: butadiene uses DMSO/THF, Na2CO3 and 5 W blue light, whereas the phenyl experiment uses DMF, no added carbonate and 40 W. It is not a controlled substituent-only comparison. No absolute configuration at the sulfur-bearing phenyl carbon is assigned.

## Conditions, models and scope

Both reactions use 4CzIPN (1.5 mol%), ZnCl2 (1 equiv), 30 °C, 48 h and N2. The butadiene reaction uses 1.0 mmol diene (5 equiv) supplied in 0.5 mL THF, 0.6 mmol sodium difluoromethanesulfinate (3 equiv), 0.2 mmol aryl fluoride, dry DMSO (1.5 mL), Na2CO3 (2 equiv) and 5 W blue LEDs. The phenyl comparison uses 0.3 mmol (1.5 equiv) (1E)-1-phenylbuta-1,3-diene, the same sulfinate and aryl fluoride amounts, dry DMF (2.0 mL), no added carbonate and 40 W blue LEDs.

Electronic states were explicit: neutral carbon and sulfonyl radicals are doublets; sulfinate and fluoride are singlet anions; closed-shell molecules are singlets. r2SCAN-3c/SMD stationary points and scans were evaluated at 303.15 K. wB97X-D4/def2-SVPD calculations supplied gas-phase TS refinements; selected def2-TZVPPD single points were used in composites. A 1 M correction of RT ln(0.082057366T) = 1.9361 kcal mol^-1 per species was used when converting ideal-gas 1 atm free energies. DMSO was used for butadiene and DMF for the phenyl comparison. Explicit THF, carbonate, ZnCl2 coordination and sodium pairing were omitted.

## Molecular and energetic relay

The initial radical bookkeeping is

`CHF2SO2^- + PC* -> CHF2SO2* + PC^-`

followed by fragmentation to CHF2* + SO2. Addition of CHF2* to butadiene gives a delocalized allylic doublet with spin density at the two terminal allylic positions. Numbering the diene from the terminal CH2 end, capture at C2 is net 1,2 attachment and capture at C4 is net 1,4 attachment. SO2 trapping forms an alkyl-sulfonyl radical; reduction returns an alkyl sulfinate anion. The electron-poor pentafluoroaryl ester is then an SNAr electrophile. The aryl step is chemically plausible because fluoride is a good leaving group from this activated ring and the sulfinate is a strong nucleophile, but the computed free-ion local value is positive:

`DeltaG_SNAr = G(product) + G(F-) - G(b14E sulfinate-) - G(ArF) = +8.6950 kcal mol^-1`.

The overall free-ion ground-state sum is instead

`DeltaG_net = G(product) + G(F-) - G(CHF2SO2-) - G(butadiene) - G(ArF) = -8.8441 kcal mol^-1`.

Therefore the overall driving force cannot be used to claim that the isolated SNAr substep is downhill. A constrained SNAr profile reaches C-S = 2.046 Å while C-F is elongated to 1.463 Å, but a fully verified SNAr saddle-to-product IRC was not obtained. The profile is connectivity support, not a barrier.

## Butadiene 1,4 versus 1,2

The common-reference formation arithmetic is

`DeltaG_capture = G(alkyl-sulfonyl radical) - G(allylic radical) - G(SO2)`.

At 303.15 K, 1 M and SMD DMSO:

`DeltaG_12-14E = 5.4377 - 2.4195 = +3.0182 kcal mol^-1`

and

`DeltaG_14Z-14E = 4.0820 - 2.4195 = +1.6625 kcal mol^-1`.

The 1,4 product has an internal alkene and a less crowded terminal capture arrangement. The E product also avoids the greater terminal-group crowding of the Z arrangement. A constrained scan audit found sampled minima of 1.4624 kcal mol^-1 for 1,4-E near C-S = 2.936 Å and 2.2785 kcal mol^-1 for 1,2 near C-S = 2.795 Å. Each scan had an endpoint maximum, so these are not activation barriers.

The new gas saddle work sharpens the activation conclusion. The matched wB97X-D4 calculation used the same optimized allylic radical and SO2 reference for E and Z. The E and Z saddles each have one imaginary frequency and yield local 1 M barriers of 7.1643 and 6.8935 kcal mol^-1, respectively. The difference, Z - E = −0.2708 kcal mol^-1, is small and opposite to the observed E product ratio. The E IRC is normal on both branches and shows one separation-like branch and one bond-forming branch. The Z IRC reaches the bond-forming region but terminates in a later SCF-guess failure. These are local gas-phase path checks, not solution kinetics. They show why an E preference cannot be inferred from an isolated transition-state energy in this model; the lower E formation free energy, reversible capture, conformer populations and subsequent radical/sulfinate chemistry must be considered together.

The allylic torsion scan has a sampled maximum near 90° that is 16.674 kcal mol^-1 above the 180° endpoint, while the 0° endpoint is only 0.861 kcal mol^-1 higher. This demonstrates accessible conformational variation in the scan but is not an isomerization transition state and does not establish rapid E/Z precursor equilibration. The earlier 1,2 saddle composite is 7.026 kcal mol^-1 above the separated allylic radical + SO2 reference, with one −116.1 cm^-1 mode and a forward branch reaching C-S = 1.898 Å; its reverse branch is incomplete, so that value remains provisional.

## Terminal-phenyl reversal

The DMF anionic formation comparison is

`DeltaG_14E-12 = -20.9570 - (-21.0241) = +0.0671 kcal mol^-1`.

The hybrid composite gives a larger 1,2 advantage of 2.1937 kcal mol^-1. The structural reason is direct: 1,2 capture leaves the phenyl-substituted alkene conjugated with the phenyl ring, whereas 1,4 capture destroys that styrenyl arrangement by making the phenyl-bearing carbon sp3. The near tie in the lower-level anionic numbers means the result is sensitive to electronic structure and environment, so the hybrid result should be interpreted as support rather than a high-precision prediction. The solvent/base/light changes prevent attribution to phenyl substitution alone.

## Evidence and limitations

All numerical values above are traced to the linked JSON artifacts and native ORCA output directories. Native jobs used ORCA 6.1.1 with 8 CPU cores and 24 GB memory for the long path calculations; managed analysis jobs used the core runtime with declared inputs and outputs. The 1,2 IRC job remains active at delivery time and is explicitly excluded from completed conclusions. Isolated yields (74% E, 7% Z for butadiene; 74% for the specified phenyl product) are observations, not rate constants. No quantitative byproduct detection limit or phenyl-product enantioselectivity was supplied. ZnCl2 coordination, ion pairing, carbonate, full photophysical initiation, global reaction rates and a complete substrate library remain outside scope.

Key evidence:

- [complete thermochemistry](../outputs/execution_jobs/job_682e3fec14b540cf9d0d986694c3ff5d/research/complete_thermo.json)
- [selectivity comparisons](../outputs/execution_jobs/job_a971aea177684c338a10b43f72162907/research/selectivity_comparisons.json)
- [capture scans](../outputs/execution_jobs/job_0829f30be744420e85a6b3ce634e39fd/research/capture_scan_summary.json)
- [matched E/Z local barriers](../outputs/execution_jobs/job_f0104406862f419abb276b86b79f58ec/research/butadiene_capture_barriers.json)
- [E saddle IRC output](../outputs/execution_jobs/job_d9f0b401abdb4b418e7ce64a4be41c92/stdout.log)
- [E saddle IRC trajectories](../outputs/execution_jobs/job_d9f0b401abdb4b418e7ce64a4be41c92/b14E_inner_irc_IRC_F_trj.xyz)
- [Z saddle IRC output and partial trajectory](../outputs/execution_jobs/job_e422d689f82147019c48d8331a1d0751/stdout.log)
- [phenyl local barriers](../outputs/execution_jobs/job_9586807a8e094d0fa991d9841fb71b75/research/phenyl_capture_barriers.json)
- [geometry connectivity audit](../outputs/execution_jobs/job_3173106a22214f4aa394d2cc6cb1fc07/research/cs_geometry_summary.json)
- [SNAr profile](../outputs/execution_jobs/job_294a87ea72a14540aa63d43d7fb9f62b/research/snar_scan_profile.json)

No interrupted calculation was resubmitted. The remaining 1,2 IRC may be collected later, but it is not required for the scoped conclusions above.
