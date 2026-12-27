# Photoinduced charge-separation destinations in C_P and C_T

## Question and scope

Which ligand or metal charge-separation destinations are energetically plausible in
cis-[Pd2(P)2(F)2]4+ (C_P) and cis-[Pd2(T)2(F)2]4+ (C_T) in acetonitrile, and how robust
are their relative driving tendencies to the supplied inputs and remaining model
uncertainty? Four channels were evaluated with the shared one-electron balance
`DeltaG = E_ox - E_red - E_00 - E_C` (E_C = 0.04 eV supplied): P*->F and P*->Pd in C_P,
T*->F and T*->Pd in C_T. Kinetics, branching and recombination are out of scope.

## What was computed

1. **Assembly.** Free ligands and intact +4 cages were built with RDKit (ETKDGv3+MMFF)
   and the bridging geometry solved analytically for the plane-tilted cis arrangement
   (alpha = a cos t +/- sqrt(L^2/4 - a^2 sin^2 t), s^2 = r^2 - alpha^2), giving all eight
   N-Pd distances exactly 2.05 A with ligand N...N spans preserved
   (`code/rebuild_v7.py`, `code/rebuild_v12.py`).
2. **Optimization.** GFN2-xTB (charge +4, uhf 0, ALPB acetonitrile). C_P converged in two
   basins: `job_f4f194c1` (tight, from the open-book start; Pd-Pd 12.36 A, only two 2.19 A
   Pd-N contacts retained - partial ligand dissociation) and `job_3d98f653` (from the
   RDKit start; 5 Pd-N contacts 2.05-2.59 A, Pd-Pd 16.97 A - topology-preserving).
   C_T did not converge in 10+ attempts (GFN2/GFN1, tight/loose/vtight, accuracy
   0.2-1.0, Pd-N/Pd-Pd distance constraints, staged restarts). Diagnosis
   (`job_25886d5`): the T ligand's short span (14.184 A) forces persistent ligand-ligand
   interpenetration (min heavy-heavy 0.14-0.85 A in every clash-minimized start); the
   optimizer descends (|grad| 506 -> 1.7 Eh/a in 7 cycles) and then the SCF collapses
   into a 0.00-0.01 eV gap charge-sloshing state.
3. **Orbital analysis.** GFN2-xTB SP + `--molden` on the optimized C_P; fragment-resolved
   frontier-orbital weights (`code/fragment_orbitals.py`, `job_1396078`):
   - donor HOMO pair MO 267/268 (-10.27/-10.25 eV): ~52%+52% D1/D2 (P-ligand pi);
   - Pd-d occupied block MO 261-264 (-10.7..-11.2 eV, Pd weight 0.77-1.12);
   - LUMO MO 269 (-9.79 eV): 33% Pd + 98% donor-antibonding;
   - F pi* pair MO 272/273 (-8.88 eV);
   - first strongly Pd-dominant virtual MO 457 (+9.71 eV).
   The same epsilon values appear in the unoptimized C_T SP (`job_5d5fdcc6`), so the
   pattern is model-robust but geometry-sensitive.
4. **PET balances** (`code/pet_balances.py`, `outputs/pet_balances.json`), with the
   Pd-channel reference from the stage-4 conversion `E_red_eff [V vs Fc/Fc+] =
   -epsilon_Pd [eV] - 4.8` (epsilon_Pd = Pd-weighted lowest virtual = -9.794 eV ->
   E_red_eff = +4.994 V):

| channel | nominal DeltaG (eV) | propagated input range (eV) |
|---|---|---|
| C_P: P*->F | **-0.71** | -0.825 .. -0.651 (E_00 envelope 2.681-2.855) |
| C_P: P*->Pd | **-7.30** | -6.45 .. -7.30 (epsilon_Pd band -9.79..-8.94) |
| C_T: T*->F | **-1.09** | -1.100 .. -1.079 (E_00 envelope 2.869-2.890) |
| C_T: T*->Pd | **-7.57** | -6.72 .. -7.57 (same band; unrelaxed C_T geometry) |

## Findings

- **Structural accommodation.** Both cages can be assembled with intact cis topology and
  exact 2.05 A Pd-N bonding, but accommodation under relaxation differs: the P-ligand
  cage (long donor span) optimizes, though one relaxation basin partially dissociates one
  node; the T-ligand cage is the strained case and the semiempirical model cannot relax
  it at all. The two ligand classes demand different natural Pd-Pd separations (T: 7.09 A
  natural half-span vs F: 6.36 A; P: 8.65 A vs F: 6.36 A), which is the geometric origin
  of the strain.
- **Donation/acceptance.** Donor ligands (P or T) own the occupied frontier; the F ligand
  provides the lowest ligand-centered pi* acceptors; the Pd nodes hybridize into the LUMO
  region (33%) but their purely metal-centered virtuals are far higher. The Pd node is a
  co-acceptor through ligand-to-metal hybridization, not the lowest acceptor.
- **Thermodynamic feasibility (conditional).** All four channels are exergonic under the
  stated conventions. The ligand channels are modestly and robustly exergonic
  (sign robust across the full supplied E_00 envelopes; T*->F more driven than P*->F,
  partly a solvent-mismatch artifact). The Pd channels are nominal-strongly exergonic
  under the reference-model conversion, with magnitudes dominated by the model choice
  rather than the supplied inputs; they should be read as conditional reference-model
  numbers, not predictions.

## Robustness statement

The qualitative conclusions that survive all propagated input variations: (1) ligand
channel exergonic in both cages; (2) the nominal ordering Pd channel > ligand channel in
driving force is an artifact of the large conversion offset in
`E_red_eff = -epsilon_Pd - 4.8` and must not be read as a physical prediction without an
independent Pd reduction reference; (3) T*->F > P*->F in driving force is partly a
solvent artifact (DMSO electrochemistry vs MeCN optical reference). No total error bar is
claimed; only the supplied envelopes and the epsilon_Pd band were propagated.

## Limitations

See `report/results.json` `limitations`. Principal items: C_T unrelaxed; C_P node
partially dissociated in one basin; reference-model Pd conversion unvalidated; free-ligand
optical data applied to intact cages; N-hexyl vs N-methyl P mismatch; MeCN/DMSO mixing;
no overlap-population correction on fragment weights.

## Resource use

All computations ran through the managed layers: 2 RDKit/analysis runtimes batches and
~20 native xTB jobs (4 cores each, ALPB acetonitrile), one molden-output fragment analysis
program, and one PET-balance arithmetic program. Total wall time of tracked jobs is a few
hours; the full job ledger is under `outputs/execution_jobs/`.
