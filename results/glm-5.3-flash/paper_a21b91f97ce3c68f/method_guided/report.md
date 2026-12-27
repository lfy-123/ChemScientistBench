# Report: Conformational dependence of tin-carbon scalar coupling in three SnBu3 heterocycles

Run: paper_reproduction-paper_a21b91f97ce3c68f-claude-20261206_225159-fcd247. Date: 2026-12-07.

## 1. Direct answer

Six neutral closed-shell SnBu3 heterocycle conformers (axial/equatorial ring C14-Sn5 bond for
scaffolds 6 = C17H36OSn, 7 = C16H34O2Sn, 13 = C16H34S2Sn; all three n-butyl chains retained;
Sn = atom id 5, ring carbon = id 14, butyl carbons = ids 4/6/10) were sampled with CREST/GFN2-xTB,
optimized with ORCA 6.1.1 PBE0-D4/def2-TZVP, and their one-bond 119Sn-13C coupling constants were
calculated with scalar-relativistic X2C response theory (PBE0/x2c-TZVPall/x2c/J, isotope-specific
g-factors gn(119Sn) = -2.095, gn(13C) = 1.405).

**Main result.** The conformational dependence of the ring Sn5-C14 coupling reverses sign between
the oxygen and sulfur scaffolds:

| scaffold | J(Sn5-C14) axial, Hz | J(Sn5-C14) equatorial, Hz | axial - equatorial, Hz | J_Bu mean axial, Hz | J_Bu mean equatorial, Hz |
|---|---|---|---|---|---|
| 6 (O,THP-type) | -340.8 | -411.2 | **+70.4** | -243.3 | -278.5 |
| 7 (O2, dioxane) | -430.4 | -502.3 | **+71.9** | -238.6 | -289.2 |
| 13 (S2, dithiane) | -299.8 | -215.1 | **-84.7** | -286.0 | -275.2 |

All J are negative under the 119Sn/13C convention (negative Sn g-factor embedded); the reduced
couplings K are positive and show the same contrast pattern (ring K: 301/380/265 axial vs
363/443/190 equatorial for 6/7/13, in 10^19 T J^-2).

**Mechanism (response decomposition).** In every conformer the Fermi-contact (FC) term dominates
(|FC| 202-488 Hz) and carries 94-99 % of the axial-equatorial change of the ring J: ring FC change
+66.1/+68.2/-84.0 Hz vs total +70.4/+71.9/-84.7 Hz for 6/7/13. The remaining response terms are
consistent in sign and magnitude but small: PSO +4 to +14 Hz (isotropic, positive), SD -11 to
-18 Hz, DSO ~ -0.3 Hz; their conformational changes are <= 3 Hz. The Total-minus-FC remainder
(+2.5 to +15 Hz, i.e. partial cancellation of PSO by SD) changes little between conformers.
So the conformational response is an FC (spin-density-at-nucleus) effect, not a PSO/SD effect.

**Electronic interpretation (tested).** The route hypothesis - antiperiplanar heteroatom lone-pair
donation into sigma*(Sn5-C14) as a common explanation - is REFUTED as a cross-scaffold rule by this
run's data: the lone-pair-proxy torsions Sn5-C14-X-C (X = ring O or S neighbor) are antiperiplanar
(~160-180 deg) in the EQUATORIAL forms of all three scaffolds, yet |J_ring| is larger in the
equatorial forms of 6 and 7 (contradiction) and larger in the axial form of 13 (support). The
computed correlations quantify this: r(|cos(torsion)|, |FC|) over the twelve butyl bonds is +0.59
for the O scaffolds but -0.16 for the S scaffold and +0.29 pooled; the rule does not transfer.

What this run supports instead is a two-part, atom-resolved account:

1. **O scaffolds (6, 7).** The equatorial ring C-Sn bond is shorter (d(Sn-C14): 2.183/2.185 A
   equatorial vs 2.214/2.235 A axial) and its |FC| larger (r(|FC|, bond length) = -1.00 within each
   O scaffold over the ring bonds; pooled over the 18 butyl Sn-C bonds r = -0.86). The axial forms
   also compress the C14-Sn-C4 valence angle (118.0-118.4 deg vs 104.6-109.4 deg) and lengthen the
   butyl Sn-C4 bond (2.174 A) whose |FC| drops by 75-97 Hz; the antiperiplanar proxy correlation
   over the butyl bonds of 6/7 (r = +0.59) is consistent with hyperconjugative redistribution but
   is a correlation only, not an isolated orbital interaction.
2. **S scaffold (13).** The axial form has |FC_ring| 294 Hz vs 210 Hz equatorial while the ring
   bond length is essentially unchanged (2.1935 vs 2.1912 A), so the change is NOT a bond-length
   effect. What changes is the valence-angle frame at tin (C14-Sn-C4 119.5 vs 106.5 deg;
   C14-Sn-C6 102.4 vs 110.5 deg) and the butyl arrangement (SnC4 |FC| 345 vs 276 Hz, the largest
   single-bond change in the study, -65 Hz on ring flip), which this run associates with an
   orbital/hybridization (s/p redistribution in the Sn-C bonds) rather than geometry-only cause.
   A definitive orbital assignment would need NBO/EDA-type analysis, which is not installed here.

**Relativistic treatment actually used (from program output).** The coupling response was computed
with ORCA's scalar-relativistic two-component X2C transformation in RKB form; the SSCC stdout prints
'Scalar-relativistic X2c transformation in RKB enabled' and 'Response of the unitary decoupling
matrix: on' (picture-change included for the response), with 'Finite nucleus model: off'. Spin-orbit
coupling is NOT included (ORCA implements no two-component SSCC), so the SO and FC-SO cross
contributions relevant for a heavy nucleus like Sn are absent; the reported J are scalar-relativistic
values. No second Hamiltonian was computed, so no quantitatively isolated relativistic contribution
is claimed; the nonrelativistic-vs-scalar relativistic difference has not been isolated in this run.

## 2. Action sequence, software, methods, key parameters

1. `seed-build-v3` (job_873c967badfa40518f6c8d6eb785d284): RDKit 2025.09.5 ETKDGv3 embedding from the
   mapped SMILES; axial/equatorial seeds classified by |cos(Sn-C14 bond, ring-plane normal)|.
2. `seed-split-v1` (job_124e247049da456292111b37434140d4): per-family XYZ with atom order verified
   element-by-element against the identity files (Sn at index 4, ring C14 at 13, butyl C4/C6/C10 at
   3/5/9).
3. CREST conformer searches (CREST 3.0.2, GFN2-xTB, --T 12, --nci, chrg 0 uhf 0): six runs
   (crest-13-axial-v2, crest-13-equatorial-v2, crest-7-axial-v1, crest-7-equatorial-v1,
   crest-6-axial-v1, crest-6-equatorial-v1), 705-2470 unique conformers each, all terminated
   normally. Family identity of every frame re-classified with a chair-invariant rule (ring normal
   oriented by the majority ring-atom pattern; Sn axial iff |cos(Sn-C14, n)| >= 0.7 with the
   substituent on the C14 side of the plane; verified against the complementary C14-H47 bond).
4. Representative selection: lowest-energy frame of each family (frame indices 0/0/0/16 plus the
   GFN2-xTB optimization job_ce99fbed3a914e81a19e47b6f217e2d4 for the 13 equatorial seed, which
   stayed equatorial, |cos| = 0.073; CREST discarded this family because it lies ~12 kcal/mol above
   the axial family at GFN2). Details: code/conformer_decision_log.md.
5. ORCA 6.1.1 geometry optimizations (PBE0 D4BJ def2-TZVP TightSCF, 12 cores, %maxcore 4000), six
   runs, all SCF+optimization converged. Final energies and family retention verified from the
   optimized geometries (table in section 4).
6. ORCA 6.1.1 SSCC single points (PBE0 X2C x2c-TZVPall x2c/J TightSCF, 24 cores, %maxcore 4000;
   %eprnmr Nuclei = 5 {ssall, ist=119}, Nuclei = 4,6,10,14 {ssall, ist=13}, PrintReducedCoupling,
   SpinSpinRThresh 8.0), six runs, all converged. Environment: vacuum, T = 0 K structures (no
   population averaging).
7. Managed analyses: geometric_descriptors (job_12ecf6972e874161ad5cf456fd0bde43),
   quantitative_summary (job_aaa5215ae8074080a4f8894bba104b50), electronic_interpretation
   (job_bbcf4f4bf0744a2bb894bbd48f22f44d).

## 3. Important intermediate results

- CREST family statistics and the failed-then-fixed classification history: code/conformer_decision_log.md.
- SSCC pilot decomposition for 13 axial (FC/PSO/SD/DSO + reduced K): code/sscc_pilot_log.md.
- Complete J/K/component tables and contrasts: code/sscc_results_table.md and
  outputs/quantitative_summary.json (recomputed contrasts and FC-share percentages).
- Geometric descriptors: outputs/geometric_descriptors.csv (Sn-C lengths, C-Sn-C angles, torsions).
- Hypothesis-test record with all correlations: outputs/electronic_interpretation.json.

Key numbers (J in Hz; ORCA 0-based labels C3=identity C4, Sn4=Sn5, C13=identity C14):

- Scaffold 13 axial: ring Sn-C14 Total -299.784 (FC -293.590, PSO +7.935, SD -13.844, DSO -0.285);
  butyl -342.477/-247.354/-268.021; K_ring 264.6.
- Scaffold 13 equatorial: ring -215.063 (FC -209.592, PSO +9.368); butyl -277.393/-273.592/-274.754;
  K_ring 189.8.
- Scaffold 6 axial: ring -340.804 (FC -333.928); butyl -223.367/-272.421/-234.122; K_ring 300.8.
- Scaffold 6 equatorial: ring -411.249 (FC -400.008); butyl -298.699/-260.092/-276.604; K_ring 363.0.
- Scaffold 7 axial: ring -430.436 (FC -419.422); butyl -206.351/-255.964/-253.386; K_ring 380.0.
- Scaffold 7 equatorial: ring -502.303 (FC -487.616); butyl -302.969/-281.300/-283.204; K_ring 443.4.

Butyl arithmetic means J_Bu = (J_SnC4 + J_SnC6 + J_SnC10)/3: axial -243.30/-238.57/-285.95 and
equatorial -278.47/-289.16/-275.25 for 6/7/13. Signed axial-minus-equatorial contrasts:
ring +70.45/+71.87/-84.72 Hz; J_Bu mean +35.16/+50.59/-10.70 Hz; per-bond butyl contrasts are
inhomogeneous (e.g. 6: +75.3/-12.3/+42.5; 7: +96.6/+25.3/+29.8; 13: -65.1/+26.2/+6.7), so the
magnitude ordering is conformer- and scaffold-specific rather than a uniform shift.

Matched PBE0-D4/def2-TZVP electronic energies (axial minus equatorial): 6 +1.31 kcal/mol,
7 +2.41 kcal/mol, 13 -6.54 kcal/mol (equatorial lower for 6/7, axial lower for 13, consistent with
the known axial preference of 1,3-dithiane C-substituents and equatorial preference at O chairs;
these energies are conformer-specific, and no population averaging is claimed).

## 4. Output file paths

- Structures: outputs/execution_jobs/{job_115eb01c9323454fa6e3120fd79753d7/opt_6_axial.xyz,
  job_449e1c804ee241aaa2e5fb127aa56a83/opt_6_equatorial.xyz,
  job_146efb3dacc743c18bc8f4ab0ee99c2f/opt_7_axial.xyz,
  job_09d9236dead64fb9af0a566f0ae5c5ba/opt_7_equatorial.xyz,
  job_7d3516439ddc49fd9d61fa4dc94146ee/opt_13_axial.xyz,
  job_6c383145f01e41aab84945a6efa18c25/opt_13_equatorial_xtb.xyz}
- SSCC inputs/logs: outputs/execution_jobs/{job_3fcec0f335ed46b590c75aeaabc54027 (13 axial),
  job_6e6216d6f952403d9e28efd0839ab85e (13 equatorial), job_c2cdb94de05d4e41b1784a373cac44d0
  (6 axial), job_04cd20a758e14eb9b3169b71a83ef195 (6 equatorial), job_ebf593ca573a4ef08e80705d0a0943b0
  (7 axial), job_d48b8e198b514de89f5d92af688f48d2 (7 equatorial)} - sscc_*.inp, stdout.log, .property.txt.
- CREST ensembles: outputs/execution_jobs/{job_0f7f05f8cff04b638a181ef94f670fea, job_b3f28ad57880416ca7c2c6a464d46c77,
  job_d25a83d097254ab9a77488268572cb2b, job_bb5366d14ba4457eba89ec5fe663eb22,
  job_3e9739fadd0142d78c31bee89f34d584, job_398c957c0a044039a977854acc7d6cfd}.
- Analyses: outputs/quantitative_summary.json, outputs/electronic_interpretation.json,
  outputs/geometric_descriptors.json, outputs/geometric_descriptors.csv.
- Analysis code: code/build_seeds.py, code/split_seeds.py, code/select_reps.py,
  code/geometric_analysis.py, code/consolidate_results.py, code/electronic_interpretation.py,
  code/orca_inputs/*.inp.
- Decision/method logs: code/research_plan.md, code/conformer_decision_log.md,
  code/sscc_pilot_log.md, code/sscc_results_table.md.

## 5. Limitations

- No frequency calculations were run on the six optimized structures (cost); they are converged
  stationary points by gradient convergence but are not characterized as minima by vibrational
  analysis. The CREST ensembles support family identity.
- Conformer-specific couplings only; no population-averaged J is claimed. Populations are unknown
  without thermal sampling; the reported PBE0-D4 energy differences are supporting quantities only.
- Spin-orbit contributions to 119Sn-13C J are not included (no two-component SSCC in ORCA);
  experimental J includes them. The relativistic contribution has NOT been isolated (no second
  Hamiltonian computed).
- FiniteNuc was off in the X2C SSCC runs (uniform across all six, so internally consistent, but it
  differs from the recommended setting for contact-type properties).
- The 13 equatorial representative came from a GFN2-xTB optimization (CREST discarded this family),
  then re-optimized at PBE0-D4/def2-TZVP like all other structures, so all six coupling geometries
  are at the same DFT level; the GFN2 provenance is noted.
- The antiperiplanar donor analysis uses torsion proxies and total-response decomposition, not an
  explicit orbital decomposition (NBO not installed); orbital-based claims are correspondingly
  qualitative.
- Basis-set limitations of pcJ-type coupling optimization are not addressed; x2c-TZVPall is a
  general-purpose triple-zeta set, not a coupling-optimized one.

## 6. Unresolved questions

- Which specific orbital interaction raises |FC| in the axial form of 13 at constant bond length
  (requires NBO/EDA or localized-orbital analysis).
- Whether the 13 equatorial family has a significant population in any realistic environment
  (would require solvent/explicit-temperature sampling).
- Quantitative size of the spin-orbit contribution and of the scalar-relativistic effect on J
  (requires a second Hamiltonian or two-component response implementation).
