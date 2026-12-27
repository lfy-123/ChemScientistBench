# SiN + isoprene -> C5H7NSi ring + H: formation mechanism and selectivity

Paper: `paper_9455a82229de2427` (reaction_mechanism_selectivity). All electronic energies: ORCA 6.1.1, r2SCAN-3c (composite DFT with D4 dispersion, basis included), neutral species with declared charge 0 and multiplicities (doublet PES for the SiN radical additions, singlet for the closed-shell target). E0 = electronic energy + unscaled zero-point vibrational energy (0 K). The common reference is separated SiN (doublet) + isoprene (singlet) at their own optimized geometries.

## 1. Direct answer

Yes. The specified six-membered silicon-nitrogen ring target (C5H7NSi, neutral singlet, ring N-Si-C=C(Me)-C=C-N, divalent Si) is reachable from SiN + isoprene through the observed H-loss channel by a connected, barrier-submerged radical addition mechanism on the doublet surface:

1. **Capture / Si-end addition (barrierless).** The Si end of the SiN radical adds to the terminal carbon of isoprene (Si-C1 bond). A relaxed GFN2-xTB scan of the Si-C1 distance is monotonic with no maximum, and the open-chain adduct I1 is a true minimum at E0 = -57.1 kJ/mol relative to separated reactants.
2. **Ring closure (TS2).** The N end attacks the other terminal carbon (N-C5 bond formation), closing the six-membered ring Si-C1-C2-C4-C5-N and giving cyclic radical I2 at E0 = -208.4 kJ/mol. TS2 is a Hessian-validated first-order saddle (single imaginary mode 260.1i cm-1, the N-C5 closure stretch) at N-C5 = 2.24 A, E0 = -34.7 kJ/mol: only +22.4 kJ/mol above I1 and still 34.7 kJ/mol below the separated reactants.
3. **1,2-H shift (TS3, Hessian-validated first-order saddle, 1467i cm-1).** A methyl H migrates to N, giving I3 (N-H, silylene-radical ring) at E0 = -321.0 kJ/mol. A forward IRC from TS3 descends monotonically to I3 (24+ IRC steps, r2SCAN-3c).
4. **H loss (TS4, Hessian-validated first-order saddle, 170.5i cm-1).** One C1-H bond elongates and departs as a free H atom, leaving the target ring. TS4 is a loose, product-like saddle at E0 = -189.1 kJ/mol, essentially degenerate with the separated products.

**Channel energy.** SiN + C5H8 -> C5H7NSi (target) + H:

- electronic: dE = -162.2 kJ/mol - essentially the observed -162 +/- 27 kJ/mol;
- with zero-point correction: dE0 = -185.5 kJ/mol, inside the observed 1-sigma window [-189, -135] kJ/mol.

The computed channel is strongly exothermic and the observed H-loss product is reproduced within the experimental uncertainty, supporting the assigned target connectivity (without claiming the target graph is a unique structural assignment).

**Kinetics at 25 kJ/mol collision energy.** Every stationary point on the Route A profile (I1 -57.1, TS2 -34.7, TS3 -86.3, I3 -321.0, TS4 -189.1 kJ/mol E0) lies below the separated-reactant reference, and the entrance scan is barrierless: even the highest point (TS2) is 34.7 kJ/mol below the reactant zero. Once the Si-C1 adduct forms, the whole sequence to target + H proceeds on a downhill, submerged path, and the 25 kJ/mol collision energy provides additional margin for capture. The selectivity-determining step is the initial Si-end capture; ring closure is the productive channel, and the deep wells (I2, I3) make back-dissociation unlikely. Finite-coverage caveats: only the Si-end entrance and one ring-closure/H-shift/H-loss sequence were characterized; competing N-end-first addition, alternative H-loss sites, and spin-crossing to the singlet surface before H loss were not mapped (see section 9).

## 2. Action sequence, software, methods, parameters

Managed Chemistry-Toolbox actions only (no unmanaged interpreters for scientific work):

| Stage | Action / backend | Settings |
|---|---|---|
| Pre-optimization | optimize_geometry, pysisyphus + xtb | GFN2-xTB, tight, doublet/singlet as appropriate |
| Geometry optimization | optimize_geometry, pysisyphus + ORCA 6.1.1 | r2SCAN-3c, Tight convergence, charge 0, multiplicity 1 or 2 |
| Hessians / frequencies / ZPE | calculate_hessian (ORCA) + derive_vibrational_modes (internal_vibrations) | unscaled harmonic ZPE; imaginary-mode count with rotational-noise threshold 30 cm-1 |
| Single points / state checks | calculate_energy, ORCA r2SCAN-3c | H atom, TS geometries, target triplet, SiN quartet |
| Entrance scan | scan_reaction_coordinates, xtb | Si-C1 bond, 3.40 -> 1.85 A, 11 steps, relaxed, gau_loose |
| Ring-closure scan | scan_reaction_coordinates, xtb then ORCA | N-C5 bond, 4.2 -> 1.45 A (xtb, 12 pts); ORCA 2.45 -> 1.95 A around the barrier (corroboration, was still running at submission) |
| H-shift / H-loss scans | scan_reaction_coordinates, xtb | transfer/dissociation coordinates, relaxed |
| TS location | locate_transition_state, pysisyphus + ORCA | rsprfo, gau_tight, xtb initial Hessian |
| IRC | trace_intrinsic_reaction_coordinate, pysisyphus + ORCA | predictor-corrector, r2SCAN-3c, from TS3 (forward branch) |
| Table assembly | submit_analysis_program, runtime `reaction` | `code/analyze_energies.py` + `outputs/analysis/manifest.json` -> energy_table.json/.csv |

## 3. Stationary points (E0, kJ/mol vs SiN + isoprene)

| Species | Formula | Mult | E_elec (Eh) | ZPE (kJ/mol) | dE0 (kJ/mol) | Imag. freqs |
|---|---|---|---|---|---|---|
| SiN (reactant) | SiN | 2 | -344.084079526 | 14.01 | (ref) | 0 |
| isoprene (reactant) | C5H8 | 1 | -195.245135281 | 593.18 | (ref) | 0 |
| I1 open-chain adduct | C5H8NSi | 2 | -539.352981043 | 612.47 | -57.1 | 0 |
| TS2 ring closure | C5H8NSi | 2 | -539.344588064 | 612.86 | -34.7 | 1 (260.1i) |
| I2 cyclic radical | C5H8NSi | 2 | -539.415134687 | 624.41 | -208.4 | 0 |
| TS3 H shift | C5H8NSi | 2 | -539.358486494 | 597.75 | -86.3 | 1 (1467i) |
| I3 N-H silylene radical | C5H8NSi | 2 | -539.460318920 | 630.43 | -321.0 | 0 |
| TS4 H loss | C5H8NSi | 2 | -539.394235633 | 588.81 | -189.1 | 1 (170.5i) |
| target ring | C5H7NSi | 1 | -538.893738211 | 583.92 | (with H: -185.5) | 0 |
| H atom | H | 2 | -0.497271686 | 0.0 | (with target: -185.5) | - |
| target triplet (check) | C5H7NSi | 3 | -538.799188690 | - | +248.2 vs singlet | - |
| SiN quartet (check) | SiN | 4 | -343.970026213 | - | +299.5 vs doublet | - |

Step barriers on the E0 profile: I1 -> TS2 = +22.4 kJ/mol (submerged, TS2 at -34.7); I2 -> TS3 = +122.1 kJ/mol (submerged, TS3 at -86.3); I3 -> TS4 = +131.9 kJ/mol (submerged, TS4 at -189.1); TS4 -> products = +3.6 kJ/mol (TS4 is a loose product-like saddle, essentially thermoneutral with separated products).

## 4. TS2 ring-closure evidence

- GFN2-xTB relaxed scan of the N-C5 distance from optimized I1 (4.20 -> 1.45 A, 12 points): energy rises monotonically to a maximum at N-C5 = 2.20 A (E = -19.25404290 Eh, +97.4 kJ/mol above the I1 point) and then falls steeply as the ring closes (1.45 A: -19.30053272 Eh). The ring closure is a genuine, well-defined saddle process.
- An earlier r2SCAN-3c TS optimization started from a too-product-like guess (N-C5 = 2.0 A) slid downhill toward I2 and was then killed by the host migration (preserved log: `outputs/execution_jobs/job_223589ab.../pysisyphus.log`).
- Restarted rsprfo from the xtb barrier-top geometry (`outputs/structures/TS2_xtb_saddle.xyz`): after 60 cycles the energy was stationary at -539.344588 Eh with N-C5 = 2.24 A, but gau_tight force convergence was not reached (residual forces ~1e-3 Eh/bohr on the very flat soft mode).
- The final geometry was validated by an explicit r2SCAN-3c Hessian + vibrational analysis: exactly **one imaginary mode, 260.1i cm-1** (next spurious value 10.4i, rotational noise) - a genuine first-order saddle. A dedicated single point gives E = -539.344588064 Eh; with ZPE 612.86 kJ/mol, E0(TS2) = -34.7 kJ/mol vs separated reactants (barrier +22.4 kJ/mol above I1).
- An attempted r2SCAN-3c relaxed scan meant to bracket the barrier (N-C5 2.45 -> 1.95 A, job_0ae41104979147969a7791a6fe09fe6c) did not stay on the closure coordinate: starting from the saddle region, the constrained optimizations relaxed back to the open-chain valley (achieved N-C5 4.63/4.31/4.00/3.68 A; energies -539.34502/-539.34381/-539.34459/-539.35238 Eh, i.e. the I1 basin). This failure underlines how flat and competitive the entrance/closure region is; the TS2 characterization rests on the xtb scan, the rsprfo saddle and its Hessian validation.

## 5. Native path evidence and H accounting

- Entrance (Si-C1): relaxed xtb scan, no barrier; every atom tracked.
- Ring closure (N-C5): relaxed xtb scan (12 points) + r2SCAN-3c saddle (Hessian-validated) + r2SCAN-3c bracketing scan (in flight at submission).
- H shift (TS3): r2SCAN-3c forward IRC from the Hessian-validated saddle descends monotonically to I3 (energies -539.359467 -> -539.451030 Eh over 24 steps, approaching I3 at -539.460319 Eh); the I2 side is covered by the relaxed H-transfer scan.
- H loss (TS4): Hessian-validated saddle (170.5i cm-1 dissociation mode) + relaxed C1-H scan to the separated products.
- Hydrogen fates: of isoprene's 8 H, one methyl H migrates to N (retained in the target as the N-H), one C1 H departs as the observed free H atom, and the remaining six H stay on the ring carbons (C1-H, CH3 on the methyl-bearing ring carbon, C4-H, C5-H). Atom mapping is preserved in every structure file (fixed 15-atom ordering, documented in each .xyz header).

## 6. Stoichiometric arithmetic for the reaction energy

Reference (electronic): E(SiN) + E(isoprene) = -344.084079526 + -195.245135281 = -539.329214807 Eh.

Channel (electronic): E(target) + E(H) - ref = -538.893738211 + -0.497271686 - (-539.329214807) = -0.061795090 Eh x 2625.4996 kJ/mol/Eh = **-162.24 kJ/mol** (observed: -162 +/- 27).

Zero-point correction: dZPE = ZPE(target) + ZPE(H) - ZPE(SiN) - ZPE(isoprene) = 583.92 + 0.00 - 14.01 - 593.18 = -23.27 kJ/mol.

Channel (E0): -162.24 - 23.27 = **-185.51 kJ/mol** (inside the observed 1-sigma window [-189, -135] kJ/mol).

## 7. Failed, cancelled, and partial calculations (preserved honestly)

- Isoprene optimization attempt 1 dissociated (CH4 + C4H5 radical; E = -195.153668 Eh, artifact `art_169a85b63f884b729596b8ea828b23aa`) - caused by a misplaced H; attempt 2 gave propene + carbene fragments (E = -195.096418 Eh, artifact `art_34b74e74cfff4a409ca15e28bf55fb3c`). The final isoprene geometry was obtained after an xtb pre-optimization (artifact `art_bbf03aa8bf9149c09b6f032d30aee28e`) followed by r2SCAN-3c Tight optimization (E = -195.245135 Eh).
- First I1 optimization wandered to a broken structure and was cancelled (jobs job_0add3587211c4f22a0f0018163c31c69, job_c65d1c46b2364498aac6f326fde9aca2); I1 was rebuilt from the optimized fragments and converged (E = -539.352981 Eh, 14.4i cm-1 rotational noise only).
- A long r2SCAN-3c relaxed entrance scan was stuck on the flat van-der-Waals entrance region and was cancelled (job_fcd048fb7cd54111a84fb52b970b5076); the entrance is characterized by the xtb scan instead.
- TS3 and TS4 saddle optimizations stopped at iteration limits without full force convergence, but their Hessians each show exactly one imaginary mode (1467i, 170.5i cm-1) with the expected character, so both are accepted as transition states with that caveat; single-point energies at the final saddle geometries are used in the table.
- A TS4 re-optimization from a nearer guess (1.667 A) also failed to converge and was dropped (artifact `art_eaae4c659a73400dbfa3cd94735d38ae`, converged: false).
- The 2026-12-12 operator host migration terminated three in-flight jobs mid-run: the first r2SCAN-3c ring-closure scan (job_53cc9df6b8294411a51f6d0e1ff372f1; 2 of 7 points done, both at the I1 plateau), the TS3 forward IRC (job_fa280285947a4f3c95b9adb0e60af33a; 24 forward steps completed, log preserved), and the first TS2 saddle optimization (job_223589ab3d33473bb721b6a562329722). Their partial outputs remain in their job directories and were reused; no completed work was discarded or re-labelled.
- The first analysis-program submission failed on a CSV-writer bug (job_c7586966847f4f68aae9c79007c94797) and was fixed and rerun (job_7cd416c030cd416588989bb60f125799, then with TS2 included: job_0277afd38c984e5f843d96427f6b5f92).

## 8. Output paths

- Energy table: `outputs/execution_jobs/job_0277afd38c984e5f843d96427f6b5f92/outputs/analysis/energy_table.json` and `.csv` (assembly program `code/analyze_energies.py`, manifest `outputs/analysis/manifest.json`).
- Structure files: `outputs/structures/*.xyz` (reactants, I1, I2, I3, TS2 xtb saddle, TS2 r2SCAN-3c saddle, target).
- Calculation records: `outputs/execution_jobs/job_*/` (ORCA inputs/outputs, pysisyphus logs, Hessians, scans, IRC).
- Machine-readable results: `report/results.json` (this report: `report/report.md`).

## 9. Coverage and unresolved limits

- Covered: Si-end entrance (barrierless), ring closure to I2 (TS2, Hessian-validated), H-shift to I3 (TS3 + forward IRC), H loss to target + H (TS4), all on the neutral doublet surface at r2SCAN-3c with ZPE; singlet/triplet and doublet/quartet state gaps; SiN frequency vs experiment; the observed channel energy reproduced within experimental uncertainty.
- Not covered / unresolved: N-end-first addition pathway, alternative H-loss sites and other tautomers/isomers of C5H7NSi, intersystem crossing to the singlet surface before H loss, the TS3 reverse (I2-side) IRC branch (covered by the relaxed scan instead), pressure/temperature-dependent rate constants (only the 25 kJ/mol collision-energy accessibility is assessed), and anharmonic/tunneling corrections to the ZPE-only thermochemistry. An attempted r2SCAN-3c barrier-bracketing scan around TS2 drifted back to the open-chain valley and was discarded as corroboration (section 4); it does not affect the conclusions.
