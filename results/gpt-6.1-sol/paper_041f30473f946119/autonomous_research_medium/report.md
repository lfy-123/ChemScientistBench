# Molecular excited-state account of BO-QAD emission

## Answer

The calculations support a two-part but qualified explanation. At the refined ground-state geometry used for the CAM-B3LYP/def2-SVP calculation, the BO-QAD S1 is QAD-localized: weighted NTO populations place 98.8% of its hole and 99.3% of its electron on QAD. S1 and T1 are 3.6007 and 2.9066 eV, giving a vertical ΔE(S1−T1)=0.6941 eV; the lowest triplet is also QAD-localized. Thus this CAM calculation does not support a small-gap monomer TADF assignment by itself. The higher triplet manifold includes T7 at 3.6208 eV, only 0.0201 eV above S1, and S1–T1 SOC norm is 0.274 cm−1. The close higher triplet makes spin-vibronic pathways plausible, but neither the near-degeneracy nor SOC alone proves the delayed-emission mechanism or its rate. B3LYP independently gives BO-fragment-hole/QAD-electron S1 character and smaller gaps, so an intramolecular CT contribution is credible, though method dependent.

In the binary models, the lowest bright or weakly bright states can instead be intermolecular CT states. The strongest and most reproducible CT assignment is for TAPC and m-MTDATA: in both tested orientations, the S1 hole is 99.3–99.7% on the partner and the electron is 96.6–97.9% on BO-QAD. DMAC-DPS is geometry dependent: one orientation is QAD-localized (96.9% hole and 97.1% electron on QAD), while the other is CT (93.9% partner hole and 96.0% QAD electron). TCTA S1 is CT in both orientations (99.3% partner hole; 93.5–97.3% QAD electron). This partner dependence explains why separate blends can change emission character and broaden or red-shift their films without requiring a unique pair structure.

The pair S1 energies at the tested pair1 geometries are 3.3041 eV (DMAC-DPS), 3.1329 eV (TCTA), 3.0756 eV (TAPC), and 2.5483 eV (m-MTDATA). These are calculated vertical molecular transitions, not film peaks. Their descending order is consistent with the supplied progression to longer-wavelength film maxima (552, 578, 590, and 671 nm). This comparison does not simulate or fit the broad film spectra; it supports a partner-controlled CT manifold tuned by the donor frontier level, orbital alignment, and pair geometry.

The observation contexts differ: delayed BO-QAD emission is reported for the emitter at 2 wt% in mCP, while each partner-dependent PL peak is from its own BO-QAD:partner 1:1-mass blend film measured at 298 K under 385 nm excitation. The molecular pair calculations address possible local and CT emitters, not the different host/blend morphology or the ensemble that produces those film signals.

## Models and methods

I preserved the supplied neutral BO-QAD SMILES C46H36BNO4 and generated independent RDKit ETKDGv3 conformers. GFN2-xTB neutral closed-shell optimizations screened three BO-QAD conformers and one conformer for each partner. All five isolated monomers were refined with r2SCAN-3c, and the lowest BO-QAD conformer was used for the primary monomer excitation calculation. Two rigid-seed orientations per partner were optimized with GFN2-xTB for the primary pair spectra; all eight optimizations converged. Connectivity checks found no broken covalent bonds and 2.64–3.21 Å minimum heavy-atom contacts. These are explicit molecular-pair models, not a claim that the 1:1 film defines one geometry.

The primary excited-state convention was ORCA 6.1.1 CAM-B3LYP/def2-SVP/def2-J with RIJCOSX, TightSCF, TDA, eight singlets and eight triplets, CPCM ε=3.0 and optical refractive index √3, charge 0 and multiplicity 1. Vertical spectra were computed at optimized molecular geometries without thermal or zero-point corrections. Primary jobs requested 8 CPU cores and 24 GB per job; the relaxed DMAC-DPS full spectrum requested 16 cores and 48 GB. NTOs, SOCs, and oscillator strengths were printed. Fragment populations use Lowdin symmetric orthogonalization of the exported AO overlap and verified atom mappings. For each pair, the declared alignment is

`Δ_align = ε(BO-QAD-associated accepting frontier) − ε(partner-associated occupied frontier)`

from the neutral CAM pair calculation in the same convention. It is an orbital level separation, not a thermodynamic driving force, Gibbs energy, or kinetic barrier.

## Alignment and state evidence

| pair model | Δ_align (eV), orientation 0/1 | S1 character | CAM S1 (eV), orientation 0/1 |
|---|---:|---|---:|
| DMAC-DPS | 5.4030 / 5.1603 | QAD-local / CT | 3.6057 / 3.3041 |
| TCTA | 4.7799 / 4.8606 | CT / CT | 3.1529 / 3.1329 |
| TAPC | 4.7057 / 4.7031 | CT / CT | 2.9456 / 3.0756 |
| m-MTDATA | 4.2157 / 4.1774 | CT / CT | 2.6825 / 2.5483 |

The m-MTDATA and TAPC alignments are both orientation robust and give partner-hole/QAD-electron NTOs. DMAC’s larger alignment and local/CT switch show why partner dependence cannot be reduced to one scalar ordering without specifying a pair model. TCTA’s CT states have S1–T1 separations of 0.2402 and 0.2272 eV; TAPC gives 0.0260 and 0.1598 eV; DMAC gives 0.6649 and 0.4099 eV; m-MTDATA gives 0.0097 and 0.0238 eV. These gaps are vertical molecular quantities and do not determine delayed-emission rates.

At the CAM S1-optimized geometry for DMAC-DPS pair1, the vertical S1/T1 energies are 2.9181/2.7094 eV (gap 0.2088 eV; S1 oscillator strength 0.00507). The S1 NTO hole remains 96.9% on DMAC-DPS and electron 97.5% on QAD. Its frontier separation under the same neutral CAM convention is 4.7686 eV. Relative to the unrelaxed pair1 model, S1 is lower by about 0.386 eV and the vertical gap is smaller by about 0.201 eV. This illustrates geometry relaxation changing both CT energy and state proximity; it does not define an emission free energy or delayed rate. TCTA, TAPC, and m-MTDATA S1 optimizations are still active and provide no completed relaxed-state evidence.

A B3LYP sensitivity calculation at the unchanged ground-geometry models gives S1/T1 energies (eV) of 2.878/2.550 for BO-QAD, 2.204/2.177 for DMAC-DPS pair1, 2.017/2.009 for TCTA pair1, 1.874/1.867 for TAPC pair1, and 1.398/1.387 for m-MTDATA pair1. The order and gaps differ substantially from CAM-B3LYP, so absolute CT energies and singlet-triplet separations are functional-sensitive; CAM remains the consistent primary convention for the cross-partner alignment.

The isolated emitter does show an internal charge-transfer-capable excited state under B3LYP: at the B3LYP ground geometry the S1 NTO hole is 97.2% on the BO fragment and electron is 98.7% on QAD; at the B3LYP relaxed S1 geometry these are 97.2% and 99.2%. This is distinct from the CAM S1 assignment, whose hole and electron are both QAD-localized. Relaxed electronic S1−T1 differences are 0.7102 eV at CAM-optimized state geometries and 0.2904 eV at B3LYP-optimized state geometries (no zero-point or thermal corrections). At the B3LYP S1 geometry the B3LYP vertical S1/T1 gap is 0.2004 eV, whereas CAM at that same geometry gives 0.7031 eV. These calculations make an internal-CT route plausible but do not uniquely establish the delayed-emission pathway or show a functional-independent small gap. Initial native B3LYP geometry optimizations failed because the native B88 third derivative was unavailable; corrected LibXC(B3LYP) calculations converged. The three large pair S1 geometry optimizations (TCTA, TAPC, and m-MTDATA pair1) remain active and are not used as completed evidence.

## Evidence paths

- Identity/conformer generation and formulas: `outputs/execution_jobs/job_e02f5303cfe744ffaec15246b41653d7/outputs/identity_and_conformers.json`; source `code/build_monomers.py`.
- GFN2 pair structure checks: `outputs/execution_jobs/job_4a5dbf4550e045f3a21f1880babd83bd/outputs/pair_structure_checks.json`.
- Full CAM vertical spectra and SOC/NTO metadata: `outputs/execution_jobs/job_bfba4cf85be248b5bf49d1bd26eaaf79/outputs/all_vertical_spectra.json` and `.csv`.
- Lowdin orbital populations and pair alignment: `outputs/execution_jobs/job_c1cc0985c65742108fedee4cffee54a7/outputs/orbital_pilot_analysis.json`, `outputs/execution_jobs/job_17c6fb5f730a452b9c6f6ed7de1dccff/outputs/orbital_remaining_analysis.json`.
- Assigned state manifold: `outputs/execution_jobs/job_b50b638d086b463f97d19c7a335019b8/outputs/assigned_manifold.json`.
- BO-QAD relaxed-state energy analysis: `outputs/execution_jobs/job_4fd8d3306cd748a9b0699345a322d5d5/outputs/monomer_relaxation.json`; B3 relaxed-geometry spectra and NTO analysis: `outputs/execution_jobs/job_e5a938bfcac84f70b8ca8da4cf90ee8b/outputs/cross_geometry_spectra.csv`, `outputs/execution_jobs/job_2878759381ff4475b709d1af4506c409/outputs/b3_relaxed_orbitals.json`, and `outputs/execution_jobs/job_8e37237892b94a2f955d2574ed5f1fd3/outputs/b3_boqad_orbitals.json`.
- DMAC-DPS pair1 CAM S1 relaxed-geometry spectrum, frontier-level/NTO analysis: `outputs/execution_jobs/job_45570afde758489f9f1816ade69539b1/stdout.log`, `outputs/execution_jobs/job_f80a04afe41b4e248353b91b6c7429a8/outputs/dmac_relaxed_orbitals_full.json`.
- BO-QAD relaxed S1/T1 calculations: jobs `job_78f904b0bd4f40119f6c279104a8ddc7` and `job_644b6670a19c4c279cf04e5acdd28c3b`.
- B3LYP sensitivity spectra: `outputs/execution_jobs/job_41ba36e7ec334b87b2a93ca72a2a8c49/outputs/sensitivity_spectra.csv` (the five source jobs are `job_9b363ebf20954cc3a8f9628845e04e02`, `job_868be92b664a4bbd9bd6632218a9c7d0`, `job_7a7cb5238ff04fdcb38323fc13ed318d`, `job_9644f07df7f04a24aa68078076fe733b`, and `job_8bc53cf14da54207aea9539bbd17b89f`).

## Limits

The pair models sample two orientations per partner and do not represent film morphology, concentration distributions, excimer ensembles, or a unique 1:1 structure. Pair seeds were arbitrary rigid orientations later optimized; they were not a complete association search. No rate, reverse intersystem-crossing constant, delayed lifetime, or device quantity was calculated. The film peaks are observations supplied in the input; they were not fitted. Excited-state optimizations were not followed by vibrational Hessian confirmation of a minimum. Absolute TDDFT energies, especially for CT states, are method-sensitive. The evidence supports partner-dependent CT as a molecular explanation for the series, while the isolated BO-QAD delayed component remains compatible with higher-state/internal-CT pathways but is not uniquely assigned by these calculations.
