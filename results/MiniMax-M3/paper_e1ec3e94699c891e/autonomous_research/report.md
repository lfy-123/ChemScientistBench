# Molecular account of the luminescence and light-induced ROS-related behaviour of YBL-OH, YBL and YOL

## 1. Question, species and conditions

**Question.** What molecular account connects the luminescence and the light-induced ROS-related behaviour of the three supplied dyes? Which molecular differences matter to each comparison, and which proposed distinctions are not supported?

**Species.** The three compounds are bromide salts of singly charged organic cations, studied here as the free cations (counter-ions excluded):

| Dye | Name in `data/inputs/system.json` | Cation formula | Acceptor | N-alkyl tail |
|---|---|---|---|---|
| YBL | (E)-1-nonyl-4-[2-(5-[4-(diphenylamino)phenyl]thiophen-2-yl)ethenyl]quinolin-1-ium | C42H43N2S+ | quinolinium (10 heavy atoms) | nonyl |
| YBL-OH | (E)-1-(8-hydroxyoctyl)-4-[2-(5-[4-(diphenylamino)phenyl]thiophen-2-yl)ethenyl]quinolin-1-ium | C41H41N2OS+ | quinolinium (10 heavy atoms) | 8-hydroxyoctyl |
| YOL | (E)-1-nonyl-4-[2-(5-[4-(diphenylamino)phenyl]thiophen-2-yl)ethenyl]pyridin-1-ium | C38H41N2S+ | **pyridinium** (6 heavy atoms) | nonyl |

All three share the same chromophore: a triarylamine (diphenylamino) donor at thiophene C5, a thiophene–vinylene bridge, and the cationic N-alkyl aromatic ring at the other end of the vinylene.

**Supplied conditions, used as the tests against which computed states are compared — not as evidence.**
*Emission*: long-wavelength fluorescence that increases as the ethanol fraction in DMSO/ethanol rises from 0 to 99 % v/v.
*Photoactivity*: light-dependent increase in a total-ROS indicator (DCFH) under 470 nm illumination at 50 mW cm⁻²; dye 5 µM, DCFH 10 µM, PBS.

**Computed conditions.** Media modelled: water, DMSO, ethanol (the DMSO/ethanol pair brackets the supplied emission observation), plus gas phase for the triplet energetics. Continuum solvation only (ORCA CPCM, xTB ALPB) — no explicit solvent, no counter-ion, no molecular oxygen, no indicator chemistry. Every quantum-chemical calculation declares its charge and spin: monomers are the singly charged cation (charge +1, multiplicity 1; T1 optimisations multiplicity 3), two-dye models are the dication (charge +2, multiplicity 1). **No temperature-dependent term, thermal correction, entropy or free-energy correction was applied anywhere**: every energy below is a 0 K electronic energy in a continuum solvent, and every "propensity" statement is an energetic comparison, never a rate.

**How to read this report.** Every quantitative statement is tagged with the electronic-structure model that produced it, and statements that hold under *every* model tested are separated from statements that hold only under some of them. §6 and §7 do that separation explicitly, because two load-bearing conclusions of the first pass of this study turned out to be model-dependent. That correction is itself a result and is reported as such.

---

## 2. Action sequence actually executed

**288 managed jobs** were submitted through the Chemistry MCP toolbox; no unmanaged interpreter was used for any scientific quantity. The dependency-ordered plan was:

1. **Identity** — RDKit parse/verify of the three input SMILES and the donor/bridge/acceptor/tail fragment partition (`analysis-identity-verify-v3`).
2. **Geometries** — RDKit 3-D structures, then GFN2-xTB/ALPB relaxation of monomers and of two-dye arrangements in each medium (`xtb-mono-opt-*`, `xtb-dimer-opt-*`).
3. **Monomer electronic structure** — ORCA FMOPop/UPOP TD-DFT single points in gas phase and three media (`orca-fmo-upop-*`, `orca-tddft-*`).
4. **Triplet energetics** — ORCA S0 and T1 geometry optimisations in gas and water (`orca-optS0-*`, `orca-optT1-*`), parsed by `analysis-triplet-energetics-v2`.
5. **Aggregate models and controls** — stack and end-to-end start geometries, 40 Å dissociated controls, ORCA TD-DFT on every aggregate/control pair (`orca-fmo-*-dimer-*`), plus `analysis-medium-aggregate-electronic-structure-v2`.
6. **Aggregation energetics** — xTB/ALPB interaction energies and geometric descriptors (`analysis-solvent-state-correspondence-v1`).
7. **Spectral accounts** — `analysis-physical-state-account-v2` (27 states), `analysis-excitation-state-account-v1` (water motifs), `analysis-absorption-at-470nm-v1` (the illumination window).
8. **Spatial electronic evidence** — `analysis-fragment-fmo-v4`, `analysis-upop-charge-transfer-v2`.
9. **Model-dependence audit** — the two load-bearing conclusions of steps 5–7 were re-tested with three further electronic-structure models, and the medium picture was re-tested with a second model:
   * `analysis-functional-robustness-four-v1` — the same nine water states recomputed with CAM-B3LYP, wB97X-D3BJ and M06-2X in addition to B3LYP;
   * `analysis-upop-charge-transfer-multi-v1` — the excited-state charge partition recomputed with CAM-B3LYP and M06-2X;
   * `analysis-window-oscillator-strength-v1` — a window-based (420–520 / 440–500 / 460–480 nm) spectral metric instead of a knife-edge test at exactly 470 nm;
   * `analysis-interaction-decomposition-models-v1` — the electronic-versus-continuum decomposition under three models;
   * `analysis-dispersion-consistency-v1` — whether the sign of the "electronic part" follows the functional or the presence of an explicit D3 term;
   * `analysis-medium-model-consistency-v1` — the DMSO/ethanol picture recomputed with CAM-B3LYP;
   * `analysis-model-invariance-v1` — a fixed list of qualitative statements evaluated per model, with a model-invariance verdict;
   * `analysis-emission-quenching-correspondence-v1` and `analysis-quenching-strict-summary-v1` — the H-type *quenching* correspondence (weakest and reddest lowest state), not only the band splitting;
   * `analysis-interaction-ordering-robustness-v1` — whether the *ordering* of the dyes by total interaction energy survives;
   * `analysis-job-accounting-v3` — the resource audit in §11.
10. **Widening the model set to every medium** — the first pass had computed the DMSO and ethanol aggregates under two models only (B3LYP and CAM-B3LYP), so every medium statement rested on a narrower model set than the water statements. The medium audit was therefore repeated with the two remaining models, and the water audit was recomputed under the same decomposition so that the two media could be compared like for like:
   * `orca-fmo-wb97x-medium-*`, `orca-fmo-m06x-medium-*` — 24 native ORCA jobs (wb97X-D3BJ and M06-2X, DMSO and ethanol, three dyes, coupled stack and 40 Å dissociated control), plus 24 fresh singlet-only UPOP medium states for all four models;
   * `analysis-medium-four-model-audit-v1` (`code/analysis/medium_four_model_audit.py`) — the 72 medium logs under the four-model decomposition;
   * `analysis-water-four-model-audit-v1` (`code/analysis/water_four_model_audit.py`) — the 36 water logs under the same decomposition;
   * `analysis-upop-charge-transfer-all-media-v1` (`code/analysis/upop_charge_transfer_all_media.py`) — the S1 Mulliken charge partition in all three media under all four models, on decks rebuilt without the `FMOPop`+`UPOP TRUE` combination that had aborted the population analysis in the earlier medium logs;
   * `analysis-cross-medium-four-model-audit-v2` (`code/analysis/cross_medium_four_model_audit.py`) — the consolidated 4 models × 3 media × 3 dyes = 36-case grid on which every cross-medium statement of this report is now made.
11. **Registry re-audit** — `analysis-build-job-status-part0/1/2-v1` and `analysis-job-accounting-final-v1`, which rebuild the job-status bundle from all 288 status records and regenerate the resource figures of §11.

**Backends and methods.** ORCA 6.1.1 (native software, 3–7 MPI ranks). Four electronic-structure models were used, all with def2-SVP, TightSCF/SlowConv, TD-DFT/TDA with 5 roots in the singlet and triplet manifolds (etol = rtol = 1e-5) and `! FMOPop`:

| model | ORCA keyword | screened exact exchange (as printed by ORCA) | μ | explicit dispersion block |
|---|---|---|---|---|
| reference | `B3LYP def2-SVP D3BJ` | — | — | yes (D3BJ) |
| range-separated | `CAM-B3LYP def2-SVP` | 0.460 | 0.33 | no |
| range-separated | `wB97X-D3BJ def2-SVP` | 0.833 | 0.30 | yes (D3BJ) |
| hybrid meta-GGA | `LibXC(M062X) def2-SVP` (M06-2X) | — (54 % HFX) | — | no |

M06-2X is not a valid simple-input keyword in ORCA 6.1.1; it is reached through the LibXC interface, and the log records `Using LibXC functional ID 450 : Minnesota M06-2X hybrid exchange functional`.

Solvation: ORCA CPCM in water (ε 80.1510, n 1.3328, Rsolv 1.3000), DMSO (47.3810, 1.4170) and ethanol (25.4510, 1.3611) — the *same* parameters in an aggregate and in its dissociated control. xTB 6.7.1: GFN2-xTB, ALPB (ε 80.200 water, 46.680 DMSO, 25.300 ethanol), `--chrg 1|2 --uhf 0`, `--opt`. RDKit 2025.9.5 in the `core` analysis runtime for identity work; Python 3 (`core`, numpy 2.4.6) for all post-processing, executed as managed analysis jobs.

**Definitions used throughout, kept deliberately distinct.**
* *Vertical* T1 gap = the printed TD-DFT T1 energy at the xTB geometry.
* *Adiabatic* T1 gap = E(T1 relaxed) − E(S0 relaxed), 1 Hartree = 27.211386245988 eV.
* O₂(¹Δg) = 0.98 eV (spectroscopic reference; energetic test only).
* *Band splitting* = energy of the brightest singlet band − energy of the lowest singlet band.
* *Quenching factor* = f(lowest band of the dissociated control) / f(lowest band of the cofacial stack).
* *Effective oscillator strength at 470 nm* = Σᵢ fᵢ · G(2.638 eV − Eᵢ; σ), normalised Gaussian, FWHM 0.10/0.20/0.30 eV.
* *Window oscillator strength* = Σ fᵢ over the computed transitions whose wavelength lies inside the named window (420–520, 440–500, 460–480 nm).
* *xTB interaction* = E(total, aggregate) − 2 E(total, monomer), solvation included.
* *ORCA interaction* = E(aggregate) − E(dissociated control) at the same level; its *electronic* part is that difference minus the difference of the two CPCM solvation energies.

---

## 3. Established result 1 — one chromophore, two real molecular differences

RDKit reproduces all three formulas exactly and gives one consistent fragment partition: donor 19 heavy atoms (diphenylamino + phenylene), bridge 7 (thiophene + vinylene), tail 9 (N-alkyl chain), and acceptor 10 for YBL/YBL-OH (quinolinium) or 6 for YOL (pyridinium).

ORCA FMOPop (B3LYP/def2-SVP/D3BJ) then shows that all three are the *same kind* of molecule in every medium:

| Dye | medium | HOMO on donor | LUMO on acceptor | HOMO–LUMO (eV) | S1 (eV) | S1 λ (nm) | f(S1) | T1 (eV) | dipole (D) | CPCM solvation (eV) |
|---|---|---|---|---|---|---|---|---|---|---|
| YBL | water | 0.6908 | 0.4824 | 1.9952 | 1.899 | 652.9 | 1.681 | 1.255 | 12.276 | −1.842 |
| YBL | dmso | 0.6925 | 0.4827 | 1.9895 | 1.873 | 661.8 | 1.702 | 1.252 | 12.186 | −1.822 |
| YBL | ethanol | 0.6961 | 0.4832 | 1.9779 | 1.878 | 660.2 | 1.685 | 1.244 | 11.999 | −1.780 |
| YBL-OH | water | 0.6868 | 0.5079 | 1.9751 | 1.881 | 659.0 | 1.720 | 1.242 | 13.797 | −2.041 |
| YBL-OH | dmso | 0.6887 | 0.5082 | 1.9687 | 1.856 | 668.1 | 1.742 | 1.238 | 13.700 | −2.018 |
| YBL-OH | ethanol | 0.6926 | 0.5087 | 1.9555 | 1.859 | 667.1 | 1.724 | 1.230 | 13.496 | −1.970 |
| YOL | water | 0.7079 | 0.4024 | 2.1696 | 2.055 | 603.4 | 1.631 | 1.386 | 19.668 | −1.987 |
| YOL | dmso | 0.7099 | 0.4031 | 2.1625 | 2.029 | 611.2 | 1.652 | 1.382 | 19.565 | −1.964 |
| YOL | ethanol | 0.7139 | 0.4046 | 2.1477 | 2.030 | 610.8 | 1.632 | 1.373 | 19.350 | −1.917 |

Gas phase (for reference): YBL gap 1.6085 eV / S1 698.2 nm / μ 5.344 D; YBL-OH 1.5429 / 715.9 nm / 6.131 D; YOL 1.6681 / 672.1 nm / 11.122 D.

### The charge-transfer partition: pattern invariant, magnitude model-dependent

The UPOP excited-state density (ORCA `UPOP TRUE`, IROOT 1, singlet CIS/TDA density, unrelaxed population analysis) partitions the excitation charge spatially. Because the lowest singlet of all three dyes is a *pure* local charge transfer, this partition is exactly the quantity a change of functional is expected to move, so it was computed for **all three media under all four models** (36 monomer states).

*Sign convention, stated once because it decides the direction of every statement below:* the stored quantity is `gross_population_change_e = q(S0) − q(S1)` on the Mulliken fragment charge. A fragment that **loses** electron density on excitation has its charge *rise*, so its stored value is **negative**; a fragment that **gains** electron density has a **positive** value. The donor therefore carries a negative value and the acceptor a positive one.

| Dye | medium | donor loss (e), 4 models | acceptor gain (e) | bridge (e) | max abs tail (e) |
|---|---|---|---|---|---|
| YBL | water | 0.163–0.637 | 0.208–0.414 | −0.046 to +0.216 | 0.0044 |
| YBL-OH | water | 0.162–0.648 | 0.231–0.439 | −0.076 to +0.194 | 0.0054 |
| YOL | water | 0.172–0.650 | 0.170–0.343 | −0.002 to +0.296 | 0.0052 |
| YBL | dmso | 0.163–0.629 | 0.209–0.409 | −0.048 to +0.213 | 0.0043 |
| YBL-OH | dmso | 0.161–0.639 | 0.232–0.434 | −0.077 to +0.191 | 0.0053 |
| YOL | dmso | 0.171–0.642 | 0.171–0.340 | −0.004 to +0.291 | 0.0051 |
| YBL | ethanol | 0.167–0.638 | 0.209–0.414 | −0.045 to +0.217 | 0.0044 |
| YBL-OH | ethanol | 0.165–0.649 | 0.233–0.439 | −0.074 to +0.196 | 0.0053 |
| YOL | ethanol | 0.175–0.652 | 0.172–0.345 | −0.001 to +0.297 | 0.0052 |

(Each range spans the four models B3LYP, CAM-B3LYP, wB97X-D3BJ and M06-2X for that dye in that medium; the sign convention above applies, so "donor loss" is the magnitude of a negative stored value. Full per-model numbers: `outputs/execution_jobs/job_4a12bde14d07454d92d96b0ee275d17d/outputs/upop_charge_transfer_all_media_table.csv`.)

**What is model-independent** is the *pattern*, and it now holds in **all nine medium × dye combinations across all four models** (36 of 36): the donor loses electron density (0.161–0.652 e), the acceptor gains it (0.170–0.439 e), the bridge carries a share (which may be slightly negative under the range-separated hybrids), and the alkyl tail is uninvolved (|Δq| ≤ 0.0054 e in every case). **What is model-dependent** is the *magnitude*: the global hybrid B3LYP puts roughly four times as much charge on the donor as wB97X-D3BJ does (0.63–0.65 e against 0.16–0.18 e), because the range-separated hybrids move more of the exchange into the long range. The qualitative account — one local charge-transfer excitation along one spatial axis, with the tail uninvolved — survives every model and every medium; the specific numbers do not.

**The earlier medium logs were superseded, and the reason is recorded.** The first set of medium UPOP decks combined `! FMOPop` with `%tddft ... UPOP TRUE`; ORCA then wrote no usable singlet density file (`cannot read density matrix input.cispur.singlet.iroot0`) and the population analysis aborted, so those logs contain energies but no charge partition. The 36 medium states reported above were recomputed from singlet-only decks (no `FMOPop`) and supersede them. A second defect was found and fixed in the analysis program rather than in the quantum chemistry: the donor test had been written as "the donor's stored value is positive", which is the wrong sign for a donor that loses electron density, and it had therefore reported `donor_loses_electrons_in_every_model: false`. With the sign convention stated above the correct verdict is **true** in all nine medium × dye combinations.

**Which molecular differences matter.**
* **The acceptor ring size (YOL vs YBL/YBL-OH)** matters: the smaller pyridinium acceptor accepts less of the transferred charge in every model and every medium (0.170–0.345 e vs 0.208–0.439 e over the 36 states), has a lower LUMO fraction (0.402 vs 0.508), and gives a shorter, more polar CT band (603 nm vs 653–659 nm under B3LYP; μ 19.7 D vs 12.3–13.8 D).
* **The tail (YBL-OH vs YBL)** does *not* enter the electronic structure: it changes TPSA (27.35 vs 7.12 Å²) and H-bond counts (1 donor/3 acceptors vs 0/2) but leaves the charge-transfer partition, the H-type spectral signature and the triplet energetics essentially unchanged.
* The HOMO–LUMO gap alone does **not** order the dyes for the 470 nm comparison (see §6).

---

## 4. Established result 2 — the aggregation-sensitive emission is a physical-state (H-type) effect

Every dye relaxes to a cofacial stack in every medium. Geometry of the relaxed aggregates (GFN2-xTB/ALPB):

| dye \| medium | unit centroid (Å) | acceptor-ring plane sep. (Å) | tilt (°) | min inter-unit heavy contact (Å) | Kabsch RMSD (Å) |
|---|---|---|---|---|---|
| YBL \| water | 4.240 | 3.267 | 3.86 | 3.235 | 0.042 |
| YBL \| dmso | 4.720 | 3.239 | 3.68 | 3.219 | 0.544 |
| YBL \| ethanol | 5.395 | 4.668 | 4.19 | 3.561 | 0.018 |
| YBL-OH \| water | 4.662 | 3.588 | 9.37 | 3.233 | 0.446 |
| YBL-OH \| dmso | 4.919 | 3.746 | 12.33 | 3.239 | 0.399 |
| YBL-OH \| ethanol | 5.194 | 3.759 | 14.07 | 3.253 | 0.385 |
| YOL \| water | 3.723 | 3.131 | 5.71 | 3.185 | 0.015 |
| YOL \| dmso | 4.036 | 3.073 | 5.37 | 3.230 | 0.068 |
| YOL \| ethanol | 3.692 | 3.104 | 3.78 | 3.197 | 0.027 |

All optimisations converged (final gradient norms 0.000203–0.000750 Eh). The cofacial geometry survives the change of medium, including the DMSO/ethanol mixture that the supplied observation spans.

### The H-type signature is model-independent — now on a 4 × 3 × 3 grid

For two cofacial units the two local CT excitations mix into one weak red-shifted and one strong blue-shifted band. With the medium audit brought up to the same four models as the water audit, this statement can now be tested on **36 cases** (four models × three media × three dyes) instead of on the 12 water cases alone. Per model and medium, the band splitting of the three coupled stacks against the three 40 Å dissociated controls (eV):

| model | medium | stack splitting | control splitting |
|---|---|---|---|
| B3LYP | water | 0.399766 – 0.472330 | 0.002077 – 0.023263 |
| B3LYP | dmso | 0.345446 – 0.526362 | 0.001522 – 0.036916 |
| B3LYP | ethanol | 0.293101 – 0.455348 | 0.002157 – 0.011219 |
| CAM-B3LYP | water | 0.284150 – 0.388478 | 0.002494 – 0.017681 |
| CAM-B3LYP | dmso | 0.226836 – 0.380092 | 0.000000 – 0.020412 |
| CAM-B3LYP | ethanol | 0.179433 – 0.337343 | 0.001825 – 0.028932 |
| wB97X-D3BJ | water | 0.253161 – 0.349165 | 0.002079 – 0.028826 |
| wB97X-D3BJ | dmso | 0.231207 – 0.334483 | 0.002213 – 0.082435 |
| wB97X-D3BJ | ethanol | 0.165641 – 0.314630 | 0.001629 – 0.038928 |
| M06-2X | water | 0.280414 – 0.382166 | 0.002455 – 0.016432 |
| M06-2X | dmso | 0.268968 – 0.395464 | 0.000000 – 0.018472 |
| M06-2X | ethanol | 0.180507 – 0.350058 | 0.001907 – 0.027871 |

The splitting is present in the coupled stack and absent in the control in **all 36 model × medium × dye cases** (36 of 36), with a stack splitting of 0.165641–0.526362 eV against 0.000000–0.082435 eV for the controls. The B3LYP-only numbers quoted in the first pass of this study (0.293–0.526 eV for the stacks) are within the range above. The verdict is issued by `analysis-cross-medium-four-model-audit-v2` on the common grid (`statement_verdicts.H_type_splitting_present_in_stack_and_absent_in_control`: 36 holding of 36 tested).

**The mixing is visible in the TD-DFT configurations.** For YOL in water (B3LYP) the aggregate singlet states are

```
STATE 1 (1.769 eV):  297a -> 298a : 0.960235 (c = -0.97991594)
STATE 2 (1.863 eV):  296a -> 298a : 0.738177 (c =  0.85917229)
                     297a -> 299a : 0.246620 (c = -0.49660861)
```

i.e. a genuine admixture of the two units' local excitations, whereas the dissociated control keeps them separate:

```
STATE 1 (2.086 eV):  296a -> 299a : 0.149283 / 297a -> 298a : 0.829343
STATE 2 (2.088 eV):  296a -> 299a : 0.829308 / 297a -> 298a : 0.149220
STATE 3 (2.196 eV):  296a -> 298a : 0.999995
STATE 4 (2.198 eV):  297a -> 299a : 0.999996
```

### The quenching correspondence is model-independent

The physical-state correspondence for the supplied emission observation is stronger than the splitting alone: it says that on stacking the dye's *lowest* excited state becomes **weak** and moves **to the red**, so that the free monomer's own bright CT band takes over as the emitter. Tested on the same 36-case grid (`analysis-cross-medium-four-model-audit-v2`):

| statement | cases holding | verdict |
|---|---|---|
| stack's lowest band is weaker than the control's lowest band | **36 / 36** | model-invariant |
| stack's lowest band is weaker than the monomer's lowest band | **36 / 36** | model-invariant |
| stack's lowest band is red-shifted vs the control's | **36 / 36** | model-invariant |
| stack's total oscillator strength below two monomers' | **36 / 36** | model-invariant |
| stack's lowest band ≥ 10× weaker than the control's | 23 / 36 | **not** model-invariant |
| stack's lowest band ≥ 10× weaker than the monomer's | 33 / 36 | **not** model-invariant |

Numerically, over the whole grid: the quenching factor against the dissociated control runs **1.343 – 1772.31** and against the free monomer **6.844 – 12490.31**; the red shift of the stack's lowest band relative to the control runs **18 – 227 nm**. Per medium (12 cases each, four models × three dyes):

| medium | quench vs control | quench vs monomer | red shift (nm) |
|---|---|---|---|
| water | 5.525 – 203.86 | 24.02 – 353.4 | 27 – 205 |
| dmso | 5.142 – 162.24 | 6.84 – 211.1 | 26 – 227 |
| ethanol | 1.343 – 1772.31 | 20.18 – 12490.31 | 18 – 204 |

The *direction* of the quenching therefore holds in every model and every medium: on every one of the 36 grids the stack's lowest band is weaker than the control's and than the monomer's, and is red-shifted against the control. The *tenfold* threshold is a different matter and is explicitly **not** model-invariant: it fails for 13 of the 36 cases against the control (worst: wB97X-D3BJ, ethanol, YOL, factor 1.34) and for 3 of the 36 against the monomer (CAM-B3LYP and M06-2X in DMSO, and wB97X-D3BJ in DMSO, all for YBL, factors 6.84–7.90). The quenching *factor* itself is the model-dependent quantity; the quenching *correspondence* is not.

Two further signatures of the same physical state:
* The aggregate S1 is red-shifted (YOL water 700.7 nm) against the monomer (603.4 nm), and the aggregate dipole roughly doubles (43.52 D vs 19.67 D) because the two unit dipoles add.
* The frontier orbitals are *shared* between the units but keep their identity within each unit: unit-0 HOMO fraction 0.399–0.514, unit-0 LUMO fraction 0.497–0.802, and within unit 0 the HOMO stays donor-centred (u0|donor 0.286–0.377) and the LUMO acceptor-centred (u0|acceptor 0.222–0.390). The aggregate is therefore **two coupled local CT chromophores, not one delocalised chromophore**.

**The end-to-end control** confirms the geometry is what matters, not merely the presence of a second dye: its ORCA interaction energy is −0.149 to −0.428 eV (an order of magnitude below the cofacial −1.663 to −2.141 eV) and its S1 shift against its own dissociated control is −0.005 to −0.063 eV, i.e. at control level, against −0.317 to −0.435 eV for the cofacial stacks.

---

## 5. Established result 3 — singlet-oxygen sensitisation is energetically unavailable

All twelve S0/T1 geometry optimisations converged (multiplicity 1 and 3, charge +1).

| dye | medium | vertical T1 (eV) | adiabatic T1−S0 (eV) | adiabatic − 0.98 eV | vertical − 0.98 eV |
|---|---|---|---|---|---|
| YBL | gas | 0.952 | 1.081539 | **+0.101539** | −0.028 |
| YBL | water | 1.255 | 1.247848 | **+0.267848** | +0.275 |
| YBL-OH | gas | 0.898 | 1.017955 | **+0.037955** | −0.082 |
| YBL-OH | water | 1.242 | 1.210371 | **+0.230371** | +0.262 |
| YOL | gas | 1.002 | 1.139074 | **+0.159074** | +0.022 |
| YOL | water | 1.386 | 1.378874 | **+0.398874** | +0.406 |

The adiabatic gap — the quantity that governs triplet–triplet energy transfer in solution — is **above** the ¹Δg threshold in every modelled state of every dye, in every medium, including the gas phase. The two negative margins (YBL −0.028 eV, YBL-OH −0.082 eV) occur only for the *gas-phase vertical* gaps, and in both cases the triplet surface relaxes *upward* relative to the vertical value (relaxation gain −0.130 and −0.120 eV), so even there the process is not favoured.

**This result was re-tested with three further models and it is the most robust result of the study.** Across the **108 states** of the full four-model, three-medium grid (three monomers, three cofacial stacks and three dissociated controls, for each of four models and three media) the T1 margin over ¹Δg ranges **+0.096 to +0.988 eV and is positive in every single case** — 108 of 108. Per medium:

| medium | states | T1 margin over ¹Δg (eV) | smallest | largest |
|---|---|---|---|---|
| water | 36 | +0.155 – +0.944 | YBL-OH stack, B3LYP | YOL control, wB97X-D3BJ |
| dmso | 36 | +0.096 – +0.901 | YBL-OH stack, B3LYP | YOL control, wB97X-D3BJ |
| ethanol | 36 | +0.128 – +0.942 | YBL-OH stack, B3LYP | YOL control, wB97X-D3BJ |

Over all 108 states the extreme margins are +0.096 eV (YBL-OH stack, B3LYP, DMSO) and +0.988 eV (YOL control, wB97X-D3BJ, water). The earlier two-model medium statement (+0.096 to +0.785 eV over 36 medium states) was a subset of this and is superseded by it; the added wB97X-D3BJ and M06-2X medium states raise the upper end to +0.942 eV (YOL control, wB97X-D3BJ, ethanol).

**Consequence.** Any account in which the three dyes share a light-induced ROS response *because they all sensitise singlet oxygen* is excluded by the computed energetics of every modelled state, under every electronic-structure model tested. This is an energetic propensity only; it is not a rate and not a yield, and the identity of the species that actually raises the DCFH signal is not established here.

A second, model-invariant consequence of the same calculation: **aggregation narrows the S1–T1 gap**. On the full 36-case grid the gap change on going from the dissociated control to the coupled stack is negative in **every** model, medium and dye — **−0.094 eV to −0.265 eV** (smallest: wB97X-D3BJ, ethanol, YBL, −0.094 eV; largest: B3LYP, DMSO, YBL-OH, −0.265 eV) — i.e. stacking brings the singlet and the triplet closer together in every case tested, by the same amount relative to the free monomer.

---

## 6. Model-dependent result — at 470 nm, *which* physical state absorbs is not fixed by the model

The photoactivity observation is made at 470 nm (2.638 eV). The first pass of this study asked which physical state absorbs that light, using a Gaussian-broadened spectral density evaluated at the photon energy, and answered: **YBL and YBL-OH as monomers, YOL as a stack**. That answer does **not** survive a change of electronic-structure model, and the reason is instructive: all three dyes are pure charge-transfer chromophores, and the four models place their CT band between about 2.2 and 2.8 eV, i.e. within a range that straddles the 2.638 eV photon energy. A shift of that size decides whether the monomer or the stack falls inside the window.

The four-model comparison (`analysis-functional-robustness-four`, `analysis-window-oscillator-strength`, `analysis-model-invariance`) gives, for the monomer / stack / dissociated control of each dye, the summed electric-dipole oscillator strength of the transitions whose wavelength lies in 440–500 nm. In water:

| model | dye | monomer Σf | stack Σf | control Σf | state carrying the window |
|---|---|---|---|---|---|
| B3LYP | YBL | 0.999 | 0.000 | 0.000 | monomer |
| B3LYP | YBL-OH | 1.045 | 0.000 | 0.000 | monomer |
| B3LYP | YOL | 0.000 | 0.066 | 0.000 | **stack** |
| CAM-B3LYP | YBL | 0.000 | 3.771 | 3.842 | control |
| CAM-B3LYP | YBL-OH | 0.000 | 1.393 | 3.969 | control |
| CAM-B3LYP | YOL | 2.090 | 3.593 | 3.858 | control |
| wB97X-D3BJ | YBL | 2.015 | 0.032 | 1.449 | monomer |
| wB97X-D3BJ | YBL-OH | 2.116 | 3.726 | 4.065 | control |
| wB97X-D3BJ | YOL | 2.040 | 0.000 | 0.000 | monomer |
| M06-2X | YBL | 0.000 | 3.657 | 3.767 | control |
| M06-2X | YBL-OH | 0.000 | 1.925 | 0.000 | stack |
| M06-2X | YOL | 2.094 | 3.116 | 3.795 | control |

With the medium audit widened to the same four models, the carrier can be stated for **all nine medium × dye combinations** (`analysis-cross-medium-four-model-audit-v2`, `window_440_500nm_carrier`):

| medium | dye | B3LYP | CAM-B3LYP | wB97X-D3BJ | M06-2X | same carrier in every model? |
|---|---|---|---|---|---|---|
| water | YBL | monomer | control | monomer | control | no |
| water | YBL-OH | monomer | control | control | stack | no |
| water | YOL | stack | control | monomer | control | no |
| dmso | YBL | monomer | stack | control | stack | no |
| dmso | YBL-OH | monomer | stack | control | stack | no |
| dmso | YOL | stack | control | monomer | control | no |
| ethanol | YBL | monomer | stack | stack | stack | no |
| ethanol | YBL-OH | monomer | control | control | stack | no |
| ethanol | YOL | stack | control | monomer | control | no |

The carrier of the 440–500 nm window is therefore **different in different models for every dye in every medium — 0 of the 9 medium × dye combinations give the same carrier in all four models** (in water: YBL monomer/control/monomer/control; YBL-OH monomer/control/control/stack; YOL stack/control/monomer/control). Two illustrations of how far the individual bands move:

* Under wB97X-D3BJ the YOL cofacial stack has **no** band at or below 2.638 eV at all — its lowest computed transition is at 435.9 nm (f 0.085) and the bright one at 400.3 nm (f 3.839).
* Under CAM-B3LYP the YBL stack acquires a bright band at 473.9 nm (f 3.705) and the YBL-OH stack one at 473.8 nm (f 1.267) — bands that do not exist at all under B3LYP.

**What this does and does not mean.** It means that *the identity of the absorbing state at 470 nm is a property of the electronic-structure model*, not a settled result about the dyes. It does **not** mean that the dyes are indistinguishable, and it does **not** touch the H-type and quenching results of §4, which are unchanged by the model.

The comparison must therefore be made in a way that does not hinge on where a band falls relative to a knife-edge. The window metric does that, and it shows that under three of the four models the *dissociated control* carries as much or more 440–500 nm oscillator strength than the coupled stack (CAM-B3LYP YBL: control 3.842 vs stack 3.771; wB97X YBL-OH: 4.065 vs 3.726; M06-2X YBL: 3.767 vs 3.657). The B3LYP ordering — "the stack is dark, the monomer absorbs" — is thus a property of that model, not a model-independent statement about the dyes.

**What is still established about the 470 nm comparison, independent of the model:**
* The *ordering of the dyes by their CT wavelength* is model-invariant in the form that the model-invariance audit tested. For the free monomer, YOL's band is at the shortest wavelength in all four models (B3LYP 603.4 nm; CAM 486.4 nm; wB97X 446.4 nm; M06-2X 493.6 nm), and in the stack the bright band is at YOL shortest and YBL-OH longest in all four models (B3LYP 571.6 / 631.0 / 655.3 nm for YOL / YBL / YBL-OH; CAM 440.2 / 473.9 / 506.6 nm; wB97X 400.3 / 429.5 / 449.6 nm; M06-2X 450.3 / 488.5 / 524.2 nm). The finer comparison of YBL against YBL-OH at the *monomer* level is **not** invariant (the two swap order under CAM-B3LYP, wB97X-D3BJ and M06-2X), and only the stack-level ordering is reported as established.
* Every modelled state has its lowest triplet above ¹Δg (§5), so *whichever* state absorbs the 470 nm light, it is a state from which triplet–triplet energy transfer to O₂ is unavailable. This is the one part of the 470 nm comparison that survives every model.
* Under B3LYP the YOL stack's 470 nm band does require the coupling (all dissociated controls are dark at 470 nm there, f_eff ≤ 0.000688). Under the other models the YOL stack's window band is not unique to the coupled geometry.
* The *medium* does not rescue the assignment: the window carrier still differs between models in DMSO and in ethanol, and the YOL row is the same in all three media (stack under B3LYP, control under CAM-B3LYP, monomer under wB97X-D3BJ, control under M06-2X) — so the YOL 470 nm behaviour is at least *self-consistent across media*, while YBL and YBL-OH change carrier from medium to medium as well as from model to model.

---

## 7. Model-conditional result — the electronic-versus-continuum decomposition of the aggregate interaction

The first pass of this study attributed the difference between the dyes in the 470 nm comparison to the *electronic* part of the cofacial aggregate interaction: YBL and YBL-OH were said to carry real electronic coupling (−0.45 to −0.59 eV in water/DMSO) while YOL's stack was said to be held together almost entirely by the continuum (−0.043 to −0.068 eV). That decomposition is model-dependent, and the reason is now clear.

**The decomposition.** For a fixed functional, with the aggregate and its 40 Å control at the same level and the same CPCM parameters:

```
interaction_ev = E_total(aggregate) − E_total(dissociated control)
continuum_ev   = E_gsolv(aggregate) − E_gsolv(dissociated control)     [from the ORCA CPCM block]
electronic_ev  = interaction_ev − continuum_ev
```

Under B3LYP/D3BJ (water): interaction −2.1415 / −2.1019 / −1.6628 eV, continuum −1.6108 / −1.5107 / −1.6200 eV, **electronic −0.5306 / −0.5912 / −0.0428 eV** for YBL / YBL-OH / YOL. Under CAM-B3LYP the electronic part is **+1.5466 / +1.4485 / +1.6376 eV**; under M06-2X it is **+0.1833 / +0.0224 / +0.5423 eV**. The sign flips for all three dyes. The same decomposition has now been computed for **all three media under all four models** (`analysis-cross-medium-four-model-audit-v2`), which gives the complete 9 × 4 table of the "electronic part" (eV):

| medium | dye | B3LYP | CAM-B3LYP | wB97X-D3BJ | M06-2X |
|---|---|---|---|---|---|
| water | YBL | −0.531 | +1.547 | −0.155 | +0.183 |
| water | YBL-OH | −0.591 | +1.448 | −0.222 | +0.022 |
| water | YOL | −0.043 | +1.638 | +0.282 | +0.542 |
| dmso | YBL | −0.451 | +1.543 | −0.106 | +0.231 |
| dmso | YBL-OH | −0.505 | +1.359 | −0.113 | +0.108 |
| dmso | YOL | −0.052 | +1.491 | +0.287 | +0.521 |
| ethanol | YBL | +0.385 | +1.302 | +0.730 | +1.055 |
| ethanol | YBL-OH | −0.358 | +1.327 | −0.001 | +0.250 |
| ethanol | YOL | −0.068 | +1.538 | +0.269 | +0.525 |

The pattern of the first pass is reproduced in every medium: the two models that carry an explicit DFT-D3 dispersion block (B3LYP and wB97X-D3BJ) agree in sign for YBL and YBL-OH in all three media, while the two models without one (CAM-B3LYP and M06-2X) agree in sign for **all three dyes in all three media** (9 of 9). The sign therefore follows the dispersion treatment, not the dye and not the medium.

**Why it flips** (`analysis-dispersion-consistency`). The flip is *not* primarily a functional effect. B3LYP/def2-SVP/**D3BJ** carries an explicit DFT-D3 dispersion term inside its total energy; CAM-B3LYP/def2-SVP and M06-2X/def2-SVP carry none. Subtracting the continuum removes electrostatic screening but leaves that dispersion energy in place, so "interaction − continuum" is not a like-for-like electronic term across the models. The decisive test is wB97X-D3BJ, which is range-separated *and* carries D3BJ:

| model | dispersion block? | electronic part YBL / YBL-OH / YOL (eV) | sign |
|---|---|---|---|
| B3LYP/D3BJ | yes | −0.531 / −0.591 / −0.043 | negative, negative, negative |
| wB97X-D3BJ | yes | −0.155 / −0.222 / **+0.282** | negative, negative, positive |
| CAM-B3LYP | no | +1.547 / +1.448 / +1.638 | positive, positive, positive |
| M06-2X | no | +0.183 / +0.022 / +0.542 | positive, positive, positive |

The two D3BJ models agree in sign for YBL and YBL-OH, and the two models without an explicit dispersion block agree in sign for all three dyes. The explicit dispersion difference is large enough to account for the flip by itself: for YBL it is −2.364 eV, and removing it from B3LYP's electronic part gives +1.834 eV, i.e. the same sign as CAM-B3LYP and M06-2X (likewise +1.770 eV for YBL-OH and +1.837 eV for YOL).

**The same test on the full grid.** With the decomposition available for all nine medium × dye combinations, the question "does removing the explicit dispersion term alone flip the sign?" has a definite answer in **8 of the 9 cases**: the dispersion-corrected B3LYP electronic part is positive in every case (water +1.834 / +1.770 / +1.837 eV; dmso +1.777 / +1.588 / +1.617 eV; ethanol +1.199 / +1.545 / +1.693 eV). The single exception is ethanol/YBL, where the B3LYP electronic part is *already* positive (+0.385 eV) and the explicit dispersion difference in that medium is small (−0.814 eV against −1.6 to −2.4 eV elsewhere), so there is no sign to flip. In every case in which a flip occurs, the dispersion term alone accounts for it.

**Therefore:** the statement "YOL's stack is held together almost entirely by the continuum while the two quinolinium dyes carry real electronic coupling" is a **model-conditional artefact of the B3LYP/D3BJ bookkeeping**, and it is withdrawn as an established distinction. The same flip occurs in the media: in DMSO the B3LYP electronic parts are −0.451 / −0.505 / −0.052 eV against CAM-B3LYP's +1.543 / +1.359 / +1.491 eV; in ethanol B3LYP gives +0.385 / −0.358 / −0.068 eV against CAM-B3LYP's +1.302 / +1.327 / +1.538 eV. The withdrawal is therefore not restricted to water: it holds in all three media.

**What survives, because it involves no bookkeeping choice.** The *total* interaction energy E(aggregate) − E(dissociated control) is a plain electronic-structure quantity, and its *ordering* of the dyes is model-invariant in water:

| pair | medium | B3LYP | CAM-B3LYP | wB97X-D3BJ | M06-2X | invariant? |
|---|---|---|---|---|---|---|
| YBL vs YOL | water | YBL more attractive | YBL | YBL | YBL | **yes** |
| YBL-OH vs YOL | water | YBL-OH | YBL-OH | YBL-OH | YBL-OH | **yes** |
| YBL vs YBL-OH | water | YBL | YBL | YBL | YBL-OH | no (M06-2X reverses) |
| YBL vs YBL-OH | dmso | YBL-OH | YBL-OH | YBL-OH | YBL-OH | **yes** |
| YBL vs YOL | dmso | YBL | **YOL** | YBL | YBL | no (CAM reverses) |
| YBL-OH vs YOL | dmso | YBL-OH | YBL-OH | YBL-OH | YBL-OH | **yes** |
| YBL vs YBL-OH | ethanol | YBL-OH | YBL-OH | YBL-OH | YBL-OH | **yes** |
| YBL vs YOL | ethanol | **YOL** | YBL | **YOL** | **YOL** | no (B3LYP, wB97X, M06-2X reverse) |
| YBL-OH vs YOL | ethanol | YBL-OH | YBL-OH | YBL-OH | YBL-OH | **yes** |

YOL's cofacial stack is the least attractive of the three in all four models in water, but **not** in every medium and model: it holds in **8 of the 12** model × medium combinations — all four water models, B3LYP-DMSO, wB97X-DMSO, M06-2X-DMSO and CAM-ethanol — and fails for B3LYP-ethanol, wB97X-ethanol, M06-2X-ethanol and CAM-DMSO. The one ordering that is invariant **everywhere** is **YBL-OH vs YOL**: the hydroxyoctyl dye's stack is more attractive than the pyridinium dye's stack in all four models and in all three media. The YBL-vs-YOL ordering — the one that isolates the acceptor-ring difference — is invariant in water only; it reverses in DMSO under CAM-B3LYP and in ethanol under three of the four models.

**Effect of the medium on the stack.** With the total interaction energy, the ORCA numbers say the stack is less stabilised in DMSO/ethanol than in water for **YBL in three of the four models** (B3LYP, wB97X-D3BJ, M06-2X; not under CAM-B3LYP). For **YBL-OH** the DMSO-vs-ethanol ordering agrees in all four models (DMSO more attractive in all four), but its DMSO-vs-water ordering does not (CAM-B3LYP has DMSO more attractive than water). For **YOL** the DMSO-vs-ethanol ordering splits the models: B3LYP and wB97X-D3BJ make ethanol the more attractive medium, CAM-B3LYP and M06-2X make DMSO the more attractive one. The size of the medium effect on the ORCA interaction energy is therefore itself model-dependent, and only the YBL-OH DMSO-vs-ethanol comparison is model-invariant.

The xTB/ALPB numbers use a **different definition** (E(aggregate) − 2 E(monomer), solvation included) and must not be compared with the ORCA values directly; they answer a different question — how strongly the aggregation is stabilised in each medium:

| medium | xTB interaction (eV) | (kcal mol⁻¹) |
|---|---|---|
| water | −0.960 to −1.118 | −22.15 to −25.79 |
| DMSO | −0.291 to −0.315 | −6.71 to −7.25 |
| ethanol | −0.319 to −0.514 | −7.36 to −11.86 |

Aggregation is roughly **two to three times less stabilised in DMSO/ethanol than in water**, yet the cofacial geometry is retained (§4). That is the physical-state correspondence for the supplied observation: as the ethanol fraction rises, the solvent quality for aggregation falls, more dye is free as a monomer, and the bright monomeric CT emission that is quenched in the stack becomes the dominant emitter. Because the ORCA numbers make the medium effect model-dependent, the xTB numbers are the more consistent measure of it and are reported as such.

---

## 8. The molecular account

1. The three dyes are **one chromophore type**: triarylamine donor – thiophene–vinylene – cationic aromatic acceptor, with a donor-centred HOMO, an acceptor-centred LUMO, and one local charge-transfer singlet that carries electron density from donor to acceptor. Their common long-wavelength emission is this same excitation. The real differences are the **acceptor ring** (quinolinium vs pyridinium) and the **tail** (nonyl vs hydroxyoctyl), and only the first of these touches the electronic structure.
2. The **aggregation-sensitive emission is a physical-state effect**: a cofacial H-type stack mixes the two local CT excitations, producing one weak red-shifted band plus one strong blue-shifted band. On the full 4 × 3 × 3 grid (36 cases) the stack's lowest state is weaker than the same dye's dissociated control and than its free monomer, and redder than the control, in **36 of 36 cases** (quenching factors 1.3–1772 against the control and 6.8–12490 against the monomer; red shifts 18–227 nm), so the aggregated dye is dimmer and red-shifted while the free dye is bright at its own CT band. The *tenfold* threshold is not model-invariant (23 of 36 against the control), so the correspondence, not the factor, is the result. This is shown by the coupled-vs-dissociated band splitting, by the explicit configuration mixing, by the shared-but-locally-preserved frontier orbitals, and by the end-to-end control, which is at control level.
3. **No modelled state of any dye can sensitise singlet oxygen** — the adiabatic T1 is +0.230 to +0.399 eV above ¹Δg in water, and the T1 margin is positive in **all 108 states** of the four-model, three-medium grid (+0.096 to +0.988 eV; water +0.155 to +0.944, DMSO +0.096 to +0.901, ethanol +0.128 to +0.942). So the shared light-induced ROS-indicator response cannot be attributed to ¹O₂ generation by these dyes.
4. **What the model does *not* settle is which physical state absorbs the supplied 470 nm light.** Under B3LYP the monomers of YBL/YBL-OH and the stack of YOL carry that window; under CAM-B3LYP the dissociated controls and the stacks do; under wB97X-D3BJ the monomers of YBL and YOL do; under M06-2X the controls and the stacks do. The reason is quantitative and unavoidable: all three dyes are pure charge-transfer chromophores, and the four models place their CT band between about 2.2 and 2.8 eV, i.e. within a range that straddles the 2.638 eV photon energy. Widening the audit to all three media does not settle it either: **the 440–500 nm carrier differs between models in all 9 medium × dye combinations**, so no assignment of the absorbing state can be made. **YOL's CT band is at the shortest wavelength in every model and, in the stack, YBL-OH's bright band is at the longest in every model; the monomer-versus-stack assignment at 470 nm is not model-invariant.**
5. Consequently the molecular account of the three observations is: *the dyes share one charge-transfer chromophore whose emission changes with the physical state — the donor→acceptor partition holds in all 36 medium × model monomer states with the tail uninvolved; aggregation is an H-type quenching-and-red-shift phenomenon that is the same for all three dyes in all three media and under all four models; no dye can sensitise singlet oxygen in any of the 108 modelled states; and what differs between the dyes — the acceptor size — is a spectral-position difference (YOL's CT band is at the shortest wavelength in every model; in the stack YBL-OH's bright band is at the longest) and a difference in how strongly the stack is bound, not a difference in mechanism.*

**A DCFH difference is not a rate.** The effective oscillator strength is a per-photon transition probability of a modelled state. The lamp's photon flux, the path length, the 5 µM dye concentration, the aggregation population in the assay, the triplet lifetime, the oxygen concentration and the indicator chemistry are all outside this calculation. **An observed difference in a ROS indicator does not by itself establish a distinct molecular rate constant**, and no rate constant, quantum yield, intersystem-crossing rate or spin–orbit-coupling quantity was computed here.

---

## 9. Which proposed distinctions are not supported

| Proposed distinction | Verdict | Basis |
|---|---|---|
| "The three dyes differ because they are different dye classes." | **Not supported.** They are one donor–π–acceptor type; the differences are an acceptor ring size and a tail. | §3, E1/E7 |
| "Singlet-oxygen sensitisation explains the shared ROS response." | **Not supported.** Adiabatic T1 is above ¹Δg in every modelled state, in every medium, under every model tested. | §5, E2/E11 |
| "The HOMO–LUMO gap orders the dyes for the 470 nm response." | **Not supported.** The gap does not predict which state absorbs 470 nm; and the identity of that state is itself model-dependent. | §3, §6, C7 |
| "The quinolinium/pyridinium acceptor difference sets the ROS rate." | **Not supported.** It changes S1 energy, dipole and acceptor LUMO fraction, but all three dyes share the same triplet margin over ¹Δg and the same quenching correspondence. | §5, §3, C7 |
| "The hydroxyl group of YBL-OH changes the mechanism." | **Not supported on this evidence.** It leaves the charge-transfer partition, the H-type signature and the triplet energetics essentially unchanged; a role in H-bonding, association or solubility is neither established nor excluded. | §3, §5, C6 |
| "Aggregation is driven by a specific dye-specific π–π dimer." | **Not supported.** The same cofacial geometry is found for all three dyes in all three media; what differs is the *strength* of the coupling and the amount of continuum stabilisation. | §4, §7 |
| "YBL and YBL-OH carry real electronic coupling while YOL's stack is held together by the continuum alone." | **Withdrawn — model-conditional artefact.** The sign of the "electronic part" follows the presence of an explicit D3 dispersion term, not the dye; with the dispersion term removed the B3LYP value becomes positive like the others. | §7, E14 |
| "Under 470 nm the monomers of YBL/YBL-OH absorb and the YOL stack absorbs." | **Model-dependent.** That assignment holds under B3LYP and not under CAM-B3LYP, wB97X-D3BJ or M06-2X; with all three media audited at four models, the carrier differs between models in all 9 medium × dye combinations. | §6, E11/E13/E16 |
| "The H-type quenching is at least tenfold in every case." | **Not supported.** The *direction* of the quenching is invariant (36/36), but the tenfold threshold against the control holds in only 23 of the 36 cases and against the monomer in 33 of 36. | §4, E17 |
| "YOL's stack is the weakest stack of the three." | **Model- and medium-dependent.** It is the least attractive in all four water models but in only 8 of the 12 model × medium combinations; the YBL-OH-vs-YOL ordering is the one that holds everywhere. | §7, E18 |
| "The differences between the dyes are differences in their ROS rates." | **Not supported and not computable here.** The dyes differ in acceptor ring and tail; the computed quantities are energetic propensities. | §8, E19 |
| "A larger DCFH signal means a larger molecular rate constant for that dye." | **Not supported and not computable here.** | §8 |

---

## 10. Established results versus unresolved questions

**Established (by calculation, and model-invariant where stated).**
* The shared charge-transfer architecture and its spatial charge partition: the donor→acceptor pattern and the uninvolved tail hold in **all 36 medium × model monomer states** (four models × three media × three dyes); the magnitudes are model-dependent.
* The H-type nature of the cofacial aggregate: band splitting present in the stack and absent in the dissociated control in **all 36** model × medium × dye cases.
* The quenching correspondence: the stack's lowest state is weaker than the same dye's control and weaker than the monomer's, and redder than the control's, in **all 36** comparison cases. The *tenfold* threshold is not invariant (23/36 against the control, 33/36 against the monomer) and is not claimed.
* The geometry retention of the cofacial stack across media.
* The two- to three-fold loss of aggregation stabilisation from water to DMSO/ethanol (xTB/ALPB), with the cofacial geometry retained.
* The absence of any singlet-oxygen sensitisation energetics in any modelled state, under any model tested: the T1 margin over ¹Δg is positive in **all 108 states** of the four-model, three-medium grid.
* The aggregation-induced narrowing of the S1–T1 gap in **all 36** cases (−0.094 to −0.265 eV).
* YOL's CT band is at the shortest wavelength in every model, and in the stack YBL-OH's bright band is at the longest in every model; and YOL has the highest lowest triplet — all model-invariant.
* The ordering of the dyes by total stack interaction energy: **YBL-OH vs YOL** holds in all four models and all three media; the acceptor-ring pair (YBL vs YOL) holds in water only.

**Model-dependent (reported as such, not as established).**
* Which physical state carries the 470 nm illumination window (§6): the carrier differs between models in **all 9** medium × dye combinations, and it also differs between media for YBL and YBL-OH.
* The magnitude of the H-type quenching (factor 1.3–1772 against the control) and the magnitude of the electronic charge transfer (§3, §4).
* The electronic-versus-continuum decomposition of the aggregate interaction and, with it, the claim that the two quinolinium dyes couple more strongly than the pyridinium one in a bookkeeping sense (§7): the sign follows the dispersion treatment in all three media.
* The YBL-vs-YBL-OH ordering by total interaction energy (invariant in DMSO and ethanol, not in water), the YBL-vs-YOL ordering (invariant in water only) and the medium effect on the ORCA interaction energy (invariant only for the YBL-OH DMSO-vs-ethanol comparison).

**Not established / unresolved.**
* How much of each dye is actually aggregated in the assay at 5 µM, and therefore how much weight to give the monomer and the stack. No aggregation population was sampled.
* Which excited state actually carries the ROS chemistry (direct photochemistry, triplet–triplet annihilation, or other pathways) — out of scope and not computed.
* Any photochemical rate constant, quantum yield, intersystem-crossing rate or spin–orbit coupling — out of scope and not computed.
* The role, if any, of the hydroxyl group of YBL-OH in hydrogen bonding to the indicator, in dye association, or in solubility — invisible to the quantities computed here.
* The absolute emission quantum yields and lifetimes of the monomer and the stack; the H-type assignment is a spectroscopic-state assignment of a computed model.
* Gas-phase vertical triplet gaps are less well supported than the condensed-phase adiabatic ones: the three gas-phase TD-DFT native jobs exited with status 11 and were replaced by the S0/T1 optimisations.
* Whether the 470 nm assignment can be settled at all by this class of calculation. A definitive answer would need a method that treats charge-transfer excitations without the known range-separation sensitivity, or an experimental spectrum of the aggregate and the monomer in the same medium. Widening the model set from two to four, and the medium set from two to three, did not move it: the carrier still differs between models in every medium × dye combination.
* Whether the *sign* of the electronic part of the aggregate interaction has any physical content at all. It is a difference of two quantities that are not comparable across models with and without an explicit dispersion block, and the corrected values (dispersion removed) are positive in all nine medium × dye cases — which suggests the raw sign is a bookkeeping artefact and nothing more.

**Method caveats.** The monomer TD-DFT single points used one xTB-optimised geometry per dye, reused for all three media, whereas the dimers were relaxed in the medium in which they are reported; the monomer media-to-media differences are therefore solvent effects on a fixed geometry. The 36 medium monomer states were computed on *singlet-only* decks (no `FMOPop`) so that the UPOP population analysis could complete; the earlier medium decks that combined `FMOPop` with `UPOP TRUE` produced energies but no charge partition and are superseded. Both interaction energies are electronic energies with a continuum solvent, not free energies — no entropy, temperature, concentration or translational term is included. The 470 nm effective oscillator strength assumes a Gaussian band shape (reported for three bandwidths). The 40 Å dissociated dimer is a computational reference, not a species in solution. The dispersion correction is present in B3LYP and wB97X but not in CAM-B3LYP or M06-2X, so any quantity derived from "interaction − continuum" is not comparable between those two groups of models; this is a limitation of the decomposition itself and is the reason §7 withdraws the earlier conclusion.

---

## 11. Actual resource use and failures

**288 managed jobs**: 260 succeeded, 27 failed, 1 cancelled. Summed job wall time **139.836 h** (94.260 h successful + 6.372 h failed + 39.204 h cancelled); the **union** of the job wall-time intervals — the elapsed time during which at least one job was running — is **58.584 h**, over an elapsed span of 71.869 h between 2026-12-04T13:15:58Z and 2026-12-07T13:08:08Z. Requested-cpu-cores × wall time sums to **525.1 CPU-core-hours**. By type: 213 native-software jobs (93.467 h wall), 59 programmable-analysis jobs (45.587 h wall) and 15 predefined-action jobs (0.782 h wall). The largest successful native job was the T1 optimisation of YBL-OH in water at 3.01 h; the twelve S0/T1 optimisations took 1.03–3.01 h each. The 39.204 h cancelled job dominates the total and produced no output.

These figures come from `analysis-job-accounting-final-v1`, which reads the recorded status of **every** managed job (`outputs/accounting/job_status_records_part{0,1,2}.jsonl` plus the four status records of the jobs that ran after those bundles were built) and aggregates them; `n_distinct_job_ids` = 287 in that audit, and the audit job itself is the 288th and is by construction not inside its own totals. The numbers are regenerated, not estimated. The registry was read back with `list_execution_jobs` after the audit and agrees with it: 288 computation jobs — 260 success, 27 failed, 1 cancelled, 0 active — plus the single container batch of the xTB optimisations, which is counted as a job entity but carries no computation of its own.

**Failures and the cancelled job, kept on the record.**
* `job_fafe64a12e134fa382ff78a30cd516c0` (`analysis-fragment-electronic-structure-v2`) — **cancelled after 39.204 h**; its `outputs/` and `logs/` directories are empty, so it produced **no usable partial evidence**. Cause: the `orca_2json` post-processing step expands every ORCA property block for the 164–176-atom dimer systems.
* `job_1db97276b48547af915129e05264a013` (`analysis-identity-3d-v2`) — `memory_limit_exceeded` at the 8192 MB ceiling after 2.290 h.
* `job_e33b174bbbfc4026a52c261bbce1bf4a` (`analysis-identity-verify-v1`) — `memory_limit_exceeded` at the 16384 MB ceiling after 4.074 h.
* 12 native ORCA jobs of the M06-2X series — nonzero exit (status 4) after ≈1 s each: `! M06-2X` is not a valid simple-input keyword in ORCA 6.1.1 (`UNRECOGNIZED OR DUPLICATED KEYWORD(S) IN SIMPLE INPUT LINE / M06-2X`). Repaired by rewriting the decks to use the LibXC interface (`! LibXC(M062X)`), verified in the log as "Using LibXC functional ID 450 : Minnesota M06-2X hybrid exchange functional", and resubmitting.
* 3 native ORCA jobs (`job_f24f7960a63740108e85a7ac0e460f9d`, `job_0584c669e0894678ae88265a22330971`, `job_4cc2a9eb0f9f4191a928c29779da8ded`; `orca-td-st-gas-{ybl,ybl-oh,yol}-v1`) — nonzero exit (status 11) after ≈1 s each; replaced by the gas-phase S0/T1 optimisations.
* `job_d6e508ef56d543628f21b4ed59cbc86f` (`analysis-identity-verify-v2`) — nonzero exit (status 1) after 1.4 s.
* `job_fe8cf0da4a4f4615b72cb6ac98fa5dde`, `job_8515b98a39a0414ba1dc8311a637c1ee`, `job_c7f61331ed3f421e9e8eaa4e0f4bcb9a` (`analysis-build-aggregate-dimers-v1/-v2/-v4`) — nonzero exit; superseded by `-v3` and `-v5`.
* `job_aeead080b86c42428d8677a25c01e977`, `job_4ee28702a7f94fde8746a59cef0319b0` (`analysis-aggregate-controls-v1/-v2`) — nonzero exit; superseded by `-v3`/`-v4`.
* `job_cf46b358f2984901b2d1dc06706a427c` (`analysis-fragment-fmo-v1`) — nonzero exit; superseded by `-v2`/`-v3`/`-v4`.
* `job_ee250b41aff04a04b4ff489fded99552` (`analysis-medium-aggregate-electronic-structure-v1`) — nonzero exit; superseded by `-v2`.
* `job_d453f5d8833f4894b06df6799c27bb66` (`analysis-interaction-decomposition-models-v1`) — nonzero exit; the program built the input names in lower case while the declarations used the exact case of the dye names; fixed and resubmitted as `-v2`.
* `job_fc9f422f6e4d44ec9daecdde62d40f15` (`analysis-identity-3d-v1`) — nonzero exit after 1.2 s.
* **A silent analysis defect, not a job failure.** The first set of medium UPOP decks combined `! FMOPop` with `%tddft ... UPOP TRUE`; ORCA then wrote no usable singlet density file (`cannot read density matrix input.cispur.singlet.iroot0`), the population analysis aborted, and the *energies* in those logs were fine while the *charge partition* was missing. All 24 affected medium monomer states (two media x three dyes x four models) were recomputed on singlet-only decks (no `FMOPop`), which restored the partition; together with the 12 water states this gives the 36 medium x model monomer states of §3, and the earlier six defective medium logs are superseded and are not used anywhere above. A second defect was in the analysis program, not in the quantum chemistry: the donor test was written with the wrong sign (`donor value > 0` for a donor that *loses* electron density) and therefore reported `donor_loses_electrons_in_every_model: false`. The sign convention is now stated explicitly in §3, and with it the verdict is **true** in all nine medium × dye combinations.

**How the failures were repaired.** The two memory-bound identity jobs and the cancelled `orca_2json` job were replaced by programs that parse the native ORCA stdout directly — the FMOPop per-atom tables, the Mulliken charge block, the TD-DFT state/configuration blocks and the electric-dipole absorption rows — rather than routing through a full `orca_2json` conversion. The replacements (`analysis-identity-verify-v3`, `analysis-fragment-fmo-v4`) produced the complete fragment tables used above within minutes of wall time at 2048 MB. **Every number in this report comes from a job that reached the success state**; nothing is taken from a failed or cancelled run. All resource figures in this section are produced by `analysis-job-accounting-v3` from the recorded status of every job, not estimated.

---

## 12. Evidence index (workspace-relative paths)

| Result | Artifact |
|---|---|
| Identity and fragment partition | `outputs/execution_jobs/job_d6101f919a164591898f2f51e7cba40b/outputs/identity_manifest.json` |
| Monomer electronic structure | `outputs/execution_jobs/job_c902b70f019b4c8e8b983040df3c3dd7/outputs/electronic_summary_table.csv`, `.../fragment_population_table.csv`, `.../fragment_fmo_analysis.json` |
| Triplet energetics | `outputs/execution_jobs/job_b2956f8f368041e6bd8c3672808d624d/outputs/triplet_energetics_table.csv`, `.../triplet_energetics.json` |
| Physical states, H-type splitting, orbitals | `outputs/execution_jobs/job_7d18e6da25e84f83a664ef31eaf18d38/outputs/physical_state_table.csv`, `.../physical_state_account.json` |
| Excitation-state account (water motifs) | `outputs/execution_jobs/job_b242a80cc4374c6282daa5d5a1ae7d40/outputs/excitation_state_table.csv`, `.../excitation_state_account.json` |
| Absorption at 470 nm | `outputs/execution_jobs/job_98c9347b320d4c4eabb568a4fcef2150/outputs/absorption_at_470nm_table.csv`, `.../absorption_at_470nm.json` |
| Aggregate interaction, water | `outputs/execution_jobs/job_5a695150bab649b9b9ae4293bc2cb8a5/outputs/dimer_comparison_table.csv`, `.../dimer_electronic_structure.json` |
| Aggregate interaction, DMSO/ethanol | `outputs/execution_jobs/job_3d21743ee759483589ed09fa8230b0b0/outputs/medium_aggregate_table.csv`, `.../medium_aggregate_electronic_structure.json` |
| Solvent-state correspondence, geometry | `outputs/execution_jobs/job_2e7e80f0a2eb414e95428beee549b434/outputs/solvent_state_table.csv`, `.../solvent_state_correspondence.json` |
| Excitation charge transfer (B3LYP) | `outputs/execution_jobs/job_628464d0e94145159c850061c9e5b433/outputs/upop_charge_transfer_table.csv`, `.../upop_charge_transfer.json` |
| **Four-model state comparison (water)** | `outputs/execution_jobs/job_e536219dca824a1faedf1816359b0d0d/outputs/functional_robustness_four_table.csv`, `.../functional_robustness_four.json` |
| **Four-model charge-transfer partition** | `outputs/execution_jobs/job_40bb8b039deb4a7ea98f723e863132db/outputs/upop_charge_transfer_multi_table.csv`, `.../upop_charge_transfer_multi.json` |
| **Window oscillator strength (four models)** | `outputs/execution_jobs/job_b83f2f1d8d1b46ef87dba4150471c033/outputs/window_oscillator_strength_table.csv`, `.../window_oscillator_strength.json` |
| **Interaction decomposition, three models** | `outputs/execution_jobs/job_8f063b17529d4a169ec6b41a8cdce8cf/outputs/interaction_decomposition_models_table.csv`, `.../interaction_decomposition_models.json` |
| **Model-invariance verdicts** | `outputs/execution_jobs/job_99f09889612f44a3aec6ff546cf98c14/outputs/model_invariance_table.csv`, `.../model_invariance.json` |
| **Medium picture under two models** | `outputs/execution_jobs/job_f24f468619804b8aa8b3e7462ba51030/outputs/medium_model_consistency_table.csv`, `.../medium_model_consistency.json` |
| **Medium aggregate audit, four models** | `outputs/execution_jobs/job_c65aaba4ee2f4ad4918dd46bb6fb8eb6/outputs/medium_four_model_audit_table.csv`, `.../medium_four_model_audit.json` |
| **Water aggregate audit, four models, same decomposition** | `outputs/execution_jobs/job_5477d065bab44418a2f8310c5c49192b/outputs/water_four_model_audit_table.csv`, `.../water_four_model_audit.json` |
| **Cross-medium audit, 4 models × 3 media × 3 dyes** | `outputs/execution_jobs/job_f13e652387b1400693017061ca23da4a/outputs/cross_medium_four_model_audit_table.csv`, `.../cross_medium_four_model_audit.json` |
| **S1 charge partition, all media, four models** | `outputs/execution_jobs/job_4a12bde14d07454d92d96b0ee275d17d/outputs/upop_charge_transfer_all_media_table.csv`, `.../upop_charge_transfer_all_media.json` |
| **S1 charge partition, DMSO/ethanol (superseded)** | `outputs/execution_jobs/job_66d6ec87eafa4e36827bdf632e55fb34/outputs/upop_charge_transfer_media_table.csv`, `.../upop_charge_transfer_media.json` |
| **Dispersion-consistency test** | `outputs/execution_jobs/job_5bcdab55cd3948ba95051509e5b790c5/outputs/dispersion_consistency_table.csv`, `.../dispersion_consistency.json` |
| **Interaction-ordering robustness** | `outputs/execution_jobs/job_4d44277683bc4d6a97479851f8e17685/outputs/interaction_ordering_robustness_table.csv`, `.../interaction_ordering_robustness.json` |
| **Quenching correspondence** | `outputs/execution_jobs/job_3fa5c8bb94794c44960ab785ec931f98/outputs/emission_quenching_correspondence_table.csv`, `.../emission_quenching_correspondence.json` |
| **Quenching, strict per-model reading** | `outputs/execution_jobs/job_3650c174a3e54837bc9b7ee476b4d025/outputs/quenching_strict_summary_table.csv`, `.../quenching_strict_summary.json` |
| **Job accounting (final, whole registry)** | `outputs/execution_jobs/job_3747253c71b64b6796d949c37ba0df98/outputs/accounting/job_accounting_table.csv`, `.../accounting/job_accounting.json` |
| **Job accounting (first pass, 213 jobs)** | `outputs/execution_jobs/job_082ec21ff1f24f368881c5312262c5d7/outputs/job_accounting_table.csv`, `.../job_accounting.json` |
| Native ORCA logs (per state) | `outputs/execution_jobs/<job_id>/stdout.log` (e.g. `job_8829669c9c304b3cbec9c71d8d835007` = YOL water stack, `job_ee95c7b6b646421bbf8472d8f33a2f65` = its 40 Å control) |
| Analysis programs | `code/analysis/*.py` |
| Native inputs | `code/orca/*.inp`, `code/orca/*.xyz`, `code/orca/dimers/`, `code/orca/dimers_medium/`, `code/orca/functional/` |
| Job accounting input bundle | `outputs/accounting/job_status_records.jsonl`, `outputs/accounting/job_status_records_part0.jsonl`, `.../part1.jsonl`, `.../part2.jsonl` |
| Job accounting | `outputs/execution_jobs/<job_id>/status.json` |

The full machine-readable record — hypotheses H1–H9, investigations I1–I23, evidence E1–E19 with units, conditions and definitions, conclusions C1–C11, limitations and the reproducibility index — is in `report/results.json`.

**One known data defect, declared.** The `acceptor_ring_system` field of the identity manifest labels YOL as "quinolinium (fused benzenoid)"; YOL is a **pyridinium**. The manifest's fragment heavy-atom counts and source SMILES are correct and are what this report uses; the mislabelled string was excluded and is not cited anywhere above.
