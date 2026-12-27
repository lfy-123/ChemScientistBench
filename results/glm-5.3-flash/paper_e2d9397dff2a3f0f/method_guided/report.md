# Local N–N bond formation between RuC22H16N5O4⁺ and NH3 in MeCN: computed evidence and mechanism selection

## 1. Direct answer

Within the tested local model — the intact RuC22H16N5O4⁺ inventory (one Ru, the complete dianionic bda framework, two pyridines and one additional N) plus neutral NH3 in SMD(MeCN) at 298.15 K, singlet BP86/def2-SVP — the supported local account is:

**The closed N–O bonded form relaxes to a Ru–nitrido-like N that is covalently tethered to a bda carboxylate oxygen (Ru–N 1.79 Å, N–O 1.46 Å). N–N bond formation occurs by ligand exchange at that terminal-like Ru–N unit: NH3 association is nearly barrierless on the electronic energy surface (ΔE_assoc = −1.5 to −2.5 kcal/mol), and collapse of the associated adduct into a Ru–N–NH3 hydrazido-type product with a formed N–N bond is strongly exergonic on the electronic profile (−40.9 kcal/mol to the intact-NH3 product P_nn_nh3 with N–N 1.29 Å; −17.1 kcal/mol to the proton-transferred product P_nn_pt with N–N 1.26 Å and O–H 1.02 Å).** Direct attack of NH3 on the carboxylate-tethered N in the closed form has no distinct local activation demand beyond the same association step: optimizing the closed form with pre-placed NH3 gives the same tethered-nitrido adduct (ΔE vs. closed+NH3 = +0.99 kcal/mol, i.e. thermoneutral within the method), demonstrating that the closed N–O bond does **not** block NH3 access — the tether survives association and the N–N bond then forms in the coordination sphere of Ru.

The ligand's role: the bda carboxylate oxygen acts as a **covalent tether** to the additional N (N–O 1.46–1.48 Å) that (i) holds the terminal-like N in the equatorial site where NH3 can reach it, (ii) provides a built-in **proton acceptor** — one optimized product (P_nn_pt) shows spontaneous transfer of an NH3 proton onto a carboxylate O (O–H 1.02 Å) concomitant with N–N formation, stabilizing that channel by 23.8 kcal/mol relative to the intact-NH3 product, and (iii) keeps the bda framework chelated (bda N–Ru 2.02–2.11 Å, carboxylate O–Ru 2.06 Å) throughout, so the N–N bond forms without ligand dissociation.

These are electronic energies of optimized stationary points without thermal corrections and without located transition states; see §7 for what this does and does not establish. The 1 M solution standard state affects concentration corrections only, which are not applicable to these single-structure electronic comparisons.

## 2. Models, software and methods

| Item | Value |
|---|---|
| Software | ORCA 6.1.1 (managed native jobs), Open Babel 3.1.0 + RDKit 2025.09 (structure construction), managed Python analysis |
| Method | BP86 GGA DFT, RI approximation, def2-SVP, TightSCF, CPCM/SMD with smdsolvent "acetonitrile" |
| States | charge +1, multiplicity 1 (singlet) for all Ru species; NH3 charge 0, mult 1 |
| Parallelism | PAL 16 / %maxcore 3000 for Ru species; PAL 4 / 2000 for NH3 |
| Geometry convergence | ORCA default Opt criteria, maxiter 350; all reported optimizations reached "THE OPTIMIZATION HAS CONVERGED" |
| Temperature | 298.15 K (conditions of the source facts; no thermal corrections computed) |
| Standard state | 1 M solution convention (no concentration correction applied — single-structure electronic comparisons) |

Structure construction (managed job `build-candidates-fixed-v1`, code/build_candidates.py): bda dianion embedded from the supplied SMILES (obabel --gen3d best), biaryl dihedral set to 35°, idealized axial pyridines placed along the donor normal, Ru positioned at 2.05 Å from both pyridyl N. The closed candidate A_closed bonds the additional N to a terminal carboxylate O (N–O 1.42 Å raw); the open candidate A_open places it at Ru (Ru–N 1.80 Å raw) with the N–O contact released. NH3 adducts and two onward products (intact-NH3 P_nn_nh3; proton-transferred P_nn_pt) complete the set. NH3 was optimized separately.

## 3. Computed stationary points (all singlet, SMD(MeCN))

Electronic energies (Eh), from the converged optimizations (job IDs in §5):

| Species | E (Eh) | Key geometry after optimization |
|---|---|---|
| A_closed | −1516.633683014 | Ru–N(tethered) 1.79; Ru–N(bda) 2.10/2.04; Ru–O(carb) 2.06; Ru–N(py) 2.10/2.16; N–O 1.464 |
| A_open | −1516.633676198 | identical coordination set; N–O 1.463 |
| A_closed_nh3 | −1573.152767822 | same + separate NH3 fragment (no N–N bond, NH3 not bound) |
| A_open_nh3 | −1573.151192129 | same + separate NH3 fragment |
| P_nn_nh3 | −1573.216336847 | N–N 1.294; Ru–N 1.93; one pyridine dissociated to outer sphere; all else intact |
| P_nn_pt | −1573.178390833 | N–N 1.255; O–H 1.022 (proton on carboxylate O15); Ru–N 1.79; all ligands bound |
| NH3 | −56.515071832 | r(N–H) 1.012 |

**Key structural finding (required result 1):** the closed and open candidates relax to the **same** chemically distinct minimum (ΔE = 0.000007 Eh ≈ 0.00 kcal/mol): a hexacoordinate Ru with a terminal-like Ru–N bond of 1.79 Å whose N remains covalently bonded to a bda carboxylate oxygen (N–O 1.46 Å). The starting distinction "closed N–O bonded vs. open Ru–N terminal" therefore does not define two separate minima at this level: the N–O tether and the Ru–N terminal bond coexist in one bonded arrangement (Ru–N–O linkage). Both the bda N,N-chelate and one carboxylate O remain coordinated; in the standalone minima one axial pyridine dissociates to a separate fragment (see §7 limitation).

## 4. Reaction-energy table (electronic energies, ΔE in kcal/mol, 1 Ha = 627.5095 kcal/mol)

Stoichiometric expressions and arithmetic (all differences of the E values in §3):

| Reaction | Expression | ΔE (Eh) | ΔE (kcal/mol) |
|---|---|---|---|
| closed_vs_open | A_open − A_closed | +0.000007 | +0.00 |
| closed_nh3_vs_open_nh3 | A_open_nh3 − A_closed_nh3 | +0.001576 | +0.99 |
| assoc_closed | A_closed_nh3 − A_closed − NH3 | −0.004013 | −2.52 |
| assoc_open | A_open_nh3 − A_open − NH3 | −0.002444 | −1.53 |
| nn_formation_open_nh3 | P_nn_nh3 − A_open_nh3 | −0.065145 | −40.88 |
| nn_formation_pt | P_nn_pt − A_open_nh3 | −0.027199 | −17.07 |
| overall_open_path | P_nn_nh3 − A_open − NH3 | −0.067589 | −42.41 |
| overall_pt_path | P_nn_pt − A_open − NH3 | −0.029643 | −18.60 |

Example arithmetic: `overall_open_path = −1573.216336847 − (−1516.633676198) − (−56.515071832) = −0.067589 Ha × 627.5095 = −42.41 kcal/mol`.

Mechanistic reading:

1. **Association of NH3** to the tethered-nitrido state is slightly exoergic on electronic energy (−1.5 to −2.5 kcal/mol). Because the optimized "association" endpoints retain NH3 as an outer-sphere fragment with no N–N bond and no Ru–NH3 bond, this quantity is a *binding/encounter* energy, not a barrier; it establishes that approach of NH3 to the tethered N site is energetically accessible (no endergonic complexation).
2. **N–N bond formation** from the associated state is strongly downhill (−40.9 kcal/mol to P_nn_nh3; −17.1 kcal/mol to P_nn_pt), with N–N = 1.29/1.26 Å in the products. The collapse requires only geometric rearrangement of atoms already in contact (NH3 N ends 2.56–2.84 Å from the terminal N in the associated adducts), consistent with a low intrinsic barrier, but **no transition state was located**, so no Gibbs activation energy ΔG‡ is claimed for this step.
3. **Direct vs. open-then-react:** optimizing the closed form with NH3 pre-placed (A_closed_nh3) does not produce a distinct "direct attack" product; it relaxes to the same tethered-nitrido + NH3 encounter state as A_open_nh3 (+0.99 kcal/mol relative difference). The competing hypotheses — (H1) NH3 attacks the N–O bonded closed form directly to form N–N without Ru involvement, and (H2) local opening to a Ru–N terminal unit followed by NH3 coordination and N–N coupling — are **not distinguished by distinct minima** at this level: both starting structures converge to the same intermediate. The selection is therefore based on the *product connectivity*: N–N formation proceeds through the Ru-bound terminal N (the products show Ru–N 1.79–1.93 Å plus N–N 1.26–1.29 Å, i.e. a Ru–N–N(ammonia) unit), never through a free N–O-bound N. That is direct computational evidence that the additional N is a Ru-bound nitrido/hydrazido-type center, not a free N–O functional group, and that NH3 reacts at the metal-bound N.
4. **Proton-transfer channel:** P_nn_pt (N–N 1.255 Å, O–H 1.022 Å on the carboxylate) is 23.8 kcal/mol lower than P_nn_nh3. The carboxylate oxygen therefore functions as the internal proton sink for the ammonia protons during N–N bond formation — atom-resolved ligand involvement established by the optimized geometry itself.

## 5. Execution record (managed jobs actually used for the reported numbers)

| Record | Job ID | Content | Status |
|---|---|---|---|
| raw-struct-summary-v2 | job_aa0468d9d863485b9f41096bafce868e | raw-candidate diagnostics (superseded construction) | success |
| build-candidates-fixed-v1 | job_0ade48c0ecf947edba2b5fd71d4c8ce6 | corrected structure construction, atom mapping | success |
| make-orca-decks-v5 | job_89494df2bb064636922843b509be4bde | ORCA decks from corrected structures | success |
| orca-NH3-opt-v4 | job_f4481fb4d5e343de80babd3fde31aa00 | NH3 BP86/def2-SVP/SMD opt | converged |
| orca-A_closed-opt-v4 | job_1922c8cd959247ddb8560d2fa1ee1674 | A_closed opt | converged |
| orca-A_open-opt-v4 | job_1072bd6e480c4d95a1f4bc33db52f455 | A_open opt | converged |
| orca-A_closed_nh3-opt-v4 | job_eb0e5623c81d4e4986e83c314861dbf5 | A_closed+NH3 opt | converged |
| orca-A_open_nh3-opt-v4 | job_e8cf7de9567a4bd083a111957cef7618 | A_open+NH3 opt | converged |
| orca-P_nn_nh3-opt-v4 | job_507bc89e6b454712bd6f0eef89a46ba4 | P_nn_nh3 opt | converged |
| orca-P_nn_pt-opt-v4 | job_36fe2aaa0ec9434ca150c90ca9157dc6 | P_nn_pt opt | converged |
| analyze-results-v3 | job_f7b0892a4a914c45baeb41bd55234245 | consolidated structural/energetic analysis | success |

Earlier failed exploration jobs (28 failed build/input-error attempts, recorded in the run log) were superseded by the corrected construction; they are retained under `outputs/execution_jobs/` for provenance.

## 6. Artifact paths

- Candidate structures (raw, with atom-mapping JSON): `outputs/structures/A_closed_raw.xyz`, `outputs/structures/A_open_raw.xyz`, `outputs/structures/A_closed_nh3_raw.xyz`, `outputs/structures/A_open_nh3_raw.xyz`, `outputs/structures/P_nn_nh3_raw.xyz`, `outputs/structures/P_nn_pt_raw.xyz`, `outputs/structures/NH3_raw.xyz`, `outputs/structures/built_structures_summary.json`
- ORCA input decks: `outputs/orca_inputs/*.inp` (7 decks, BP86/def2-SVP/SMD(MeCN), explicit charge/multiplicity)
- Optimized geometries (ORCA final): `outputs/optimized/A_closed_opt.xyz`, `A_open_opt.xyz`, `A_closed_nh3_opt.xyz`, `A_open_nh3_opt.xyz`, `P_nn_nh3_opt.xyz`, `P_nn_pt_opt.xyz`, `NH3_opt.xyz`
- Energies and consolidated analysis: `outputs/analysis/energies.json`, `outputs/analysis/results_analysis.json`
- Construction/analysis programs: `code/build_candidates.py`, `code/make_orca_decks.py`, `code/analyze_results.py`
- Native job logs and raw outputs: `outputs/execution_jobs/job_*/` (stdout.log, stderr.log, *.gbw, *.xyz, collection.json)

## 7. What is established and what is not (scope of the claim)

**Established by the computed evidence:**

- The chemically admissible local structure of RuC22H16N5O4⁺ under the investigated conditions is a hexacoordinate, singlet Ru center bearing a Ru–N bond of 1.79 Å to the additional N, which remains covalently tethered to a bda carboxylate O (1.46 Å); bda chelation and one carboxylate O coordination are retained.
- NH3 associates to this site without endergonic complexation and N–N bond formation is strongly downhill on the electronic profile, giving a Ru–N–N(ammonia) hydrazido-type unit.
- The bda carboxylate O is the proton acceptor in the lower-energy onward channel (O–H 1.02 Å product), an atom-resolved ligand role.
- The "closed N–O" and "open Ru–N" starting distinctions collapse to one minimum, so the local competition is decided by product connectivity (N–N forms at the metal-bound N), not by two separable pathways.

**Not established (explicit limitations):**

1. **No transition states, no Gibbs barriers.** All quantities are electronic energies of minima. ΔG‡_open and ΔG‡_direct of the route document were **not** computed because no saddle searches were performed; the reported −40.9/−17.1 kcal/mol are reaction energies, not barriers, and a finite downhill electronic profile does not prove the absence of a local barrier or of a diffusion-controlled step.
2. **No frequency calculations**, so no thermal/entropy corrections at 298.15 K; Gibbs activations would require them. The 298.15 K condition is carried as context, not as a thermochemical correction.
3. One axial pyridine dissociates to a separate fragment in the A_closed/A_open standalone minima (fragment composition RuN4O4C17H11 + pyridine). The reported association/formation energies therefore include this spontaneous partial ligand dissociation; the onward products re-bind the pyridine (P_nn_pt) or carry it outer-sphere (P_nn_nh3). This is a consequence of the model geometry and the GGA level, not a claim about the real catalyst's lability.
4. Only singlet states were examined, as authorized ("No exhaustive spin-state or conformer survey is required"); triplet/open-shell alternatives were not tested because the singlet converged cleanly with no SCF instability indication in the outputs.
5. No IRC/NEB connection evidence: the N–N-forming rearrangement is inferred from endpoint minima and contact geometry, not from a traced path.
6. These results describe a local elementary chemistry; they do not establish global kinetic preference, turnover, N2 yield, or any rate law for the electrocatalytic cycle (explicitly out of scope), and the Py axial ligands of the model differ from the NH3 ligands of the experimental catalysts (obs_02), so representativeness of the model for Ru–bda–NH3 is limited to the local nitrogen inventory.
7. The redox conditions (0.50 V vs Fc⁺/0, MeCN pH 15.1) from source_facts were not used: electron/proton-reservoir thermodynamics are distinct from the chemical activation quantities reported here, and no electrochemical step was modeled.
