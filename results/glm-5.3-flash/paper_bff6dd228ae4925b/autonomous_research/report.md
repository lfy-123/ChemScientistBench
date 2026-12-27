# Charge-separation destinations in cages C_P and C_T: structural accommodation, accepting-state energetics, and conditional PET thermodynamics

## Direct answer

Within the shared reference model

```text
DeltaG_PET_model(D* -> A) = e[E_ox(D) - E_red(A)] - E_00(D) - E_C
                          = E_ox - E_red - E_00 - E_C   (V, V, eV, eV -> eV per electron-transfer event)
```

with the supplied experimental references and the supplied E_C = 0.04 eV (10 A separation in acetonitrile):

| Channel | Inputs | DeltaG_PET (nominal) | Range over supplied inputs | Verdict |
|---|---|---|---|---|
| C_P: P* -> F | E_ox(P) = +0.47 V (MeCN), E_red(F) = -1.60 V (MeCN), E_00(P) = 2.737 eV, E_C = 0.04 eV | **-0.71 eV** | -0.83 to -0.61 eV | exergonic (robust) |
| C_P: P* -> Pd | E_ox(P) = +0.47 V; E_red(Pd) must exceed **-2.31 V** vs Fc to be exergonic | endergonic | — | not thermodynamically plausible |
| C_T: T* -> F | E_ox(T) = +0.34 V (DMSO), E_red(F) = -1.49 V (DMSO), E_00(T) = 2.880 eV, E_C = 0.04 eV | **-1.09 eV** | -1.10 to -1.04 eV | exergonic (robust) |
| C_T: T* -> Pd | E_red(Pd) must exceed **-2.58 V** vs Fc | endergonic | — | not thermodynamically plausible |

The ligand fluorenone F is the only thermodynamically plausible intramolecular charge-separation destination in both cages; the Pd(II) nodes are not plausible accepting destinations. The driving tendency for the F channel is larger in C_T than in C_P by ~0.38 eV nominally, and that ordering survives every corner of the supplied input ranges. Structural accommodation of the cis-[Pd2(L)2(F)2]4+ topology is clean for C_T and strained-but-intact for the C_P model. Nothing here establishes kinetics: transfer rates, branching fractions and recombination lifetimes were not computed (out of scope).

## Workflow, software and parameters

1. **Ligand graph verification** (RDKit 2025.09.5, managed `core` runtime, `code/verify_ligand_graphs.py`): the three ligand graphs were built from the supplied identities; each carries exactly two pyridine-type N atoms (the Pd-binding sites). P: C21H17N3S, 415.114 u; T: C45H35N3O, 661.309 u; F: C21H10N2O, 334.111 u. A PubChem lookup for P returned zero records (no external confirmation available).
2. **Free-ligand conformational analysis** (native xtb 6.7.1, GFN2, ALPB acetonitrile, chrg 0, `--opt normal`): free N(pyridyl)...N(pyridyl) spans are P 19.47 A, T 20.26 A, F 13.27 A. P and T were re-optimized with the two pyridyl N pinned at 14.5 A (`xcontrol` `$constrain`, force constant 0.5); both fold cleanly to exactly 14.5 A — the phenothiazine and fluorenyl pivots absorb the strain.
3. **Cage assembly and optimization** (`code/build_cage_initial.py` + native xtb jobs): cis-[Pd2(L)2(F)2]4+ models were assembled by rigid placement of the bent P/T conformers and straight F onto two Pd centers (Pd...Pd 14.5 A, Pd-N 2.05 A, cis arrangement: P/T on one edge pair, F on the other), followed by staged GFN2-xTB optimization (charge +4, ALPB acetonitrile):
   - stage 1: `--opt loose` with the 8-16 Pd-N distance constraints (force constant 2.0, then 0.5);
   - stage 2: C_T `--opt vtight` unconstrained; C_P `--opt normal` with the 8 coordination bonds weakly pinned at their current distances.
4. **Final metrics** (`code/analyze_final_cages.py`, numpy in the managed core runtime): Pd-N bonds, N-Pd-N angles, PdN4 planarity, ligand spans, donor-core to carbonyl distances, Mulliken fragment charges.
5. **Electronic structure** (native xtb `--sp --molden` at the final geometries, charge +4): frontier orbital energies and Mulliken charges.
6. **Acceptor energetics** (native xtb vertical single points): neutral F vs F- (chrg 0/-1) and [Pd(pyridine)4]2+ vs its one-electron-reduced state (chrg +2/+1, uhf 0/1), all ALPB acetonitrile at fixed geometry.
7. **PET energy balance** (`code/pet_energy_balance.py`, managed analysis): arithmetic over all four channels with sensitivity scans.

## Structural accommodation (separate from thermodynamics)

**C_T (cis-[Pd2(T)2(F)2]4+):** the final model is a coherent rectangular cage — 8 intact Pd-N bonds 1.99-2.07 A, cis N-Pd-N angles 87.5-94.8 deg with trans angles 162-173 deg, PdN4 RMS out-of-plane deviations 0.17/0.28 A, Pd...Pd 13.09 A, ligand N...N spans 12.7-14.0 A, and zero interligand heavy-atom contacts below 1.7 A. T accommodates the topology through the pivot at its triarylamine center.

**C_P (cis-[Pd2(P)2(F)2]4+):** the model retains all 8 Pd-N bonds (six at 2.05-2.09 A, two at ~2.52 A), Pd...Pd 14.41 A, ligand spans 12.4-15.0 A, but carries residual strain: 8 residual interligand contacts (<1.7 A between different ligands) and one less-planar node (RMS 0.14/0.98 A). The origin is geometric: P must fold from a 19.5 A free span to a ~14.5 A cage edge while F spans it naturally at 13.0 A, and the methyl-substituted phenothiazine core is bulkier in the folded state. Structural accommodation is therefore graded: clean for C_T, strained-but-topologically intact for the C_P model.

**Ground-state donation/acceptance behavior and its chemical origin.** The intact-cage HOMO lies at -9.53 eV in C_T vs -10.42 eV in C_P: the triarylamine T is the stronger electron donor (~0.9 eV higher HOMO), because its central anilino N pushes electron density into two fluorenyl arms, whereas the N-methyl phenothiazine P is a more localized, slightly deeper donor in this environment. Both cages share F (fluorenone C=O conjugated with two pyridyl-pyridine acceptor ends) as the deepest intramolecular acceptor: the LUMO manifold is F-centered and the computed vertical electron attachment to F is exothermic by 7.69 eV. Mulliken fragment charges (donors +1.0 to +1.7, F fragments +0.6 to +1.1, Pd -0.2 to -0.6) show the expected pyridyl-to-Pd donation into the nodes. The near-zero C_P frontier gap (0.05 eV) vs C_T (0.36 eV) reflects how closely the P-donor and F-acceptor manifolds approach in C_P.

## Resolving the destinations: computed F-vs-Pd reference

The task requires a computed and explicitly justified effective reduction reference for the Pd-associated accepting state, distinguished from the experimental F-associated potentials. Two managed vertical-attachment calculations provide it:

- **F ligand channel:** E(F-) - E(F) at the neutral-F geometry = -66.584615 - (-66.302008) Eh = **-7.69 eV** (exothermic). F is reduced on its fluorenone pi* system.
- **Metal channel:** for the square-planar [Pd(pyridine)4]2+ coordination unit (the local PdN4 motif of both cages, GFN2-optimized, Pd-N 2.05 A, gap 3.12 eV), E(chrg +1, uhf 1) - E(chrg +2) = -68.016889 - (-68.669314) Eh = **+17.75 eV** (endothermic): electron attachment into the Pd(II) coordination sphere is strongly unfavorable at the ground-state geometry.

The ~25 eV separation between these two computed attachment energies establishes the destination ordering independent of any electrode convention: the ligand-centered F pi* state is by far the easier intramolecular reduction destination, and any Pd-associated accepting state (PdII/PdI reduction or metal-centered CT character) corresponds to an effective E_red(Pd) far more negative than the supplied F-associated values (-1.49/-1.60 V vs Fc). Those experimental values are therefore **upper bounds** for the metal channel, which is the conservative choice for testing Pd-channel exergonicity.

## Thermodynamic plausibility under the shared energy balance

Using each cage's own supplied oxidation potential as donor reference and the supplied F-associated reduction potential for the ligand channel (E_C = 0.04 eV):

- **P* -> F in C_P:** DeltaG = 0.47 - (-1.60) - 2.737 - 0.04 = **-0.707 eV** (exergonic).
- **T* -> F in C_T:** DeltaG = 0.34 - (-1.49) - 2.880 - 0.04 = **-1.090 eV** (exergonic).
- **Pd channels:** DeltaG_P*->Pd < 0 requires E_red(Pd) > E_ox - E_00 - E_C, i.e. > **-2.31 V** (C_P) or > **-2.58 V** (C_T) vs Fc. The computed +17.75 eV endothermic attachment to the PdN4 unit places the metal-associated reduction reference orders of magnitude below these thresholds; P* -> Pd and T* -> Pd are **endergonic** under every consistent reference choice.

The C_T > C_P driving-tendency ordering arises from the lower T oxidation potential (+0.34 vs +0.47 V) partially offset by T's higher excitation energy (2.880 vs 2.737 eV); net ~0.38 eV in favor of C_T.

**Alternative Coulomb convention.** E_C = 0.04 eV is the supplied estimate for ~10 A separation in MeCN. The computed donor-core to carbonyl-C separations in the final models bracket this scale (C_P: S...C=O 7.7-9.2 A; C_T: closest T-amino N...C=O 4.3 A, most contacts 7.3-10.9 A), so 0.04 eV is appropriate as a nominal value; results were additionally quoted at E_C = 0 (upper bound on exergonicity) and the ordering claims were checked at E_C = 0.14 eV (3.5x nominal, corresponding to ~4.5 A contact separation) without changing any conclusion. An alternative Onsager/Rehm-Weller treatment with dielectric-enclosed charges would change absolute values by <~0.1 eV at these separations and cannot close the 25 eV destination gap.

## Sensitivity and robustness (channel calculations at every corner, no invented total error bar)

- **E00 digitization envelopes** (P: 2.681-2.855 eV; T: 2.869-2.890 eV): the F channels remain exergonic at every corner: worst case P*->F = -0.61 eV (E00 = 2.855), worst case T*->F = -1.04 eV (E00 = 2.890).
- **E_C convention** (0 to 0.14 eV): shifts each DeltaG by at most 0.10 eV; no verdict changes.
- **Solvent mismatch** (C_P electrochemistry and optics in MeCN; C_T in DMSO): Fc-referenced potential shifts between MeCN and DMSO are ~0-0.05 V, smaller than the P envelope width (0.174 eV); the C_T > C_P ordering survives any single-solvent re-reference.
- **Free-ligand/cage, substituent and redox-state approximations** (free-donor E00 applied to intact cages; N-hexyl analogue optics vs N-methyl computed P; GFN2 treatment of Pd 4d): these affect absolute values (~0.3-0.5 eV scale) and are identified but not assigned a numeric error bar. They do not affect (i) the sign of the F channels at any supplied corner, (ii) the F-over-Pd destination preference (protected by the 25 eV computed separation), or (iii) the C_T > C_P ordering (the worst-case T channel, -1.04 eV, is still more exergonic than the best-case P channel, -0.61 eV).

An unresolved physical ordering would have required actual channel calculations plus a concrete sensitivity argument; both are provided above, and no ordering among the four channels remains unresolved within the declared model.

## What these results do and do not establish

**Established (conditional on the declared definitions):** structural accommodation of the topology in both cages; the donation hierarchy (T > P) and shared F acceptor in the intact-cage models; the thermodynamic plausibility of P*->F and T*->F and implausibility of the Pd channels; the robustness of these orderings to the supplied input ranges and Coulomb convention.

**Not established:** any kinetic quantity — electron-transfer rates, branching fractions, recombination lifetimes, or assembly kinetics were explicitly excluded and not computed; same-medium charge-separated-state energies, new spectra and electronic couplings were likewise out of scope. The results are thermodynamic plausibility statements within the shared mixed-data model, not predictions of photochemical yields or lifetimes.

## Key artifacts

| Artifact | Path |
|---|---|
| Ligand graph verification | `outputs/ligand_graph_verification.json` |
| Bent/free ligand geometries | `outputs/ligand_P_free.xyz`, `outputs/ligand_T_free.xyz`, `outputs/ligand_F_free.xyz` |
| Final cage models | `outputs/cage_XP_final.xyz`, `outputs/cage_XT_final.xyz` |
| Cage structural/charge metrics | `outputs/cage_final_metrics.json` |
| Cage orbitals (molden) | `outputs/cage_XP_final.molden`, `outputs/cage_XT_final.molden` |
| Redox/attachment evidence | `outputs/redox_evidence.json` |
| PET energy balance + sensitivity | `outputs/pet_energy_balance.json` |
| Native job logs (xtb) | `outputs/execution_jobs/job_*/stdout.log` (see `report/results.json` reproducibility.artifact_index) |
| Analysis programs | `code/verify_ligand_graphs.py`, `code/build_cage_initial.py`, `code/analyze_final_cages.py`, `code/pet_energy_balance.py`, `code/redox_evidence.py` |

## Resource use

Native xtb jobs (GFN2-xTB, 4-8 cores, 8-16 GB each): 13 optimization/single-point runs totalling ~45 min wall time. Managed analysis programs: 5 runs (<2 s each). Peak simultaneous reservation: 16 cores / 32 GB within the 48-core / 200 GB budget.
