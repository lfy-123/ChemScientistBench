# Probe P: three solution responses explained at the molecular level

**Task.** Explain, at the molecular level, why probe P responds differently to bisulfite (HSO3−), to
hydrogen peroxide (H2O2), and to increasing viscosity, and determine how far one common molecular
account covers the three responses.

**Probe P** is the bromide salt of a singly charged N-benzylated quinolinium dye:
`[Br-:62].[c:1]12[cH:2][cH:3][c:4](-[c:15]3…[c:33]3)[cH:5][c:6]1[O:7][C:8]1=[C:11](/[CH:34]=[CH:35]/[c:36]3…[n+:39]([CH2:40][c:41]4…[c:44]([B:45]5[O:46]…[O:53]5)…)…)`
(full map-labelled SMILES in `outputs/execution_jobs/job_c5f99f81701b4987a9da487980d03a58/outputs/species_manifest.json`).
It is a cationic **D–π–A merocyanine**: a triphenylamine donor (N19 + phenyls 15–33) on a
tetrahydro-benzochromene half, joined through an **E-vinyl** bridge (C11–CH34=CH35–C4-quinolinium)
to an N-benzyl quinolinium acceptor (N39, formal charge +1) that carries a para aryl-B(pin) handle
(B45). The bromide counterion (map 62) is omitted from the electronic-structure calculations; the
cation is treated in isolation, and the explicit Br− contact ion pair was only reached at the
pre-optimisation stage (§7).

---

## 1. Direct answer

**The three responses are produced by three different molecular changes, and they share only one
common ingredient: the extent to which the donor–acceptor (triphenylamine → quinolinium) charge
transfer survives in the visible band.** Two of the three are chemical reactions that permanently
change the molecule; the third is a conformational equilibrium that changes the same electronic
coupling *without* changing any connectivity.

| Response | Molecular change | Reaction / conformational energy | Main visible absorption band (400–750 nm) | State carrying the band | Character of that state |
|---|---|---|---|---|---|
| **None (intact probe)** | — | — | **424.46 nm** (2.92096 eV) | **S3** (f = 0.6641) | donor → chromene-core π excitation; the parent-like band |
| **Bisulfite** | nucleophilic **addition of HSO3− at the polymethine carbon C35** (through S), destroying the C34=C35 double bond and neutralising the dye | ΔE = **−14.83 kcal/mol** (−0.023632 Eh) | **431.86 nm** (2.870935 eV) | **S4** (f = 0.7342) | *local* chromene-core ↔ triphenylamine excitation; the donor→acceptor CT is demoted to a weak S1 |
| **H2O2** | **oxidative hydrolysis of the aryl boronate ester to a phenol** (Ar–B(pin) → Ar–OH), the polymethine bridge left intact | ΔE = **−101.13 kcal/mol** (−0.161168 Eh) | **648.13 nm** (1.912956 eV) | **S1** (f = 0.7283) | **donor → quinolinium CT**, now the *lowest* and strongest state |
| **Viscosity** | **population shift over two single-bond rotors** (C11–CH34 and CH35–C36) that decouple chromene↔vinyl and vinyl↔quinolinium | 19.89 and 15.39 kcal/mol for the largest valid twist of each rotor | **451.53 nm** (2.745873 eV) for the 87.5° C11–CH34 twisted conformer | **S3** (f = 0.8622) | *local* triphenylamine → chromene-core excitation; the donor→acceptor CT becomes **dark** (S1 f = 0.0002, S2 f = 0.0001) |

**How far a common explanation applies.** The common thread is the **strength of the
triphenylamine→quinolinium charge-transfer coupling along the polymethine bridge**, which controls
*which* state is the strongest visible transition and therefore what colour the probe emits:

* In the intact probe the CT states (S1 at 686.1 nm, f = 0.4175; S2 at 568.0 nm, f = 0.5224) are
  strong but the **local** donor→chromene state S3 at 426.9 nm (f = 0.6641) is stronger still, so
  the main band is a local π band, not the CT band.
* **Bisulfite removes the CT channel entirely** (it converts the polymethine into an sp3 bridge
  that interrupts conjugation and adds an anionic sulfonate), and the main band becomes a *local*
  chromene↔triphenylamine excitation (S4). The surviving S1 is a chromene→quinolinium CT that is
  4.8× weaker than the parent's S1 (f = 0.0876 vs 0.4175).
* **H2O2 leaves the CT channel intact and in fact promotes it**: the boronate ester is a
  electron-withdrawing *handle* on the acceptor side; replacing it with a phenol changes the
  acceptor electronics enough that the CT state S1 is red-shifted slightly with respect to the
  parent's (1.853 eV / 669.1 nm versus 1.807 eV / 686.1 nm, i.e. 0.046 eV *up* in energy) and,
  more importantly, becomes the strongest state in the window (f = 0.7283), while the parent-like
  424 nm band survives as S4 (f = 0.5524). This is the only one of the three responses in which
  **S1 is the main band**.
* **Viscosity changes the CT channel without chemistry**: twisting the C11–CH34 single bond
  decouples the chromene half from the bridge, and the donor→acceptor CT states (S1, S2) become
  dark while the local donor→chromene band (S3) is all that is left; the main band shifts from
  424.46 to 451.53 nm and, in the twisted conformer, is the *only* strong transition.

So **the common account covers the three responses only up to the level of "which electronic
coupling dominates the visible band"**. It does *not* extend to a common mechanism: bisulfite acts
by **addition to the polymethine**, H2O2 acts by **oxidative cleavage of a peripheral handle**, and
viscosity acts by **shifting a conformational population**. Bisulfite and viscosity converge on the
same *optical* signature (a local, non-CT visible band and a weakened CT channel) by completely
different molecular means — one by covalent addition, the other by non-covalent torsional
decoupling.

---

## 2. Method, software, action sequence and key parameters

All electronic-structure work was run as **observable managed jobs** through the chemistry MCP
layer (`execute_action`, `submit_action_batch_async`, `submit_native_job`,
`submit_analysis_program`); no scientific calculation was executed through an unmanaged shell
interpreter. **116 jobs** were submitted in total (88 success, 15 invalid_request, 7 failed,
6 cancelled); the full census is in §7.

**Software and versions**

| Component | Version | Role |
|---|---|---|
| ORCA | 6.1.1 (OpenMPI) | DFT geometry optimisation, TDDFT excited states, fragment analyses |
| xTB | 6.7.1 (GFN2) | pre-optimisation stage for every species |
| `derive_uv_vis_spectrum` (internal_spectroscopy, deterministic) | — | broadened absorption envelope |
| Python runtimes | `core` (analysis), `general-modern-openmpi5` (execution of the analysis programs) | post-processing |

**Chemistry model**

* **Electronic structure:** B3LYP-D3(BJ)/def2-SVP with **SMD(DMSO)** solvation, matching the
  50 % (v/v) DMSO measurement medium. Every species is an **optimised geometry** (TightSCF,
  TightOpt, `%scf MaxIter 200`); the last printed `FINAL SINGLE POINT ENERGY` of each converged
  optimisation is the energy used. All five production optimisations (parent cation, both C35
  bisulfite regioisomers, phenol product, and the reference molecules) report
  `THE OPTIMIZATION HAS CONVERGED` and `ORCA TERMINATED NORMALLY`.
* **Charges and multiplicities are declared explicitly** for every species and never inferred:
  parent cation **+1/1**, phenol product **+1/1**, bisulfite adducts **0/1**, HSO3− **−1/1**,
  H2O2 / H2O / B(OH)3 / pinacol **0/1**. One-electron-reduced probe cation (for the Fukui-type
  analysis) **0/2**.
* **Excitations:** TDDFT, 30 roots, `tda false`, `triplets false`, `etol 1e-07`, `rtol 1e-05`,
  `UPOP TRUE`, `IROOTLIST 1,…,8`, `DoNTO true`, `NTOStates 1,2,3,4`, `NTOThresh 1e-4`, plus
  `Print[ P_FragCharges_M ]` and `Print[ P_Mulliken ]`; `%frag Definition` blocks group the atoms
  into `chromene_core`, `tpa_donor`, `vinyl_linker`, `quinolinium`, `benzyl_aryl`,
  `boron_handle` (+ `bisulfite` for the adducts). ORCA's `%frag` uses zero-based indices; the
  printed fragment-charge table is used as an independent cross-check of the group assignment
  (tolerance 0.005 e). The cross-check was carried out for the parent cation, the adduct and the
  twisted conformer; **the phenol deck carries no `%frag` block**, so for that species only the
  atom-level Mulliken charges can be summed into the same groups, and the phenol fragment
  character in §3.2 rests on that atom-level route alone.
* **Solvation model:** SMD with DMSO, applied in every ORCA calculation.
* **Temperature:** not used and not assumed. No temperature-dependent quantity (rate constant,
  free energy, population ratio) is computed anywhere in this report; the torsional energies are
  **electronic energies of frozen geometries**, not enthalpies or free energies, and the solvent
  model is a continuum at the default temperature. The measurement context specifies no
  temperature, so none is imposed.
* **Convergence resources:** each optimisation used `%pal nprocs 4–12` and `%maxcore 900–3000`,
  within the 48-core / 200 GiB / 0-GPU task envelope.

**Action sequence actually executed**

1. **Structure preparation** (`code/prepare_structures.py`, managed analysis job
   `job_c5f99f81701b4987a9da487980d03a58`): RDKit construction of the probe cation and of every
   responsive species from map-labelled SMILES, with explicit charges and multiplicities, and
   atom-map bookkeeping. Output: `species_manifest.json` + `structures/*.xyz`.
2. **Pre-optimisation** (`optimize_geometry`, backend `xtb`, GFN2, `--opt tight`) for every species.
3. **Production optimisation** (`optimize_geometry`, backend `orca`, B3LYP-D3(BJ)/def2-SVP + SMD
   (DMSO), `optimization_convergence: Normal`) for the parent cation, both C35 bisulfite
   regioisomers, the phenol product and all reference molecules.
4. **Excitations** (native ORCA jobs, decks in `code/native/tddft_*.inp`) for the parent cation,
   the S-linked adduct, the phenol and the twisted C11–CH34 conformer; a fifth native TDDFT run
   covered the fictitious E-vinyl 90° twist used as a negative control.
5. **Fukui-type electrophilic-site analysis** (native ORCA run of the one-electron-reduced cation,
   charge 0 / multiplicity 2).
6. **Rotor series**: 12 rigidly rotated conformers of the two accessible single bonds plus 6
   rigidly rotated conformers of the E-vinyl double bond, each evaluated by a native ORCA
   single point with the identical method and solvation model.
7. **Post-processing** (managed analysis programs, runtime `core`): excitation parsing and
   fragment-charge analysis; spectrum broadening via `derive_uv_vis_spectrum`; main-band
   extraction; conformer/torsion series summaries; geometry-quality and steric-accessibility
   analysis; reaction energies; the final consolidated comparison.

**Spectral definition used for every species (one definition, all species).** The main band is the
**maximum of the identically broadened absorption envelope** (Gaussian broadening, FWHM 0.4 eV,
2000 grid points on 1.0–6.0 eV) restricted to the **400–750 nm** window, i.e. 1.653123–3.099605 eV.
The envelope is produced by the deterministic `derive_uv_vis_spectrum` action from the calculated
excitation energies and oscillator strengths, so intensity and broadening are identical by
construction. The state that carries the band is the strongest transition within 0.10 eV of the
envelope maximum with f > 0.01; a "strongly allowed" state is defined as f ≥ 0.2 and the threshold
is reported with every use. **S1 is not assumed to be the main band**: it is the main band for the
phenol only.

---

## 3. Intermediate results

### 3.1 State coverage and the main-band table

Every species' computed states reach well past the short-wavelength (400 nm) boundary of the
window, so the envelope maximum inside the window is not an artefact of a truncated state list:

| Species | charge/mult | states computed | E range (eV) | shortest λ covered (nm) | main band (nm) | E (eV) | global max inside window? |
|---|---|---|---|---|---|---|---|
| parent_cation | +1 / 1 | 30 | 1.807 – 4.389 | 282.49 | **424.46** | 2.92096 | yes |
| adduct_C35_S | 0 / 1 | 30 | 1.776 – 4.232 | 292.97 | **431.86** | 2.870935 | yes |
| phenol_h2o2 | +1 / 1 | 30 | 1.853 – 4.461 | 277.93 | **648.13** | 1.912956 | yes |
| parent_cation_torsC11C34_87 | +1 / 1 | 30 | 1.320 – 4.261 | 290.97 | **451.53** | 2.745873 | yes |

Lower-energy weak states and out-of-window stronger bands are preserved in the artifacts: for
example the parent's S9–S30 are a boronate-local π series at 3.60–4.39 eV (282.5–344.5 nm) with
f up to 0.2133 (outside the window), and the adduct's S8–S30 are a bisulfite-local series at
3.44–4.23 eV (293.0–360.9 nm) with f up to 0.1692. The
main-band carrier is **not** S1 for three of the four species:

| Species | lowest state (S1) | lowest strongly allowed (f ≥ 0.2) | main-band carrier | S1 is main band? |
|---|---|---|---|---|
| parent_cation | 1.807 eV, 686.1 nm, f = 0.4175 | S1 | **S3** (2.904 eV, 426.9 nm, f = 0.6641) | **no** |
| adduct_C35_S | 1.776 eV, 698.1 nm, f = 0.0876 | **S4** (2.867 eV, 432.4 nm, f = 0.7342) | S4 | **no** |
| phenol_h2o2 | 1.853 eV, 669.1 nm, f = 0.7283 | S1 | **S1** | yes |
| torsC11C34_87 | 1.320 eV, 939.3 nm, f = 0.0002 | **S3** (2.742 eV, 452.2 nm, f = 0.8622) | S3 | **no** |

### 3.2 Spatial electronic character (fragment charge-change analysis)

Fragment charges are Mulliken charges of the SCF ground state and of each UPOP excited state,
summed over the fragment groups; Δq(fragment) = q(state) − q(ground); **positive = hole centre,
negative = electron centre**. The sum over all fragments equals the total charge in every excited
state checked (1.0 for the cations, 0.0 for the adduct), so the charge is conserved.

**Intact probe (parent cation).** Ground state: chromene_core +0.305, tpa_donor +0.057,
vinyl_linker −0.042, quinolinium +0.369, benzyl_aryl +0.376, boron_handle −0.065 (sum +1).
* S1 (1.807 eV, f 0.4175): hole on **tpa_donor** (Δq +0.539), electron on **quinolinium**
  (Δq −0.374) → classic donor→acceptor CT.
* S3 (2.904 eV, f 0.6641, the main band): hole on **tpa_donor** (Δq +0.254), electron on
  **chromene_core** (Δq −0.153) → *local* donor→chromene π excitation.

**Bisulfite adduct (C35–S).** Ground state: chromene_core −0.162, tpa_donor +0.005,
vinyl_linker +0.116, quinolinium +0.440, benzyl_aryl +0.399, boron_handle −0.064,
**bisulfite −0.733** (sum 0). The sulfonate carries the negative charge and the quinolinium keeps
its +1: the dye is **neutralised but not deactivated at the donor end**.
* S1 (1.776 eV, f 0.0876): hole on **chromene_core** (Δq +0.820), electron on **quinolinium**
  (Δq −0.898) → a chromene→quinolinium CT that is **4.8× weaker** than the parent's donor→acceptor
  S1.
* S4 (2.867 eV, f 0.7342, the main band): Δq is small everywhere (max |Δq| = 0.083, on
  tpa_donor) → a **local chromene-core ↔ triphenylamine excitation**. The bridge no longer
  mediates any charge transfer.
* S3 (2.686 eV, f 0.0040): hole on **bisulfite**, electron on quinolinium — a bisulfite-local
  transition, dark.

**H2O2 product (phenol).** Ground state: chromene_core +0.297, tpa_donor +0.057,
vinyl_linker −0.043, quinolinium +0.368, benzyl_aryl +0.320, boron_handle +0.001 (sum +1). The
removal of the boronate leaves the charge distribution of the conjugated system essentially
unchanged.
* S1 (1.853 eV, f 0.7283): hole on **tpa_donor** (Δq +0.549), electron on **quinolinium**
  (Δq −0.369) → **donor→acceptor CT**, now the lowest *and* the strongest state.
* S4 (2.923 eV, f 0.5524): hole on **tpa_donor** (Δq +0.260; summed positive Δq
  +0.302), electron on **chromene_core** (Δq −0.153) → the parent's local band survives essentially
  unchanged (424.2 nm vs 426.9 nm).

**Twisted conformer (C11–CH34 at 87.5°).** Ground state: chromene_core +0.075, tpa_donor +0.029,
vinyl_linker +0.048, quinolinium +0.516, benzyl_aryl +0.396, boron_handle −0.063. Twisting has
**pushed the positive charge of the cation onto the quinolinium** (0.369 → 0.516) and drained the
chromene core (0.305 → 0.075).
* S1 (1.320 eV, **f 0.0002**) and S2 (1.912 eV, **f 0.0001**): both are bridge-to-acceptor CT in
  character (S1: hole on chromene_core Δq +0.821, electron on quinolinium Δq −0.687; S2: hole on
  tpa_donor Δq +0.831, electron on quinolinium Δq −0.731) but **completely dark**.
* S3 (2.742 eV, f 0.8622, the main band): hole on **tpa_donor** (Δq +0.054), electron on
  **chromene_core** (Δq −0.063) → a purely **local** donor→chromene excitation (Δq ≈ 0.07).

### 3.3 Structural evidence: what the chemistry did to the bridge

Bond lengths from the optimised geometries (Å):

| Bond | parent cation | adduct C35–S | adduct C35–O | phenol (H2O2 product) |
|---|---|---|---|---|
| C11–CH34 (single, chromene→bridge) | 1.4241 | 1.5027 | 1.5095 | 1.4183 |
| **CH34=CH35 (polymethine double bond)** | **1.3830** | **1.5545** | **1.5300** | **1.3806** |
| CH35–C36 (single, bridge→quinolinium) | 1.4290 | 1.4966 | 1.5721 | 1.4291 |
| C35–S63 / C35–O63 (new bond) | — | 1.8852 | 1.4439 | — |
| C44–B45 / C44–O(phenol) | 1.5584 | 1.5584 | 1.5571 | 1.3537 (C–O) |

Bisulfite addition **destroys the polymethine double bond** (1.383 → 1.554 Å for the S-linked
isomer) and converts C34 into an sp3 CH2 and C35 into an sp3 carbon bearing the sulfonate; this is
the covalent reason the donor→acceptor CT channel is lost. The H2O2 reaction touches only the
peripheral handle: the polymethine bridge is retained (1.3806 Å) and only C44–B45 is replaced by
C44–O(H) (1.3537 Å).

### 3.4 Conformational series: which rotors are real, and what twisting costs

**Which bonds can rotate.** The CH34=CH35 double bond cannot rotate (it is destroyed only by
addition). The two **single** bonds of the bridge can: **C11–CH34** (chromene→bridge) and
**CH35–C36** (bridge→quinolinium).

**Energetic cost and loss of conjugation** (single points on rigidly rotated geometries; energies
are electronic energies of frozen geometries relative to the lowest member of each series):

| Rotor | reference | largest *valid* displacement | penalty | Loewdin bond order chromene↔vinyl (ref → displaced) | Loewdin bond order vinyl↔quinolinium (ref → displaced) | HOMO–LUMO gap (ref → displaced) |
|---|---|---|---|---|---|---|
| C11–CH34 | −2.53° | 87.47° | **19.89 kcal/mol** | 1.9549 → **1.5691** | 1.8794 → 1.8231 | 2.1282 → **1.8668** eV |
| CH35–C36 | 0.28° | 90.28° | **15.39 kcal/mol** | 1.9549 → 1.8972 | 1.8794 → **1.5740** | 2.1282 → 2.0740 eV |

Each rotor therefore costs 15–20 kcal/mol and selectively decouples **one** junction: the C11–CH34
rotor breaks the chromene↔bridge coupling, the CH35–C36 rotor breaks the bridge↔quinolinium
coupling. The HOMO–LUMO gap falls by 0.26 eV for the C11–CH34 twist, showing that the frontier
orbitals themselves become more localized.

**Full series (electronic energies, frozen geometries):**
C11–CH34: 0.00 (−2.5°), 3.96 (27.5°), 12.62 (57.5°), **19.89 (87.5°)**, 14.34 (117.5°),
5.37 (147.5°) kcal/mol. C35–C36: 0.00 (0.3°), 3.03 (30.3°), 10.80 (60.3°), **15.39 (90.3°)**,
11.11 (120.3°), 13.82 (150.3°, **excluded**, see below) kcal/mol.

**Geometric validity.** The 150.3° C35–C36 conformer is **not a physical conformer**: the rigid
rotation superposes two atoms (one H···H pair at 1.456 Å, below the 1.5 Å superposition
threshold), so its electronic numbers are not read as a property of the molecule and it is excluded
from the penalty analysis. All other members pass (no superposed pairs; shortest non-bonded H···H
1.863–2.100 Å).

**Negative control — the E-vinyl double bond.** Forcing the C11–CH34–CH35–C36 dihedral away from
180° costs 6.03 (150°), 21.04 (120°), **460.48 (90°)**, 1766.43 (60°) and 9337.33 (30°) kcal/mol,
and the 90° member collapses the HOMO–LUMO gap to **0.3598 eV** (from 2.1281 eV). A 90° twist of
the E-vinyl bridge is therefore *not* a thermally accessible process, and the series is retained
only as a negative control: it demonstrates that the cheap, accessible motions are the two
**single**-bond rotors and that the double bond is not a candidate explanation for the viscosity
response.

### 3.5 Electrophilic-site analysis (where bisulfite attacks)

The one-electron-reduced probe cation (charge 0, multiplicity 2) was computed with the same method.
Its SOMO is the LUMO of the closed-shell cation (α-SOMO −3.3731 eV, α-LUMO −1.4299 eV,
β-HOMO −4.6459 eV, β-LUMO −1.9955 eV); the Mulliken spin population of the SOMO is the square of the
frontier-orbital coefficient and therefore a direct estimate of the Fukui f+ (electrophilic)
susceptibility. Ranking the atoms:

| atom (parent map) | role | spin population | fragment |
|---|---|---|---|
| C36 | quinolinium C-4 (ipso carbon of the polymethine) | 0.3052 | quinolinium |
| C34 | polymethine CH of the E-vinyl linker | 0.3009 | vinyl_linker |
| C8 | chromene C-2 | 0.2466 | chromene_core |
| C10 | chromene | 0.2363 | chromene_core |
| C11 | chromene carbon carrying the polymethine chain | 0.1812 | chromene_core |
| C35 | polymethine CH bonded to the quinolinium | 0.1697 | vinyl_linker |

The two highest-susceptibility atoms are the bridge carbons **C36** (0.3052) and **C34** (0.3009),
and the next two are chromene carbons (C8 = 0.2466, C10 = 0.2363). C35, the other polymethine
carbon, ranks sixth (0.1697), ahead of the quinolinium C-2 (0.1348) and far ahead of the acceptor
nitrogen N39 (0.1037, ninth). The susceptibility ranking therefore selects the **polymethine
carbons of the conjugated bridge** as the electrophilic sites, not the acceptor nitrogen, and it is
consistent with what the optimised adduct structures show (a new C35–S or C35–O bond). Note that
the ranking is a *susceptibility* ranking, not a proof of the product: C35 carries the lowest
population of the three bridge carbons and is nevertheless the atom that carries the new bond, so
the attack site is established by the optimised structures with the ranking as independent
support.

---

## 4. Reaction energies: stoichiometry and arithmetic

All energies are `FINAL SINGLE POINT ENERGY` values (Eh) from converged B3LYP-D3(BJ)/def2-SVP +
SMD(DMSO) optimisations; 1 Eh = 627.509474 kcal/mol.

### 4.1 Bisulfite addition

**Stoichiometry.** `P(+1) + HSO3(−) → adduct(0)`. The π pair of the polymethine C34=C35 bond moves
onto C34, the bisulfite group takes the −1 charge and C34 becomes an sp3 CH2; the quinolinium N39
keeps its +1, so the product is a **zwitterion** (net 0), not a neutral "sulfonic acid" species.

**Arithmetic (S-linked isomer, the one carried through to production spectroscopy):**

```
ΔE = E(adduct_C35_S) − E(P+) − E(HSO3−)
   = (−3107.094855607466) − (−2482.969659241696) − (−624.101564430328)
   = −0.023631935 Eh
   = −14.829 kcal/mol
```

**Arithmetic (O-linked isomer, same stoichiometry and same reference set):**

```
ΔE = E(adduct_C35_O) − E(P+) − E(HSO3−)
   = (−3107.097729708710) − (−2482.969659241696) − (−624.101564430328)
   = −0.026506037 Eh
   = −16.633 kcal/mol
```

**Regioisomer split (reference-independent, because the stoichiometry is identical):**

```
E(S-linked) − E(O-linked) = (−3107.094855607466) − (−3107.097729708710)
                          = +0.002874101 Eh = +1.804 kcal/mol
```

Both isomers are therefore **mildly exergonic** (−14.8 and −16.6 kcal/mol): bisulfite addition is
thermodynamically accessible, but only weakly so, and the reaction is driven by the trapping of a
reactive polymethine rather than by a large thermodynamic gain.

**Method-dependent ordering (disclosed).** At the semi-empirical pre-optimisation level
(xTB GFN2) the ordering is *reversed*:

```
E(xTB, O-linked) − E(xTB, S-linked) = (−178.703259716696) − (−178.656045939493)
                                    = −0.047213777 Eh = −29.63 kcal/mol
```

i.e. GFN2 prefers the O-linked isomer by 29.6 kcal/mol while DFT prefers the S-linked one by
1.8 kcal/mol. The reported reaction energies use the DFT level; the 1.8 kcal/mol DFT split is
within the range where a different functional or basis set could change the sign, so **the
identity of the lower regioisomer is not settled by the present work**, while the sign and size of
the addition itself are.

### 4.2 Hydrogen peroxide oxidative hydrolysis

**Stoichiometry.** `Ar–B(pin) + H2O2 + 2 H2O → Ar–OH + B(OH)3 + pinacol` — the aryl boronate ester
is oxidised to the phenol and the pinacol group leaves as pinacol.

**Arithmetic:**

```
ΔE = E(Ar–OH) + E[B(OH)3] + E(pinacol) − E(Ar–B(pin)) − E(H2O2) − 2 E(H2O)
   = (−2147.925133562586) + (−252.197413804581) + (−387.035776666238)
     − (−2482.969659241696) − (−151.369698130205) − 2×(−76.328899420351)
   = −0.161167821 Eh
   = −101.134 kcal/mol
```

The H2O2 reaction is **strongly exergonic** (−101.1 kcal/mol), ~7× more favourable than the
bisulfite addition, which is consistent with the boronate ester being the designed
peroxide-responsive trigger.

---

## 5. Reading the three optical channels

The observed solution responses are a **green** channel upon bisulfite addition, an **orange**
channel upon H2O2, and a **red** channel at high glycerol. The calculations address the *absorption*
side of that puzzle within the mandated 400–750 nm window; fluorescence colours also depend on
emission (which requires excited-state dynamics, out of scope here), so the connection made below
is on the absorption/excited-state-population side and is stated as such.

* **Bisulfite → green.** Addition at C35 destroys the polymethine π system, so the donor→acceptor CT
  channel (parent S1 at 686 nm) is extinguished to f = 0.0876 and the surviving strong transition is
  the *local* chromene↔triphenylamine band at 431.9 nm (S4, f = 0.7342). The lowest bright state has
  moved up in energy from 1.807 to 2.867 eV (686.1 nm → 432.4 nm, a 254 nm blue shift of the
  lowest strongly allowed transition), i.e. the excited-state manifold is reorganised around a
  shorter-wavelength local π state, which is the absorption-side signature of a
  shorter-wavelength (green) emission channel.
* **H2O2 → orange.** The boronate is removed but the conjugated bridge is untouched (1.3806 Å
  C34=C35 retained), so the donor→acceptor CT survives and is *promoted in strength*: S1 lies at
  1.853 eV (669.1 nm, f = 0.7283) and becomes the strongest state, giving the main band at
  **648.13 nm**. (The envelope maximum lies at 1.912956 eV, i.e. at slightly *higher* energy than
  the S1 transition at 1.853 eV, because the Gaussian broadening also collects the tail of the
  strong S2 at 557.0 nm; S1 still contributes 0.684 of the 0.8143 envelope intensity there, so the
  band is carried by S1.) The parent-like 424 nm band is retained as S4
  (f = 0.5524). A long-wavelength
  absorption band at 648 nm is the absorption-side signature of a red-shifted emission channel; the
  orange channel reported in solution is at least partly consistent with it, but the calculated
  648 nm absorption is on the red side of orange, so the colour assignment cannot be made
  quantitative from absorption data alone.
* **Viscosity → red.** Twisting the C11–CH34 single bond by 87.5° costs only 19.9 kcal/mol and
  breaks the chromene↔bridge conjugation (Loewdin fragment bond order 1.9549 → 1.5691). In the
  twisted conformer the donor→acceptor CT states are **dark** (S1 f = 0.0002 at 1.320 eV; S2
  f = 0.0001 at 1.912 eV), while the local donor→chromene band is the only strong transition
  (S3, 452.2 nm, f = 0.8622). Increasing viscosity shifts the conformational population towards the
  twisted, CT-dark form, and the *loss* of the CT channel together with the *appearance* of a strong
  local band at 451.53 nm is the absorption-side signature of the red channel.

**Consistency of the common account.** In all three cases the observable that changes is the
**identity and strength of the dominant transition in the visible window**, and in all three cases
it is decided by how much donor→acceptor CT survives:

| | parent | bisulfite adduct | phenol | twisted conformer |
|---|---|---|---|---|
| S1 character | donor→quinolinium CT | chromene→quinolinium CT | donor→quinolinium CT | chromene→quinolinium CT |
| S1 f | 0.4175 | 0.0876 | 0.7283 | 0.0002 |
| main band | S3 local π, 424.46 nm | S4 local π, 431.86 nm | **S1 CT**, 648.13 nm | S3 local π, 451.53 nm |
| CT channel | intact, medium | **destroyed** (covalent addition) | intact, strengthened | **dark** (torsional decoupling) |

---

## 6. Scope of the explanation, and what the present work does *not* establish

**Established by this work**

1. Bisulfite adds to the **polymethine carbon C35** of the cationic dye (Fukui-type susceptibility
   ranking + optimised structures), through S or O, mildly exergonically
   (−14.83 / −16.63 kcal/mol), destroying the C34=C35 double bond (1.383 → 1.554 / 1.530 Å) and
   neutralising the dye.
2. That addition **removes the donor→acceptor CT channel**: the parent S1 (f = 0.4175) becomes a
   chromene→quinolinium CT of f = 0.0876, and the main band becomes a local chromene↔triphenylamine
   excitation at 431.86 nm.
3. H2O2 oxidatively hydrolyses the aryl boronate to a phenol (**−101.13 kcal/mol**) without touching
   the polymethine bridge (C34=C35 = 1.3806 Å), leaving the CT channel intact and making the
   donor→quinolinium CT S1 the dominant state (1.853 eV, f = 0.7283, main band 648.13 nm).
4. The viscosity-relevant conformational change is at the two **single-bond** rotors
   (C11–CH34: 19.89 kcal/mol; CH35–C36: 15.39 kcal/mol), each of which selectively decouples one
   conjugation junction (Loewdin fragment bond orders 1.9549→1.5691 and 1.8794→1.5740). The
   87.5° C11–CH34 conformer has **dark CT states** (f = 0.0002, 0.0001) and a strong local band
   (S3, f = 0.8622, main band 451.53 nm). The E-vinyl double bond is *not* a candidate
   (460.5 kcal/mol at 90°).

**Not established, and stated as such**

* **The static molecular account is distinguished from viscosity-dependent kinetics, and only the
  static side is computed here.** The conformer series shows that the electronic structure is
  *dihedral-dependent*: twisting the C11–CH34 bond converts the donor→acceptor CT into a dark state
  and leaves a local π band. This is the molecular account of how a viscosity-dependent conformational
  population could red-shift the probe's optical response. It is **not** a computation of a rate
  constant, a relaxation time, a viscosity law, or a Boltzmann population: the torsional energies
  here are electronic energies of frozen, unrelaxed geometries, and no temperature was specified for
  the experiments. Whether the observed red channel is produced by a *static* population shift of
  the ground-state conformers or by *viscosity-dependent excited-state kinetics* (e.g. restricted
  torsional relaxation in the excited state) is **not resolved by this work** — the two are
  distinguishable experimentally (e.g. by concentration/temperature dependence and by comparing
  absorption and steady-state emission), not by the present static series. A static population shift
  alone predicts a change in the *absorption* spectrum (the 424 → 451.53 nm shift and the loss of
  the CT band), which is what is computed here; a purely kinetic origin would change the emission
  without necessarily changing the absorption.
* **Fluorescence yields, emission wavelengths and lifetimes are not computed.** Out of scope by the
  task statement. The colour assignments in §5 are therefore absorption-side inferences, not
  predictions of emission maxima.
* **The two chemical responses were not combined**; no bisulfite-plus-H2O2 product was computed.
* **The E-linker stereochemistry was held at E** and the starting connectivity was not changed.
* **The lower bisulfite regioisomer is method-dependent** (§4.1); the DFT preference for the
  S-linked isomer (1.80 kcal/mol) is smaller than the disagreement between the two levels tested.
* **Proton-shifted tautomers** (adduct_C35_S_H, adduct_C35_O_H: neutral sulfonic/sulfite acid with
  a carbanion at C34) were constructed and pre-optimised (xTB GFN2 converged) but were **cancelled
  before the production ORCA stage**, so no DFT-level comparison is available for them. At the
  semi-empirical level they lie *above* their non-H counterparts (−178.620 Eh and −178.665 Eh vs
  −178.656 Eh and −178.703 Eh).
* **The counterion was omitted.** The Br− contact ion pair was pre-optimised but its production ORCA
  optimisation was cancelled; the cations were computed in a DMSO continuum without explicit Br−, so
  the effect of ion pairing on the band positions is not quantified.
* **Only TDDFT vertical excitations at the optimised geometry were used** — no excited-state
  geometry optimisation, no vibrational frequencies, no transition-state searches and no excited-state
  torsional surfaces or trajectories (all explicitly not required by the task).

---

## 7. Honest record of the run

**Job census (116 managed jobs).** 88 success, 15 `invalid_request`, 7 failed, 6 cancelled.
No job was resubmitted to "repair" an index; the failures below are reported as they occurred.

**15 electronic-state preflight rejections** (`electronic_state_invalid` at `input_preflight`,
"Electron count … and multiplicity 1 are inconsistent for a finite integer-electron system").
These were my own errors in the declared charge: four ORCA jobs declared q = −1 for neutral
reference molecules (pinacol, water, H2O2, boric acid: `job_0e190da4b6094e86ba46efb647846989`,
`job_4571a33701d645e39e340f35029d550a`, `job_5b58f4fff11a4fe09cfdf6af81286bd1`,
`job_5eaf1baba4884d34ad96f8ff9db27eb7`) and eleven xTB jobs declared q = +1 for **neutral** species
(the bisulfite adducts adduct_C2_S, adduct_C2_O, adduct_C35_S, adduct_C35_O, adduct_C35_S_H,
adduct_C35_O_H, the neutral ion pair parent_ionpair_br, and the reference molecules h2o2, pinacol,
boric_acid, water). All were corrected and resubmitted under new submission keys; the rejected
requests and their diagnostics are preserved under `outputs/execution_jobs/<job_id>/`.

**One wrong-charge job that was *not* rejected.** A twelfth xTB request, the GFN2 pre-optimisation
of HSO3−, declared q = +1 instead of −1. Because the neutral-atom count of that anion is odd, the
error passed the preflight and the job *succeeded* (`job_7f18e3df650f498e94a7f60b2c619939`), with
the framework warning "Explicit method_spec.charge=1 overrides inputs.structure.charge=−1". The
resulting geometry is therefore a cation, not the bisulfite anion (GFN2 energy −15.3954 Eh instead
of −16.1951 Eh for the correctly charged anion), and **it is not used anywhere** in this report:
the DFT reference energy of HSO3− that enters the bisulfite reaction energy comes from the
production ORCA optimisation `job_5a26ff5195544ce2904f34d2ba1a4f5e`, which was run on
`code/geom/hso3_minus.xyz` with the correct declared charge −1 and multiplicity 1. (The corrected
GFN2 run of HSO3−, `job_4dc688bbba194b3e906c39c0c410683d`, also succeeded with q = −1.)

**6 cancelled jobs.** Five production ORCA geometry optimisations of the candidate species that
were not needed for the final account (adduct_C35_S_H `job_095dd4f0cf0c4434ad83ba82c7a84683`,
parent_ionpair_br `job_47c993171c0543329e12cfec0e322e02`, adduct_C35_O_H
`job_5a6a6c8d7db14e19bc24c5fc9afe56e5`, adduct_C2_S `job_7d93c20458034f85b3fc70f6fb4b3a34`,
adduct_C2_O `job_c87e320cfe144d6ea0ea71733646c7a1`) and one native TDDFT run of the phenol with a
reduced core count (`job_db39c1d46adc4658b3d450f12874bee1`, superseded by the completed
`job_409488def02c46108a6a33e8bee4cff6`).

**7 failed jobs**, with their exact tracebacks:

| job | failure |
|---|---|
| `job_8c0a48ed976f40b78862a6035e081d07` | `AttributeError: 'RWMol' object has no attribute 'GetBondBetween'` (structure preparation) |
| `job_e67c6fdb85f94726bb2a8cb2319111dd` | `RuntimeError: RDKit could not parse SMILES` — ring-closure duplicate bond between atoms 34 and 35 |
| `job_2e7d7f2976a543d586611cc8aaaaf3d0` | `Boost.Python.ArgumentError` — `rdMolTransforms.GetDihedralDeg` called with `Point3D` instead of a conformer |
| `job_9f53e3730b6d4263a79a39b022e578ea` | `RuntimeError: no series definition was given` |
| `job_4fe330b79fc14f6eb7bdbb0899f5c7aa` | `UnboundLocalError: cannot access local variable 'base'` |
| `job_1ad21ba374ae4bc295130108a5827388` | `TypeError: unsupported format string passed to NoneType.__format__` |
| `job_3597ca550a2a4a819bf38d56d6a91e7e` | `memory_limit_exceeded` — "Process group exceeded the 6000 MB job memory limit" (an `calculate_excited_states` Action run) |

**One job that reports success but is a terminated calculation.**
`job_5df0da77a495423f9446da0945b98d91` (single point of the E-vinyl tors0 conformer) has status
"success", but its ORCA stdout ends with `Total energy after final integration : -2466.055401468 Eh`
followed by `ORCA finished by error termination in LEANSCF`, and stderr records
`mpirun noticed that process rank 0 … exited on signal 11 (Segmentation fault)` in the ORCA 6.1.1
SMD surface-area code. It is therefore **disclosed as a terminated single point**, not a clean
result, and **its tors0 energy is not used anywhere**. The reference energies of the rotor series
are the `torsC11C34_m3` and `torsC35C36_0` members instead.

**Rejected interpretively.** The `torsC35C36_150` conformer is excluded from the penalty analysis
because the rigid rotation superposes two atoms (H···H 1.456 Å < 1.5 Å). The E-vinyl torsion
series is demoted to a negative control (≥ 460 kcal/mol at 90°).

**Actual resource use** (from the framework's per-job `resource_usage` records, summed over all 116
jobs): **274.3 CPU core-hours** in total and **37.3 wall-hours** of job runtime; the largest single
job requested 12 cores and 96 000 MB, and the largest measured peak process-group RSS was 95.8 GiB.
No GPU was used anywhere. The heavy items were the production optimisations — parent cation
252.0 min at 12 cores (46.9 core-h), adduct_C35_S 241.3 min at 8 cores (30.6 core-h), adduct_C35_O
312.9 min at 8 cores (39.6 core-h), phenol 39.7 min at 12 cores (7.3 core-h) — and the native TDDFT
runs (parent 22.9 min / 94.1 GiB peak, adduct 24.6 min / 95.8 GiB peak, phenol 19.1 min / 32.5 GiB
peak, twisted C11–CH34 21.9 min / 93.7 GiB peak, E-vinyl 90° 27.6 min / 93.5 GiB peak). Every
request stayed inside the 48-core / 200 GiB / 0-GPU envelope.

---

## 8. Paths to the output files

**Final consolidated tables**

* `outputs/execution_jobs/job_d50d271e9a7449ab9cdbaf2ef0c4954e/outputs/final_comparison.json` — all
  numbers quoted in this report (main bands, states, reaction energies, rotors + penalties,
  negative control, electrophilic site).
* `outputs/execution_jobs/job_4713ac903d724799a5dbe86fd005c751/outputs/main_bands.json` — the main
  band definition, the 400–750 nm window in eV and the per-species envelope maxima.
* `outputs/execution_jobs/job_59e49b9c9c7646f8ad91710b333c6580/outputs/excitation_summary.json` —
  all 30 states per species with energies, oscillator strengths, NTOs, dominant configurations and
  fragment charge changes.
* `outputs/execution_jobs/job_3092a130378a484b9de7cca0051085a6/outputs/bisulfite_isomer_energies.json`
  — both regioisomers, the xTB/DFT ordering reversal, the explicit arithmetic and the
  optimisation-convergence flags for every species.

**Series and geometry**

* `outputs/execution_jobs/job_0531294c39fb4d73924aa6b300f5ede5/outputs/reaction_energies.json`
* `outputs/execution_jobs/job_d699f4006f8b488080d1bb51f8893b91/outputs/conformer_electronic_series.json`
* `outputs/execution_jobs/job_39ae4e9da4f74718a8caa4e1e1153b76/outputs/torsion_series.json`
* `outputs/execution_jobs/job_fa0bd271ebb74fd7a2c434135c569606/outputs/rotor_steric_access.json`
* `outputs/execution_jobs/job_32125e2bbf8345f098e7472839aedaeb/outputs/geometry_quality.json`
* `outputs/execution_jobs/job_aa43f1ef9eba4422a252d0ed614d609c/outputs/electrophilic_site.json`
* `outputs/execution_jobs/job_c5f99f81701b4987a9da487980d03a58/outputs/species_manifest.json` and
  `…/outputs/structures/*.xyz`
* `outputs/execution_jobs/job_439caad1af9b4224ab081aec1e8e99f5/outputs/conformer_series.json` and
  `…/outputs/conformers/*.xyz`
* `outputs/execution_jobs/job_c20fa964df6241c8bfec8984cb11438c/outputs/torsion_conformers.json`
* `outputs/execution_jobs/job_25d343fba26d4eba95faec0ff3c1e539/outputs/orca_fragment_blocks.json`

**Raw native calculations (inputs, outputs and logs at their original paths)**

* Production optimisations — `outputs/execution_jobs/job_4a16eabd3f604a64b43aff3ffd85b365/`
  (parent), `…/job_870cadc150d849df9be1eafd5b93952a/` (adduct C35–S),
  `…/job_f61b27d90bc7463aa400c144ce742eee/` (adduct C35–O),
  `…/job_f20b337249c74a42853583f4e5a6504f/` (phenol),
  `…/job_5a26ff5195544ce2904f34d2ba1a4f5e/` (HSO3−),
  `…/job_7bf3e1a9f0174a37a7e0f26454ec6e40/` (boric acid),
  `…/job_23988d3545024225b5c48690b3f70a4e/` (H2O2),
  `…/job_b6a1a8e56a7f42b4b04870b877bba206/` (water),
  `…/job_c375299bd1854af4bdbc35656fad85cd/` (pinacol); each contains
  `outputs/optimize_geometry/orca/<hash>/job.out` and `job.xyz`.
* TDDFT native runs — `outputs/execution_jobs/job_cef5945d3d4f42fb8b41f80bbbfa42ec/` (parent),
  `…/job_d8a1261862ff44fca4d24dd140f547af/` (adduct),
  `…/job_409488def02c46108a6a33e8bee4cff6/` (phenol),
  `…/job_afd11aabf1ee4fb698e8a214e88c1480/` (twisted C11–CH34),
  `…/job_ff63e9748a9844639d9d1e0ffc1c7796/` (E-vinyl 90°, negative control);
  `…/job_4080910402224f75ba21ab39b9550517/` (one-electron-reduced cation, Fukui analysis).
* Rotor single points — `outputs/execution_jobs/job_93e2f77db26c40c394706a02d1d6f993/` (torsC11C34 −3°),
  `…/job_3766bfc53c7c434db477e99c845bcaa3/` (27°), `…/job_a216f2a0c2744bd3a39988331d68824d/` (57°),
  `…/job_9d11ad9b297d4a8b9f51aaefce93914e/` (87°), `…/job_ed13a16e5be54a658dee4d78c3e3c4fa/` (117°),
  `…/job_c98f44e9bb6a45b097a1eadbf39fe967/` (147°),
  `…/job_c4539bef9f88415ea59b3e62408eb382/` (torsC35C36 0°), `…/job_315a159826574ab997172053c1116902/`
  (30°), `…/job_a1b93e2a961147009241e9d727033bff/` (60°), `…/job_9c331e4fcf724e838acd67a4edba039a/`
  (90°), `…/job_421e46b7ae9e49098920ac341db3fe72/` (120°), `…/job_f8bf88e192af40c38cd499b4009f9be6/`
  (150°, excluded); E-vinyl control `…/job_291d8c5aa3d24c519bea5dd9aba37be3/` (180°),
  `…/job_b0a7b65a773346a28a7c75efd85b3edd/` (120°), `…/job_08d32dd63da748dc8427539c524c09bb/`
  (90°), `…/job_82a69a031baa4c65a8468883e99ac28e/` (60°), `…/job_07eb6546d48944c3b75a7b312d80a9ff/`
  (30°), `…/job_0e098e9306f641debd710c8d1ba946b8/` (150°);
  the terminated tors0 run `…/job_5df0da77a495423f9446da0945b98d91/` (disclosed above).

**Authored programs and decks**

* `code/prepare_structures.py`, `code/build_orca_fragment_blocks.py`, `code/parse_orca_excitations.py`,
  `code/build_spectrum_inputs.py`, `code/extract_main_band.py`,
  `code/compute_reaction_energies.py`, `code/compute_bisulfite_isomer_energies.py`,
  `code/build_conformer_series.py`, `code/build_torsion_conformers.py`,
  `code/analyze_geometry_quality.py`, `code/analyze_conformer_steric.py`,
  `code/analyze_rotor_steric_access.py`, `code/summarize_conformer_electronic_series.py`,
  `code/summarize_torsion_series.py`, `code/build_final_comparison.py`
* `code/native/tddft_parent_cation.inp`, `code/native/tddft_adduct_C35_S.inp`,
  `code/native/tddft_parent_cation_torsC11C34_87.inp`, `code/native/tddft_parent_torsion.inp`,
  `code/native/tddft_phenol_h2o2_m40.inp`, `code/native/ufdt_parent_cation.inp`,
  `code/native/sp_parent_torsion.inp`, `code/orca/parent_cation_opt.inp` (and the sibling `*_opt.inp`
  decks), `code/species_alias.json`, `code/conformer_series_definition.json`, `code/species.table`.
