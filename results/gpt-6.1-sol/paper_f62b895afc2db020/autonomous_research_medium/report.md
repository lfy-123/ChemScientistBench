# case_12: thioxanthone-sensitized rearrangement

## Answer

The calculations favor formation of the **cis** relative configuration. The strongest evidence is a matched pair of full-identity, broken-symmetry constrained closure scans from the same expanded-ring diradical model. At the same C5–C7 distance of 1.60 Å, the cis-oriented scan is 21.59 kcal mol⁻¹ lower in electronic energy than the trans-oriented scan. From C5–C7 = 2.40 to 1.60 Å, the cis scan falls by 31.50 kcal mol⁻¹ and the trans scan by 10.65 kcal mol⁻¹. Both structures at 1.60 Å have the product-like C18–C8 and C7–C8 distances and opposite face signs matching cis/trans. These are constrained-path energy trends, not activation barriers, and they do not predict a numerical dr.

The separately optimized cis product is also more stable: trans minus cis is +25.86 kcal mol⁻¹ in electronic energy and +26.14 kcal mol⁻¹ in composite Gibbs energy. This product stability comparison is independent of the closure scan evidence. The cis rearrangement is calculated to be endergonic from S by +7.10 kcal mol⁻¹ in composite Gibbs energy for one S molecule in both states.

A plausible skeletal sequence is triplet alkene–carbonyl bond formation, cleavage of the original cyclopentanone C5–C18 bond with carbonyl restoration to create an expanded diradical, then formation of C5–C7 to give the cyclopropane and bicyclo[5.1.0]octanone connectivity. The optimized full-molecule structures support the bond inventory at each endpoint, and a relaxed triplet C5–C18 scission scan lowers in energy as that bond lengthens. A transition state or continuous path connecting the proposed intermediates was not validated, so this sequence remains a mechanistic proposal rather than an established pathway.

## Models, atom mapping and methods

The calculation retains the complete neutral substrate S, formula C16H18O3, and full thioxanthone identity. SMD DMSO represents the solvent; no explicit DMSO molecules were included. The room-temperature experimental conditions supplied are thioxanthone (10 mol%), DMSO, N2, approximately 395 nm irradiation, and room temperature. No absolute starting or product enantiomer was specified. Product candidates were compared only by relative configuration.

All atom references in this report use the `atom_id` values in `molecules.json`, not the chemical-name numbering. Substrate-name C1 is S atom_id 5, and substrate-name carbonyl C2 is atom_id 18. The phenyl-substituted alkene carbon is atom_id 7 and the terminal alkene carbon is atom_id 8. The net skeletal changes are: break 5–18; form 18–8 and 5–7; change 7=8 to 7–8; and restore C18=O19. The molecular formula and hydrogen-parent inventory remain unchanged. The independently generated graph inventory reports the expanded diradical as an eight-membered ring before closure and the product as a seven-membered ring fused to a cyclopropane.

Conformers were generated with RDKit ETKDGv3 (80 per identity), minimized with MMFF94, and filtered by heavy-atom RMSD; three substrate and two per product stereoisomer were retained for quantum calculations. This finite conformer set is not an ensemble average. Native calculations used ORCA 6.1.1, B3LYP-D3BJ/def2-SVP with RIJCOSX/def2-J, TightSCF and SMD DMSO. Singlets and unrestricted triplets were optimized independently with analytic frequencies. Larger-basis single points used def2-TZVP on the SVP geometries. Reported composite free energies are `G_composite = E_TZVP + (G_SVP − E_SVP)`, with the SVP thermal term at 298.15 K and 1 atm using ORCA quasi-RRHO entropy interpolation at 100 cm⁻¹ and unscaled harmonic ZPE. These thermochemical comparisons use the same one-molecule inventory, so standard-state corrections cancel.

## Electronic-state accessibility and sensitization

The lowest sampled relaxed S triplet lies 2.3892 eV above relaxed S singlet S0 at the TZVP single-point level; the corresponding relaxed thioxanthone triplet lies 2.6593 eV above thioxanthone S0. The energy-transfer expression is

`ΔE_transfer = [E(TXO,S0) + E(S,T1)] − [E(TXO,T1) + E(S,S0)]`

`= [−973.53641334 − 846.03014605] − [−973.43868554 − 846.11794861] Eh`

`= −0.00992524 Eh = −6.23 kcal mol⁻¹`.

Thus relaxed-state triplet transfer from TXO to S is energetically downhill within this model. A 395 nm photon has energy 3.1388 eV. At S0 geometries, TDA gives TXO T1/S1 of 2.837/3.595 eV and S T1/S1 of 3.554/4.173 eV. These vertical excitation energies are not interchangeable with the relaxed ΔSCF gaps; the TDA triplet energy is not an optical absorption intensity. We did not calculate an absorption spectrum, oscillator strengths, intersystem-crossing rates, or triplet-transfer kinetics. The calculation supports energetic accessibility of the sensitized triplet channel, not its photophysical rate.

The lowest sampled S triplet has spin localized principally on the styrenyl C7–C8 unit (Mulliken spin populations 0.67 and 1.04), with the C7–C8 distance elongated from about 1.344 Å in S0 to 1.468 Å. It is not a carbonyl-localized nπ* triplet. This cautions against assuming that an elementary Norrish α-cleavage immediately follows sensitization.

## Mechanistic alternatives and skeletal changes

The S atom_id geometry graph and stationary points support several mechanistic hypotheses:

- **Alkene–carbonyl addition (B).** A neutral triplet minimum has C18–C8 = 1.547 Å, while C5–C18 remains 1.591 Å and C18–O19 is elongated to 1.347 Å. Spin is concentrated at O19 and the styrenyl region. This is consistent with a triplet alkoxy/benzylic diradical addition intermediate. It is an optimized minimum, not evidence that S reaches it through a validated transition state.
- **Ring expansion (C).** A neutral triplet minimum has C5–C18 = 2.868 Å, retains C18–C8 = 1.535 Å, and restores C18–O19 to 1.216 Å; unpaired spin is concentrated around C5 and C7. Its graph has the expanded eight-membered ring. A relaxed triplet C5–C18 scan from 1.60 to 3.00 Å converged at eight points and lowers by 13.08 kcal mol⁻¹. This supports cleavage and ring expansion as a favorable structural change on that constrained triplet scan, but it does not give a barrier.
- **Cyclopropane closure and product connectivity.** Product candidates have the new C5–C7 and C18–C8 bonds, a single C7–C8 bond, a restored C18=O19, and a broken C5–C18 bond. The cis product Mayer bond orders are 0.835 for C5–C7, 0.984 for C18–C8, 1.082 for C7–C8, and 2.126 for C18–O19; C5–C18 is below the 0.1 printing threshold. The full product graph has three- and seven-membered rings.
- **Direct α-cleavage (A).** The sampled α-cleaved triplet conformer lies 7.73 kcal mol⁻¹ above the lowest sampled S triplet at the larger-basis electronic-energy level. The relaxed C5–C18 scan reaches a maximum 48.52 kcal mol⁻¹ above its first point at 2.6 Å, then follows an alternative geometry in which C5–C7 approaches before C18–C8. This scan is not a barrier and does not favor a clean direct α-cleavage-first assignment.
- **Other addition/regioisomer routes.** Oxygen–alkene addition, alternate carbonyl–alkene regioaddition, and early C5–C7 closure were independently optimized as triplet candidates. Some are genuine minima, but no connecting paths were validated; they remain competing alternatives rather than excluded mechanisms.
- **Ground-state rearrangement.** A closed-shell S0-to-cis NEB attempt stopped in an SCF-gradient error. Its failed calculation is not evidence for or against a thermal route.

The attempted triplet B-to-C NEB found a converged saddle optimization with one −70.84 cm⁻¹ mode, but downhill optimizations along both signs of the mode converged to the same C-like structure rather than one returning to B. I therefore exclude it as a validated B/C transition state. Likewise, triplet S-to-B and cis/trans closure NEB searches did not yield validated transition states. The native path files are retained for audit, but no continuous pathway is claimed.

## Cis/trans formation comparison and product stability

The matched closure scans use the same full S identity, nominal Ms=0 broken-symmetry treatment, functional, basis, solvent and C5–C7 coordinates. The C3–C5–C7–C9 dihedral is constrained to −1.87385° (cis) or −167.29904° (trans). At the common C5–C7 = 2.40 Å point, trans minus cis is +0.74 kcal mol⁻¹. At the common product-like C5–C7 = 1.60 Å point, trans minus cis is +21.59 kcal mol⁻¹. Over 2.40→1.60 Å, the cis scan drops by 31.50 kcal mol⁻¹, while the trans scan drops by 10.65 kcal mol⁻¹. At 1.60 Å both have C18–C8 and C7–C8 near 1.52 Å and a positive/negative face product, respectively, in accord with the supplied relative-configuration constraints.

The cis scan did not complete its final 1.50 Å point because the internal-coordinate optimizer reported a nearly linear dihedral. The comparison uses the common converged 1.60 Å point. These constrained energies establish a qualitative cis approach preference for this model and conformer; they do not constitute activation free energies or a product ratio. Independently, the product minima give:

`ΔE(trans−cis) = (−846.06859400 − (−846.10980902)) Eh × 627.509474 = +25.86 kcal mol⁻¹`

`ΔG_composite(trans−cis) = (−845.80221889 − (−845.84387571)) Eh × 627.509474 = +26.14 kcal mol⁻¹`.

For formation from S, the arithmetic is `ΔE(Pcis−S0) = [−846.10980902 − (−846.11794861)] Eh × 627.509474 = +5.11 kcal mol⁻¹`; the matched composite Gibbs difference is +7.10 kcal mol⁻¹. The lower cis product stability reinforces the cis outcome but is not used as a substitute for the formation-profile evidence.

## Reproducibility and evidence files

The final structured metrics and source references are in [`final_evidence_metrics.json`](../outputs/final_evidence_metrics.json). Key source files include:

- [`refined_energies.json`](../outputs/refined_energies.json) and [`stage1_metrics.json`](../outputs/stage1_metrics.json): consistent electronic/thermal and vertical-state definitions.
- [`atom_mapping.json`](../outputs/execution_jobs/job_5a9ff5b037804f3991a2c7a6405b0e16/outputs/atom_mapping.json), [`ring_connectivity.json`](../outputs/execution_jobs/job_f30b3716933744c6a3bbca648c656aeb/outputs/ring_connectivity.json), [`identity_checks.json`](../outputs/identity_checks.json), and [`bond_inventory.json`](../outputs/execution_jobs/job_0bf0d29c0a974f89834600d16548a126/outputs/bond_inventory.json): mapping, graph cycles, identity and calculated bond orders. (The report uses the observed paths recorded in the workspace; see native job collections for input/output hashes.)
- [`cis/trans broken-symmetry scan analysis`](../outputs/execution_jobs/job_40baa458d7ab4e7a84eedf705bc93d1b/outputs/CBS_cis_trans_BS_scans.json), from native scans [`cis input/output`](../outputs/execution_jobs/job_02da60726c4344c3b497b82795329250/scan.inp) and [`trans input/output`](../outputs/execution_jobs/job_0f5bac745508449a9030761bff81c370/scan.inp); exact frame geometries and logs are in the same job folders. The cis failed final scan step is recorded in its stdout log.
- [`B-to-C TS mode and displacement analysis`](../outputs/execution_jobs/job_0ddd87e02e2a43b68f83232aad057334/outputs/B_C_TS_mode.json), [`both-direction connectivity audit`](../outputs/execution_jobs/job_28800cb4a9924c1b9f64ba57083d9be9/outputs/BC_descent_connectivity.json), and the original [native B-to-C NEB input](../outputs/execution_jobs/job_18d59f04e8b643f9b6bbbca2968f1c71/calc.inp), converged TS geometry, Hessian, trajectory, and output.
- [`triplet addition scan analysis`](../outputs/execution_jobs/job_aa57ec975d794d04afc197788b99be4b/outputs/triplet_addition_scan.json) and [`triplet C5–C18 scission analysis`](../outputs/execution_jobs/job_e0ffb028cbf843b2bd9e6510511de2ec/outputs/trans_B_scission_scans.json), each with native input, output and scan frames in the cited job directory.

All reported geometries are complete 37-atom substrate structures. The sensitizer calculations use full 23-atom thioxanthone. Full native logs, inputs, final XYZ files, Hessians, and NEB/scan trajectories remain under `outputs/execution_jobs/<job_id>/`.

## Unresolved points

The first C18–C8 triplet bond-approach scan is strongly nonmonotonic and its end point rises substantially in energy; it does not establish how the first new bond forms. The available B→C saddle fails two-sided connectivity validation. No validated closure transition state or rate-limiting barrier was obtained for either relative configuration. The cis/trans preference is therefore a qualitative prediction from matched constrained scans and endpoint energies, sensitive to the chosen conformer and broken-symmetry DFT model. Photophysical rates, absorption intensity at 395 nm, intersystem crossing, conformational ensemble effects, and any numeric dr or yield remain outside the evidence.
