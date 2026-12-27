# SiN + isoprene -> C5H7NSi (ring target) + H : formation mechanism at 25 kJ/mol collision energy

**Paper id:** `paper_9455a82229de2427`  **Category:** `reaction_mechanism_selectivity`  **Mode:** autonomous research

---

## 1. Direct answer

**The specified silicon-nitrogen ring target is energetically compatible with the observed channel, but the mechanism that forms it is not accessible at the supplied collision energy.**

* **Channel reaction energy (0 K E0, common separated-reactant reference):**
  **-179.6 kJ/mol** for the s-cis isoprene reference and **-167.3 kJ/mol** for the s-trans reference.
  Both lie inside the supplied measured interval **-162 +/- 27 kJ/mol** (i.e. [-189, -135] kJ/mol).
  The same quantity evaluated with the product channel as one 15-atom supermolecule is **-180.1 kJ/mol**,
  i.e. **0.53 kJ/mol** away from the separated-fragment sum.
* **Mechanism:** a connected stationary-point route exists:
  `separated SiN + isoprene` -> entrance complex **EC** (-53.5 kJ/mol electronic) -> ring-closed 1,4-addition
  intermediate **D2** (-224.7) -> 1,2-H-shifted intermediate **D3** (-338.3) -> **target + separated H**
  (-169.4), all relative to the separated reactants (s-cis reference). Five of its elementary steps are now
  **converged** native CI-NEB paths with independently verified reaction modes (ring closure, 1,2-H shift,
  C3 -> Si hydrogen transfer and the two H-atom releases).
* **But the elementary steps that would have to be crossed are far above the collision energy:**
  * ring closure **Si-C3 + N-C6 formation** (EC -> D2): converged native CI-NEB climbing image, electronic
    barrier **43.5 kJ/mol (10.4 kcal/mol)** above EC; the transition state itself lies 10.0 kJ/mol *below* the
    separated reactants. This is the **only** elementary step of the mechanism that is within reach of the
    collision energy, so the heavy-atom skeleton of the target ring can in principle be built;
  * 1,2-H shift **C6-H14 -> N** (D2 -> D3): converged native CI-NEB climbing image, electronic barrier
    **164.2 kJ/mol (39.2 kcal/mol)** above D2;
  * H-atom loss **C3-H7 -> H** (D3 -> target + H): converged native CI-NEB climbing image, electronic barrier
    **170.0 kJ/mol (40.6 kcal/mol)** above D3; the transition state lies only **0.68 kJ/mol above the product
    channel** while D3 itself lies **169 kJ/mol below it**;
  * the same H-atom release out of the Si-H branch M2 is **200.9 kJ/mol (48.0 kcal/mol)**, so it is no
    cheaper.
  * The supplied collision energy is **25 +/- 1 kJ/mol**. It can supply the ring closure but neither of the
    two deep-well barriers.
* **The entrance is barrierless in the sampled domain:** two further completed ten-step relaxed constrained
  scans show that the approach of the separated reactants to EC never rises above the separated-reactant level
  (highest point 34.4 kJ/mol *below* it) and that the closure of the N-C6 bond has a maximum of only
  **+5.7 kJ/mol** above EC before falling monotonically onto the ring-closed minimum D2. These are constrained
  profiles, not converged minimum-energy paths, and are reported as such.
* **Where the departing hydrogen actually goes (important mechanistic detail):** it is *not* released directly
  from C3. A completed ten-step relaxed scan of the C3-H7 distance and a **converged** native CI-NEB path
  D3 -> M2 both show that the hydrogen is first handed from C3 to Si (Si-H7 1.48-1.52 A at the scan minimum,
  which lies 4.27 kJ/mol above the optimized Si-H intermediate M2; the transfer has its own transition state,
  **95.5 kJ/mol** above D3, whose single imaginary mode at -953.34 cm-1 is exactly that transfer), and only
  leaves the Si centre afterwards. D3 and M2 are therefore **one connected basin**, and the two converged
  H-atom-release paths (170.0 kJ/mol out of D3, 200.9 kJ/mol out of M2) are two exits from it, of which the
  direct release out of D3 is the cheaper one.
* **Therefore:** the target + H channel is *thermodynamically* compatible with the measurement but
  *kinetically inaccessible* along the computed mechanism at 25 kJ/mol. The observed channel either proceeds
  on a route not sampled here, or the supplied target is not the product the measurement actually selected.
  As the supplied observations themselves state, the measured composition and energy do not uniquely identify
  the ring, so the energetic compatibility is not a product assignment.

---

## 2. Reaction inventory, atom and hydrogen correspondence

The full system is 15 atoms and 59 electrons, including the departing hydrogen.

**Canonical global 15-atom index** (identical in every structure of this study, so every hydrogen can be
tracked continuously along every path):

| idx | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9-11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| atom | Si | N | C3 | C4 | Cm | C5 | C6 | H_depart | H(C3) | H(Cm) | H(C5) | H(C6) | H(N) |

**Reactant -> product correspondence**

| supplied object | atoms | becomes |
|---|---|---|
| SiN (neutral doublet) | Si, N | Si(0), N(1) of the ring (Si-N retained, 1.782 A) |
| isoprene I1 (=C3) | C3(2) | target C3 (Si-C3 1.836 A, C3=C4 1.375 A) |
| isoprene I2 (=C4) | C4(3) | target C4 (methyl-bearing, C4-Cm 1.508 A) |
| isoprene Cm | Cm(4) | target C7 (methyl) |
| isoprene I3 (=C5) | C5(5) | target C5 (C5=C6 1.362 A) |
| isoprene I4 (=C6) | C6(6) | target C6 (N-C6 1.357 A) |
| isoprene H on I1 | H7, H8 | **H7 departs** as the free H atom; H8 stays on C3 |
| isoprene H on I4 | H13, H14 | H13 stays on C6; **H14 migrates to N** (N-H 1.011 A) |
| isoprene H on I3, Cm | H12, H9-H11 | unchanged (C5-H 1.082 A, Cm-H 1.089-1.094 A) |
| H atom (neutral doublet) | - | the departing atom of the observed channel |

**Hydrogen inventory (all eight isoprene hydrogens accounted for):** one departure (H7 from C3) plus exactly
one migration (H14 from C6 onto N); six hydrogens stay in place. This follows from the constitution of the
supplied target graph and is confirmed image-by-image along every computed path
(`outputs/path_analysis.json`, `outputs/neb_path_analysis.json`, `outputs/neb_band_profiles.json`,
`outputs/scan_profiles.json`): H7 stays on C3 and H14 stays on C6 along every image of the entrance and
ring-closure connection, H14 moves from C6 to N exactly once (in the converged D2 -> D3 climbing image and in
its -1680.58 cm-1 reaction mode), and H7 leaves C3 only in the H-atom release steps, after being handed to Si in
the C3 -> Si transfer.

**Energy definitions used (kept strictly separate):**

* `E0` = electronic energy + **harmonic** zero-point vibrational energy of a *stationary* species (0 K, no
  thermal, rotational or translational contribution, no spin or BSSE correction). Reference: the common
  separated-reactant reference `E0(SiN doublet) + E0(isoprene singlet)`.
* `E` = ORCA **electronic** energy only, used for the minimum-energy paths and for the transition states.
  Paths are not stationary points and no ZPE is added to them; these numbers are never mixed with the E0 table.
* The measured channel reaction energy is a collision-derived quantity, **not** a solution free energy, and
  is used only as an interval for comparison.

---

## 3. Stoichiometric expression and arithmetic of the reaction energy

Channel: `SiN + C5H8 -> C5H7NSi + H` (15 atoms, 59 electrons).

Separated-fragment definition, s-cis isoprene:

```
dE0 = [ E0(target C5H7NSi) + E0(H atom) ] - [ E0(SiN) + E0(isoprene s-cis) ]

E0(target)   = -538.918455351763 Eh  (electronic) + 0.11137912 Eh (ZPE) = -538.807076231763 Eh
E0(H atom)   =  -0.498764040301 Eh  (electronic) + 0.00000000 Eh (ZPE) =  -0.498764040301 Eh
E0(SiN)      = -344.090338177942 Eh  (electronic) + 0.00268445 Eh (ZPE) = -344.087653727942 Eh
E0(isoprene) = -195.262555979927 Eh  (electronic) + 0.11278742 Eh (ZPE) = -195.149768559927 Eh

dE0 = (-538.807076231763 + -0.498764040301) - (-344.087653727942 + -195.149768559927) Eh
    = (-539.305840272064) - (-539.237422287869) Eh
    = -0.068417984195 Eh
    = -0.068417984195 x 2625.4996394799 kJ/mol
    = -179.63 kJ/mol        ( = -42.93 kcal/mol )
```

Supermolecular cross-check of the same channel (15-atom target + H complex, H 8.0 A from C3):

```
dE0(complex) = [ -539.417423124398 + 0.11142030 ] - [ -539.237422287869 ] Eh
             = -180.06 kJ/mol
fragment additivity error (complex - separated) = -0.53 kJ/mol
```

s-trans isoprene reference (same expression with `E0(isoprene s-trans) = -195.154463719244 Eh`):
`dE0 = -167.30 kJ/mol`; supermolecular check `-167.73 kJ/mol`.

Comparison with the measurement: `-179.6` and `-167.3` kJ/mol are both inside `[-189, -135]` kJ/mol.

Machine-readable source: `outputs/execution_jobs/job_38e7bbcabe5240a98321fc32d63199b8/outputs/energy_table.json`
(field `channel_arithmetic`, which also stores the arithmetic string),
tabulated in `.../outputs/energy_table.csv`, assembled with the saddle points and paths in
`outputs/mechanism_summary.json`.

---

## 4. Action sequence, software backend, chemistry method, parameters

| stage | layer | software / Action | method / model | key parameters |
|---|---|---|---|---|
| reactant & target states | predefined Actions + native ORCA | ORCA 6.1.1 (`optimize_geometry`, `calculate_energy`, backend `orca`) | B3LYP-D3BJ/def2-TZVP | `TightSCF`, `Grid4`, `TightOpt`, `Opt Freq`; charge/multplicity declared per species (SiN 0/2, isoprene 0/1, H 0/2, target 0/1) |
| product channel | native ORCA | ORCA 6.1.1 | B3LYP-D3BJ/def2-TZVP | 15-atom target+H complex, single point + analytic Freq |
| intermediates EC, D2, D3, M2 | native ORCA | ORCA 6.1.1 | B3LYP-D3BJ/def2-TZVP | `TightOpt` + analytic Freq, 0 imaginary modes each |
| alternative branches M1, S1+H, S2+H | native ORCA | ORCA 6.1.1 | B3LYP-D3BJ/def2-TZVP | `TightOpt` from seeds built by managed analysis programs |
| reaction paths | native ORCA | ORCA 6.1.1 CI-NEB | B3LYP-D3BJ/def2-TZVP | `! NEB-CI`, `NImages 5` (4 for reactants->EC), `Interpolation IDPP`, `Opt_Method FIRE`, `CI true`, `Energy_Weighted true`, `SpringConst 0.02 / 0.1`, `MaxIter 250-400` |
| saddle-point verification | native ORCA | ORCA 6.1.1 `NumFreq` | B3LYP-D3BJ/def2-TZVP | `TightSCF`, exact Hessian at the converged climbing image |
| constrained profiles | native ORCA | ORCA 6.1.1 `%geom Scan` | B3LYP-D3BJ/def2-TZVP | `B i j = v1, v2, 10` on C3-H7 (from D3), N-C6 (from EC) and Si-C3 (from the separated reactants); all other coordinates relaxed; electronic energies only, no ZPE |
| first-pass connectivity | predefined Action | `search_reaction_path`, backend `pysisyphus` 1.0.0 | xTB GFN2, charge 0, multiplicity 2 | neb/idpp/fire; **all four runs returned `partial_success` (not converged)** |
| data reduction | programmable layer | `submit_analysis_program`, runtime `core`, `researchchem_job.JobContext` | pure-python parsing of the managed ORCA outputs | programs under `code/`, declared inputs and outputs |

**Temperature:** all calculations are 0 K electronic-structure calculations; no thermal, rotational or
translational contributions are added. The only temperature-like quantity in the whole study is the
experimental collision energy of the crossed-beam experiment (25 +/- 1 kJ/mol), which is a kinetic
criterion, not a thermodynamic condition.

**Parallelism / resources:** ORCA jobs used 4-7 MPI processes each (`%pal nprocs`), `%maxcore 900-2500 MB`;
all jobs ran inside the evaluator-controlled budget of 48 CPU cores and 204800 MiB.

---

## 5. Results

### 5.1 Stationary points on the common separated-reactant reference (s-cis isoprene)

| species | dE (electronic) | dE0 | character |
|---|---|---|---|
| entrance complex EC | -53.50 kJ/mol | -50.09 kJ/mol | minimum, 0 imag. (Si-C3 2.561, N-C6 3.424) |
| ring-closed D2 (1,4-addition) | -224.67 | -214.59 | minimum, 0 imag. (Si-C3 1.992, N-C6 1.405, H7 on C3) |
| 1,2-H-shifted D3 | -338.25 | -326.84 | minimum, 0 imag. (N-H14 1.011, C5=C6 1.395) |
| ring-closed Si-H M2 | -369.73 | -362.10 | minimum, 0 imag. (Si-H7 1.502, N-H14 1.008) |
| **target + separated H** | **-169.42** | **-179.63** | product channel |

(s-trans reference: EC -40.03, D2 -211.20, D3 -324.78, M2 -356.25, product channel -155.95 kJ/mol.)

### 5.2 Converged native CI-NEB saddle points

| step | climbing image | E (Eh) | max\|F\| (Eh/Bohr) | barrier | geometry of the mode |
|---|---|---|---|---|---|
| EC -> D2 (ring closure, Si-C3 and N-C6 formation) | 2 | -539.35670464 | 4.97e-4 | **43.5 kJ/mol (10.4 kcal/mol)** above EC | the two new ring bonds still long: Si-C3 3.618 A, N-C6 2.732 A; Si-N already 1.598 A, C3=C4 1.338 A, C5=C6 1.336 A; H7 still on C3 (1.083 A), H14 still on C6 |
| D2 -> D3 (1,2-H shift) | 4 | -539.37594654 | 4.61e-4 | **164.2 kJ/mol (39.2 kcal/mol)** above D2 | H14 in transit: C6-H14 1.258 A, N-H14 1.319 A; H7 still on C3 (1.101 A) |
| D3 -> target + H (H-atom loss) | 3 | -539.41696136 | 4.95e-4 | **170.0 kJ/mol (40.6 kcal/mol)** above D3 | C3-H7 4.552 A (H essentially free), N-H14 1.011 A, ring bonds already those of the target |
| M2 -> target + H (H-atom loss from Si-H) | 6 | -539.41721675 | 7.93e-5 | **200.9 kJ/mol (48.0 kcal/mol)** above M2 | Si-H7 8.291 A, C3-H7 8.000 A (H free), N-H14 1.011 A, ring bonds those of the target |
| D3 -> M2 (transfer of H7 from C3 onto Si) | 2 | -539.44535984 | 4.78e-4 | **95.5 kJ/mol (22.8 kcal/mol)** above D3 | H7 in transit between C3 and Si: C3-H7 1.584 A, Si-H7 1.668 A, Si-C3 1.857 A; N-H14 already formed (1.009 A) |

**Heights on the common separated-reactant reference** (electronic, s-cis isoprene; the s-trans reference in
brackets): the ring-closure transition state lies at **-10.0 kJ/mol [+3.5]**, i.e. essentially at the level of
the separated reactants, the 1,2-H-shift transition state at **-60.5 kJ/mol [-47.1]**, i.e. 60.5 kJ/mol *below*
the separated reactants, the H-loss transition state out of D3 at **-168.2 kJ/mol [-154.7]** and the H-loss
transition state out of M2 at **-168.9 kJ/mol [-155.4]**, and the C3 -> Si hydrogen-transfer transition state at
**-242.8 kJ/mol [-229.6]**. These common-reference heights are distinct from the local barriers quoted above
(43.5, 95.5, 164.2, 170.0 and 200.9 kJ/mol), which are measured from the preceding intermediate.

The H-loss saddle point lies **0.68 kJ/mol above the product channel** (electronic). A numerical frequency
calculation at that geometry gives two imaginary modes (-65.19 and -13.99 cm-1, ZPE 0.11132 Eh). The lower
mode is **99.9 % the departing H moving away from C3**: the first-order change of C3-H7 is +1.016 A per unit
displacement while **every ring bond changes by less than 0.001 A**. The barrier therefore belongs to the
H-atom fission of the observed channel and not to some other rearrangement.

The **1,2-H-shift saddle point was verified the same way** (`job_e11f30ba4e084251b3784c0d12ae9522`,
`NumFreq` at the converged climbing image, E = -539.37594780 Eh, ZPE 0.11318927 Eh, E0 = -539.26275853 Eh):
two imaginary modes at **-1680.58 and -73.40 cm-1**. The dominant mode is the hydrogen transfer itself:
N-H14 lengthens by **+0.783 A** per unit displacement while C6-H13 changes by only **+0.015 A**, the departing
hydrogen H7 stays on C3 (**-0.001 A**) and the ring changes little (Si-N -0.027 A, N-C6 -0.021 A). The
164.2 kJ/mol barrier therefore belongs to the C6 -> N hydrogen shift and not to a ring rearrangement. With the
harmonic ZPE added, this transition state lies at **-66.5 kJ/mol** on the common separated-reactant E0
reference (electronic: -60.5 kJ/mol), i.e. it is itself below the separated reactants.

The **ring-closure saddle point was verified the same way** (`job_402e2090d3014482b6dd682a3d980f6b`,
`NumFreq` at the converged climbing image, E = -539.35670493 Eh, ZPE 0.11544946 Eh, E0 = -539.24125547 Eh):
it has **two** imaginary modes, at **-87.67 and -25.32 cm-1**, and both are the ring closure itself. In the
lower mode N approaches C6 (**+0.332 A** per unit displacement) while Si approaches C3 (**-0.193 A**), the
Si-N bond is already formed (1.598 A, +0.011 A) and the departing hydrogen H7 stays on C3 (**-0.0004 A**);
the higher mode is the same closure along the opposite combination (Si-C3 -0.434 A, N-C6 -0.210 A). The
43.5 kJ/mol barrier therefore belongs to the formation of the two new ring bonds Si-C3 and N-C6 and not to a
hydrogen motion. With the harmonic ZPE added this transition state lies at **-10.1 kJ/mol** on the common
separated-reactant E0 reference (electronic: -10.0 kJ/mol), i.e. it is itself essentially at the level of the
separated reactants.

The **C3 -> Si hydrogen-transfer saddle point was verified the same way** (`job_9e776ce9672b4c6294341e281c0bdb29`,
`NumFreq` at the converged climbing image, E = -539.44535911 Eh, ZPE 0.11501041 Eh, E0 = -539.33034870 Eh):
it has **exactly one** imaginary mode, at **-953.34 cm-1**, and that mode is the transfer itself: C3-H7 shortens
by **-0.926 A** per unit displacement while Si-C3 changes by only -0.025 A and the already-formed N-H14 bond is
untouched (-0.002 A). The 95.5 kJ/mol barrier therefore belongs to the hydrogen hand-over from carbon to silicon,
not to a ring rearrangement.

### 5.3 Relaxed surface scans and hydrogen bookkeeping

**Relaxed surface scan of the C3-H7 distance from D3** (native ORCA `%geom Scan B 2 7 = 1.10, 8.00, 10`,
all ten constrained points completed; `outputs/scan_results/`). This is an **electronic-energy profile of a
constrained path**, not a minimum-energy path and not a stationary point: no ZPE is added to it and its values
are never mixed with the E0 table of 5.1.

| step | d(C3-H7) / A | E (Eh) | dE vs D3 / kJ/mol | dE vs product channel / kJ/mol | Si-H7 / A | H7 bonded to |
|---|---|---|---|---|---|---|
| 1 | 1.100 | -539.48170211 | +0.06 | -168.76 | 2.449 | C3 |
| 2 | 1.867 | -539.45419278 | +72.29 | -96.54 | 1.516 | Si |
| 3 | 2.633 | -539.49208769 | **-27.20** | -196.03 | 1.481 | Si |
| 4 | 3.400 | -539.47387992 | +20.60 | -148.23 | 1.674 | Si |
| 5 | 4.167 | -539.43169210 | +131.37 | -37.46 | 2.293 | Si |
| 6 | 4.933 | -539.42085559 | +159.82 | -9.01 | 3.091 | Si |
| 7 | 5.700 | -539.41814361 | +166.94 | -1.89 | 3.897 | N (3.74 A) |
| 8 | 6.467 | -539.41756728 | +168.45 | -0.38 | 4.752 | N (4.17 A) |
| 9 | 7.233 | -539.41738805 | +168.92 | +0.09 | 5.703 | N (4.66 A) |
| 10 | 8.000 | -539.41727644 | +169.21 | +0.39 | 6.624 | N (5.35 A) |

Reading: the profile has **two parts**. Steps 1-3 sample the transfer of H7 from C3 onto Si and contain a local
maximum at step 2 (+72.3 kJ/mol above D3); the energy then falls to a minimum at step 3, which is the
ring-closed Si-H structure **M2** (4.27 kJ/mol above the optimized M2). From step 3 on, the constrained
distance simply increases towards the product channel and the energy rises **monotonically** to the scan
endpoint (+169.2 kJ/mol above D3, +0.39 kJ/mol above the product channel). The endpoint of the scan is
therefore *not* a barrier; the constrained maximum of the hydrogen-transfer part (72.3 kJ/mol) is an upper
bound on the barrier of that step only.

**Two further completed constrained scans of the entrance of the mechanism.** Both are electronic-energy
profiles over their own finite sampled domain and are kept separate from the converged CI-NEB barriers of 5.2.

* **N-C6 ring-bond closure from EC** (`%geom Scan B 1 6 = 3.42, 1.40, 10`, ten points completed,
  `outputs/scan_results_nc6/`):

  | step | d(N-C6) / A | E (Eh) | dE vs EC / kJ/mol | Si-C3 / A | H7 on | H14 on |
  |---|---|---|---|---|---|---|
  | 1 | 3.420 | -539.37327115 | +0.00 | 2.561 | C3 | C6 |
  | 2 | 3.196 | -539.37290284 | +0.97 | 2.554 | C3 | C6 |
  | 3 | 2.971 | -539.37246090 | +2.13 | 2.371 | C3 | C6 |
  | 4 | 2.747 | -539.37212506 | +3.01 | 2.260 | C3 | C6 |
  | 5 | 2.522 | -539.37126351 | +5.27 | 2.205 | C3 | C6 |
  | 6 | 2.298 | -539.37109001 | **+5.73** | 2.144 | C3 | C6 |
  | 7 | 2.073 | -539.37594184 | -7.01 | 2.036 | C3 | C6 |
  | 8 | 1.849 | -539.39703194 | -62.38 | 1.928 | C3 | C6 |
  | 9 | 1.624 | -539.42031308 | -123.51 | 1.907 | C3 | C6 |
  | 10 | 1.400 | -539.43856360 | -171.42 | 1.993 | C3 | C6 |

  The profile has a very small maximum (+5.73 kJ/mol above EC at step 6) and then falls **monotonically** to
  the ring-closed structure (step 10 lies -0.25 kJ/mol relative to the optimized D2, i.e. it is essentially D2
  itself). Along the way the Si-C3 bond contracts on its own from 2.561 to 1.993 A. This is a *different*,
  coordinate-constrained route to the same ring-closed minimum; it is not a minimum-energy path and its maximum
  is not the barrier of the closure.

* **Si-C3 capture of the separated reactants** (`%geom Scan B 0 2 = 5.00, 2.55, 10`, ten points completed,
  `outputs/scan_results_sic3/`):

  | step | d(Si-C3) / A | E (Eh) | dE vs separated reactants / kJ/mol | N-C6 / A | H7 on | H14 on |
  |---|---|---|---|---|---|---|
  | 1 | 5.000 | -539.36917548 | -42.75 | 3.403 | C3 | C6 |
  | 2 | 4.728 | -539.37133521 | -48.42 | 3.381 | C3 | C6 |
  | 3 | 4.456 | -539.37268130 | -51.95 | 3.334 | C3 | C6 |
  | 4 | 4.183 | -539.37320428 | -53.32 | 3.293 | C3 | C6 |
  | 5 | 3.911 | -539.37313557 | -53.14 | 3.259 | C3 | C6 |
  | 6 | 3.639 | -539.37261016 | -51.76 | 3.236 | C3 | C6 |
  | 7 | 3.367 | -539.37155551 | -49.00 | 3.219 | C3 | C6 |
  | 8 | 3.094 | -539.36949305 | -43.58 | 3.242 | C3 | C6 |
  | 9 | 2.822 | -539.36599049 | **-34.38** | 3.308 | C3 | C6 |
  | 10 | 2.550 | -539.37129133 | -48.30 | 3.237 | C3 | C6 |

  The **highest point of the whole profile is 34.38 kJ/mol below the separated reactants**, i.e. the sampled
  approach contains no point above the entrance level: the capture of SiN onto the diene is barrierless in this
  domain, and the last point (Si-C3 = 2.550 A, the entrance-complex distance) lies 48.30 kJ/mol below the
  separated reactants and 5.20 kJ/mol above the optimized entrance complex EC. Again this is a constrained
  profile, not a converged minimum-energy path.

**Hydrogen bookkeeping along every computed path** (the global 15-atom index makes this unambiguous):

* xTB chain of states (unconverged, topology only): on path B (D2 -> D3) the N-H14 distance shortens
  2.08 -> 1.01 A while H14 moves from C6 to N; on paths C and D the C3-H7 distance lengthens
  1.10 -> 8.00 A while H7 leaves C3 and H14 stays on N. No hydrogen changes its heavy-atom partner
  unexpectedly anywhere along the paths.
* Native CI-NEB (converged): the D2 -> D3 path shows N-C6 shortening 1.405 -> 1.376 A and N-H14 2.081 ->
  1.011 A; the D3 -> target + H path shows C3-H7 1.105 -> 8.00 A with all other ring bonds nearly constant.
* **Ring closure (converged CI-NEB path EC -> D2, 7 images):** the departing hydrogen H7 stays on C3 at
  1.08-1.10 A at *every* image and the migrating hydrogen H14 stays on C6 (1.08 A) at every image, while the
  two new ring bonds close in sequence: Si-C3 2.561 -> 2.672 -> **3.618** -> 3.729 -> 3.657 -> 2.107 -> 1.992 A
  and N-C6 3.424 -> 3.166 -> 2.732 -> 2.383 -> 1.748 -> 1.410 -> 1.405 A. The N-C6 bond closes essentially
  monotonically; the Si-C3 distance first *lengthens* (the Si slides away from the diene while N attacks C6)
  and only contracts in the last third of the path. No hydrogen changes partner along this path either.
* **Hydrogen routing (relaxed scan + converged CI-NEB path D3 -> M2):** the departing hydrogen H7 does not
  leave carbon directly. Along the scan it becomes bonded to Si (Si-H7 1.516 A at scan step 2, 1.481 A at
  step 3), and the same sequence appears in the converged CI-NEB path D3 -> M2 (image 2: Si-H7 1.661 A, H7 still
  1.581 A from C3; image 3: H7 already 1.578 A from Si; the climbing image sits between them at C3-H7 1.584 A,
  Si-H7 1.668 A). No hydrogen changes its heavy-atom partner unexpectedly, and no third routing (to N or to
  another carbon) was found anywhere along any path.

### 5.4 Sampled domain of every native CI-NEB band

Each native CI-NEB run samples a **finite, explicitly stated domain**: the images of one band between two
named endpoints, at the DFT level, with electronic energies only. The table gives the last observed band of
each run (frozen in `outputs/neb_results/`); for a converged run the climbing image *is* the validated
transition state, for a non-converged run the band maximum is only an **upper bound** on the barrier and is
never quoted as one.

| band | state | last iter. | band maximum vs. its own endpoint | vs. product channel | what it supports |
|---|---|---|---|---|---|
| reactants -> EC | not converged (ran to its 300-iteration budget; "Unable to converge in 300 iterations") | 298 | +0.0 kJ/mol (no interior maximum) | +163.1 | capture is barrierless in the sampled domain; the whole band lies below the product channel. The image-0 endpoint keeps a residual max\|F\| of 2.12e-2 Eh/Bohr, so this is a partially sampled, non-converged connection |
| EC -> D2 | **converged** (262 iterations) | 261 | **+43.5 kJ/mol** (climbing image 2) | +159.4 | the ring-closure barrier (43.50 kJ/mol from EC), NumFreq-verified |
| D2 -> D3 | **converged** | 93 | **+164.5 kJ/mol** (climbing image 4) | +108.9 | the 1,2-H shift barrier (164.15 kJ/mol from D2) |
| D3 -> target + H | **converged** | 74 | **+170.0 kJ/mol** (climbing image 3) | +1.2 | the H-atom fission barrier (170.04 kJ/mol from D3) |
| M2 -> target + H | **converged** | 32 | **+200.8 kJ/mol** (climbing image 6) | +0.5 | the H-atom release from the Si-H branch (200.85 kJ/mol from M2) |
| EC -> target + H | not converged (stopped by the 24 h compute timeout at iteration 303) | 303 | +260.5 kJ/mol | +376.5 | upper bound only; no cheap direct exit from EC was found |
| D2 -> target + H | not converged (stopped by the 24 h compute timeout at iteration 273) | 273 | +537.3 kJ/mol | +482.1 | upper bound only; no cheap exit from D2 bypassing the H shift was found |
| D3 -> M2 | **converged** | 56 | **+95.5 kJ/mol** (climbing image 2) | -73.3 | the C3 -> Si hydrogen transfer (95.48 kJ/mol from D3) |

### 5.5 Competing hydrogen-routing branches

* **Si-N insertion into C3-H (Si-H branch):** as an *entry* step the seed relaxes back to a loose SiN +
  isoprene complex (Si-C3 4.763 A, H7 still on C3 at 1.083 A), only **-9.6 kJ/mol** below the separated
  reactants, so the hydrogen cannot be diverted onto Si before the ring closes. The *ring-closed* Si-H species
  M2 (Si-H7 1.502 A) **is** a real minimum (-369.7 kJ/mol) and is in fact reached from D3 through a converged
  transition state **95.5 kJ/mol** above D3 (see section 5.3), but its H-atom release to the target + H channel
  is even more expensive: **200.9 kJ/mol** above M2, with the transition state 0.01 kJ/mol above the product
  channel. The Si-H branch is therefore a real intermediate of the *same* basin, not a competing route, and it is
  the more expensive of the two exits.
* **Half-reacted alternatives:** `S1 + H` (N-H hydrogen moved back onto C6) relaxes onto the closed target
  skeleton (Si-N 1.782, Si-C3 1.836, N-C6 1.357, N-H 1.011 A) at -169.1 kJ/mol, i.e. it is not an
  independent stationary structure; `S2 + H` (C3-H hydrogen moved onto Si) lies **+63.1 kJ/mol** above the
  separated reactants. Neither provides a cheaper route.

### 5.6 What the path energies imply at 25 kJ/mol

The route EC -> D2 -> D3 -> target + H is a sequence of well-defined minima, but the ring-closed
intermediates sit **55 kJ/mol (D2), 169 kJ/mol (D3) and 200 kJ/mol (M2) below the product channel**, so the system must climb back out in order to
release the H atom. Both climbs (164 and 170 kJ/mol, electronic) are an order of magnitude above the
25 kJ/mol collision energy. The collision is therefore **not** able to drive the computed mechanism to the
observed channel, even though the endpoint of that channel is energetically compatible with the measurement.

Two further points sharpen this. First, the capture of the reactants into the entrance complex and the ring
closure are *not* the problem. The capture is downhill in the sampled domain: the completed ten-step relaxed
scan of the Si-C3 distance never rises above the separated-reactant level (its highest point is 34.4 kJ/mol
*below* it), and the non-converged CI-NEB band for the same connection likewise has no interior maximum (the
whole band lies below the product channel; the run reached its iteration budget without converging and is
reported as partially sampled). The ring closure is now a **converged** native CI-NEB path with a barrier of
only **43.5 kJ/mol** above EC whose transition state itself lies 10.0 kJ/mol *below* the separated reactants;
an independent constrained scan of the N-C6 coordinate traces the same ring-closed minimum with a maximum of
only +5.7 kJ/mol above EC. The kinetic wall is entirely in the
deep-well steps: the 1,2-H shift (164 kJ/mol), the hand-over of the departing hydrogen from C3 to Si
(95.5 kJ/mol) and the H-atom release itself (170 kJ/mol from D3, 201 kJ/mol from M2) - every one of them
above the 25 kJ/mol collision energy. Second, the two non-converged "direct exit" tests (EC -> target + H and
D2 -> target + H) do not indicate a cheaper exit: their band maxima are +261 and +537 kJ/mol above their
endpoints, i.e. far *above* the converged exits, so the only exits of this mechanism that are cheap are those
that require the ring to be closed and the hydrogen to be on N.

The collision energy is therefore best read as follows: 25 kJ/mol is enough for the capture and of the right
order for the ring closure (43.5 kJ/mol above EC, with the transition state itself below the separated
reactants), so the heavy-atom skeleton of the target ring can in principle be built at this collision energy;
what it cannot do is supply the 95-201 kJ/mol that separates the ring-closed basin from the observed product
channel. Unless the reacting system carries internal energy that the collision itself does not supply, the
observed channel cannot be delivered by the mechanism computed here.

---

## 6. Important intermediate tool results

| tool call / job | outcome | what it contributed |
|---|---|---|
| `submit_native_job` ORCA `opt+freq` (SiN, isoprene s-cis/s-trans, H, target) | success | all E0 ingredients; target confirmed as a real singlet minimum with the supplied constitution |
| `submit_native_job` ORCA `opt+freq` on the 15-atom target + H | success | independent evaluation of the product channel (0.53 kJ/mol additivity check) |
| `submit_native_job` ORCA `opt+freq` for EC, D2, D3, M2 | success | the connected intermediate set, all with 0 imaginary modes |
| `submit_native_job` ORCA CI-NEB `neb_D3_prod.inp` (`job_102266e47c6d42ecabc89b979a3d59f1`) | **success, converged** | the decisive 170.0 kJ/mol H-loss barrier and its climbing image |
| `submit_native_job` ORCA CI-NEB `neb_D2_D3.inp` (`job_be4a4f1121a9486fbd51b2daa74f53b1`) | **success, converged** | the 164.2 kJ/mol 1,2-H-shift barrier |
| `submit_native_job` ORCA `NumFreq` at the climbing image (`job_7ae68d3c5d294b6a920c116046a5f59f`) | success | two imaginary modes, ZPE, and the reaction-mode displacement pattern |
| `submit_native_job` ORCA CI-NEB `neb_M2_prod.inp` (`job_0b622590441a47f9be4eb3324f1b613e`) | **success, converged** | the 200.9 kJ/mol H-atom release from the ring-closed Si-H branch |
| `submit_native_job` ORCA `NumFreq` at the 1,2-H-shift climbing image (`job_e11f30ba4e084251b3784c0d12ae9522`) | success | the -1680.58 cm-1 reaction mode (C6-H14 -> N) and the E0 of that saddle point |
| `submit_native_job` ORCA CI-NEB `neb_D2_prod.inp` (`job_428c4ebf2042438c8799b330b3424918`) | **stopped by the 24 h compute timeout** at iteration 273 | the direct D2 -> target + H exit test; band maximum +537 kJ/mol, reported as an upper bound |
| `submit_native_job` ORCA CI-NEB `neb_D3_to_M2.inp` (`job_586600257d52436bb5e04530a5aac908`) | **success, converged** | the 95.5 kJ/mol C3 -> Si hydrogen transfer and its climbing image |
| `submit_native_job` ORCA `NumFreq` at the C3 -> Si climbing image (`job_9e776ce9672b4c6294341e281c0bdb29`) | success | the single -953.34 cm-1 reaction mode (C3-H7 -> Si-H7) and the E0 of that saddle |
| `submit_native_job` ORCA CI-NEB `neb_EC_D2.inp` (`job_ebb81227d53042bca915f447348fd8c9`) | **success, converged** (262 iterations) | the 43.5 kJ/mol ring closure (Si-C3 / N-C6 formation) and its climbing image |
| `submit_native_job` ORCA `NumFreq` at the ring-closure climbing image (`job_402e2090d3014482b6dd682a3d980f6b`) | success | the two -87.67 / -25.32 cm-1 reaction modes (N -> C6, Si -> C3) and the E0 of that saddle |
| `submit_native_job` ORCA CI-NEB `neb_react_EC.inp` (`job_c25e8e0fbacd499e912c33d8ca82f6ec`) | **failed to converge** (300-iteration budget; "Unable to converge in 300 iterations") | the approach of the separated reactants: the sampled band has no interior maximum, so it supports a barrierless capture, but the run is reported as partially sampled |
| `submit_native_job` ORCA CI-NEB `neb_EC_prod.inp` (`job_fd43e34b6f384a229bbd2634942a7e21`) | **stopped by the 24 h compute timeout** at iteration 303 | the direct-exit connection EC -> target + H; band maximum +260.5 kJ/mol above EC, reported as an upper bound |
| `submit_analysis_program` `code/energy_analysis.py` | success | the E0 table and the channel arithmetic |
| `submit_analysis_program` `code/path_analysis.py` | success | per-image energies, distances and hydrogen bookkeeping of the four xTB paths |
| `submit_analysis_program` `code/neb_path_analysis.py` | success after two corrections | PATH SUMMARY, saddle geometry and image energies of every native NEB run |
| `submit_analysis_program` `code/saddle_point_check.py` | success | reaction-mode verification of the H-loss saddle point |
| `submit_analysis_program` `code/saddle_point_check_both.py` | success | reaction-mode verification of **all four** converged climbing images |
| `submit_analysis_program` `code/scan_profile_analysis.py` | success | the ten-step profile of the completed C3-H7 relaxed scan |
| `submit_analysis_program` `code/scan_profiles_analysis.py` | success (v3) | the profiles of the three completed relaxed scans (C3-H7 from D3, N-C6 from EC, Si-C3 from the separated reactants) |
| `submit_analysis_program` `code/neb_band_profiles.py` | success (v6) | band profile, sampled domain and per-image hydrogen bonding of all eight native CI-NEB runs |
| `submit_analysis_program` `code/mechanism_summary.py` | success (v12) | the final internally consistent summary used by both deliverables |
| `submit_analysis_program` `code/build_intermediates.py`, `code/build_alternatives.py` | success after corrections | the alternative-branch seeds |
| `execute_action` `search_reaction_path` (pysisyphus, xTB GFN2), 4 paths | **partial_success** (chain of states not converged, no transition state validated) | topology and hydrogen bookkeeping only |
| `submit_native_job` ORCA `%geom Scan` on C3-H7 (`job_a63dc8c3d8c04fe6b8de0ccbf13f3068`) | two syntax failures, then **complete** (all 10 points, `RELAXED SURFACE SCAN DONE`) | the hydrogen routing C3 -> Si and the shape of the constrained profile |
| `submit_native_job` ORCA `%geom Scan` on N-C6 (`job_b3c0963eb2744644bd0605533d99dff3`) | **complete** (all 10 points) | the constrained profile of the ring-bond closure from EC |
| `submit_native_job` ORCA `%geom Scan` on Si-C3 (`job_d6d83d0c62f0487d8f3efeefb2d61cb8`) | **complete** (all 10 points) | the constrained profile of the capture of the separated reactants |

Failed and partial calculations are preserved in place (`outputs/execution_jobs/<job_id>/`) and are described
in `report/results.json` (`operations` with `status` and `failure_diagnosis`, and the `failure_report` block).
No numerical value in this report depends on a failed or partial calculation.

---

## 7. Files

**Report and machine-readable results**
* `report/report.md` (this file)
* `report/results.json` (schema `open_research.batch3.v2`)

**Analyses (managed analysis programs and their outputs)**
* `outputs/mechanism_summary.json` - final summary table (channel arithmetic with the explicit arithmetic, stationary points, all four saddle-point verifications, the relaxed-scan profile, alternative branches, and the band profiles of all eight native CI-NEB runs)
* `outputs/neb_path_analysis.json` - per-image CI-NEB evidence (energies, forces, saddle geometry, hydrogen bookkeeping)
* `outputs/neb_band_profiles.json` - band profile, sampled domain and per-image hydrogen bonding of every native CI-NEB run
* `outputs/saddle_point_check.json` - reaction-mode verification of the H-loss saddle point
* `outputs/saddle_point_checks.json` - reaction-mode verification of **all four** converged climbing images
* `outputs/scan_profile.json` - the ten-step profile of the completed relaxed surface scan
* `outputs/execution_jobs/job_38e7bbcabe5240a98321fc32d63199b8/outputs/energy_table.json` and `energy_table.csv` - the E0 table and channel arithmetic
* `outputs/execution_jobs/job_caa368c4181e46b5b3041217f471c1c1/outputs/path_analysis.json` - xTB path image analysis

**Analysis programs** (`outputs/logs/`, originals in `code/`)
* `energy_analysis.py`, `path_analysis.py`, `neb_path_analysis.py`, `saddle_point_check.py`,
  `saddle_point_check_both.py`, `scan_profile_analysis.py`, `neb_band_profiles.py`, `mechanism_summary.py`,
  `build_intermediates.py`, `build_alternatives.py`

**Native ORCA inputs** (`outputs/logs/decks/`, originals in `code/orca/`)
* `sin_optfreq.inp`, `isoprene_scis_optfreq.inp`, `isoprene_strans_optfreq.inp`, `hatom_freq.inp`,
  `target_optfreq.inp`, `product15_canon_freq.inp`, `EC_opt.inp`, `D2_opt.inp`, `D3_opt.inp`, `M2_opt.inp`,
  `M1_opt.inp`, `S1_plus_H_opt.inp`, `S2_plus_H_opt.inp`,
  `neb_D2_D3.inp`, `neb_D3_prod.inp`, `neb_EC_D2.inp`, `neb_react_EC.inp`, `neb_EC_prod.inp`, `neb_M2_prod.inp`,
  `neb_D2_prod.inp`, `neb_D3_to_M2.inp`, `tsfreq_D3_Hloss.inp`, `tsfreq_D2_D3.inp`, `tsfreq_D3_M2.inp`,
  `tsfreq_EC_D2.inp`, `scan_C3H7_D3.inp`

**Native ORCA outputs** (`outputs/orca_logs/`)
* `sin_optfreq.out`, `isoprene_scis_optfreq.out`, `isoprene_strans_optfreq.out`, `hatom_freq.out`,
  `target_optfreq.out`, `product15_freq.out`, `ec_freq.out`, `d2_freq.out`, `d3_freq.out`, `m2_freq.out`,
  `m1_opt.out`, `s2_plus_H_opt.out`, `s1_plus_H_opt.out`
* `tsfreq_D2_D3.out` and `tsfreq_D2_D3.hess` - the NumFreq output and Hessian at the 1,2-H-shift climbing image
* `tsfreq_D3_M2.out` and `tsfreq_D3_M2.hess` - the NumFreq output and Hessian at the C3 -> Si hydrogen-transfer climbing image
* `tsfreq_EC_D2.out` and `tsfreq_EC_D2.hess` - the NumFreq output and Hessian at the ring-closure climbing image
* `outputs/scan_results/scan_C3H7_D3.stdout.log` plus `scan_step_001.xyz` ... `scan_step_010.xyz` - the
  completed relaxed surface scan and its ten constrained geometries

**Structures** (`outputs/structures/`)
* `sin.xyz`, `hatom.xyz`, `isoprene_scis_opt.xyz`, `isoprene_strans_opt.xyz`, `target_opt.xyz`,
  `product15_canon.xyz`, `canon_EC.xyz`, `canon_D2.xyz`, `canon_D3.xyz`, `M1_opt.xyz`, `M2_opt.xyz`,
  `S1_plus_H_opt.xyz`, `S2_plus_H_opt.xyz`, `neb_D3_prod_CI.xyz`, `neb_D2_D3_CI.xyz`, `neb_M2_prod_CI.xyz`,
  `neb_D3_M2_CI.xyz`, `neb_EC_D2_CI.xyz`

**Native job directories** (complete inputs, outputs, logs, trajectories)
* `outputs/execution_jobs/job_102266e47c6d42ecabc89b979a3d59f1/` - converged CI-NEB D3 -> target + H
  (`stdout.log`, `input.NEB.log`, `input_MEP_trj.xyz`, `input_NEB-CI_converged.xyz`)
* `outputs/execution_jobs/job_be4a4f1121a9486fbd51b2daa74f53b1/` - converged CI-NEB D2 -> D3
* `outputs/execution_jobs/job_7ae68d3c5d294b6a920c116046a5f59f/` - NumFreq at the H-loss saddle point
  (`stdout.log`, `input.hess`)
* `outputs/execution_jobs/job_0b622590441a47f9be4eb3324f1b613e/` - converged CI-NEB M2 -> target + H
  (`stdout.log`, `input.NEB.log`, `input_MEP_trj.xyz`)
* `outputs/execution_jobs/job_586600257d52436bb5e04530a5aac908/` - the converged CI-NEB run D3 -> M2
  (`stdout.log`, `input.NEB.log`, `input_MEP_trj.xyz`); a frozen copy is in `outputs/neb_results/`
* `outputs/execution_jobs/job_ebb81227d53042bca915f447348fd8c9/` - the **converged** CI-NEB run EC -> D2
  (`stdout.log`, `input.NEB.log`, `input_MEP_trj.xyz`); a frozen copy is in `outputs/neb_results/`
* `outputs/execution_jobs/job_c25e8e0fbacd499e912c33d8ca82f6ec/`, `job_fd43e34b6f384a229bbd2634942a7e21/`,
  `job_428c4ebf2042438c8799b330b3424918/` - the three non-converged CI-NEB runs (separated reactants -> EC,
  EC -> target + H, D2 -> target + H); their frozen bands and trajectories are in `outputs/neb_results/`
* `outputs/execution_jobs/job_b3c0963eb2744644bd0605533d99dff3/` - the completed N-C6 relaxed surface scan
* `outputs/execution_jobs/job_d6d83d0c62f0487d8f3efeefb2d61cb8/` - the completed Si-C3 relaxed surface scan
* `outputs/execution_jobs/job_402e2090d3014482b6dd682a3d980f6b/` - the NumFreq calculation at the ring-closure
  climbing image (`stdout.log`, `input.hess`)
* `outputs/execution_jobs/job_a63dc8c3d8c04fe6b8de0ccbf13f3068/` - the completed C3-H7 relaxed scan
* `outputs/execution_jobs/job_e11f30ba4e084251b3784c0d12ae9522/` - the NumFreq calculation at the 1,2-H-shift
  climbing image (`stdout.log`, `input.hess`)
* `outputs/execution_jobs/job_9e776ce9672b4c6294341e281c0bdb29/` - the NumFreq calculation at the C3 -> Si
  hydrogen-transfer climbing image (`stdout.log`, `input.hess`)
* `outputs/execution_jobs/job_058e1df20aaa4955b629d88db3061e4f/`, `job_b15303fccdc941578095db248176dade/` -
  the two failed scan submissions (input syntax)
* `outputs/path_results/path{A,B,C,D}_result.json` - the four xTB chain-of-states Action results
  (`partial_success`)

---

## 8. Coverage, unresolved items and limits

**Covered:** one target constitution; two isoprene conformers; the complete 15-atom / 59-electron inventory
including the departing H; all eight hydrogens accounted for; one connected stationary-point mechanism
(EC -> D2 -> D3 -> target + H) with **five** converged native CI-NEB saddle points (the ring closure EC -> D2,
the 1,2-H shift, the C3 -> Si hydrogen transfer and the two H-atom-release paths, one from the C-H branch D3
and one from the Si-H branch M2) and **four** independently verified reaction modes (one per saddle point); three
completed ten-step relaxed constrained scans (the C3-H7 hydrogen hand-over and H-atom release, the N-C6
ring-bond closure and the Si-C3 capture of the separated reactants) and a native CI-NEB band D3 -> M2 that
establish the hydrogen routing and the entrance of the mechanism; two alternative hydrogen-routing branches
examined and excluded; three remaining native CI-NEB connections and four xTB chain-of-states paths that did not
converge, reported as partial with their sampled domains and band maxima stated explicitly.

**Unresolved:**
* the direct exit EC -> target + H did not converge - the run was stopped by the evaluator-controlled 24 h
  compute timeout at iteration 303 with its band maximum still +260.5 kJ/mol above EC - so the alternative of
  leaving the entrance complex without closing the ring is neither established nor excluded;
* the approach of the separated reactants to EC and the closure of the N-C6 bond are covered by constrained
  scans (and, for the capture, by a non-converged CI-NEB band), not by a converged minimum-energy path; the
  sampled domains of the scans contain no point above the entrance level, but a constrained scan is not a
  minimum-energy path;
* the CI-NEB band D2 -> target + H (direct H-loss bypassing the 1,2-H shift) did not converge - it was stopped
  by the compute timeout at iteration 273 with its band maximum still +537.3 kJ/mol above D2 - so a cheaper exit
  from D2 is neither established nor excluded;
* the second, small imaginary modes (-13.99 cm-1 at the H-loss saddle point, -73.40 cm-1 at the 1,2-H-shift
  saddle point, -25.32 cm-1 at the ring-closure saddle point) were not assigned independent transition states;
* whether some route not sampled here (different hydrogen routing, different ring constitution, or a
  dynamically excited pathway) produces the observed product at 25 kJ/mol;
* which product the measurement actually selected - no all-isomer enumeration or exclusion was performed.

**Limits:**
* all energies are DFT-level (B3LYP-D3BJ/def2-TZVP) 0 K values with harmonic ZPE; no method-specific error
  bars, no spin or BSSE corrections, no relativistic or multireference treatment;
* stationary-point E0 values and path / transition-state electronic energies are kept strictly separate; the
  five converged barriers are electronic-energy differences and carry no ZPE;
* the three relaxed scans and the three non-converged CI-NEB bands are explicitly identified electronic-energy
  profiles over a finite, sampled domain; their maxima are upper bounds on barriers and are never quoted as
  barriers;
* the target graph was treated as a constitutional constraint, not as evidence of formation or of a unique
  product assignment;
* no isomer enumeration, no second product network, no branching fraction and no interstellar rate was
  computed (outside the stated scope);
* the collision energy was used only as a barrier-availability criterion; no dynamics, statistical-mechanics
  or rate calculation was performed.

---

## 9. Resource accounting

105 managed job starts (ORCA native jobs, predefined Actions and managed analysis programs), of which 18 ended
in a failed, non-converged or timed-out state (11 failed, 5 `partial_success`, 2 compute-timeouts). Completed
managed-job wall time 153.3 h, corresponding to 1017 core-hours (basis: the `started_at`/`finished_at` intervals in
`outputs/execution_jobs/<job_id>/status.json` multiplied by the declared `cpu_cores` of each job).
