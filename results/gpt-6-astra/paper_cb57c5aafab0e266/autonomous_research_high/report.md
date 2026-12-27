The three responses are best understood as **different perturbations of the same conjugated molecular architecture**. Bisulfite can add at linker carbon C34, forming a C–S bond and a saturated, sulfonate/quinolinium zwitterion. Hydrogen peroxide can oxidize the para-boronate trigger and enable N-debenzylation, converting the quinolinium acceptor into neutral quinoline while retaining the E linker. Viscosity acts on the conformational freedom of intact P. The calculations support these molecular accounts, but do not support a universal statement that all three responses simply “turn off charge transfer.” Charge-transfer character depends on both the species and the excited state, and weak charge-transfer states survive in the sulfur adduct.

The given green, orange and red **fluorescence** enhancements are observations to interpret, not calculated emission wavelengths. The calculations below establish endpoint structures, vertical absorption and static conformational sensitivity. They do not establish fluorescence quantum yields, electron-transfer rates, reaction rates, or viscosity-dependent dynamics. In particular, a weak vertical S1 cannot automatically be identified with a bright observed fluorescence channel.

**Molecular models and chemical interpretation.** Atom numbers below are the supplied atom maps; A1–A14 correspond to maps 1–14. P was modeled as the complete C55H50BN2O3 cation, charge +1, singlet, with its stated core connectivity, neutral triphenylamine nitrogen, N39–C40 benzyl bond, B(pin) group and E C34=C35 linker. The supplied bromide is retained in the identity record but omitted from molecular quantum calculations as a dissociated spectator. The omission does not neutralize the dye. This is a polar-solution approximation; contact-ion-pair effects and bromide-mediated photophysics have not been tested.

| Model | Connectivity change relative to P | Molecular charge | Role |
|---|---|---:|---|
| P | None; E linker retained | +1 | Parent and viscosity-responsive molecule |
| Z, `bisulfite_C34` | C34–S(O)2O− added; H added to C35; C34=C35 becomes single | 0 | Preferred bisulfite endpoint: quinolinium+/sulfonate− zwitterion |
| C35 regioisomer | C35–S(O)2O− and H at C34 | 0 | Alternative linker-addition control |
| C34 conjugate-addition anion | C34–S bond; double bonds redistributed into a neutral N-benzyl dihydroquinoline/enamine fragment | −1 | Unprotonated conjugate-addition control |
| Q2/Q4 sulfur adducts | Sulfonate attached directly to the quinolinium heteroring, losing its aromatic cationic form; original E linker retained | −1 | Alternative connectivity controls |
| Phenolic intermediate | Aryl–B(pin) replaced by aryl–OH; N39–C40 retained | +1 | Peroxide oxidation before self-immolation |
| Q, `debenzylated` | N39–C40 cleaved; neutral quinoline N; core and E linker retained | 0 | Preferred peroxide response endpoint |
| QH+ | Protonated quinoline nitrogen in Q | +1 | Protonation control |

All models are closed-shell singlets. The initial charge-balanced mapped SMILES remains in `data/molecules.json`; complete mapped product hypotheses and coordinate-order maps are in `outputs/execution_jobs/job_0b99f195ab8542f8819fa83e5d21ae30/outputs/species.json` and `outputs/execution_jobs/job_5de34beb160e4967abefc5961be381ac/outputs/controls.json`. Saturating the linker consumes its E stereochemical descriptor; it is not an E-to-Z isomerization. The peroxide models and intact-parent torsion models preserve the E double bond.

For bisulfite, the net chromophore-level bookkeeping is P+ + HSO3− → Z. Sulfonate is modeled deprotonated at pH 7.4, while the quinolinium remains formally positive. Nucleophilic addition at C34 is chemically plausible because it is the carbon beta to the quinolinium attachment in the polarized conjugated linkage. Protonation at C35 restores the quinolinium aromatic system after conjugate addition. The atom-mapped endpoint construction, structural relaxation and comparisons against C35 and heteroring additions support this assignment. They do not constitute a computed reaction path or an experimental product identification.

At r2SCAN-3c/CPCM water, Z is 3.247 kcal/mol below the tested C35 zwitterion. Among equally charged, equally protonated anionic alternatives, the C34 conjugate-addition structure is 8.072 kcal/mol below Q4 addition but only 0.751 kcal/mol below Q2 addition (`E(C34-anion)−E(Q2-anion)=−0.001197527327 Eh`). The latter separation is too small to establish unique regioselectivity with this model and finite conformer sampling. Q2 remains a credible competing endpoint; its calculated CAM/SVP strong S1 is at 409.8 nm (f=1.0497). C34 is therefore a preferred working assignment, not a uniquely proven product. A balanced proton-transfer reference favors the zwitterion by 14.333 kcal/mol:

`C34-adduct− + QH+ → Z + Q`

`ΔE = E(Z) + E(Q) − E(C34-adduct−) − E(QH+)`

`= −3110.046268332016 −1804.099616091301 +3109.559853876982 +1804.563189118516`

`= −0.022841427819 Eh × 627.509474 kcal mol−1 Eh−1 = −14.333 kcal/mol.`

Q/QH+ is used here only as an acid/base reference between separately calculated species, not as a proposed experiment combining the two analytes. The two regioisomer comparisons use `E(C34)−E(C35)=−0.005174300789 Eh` and `E(C34-anion)−E(Q4-anion)=−0.012863427367 Eh`. These are electronic-energy differences, without zero-point, entropy, thermal or standard-state corrections. They support a protonated aromatic endpoint but are not pKa values or proof of product populations at pH 7.4. Finite conformer and addition-site sampling also limits selectivity claims.

For peroxide, the chemically plausible sequence is aryl-boronate oxidation to the para-phenol, followed by self-immolative loss of the benzyl group from quinolinium. Formal atom/charge bookkeeping can be written `P+ + H2O2 → phenol+ + HO–B(pin)`, followed by `phenol+ → Q + para-quinone methide + H+`; solvent can subsequently trap the quinone methide. This is an endpoint account, not a calculated sequence of elementary steps. No oxidation or elimination barrier or reaction energy is claimed. The neutral quinoline assignment at pH 7.4 is a chemical working assumption for a deprotected azaaromatic base, tested against QH+ rather than treated as a computed mixed-solvent pKa.

The electronic controls distinguish boronate oxidation from charge removal. In the common CAM-B3LYP/def2-SVP water model, P, the phenolic intermediate and QH+ have strong bands at 537.0, 534.3 and 529.6 nm, respectively. Q instead has its strong band at 445.6 nm. Thus, changing the remote boronate to OH alone leaves nearly parent-like photophysics; loss of the N-benzyl quaternization and consequent acceptor neutralization has the larger effect. This supports the deprotection account of the orange-channel response, without calculating its orange emission wavelength.

**Absorption definition and comparison.** Each spectrum is constructed from the complete calculated singlet list as

`A(E) = Σi fi exp[−(E−Ei)²/(2σ²)] / (σ√(2π))`, with `σ = 0.12 eV`.

The requested main visible band is the maximum of this envelope restricted to `hc/750 ≤ E ≤ hc/400`, reported as `λ = hc/E`, with `hc = 1239.841984 eV nm`. This is an energy-density envelope displayed against wavelength, with no wavelength Jacobian. The energy grid spacing is 0.0005 eV; the nearest grid point at the short-wavelength boundary is 400.0135 nm. Widths of 0.08 and 0.18 eV are sensitivity checks, applied identically to every species. Oscillator strengths are dimensionless length-gauge electric-dipole strengths. No emission energies are substituted into this definition.

The larger-basis CAM-B3LYP/def2-TZVP results provide the refined comparison under this declared convention:

| Species | Main within 400–750 nm | Lowest state, energy; wavelength; f | Important strong transition |
|---|---:|---|---|
| P | 548.8 nm | S1: 2.2592 eV; 548.8 nm; 1.6694 | S1; also S2 at 375.9 nm, f=0.4917 |
| Q, peroxide endpoint | 459.8 nm | S1: 2.6967 eV; 459.8 nm; 1.4489 | S1; also S2 at 336.6 nm, f=1.0273 |
| Z, bisulfite endpoint | 400.0 nm **boundary maximum** | S1: 2.6571 eV; 466.6 nm; 0.00424 | S2: 3.4490 eV; 359.5 nm; 0.9332, outside the visible window |

For this model and width, the visible-window maxima obey P > Q > Z in wavelength. However, Z does **not** have a calculated transition or an interior absorption-band center at 400 nm. Its maximum is the tail of a strong UV transition reaching into the specified window: S2 contributes 99.87% of the envelope at that edge. Its separate weak S1 at 466.6 nm must still be retained.

| Common calculation settings within each row | P main (nm) | Q main (nm) | Z main (nm) |
|---|---:|---:|---:|
| CAM-B3LYP/def2-TZVP, water, σ=0.12 eV | 548.8 | 459.8 | 400.0, boundary |
| CAM-B3LYP/def2-SVP, water, σ=0.12 eV | 537.0 | 445.6 | 470.6, weak S1 |
| CAM-B3LYP/def2-SVP, DMSO, same water-optimized geometries, σ=0.12 eV | 544.0 | 449.1 | 472.5, weak S1 |
| B3LYP/def2-SVP, water, σ=0.12 eV | 524.5 | 522.7 | 413.8 |

The sulfur-adduct visible maximum is particularly fragile. With the larger basis, σ=0.08 eV makes weak S1 at 466.6 nm the maximum; σ=0.12 or 0.18 eV makes the 400 nm boundary dominant. In CAM/def2-SVP, the corresponding switch occurs between σ=0.12 and 0.18 eV. Consequently, the three-color emission observations cannot establish a unique, method-independent ordering of these *visible-window maxima*. The more robust physical finding is disruption of the extended bright chromophore and a shift of its strong absorption to shorter wavelength. CAM-B3LYP places the strong Z transition in the UV, whereas B3LYP places it near the violet edge of the visible region; P and Q retain strong visible chromophore transitions in both models. This distinction is more informative than selecting S1 or a HOMO–LUMO gap as “the absorption.”

State coverage is sufficient for the 400 nm boundary. The 12-state TZVP calculations extend to 4.721 eV for P, 4.799 eV for Q and 4.611 eV for Z, well above 3.100 eV. The 24-state SVP calculations retain higher UV states as well. A relevant lower-energy out-of-window state is B3LYP Z S1 at 1.6063 eV, 771.8 nm, f=0.00478; S2 is also weak at 600.7 nm, f=0.00293, while S3 and S5 near 418.4 and 405.0 nm contribute to its main visible envelope. None of these states is omitted to improve agreement with the supplied colors.

![Calculated absorption envelopes](images/absorption_comparison.png)

![Visible-window broadening sensitivity](images/visible_broadening.png)

**Spatial electronic evidence.** Natural transition orbitals (NTOs) were generated by ORCA and exported with the AO overlap matrix. Hole/electron populations are weighted sums over printed NTO pairs after symmetric-Löwdin orthogonalization, normalized separately. Fragment definitions are donor maps 15–33, core 1–14, linker 34–35, quinoline 36–39 and 56–61, trigger 40–55/67, and sulfur group 63–66. Hydrogens are assigned to the nearest mapped heavy atom. Retained NTO weight is approximately 0.998–1.000 for the states discussed; orbital normalization is verified numerically. Centroids use atomic populations at nuclear coordinates, and the atomic population overlap `ΣA √(hA eA)` is a partition-dependent descriptor, not a real-space overlap integral.

| State and common TZVP model | Hole distribution | Electron distribution | Hole–electron centroid separation |
|---|---|---|---:|
| P S1, bright visible | 7.5% donor, 55.2% core, 17.2% linker, 19.0% quinoline | 3.0% donor, 40.0% core, 17.1% linker, 38.7% quinoline | 1.20 Å |
| Q S1, bright visible | 7.1% donor, 62.5% core, 16.0% linker, 14.3% quinoline | 5.1% donor, 47.0% core, 18.2% linker, 29.6% quinoline | 0.88 Å |
| Z S1, weak visible | 85.9% core; 6.8% donor | 89.8% quinolinium | 3.57 Å |
| Z S2, strong UV and visible-edge contributor | 23.8% donor, 71.2% core | 22.5% donor, 71.7% core | 0.49 Å |

P and Q bright S1 states are delocalized chromophore excitations with internal redistribution toward quinoline, rather than predominantly triphenylamine-to-acceptor transfer. The reduction in acceptor charge changes their transition energy and quinoline participation. Z separates a weak interfragment charge-transfer state from a stronger localized donor/core excitation. Thus, the sulfur reaction does not abolish all charge transfer, and its lowest state and strong absorption have substantially different spatial character.

The donor also supports a distinct long-range charge-transfer state. In CAM/def2-SVP P S2 at 374.1 nm, 78.6% of the hole lies on triphenylamine and the centroid separation is 7.16 Å. B3LYP places a similar state at S1, 671.1 nm, with 79.8% donor hole and 8.04 Å separation; its main band is instead dominated by S2 near 524.5 nm. B3LYP Q S1 has mixed donor/core character and 3.85 Å separation, whereas CAM Q S1 is more local. These differences demonstrate sensitivity of charge-transfer ordering to the functional. A frontier-orbital picture alone would miss the relevant distinction between low-energy charge transfer and bright chromophore excitation.

The peroxide trigger itself contributes only about 1% to parent bright-state populations. Phenol-intermediate S1 has nearly the same fragment populations as P S1. Conversely, Z can retain donor-to-quinolinium transfer at a higher state: CAM/SVP S3 has 78.8% donor hole and 89.3% quinolinium electron, with 6.42 Å separation. A uniform “ICT off” interpretation is therefore contradicted by the state-resolved calculations. A PET quenching hypothesis may remain chemically plausible, but excitation energies and static charge separation do not determine an electron-transfer rate or prove a PET-controlled fluorescence yield.

![Fragment-resolved transition populations](images/state_fragments.png)

The fragment-population and atomic-projection figures use CAM-B3LYP/def2-SVP in water; the table above gives the larger-basis TZVP comparison.

![Atomic transition population projections](images/atomic_transition_populations.png)

The atomic plots show the calculated population redistribution projected onto molecular coordinates; they are not orbital isosurfaces. Blue indicates excess hole population and red excess electron population.

**Viscosity and conformational freedom.** The relaxed parent retains a nearly planar E linker: C11–C34–C35–Q4 is 179.34°, the core–linker torsion is −177.00°, and the linker–quinoline torsion is 2.44°. Its donor–core biaryl torsion is −148.64°, equivalent to approximately 31.36° departure from coplanarity. The C34–C35, C11–C34 and C35–Q4 distances are 1.3804, 1.4075 and 1.4196 Å, respectively, showing bond equalization across the conjugated bridge. In Z, the linker is saturated and folded; the corresponding optimized graph and lengths are retained in the structural table.

In Z, C34–C35, C11–C34 and C35–Q4 become 1.5529, 1.4981 and 1.4954 Å, with a new C34–S bond of 1.8582 Å. Q instead retains the E linker (178.11°) with corresponding distances 1.3649, 1.4253 and 1.4460 Å, consistent with reduced bond equalization after acceptor neutralization.

Three independent constrained ground-state optimizations rotate a conjugated single bond to 90° while allowing the remaining coordinates to relax. The constraints are on mapped dihedrals (3,4,15,16), (8,11,34,35), and (34,35,36,37); the double bond itself is not constrained to twist. The first is the donor–core bond, the second the core–linker bond, and the third the linker–quinoline bond. All are compared with the same +1 singlet parent and solvation model.

The donor90 conformer lies 4.136 kcal/mol above relaxed P and lengthens the donor–core C4–C15 bond from 1.4707 to 1.4867 Å. It retains a bright CAM/SVP S1 at 513.0 nm, f=1.7957. Its next state becomes nearly dark, f=0.000158 at 359.4 nm. The quin90 conformer lies 12.391 kcal/mol above P; it retains an E linker (178.54°), but its S1 becomes weak, f=0.01777 at 453.5 nm. That state's hole is mainly on core/linker and its electron is 93.5% on quinolinium, with 5.06 Å centroid separation. Its strong S2 at 379.6 nm instead stays largely on core/linker, with only 0.36 Å separation. These distinct outcomes show that the location of torsional decoupling matters.

The core90 conformer lies 14.844 kcal/mol above P. The constrained core–linker dihedral is 90.00° and the E-linker dihedral remains −173.74°. Its C34–C35 bond shortens to 1.3446 Å while C11–C34 and C35–Q4 lengthen to 1.4722 and 1.4528 Å, demonstrating loss of conjugative bond equalization. Its weak S1 is at 461.2 nm (2.6882 eV, f=0.04710), with 90.7% core hole and electron population predominantly on linker (26.2%) and quinolinium (67.5%); the centroid separation is 4.72 Å. The strong S2 instead lies at 347.0 nm (3.5730 eV, f=0.8875), with hole and electron each about 71% core and 21% donor, and only 0.45 Å separation. This independently reproduces the distinction between weak interfragment transfer and strong localized excitation by changing conformation alone, without a chemical reaction.

These constrained electronic-energy differences are endpoint costs, not transition-state barriers, and do not establish conformer populations or access times. They demonstrate an intact molecule with electronically consequential torsional freedom. Increasing viscosity plausibly restricts access to nonradiative torsional relaxation and preserves emission from the extended parent chromophore, providing a molecular account of the supplied red enhancement. The calculations do not prove that glycerol increases fluorescence through only this mechanism: glycerol also changes dielectric response, hydrogen bonding and possibly aggregation. Nor does a larger vertical oscillator strength imply a larger fluorescence yield; donor90 itself shows why a simple monotonic strength-versus-planarity explanation is inadequate.

**Calculation sequence, assumptions and reproducibility.** The dependency-ordered plan is preserved in `report/research_plan.md`. RDKit 2025.09.5 generated eight ETKDGv3 conformers per primary graph with seed 20261202, UFF optimization and a 0.5 Å pruning threshold; two low-UFF-energy representatives per graph were relaxed independently using xTB 6.7.1 GFN2 with ALPB water, tight optimization, accuracy 0.2 and 500 SCC iterations. Two additional charge-state controls used seed 731 and one selected initial conformer each. All 16 xTB optimizations converged. Screening outcomes were reused, not recomputed in overlapping batches.

ORCA 6.1.1 r2SCAN-3c/CPCM water, TightSCF and TightOpt refined all nine molecular graphs and three constrained parent geometries. Charge and multiplicity were explicitly declared in every input. SCF MaxIter was 500 and geometry MaxIter 250. No frequencies were requested: these are converged stationary candidates, not Hessian-verified minima. The excitation stage used TDA/CAM-B3LYP/def2-SVP with def2/J and RIJCOSX, 24 singlet roots, RTol=10−6, MaxIter=250, TightSCF, and explicit nonequilibrium LR-CPCM (`CPCMEQ false`). B3LYP/def2-SVP was an independent functional sensitivity check; CAM-B3LYP/def2-TZVP with 12 roots was the basis refinement for P, Q and Z. Native inputs and full outputs remain in the original managed job directories indexed by `report/results.json`.

CPCM water is a common polar-medium reference, not an exact representation of 50% DMSO/PBS. DMSO single-point excitation controls use the same water-optimized geometries to isolate continuum electronic sensitivity. They are not rigorous bounds on a nonideal mixture. The 50 μmol/L experimental concentration, PBS ions, explicit solvent hydrogen bonds, aggregation and bromide ion pairing were not simulated. No viscosity was assigned to a dielectric constant. Temperature was not supplied experimentally; the reported quantum quantities are static electronic results, with no thermally weighted ensemble or finite-temperature free-energy claim.

The initial protonated-quinoline excitation input failed before SCF because `TolR` is not a recognized CIS keyword. The raw failed input/output are preserved at `outputs/execution_jobs/job_886e133b68fb46d5b76a475ff6ee06f9/`. The manual-supported `RTol` input was submitted under a new key and completed. A separate analysis submission with hyphens in logical input names was rejected before execution and corrected to underscores. Neither attempt contributes scientific values. The infrastructure interruption was recovered by querying saved submissions and jobs; the completed core90 optimization was reused.

Managed programs in `code/` performed graph construction, structural checks, spectral broadening, NTO population analysis, energy arithmetic and plotting. No numerical analysis was run through an unmanaged shell interpreter. `outputs/final_analysis.json` retains all state lists, all broadened-band definitions, graph/geometry checks, fragment populations, energy arithmetic, resource facts and source paths. The final tables are `report/images/absorption_comparison.csv`, `report/images/state_character.csv`, and `report/images/geometry_comparison.csv`. The numerical claims map to evidence IDs E_identity, E_chemistry, E_absorption, E_states, E_torsion and E_controls in `report/results.json`.

The deduplicated managed receipts for the 96 jobs preceding final integration record 251.046 CPU hours and 41.848 summed job-wall hours, with peak sampled per-job guest memory 33,412.5 MiB. Summed wall times include concurrent jobs and are not elapsed research time. These totals exclude the final integration and submission-packaging analyses; the integration itself used 4.76 seconds wall time. The resource envelope was 48 logical cores, 204,800 MiB memory and no GPU. xTB jobs used 3 cores, most ORCA jobs 6, and the larger-basis and final core90 excitation jobs 12; independent jobs ran concurrently within that envelope. The original resource facts and their source receipts are retained in `outputs/final_analysis.json` and `outputs/resource_receipts.tar.gz`.

The resulting interpretation is strongest at the level of chemical connectivity, acceptor charge and state-dependent electronic coupling. It provides a defensible molecular distinction among the three supplied responses. It does not turn endpoint stability, vertical absorption, or static charge separation into evidence for a reaction rate, a fluorescence emission maximum, or a viscosity-dependent kinetic mechanism.
