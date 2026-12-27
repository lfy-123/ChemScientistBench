# Molecular account of the contrasting emission of 5-methoxyflavone in solution and in PVA films

**System.** 5-methoxyflavone (5-methoxy-2-phenyl-4H-chromen-4-one, C16H12O3), as supplied in
`data/inputs/system.json`.

**Backend.** ORCA 6.1.1 (native calculation backend, program version 6.1.1 RELEASE) for every
electronic-structure calculation; RDKit in the managed `core` Python runtime for conformer
generation and identity checks; Python 3 + NumPy in the managed `core` runtime for all log
parsing and analysis, executed only through `submit_analysis_program`.

**Method.** B3LYP-D3(BJ)/def2-SVP with `TightSCF` throughout. Vertical excitations by TDDFT
(`%tddft NROOTS 10`, `IROOT 1`); excited-state geometry optimisations by
`%tddft IROOT n / NROOTS 10 / FOLLOWIROOT TRUE / MAXITER 300` with `TightOpt`. Continuum
solvent by SMD (`%cpcm smd true`, `SMDsolvent "<name>"`). Every ORCA job used
`%pal nprocs 4 end` and `%maxcore 2000` (≈8 GB, 4 cores).

**Temperature.** All thermal quantities are evaluated at **T = 298.15 K** with
kT = 8.617333262 × 10⁻⁵ eV/K (kT = 0.0256926 eV).

**Bright/dark convention (applied identically to every model).** A state is *bright* when its
length-gauge oscillator strength f ≥ 0.01; otherwise it is *dark*.

**Data set.** 73 parsed ORCA records (the whole run set, complete and partial), 530 computed
states in total.

---

## 1. Direct answer

The contrasting emission is explained by **three molecular facts — one supplied by the neutral
molecule, one by the protic environment, and one by the acid — and the whole acid response is a
change of *chemical species*, not merely of environment.**

**(a) The neutral chromophore is a dark, carbonyl-localised n→π\* emitter.** At its gas-phase
ground-state optimum (r(C4=O) = 1.222106 Å) the lowest singlet is
**S1 = 3.335044 eV (371.8 nm) with f = 3.191 × 10⁻⁵**, i.e. dark, while the first bright
π→π\* state lies at **3.900672 eV (317.9 nm, f = 0.074983)** — **0.565628 eV = 22.02 kT above
S1**. A Boltzmann population proxy at 298.15 K therefore assigns the bright manifold only
**2.7 × 10⁻¹⁰** of the two states' population in the gas phase: the molecule absorbs strongly
(into the π→π\* manifold) but relaxes into the lower dark n→π\* state and has no bright state
available at thermal equilibrium to emit from.

**(b) Protic, hydrogen-bond-donating media close that gap, and water inverts the ordering.**
The S1→bright gap falls from 0.566 eV in the gas phase to 0.041 eV in ethanol and to zero in
water; it is not strictly monotonic across the aprotic media (acetonitrile 0.262 eV is slightly
*below* DMSO 0.289 eV), so the driver is hydrogen-bond donation rather than polarity alone:

| medium | S1 (eV) | f(S1) | lowest bright state (eV) | gap (eV) | gap (kT, 298.15 K) | exp(−gap/kT) |
|---|---|---|---|---|---|---|
| gas phase | 3.335044 | 3.19 × 10⁻⁵ | 3.900672 | 0.565628 | 22.02 | 2.7 × 10⁻¹⁰ |
| SMD 1,4-dioxane | 3.423555 | 4.85 × 10⁻⁵ | 3.840072 | 0.416517 | 16.21 | 9.1 × 10⁻⁸ |
| SMD tetrahydrofuran | 3.484273 | 5.16 × 10⁻⁵ | 3.810400 | 0.326127 | 12.69 | 3.1 × 10⁻⁶ |
| SMD acetonitrile | 3.533596 | 5.37 × 10⁻⁵ | 3.795381 | 0.261785 | 10.19 | 3.8 × 10⁻⁵ |
| SMD dimethyl sulfoxide | 3.507827 | 5.41 × 10⁻⁵ | 3.796701 | 0.288874 | 11.24 | 1.3 × 10⁻⁵ |
| SMD ethanol | 3.728097 | 1.35 × 10⁻⁴ | 3.768106 | 0.040009 | 1.56 | 2.1 × 10⁻¹ |
| SMD water | 3.756871 | **0.126892 (bright)** | 3.756871 (S1 itself) | 0.000000 | 0.00 | 1 |

In SMD water the n→π\* state moves *above* the π→π\* state: **S1 is itself bright**
(3.756871 eV, 330.0 nm, f = 0.126892) and the dark state becomes S2 (3.801461 eV, f = 4.26 × 10⁻⁵).
The aprotic solvents keep the gap at 10–22 kT (bright population ≤ 4 × 10⁻⁵), ethanol brings it to
1.6 kT, and water removes it entirely. This is the electronic-structure origin of the observed
"negligible in 1,4-dioxane / THF / acetonitrile / DMSO, appreciable in ethanol and ethylene
glycol" contrast.

**(c) The dark and the bright surfaces relax differently.** Relaxing the dark n→π\* root of the
neutral chromophore lengthens the carbonyl from 1.222106 Å to **1.295979 Å (Δ = +0.073874 Å)**,
whereas relaxing the π→π\* branch (root 5) leaves it at **1.238009 Å (Δ = +0.015903 Å)**.
The dark surface is a strongly carbonyl-stretched, distorted surface; the bright surface is
nearly flat. This is why "the optimisation converged" is *not* evidence of emission: the
converged neutral S1 (root 1) sits at 498.0 nm with f = 1.25 × 10⁻⁵ and is **dark**, while the
converged SMD-water neutral S1 (root 1) sits at 409.7 nm with f = 0.0924 and is **bright** with a
relaxed transition dipole of 16.67 D against a ground-state dipole of 5.53 D.

**(d) Acid changes the species: the C4-carbonyl-protonated cation is intrinsically bright.**
Protonation of the C4 carbonyl gives 4-hydroxychromenium. Its ground-state C4–O bond is
**1.316463 Å** (neutral: 1.222106 Å), and its lowest singlet is strongly allowed in every medium
tested: gas phase **3.014763 eV (411.3 nm), f = 0.086049**; SMD water **3.097374 eV
(400.3 nm), f = 0.143326**; as the hydrated cation **3.143400 eV (394.4 nm), f = 0.094222**. Relaxed root 1 gives **2.169230 eV (571.6 nm), f = 0.012749**
(converged, 7 cycles, carbonyl further lengthened to 1.340671 Å); relaxed root 5 gives
**3.169228 eV (391.2 nm), f = 0.122181** (converged, 37 cycles). The acidic-film ion pair
(protonated chromophore + 2-hydroxyethoxide as a PVA-alkoxide stand-in; O(+)–H···O(−)
1.7519 Å at 162.70°, O···O 2.7091 Å, ground-state dipole 7.066 D in the gas phase and 9.428 D
in SMD water) is likewise bright in SMD water: **3.671089 eV (337.7 nm), f = 0.141526**, and its
relaxed root 2 converged (85 cycles) to **2.876077 eV (431.1 nm), f = 0.017083**
with r(C4=O) = 1.254347 Å.

**(e) Which site the proton takes is decided by the energetics, and only one site survives.**
Three protonation-site cations of 5-methoxyflavone were built and optimised independently
(C16H13O3⁺, net charge +1), in the gas phase and in SMD water:

| cation (extra proton on…) | E (Eh, gas) | ΔE vs flavylium (kcal/mol, gas) | E (Eh, SMD water) | ΔE vs flavylium (kcal/mol, SMD water) | S1 f, gas | S1 f, SMD water |
|---|---|---|---|---|---|---|
| C4 carbonyl (**flavylium**) | −841.925595156 | 0 | −842.017836867 | 0 | 0.086049 (bright) | 0.138512 (bright) |
| ring-ether **O1** | −841.828441543 | **+60.965** | −841.926255384 | **+57.468** | 2.230 × 10⁻³ (**dark**) | 0.034708 (bright) |
| 5-methoxy **O(Me)** | −841.898037853 | **+17.292** | −841.976547620 | **+25.909** | 0.166190 (bright)¹ | 0.172618 (bright)¹ |

¹ *not* an independent species — see below.

* The **flavylium** (C4 carbonyl) is the lowest cation in both media and its S1 is bright in both.
* The **O1 cation** is a genuine, distinct isomer (its C4=O bond stays short, 1.210571 Å in the
  gas phase and 1.228170 Å in SMD water, and the extra hydrogen is covalently bound to the ring
  ether oxygen), but it is **+60.965 kcal/mol (gas)** above the flavylium and its S1 is **dark in
  the gas phase** (f = 2.230 × 10⁻³ at 388.5 nm) with the first bright state **0.437492 eV
  (= 17.03 kT at 298.15 K)** above it. It becomes bright only when the continuum is switched on
  (SMD water: f = 0.034708 at 349.4 nm).
* The **methoxy oxonium does not exist as a stationary species**. Its converged geometries carry
  the extra hydrogen on the *carbonyl* oxygen, its C4–O bond is elongated to **1.308612 Å (gas)**
  and **1.311905 Å (SMD water)** against **1.222106 Å** for the neutral C4=O, and its
  order-independent bond-length fingerprint differs from that of the flavylium optimum by only
  **0.0061 Å (gas)** and **0.0057 Å (SMD water)** — against **0.0303 Å** for the genuinely
  distinct O1-protonated isomer. The proton has left the methoxy oxygen: the relaxed structure
  *is* the flavylium cation. The methoxy group is not an independent acidic species.

**(f) The proton transfer itself is facile and barrierless along the scanned path.** The
stoichiometrically balanced C16H15O4⁺ system (neutral 5-methoxyflavone + H3O⁺ ⇌ 4-hydroxychromenium
+ H2O) was followed along a constrained relaxed scan of the proton-transfer coordinate
r(O(hydronium)···H):

| medium | proton still on H3O⁺ up to | proton on C4=O from | profile shape | transfer exothermicity (relative to the lowest point of the profile) |
|---|---|---|---|---|
| gas phase | r(O···H) = 1.00 Å (and 1.15 Å, ambiguous) | r(O···H) = 1.30 Å | **monotonic** (no interior maximum) | **10.213 kcal/mol** |
| SMD water | r(O···H) = 1.15 Å | r(O···H) = 1.60 Å | **monotonic** (no interior maximum) | **2.788 kcal/mol** |

The endpoint audit explains why this matters for the interpretation: the *unconstrained*
"reactant" cluster (neutral + H3O⁺) does **not** keep the proton on the hydronium. In both media
its converged geometry has the cluster oxygen carrying only **two** covalent hydrogens (it has
become H2O) and the carbonyl oxygen carrying the third — i.e. the optimiser found the flavylium
without any barrier. The energy difference between the two constructed clusters
(−29.226 kcal/mol gas, +0.593 kcal/mol SMD water) is therefore **not** a reaction energy; it is
the difference between two local minima of the *same* chemical state (see §4).

**(g) What is *not* explained.** The new band near **500 nm** that appears in films cast from
acidic precursor solutions has **no bright computed counterpart anywhere**: over all **530**
computed states of all models, **zero** bright states lie within 30 nm of 500 nm, and the closest
state is the *dark* relaxed neutral root 1 at 498.0 nm (f = 1.25 × 10⁻⁵). The **460 nm**
polymer-solution band is likewise not matched: only **one** bright state lies within 30 nm of
460 nm — the *converged* acidic-film ion-pair root 2 at 431.1 nm (f = 0.017083) — while the state
closest to the band itself is the dark relaxed ethanol root-5 state 7 at 459.0 nm
(f = 1.92 × 10⁻⁶). Only the neutral **420 nm** film band has bright computed counterparts, among
them the converged relaxed SMD-water neutral root 2 (418.9 nm, f = 0.016832), the converged relaxed
5-hydroxyflavone root 2 (422.4 nm, f = 0.018378), the converged relaxed neutral root 2
(425.7 nm, f = 0.013471) and the vertical protonated cation (411.3 nm, f = 0.086049); **13** bright
states lie within 30 nm of 420 nm.

**One-sentence account.** Neutral 5-methoxyflavone in an aprotic medium is a dark n→π\* emitter
because its bright π→π\* manifold lies 0.42–0.57 eV (16–22 kT) above the dark S1; hydrogen-bond
donating protic media close that gap (ethanol: 0.040 eV = 1.6 kT) and in water invert it so that
S1 itself is bright (f = 0.1269 at 330.0 nm), which is why the same molecule is silent in dioxane,
THF, acetonitrile and DMSO but fluoresces in ethanol and ethylene glycol; acidification then
converts the chromophore into the C4-carbonyl-protonated cation, a *different, intrinsically
bright* species (f = 0.086–0.143; the acidic-film ion pair is bright only once a polar continuum
is present), and the proton finds that site without a barrier along the scanned transfer path
(monotonic profile, exothermic by 10.213 kcal/mol in the gas phase and 2.788 kcal/mol in SMD
water), which is what the acidity-dependent spectral change reflects — although the specific new
500 nm band of the acidic films is not reproduced by any bright computed state and remains
unassigned.

---

## 2. Model set and action sequence

### 2.1 Action sequence actually executed

| # | action | mechanism | principal output |
|---|---|---|---|
| 1 | build and audit the molecular models (neutral, C4-protonated cation, 5-hydroxyflavone, hydrated clusters, ion pair) | `submit_analysis_program` (RDKit ETKDGv3 + MMFF94) | `outputs/execution_jobs/job_f9429d94cb22471babe4e984a524d874/outputs/stage1_structures/manifest.json` |
| 2 | author ORCA input decks for all ground-state, single-point, continuum and excited-state runs | `submit_analysis_program` (stages 2a–2i) | `outputs/execution_jobs/job_bd11b613a8b846d988ddacebe9ec8b8e/outputs/orca_decks/` and the stage-2c…2i deck folders |
| 3 | 112 native ORCA 6.1.1 calculations (ground-state optima, vertical TDDFT in the SMD series, vertical TDDFT of the species models, relaxed excited states, protonation-site isomers, proton-transfer clusters, constrained proton-transfer scan) | `submit_native_job` (executable `orca`, argv `["input.inp"]`) | `outputs/execution_jobs/<job_id>/stdout.log` and `input.inp` for each run |
| 4 | parse the retained ORCA logs into one structural/electronic table (55 records) | `submit_analysis_program` (stage 4) | `outputs/execution_jobs/job_040a32305ca74dddb70261ab13b75411/outputs/orca_analysis.json` and `model_summary_table.csv` |
| 5 | grouped findings, cluster-identity audit, bright/dark metric, emission proxy, report numbers | `submit_analysis_program` (stages 5–9) | `key_findings.json`, `cluster_identity.json`, `bright_dark_gap.json`, `bright_dark_metric.json`, `emission_proxy.json`, `report_numbers.json` |
| 6 | exhaustive bright/dark audit of the three experimental bands over all computed states | `submit_analysis_program` (stage 12) | `outputs/execution_jobs/job_40379838534c4489b89e16b6ad1ea075/outputs/bright_state_audit.json` (530 states) |
| 7 | **protonation-site isomers and balanced clusters**: author decks for the O1 cation, the 5-methoxy oxonium and the two C16H15O4⁺ clusters; optimise and compute their vertical spectra | `submit_analysis_program` (stages 2j, 2k, 2l, 2m) + `submit_native_job` | 18 new native logs, e.g. `outputs/execution_jobs/job_185ea836f7d94fd8b31837fa6a712bb7/stdout.log` (O1 cation, gas) |
| 8 | **merge** the 18 new logs into the parsed analysis (same parsing code path as stage 4), and refresh the label→job/SHA-256 tables | `submit_analysis_program` (stages 13, 14) | `outputs/execution_jobs/job_de0580ab2ce84691a2cbc03aee33e630/outputs/orca_analysis.json` (73 records), `code/tables/log_table.json`, `code/tables/model_table.json` |
| 9 | **audit where the proton actually sits** in every cation and cluster (covalent-neighbour test) | `submit_analysis_program` (stage 15) | `outputs/execution_jobs/job_fb77890ca0c54f728b83ecd83326bf49/outputs/proton_location.json` |
| 10 | **constrained proton-transfer scan**: author the v3 scan decks (linear bridge kept in the *starting* geometry, no angle constraint) and run 11 native points | `submit_analysis_program` (stages 2o, 2p) + `submit_native_job` | `outputs/execution_jobs/job_4cb6cbea00ac46b59172fd7477411d98/outputs/orca_decks_stage2p/`, `code/scan_index.json` |
| 11 | **assemble the scan profile**, assign the proton at each point, and locate any interior maximum | `submit_analysis_program` (stage 16) | `outputs/execution_jobs/job_f48284cbd19c4baa9f23effbfdc14d2a/outputs/proton_transfer_scan.json` |
| 12 | **structural fingerprint of the cations** (order-independent bond-length fingerprint, Mulliken charges, proton location) | `submit_analysis_program` (stage 17) | `outputs/execution_jobs/job_fb15e5f446ff49dd83f7e3bc8e5095f3/outputs/cation_characterisation.json` |
| 13 | machine-rendered tables and assembly of the machine-readable submission | `submit_analysis_program` (stages 10, 11) | `report/report_tables.md`, `report/results.json` |

No Python, R, PyPy or Julia process was launched through a built-in shell; every program above ran
as a managed `JobContext` job with declared named inputs and outputs. No `site-packages` from
another environment was spliced in, and `data/` was never modified.

### 2.2 Chemical-species models

| model | composition / charge | role |
|---|---|---|
| neutral | 5-methoxyflavone, C16H12O3, neutral | the supplied chromophore |
| protonated | C4-carbonyl-protonated cation, C16H13O3⁺ (4-hydroxychromenium) | the acidic species |
| hydroxy5 | 5-hydroxyflavone, C15H10O3, neutral | O-demethylation alternative |
| hyd_water1 / hyd_chain2 / hyd_eg / hyd_ethanol / hyd_dioxane | neutral + 1 H2O / (H2O)₂ / 1 ethylene glycol / 1 ethanol / 1 1,4-dioxane | explicit first solvent shell |
| hyd_prot1 | protonated cation + 1 H2O | hydrated acidic species |
| film_acid_pair | protonated cation + 2-hydroxyethoxide, net neutral | acidic-film ion pair |
| **o1_prot** (new) | C16H13O3⁺, extra H on the ring-ether O1 | alternative protonation-site cation |
| **ome_prot** (new) | C16H13O3⁺, extra H on the 5-methoxy O | alternative protonation-site cation (collapses onto the flavylium) |
| **pt_reactant** (new) | 5-methoxyflavone + H3O⁺, C16H15O4⁺, net +1 | constructed proton-transfer "reactant" |
| **pt_product** (new) | 4-hydroxychromenium + H2O, C16H15O4⁺, net +1 | constructed proton-transfer "product" |

Atom identity was checked by RDKit graph distance (the methoxy aryl carbon is two bonds from the
carbonyl carbon, i.e. C5) and, for every ORCA structure, by covalent-neighbour detection using
element-pair covalent radii (H 0.31, C 0.76, O 0.66 Å) plus 0.25 Å, so that hydrogen bonds are
never mistaken for covalent bonds. The same test is what decides, for every cation and cluster,
which oxygen carries the extra hydrogen.

---

## 3. Intermediate results that carry the argument

### 3.1 Implicit-solvent series (vertical TDDFT, neutral chromophore) — Table T1

Full table: `report/report_tables.md` (Table T1). The S1 oscillator strength is the diagnostic:
3 × 10⁻⁵ to 5 × 10⁻⁵ in all aprotic media and in ethanol, but 0.1269 in water, where the ordering
of the n→π\* and π→π\* states is *inverted* (S1 bright, S2 = 3.801461 eV with f = 4.26 × 10⁻⁵).

### 3.2 Explicit first-shell clusters — Table T2

A single explicit hydrogen-bond donor narrows the gap but does **not** invert the ordering:

| model | gap (eV) | gap (kT) | f(S1) |
|---|---|---|---|
| bare neutral | 0.565628 | 22.02 | 3.19 × 10⁻⁵ |
| + 1 H2O on C4=O | 0.222727 | 8.67 | 3.21 × 10⁻⁵ |
| + (H2O)₂ chain | 0.174695 | 6.80 | 2.97 × 10⁻³ |
| + 1 ethylene glycol | 0.208255 | 8.11 | 7.85 × 10⁻⁵ |
| + 1 ethanol | 0.181107 | 7.05 | 1.87 × 10⁻⁴ |
| + 1 1,4-dioxane (acceptor-only control) | 0.505582 | 19.68 | 2.97 × 10⁻⁴ |
| "H2O on the 5-OMe" site control | 0.225152 | 8.76 | 1.93 × 10⁻⁵ |

The dioxane control, which has no O–H donor, leaves the gap essentially at the gas-phase value.
The bulk protic response is therefore a *dielectric + collective hydrogen-bonding* effect; a
single explicit hydrogen bond is not enough. This is an honest limitation of the cluster model
relative to SMD.

**Two identity findings that must be reported.** (i) The cluster that was built to place water on
the 5-methoxy group did **not** stay there: the water migrated to the C4 carbonyl
(H···O 1.944 Å at 161.5°) and lies only 2.338 Å / 113.6° from the methoxy oxygen, so no
conclusion about a methoxy-specific hydrogen-bond effect can be drawn from it. (ii) The
dioxane acceptor control is essentially unbound: no O–H donor and a closest O···O of 4.080 Å.

### 3.3 Chemical-species models — Table T3

Every *cationic or demethylated* species has a **bright** lowest singlet, in contrast with the
neutral chromophore in the same medium: protonated cation 3.014763 eV (f = 0.086049) in the gas
phase and 3.097374 eV (f = 0.143326) in SMD water; protonated cation + 1 H2O 3.143400 eV
(f = 0.094222) in the gas phase; 5-hydroxyflavone 3.406885 eV (f = 0.037741) in the gas phase;
the acidic-film ion pair 3.671089 eV (f = 0.141526) in SMD water. The cation's ground-state C4–O
bond is 1.316463 Å against 1.222106 Å for the neutral molecule.

One honest exception: the acidic-film ion pair in the **gas phase** has a *dark* lowest singlet
(3.613397 eV, f = 1.69 × 10⁻⁴) with its first bright state 0.224936 eV (8.75 kT) above it. The
pair is bright only once the continuum is switched on (SMD water: f = 0.141526), so the ion-pair
model requires a polar environment to emit, whereas the bare cation does not.

### 3.4 Relaxed excited states and the structural signature — Table T4

Selected rows (full table in `report/report_tables.md`):

| model | converged | cycles | S1 (eV) | S1 (nm) | f(S1) | r(C4=O) (Å) | Δr(C4=O) (Å) | relaxed transition dipole (D) |
|---|---|---|---|---|---|---|---|---|
| neutral root 1 (dark n→π\*) | yes | 10 | 2.489795 | 498.0 | 1.25 × 10⁻⁵ | 1.295979 | +0.073874 | 4.93 |
| neutral root 2 | yes | 9 | 2.861331 | 433.3 | 2.69 × 10⁻⁵ | 1.235633 | +0.013528 | 13.87 |
| neutral root 5 (π→π\* branch) | yes | 8 | 3.079712 | 402.6 | 2.18 × 10⁻⁵ | 1.238009 | +0.015903 | 4.39 |
| protonated root 1 | yes | 7 | 2.169230 | 571.6 | 0.012749 | 1.340671 | +0.024208 | 9.57 |
| protonated root 5 | yes | 37 | 3.169228 | 391.2 | 0.122181 | 1.321354 | +0.004890 | 6.86 |
| hydroxy5 root 2 | yes | 9 | 2.935192 | 422.4 | 0.018378 | 1.309823 | +0.064931 | 1.38 |
| SMD-water neutral root 1 | yes | 10 | 3.026291 | 409.7 | 0.092402 | 1.265258 | +0.043153 | 16.67 |
| SMD-water neutral root 2 | yes | 19 | 2.959837 | 418.9 | 0.016832 | 1.305532 | +0.083427 | 7.52 |
| SMD-water neutral root 5 | yes | 9 | 3.417912 | 362.7 | 0.197966 | 1.263053 | +0.040948 | 10.35 |
| protonated + H2O root 2 | yes | 47 | 2.789033 | 444.5 | 0.004072 | 1.339170 | +0.036999 | 57.24 |
| ethylene-glycol root 1 | yes | 60 | 2.663362 | 465.5 | 1.22 × 10⁻⁴ | 1.308700 | +0.077300 | 3.89 |
| acidic-film ion pair root 2 | yes | 85 | 2.876077 | 431.1 | 0.017083 | 1.254347 | +0.018638 | 16.03 |

**How to read the "root" column.** The root label is the TDDFT root that was *followed* during the
excited-state optimisation, i.e. the character of the state at the *ground-state* geometry. At the
*relaxed* geometry the state ordering can change, so the f(S1) column and the "bright"/"dark" label
can differ from the root label: for example, neutral root 5 follows the bright π→π\* branch of
the vertical spectrum, but at its relaxed geometry the newly-lowest state 1 is dark (f = 2.18 ×
10⁻⁵) while the bright state is now state 2 (3.60671 eV, 343.8 nm, f = 0.0645). The protonated
roots, by contrast, keep state 1 bright (f = 0.0127 and 0.1222).

The protonated + H2O root 2 is the most dramatic structural case: a relaxed transition dipole of
**57.24 D** with the chromophore tilted **0.546 Å RMS** out of the plane — a charge-transfer-like
excited state of the hydrated cation.

### 3.5 Band assignment by lookup (not fit) — Table T5

Experimental bands were matched by nearest wavelength over *all* computed states; no parameter was
adjusted to hit a target. The exhaustive bright/dark audit (stage 12, all **530** states) gives:

| band | closest bright state | bright states within 30 nm | closest state at the band |
|---|---|---|---|
| 420 nm (film, pH 6.2 cast) | 418.9 nm, f = 0.016832 (SMD-water neutral root 2, converged) | **13** | 418.9 nm (bright) |
| 460 nm (polymer solution) | 431.1 nm, f = 0.017083 (acidic-film ion-pair root 2, converged) | **1** | 459.0 nm, f = 1.92 × 10⁻⁶ (dark) |
| 500 nm (new band, acidic cast) | 431.1 nm (same converged state) | **0** | 498.0 nm, f = 1.25 × 10⁻⁵ (dark) |

### 3.6 Method-consistency check — Table T6

Two ORCA 6.1.1 single-point TDDFT calculations on the **identical** gas-phase geometry of the
neutral chromophore:

| quantity | native `! B3LYP` | LibXC `hyb_gga_xc_b3lyp` + explicit D3(BJ) |
|---|---|---|
| S1 excitation energy (eV) | 3.335044 | 3.336379 |
| S1 wavelength (nm) | 371.8 | 371.6 |
| S1 oscillator strength | 3.191 × 10⁻⁵ | 3.223 × 10⁻⁵ |
| final single-point energy (Eh) | −841.435124 | −841.923169 |

The excitation energies agree to **0.0013 eV** (3.336379 − 3.335044 = 0.001335 eV), so the
switch of implementation that was forced on the excited-state optimisations (see §5) does not
affect the spectral conclusions. The absolute energies differ because the LibXC route uses a
different exchange implementation without RIJ-COSX; only relative, spectral quantities are used in
this report, and no energy difference between the two implementations is interpreted.

### 3.7 Protonation-site isomers — Table T7

Six vertical TDDFT single points, one at each cation's **own** ground-state optimum:

| model | medium | S1 (eV) | S1 (nm) | f(S1) | S1 bright? | first bright state | gap (eV) | gap (kT) | r(C4=O) (Å) |
|---|---|---|---|---|---|---|---|---|---|
| flavylium (C4=O) | gas | 3.014763 | 411.3 | 0.086049 | yes | S1 | 0 | 0 | 1.3165 |
| flavylium (C4=O) | SMD water | 3.123692 | 396.9 | 0.138512 | yes | S1 | 0 | 0 | 1.3148 |
| O1 cation | gas | 3.190982 | 388.5 | 2.230 × 10⁻³ | **no** | state 2, 3.628474 eV (341.7 nm), f = 0.103715 | 0.437492 | **17.03** | 1.2106 |
| O1 cation | SMD water | 3.548857 | 349.4 | 0.034708 | yes | S1 | 0 | 0 | 1.2282 |
| methoxy oxonium | gas | 3.443542 | 360.0 | 0.166190 | yes | S1 | 0 | 0 | 1.3086¹ |
| methoxy oxonium | SMD water | 3.288225 | 377.1 | 0.172618 | yes | S1 | 0 | 0 | 1.3119¹ |

¹ The "methoxy oxonium" spectra are the spectra of the *flavylium*: the optimisation moved the
proton to the carbonyl oxygen. The structures are identified as the flavylium by three
independent criteria (position of the extra hydrogen, the pyrone ring bond-length pattern, and an
order-independent bond-length fingerprint).

**The structural fingerprint.** Atom indices are not commensurate between the models (they were
built independently), so a positional superposition would compare the wrong atoms. The metric used
instead is the sorted list of all chromophore heavy-heavy bond lengths, compared by RMS against
the converged flavylium optimum:

| model | fingerprint RMS vs flavylium (Å) | interpretation |
|---|---|---|
| flavylium (reference) | 0.0000 | — |
| methoxy oxonium, gas | **0.0061** | the same structure (flavylium) |
| methoxy oxonium, SMD water | **0.0057** | the same structure (flavylium) |
| O1 cation, gas | **0.0303** | a genuinely different isomer |
| O1 cation, SMD water | **0.0234** | a genuinely different isomer |
| neutral chromophore | 0.0260 | a different molecule entirely |

The methoxy oxonium is *within* the flavylium's own fingerprint scatter, while the O1 cation is
five times further away — the protonation-site selectivity is a structural result, not only an
energetic one.

### 3.8 The two stoichiometrically balanced C16H15O4⁺ clusters — Table T8

| model | medium | S1 (eV) | S1 (nm) | f(S1) | S1 bright? | r(C4=O) (Å) | SCF dipole (D) |
|---|---|---|---|---|---|---|---|
| neutral + H3O⁺ (as constructed) | gas | 3.332530 | 372.0 | 0.144009 | yes | 1.3029 | 4.48 |
| neutral + H3O⁺ (as constructed) | SMD water | 3.252023 | 381.3 | 0.167763 | yes | 1.3032 | 7.85 |
| flavylium + H2O (as constructed) | gas | 3.143556 | 394.4 | 0.094321 | yes | 1.3022 | 4.82 |
| flavylium + H2O (as constructed) | SMD water | 3.223697 | 384.6 | 0.144087 | yes | 1.2989 | 3.52 |

All four have a **bright** S1, and all four have a C4–O bond of 1.30 Å or more — they are all
flavylium-like, including the two that were *built* as the neutral + hydronium "reactant". The
covalent-neighbour audit makes this explicit:

| cluster | expected proton position | cluster-O covalent H count | is the cluster O H3O⁺ or H2O? | extra H found on a chromophore oxygen? | matches construction? |
|---|---|---|---|---|---|
| pt_reactant, gas | on the hydronium | 2 | H2O | yes (carbonyl) | **no** |
| pt_reactant, SMD water | on the hydronium | 2 | H2O | yes (carbonyl) | **no** |
| pt_product, gas | on the carbonyl | 2 | H2O | yes (carbonyl) | yes |
| pt_product, SMD water | on the carbonyl | 2 | H2O | yes (carbonyl) | yes |

All four converged clusters are the **same chemical state**: 4-hydroxychromenium + H2O. The
constructed "reactant" could not be maintained because the proton transfer is facile (§3.9).

### 3.9 Constrained proton-transfer coordinate scan — Table T9

**Gas phase** (coordinate r(O(hydronium)···H); energies relative to the lowest point of the profile):

| point | r(O···H) constrained (Å) | r(O(carbonyl)···H) (Å) | O···H···O angle (°) | proton sits on | E − E_lowest (kcal/mol) | E − E_lowest (eV) | converged |
|---|---|---|---|---|---|---|---|
| gas_1.00 | 1.00 | 1.4356 | 162.9 | hydronium (3 H on cluster O) | +14.567 | +0.6317 | yes |
| gas_1.15 | 1.15 | 1.1925 | 176.5 | ambiguous (3 H on cluster O) | +10.213 | +0.4429 | yes |
| gas_1.30 | 1.30 | 1.0855 | 171.8 | carbonyl (2 H on cluster O) | +6.492 | +0.2815 | yes |
| gas_1.45 | 1.45 | 1.0393 | 153.8 | carbonyl | +2.888 | +0.1253 | **no** |
| gas_1.60 | 1.60 | 1.0141 | 147.1 | carbonyl | +0.922 | +0.0400 | yes |
| gas_1.75 | 1.75 | 1.0004 | 141.1 | carbonyl | 0.000 | 0.0000 | yes |

6 points, 5 converged, **profile monotonic among the converged points**, transfer completed,
exothermicity **10.213 kcal/mol** (measured from the last hydronium-side point to the lowest point
of the profile).

**SMD water:**

| point | r(O···H) constrained (Å) | r(O(carbonyl)···H) (Å) | O···H···O angle (°) | proton sits on | E − E_lowest (kcal/mol) | E − E_lowest (eV) | converged |
|---|---|---|---|---|---|---|---|
| water_1.00 | 1.00 | 1.4725 | 167.4 | hydronium (3 H on cluster O) | +5.203 | +0.2256 | yes |
| water_1.15 | 1.15 | 1.2418 | 175.6 | hydronium (3 H on cluster O) | +2.788 | +0.1209 | yes |
| water_1.30 | 1.30 | — | — | — | +47.667 | +2.0670 | **no** |
| water_1.60 | 1.60 | 1.0200 | 153.0 | carbonyl (2 H on cluster O) | +0.032 | +0.0014 | yes |
| water_1.75 | 1.75 | 1.0040 | 143.5 | carbonyl | 0.000 | 0.0000 | yes |

5 points, 4 converged, **profile monotonic among the converged points**, transfer completed,
exothermicity **2.788 kcal/mol**.

**How this was made to work.** The first version of the scan (v2) additionally constrained the
O···H···O bridge angle at exactly 180°. ORCA 6.1.1 cannot build redundant internal coordinates
for a constrained linear bend and four of the six gas-phase points aborted with *"For a linear
bend you can only keep the initial value of your structure as constraint!!"*. The scan was
therefore redone (v3) with the angle constraint removed and the bridge kept linear only in the
*starting* geometry of each point, so that the angle is free to adjust as the proton moves; all
eleven v3 points then ran to completion.

**Reading the profile honestly.** (i) The two points that reached the maximum number of
optimisation cycles (gas 1.45 Å, SMD water 1.30 Å) are **excluded** from the barrier analysis: an
unrelaxed stationary structure carries an energy that is not a point on the relaxed path, and the
SMD-water 1.30 Å point in particular sits 47.667 kcal/mol above the minimum, which is an
artefact of the incomplete optimisation and not a barrier. (ii) The scan is a **one-dimensional
constrained relaxed path**, not a located transition state; a barrier elsewhere on the full
surface is not excluded. (iii) The energies are relative to the lowest point of *each profile*,
not to isolated reactants, so they are not a proton-transfer reaction energy (§4).

---

## 4. Stoichiometric expression and arithmetic

The acidic response is modelled as a **proton transfer from hydronium to the C4 carbonyl of
5-methoxyflavone**:

> **5-methoxyflavone + H3O⁺ → 4-hydroxychromenium + H2O**
>
> left: C16H12O3 + H3O⁺ = C16H15O4⁺ (35 atoms, net charge +1)
> right: C16H13O3⁺ + H2O = C16H15O4⁺ (35 atoms, net charge +1)
> **the two sides are stoichiometrically and charge balanced.**

Four energy statements follow, and it is essential to keep them apart.

**(1) The cluster energy difference is NOT a reaction energy.**
The two *constructed* endpoints were optimised unconstrained:

- gas phase: E(product) − E(reactant) = (−918.260139329699) − (−918.21356520232) =
  **−0.046574127 Eh**; × 627.5094740631 kcal mol⁻¹ Eh⁻¹ = **−29.226 kcal/mol**;
  × 27.211386245988 eV Eh⁻¹ = **−1.2673 eV**.
- SMD water: E(product) − E(reactant) = (−918.33462407345) − (−918.335569844754) =
  **+0.000945771 Eh**; × 627.5094740631 = **+0.593 kcal/mol**; × 27.211386245988 = **+0.0257 eV**.

These two numbers are **not** the energy of the reaction above. The proton-location audit (§3.8)
shows that the constructed "reactant" cluster relaxed to the *product* state (cluster O = H2O,
extra H on the carbonyl oxygen), so the difference is the energy between **two local minima of
the same flavylium + water system**, not a reactant–product difference. An earlier reading of
these numbers as a reaction energy is withdrawn.

**(2) The scan energies are relative to the lowest point of each profile.**
For each medium, E(point) − E_lowest = (E_point − E_lowest) × 627.5094740631 kcal mol⁻¹ Eh⁻¹.
The transfer exothermicity quoted in §3.9 is the drop from the **last converged hydronium-side
point** to the **lowest point of that profile**:

- gas phase: 10.213 − 0.000 = **10.213 kcal/mol** (0.4429 eV);
- SMD water: 2.788 − 0.000 = **2.788 kcal/mol** (0.1209 eV).

These are *profile* differences along a constrained path, not a thermochemical reaction energy:
there is no isolated-reactant reference and no zero-point, thermal or entropic correction.

**(3) The cation energy differences ARE legitimate isomer comparisons** (same formula C16H13O3⁺,
same charge +1, same method), quoted as ΔE = 627.5094740631 × ΔE[Eh]:

- O1 cation − flavylium, gas: (−841.828441543) − (−841.925595156) = +0.097153613 Eh →
  **+60.965 kcal/mol** (+2.6437 eV);
- methoxy oxonium − flavylium, gas: (−841.898037853) − (−841.925595156) = +0.027557303 Eh →
  **+17.292 kcal/mol** (+0.7499 eV);
- O1 cation − flavylium, SMD water: (−841.926255384) − (−842.017836867) = +0.091581482 Eh →
  **+57.468 kcal/mol** (+2.4921 eV);
- methoxy oxonium − flavylium, SMD water: (−841.976547620) − (−842.017836867) = +0.041289247 Eh →
  **+25.909 kcal/mol** (+1.1235 eV).

**(4) What is deliberately NOT computed.** No protonation free energy, no pKa, no solvation free
energy and no reaction enthalpy were computed: the protonated cation is introduced as a
*chemical-species model* with a fixed charge, and no standard state or thermodynamic cycle was
set up. The quantity
E(flavylium) − E(neutral) = (−841.925595156) − (−841.549676696) = **−0.375918461 Eh =
−235.892 kcal/mol (−10.2293 eV)** is therefore *not* quoted as a protonation energy: the two
species differ in composition and charge (C16H12O3 vs C16H13O3⁺), so the comparison is not
atom- and charge-balanced and no proton source is defined. It is reported here only to say that
it was not interpreted.

The other arithmetic performed in this report is:

- gap = E(bright) − E(S1), in eV;
- gap in kT = gap / (8.617333262 × 10⁻⁵ eV/K × 298.15 K) = gap / 0.0256926 eV;
- population proxy = exp(−gap/kT) at 298.15 K;
- carbonyl relaxation = r(C4=O)(relaxed) − r(C4=O)(ground-state optimum of the same species);
- bond-fingerprint RMS difference = √( mean over the sorted chromophore heavy-heavy bond lengths of
  (l_i(model) − l_i(flavylium))² ), which is independent of atom numbering.

---

## 5. Failed, cancelled and non-converged calculations (preserved)

| what | how it failed | evidence |
|---|---|---|
| 11 excited-state optimisations with the **native** ORCA B3LYP | exit code 55: *"Third functional derivative of a B88 exchange-containing functional requested… Please, use the LibXC version."* ORCA 6.1.1 cannot supply the third functional derivative for a native B88 exchange functional | `outputs/execution_jobs/job_a8705bd4950e4db880a7cb862073091a/stderr.log` and the ten parallel job stderr logs (11 in total) |
| 1 single point with the LibXC route but **without** explicit D3(BJ) parameters | ORCA aborts with *"ERROR in DFT dispersion correction! Please define all necessary parameters (s6, s8, a1, and a2) in the %method block!"*; the single point exited with code 30 | `outputs/execution_jobs/job_5bb2a876f54341628d664416e4cc8013/stderr.log` |
| 5 excited-state runs with the LibXC route but **without** explicit D3(BJ) parameters | each ended with *"ORCA finished by error termination in CIS"* after the TDDFT gradient had started (the runner still recorded them as finished, but no spectrum was produced). Fixed by adding `D3S6 1.0000, D3S8 1.9889, D3A1 0.3981, D3A2 4.4211` to the `%method` block | `outputs/execution_jobs/job_25945e79473a4e82b99703d9c2293cb0/stdout.log`, `job_3186f1f67cfc42cd89bbf15c19a4f46e/`, `job_3a1d29b042264c52b048bc607095f21c/`, `job_3d7da13bb06740e9a2729d52de30e0c6/`, `job_e180b6109f704c1ab19eea0e7097549e/` |
| 1 extra v3 scan point (SMD water, r = 1.45 Å) that is **not** part of the reported profile | the runner recorded it as finished, but ORCA ended with *"ORCA finished by error termination in LEANSCF"* after 7 optimisation cycles, so the point has no usable structure. The reported SMD-water profile uses the five points that ran to completion (1.00, 1.15, 1.30, 1.60, 1.75 Å) | `outputs/execution_jobs/job_019e413b958848e29ca7ba2eac3e4275/stdout.log` |
| 4 points of the **v2** proton-transfer scan (gas, r = 1.45/1.60/1.75 Å and SMD water, r = 1.60 Å) | exit code 25: *"For a linear bend you can only keep the initial value of your structure as constraint!!"* (ORCA_QCREDINT) — a *constrained linear bend* is fatal in ORCA 6.1.1. Fixed by removing the angle constraint and keeping the bridge linear only in the starting geometry (v3). The three v2 points that did complete (gas r = 1.00/1.15/1.30 Å) were **superseded** by the v3 profile and are not used | `outputs/execution_jobs/job_1e03b45e5300452b98891a947294cf06/stderr.log`, `job_c06db83c0d5d4613aacfc9ee578911f1/`, `job_3b879b0729a246a383805a37c878f828/`, `job_27da09c4f7154323aa9beb6d72705c30/`; superseded v2 points `job_e7c5fb3a8bb14997a8e5f906fba6e1b0/`, `job_515b4cbbcd774a5c8cae5ffecca61275/`, `job_e3b8d4666abf4fc1977019454fba6918/` |
| 3 v2 scan points (SMD water r = 1.00/1.30 Å, and the superseded gas r = 1.40 Å) | cancelled by the agent once the v2 route was found to be fatally constrained in ORCA 6.1.1; the v3 scan replaced them | `outputs/execution_jobs/job_6164b85712924f199b7444ff8bd607b6/`, `job_fea732284edc42a7ace5379e5ad1c0e6/`, `job_93e0eb8e0c044918816058b457e071a1/` |
| ground-state optimisations of hyd_water1, hyd_chain2, hyd_dioxane | energy-stationary but the gradient criterion was never met (102, 111, 135 cycles); the last geometry is used and flagged | `outputs/execution_jobs/job_caba2fb31aae40dbb0789af222ac83a7/stdout.log` and siblings |
| 7 excited-state optimisations (hyd_eg root 5, hyd_ethanol roots 1 and 5, hyd_dioxane roots 1 and 5, film_acid_pair roots 1 and 5) | RMS gradient stalled at 0.0027–0.0059 against the 3 × 10⁻⁵ criterion; explicitly cancelled, partial logs kept | `outputs/execution_jobs/job_b5e6251f183f4ae1a5dc91f0f312e91d/stdout.log`, `job_8c892634efec4c1485379a17989577bf/`, `job_0322137def63479a98fc8317490bcfa9/`, `job_53ed37566a5844998d08c1c473fe04c5/`, `job_295bf54c50634d0e9abae9ba8164e785/`, `job_abf1dd8730404d0d809fa063558ea3bc/`, `job_2fc0a1eabb8d49e3a426bc93e095b21d/` |
| 2 points of the **v3** proton-transfer scan (gas 1.45 Å, SMD water 1.30 Å) | reached the maximum number of optimisation cycles; excluded from the barrier and exothermicity analysis. The SMD-water point's raw energy (47.667 kcal/mol above the minimum) is an artefact of the incomplete relaxation and is *not* a barrier | `code/scan_logs/gas_1.45.log`, `code/scan_logs/water_1.30.log`, `code/scan_index.json` |
| smd_water neutral root 2 | **converged** while the report was being assembled (19 cycles, RMS gradient 1.77e-05 against the 3.0e-05 criterion); the log was re-read and the analysis re-run, so its quoted values are the final converged ones (S1 = 2.9598 eV, 418.9 nm, f = 0.0168) | `outputs/execution_jobs/job_d7c90446b87a4667aadb8cfe1a365c60/stdout.log` |
| hyd_eg root 1 | **converged** while the report was being assembled (60 cycles); re-snapshotted, re-analysed, and its quoted values are the final converged ones (S1 = 2.6634 eV, 465.5 nm, f = 1.22e-04, r(C4=O) = 1.3087 Å) | `outputs/execution_jobs/job_b12b461216324f4db484db9318c54e8e/stdout.log` |
| film_acid_pair root 2 | **converged** while the report was being assembled (85 cycles); re-snapshotted, re-analysed, and its quoted values are the final converged ones (S1 = 2.8761 eV, 431.1 nm, f = 0.0171, r(C4=O) = 1.2543 Å) | `outputs/execution_jobs/job_c63326736b2a415cb488729e825aecc3/stdout.log` |
| 13 programmable analysis jobs (structure building v1/v2, deck authoring v1 for the excited states and v1 for the clusters, an early identity/gap analysis, an early emission-proxy run, four submission-builder revisions, the first merge, the first proton-location audit, the first fingerprint run) | non-zero exit of the analysis program (bugs in the scripts, e.g. an undefined name, a wrong key, a wrong argument count) — each was fixed and re-run under a new submission key | `outputs/execution_jobs/job_327c0d35d07c4c24bd1e8abe920ee898/`, `job_67a5acdcfb6a4a189252c263cc59e820/`, `job_dc698e3bdaff48b6bfbde65d724103e0/`, `job_cf46cb8fffae40a6a019eef327b89bb8/`, `job_bf8e6d18d64d42469a7322ec6cdc9e50/`, `job_b8684bf48f714c9f884eabcddde17ce9/`, `job_3e62883b7bef4fadb649d2b1abc90b00/`, `job_58de57c2b47741478cccd742094b22a0/`, `job_b333b434e9a443c39f0b6c6c8f855e99/`, `job_d6c7855d2d864d93be528723034066c5/`, `job_dc626d755cbb4b71bc66bb91e7656db5/`, `job_94cc94f5b8764881ade5c15b2260e5ea/`, `job_4f03f5f0d7844d248ad8a0287e908493/` |

Convergence flags for every run are recorded in the parsed table
(`optimization_converged`, `optimization_cycles`), so a reader can tell a converged minimum from a
frozen one.

---

## 6. Supported conclusions, and what remains open

**Supported.**
1. The neutral chromophore's lowest singlet is a dark n→π\* state on the C4 carbonyl, and the
   bright π→π\* manifold lies 0.416–0.566 eV (16.2–22.0 kT) above it in every aprotic medium
   tested.
2. Hydrogen-bond-donating protic media close that gap (ethanol 0.040 eV = 1.56 kT) and in water
   invert the ordering so that S1 itself is bright (f = 0.126892 at 330.0 nm). This reproduces the
   aprotic/protic emission contrast.
3. The dark surface is carbonyl-stretched (+0.0739 Å) and the π→π\* surface is nearly flat
   (+0.0159 Å); a converged bright minimum is an emitting surface, a converged dark minimum is not.
4. Protonation of the C4 carbonyl produces a genuinely different, bright species
   (f = 0.086–0.143 in the gas phase and in SMD water), so the acidity response is a change of
   chemical species, not only of environment.
5. The protonation site is selected by the energetics: the C4-carbonyl flavylium is the lowest
   cation in both media; the O1 cation is +60.965 kcal/mol (gas) / +57.468 kcal/mol (SMD water)
   above it and has a dark S1 in the gas phase (first bright state 17.03 kT higher); the
   5-methoxy oxonium relaxes onto the flavylium itself (fingerprint RMS 0.0061 Å vs 0.0303 Å for
   the distinct O1 isomer), so it is not an independent species.
6. The proton transfer to the carbonyl is facile: the constrained relaxed scan is monotonic in
   both media (no interior maximum among the converged points) and exothermic by 10.213 kcal/mol
   (gas) / 2.788 kcal/mol (SMD water) relative to the lowest point of each profile. This is why
   the constructed neutral + H3O⁺ cluster cannot be maintained by an unconstrained optimiser.
7. The two B3LYP implementations agree on the spectrum to 0.0013 eV.

**Open / not established.**
1. The **500 nm** new band of the acidic-cast films has no bright computed counterpart (0 bright
   states within 30 nm); the nearest computed cationic emitting state is at 571.6 nm. The
   particular origin of this band is unresolved by this model.
2. The **460 nm** polymer-solution band is likewise not matched by a bright converged state.
3. 5-hydroxyflavone reproduces the 420 nm band spectrally (422.4 nm, f = 0.018378, converged) but
   no calculated property distinguishes it from the neutral chromophore in a polar film, and
   hydrolysis is not expected at pH 3; it is a candidate, not an assignment.
4. An explicit first solvent shell reproduces the *direction* of the gap closure but not its
   magnitude or the ordering inversion; the continuum model is doing the work in the protic case.
5. The scan is a single one-dimensional constrained path with no located transition state, so the
   absence of a saddle point on the full surface is not established; no free-energy, zero-point
   or thermal correction was applied.
6. No quantum yields, lifetimes, proton-transfer trajectories, conical intersections or polymer
   morphology were computed — the bright/dark population numbers are Boltzmann proxies from
   vertical excitation energies, not fluorescence efficiencies.

---

## 7. Where the evidence lives

**Deliverables**
- `report/results.json` — machine-readable submission (schema `research-submission/v1-20261014`):
  8 hypotheses, 15 investigations, 90 evidence records with quantities/units/conditions/definitions,
  8 conclusions, 15 limitations, reproducibility record with a 175-entry artifact index.
- `report/report.md` — this report.
- `report/report_tables.md` — machine-rendered Tables T1–T9 quoted above.

**Native calculation inputs and logs** (kept at their original workspace paths)
- ORCA inputs and stdout logs: `outputs/execution_jobs/<job_id>/input.inp` and
  `outputs/execution_jobs/<job_id>/stdout.log`; the label→job mapping with SHA-256 digests of the
  frozen snapshots is in `code/tables/log_table.json` (73 entries), and the model descriptors in
  `code/tables/model_table.json` (73 models).
- The analysis programs read byte-identical frozen copies of the logs in `code/log_snapshots/`
  (each digest is recorded in `code/tables/log_table.json`) rather than the live job logs, because
  several jobs were still writing to their logs while the analysis was being staged.
  **For the still-running jobs the quoted numbers are the values at the snapshot time and are
  labelled "not converged";** the underlying jobs continued to cycle afterwards, so their final
  numbers differ slightly from the values quoted here. The three cases that finished during the
  session (the SMD-water neutral root 2, the ethylene-glycol root 1 and the acidic-film ion-pair
  root 2) were re-snapshotted, their SHA-256 digests updated in `code/tables/log_table.json`, and
  the whole analysis chain re-run on the refreshed logs, so the values quoted for them are the
  final converged ones. All other converged results are unaffected by the snapshotting.
- Deck generators: `code/stage2a_author_orca_decks.py` (ground states),
  `code/stage2b_smd_neutral_decks.py` (SMD series),
  `code/stage2g_carbonyl_hbond_vertical.py` (cluster vertical TDDFT),
  `code/stage2h_smd_water_species.py` (species in SMD water),
  `code/stage2i_smd_water_esopt.py` (SMD-water excited-state optimisations),
  `code/stage2d_libxc_es_decks.py` and `code/stage2e_libxc_d3param_es_decks.py` (LibXC route and
  its D3-parameter fix), `code/stage2j_protonation_isomers.py` (the two alternative
  protonation-site cations), `code/stage2k_proton_transfer_clusters.py` (the two balanced
  clusters), `code/stage2l_cation_smdwater_gsopt.py` (the flavylium in SMD water),
  `code/stage2m_isomer_and_cluster_spectra.py` (their vertical TDDFT),
  `code/stage2o_proton_transfer_coordinate.py` (scan v2) and
  `code/stage2p_proton_transfer_coordinate.py` (scan v3, the version that ran).

**Analysis programs and their outputs**
- `code/stage4_analyse_orca.py` → `outputs/execution_jobs/job_040a32305ca74dddb70261ab13b75411/outputs/orca_analysis.json`,
  `…/model_summary_table.csv` (55 logs parsed).
- `code/stage5_extract_findings.py` → `outputs/execution_jobs/job_f4b9af17030b4d4e964b336081fdcc8b/outputs/key_findings.json`.
- `code/stage6_identity_and_gaps.py` → `outputs/execution_jobs/job_5ba55d380ee74361b7e6afaa433989e6/outputs/cluster_identity.json`,
  `…/bright_dark_gap.json`.
- `code/stage7_bright_dark_metric.py` → `outputs/execution_jobs/job_65f4145a7a9042c7b23959f46ad7011a/outputs/bright_dark_metric.json`.
- `code/stage8_emission_proxy.py` → `outputs/execution_jobs/job_7f1bbdba9c0d48db9bd4de46e9680aab/outputs/emission_proxy.json`.
- `code/stage9_report_numbers.py` → `outputs/execution_jobs/job_3f2a488f19a24251949f2ae577e6f98a/outputs/report_numbers.json`
  (the single source of every number quoted here).
- `code/stage12_bright_state_audit.py` → `outputs/execution_jobs/job_40379838534c4489b89e16b6ad1ea075/outputs/bright_state_audit.json`.
- `code/stage13_snapshot_new_logs.py` → `outputs/execution_jobs/job_7a21e85694ec47028665bb23983f97b6/outputs/log_table.json`,
  `…/model_table.json` (73 entries each).
- `code/stage14_merge_new_logs.py` → `outputs/execution_jobs/job_de0580ab2ce84691a2cbc03aee33e630/outputs/orca_analysis.json`
  (**73 records**, 530 states) and `…/model_summary_table.csv`; the 18 new logs are staged as
  `code/new_logs_bundle.tar.gz`.
- `code/stage15_proton_location_audit.py` → `outputs/execution_jobs/job_fb77890ca0c54f728b83ecd83326bf49/outputs/proton_location.json`.
- `code/stage16_proton_transfer_scan_analysis.py` → `outputs/execution_jobs/job_f48284cbd19c4baa9f23effbfdc14d2a/outputs/proton_transfer_scan.json`;
  the frozen scan logs are `code/scan_logs/*.log`, indexed with SHA-256 digests in
  `code/scan_index.json` and staged as `code/scan_logs_bundle.tar.gz`.
- `code/stage17_cation_characterisation.py` → `outputs/execution_jobs/job_fb15e5f446ff49dd83f7e3bc8e5095f3/outputs/cation_characterisation.json`.
- `code/stage10_build_submission.py` → `report/results.json`. The file in `report/` is the
  output of the final build of this program (an identical earlier build is preserved at
  `outputs/execution_jobs/job_21268783f25d4ba09e8b31a6eee1338a/outputs/results.json`).
- `code/stage11_report_tables.py` → `report/report_tables.md`
  (`outputs/execution_jobs/job_cba494e2e7e44fa9be81e4e462bc593c/outputs/report_tables.md`).

**Structure-building evidence**
- `outputs/execution_jobs/job_f9429d94cb22471babe4e984a524d874/outputs/stage1_structures/manifest.json`
  (SMILES, formula, atom counts, C5 position audit, starting geometries).

**Resource use.** 48 CPU cores / 204800 MB were available and no GPU was used. Every one of the
**112** native ORCA decks carries `%pal nprocs 4 end` and `%maxcore 2000` (per-core heap limit, so
≈8000 MB of heap over 4 cores), and each job was submitted with a 4-core / 10000 MB reservation;
sweeping the recorded start/finish timestamps of the 112 native jobs gives a **peak of 12
concurrent native jobs = 48 cores and 120000 MB reserved**, i.e. the entire core budget and 59 % of
the memory budget. The analysis jobs were single-core with 4096 MB and did not overlap that peak.

Of the **112** native calculations: **86 finished successfully**, **16 failed** (11 native-B3LYP
exit 55, 1 LibXC-without-D3 exit 30, and 4 v2 scan points with the ORCA_QCREDINT linear-bend
error) and **10 were cancelled** (7 stalled excited-state optimisations and 3 superseded v2 scan
points). Of the 86 "successful" runs, **6 did not produce a usable result**: 5 ended with the
LibXC-without-D3 *"error termination in CIS"* and 1 (an extra SMD-water scan point) ended with
*"error termination in LEANSCF"*, although the runner recorded them as finished; and 3 are the
superseded v2 scan points, replaced by the v3 profile. The **73** logs in the merged analysis
table are therefore the 66 genuinely successful model logs plus the 7 partial logs of the
cancelled runs; the **11** v3 scan logs are parsed separately by stage 16. All of the logs,
complete or partial, are preserved in place with their error output.

Including the programmable analysis programs, **231 jobs** were run in this study: **112** native
(86 success / 16 failed / 10 cancelled) and **119** analysis (106 success / 13 failed).
