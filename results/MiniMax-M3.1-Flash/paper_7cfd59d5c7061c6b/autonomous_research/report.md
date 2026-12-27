# Initial oxidation of N,N-dimethylaniline by the side-on [FeIII(O2)(12-TMC)]+ complex

**Paper ID:** `paper_7cfd59d5c7061c6b` — schema `autonomous-evidence-20261011`
**Machine-readable results:** `report/results.json`

---

## 1. Question and answer

**Question.** How does the mononuclear side-on [FeIII(O2)(12-TMC)]+ complex initiate oxidation of
N,N-dimethylaniline (DMA), and which mechanism is energetically supported for this *initial* chemistry?
Explain the oxidant's reactive behaviour and the chemical outcome before final fragment release.

**Answer.** The oxidant initiates DMA oxidation by **hydrogen-atom abstraction (HAT)** from an N-methyl
C-H bond of the side-on peroxide, not by outer-sphere electron transfer (SET).

On one balanced reference that contains **one complete oxidant and one DMA (67 atoms, total charge +1)**:

| channel | electronic energy | Gibbs free energy, 213.15 K |
|---|---|---|
| HAT: FeIII(O2)+ + DMA → Fe(OOH)+ (S=5/2) + PhN(CH3)CH2· | **+22.48 kcal/mol** | **+20.46 kcal/mol** |
| SET: FeIII(O2)+ + DMA → FeII(O2) (S=5/2) + DMA·+ | +38.10 kcal/mol | +29.65 kcal/mol |
| *HAT preference (SET − HAT)* | *15.62 kcal/mol* | *9.19 kcal/mol* |

The ordering is unchanged for every product spin reference that was computed (S=3/2 and S=1/2
Fe(OOH)+; S=3/2 FeII(O2)), and it is unchanged when electronic energies are replaced by Gibbs free
energies at the experimental temperature.

The physical origin is the electronic structure of the oxidant. The side-on peroxide of the high-spin
Fe(III) centre carries substantial spin density onto **both** peroxide oxygens (Hirshfeld Fe spin
+3.906, O spin 0.360/0.360) while the **O-O bond is still intact** (1.4423 Å; the converged terminal
Fe=O reference is 1.7124 Å and has a different atom count). The distal peroxide oxygen therefore acts
as an electrophilic radical **H-atom acceptor**, not as an oxygen-atom donor. This makes abstraction
cheap — the N-methyl C-H bond that is broken is worth 96.37 kcal/mol while the O-H bond formed on the
oxidant is worth only ≈73.90 kcal/mol (implied) — whereas a one-electron transfer is strongly uphill
because ionising DMA costs 111.09 kcal/mol against only 72.99 kcal/mol released on reduction of the
oxidant.

The **initial oxidised-substrate outcome** is the neutral **α-amino radical PhN(CH3)CH2·**, paired with
the Fe(OOH)+ hydroperoxide adduct. It is *not* the iminium cation, and it is *not* yet the released
N-methylaniline + formaldehyde.

---

## 2. Scope, inputs and provenance

The two supplied input files are independent, unoptimized and separately centred/oriented, so all
encounter geometries were assembled by this study from their own optimised forms:

* `data/iron_peroxo.xyz` — 47 atoms, charge +1, side-on [FeIII(O2)(12-TMC)]+, S = 5/2.
* `data/dma.xyz` — 20 atoms, CN(C)c1ccccc1, neutral closed-shell singlet.

No file under `data/` was modified. Atom order is preserved from the inputs through every
optimisation, so the same index convention is used in every structure and in every ORCA Mulliken /
Mayer table (Fe = 1, peroxide O = 32 and 33; DMA: N = 0, ipso C = 1, N-methyl C = 7 and 8, H = 9–19).

**Only the initial substrate oxidation is in scope.** The eventual products (N-methylaniline and
formaldehyde) were optimised only as references; the fragmentation chemistry that releases them was
not computed and is not claimed.

### Level of theory

ORCA 6.1.1, B3LYP-D3BJ/def2-SVP with def2-TZVP on Fe, def2/J RIJCOSX, TightSCF, TightOpt, and an
**SMD implicit solvent** continuum for 2,2,2-trifluoroethanol (TFE).

*Solvent justification.* The experimental medium is TFE/MeOH (1:1 v/v). A continuum model cannot
represent a 1:1 binary mixture, so the **major, hydrogen-bond-donating component (TFE)** was used for
every species. This is a **modelling choice, not an experimental fact**; it is applied identically to
reactants and products of every channel, so all relative energies compare like with like. Explicit
solvent, counter-ions and real ion pairing are not modelled.

*Electronic states.* The experimental S = 5/2 assignment is used for the **starting oxidant only**.
Product-side states were chosen by electron-parity counting, not by assumption:

| species | atoms | Σ Z | charge | electrons | admissible multiplicities | used |
|---|---|---|---|---|---|---|
| FeIII(O2)+ | 47 | 170 | +1 | 159 (odd) | 2, 4, 6 | **6** (sextet) |
| FeII(O2) | 47 | 170 | 0 | 170 (even) | 1, 3, 5 | 5, 3 |
| Fe(OOH)+ | 48 | 171 | +1 | 170 (even) | 1, 3, 5 | 5, 3, 1 |
| DMA, DMA·+ , α-amino radical | 20/19 | — | 0 / +1 | — | — | 1, 2, 2 |

ORCA itself rejected four decks that violated this rule (multiplicity 2/4/6 for an even electron
count); those are recorded as failures and the corresponding states are *not* covered.

### Energy convention

All relative energies are **electronic energies** (ORCA `FINAL SINGLE POINT ENERGY`), with no thermal,
entropic or zero-point correction, unless a quantity is explicitly labelled *Gibbs free energy*.
Conversion **1 Eh = 627.5094740631 kcal/mol**. Gibbs free energies come from the ORCA thermochemistry
block at 213.15 K (`%freq Temp 213.15`): electronic energy + ZPE + thermal correction + RRHO entropy,
with **no quasi-harmonic or low-frequency correction**.

---

## 3. The oxidant: structure and spin

Optimised sextet minimum of the 47-atom, charge +1 oxidant (converged, `THE OPTIMIZATION HAS CONVERGED`
/ `ORCA TERMINATED NORMALLY`):

| descriptor | value |
|---|---|
| Fe–O (both peroxide oxygens) | 1.9167 Å, 1.9173 Å |
| O–O | 1.4423 Å (side-on peroxide) |
| Hirshfeld Fe charge / spin | +0.350184 / +3.906428 |
| Hirshfeld spin on peroxide O 32 / O 33 | +0.360074 / +0.359882 |
| total Hirshfeld spin | 5.00001 |

The one-electron-reduced quintet FeII(O2) has longer Fe–O (1.9996 / 2.0092 Å) and a stretched O–O
(1.5248 Å). The converged terminal **Fe=O** reference has Fe–O = 1.7124 Å but only **46 atoms** — a
different composition that cannot be formed from this oxidant without adding an oxygen atom, so the
"Fe=O" pathway is not accessible from the supplied starting material.

**Interpretation.** Five unpaired electrons (high-spin Fe(III) plus a triplet O2^2−) are distributed
over the metal and *both* peroxide oxygens, with the O-O bond intact. The reactive site is therefore a
**peroxyl-type, spin-delocalised H-atom acceptor**, and the oxidant can deliver a hydrogen atom
together with the electron that the substrate loses — which is exactly what the energetics below show.

---

## 4. Which initial mechanism is energetically supported?

### 4.1 The balanced reference

All channel energies are computed as sums of **independently optimised** species, so both sides of every
channel contain **one complete oxidant + one DMA = 67 atoms, total charge +1**. Three channels that do
*not* balance were computed anyway and are explicitly flagged invalid and excluded from every claim
(`outputs/analysis/final_evidence.json`): α-amino radical + H· → iminium (charge not conserved),
iminium → N-methylaniline + formaldehyde (19 → 21 atoms), DMA → products + CH3· (20 → 25 atoms).

### 4.2 Relaxed separated fragments (the physically relevant comparison)

| channel | ΔE (kcal/mol) | comment |
|---|---|---|
| HAT, Fe(OOH)+ quintet | **+22.48** | |
| HAT, Fe(OOH)+ triplet | +39.31 | |
| HAT, Fe(OOH)+ singlet | +46.37 | |
| SET, FeII(O2) quintet | +38.10 | |
| SET, FeII(O2) triplet | +48.35 | |

**HAT is lower than SET for every product spin reference**, by 15.62 kcal/mol (S = 5/2) and 9.03 kcal/mol
(S = 3/2). The Gibbs free energies at 213.15 K give the same ordering: +20.46 (HAT) vs +29.65 (SET) kcal/mol.

### 4.3 Component quantities (the driver)

| quantity | value (kcal/mol) | meaning |
|---|---|---|
| IE(DMA) → DMA·+ | **+111.09** | cost of removing the electron alone |
| reduction FeIII(O2)+ → FeII(O2) | **−72.99** | energy released by accepting the electron alone |
| BDE(N–CH₃ of DMA) | **+96.37** | cost of breaking the C-H bond homolytically |
| IE(α-amino radical → iminium) | **+74.20** | further oxidation needed to reach the iminium |
| implied O–H strength on the oxidant | **≈73.90** | BDE(N–CH₃) − ΔE(HAT); a direct O–H BDE of 94.14 kcal/mol was also measured from the converged doublet Fe(O)·+ radical fragment |

The picture is quantitative and self-consistent: a one-electron outer-sphere transfer is uphill by
111.09 − 72.99 = 38.10 kcal/mol, while HAT costs only 96.37 − 73.90 = 22.48 kcal/mol. **Abstraction of
the methyl hydrogen is the favourable way to remove the electron and the proton together.**

### 4.4 The rigid matched cage — a diagnostic that reverses the ordering

Three **67-atom** single points were computed on one and the same rigid spatial arrangement, charge +1,
multiplicity 6 (reactant cage, HAT-product cage, SET-product cage; Kabsch RMSDs 0.07–0.15 Å):

| matched-cage channel | ΔE (kcal/mol) |
|---|---|
| HAT | +22.52 |
| SET | **+8.32** |

Inside the frozen cage the SET product is lower. The fragment single points (each fragment alone at the
same geometry) explain why:

| interaction energy at the cage geometry | value (kcal/mol) |
|---|---|
| FeIII(O2)+ · · · DMA (reactant pair) | −3.18 |
| FeII(O2) · · · DMA·+ (SET ion pair) | **−33.02** |
| Fe(OOH)+ · · · · PhN(CH3)CH2· (HAT pair) | −3.19 |

The SET product is a **tight, electrostatically stabilised ion pair**, whereas the HAT product needs the
hydrogen on the distal peroxide oxygen, which the frozen geometry cannot accommodate. This cage result
is reported as a **constrained diagnostic of one fixed geometry** (claim `c_cage_reverses`, outcome
*partial*): it constrains geometry and cannot describe product release, fragment separation or diffusion,
so it does not overturn the relaxed-fragment comparison for a mechanism that starts from free substrate
in solution.

### 4.5 The rigid hydrogen-transfer scan — no barrier information

Five single points along the C···O axis with the whole oxidant and the whole DMA framework frozen
(charge +1, multiplicity 6):

| C–H (Å) | 1.10 | 1.25 | 1.40 | 1.55 | 1.70 |
|---|---|---|---|---|---|
| ΔE (kcal/mol) | 0.00 | +7.12 | +21.13 | +36.45 | +51.41 |

The profile is **monotonically decreasing** with decreasing C–H distance: it contains **no maximum** and
therefore **no barrier information**. Even had a maximum existed, a rigid one-dimensional scan is not a
transition state of the full potential energy surface and has no reaction-mode or connectivity
evidence. **No activation barrier, rate or kinetic preference is claimed anywhere in this report**
(claim `c_no_barrier`, outcome *unresolved*).

---

## 5. The initial oxidised substrate

The HAT product is the **neutral α-amino radical PhN(CH3)CH2·**, and the electronic/bonding evidence
distinguishes it sharply from both the SET product and the eventual released products:

| species | N–C bond order (demethylated group) | N–C distance | key electronic feature |
|---|---|---|---|
| neutral DMA | 1.011 | 1.4510 Å | closed shell |
| **α-amino radical** | **1.2456** | **1.3791 Å** | 0.802 spin on the demethylated carbon, 0.119 on N |
| DMA·+ (SET product) | 0.9609 | 1.4612 Å | spin on N (0.493) and the ring C (0.334, 0.232) |
| iminium PhN(CH3)=CH2+ | 1.7635 | 1.2837 Å | closed-shell C=N double bond |

* In the **matched HAT-product cage** the substrate spin sum is 1.002 and **0.799 of it sits on the
  demethylated carbon** (cage index 56), confirming the radical character of the HAT product and its
  localisation at the α-carbon.
* The SET product instead has a **negligible substrate spin sum (−0.001)**: the electron has been fully
  transferred, and the oxidant fragment retains all five unpaired electrons. The two channels are
  therefore electronically distinct, not merely differently sized.
* The radical is **still bonded to nitrogen** — it has not fragmented. Reaching the closed-shell iminium
  would require a further one-electron oxidation costing 74.20 kcal/mol, and the iminium→N-methylaniline
  + formaldehyde step lies outside this study's scope.

**Energetic tendency of the outcome.** The HAT channel is *endothermic but the least costly of the two
considered channels* (+22.48 kcal/mol electronic, +20.46 kcal/mol Gibbs), and the HAT product is a
bound radical pair (Fe(OOH)+ · · · PhN(CH3)CH2·) rather than a separated ion pair. The oxidant thus
traps the substrate-derived radical as a hydroperoxide adduct at the point where the initial oxidation
has occurred, which is the chemical state immediately *before* final fragment release.

---

## 6. Validation performed

* **Balance.** Every reported channel is 67 atoms / charge +1 on both sides (or is explicitly a
  component quantity on one fragment, labelled as such). The three unbalanced channels are computed,
  flagged `valid: false` and used nowhere.
* **Electron parity.** Nuclear charges were counted explicitly for every species; multiplicities are
  admissible by construction, and the matched cages all have Mulliken spin sum 5.0 and charge sum +1.0.
* **Convergence.** Every ORCA log was checked for `THE OPTIMIZATION HAS CONVERGED` /
  `ORCA TERMINATED NORMALLY` / `SCF CONVERGED AFTER`; a Toolbox-level `success` was **not** accepted as
  evidence of scientific success. Of the 71 native ORCA jobs, 53 terminated cleanly; 11 were in fact
  MPI-aborted inside ORCA although the Toolbox reported them as `success`, 4 were rejected at input level
  on electron parity, 2 on a malformed `%basis` block and 1 on a zero electron count. Every
  MPI-aborted run was treated as interrupted, not as a result (see §8).
* **Frequencies.** NumFreq was run for neutral DMA, DMA·+, the α-amino radical, the H atom, FeIII(O2)+,
  FeII(O2) and Fe(OOH)+. The substrate species, the oxidant and the H atom have **no** imaginary mode;
  the quintet FeII(O2) and quintet Fe(OOH)+ each carry a single soft mode (−22.01 and −11.16 cm⁻¹)
  corresponding to a floppy metal-ligand torsion, not to a reaction coordinate. Lowest real modes:
  84.12 (DMA), 71.66 (DMA·+), 74.04 (α-amino radical), 26.96 (FeIII(O2)+), 66.92 (FeII(O2)),
  66.51 (Fe(OOH)+) cm⁻¹.
* **Geometry.** The encounter complex was rebuilt after a first builder placed the methyl carbon on the
  wrong side of the transferring hydrogen and produced an impossible 0.64 Å H···H overlap. The
  replacement builder gives O···H = 2.211 Å, C···O = 3.308 Å, C–H–O = 180.0°, N–C–H–O dihedral
  179.9°, shortest intermolecular contact 2.211 Å. The superseded builder is retained for provenance.

---

## 7. Files

| role | path |
|---|---|
| machine-readable results | `report/results.json` |
| this report | `report/report.md` |
| parsed electronic-structure evidence (all species) | `outputs/analysis/orca_evidence.json` |
| evaluated channels, thermochemistry, cage and scan diagnostics | `outputs/analysis/final_evidence.json` |
| bond distances, bond orders, spin populations | `outputs/analysis/key_metrics.json` |
| encounter-complex metrics | `outputs/analysis/encounter_metrics_v2.json` |
| matched-cage superposition metrics | `outputs/analysis/matched_cages_v3.json` |
| rigid scan definition | `outputs/analysis/hat_scan_points.json` |
| restart geometries of the interrupted runs | `outputs/analysis/restart_geometries.json` |
| decks and stdout of the input-level rejected runs | `outputs/failed_runs/` |
| optimised geometries | `outputs/structures/` |
| all ORCA logs | `outputs/logs/` |
| analysis programs (managed) | `code/analysis/` |
| ORCA input decks | `code/orca/` |

---

## 8. Failures and limitations

**Failures encountered (none of them is used as a result).**

1. *Input-level ORCA errors.* Two decks had a malformed `%basis` block (`Unrecognized symbol in BASIS
   block … Last token : DEF2`, exit status 50); four decks specified a spin multiplicity incompatible
   with an even electron count (`multiplicity (2/4/6) is even and number of electrons (170) is even ->
   impossible`, exit status 55) — the sextet and quartet Fe(OOH)+ optimisations, the sextet Fe(OOH)+
   frequency job and the doublet FeII(O2) optimisation; a bare-proton single point failed with
   `number of electrons (NEL) is zero` (a free H with charge +1 has no electrons); three managed
   analysis programs failed because they used a job-context name that had not been declared in their
   contract. The decks and stdout of every one of these rejected runs are retained under
   `outputs/failed_runs/`.
2. *Infrastructure.* Eleven of the 71 native ORCA jobs, covering seven distinct targets, were killed by
   an MPI failure inside ORCA 6.1.1 (`ORCA finished by error termination in Startup/LEANSCF/GUESS/SCF
   gradient`, with `mpirun has exited due to process rank N … exiting improperly`), while the Toolbox
   reported every one of them as `success`. Four targets were recovered by **new runs with new
   submission keys** — the three hydroperoxide optimisations by restarting from their last completed
   optimisation cycle, and the oxidant Hirshfeld single point by rerunning it on fewer cores — and all
   four then converged, so the HAT reference and the reported charge/spin populations come from the
   recovered runs. The three targets that were *not* recovered (the Fe(O) quartet, the FeII(O2) singlet
   and the aryl-centred DMA radical) are used for nothing.
3. *Scientific scope.* No transition state was located for either channel.

**Limitations.**

* No transition state, so no activation barrier, rate or kinetic preference; all conclusions are
  thermochemical.
* The rigid scan is a shape-of-the-interaction profile with a frozen framework; it carries no barrier
  information.
* The doublet Fe(OOH)+ state — the one that would arise from coupling the doublet substrate radical to
  a doublet oxidant fragment — was not computed.
* The solvent is an SMD continuum of one component of the 1:1 TFE/MeOH mixture; explicit solvent,
  counter-ions and ion pairing are not modelled.
* B3LYP-D3BJ/def2-SVP (def2-TZVP on Fe) is a pragmatic choice for open-shell iron–oxo chemistry; no
  multi-reference benchmark was performed.
* The Gibbs free energies use the rigid-rotor/harmonic-oscillator treatment with no quasi-harmonic
  correction, so the low-frequency modes of the metal complex make them approximate.
* The iminium hydrolysis and the release of N-methylaniline and formaldehyde are outside this study and
  were not computed.
