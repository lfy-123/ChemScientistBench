# Charge-separation destinations in C_P and C_T

Both specified intact cages accommodate the **cis-Pd₂D₂F₂ topology** in verified local optimized structures. Their donor cores supply the highest occupied orbitals, the common fluorenone core supplies the lowest ligand-accepting orbitals, and higher empty orbitals provide a distinct **Pd/pyridyl coordination-shell destination**.

Under the stated mixed-data reference model, **P*→F, T*→F and T*→Pd-associated are downhill**. **P*→Pd-associated is marginal:** its refined nominal value is −0.022 eV, but its supplied optical sensitivity envelope crosses zero. T has the stronger driving tendency toward either matched destination in every tested electronic model. This is a conditional model ordering, not an unconditional prediction of actual solution free energies or photochemical branching.

| Channel | Refined model ΔG, eV/event | Supplied optical sensitivity only, eV/event | Interpretation |
|---|---:|---:|---|
| P*→F in C_P | −0.707 | [−0.825, −0.651] | Downhill throughout this input range |
| P*→Pd-associated in C_P | −0.0217 | [−0.1397, +0.0343] | Near thermoneutral; sign unresolved |
| T*→F in C_T | −1.090 | [−1.100, −1.079] | Downhill throughout this input range |
| T*→Pd-associated in C_T | −0.4857 | [−0.4957, −0.4747] | Downhill within the declared metal-reference model |

“Refined” uses PBE0-D4/def2-TZVP cage orbital offsets for the effective Pd references. F-channel values use the supplied electrochemical references directly. The intervals are **not confidence intervals or total error bounds**. Numerical evidence is in [E1–E3] below.

## Physical references and energy definition

The independently obtained experimental/digitized inputs were supplied in `data/system.json`; no new CV data or spectra were generated here.

| Reference | C_P / P | C_T / T |
|---|---|---|
| Cage oxidation, V versus Fc/Fc+ | +0.47, acetonitrile | +0.34, DMSO |
| F-associated cage reduction, V versus Fc/Fc+ | −1.60, acetonitrile | −1.49, DMSO |
| Free-donor absorption/emission crossing E₀₀ | 2.737 eV, 453.0 nm, acetonitrile | 2.880 eV, 430.5 nm, DMSO |
| Digitization/normalization sensitivity | 2.681–2.855 eV | 2.869–2.890 eV |
| Molecular transfer limitation | Optical/CV P is N-hexyl; computed P is N-methyl | Supplied T identity retained |

Experimental temperatures and CV uncertainty ranges were not provided. The optical intersections are peak-normalized free-donor estimates, not measured cage charge-separated-state energies. Applying them to an intact cage is an approximation. All computed cages are in implicit **acetonitrile**, so the T reference additionally transfers DMSO data. A common Fc/Fc+ electrode reference does not remove these solvent and molecular differences.

For each one-electron event, the formal intramolecular bookkeeping is

\[
[\mathrm{Pd}_2D_2F_2]^{4+*}\longrightarrow
[\mathrm{Pd}_2(D^{\bullet+})D(F^{\bullet-})F]^{4+}
\]

for the F destination, or a donor hole plus an extra electron in a Pd-associated accepting state for the metal destination. Total cage charge remains +4. The latter is **not** evidence for a pure, relaxed Pd(I) product.

All four calculations use

\[
\Delta G_{\rm PET,model}=E_{\rm ox}(D)-E_{\rm red}(A)-E_{00}(D)-E_C
\quad\text{in eV/event},\qquad E_C=+0.04\;\mathrm{eV}.
\]

Potentials enter numerically in V versus Fc/Fc+. The positive Coulomb stabilization is **subtracted**. Its value is the supplied common approximation for approximately 10 Å separation in acetonitrile, not a newly predicted quantity. We retain it for every channel; geometric centroid distances are not substituted into that convention.

The distinct computed metal reference is

\[
E_{\rm red,Pd}^{\rm eff}=E_{\rm red,F}^{\rm supplied}
-[\epsilon_{\rm Pd-associated}-\epsilon_{\rm F-associated}].
\]

This approximates the **difference of electron-addition free energies** by a frozen-orbital splitting in the same parent cage, then anchors that difference to the corresponding F-associated experimental reduction. A higher accepting orbital therefore gives a more negative effective reduction potential. This differential construction avoids treating an absolute Kohn–Sham eigenvalue as a measured electrode potential. It nevertheless neglects **destination-dependent electronic/structural relaxation, solvent response and redox-state effects**. The F anchor is experimental; the Pd reference is computed and model dependent, not an additional measured CV wave.

## Calculation sequence and validation

1. **Construction/screening:** translate the supplied identities into explicit RDKit graphs, including P's methyl and ethynyl groups, T's four bridgehead methyl groups and methoxy group, and F's carbonyl. Formulas are P C₂₇H₁₇N₃S, T C₄₇H₃₉N₃O and F C₂₃H₁₄N₂O. ETKDGv3/UFF generated starting conformers; both cages contain two formal Pd(II) nodes, four neutral bridging ligands, total charge +4 and singlet multiplicity. Atom/ligand maps were retained.
2. **Structural refinement:** native xTB 6.7.1, GFN2-xTB/ALPB(acetonitrile), tight optimization, first with Pd–N construction restraints and then without restraints. ALPB reports 298.15 K; electronic smearing is 300 K. Final unrestrained optimizations converged in 19 and 44 iterations for P and T. These are local optimized candidates; no vibrational Hessian or global cage-conformer search was used to claim a true/global minimum.
3. **Electronic refinement and method checks:** six native ORCA 6.1.1 single points—both cages with PBE0-D4/def2-SVP, B3LYP-D4/def2-SVP and PBE0-D4/def2-TZVP—using RIJCOSX/def2/J, TightSCF, DEFGRID2 and CPCM(acetonitrile). Pd uses the 28-electron def2-ECP. Logs confirm +4 singlets and 812/1080 explicitly treated electrons for C_P/C_T. TZVP basis sizes are 3998/5490 functions. All six SCFs converged and terminated normally. These are electronic calculations without thermal free-energy corrections.
4. **Validation/final analysis:** managed programs checked atom identities, original ligand bonds, all eight Pd–N links, cis angles, spatial accommodation and orbital populations. They then evaluated the four referenced balances, optical endpoints, functional/basis contrasts and reversal thresholds. No scientific code was executed through an unmanaged interpreter.

An initial T construction **failed scientific validation despite successful xTB termination**: terminal pyridyl C–N bonds broke and short N–N contacts appeared. Its continuation was cancelled and both outputs excluded. A subsequent clashing preparation was also rejected. Distance-constrained T conformers, clash-screened placement on the validated Pd/F framework, and interligand UFF relaxation produced the accepted starting structure. A first orbital-analysis script also failed because the energy table prints only ten virtual orbitals; the corrected parser reads additional energies from the full MO-population headers. These failed attempts remain in [V1].

## Structural accommodation, separately from energetics

| Final unrestrained structure | C_P | C_T |
|---|---:|---:|
| Atoms, including H | 178 | 262 |
| Pd···Pd, Å | 12.046 | 12.142 |
| Eight Pd–N distances, Å | 2.001–2.035 | 2.005–2.039 |
| Donor–Pd–donor cis angles, degrees | 86.68, 86.69 | 84.62, 84.47 |
| F–Pd–F cis angles, degrees | 89.83, 89.85 | 90.92, 90.85 |
| Nominally trans N–Pd–N angles, degrees | 175.95–176.42 | 173.49–177.31 |

Every ligand still bridges both Pd nodes; no original ligand bond exceeded the integrity-check cutoff in either final cage. The nodes remain approximately square planar, with modest distortions. These observations support **geometric accommodation of the imposed topology**, not assembly selectivity, equilibrium stability or an assembly pathway.

P accommodates the cage through its butterfly-like phenothiazine fold and orientational freedom along the ethynyl-linked pyridyl arms: the two benzene-plane fold angles are 46.63° and 39.63°. T instead has a propeller-like triarylamine arrangement; pairwise angles between its N-attached aromatic planes span 58.21–72.13°. Its terminal pyridyl/core plane angles span 31.96–44.26°. The common F scaffold also rotates its directly attached pyridyl rings (approximately 55.50–64.80° across both cages).

The donor-core-to-Pd centroid distances are approximately 9.61–9.66 Å for P and 10.80–11.12 Å for T; donor/F core-centroid distances span 6.88–12.74 and 9.03–14.61 Å, respectively. These are descriptors of particular asymmetric local structures, not charge-centroid separations, couplings or predicted rates. Full metrics and coordinates are retained in [S1–S3].

![Relaxed intact cage models](images/cages.png)

## Ground-state donation and accepting destinations

The refined PBE0/TZVP results resolve the spatial assignments directly:

| Cage/orbital | Zero-based MO | Energy, eV | Relevant summed Löwdin population |
|---|---:|---:|---|
| C_P HOMO | 405 | −5.8268 | P ligands 99.4%; P cores 95.8% |
| C_T HOMO | 539 | −5.2459 | T ligands 99.0%; T cores 96.3% |
| C_P lowest F acceptor | 406 | −3.0211 | F ligands 99.1%; F cores 88.3% |
| C_T lowest F acceptor | 540 | −3.0122 | F ligands 98.6%; F cores 88.0% |
| C_P lowest Pd-associated acceptor | 410 | −2.3358 | Pd 24.2%; pyridyl heavy atoms 65.7% |
| C_T lowest Pd-associated acceptor | 542 | −2.4079 | Pd 26.2%; pyridyl heavy atoms 66.0% |

Populations are printed to 0.1 percentage point with a row threshold, so sums need not equal exactly 100%. The assignment procedure selected the lowest unoccupied orbital with >60% combined F population and the lowest with >20% combined Pd population, then checked its core/pyridyl composition. The latter are recognizable **Pd/pyridyl hybrids**, not accidentally relabeled F-core orbitals. For example, C_P MO 409 at the larger basis has only 3.5% Pd; its near energy does not make it the metal destination. The two clearly Pd-associated states are MOs 410 and 411.

T's higher HOMO is consistent across all three matched models and agrees qualitatively with its lower supplied oxidation potential. Chemically, the extended triarylamine/fluorenyl framework and methoxy-substituted aryl group support donor electron density and hole delocalization. P remains a donor through its N/S-containing phenothiazine framework, but its folded scaffold and different conjugated arms give a different donation energy. These are electronic-structure interpretations, not a decomposition of substituent effects into independently measured contributions.

F's carbonyl-containing conjugated core consistently supplies the low-lying ligand acceptor. Its calculated accepting energies differ little between cages in the same medium, whereas the supplied reduction potentials differ by 0.11 V under different solvent conditions; that experimental difference cannot be assigned solely to ligand replacement. The empty Pd/pyridyl shell lies higher than F and provides a less favorable electron-addition destination within this model.

## Four-channel arithmetic and robustness

The refined offsets are **0.6853 eV for C_P** and **0.6043 eV for C_T**, giving effective Pd reduction references of **−2.2853 V** and **−2.0943 V versus Fc/Fc+**, respectively. Therefore:

```text
P*→F:   0.47 − (−1.60)   − 2.737 − 0.04 = −0.7070 eV
P*→Pd:  0.47 − (−2.2853) − 2.737 − 0.04 = −0.0217 eV
T*→F:   0.34 − (−1.49)   − 2.880 − 0.04 = −1.0900 eV
T*→Pd:  0.34 − (−2.0943) − 2.880 − 0.04 = −0.4857 eV
```

| Electronic model for Pd offset | P*→Pd, eV | T*→Pd, eV | T-minus-P metal driving difference, eV |
|---|---:|---:|---:|
| PBE0/def2-SVP | −0.0879 | −0.5589 | −0.4710 |
| B3LYP/def2-SVP | −0.1524 | −0.6217 | −0.4693 |
| PBE0/def2-TZVP | −0.0217 | −0.4857 | −0.4640 |

F-channel energies do not change in this table because their supplied physical references are held fixed. The metal-channel shifts are explicit tested model changes, not statistical samples of an error distribution.

**P metal feasibility is not robust.** Its refined thermoneutral donor crossing is 2.7153 eV, inside the supplied 2.681–2.855 eV envelope. Even at nominal E₀₀, the second Pd-associated state gives +0.0161 eV, compared with −0.0217 eV for the lowest member. Thus the metal manifold sits around thermoneutrality. In T the second member remains downhill at −0.4510 eV, with optical range [−0.4610, −0.4400] eV.

**Relative tendencies are robust to the tests actually performed.** T-minus-P is −0.383 eV for the F destination, with optical range [−0.449, −0.254] eV; it is −0.464 eV for the refined Pd destination, with range [−0.530, −0.335] eV. The supplied lower oxidation reference, higher donor crossing and more positive reduction reference all contribute to the nominal T advantage. Within each cage the F destination is more downhill than the selected metal destination by the computed offset, 0.6853 or 0.6043 eV.

**Remaining physical uncertainty is not quantified by those ranges.** Let δ be the additive correction to a model ΔG arising from unresolved solvent, free-donor/cage, substituent and redox-state approximations. A differential correction δ_T−δ_P of +0.383 eV (F) or +0.464 eV (Pd) would tie the nominal cross-cage ordering. At the least-separated optical endpoints, +0.254 or +0.335 eV suffices to reach a tie. A destination-specific correction favoring the metal over F by more than 0.6853/0.6043 eV would reverse the within-cage preference. These are **algebraic reversal thresholds, not invented uncertainty estimates**. No supplied data bounds these unknown corrections, so an unconditional real-solution ordering is not established. In particular, the near-zero P metal balance is vulnerable to corrections much smaller than the other margins.

![Four-channel model energies and optical sensitivity](images/channel_energies.png)

No transfer rate, branching fraction, recombination lifetime or assembly kinetic conclusion follows. A lower energy destination need not dominate experimentally; coupling, excited-state identity and relaxation pathways were not calculated.

## Evidence paths and reproducibility

All paths below are workspace-relative. `report/results.json` contains the complete artifact index, quantities, hypotheses and evidence links. Native files remain at their original managed-job locations.

| ID | Evidence artifact |
|---|---|
| S1 | `outputs/execution_jobs/job_e8380b3e61f844ec8fb486b87e5c42b5/xtbopt.xyz` and its `stdout.log` (C_P) |
| S2 | `outputs/execution_jobs/job_ed20198dffcf41e2bbe7229799fc22c1/xtbopt.xyz` and its `stdout.log` (C_T) |
| S3 | `outputs/execution_jobs/job_d95d2219e43444fda5f290db458287db/outputs/spatial.json` |
| E1 | `outputs/execution_jobs/job_aee78dd4d11c4cf1b77f6012db961095/outputs/physical_references.json` |
| E2 | `outputs/execution_jobs/job_b9b2e139b2e24a9ba9ff59195547861d/outputs/energy_sensitivity.json` (all orbital summaries and balances) |
| E3 | `outputs/execution_jobs/job_b9b2e139b2e24a9ba9ff59195547861d/outputs/channel_energies.csv` |
| V1 | `outputs/execution_jobs/job_5c1adb04aff24ecc91dbb4c644acf050/outputs/geometry.json` (rejected T model); other rejected/parser artifacts indexed in results.json |
| R1 | `outputs/execution_jobs/job_5b9f2456e5ee4db7a690adc480c296d4/outputs/resources.json` |

For every electronic job below, the directory `outputs/execution_jobs/<job_id>/` retains `input.inp`, `structure.xyz`, `stdout.log`, `input.gbw`, `request.json` and `collection.json`.

| Cage/method | Native job ID | Cores | Actual wall time, seconds |
|---|---|---:|---:|
| C_P PBE0/SVP | `job_654f03d876f54b74bafe80837bfeb10c` | 24 | 1344.47 |
| C_P B3LYP/SVP | `job_9fb65549970440db895da31a247ebe41` | 12 | 1160.41 |
| C_T PBE0/SVP | `job_65a87e803c524e13973a4d29a1f582ee` | 12 | 3170.83 |
| C_T B3LYP/SVP | `job_dce2135270ae4e77af7705828e7493a8` | 12 | 2510.35 |
| C_P PBE0/TZVP | `job_1ff24d5f3ad34228ad02604c86649e34` | 24 | 3723.79 |
| C_T PBE0/TZVP | `job_9e2f8649cc5a45c99b68a1cccd87c73e` | 24 | 5474.25 |

The native jobs, including rejected/cancelled geometry attempts, consumed a recorded **85.48 CPU-hours**, with **5.25 cumulative job wall-hours** (overlapping jobs mean this is not elapsed research time). Native xTB jobs used 12 cores and 16,000 MiB requests; DFT jobs used 12/24 cores and 48,000/96,000 MiB requests. Maximum concurrent reservation was 48 cores and 192,000 MiB, within the 48-core/204,800-MiB envelope; no GPUs were used. Construction and analysis ran in managed `core` runtime jobs and are excluded from that native CPU sum. Full scripts under `code/`, staged inputs, submission keys and result receipts preserve the calculation lineage.
