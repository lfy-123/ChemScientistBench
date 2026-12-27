# Triplet-to-S1 electronic accounts in Ph-mP, Na-mP, An-mP and Py-mP

**Question.** How can triplet excitation connect to the lowest singlet excited state S1 in the four supplied molecules at the level of molecular electronic evidence, and how does aromatic substitution affect that account?

## Answer

At the level of molecular electronic evidence, triplet excitation connects to S1 in all four phenanthro[9,10-d]imidazole derivatives through character-matched, near-degenerate triplet states, and aromatic substitution rewires which states play those roles. In Ph-mP and Na-mP, S1 is the core pi-pi* state (hole 82%/76% on the phenanthroimidazole core; electron 40/37/19% core/bridge/phenyl in Ph, 48% on naphthyl in Na), T1 is a core/bridge triplet 0.71-0.79 eV below S1, and core-LE triplets (T4: 3.515 eV in Ph, 3.333 eV in Na) lie within 0.013/0.123 eV of S1 - the classic core-state resonance route. In An-mP and Py-mP the appended acene takes over: T1 becomes an acene-localized triplet (2.011 eV anthracenyl, 2.268 eV pyrenyl) about 0.9-1.1 eV below the core manifold, S1 gains strong core(hole)->acene(electron) character (93% and 77% of the electron on the appended aryl), and triplets sit essentially at S1: in An-mP a core->anthracenyl CT triplet (T3, 3.139 eV, +0.045 eV) mirrors S1's character, in Py-mP a core-LE triplet (T3, 3.179 eV, +0.055 eV) shares S1's core hole, and at CAM-B3LYP acene-localized triplets fall within 0.03-0.13 eV of S1 in both molecules - an acene-supported resonance route plus a deep, decoupled triplet reservoir. Across the series the S1 electron population on the appended aryl rises 19% -> 48% -> 93% -> 77% while the bridge-appended torsion stays orthogonal (87.1-89.3 deg), so the trend is set by the acene frontier levels rather than by planarization. CAM-B3LYP blue-shifts S1 by 0.34-0.60 eV and reassigns An-mP S1 from CT to acene-LE, so all character statements are tracked across both functionals. These are vertical, gas-phase, electronic-structure facts; no rate, SOC or kinetic-dominance claim is made.

**Assessment:** supported (electronic-structure level, within the scope below).

## Methods and parameters

- Isolated molecules, gas phase; every state is vertical at the molecule's own S0 minimum (B3LYP-D3BJ/def2-SVP optimized; 0 imaginary frequencies for Ph/Na/An, Py in this run set).
- Vertical states: ORCA 6.1.1 TDA-TDDFT, 8 singlet + 8 triplet roots, NTOs for states 1-8; B3LYP and CAM-B3LYP with def2-SVP/RIJCOSX/def2-J, TightSCF.
- Spatial evidence: TheoDORE 2.5 hole/electron populations over four fixed fragments (PI_core / N_tolyl_mP / bridge_phenylene / appended_aryl); populations sum to 1 per state. Combined S+T runs were row-validated against dedicated singlet runs (rows 1-8 = S1-S8 amplitudes, rows 9-16 = T1-T8 amplitudes).
- Minima: harmonic frequencies; structures from RDKit ETKDGv3+MMFF94 -> CREST GFN2 -> DFT optimization.
- Decks: `code/orca_decks/`; fragment atom lists: `outputs/execution_jobs/job_241b387c93d543829068b4eca5e95dea/outputs/theodore_inputs/`; aggregator: `code/aggregate_results.py`.

## Vertical states at the S0 minima (B3LYP/def2-SVP, eV)

Fragment columns are percentages of hole/electron density per fragment in the order core / tolyl / bridge / appended aryl (normalized to 100%).

### Ph-mP (appended aryl: phenyl)

| state | E (eV) | f | hole % (core/tolyl/bridge/appended) ; electron % |
|---|---|---|---|
| S1 | 3.528 | 0.989014529 | hole 82/1/13/4; electron 40/4/37/19 |
| S2 | 3.690 | 0.022531847 | hole 84/0/12/3; electron 64/31/4/1 |
| S3 | 3.822 | 0.027948792 | hole 80/0/16/4; electron 7/88/3/1 |
| S4 | 3.892 | 0.059212466 | hole 82/0/14/3; electron 28/57/12/3 |
| T1 | 2.743 | - | hole 68/0/25/6; electron 51/2/36/11 |
| T2 | 3.202 | - | hole 77/0/15/7; electron 76/1/14/8 |
| T3 | 3.316 | - | hole 89/0/9/2; electron 94/3/2/1 |
| T4 | 3.515 | - | hole 82/0/8/9; electron 76/2/12/10 |
CAM-B3LYP: S1 4.037 eV (f=0.998), T1 2.954 eV, dE_ST 1.083 eV.
Triplets within 0.15 eV of S1: T4 (3.515 eV, gap +0.013).
Characters (B3LYP): S1 mixed(PI_core->PI_core); T1 mixed(PI_core->PI_core); T2 LE(PI_core); T3 LE(PI_core).
Minimum check: 0 imaginary frequencies.

### Na-mP (appended aryl: naphthyl)

| state | E (eV) | f | hole % (core/tolyl/bridge/appended) ; electron % |
|---|---|---|---|
| S1 | 3.456 | 0.758807957 | hole 76/1/16/8; electron 22/3/27/48 |
| S2 | 3.686 | 0.008758114 | hole 85/0/12/3; electron 64/33/2/1 |
| S3 | 3.804 | 0.038828722 | hole 78/0/15/6; electron 29/40/5/26 |
| S4 | 3.896 | 0.001537142 | hole 81/0/15/4; electron 12/81/6/1 |
| T1 | 2.749 | - | hole 45/0/20/35; electron 33/1/26/39 |
| T2 | 2.919 | - | hole 37/0/7/56; electron 33/1/10/56 |
| T3 | 3.259 | - | hole 82/0/12/6; electron 77/1/14/9 |
| T4 | 3.333 | - | hole 89/0/8/2; electron 91/4/3/2 |
CAM-B3LYP: S1 4.054 eV (f=0.980), T1 2.906 eV, dE_ST 1.148 eV.
Triplets within 0.15 eV of S1: T4 (3.333 eV, gap +0.123), T5 (3.557 eV, gap -0.101).
Characters (B3LYP): S1 mixed(PI_core->appended_aryl); T1 mixed(PI_core->appended_aryl); T2 mixed(appended_aryl->appended_aryl); T3 LE(PI_core).
Minimum check: 0 imaginary frequencies.

### An-mP (appended aryl: anthracenyl)

| state | E (eV) | f | hole % (core/tolyl/bridge/appended) ; electron % |
|---|---|---|---|
| S1 | 3.094 | 0.178598584 | hole 70/0/18/11; electron 2/0/5/93 |
| S2 | 3.363 | 0.272215869 | hole 14/0/4/82; electron 8/1/12/80 |
| S3 | 3.610 | 0.043863357 | hole 10/0/5/86; electron 34/7/36/24 |
| S4 | 3.688 | 0.032100004 | hole 84/0/10/5; electron 67/29/3/1 |
| T1 | 2.011 | - | hole 0/0/3/97; electron 0/0/2/98 |
| T2 | 2.841 | - | hole 79/0/18/2; electron 60/2/28/10 |
| T3 | 3.139 | - | hole 82/0/15/2; electron 21/0/2/76 |
| T4 | 3.298 | - | hole 84/0/12/4; electron 78/1/12/9 |
CAM-B3LYP: S1 3.700 eV (f=0.544), T1 2.087 eV, dE_ST 1.613 eV.
Triplets within 0.15 eV of S1: T3 (3.139 eV, gap -0.045).
Characters (B3LYP): S1 CT(PI_core->appended_aryl); T1 LE(appended_aryl); T2 LE(PI_core); T3 CT(PI_core->appended_aryl).
Minimum check: 0 imaginary frequencies.

### Py-mP (appended aryl: pyrenyl)

| state | E (eV) | f | hole % (core/tolyl/bridge/appended) ; electron % |
|---|---|---|---|
| S1 | 3.124 | 0.683301782 | hole 69/0/17/13; electron 8/0/15/77 |
| S2 | 3.503 | 0.463275989 | hole 22/0/8/70; electron 22/3/27/48 |
| S3 | 3.666 | 0.006906447 | hole 78/0/11/10; electron 62/28/3/6 |
| S4 | 3.673 | 0.049853074 | hole 11/0/5/83; electron 5/2/5/89 |
| T1 | 2.268 | - | hole 3/0/6/92; electron 2/0/6/92 |
| T2 | 2.770 | - | hole 72/0/20/8; electron 50/2/30/18 |
| T3 | 3.179 | - | hole 81/0/11/7; electron 61/1/6/31 |
| T4 | 3.316 | - | hole 89/0/8/3; electron 91/3/0/6 |
CAM-B3LYP: S1 3.802 eV (f=1.466), T1 2.374 eV, dE_ST 1.428 eV.
Triplets within 0.15 eV of S1: T3 (3.179 eV, gap -0.055).
Characters (B3LYP): S1 CT(PI_core->appended_aryl); T1 LE(appended_aryl); T2 mixed(PI_core->PI_core); T3 LE(PI_core).
Minimum check: 0 imaginary frequencies.

## How aromatic substitution changes the account

| molecule | S1 (eV) | f(S1) | T1 (eV) | dE_ST (eV) | S1 electron on appended aryl | T1 electron on appended aryl |
|---|---|---|---|---|---|---|
| Ph-mP | 3.528 | 0.989 | 2.743 | 0.785 | 19% | 11% |
| Na-mP | 3.456 | 0.759 | 2.749 | 0.707 | 48% | 39% |
| An-mP | 3.094 | 0.179 | 2.011 | 1.083 | 93% | 98% |
| Py-mP | 3.124 | 0.683 | 2.268 | 0.856 | 77% | 92% |

The appended aryl is electronically decoupled in the S0 ground state (bridge-appended torsions 87-89 deg in all four minima, `outputs/execution_jobs/job_9be1a446fbcf422cbe8ac636be56b931/outputs/torsion_report.json`), yet the growing acene progressively accepts the S1 electron and drops its own triplet manifold below the core's: the T1 moves from core (Ph, Na) to acene (An, Py), and the S1-adjacent triplet changes from core-LE to acene-CT. That is the substitution effect on the triplet-to-S1 account.

## Intermediate results and evidence

- Consolidated machine-readable evidence (all energies, f values, NTOs, fragment populations, frequencies, derived summary): `outputs/consolidated_science.json`.
- Raw ORCA outputs and TheoDORE tables: `outputs/execution_jobs/<job_id>/` (job ids in `report/results.json` calculation_records).
- Key validation: dedicated singlet TheoDORE runs reproduce combined-run rows 1-8 exactly (e.g. An-mP CAM: `outputs/execution_jobs/job_3a841a7b538d4829a91ced403d735cdd/ehFrag.txt` vs `outputs/execution_jobs/job_299d12b2a8584a028b9a4858ed65b396/ehFrag.txt`), fixing the .cis ordering used for all character assignments.
- Torsion evidence: `outputs/execution_jobs/job_9be1a446fbcf422cbe8ac636be56b931/outputs/torsion_report.json`.

## Limitations

- All results are vertical excitations at the gas-phase S0 minima; no relaxed excited-state geometries, adiabatic gaps or emission energies were computed (out of scope).
- TDA-TDDFT with def2-SVP: basis-set incompleteness and the TDA are unquantified systematics; only two functionals (B3LYP, CAM-B3LYP) bound the functional sensitivity.
- CT/LE character labels of individual states are functional-dependent (notably An-mP S1); conclusions use character families consistent across both functionals.
- Spatial contributions are TheoDORE fragment populations of the transition density with a fixed 4-fragment scheme; they are normalized representations, not measured observables.
- One conformer pathway per molecule (CREST-selected -> DFT minimum); full conformational ensembles were not propagated.
- The supplied THF 1e-5 M measurements were treated as context only; no solvent model or comparison to experiment was attempted (out of scope).
- Na-mP optimization required ~4 h on a flat naphthyl torsion; the converged minimum is verified, but the torsional surface was not mapped.

## Failures retained in the trace

10 of 53 managed jobs failed and were all superseded: (1) four first-wave TDDFT jobs (Ph s/t, Ph cam s/t v1) failed with ORCA 'UNRECOGNIZED SIMPLE INPUT LINE: TDDFT' - fixed by removing the legacy keyword (ORCA 6.1 uses the %tddft block alone); (2) An-mP and Py-mP frequency jobs v1 were OOM-killed (~165 GB process-group RSS at PAL12/maxcore 3000) - fixed with PAL6/maxcore 6000 (An) and PAL4/maxcore 8000 (Py); (3) two early gen3d runs failed on atom-map/XYZ-format bugs - fixed (element-wise map verification, explicit H atoms, XYZ comment line); (4) two early TheoDORE Ph-mP singlet analyses failed on dens_ana.in syntax (unquoted values, unknown 'rundir' key) - fixed by quoting strings and dropping rundir. No required input was missing; no failed job contributes results.
