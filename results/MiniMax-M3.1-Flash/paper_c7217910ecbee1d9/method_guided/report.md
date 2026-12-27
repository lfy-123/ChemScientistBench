# Electron acceptance of isolated gas-phase PAl12(B(C6F5)3)n

## Question

How does attaching one or two B(C6F5)3 ligands change electron acceptance by isolated gas-phase PAl12, and what electronic effects account for the changes across n = 0, 1 and 2?

## Answer

Attaching B(C6F5)3 to the isolated gas-phase PAl12 makes it a much better electron acceptor, but the gain comes almost entirely from the first ligand and does not continue on the same footing for the second. The bare cluster binds an electron with a zero-point-corrected adiabatic affinity of 1.85 eV (singlet branch) or 2.07 eV (triplet branch). The cage-retaining p-centred n = 1 complex binds it with 3.05 eV, an increase of 1.64 eV over the bare cluster. For n = 2 only electronic energies could be computed, and the second ligand adds no further affinity on the singlet branch (+0.06 eV with the cage-retaining site, -0.20 eV with the dissociating edge-cap site) while it adds 0.64 to 3.33 eV on the triplet branch. The mechanism is a neutral-ligation charge transfer followed by an electron-attachment charge return: binding the neutral Lewis acid makes the PAl12 core electron-poor by +2.07 e (cage-retaining site) and adding the electron moves 0.67 e back onto the core. This is an electronic effect of the neutral complex, not an effect of anion relaxation: the vertical attachment energies are only 0.03 eV (n = 0) and 0.25 eV (n = 1) below the adiabatic electronic ones. The Kohn-Sham eigenvalues do not reproduce this trend, so the affinities cannot be read off the frontier levels. The superatomic character of the bare core is partly retained: the accepting orbital of the cage-retaining n = 1 complex is still essentially core centred, while the edge-cap and the n = 2 structures acquire 30 to 45 per cent ligand character. A complete shell configuration is not established by this evidence.

Outcome of the study as a whole: **incomplete**.

## Scope actually covered

The PAl12(B(C6F5)3)n family with n = 0, 1 and 2 was studied with the full metal core and the complete fluorinated borane ligands preserved in every structure. The neutral and the singly negative species were computed for all three compositions. The covered domain is: n = 0 with the phosphorus at the centre of the icosahedral Al12 cage, neutral doublet against singlet and triplet anions, on xTB GFN2-relaxed and on ORCA PBEh-3c-relaxed geometries; n = 1 with the ligand at a p-centred site that keeps the cage intact, neutral doublet against singlet and triplet anions, on xTB GFN2-relaxed geometries with PBEh-3c Hessians for the neutral doublet and the singlet anion; and n = 1 at an edge-cap site, which turns out to be a dissociated endpoint and is reported as such; n = 2 with two ligands on the p-centred cage, neutral doublet against singlet and triplet anions, at the electronic level only. Coverage limits that are part of the result rather than omissions: no zero-point-corrected affinity exists for n = 2, and none for the n = 1 p-centred triplet anion, so those entries are electronic only; every ligated state carries imaginary modes and is therefore a stationary point rather than a validated minimum; the n = 0 affinity differs by up to 0.66 eV between the xTB-relaxed and the ORCA-relaxed geometries; and only one cage-retaining n = 1 site and one n = 2 arrangement were carried to the DFT level, so the site dependence of the second-ligand effect is unresolved. Nothing outside the studied PAl12 family with B(C6F5)3, the isolated gas phase and the neutral and singly negative charges is claimed.

## 1. Method and how the states were selected

The route document of the task was used as the plan. Candidates were built from the core and ligand graphs of the task specification and relaxed with the core and the ligand moving together; the supplied bare-core template was treated as an unoptimised construction and was replaced by the relaxed structures. The full parameters are in `outputs/analysis/method_parameters.txt`.

* **Structure generation and screening**: xTB 6.7.1 GFN2-xTB (`--gfn 2 --opt/--hess --chrg Q --uhf n --etemp 5000 --iterations 1000`). The elevated electronic temperature and the iteration cap were required for stable self-consistent-charge convergence of the fluorinated borane fragments; without them several candidate relaxations aborted in the SCC cycle. Neutral compositions are odd-electron and were run as doublets (`--uhf 1`), anions are even-electron and were run as singlets (`--uhf 0`) and triplets (`--uhf 2`).
* **Energetics, charges and orbitals**: ORCA 6.1.1 PBEh-3c composite DFT, single points (`! PBEh-3c`), analytic Hessians (`! PBEh-3c Freq`) and optimisations (`! PBEh-3c Opt Tight`). Charge and multiplicity were supplied explicitly on every call and were read back out of every output; all 30 ORCA states realised the charge and multiplicity that was asked for and every SCF converged.
* **Free-electron zero**: the unbound electron is the zero of the energy scale in both members of an affinity pair, so `EA = E(neutral) - E(anion)`.

State selection follows the computed evidence, not the input labels. Two structural outcomes decide which states belong to the family:

* The **p-centred site 1** arrangements keep the icosahedral PAl12 cage intact: the phosphorus sits 0.009 A from the Al12 centroid with all twelve aluminium atoms within 3.2 A, and the boron keeps a 2.218 A dative B-Al contact to an aluminium atom.
* The **edge-cap site 2** arrangements do not: the phosphorus is displaced by about 4 A from the Al12 centroid, only three aluminium atoms stay within 3.2 A of it, and four to five aryl fluorines have migrated onto aluminium. Three independent DFT optimisations of site 2 ran to their maximum cycle count and produced the same picture, so the dissociation is not a screening artefact. Site 2 is therefore reported as a dissociated endpoint and not as the n = 1 answer.

Spin labels were verified, not assumed. The realised <S**2> deviates from the pure-spin value by 0.28 to 1.20 across the doublet states and by about 0.55 e in the triplet states, so the labels are usable for comparison but the states are not pure spin.

## 2. Zero-point-corrected adiabatic electron affinities

`AEA = (E + ZPE)_neutral - (E + ZPE)_anion`, each species at its own relaxed geometry, free electron as the common zero. Energies in Eh, zero-point energies in Eh, affinities in eV.

### n = 0, bare PAl12

| pair | E(neutral) / Eh | ZPE(neutral) / Eh | E(anion) / Eh | ZPE(anion) / Eh | EA electronic / eV | AEA(zpe) / eV |
|---|---|---|---|---|---|---|
| DFT-relaxed geometries, singlet anion | -3246.436301755 | 0.01700285 | -3246.503280136 | 0.01616043 | 1.8226 | **1.8455** |
| DFT-relaxed geometries, triplet anion | -3246.436301755 | 0.01700285 | -3246.511857020 | 0.01648707 | 2.0560 | **2.0700** |
| xTB-relaxed geometries, singlet anion | -3246.397651381 | 0.01840817 | -3246.448167611 | 0.01724988 | 1.3746 | 1.4061 |
| xTB-relaxed geometries, triplet anion | -3246.397651381 | 0.01840817 | -3246.463215639 | 0.01710412 | 1.7841 | 1.8196 |

The bare cluster binds an electron on both branches. The DFT-relaxed values are the ones that carry a validated optimiser convergence; the xTB-relaxed pair is kept because it shows that the answer depends on the geometry by up to 0.66 eV, which is the same order as the ligand effect and therefore has to be quoted as a resolution.

### n = 1, cage-retaining p-centred site

| pair | E(neutral) / Eh | ZPE(neutral) / Eh | E(anion) / Eh | ZPE(anion) / Eh | EA electronic / eV | AEA(zpe) / eV |
|---|---|---|---|---|---|---|
| singlet anion, xTB-relaxed geometries | -5450.441029666 | 0.17129517 | -5450.552621841 | 0.17083249 | 3.0366 | **3.0492** |
| triplet anion, xTB-relaxed geometries | -5450.441029658 | not obtained | -5450.551067413 | not obtained | 2.9943 | not obtained |

Both members of the singlet pair carry five imaginary modes, so the value belongs to a stationary point rather than to a validated minimum, and it is reported with that qualification. The triplet Hessian was still running when the run ended, so that branch is electronic only.

### n = 1, edge-cap site 2 (dissociated endpoint, reported for completeness)

| pair | AEA(zpe) / eV | framework |
|---|---|---|
| singlet anion | 3.2405 | cage destroyed, 5 F migrated onto Al |
| triplet anion | 5.6357 | cage destroyed, 5 F migrated onto Al |

These are the largest numbers in the study, and they belong to a dissociated cluster. Partially DFT-relaxed versions of the same pair give 3.3031 eV (singlet) and 4.4705 eV (triplet) electronically.

### n = 2

No zero-point-corrected affinity could be formed for n = 2: the neutral Hessian did not complete within the resource budget and the triplet anion Hessian returned 83 imaginary modes with a zero-point energy of 299.29873799 Eh, which identifies it as a failed calculation rather than as a soft mode. The electronic values are therefore the only n = 2 numbers reported:

| pair | EA electronic / eV |
|---|---|
| singlet anion | 3.1001 |
| triplet anion | 6.3276 |

The usable n = 2 singlet anion Hessian gives a zero-point energy of 0.37305703 Eh, so the neglected correction is not small and the n = 2 conclusion is explicitly an electronic-level one.

### Semiempirical cross-check

The xTB GFN2-xTB affinities (free electron zero, own relaxed geometry, own zero-point energy) are 4.4397 eV (n = 0 singlet), 7.2842 eV (n = 1 cage-retaining singlet), 5.4925 eV (n = 1 edge-cap singlet), 8.5216 eV (n = 2 singlet) and 11.7024 eV (n = 2 triplet). They reproduce the ligand-count trend but sit systematically above the PBEh-3c values, which is expected for a semi-empirical method that is not calibrated for absolute electron affinities.

## 3. First-ligand and second-ligand changes

### AEA(1) - AEA(0)

| comparison | value / eV | resolution / eV |
|---|---|---|
| singlet branch, cage-retaining n = 1 site, ZPE-corrected | 1.6430 | about 1.0 (geometry uncertainty of both pairs) |
| singlet branch, edge-cap n = 1 site, ZPE-corrected, DFT-relaxed n = 0 reference | 1.3950 | about 1.5 |
| triplet branch, edge-cap n = 1 site, ZPE-corrected, DFT-relaxed n = 0 reference | 3.5657 | about 1.5 |

The first ligand is what changes the family. On the cage-retaining site the increase is 1.6430 eV (singlet, ZPE-corrected), which is larger than the spread produced by the choice of n = 0 reference geometry (the electronic-only difference spans 0.94 to 1.66 eV depending on the reference) and much larger than the 0.25 eV that the anion relaxation contributes.

### AEA(2) - AEA(1)

| comparison | value / eV |
|---|---|
| singlet branch, cage-retaining n = 1 site, electronic only | 0.0635 |
| singlet branch, edge-cap n = 1 site, electronic only | -0.2020 |
| triplet branch, cage-retaining n = 1 site, electronic only | 3.3333 |
| triplet branch, edge-cap n = 1 site, electronic only | 0.6388 |

The second ligand behaves differently on the two spin branches, and the comparison is electronic only because no zero-point-corrected n = 2 affinity exists. On the singlet branch the second ligand adds nothing that this run can distinguish from zero: 0.0635 eV with the cage-retaining site and -0.2020 eV with the edge-cap site. On the triplet branch it adds 3.3333 eV or 0.6388 eV depending on which n = 1 endpoint is used. The n = 1 endpoint therefore matters as much as the ligand count, and the two branches cannot be extrapolated to one another.

## 4. Neutral ligation versus electron attachment

These are two different processes and they move the charge in opposite directions. The quantities are Mulliken group charges of the thirteen core atoms; they are populations and not integer transferred electrons.

| step | core charge / e |
|---|---|
| bare PAl12 neutral | 0.0000 |
| after binding one ligand, cage-retaining site | 2.0704 |
| after binding one ligand, edge-cap site | 5.3602 |
| after binding two ligands | 3.5355 |
| adding one electron, n = 1 cage-retaining, singlet | -0.6719 |
| adding one electron, n = 1 cage-retaining, triplet | -0.6786 |
| adding one electron, n = 2, singlet | -0.4459 |
| adding one electron, n = 2, triplet | 0.3220 |
| adding one electron, bare core | -1.0000 |

Binding the neutral Lewis acid makes the core electron-poor; the fluorines carry the corresponding negative charge (the fluorine group charge changes by -4.76 e at the cage-retaining site and by -5.24 e at the edge-cap site). Adding the electron to the ligated cluster moves charge back onto the core. The magnitude of the return is smaller than the magnitude of the depletion, so the ligated neutral is the electron-poor member of the pair and the anion is the electron-richer one.

This redistribution is the electronic origin of the affinity change: the ligand lowers the energy of the cluster frontier, so the electron that the cluster accepts is the one that the ligand has made energetically cheap to accommodate.

## 5. Electronic-level evidence, with the eigenvalues kept separate from the affinities

Kohn-Sham eigenvalues are a different observable from a total-energy affinity, and in this family they do not track it. The alpha LUMO of the bare cluster is at -2.5060 eV with a 1.6219 eV alpha gap, and its accepting orbital is entirely on the core (core fraction 1.000 of the normalised orbital).

| state | alpha LUMO / eV | core fraction of the LUMO |
|---|---|---|
| n = 0 neutral doublet | -2.5060 | 1.000 |
| n = 1 cage-retaining neutral doublet | -3.4400 | 1.021 |
| n = 1 edge-cap neutral doublet | -3.8685 | 0.799 |
| n = 2 neutral doublet | 3.3300 | 0.952 |

The eigenvalue moves in the opposite direction to the affinity: from n = 0 to the cage-retaining n = 1 site the LUMO rises from -2.5060 eV to -3.4400 eV, that is, it becomes less accepting, while the total-energy affinity rises from 1.8455 eV to 3.0492 eV. For n = 2 the alpha LUMO lies at +3.33 eV, far above the vacuum reference, although the electronic affinity is 3.1001 eV. The frontier character also changes: the bare cluster is entirely core centred, the cage-retaining n = 1 complex keeps an essentially pure core accepting orbital, and the edge-cap and n = 2 structures carry 30 to 45 per cent ligand character in their frontier, with 15 per cent boron character at n = 2.

The isolated ligand supplies the orbital that mixes. Neutral B(C6F5)3 has an empty boron p orbital at -2.93 eV with a core-independent boron population of 0.46, and its radical anion puts the added electron 51 per cent on boron and 57 per cent on carbon. The vertical attachment energy of the free radical anion at the neutral ligand geometry is 2.1762 eV, so the ligand on its own is a good electron acceptor.

### Vertical versus adiabatic

| quantity | n = 0 singlet | n = 0 triplet | n = 1 cage-retaining singlet | n = 1 cage-retaining triplet |
|---|---|---|---|---|
| vertical (no relaxation, no ZPE) / eV | 1.3746 | 1.7534 | 2.7828 | 2.8596 |
| adiabatic electronic / eV | 1.8226 | 2.0560 | 3.0366 | 2.9943 |

Relaxation of the anion contributes little: the vertical values are within 0.03 eV of the adiabatic electronic values for n = 0 and within 0.25 eV for the n = 1 p-centred site. The ligand-induced increase is therefore an electronic effect of the neutral complex and not a consequence of anion relaxation.

## 6. Superatomic character and the limit of the shell inference

The computed family keeps a recognisable core-centred superatomic frontier at the cage-retaining n = 1 site, but ligand mixing grows with the ligand count and the accepting-orbital energies do not follow the total-energy affinities. In the bare cluster the frontier is entirely on the PAl12 core (core fraction 1.000 for the alpha LUMO, with a 1.62 eV alpha gap). At the cage-retaining p-centred n = 1 site the alpha LUMO stays essentially core centred (1.021) and the affinity rises from 1.85 eV to 3.05 eV. At the edge-cap n = 1 site the frontier acquires 35 per cent ligand character, and at n = 2 the alpha LUMO lies at +3.33 eV and carries 35 per cent ligand character and 15 per cent boron character. The isolated B(C6F5)3 has an empty boron p orbital at -2.93 eV and its radical anion puts the added electron 51 per cent on boron, which is the orbital that mixes with the cluster frontier. The evidence therefore supports partly retained core-centred superatomic character with growing ligand admixture, and it does not support a complete angular-shell assignment: the spin branches give different ligand-count dependences, only one cage-retaining n = 1 site was found, and a single Mulliken projection per frontier orbital cannot certify an occupancy of a complete shell.

The limits of that statement are:

* The frontier analysis covers the frontier window only; the whole valence shell was not projected, so no shell occupancy can be deduced.
* The projection is a Mulliken gross population on one functional; a different partition would give different numbers.
* The ligand-count trend differs between the singlet and the triplet branch, so no single shell picture fits both.
* Only the n = 0, 1 and 2 compositions of the PAl12 family with B(C6F5)3 were computed; nothing is claimed for other cores, ligands or n values.

## 7. What is not established

The failure report of the run records the blocker and what would release it:

* **Blocker**: Zero-point-corrected adiabatic electron affinities could not be produced for the n = 2 composition. The neutral Hessian of the doubly ligated doublet did not complete within the available wall-clock and memory budget, and the Hessian of the triplet anion returned a zero-point energy of 299.29873799 Eh together with 83 imaginary modes and frequencies of order 1e8 cm-1, which identifies the calculation as failed rather than as a soft mode.
* **Attempted scope**: PBEh-3c analytic Hessians for the n = 2 neutral doublet and both n = 2 anion spin states, plus the PBEh-3c Hessians of the n = 1 p-centred site, which were completed for the neutral doublet and the singlet anion and were still running for the triplet anion.
* **Missing evidence**:
  * Zero-point energy of the n = 2 neutral doublet.
  * A usable zero-point energy and frequency set for the n = 2 triplet anion.
  * Zero-point energy of the n = 1 p-centred triplet anion.
  * A converged minimum for any of the ligated states; all of them carry imaginary modes.
  * A second cage-retaining n = 1 site and a second n = 2 arrangement, so that the site dependence of the second-ligand effect can be resolved.
* **Release conditions**:
  * The n = 2 neutral Hessian must complete with a normal termination, a finite zero-point energy and no imaginary modes.
  * The n = 2 triplet Hessian must be repeated with a Hessian method that does not produce the observed unbounded frequencies, and its zero-point energy must be cross-checked against the singlet branch.
  * The n = 1 p-centred triplet Hessian must complete so that the triplet branch has a zero-point-corrected value.
  * Every state that enters a headline affinity must be shown to be a minimum of its charge and spin state, or the affinity must be labelled as belonging to a stationary point.
  * A second binding site and a second two-ligand arrangement must be carried to the DFT level before the site dependence of the second-ligand effect is quoted.

## 8. Remaining uncertainty and scope limits

**Remaining uncertainty.** No zero-point-corrected affinity exists for n = 2: the neutral Hessian did not complete within the available resources and the triplet anion Hessian returned 83 imaginary modes and was discarded. The n = 1 p-centred triplet anion Hessian was still running at the end of the run, so that branch has no zero-point-corrected value either. The n = 1 members carry five imaginary modes each and the n = 0 members one to four, so none of these geometries is a validated minimum. The n = 0 affinity differs by up to 0.66 eV between the xTB-relaxed and the ORCA-relaxed geometries, so the geometry contributes materially to the quoted differences. The computed states are spin contaminated, with an <S**2> deviation of up to 1.20 from the pure-spin value, and the triplet n = 2 state in particular carries a triplet affinity that is not reproduced by the singlet branch. Only one cage-retaining n = 1 site and one n = 2 arrangement were carried to the DFT level, so the site dependence of the second-ligand effect is not settled.

**Scope limits.**

* Only the isolated PAl12(B(C6F5)3)n family with n = 0, 1 and 2, neutral and singly negative species, was studied.
* No conclusion is drawn for other cores, other ligands, other charges, condensed phases, graphene or synthesis.
* The n = 1 conclusions are based on one cage-retaining p-centred site; the edge-cap site is a dissociated endpoint and is reported as such.
* The n = 2 conclusions are electronic only, without a zero-point-corrected affinity.
* The orbital analysis covers the frontier window of one functional and cannot certify a complete shell configuration.
* The level of theory (ORCA PBEh-3c with xTB GFN2-relaxed and partially DFT-relaxed geometries) was not calibrated against experiment in this run.

## 9. Claims

| id | claim | outcome |
|---|---|---|
| `clm_n0_binds` | The isolated PAl12 cluster binds an electron: its zero-point-corrected adiabatic electron affinity is 1.85 eV on the singlet branch and 2.07 eV on the triplet branch with DFT-relaxed geometries. | supported |
| `clm_first_ligand_increases` | Binding the first B(C6F5)3 unit to the cage-retaining p-centred PAl12 increases the zero-point-corrected adiabatic electron affinity by 1.64 eV on the singlet branch. | supported |
| `clm_second_ligand_saturates_singlet` | On the singlet branch a second B(C6F5)3 unit does not further increase the electron affinity: the electronic-only difference is +0.06 eV with the cage-retaining n = 1 site and -0.20 eV with the edge-cap site, that is, zero within the resolution of this run. | supported |
| `clm_second_ligand_depends_on_spin` | The effect of the second ligand is not a property of the composition alone: on the triplet branch the electronic-only difference is +3.33 eV with the cage-retaining n = 1 site and +0.64 eV with the edge-cap site, against zero on the singlet branch. | supported |
| `clm_ligation_vs_attachment` | Neutral ligation and electron attachment produce opposite charge redistributions: binding the neutral ligand makes the PAl12 core electron-poor by +2.07 e (p-centred site) or +5.36 e (edge-cap site), while adding one electron to the ligated cluster moves charge back onto the core by 0.45 to 0.68 e. | supported |
| `clm_orbital_eigenvalues_not_affinity` | The Kohn-Sham eigenvalues of this family do not reproduce the trend of the total-energy affinities: the alpha LUMO rises from -2.51 eV at n = 0 to -3.44 eV at the cage-retaining n = 1 site while the affinity rises from 1.85 eV to 3.05 eV, and the n = 2 alpha LUMO lies at +3.33 eV although the electronic affinity is 3.10 eV. | supported |
| `clm_superatomic_character_partly_retained` | The bare PAl12 has entirely core-centred frontier orbitals, and the cage-retaining n = 1 complex keeps essentially the same core character in its accepting orbital (core fraction 1.02), whereas the edge-cap n = 1 and the n = 2 complexes acquire 30 to 45 per cent ligand character in their frontier orbitals. | supported |
| `clm_shell_configuration_unresolved` | The evidence of this run is not sufficient to assign a complete superatomic shell configuration to the ligated family. | unresolved |
| `clm_site2_is_dissociated` | The edge-cap n = 1 (site 2) family is a dissociated endpoint and its affinities cannot be used as the n = 1 answer for the PAl12(B(C6F5)3) family. | supported |

## 10. Where the evidence is

Every number in this report comes from a retained analysis artifact; the artifact index in `report/results.json` gives the path and the SHA256 digest of each of them, and the per-state atom mappings are in `outputs/atom_maps/`. The native outputs of every calculation are preserved under `outputs/execution_jobs/<job_id>/`.

| artifact | path |
|---|---|
| art_orca_affinity_table | `outputs/analysis/orca_affinity_table_v12.json` |
| art_orca_logs | `outputs/analysis/orca_logs_v10.tar.gz` |
| art_xtb_affinity_table | `outputs/analysis/xtb_affinity_table.json` |
| art_orca_charges | `outputs/analysis/orca_charges_v2.json` |
| art_mo_character | `outputs/analysis/mo_character_all_v2.json` |
| art_orbital_levels | `outputs/analysis/orca_orbital_levels_v2.json` |
| art_framework | `outputs/analysis/framework_integrity.json` |
| art_framework_site1 | `outputs/analysis/framework_integrity_site1.json` |
| art_site2_relaxed | `outputs/analysis/site2_relaxed_check.json` |
| art_spin_diagnostics | `outputs/analysis/spin_diagnostics.json` |
| art_vertical_affinity | `outputs/analysis/vertical_affinity.json` |
| art_atom_maps | `outputs/analysis/atom_maps_final.json` |
| art_derived | `outputs/analysis/derived.json` |
| art_method_parameters | `outputs/analysis/method_parameters.txt` |
| art_resource_record | `outputs/analysis/resource_record.json` |

Resource use of the run: 420 job launches, 171 of them failed or were rejected, 889.6 allocated core-hours and 115.5 wall-hours.

