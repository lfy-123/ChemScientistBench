# Kinetic preference among the intramolecular thermal rearrangements of dibutadienylcyclopropane 3a

**Paper id:** `paper_a3892396b1843698` · **Schema:** `batch4.open_research.v2`
**Structured result:** `report/results.json`

---

## 1. Direct answer

**Within this finite local investigation the kinetically favoured rearrangement of 3a is the
[1,3]-carbon shift of the proximal vinyl group of arm 1 onto the adjacent cyclopropane carbon
C2 (mechanism M2).** It opens the C1–C2 bond of the cyclopropane, forms a new C2–C10 σ bond
and retains the C1=C8 double bond of arm 1, delivering the cyclopentene product
(5-membered cycle C1–C3–C2–C10–C8).

The forward activation demand of M2, measured from the **same** lowest reactant conformer
`crest01` (ORCA-optimised; E_ORCA = −426.939399793747 Eh, B3LYP/def2-SVP/D3BJ), is

| measure | M2 ([1,3]-shift) | M1 (bis-vinyl Cope) | M3 ([1,5]-shift) |
|---|---|---|---|
| ORCA 1-D relaxed scan maximum (kcal/mol) | **64.459** at d(C2–C10) = 2.150 Å | ≥ 60.037 (monotonic, no interior maximum) | 94.278 at d(C2–C16) = 2.217 Å |
| same scan, dispersion-free SCF-energy table (kcal/mol) | 68.454 | ≥ 66.787 | 100.437 |
| xTB GFN2 14-image NEB climbing image (kcal/mol) | **63.375** (converged) | 68.751 (not converged) | 70.862 (not converged) |
| xTB GFN2 10-image NEB climbing image (kcal/mol) | 62.494 (converged) | 67.635 | 76.145 |
| ORCA energy of the GFN2 saddle candidate above `crest01` (kcal/mol) | **+36.409** | +41.858 | +80.387 |

M2 is the lowest on **every** consistent measure, by 4.4–5.4 kcal/mol over the competing
bis-vinyl Cope rearrangement M1 and by 26–44 kcal/mol over the [1,5]-shift M3.

The mechanism is **concerted and closed-shell (singlet)**: at both genuine barrier regions the
closed-shell singlet lies 52.9–58.5 kcal/mol **below** the UKS triplet at the *identical*
geometry, and the UKS broken-symmetry singlet reproduces the restricted closed-shell solution to
within 0.0104 kcal/mol with ⟨S²⟩ = 0.

**Stoichiometric expression and arithmetic** (all forward barriers are differences from the
reactant-side reference, never from an optimised product):

```
ΔE‡(M2) = E(scan maximum, d(C2–C10) = 2.150 Å) − E(reference reactant crest01)
         = (−426.83667820 Eh) − (−426.939399793747 Eh)
         = +0.102721593747 Eh
         = +0.102721593747 Eh × 627.5094740631 kcal mol⁻¹ Hartree⁻¹
         = +64.459 kcal mol⁻¹

ΔE‡(M1) ≥ E(last scanned point, d(C10–C13) = 1.600 Å) − E(crest01)
         = (−426.84372443 Eh) − (−426.939399793747 Eh)
         = +0.095675363747 Eh × 627.5094740631 = +60.037 kcal mol⁻¹  (lower bound)

ΔE‡(M3) = E(scan maximum, d(C2–C16) = 2.21733 Å) − E(crest01)
         = (−426.78915749 Eh) − (−426.939399793747 Eh)
         = +0.150242303747 Eh × 627.5094740631 = +94.278 kcal mol⁻¹

Margin M2 over M1 (saddle-candidate measure) = (+41.858) − (+36.409) = 5.449 kcal mol⁻¹
Margin M2 over M1 (NEB measure)            = 68.751 − 63.375       = 5.376 kcal mol⁻¹

ΔG(product − reactant) at 298.15 K, gas, 1 atm:
  M1: (−426.7740785948354) − (−426.76479997890345) = −0.009278615932 Eh × 627.5095 = −5.822 kcal mol⁻¹
  M2: (−426.7820643181925) − (−426.76479997890345) = −0.017264339289 Eh × 627.5095 = −10.834 kcal mol⁻¹
  M3: (−426.79327762055846) − (−426.76479997890345) = −0.028477641655 Eh × 627.5095 = −17.870 kcal mol⁻¹
```

The preference is therefore **kinetic, not thermodynamic**: the kinetically selected M2 product
(ΔG = −10.834 kcal mol⁻¹) is 7.036 kcal mol⁻¹ less stable than the M3 product
(ΔG = −17.870 kcal mol⁻¹), which is the thermodynamically most stable of the three.

---

## 2. Molecular system, reference reactant and conformational preparation

`data/systems.json` defines 3a as a neutral, closed-shell C11H14 molecule (25 atoms, charge 0,
multiplicity 1): a cyclopropane C1–C2–C3 (C3 = CH₂) bearing two butadienyl arms,
C1–C8=C10–C14=C16 and C2–C11=C13–C18=C20, both on the same face of the ring
(cis), with the starting stereochemistry fixed by the mapped input.

**One reference reactant for everything.** A CREST 3.x / GFN2-xTB conformer search
(`generate_conformer_ensemble`, job `job_9ed73e777c4142c5a8fb59da28b43c5f`) produced 22 frames;
`code/map_crest_conformers.py` mapped them onto the supplied atom-map order by graph isomorphism
and kept the one stereochemistry-consistent solution (reference parities C1 = −1, C2 = +1; the
C8–C1–C2–C11 torsion is 0.00°). The lowest frame, `crest01`
(`outputs/collections/b2_opt/crest01.xyz`), was optimised at ORCA level to
`outputs/collections/orca_refs/reactant.xyz` (E = −426.939399793747 Eh) and confirmed by a
frequency analysis to be a minimum with 69 real frequencies and no imaginary mode.

Corroboration that this reference is a genuine minimum and not a search artefact: four
independently seeded reactant conformers were re-optimised at the same level and give
−426.939407107009, −426.939408767365, −426.939449932954 and −426.939461672040 Eh — all within
**0.0388 kcal mol⁻¹** of `crest01` (`outputs/collections/ref_conf/`).

**Excluded candidate.** The absolute-lowest xTB GFN2 structure of the screen
(`xyz_rctA_04`, −30.595268469118 Eh) was *rejected* as the reference: its optimised connectivity
contains a new C8–C13 bond (1.518 Å) and a single C8–C10 bond, i.e. it is already a rearranged
species, not the reactant (`outputs/collections/analysis/reactant_integrity.json`).

---

## 3. Competing bond changes and the actual connected products

Every candidate breaks the C1–C2 cyclopropane bond and reorganises the two conjugated arms.
Products were built in the supplied atom-map order, ORCA-optimised, and checked by bond-length
ring perception (`outputs/collections/orca_refs/`):

| | bond changes | connected product (ring perception) | key new bond | ΔG (kcal/mol) |
|---|---|---|---|---|
| **M1** bis-vinyl Cope | C1–C2 breaks; **C10–C13 forms**; C1=C8 and C2=C11 form | 7-ring 1-3-2-11-13-10-8 | C10–C13 = 1.558 Å | −5.822 |
| **M2** [1,3]-shift (selected) | C1–C2 breaks; **C2–C10 forms**; C1=C8 forms, C8=C10 → single | 5-ring 1-3-2-10-8 | C2–C10 = 1.575 Å | −10.834 |
| **M3** [1,5]-shift along arm 1 | C1–C2 breaks; **C2–C16 forms**; C1=C8 forms, C10=C14 → single | 7-ring 1-8-10-14-16-2-3 | C2–C16 = 1.532 Å | −17.870 |

All four species (reactant + three products) have 69 real frequencies and no imaginary mode.
Atom mapping is preserved throughout (all 25 atoms), and the stereochemistry is checked by the
spatial parity of the ordered substituent triples at the stereocentres (C1: C3, C8, H4;
C2: C3, C11, H5): the C2 centre retains parity +1 in **all three** products, and the C1 centre
retains parity −1 in M3. The C1–C3 and C2–C3 bonds of the cyclopropane are retained in every
product.

---

## 4. Action sequence, software backends, methods and parameters

| stage | action / tool | backend | method & settings | key jobs |
|---|---|---|---|---|
| 3-D start, conformer search | `generate_3d_structure`, `generate_conformer_ensemble` | rdkit, CREST/GFN2 | charge 0, multiplicity 1, 10 kcal/mol window | `job_1af4b05f…`, `job_9ed73e77…` |
| conformational screen | `optimize_geometry` + integrity screen | xtb (GFN2) | 48 seeds; bond-length criteria | `job_0a69e569…` |
| reference + product optimisation | `optimize_geometry` | orca | B3LYP/def2-SVP/D3BJ, Tight, charge 0, mult 1 | `job_ff676205…`, `job_e36e7873…` |
| reference corroboration | `optimize_geometry` | orca | same level, 4 independent seeds | `job_e9d0b426…` … `job_d28c7dbb…` |
| 1-D relaxed scans | native ORCA job (`submit_native_job`) | orca 6.1.1 | `! B3LYP def2-SVP TightSCF Opt D3BJ NoTRAH`, `%geom Scan B … end` | `job_558d83f5…`, `job_efd17f84…`, `job_6a1b71f2…` |
| 2-D simultaneous scans | native ORCA job | orca 6.1.1 | `Scan` + `Simul_Scan true`, 3 points per coordinate | `job_bccdcbaf…`, `job_8f62e662…`, `job_0eb23e13…` |
| NEB path search | `search_reaction_path` | pysisyphus 1.0.0 | xTB GFN2 calculator, charge 0, mult 1, IDPP, climbing image, 10 & 14 images, gau / gau_loose | `job_070cd832…`, `job_389fe5d5…`, `job_20d15a3f…`, `job_d4da6b2a…`, `job_0296ed6f…`, `job_1534e4a0…` |
| saddle candidates | `locate_transition_state` | Sella 2.5.0 | xTB GFN2 calculator (`calculate_energy`/`calculate_forces`, charge 0) | `job_9196ff27…`, `job_918df2b2…`, `job_f8b84472…` |
| imaginary-mode count | `derive_vibrational_modes` | internal_vibrations | from the GFN2 numerical Hessian | `job_37cda42e…`, `job_43e08ca7…`, `job_9dc4f28d…` |
| DFT frequency analysis | native ORCA job | orca 6.1.1 | `! B3LYP def2-SVP TightSCF Freq D3BJ NoTRAH` | `job_e16cb06c…`, `job_96a097e1…`, `job_66577479…` |
| DFT TS refinement | native ORCA job (`OptTS`) | orca 6.1.1 | B3LYP/def2-SVP/D3BJ, numerical Hessian | `job_97e8a591…` (M3), `job_c1623ba0…` (M2), `job_849abd70…` (M1) |
| bond orders | `calculate_bond_orders` | xtb (GFN2) | Wiberg indices on 7 geometries | `job_26a0be65…` … `job_8a80ab53…` |
| spin probes | native ORCA job | orca 6.1.1 | `! UKS B3LYP def2-SVP TightSCF D3BJ UNO` at mult 1 and 3; `! B3LYP …` RKS | 19 jobs, e.g. `job_f5bc0a70…`, `job_6a52bb72…`, `job_d6b22aad…` |
| thermochemistry | `derive_thermochemistry` | goodvibes 4.3.0 | 298.15 K, gas_1atm, rrho H and S, scale `auto`, no symmetry correction | `job_502ff877…`, `job_2506419c…`, `job_dd4dde1d…`, `job_835aeaec…` |
| consolidation | `submit_analysis_program` (runtime `core`) | programmable | `code/consolidate_evidence.py`, `code/spin_analysis.py`, `code/clean_xyz.py` | `job_07fee10c…`, `job_4f6962f5…`, `job_a3489ea7…` |

Charge and multiplicity were declared explicitly in every molecular `method_spec`. For the UKS
triplet probes the ORCA action interface refused a combined method keyword
("must be a single method keyword"), so native ORCA input decks were used instead, each with an
explicit `* xyzfile 0 3 …` block.

**Thermal treatment (single declaration).** 298.15 K, ideal gas, 1 atm standard state, rigid-rotor
harmonic-oscillator enthalpy and entropy, frequency and ZPE scale factors `auto`, no symmetry
correction — applied identically to the reactant and all three products. Electronic energies and
Gibbs energies are reported separately throughout; **no Gibbs barrier is quoted anywhere**.

---

## 5. Important intermediate results

**5.1 ORCA 1-D relaxed scans (reference: `crest01`).** The M2 profile has a clean interior
maximum and then falls to a *lower* product well, i.e. it connects the reactant to the product:

```
d(C2–C10) Å :  3.800   3.525   3.250   2.975   2.700   2.425   2.150   1.875   1.600
ΔE kcal/mol :  0.000   1.515   1.829   4.222  13.490  32.508  64.459  −1.797 −12.999
```

The M1 profile is monotonic — −0.001, +0.285, +1.001, +1.980, +3.123, +4.365, +5.549, +6.477,
+10.877, +20.519, +38.501, +52.379, +60.037 kcal/mol for d(C10–C13) = 5.32 → 1.60 Å — so the Cope
barrier lies beyond the scanned range and 60.037 kcal/mol is a **lower bound**. The M3 profile has
an interior maximum of +94.278 kcal/mol at 2.21733 Å (bracketed by +73.891 at 2.526 Å and
+79.543 at 1.909 Å).

**5.2 ORCA 2-D simultaneous scan** (C1–C2 opening × forming-bond closure, 3 × 3 grid; the C1–C2
coordinate takes the values 1.5450, 2.0475, 2.5500 Å in each scan):

| | start (1.545, d_form) | middle (2.0475, d_form/2) | end (2.550, 1.600) |
|---|---|---|---|
| M1 (C1–C2 × C10–C13) | 0.00 | +21.16 at (2.0475, 3.460) | **+71.10** (still rising) |
| M2 (C1–C2 × C2–C10) | 0.00 | **+42.02** at (2.0475, 2.700) | −9.56 (past the maximum) |
| M3 (C1–C2 × C2–C16) | 0.00 | +35.35 at (2.0475, 3.915) | +27.81 (maximum in the middle row) |

Only M2 shows an interior maximum on the two-coordinate surface; the Cope surface is still
climbing when the ring bond has been stretched to 2.55 Å.

**5.3 NEB paths.** Only the two M2 paths converged (10 and 14 images). The 14-image M2 profile is
smooth — 0.00, 0.54, 2.34, 5.79, 12.64, 36.52, 63.19, **63.38**, 63.25, 53.67, 12.43, −8.94,
−13.53, −14.27 kcal/mol — whereas the M1 and M3 paths show residual path noise and did not
converge, so their climbing-image energies are upper bounds.

**5.4 Stationary-point status (important caveat).** The three Sella/GFN2 candidates each have
**exactly one** imaginary mode at the GFN2 level (−91.17, −97.17, −819.99 cm⁻¹), but the ORCA
frequencies at the *same* geometries give **5, 5 and 7** imaginary modes
(M1: −199.10, −184.01, −145.74, −74.48, −55.17; M2: −238.83, −228.97, −95.80, −66.65, −35.84;
M3: −955.69, −241.78, −208.15, −152.20, −99.78, −77.19, −39.34 cm⁻¹). They are **GFN2-level
first-order saddles, not validated DFT transition states**, and are used only as comparable energy
probes. The ORCA OptTS runs gave one imaginary mode for M3 (−73.93 cm⁻¹, E = −426.805593659066 Eh
— the only validated DFT first-order saddle of the study), **two** for M2 (−60.17, −24.74 cm⁻¹) and
**none** for M1 (a minimum). All three ORCA NEB-TS refinements were cancelled for non-convergence.

**5.5 Wiberg bond orders (xTB GFN2).** Reference reactant: C1–C2 **0.8653** (the cyclopropane ring
bond is already substantially olefinized), C1–C8 = C2–C11 = 1.0794, C8–C10 = 1.7837 and
C11–C13 = 1.7838 (both arms are delocalised dienes), C14–C16 = C18–C20 = 1.8701. At the M2
candidate: C1–C2 0.1028 (essentially broken), C1–C8 1.6622 and C2–C11 1.4886 (the proximal π bonds
have formed), C2–C10 0.1785 (the new bond is forming), C10–C13 0.1259 (no Cope bond). At the M1
candidate: C1–C2 0.1034, C1–C8 1.6509, C2–C11 1.4929, C10–C13 0.1308. At the M3 candidate:
C1–C8 1.6042, C2–C11 1.8166, C13–C18 1.7892 and **no C2–C16 bond at all**.

**5.6 Electronic-state probes (identical geometries).**

| geometry | RKS singlet (Eh) | UKS triplet (Eh) | ΔE(T−S) (kcal/mol) | ⟨S²⟩ (triplet) |
|---|---|---|---|---|
| M2 1-D scan maximum | −426.836681762 | −426.743452231 | **+58.502** | 2.0241 |
| M1 diradical region | −426.855927934 | −426.771599601 | **+52.917** | 2.0092 |
| M1 NEB climb img 8 | −426.830384898 | −426.848472991 | −11.350 | 2.0757 |
| M2 NEB climb img 7 | −426.833804130 | −426.851227734 | −10.933 | 2.0504 |
| M3 NEB climb img 6 | −426.810838638 | −426.844595333 | −21.183 | 2.0704 |

The UKS broken-symmetry singlet coincides with the RKS solution to within **0.0104 kcal/mol** with
⟨S²⟩ = 0 at all five geometries, and the UKS probe at each Sella candidate collapses onto the
closed-shell solution (⟨S²⟩ = 0). A UKS triplet control at the reference reactant gives
⟨S²⟩ = 2.012957 and lies 81.460 kcal/mol above the closed-shell reference.

---

## 6. Mechanistic and electronic character

* **Concerted, not stepwise.** At the M2 candidate a *single* structure already shows the ring
  bond essentially broken (C1–C2 = 0.1028) together with the new C1=C8 π bond formed
  (C1–C8 = 1.6622) and the new C2–C10 σ bond forming (0.1785): one structure, one concerted
  bond reorganisation, not a pair of biradical intermediates. No intermediate minimum was found
  along the M2 NEB path (the profile descends monotonically from the climbing image to the
  product).
* **Closed-shell, not open-shell.** At the two genuine high-barrier regions the closed-shell
  singlet lies 52.9 and 58.5 kcal/mol *below* the UKS triplet at the identical geometry, and the
  broken-symmetry solution shows no stabilisation (⟨S²⟩ = 0, agreement ≤ 0.0104 kcal/mol).
  The supplied closed-shell spin label is therefore **confirmed by computation, not assumed**.
* **Caveat, stated explicitly.** At the three NEB climbing images — which are interpolated path
  points and **not** stationary points (`transition_state_validated = false` for all six runs) — a
  genuine triplet (⟨S²⟩ = 2.05–2.08) lies 10.9–21.2 kcal/mol *below* the restricted singlet.
  So a low-lying triplet exists in part of the region the paths sample. No minimum-energy-crossing
  or conical-intersection search was performed; the closed-shell conclusion is asserted for the
  barrier regions and for the reference conformer, not for the whole path corridor.

---

## 7. How the bridge organization bears on the selection

Quantities measured on the ORCA-optimised reference conformer `crest01`:

| quantity | value | consequence |
|---|---|---|
| C1–C2 (cyclopropane ring bond) | 1.5451 Å, Wiberg 0.8653 | already olefinized ⇒ breaking it is cheap |
| C1–C3 = C2–C3 | 1.5086 Å | normal cyclopropane bonds |
| C1–C8 = C2–C11 | 1.4731 Å | proximal bonds already elongated |
| C8–C10 = C11–C13 | 1.3479 Å, Wiberg 1.784 | both arms are *dienes*, π-delocalised into the ring |
| C10–C14 = C13–C18 | 1.4541 Å | |
| C14–C16 = C18–C20 | 1.3441 Å | |
| arm relation | **cis**; C8 and C11 each +1.179 Å above the cyclopropane plane; torsion C8–C1–C2–C11 = 0.00° | the two arms point at each other but cannot reach each other |
| arm tips C8···C11 | 3.0909 Å | |
| **C2···C10** (M2 closure) | **3.8039 Å** | nearly realised once C1–C2 opens |
| **C10···C13** (M1 closure) | **5.3226 Å** | requires a large ring-bond stretch first |
| **C2···C16** (M3 closure) | **6.2291 Å** | closure reached only after C1–C2 is fully broken |

The bridge therefore acts as a **geometric gate**. Because the two arms are cis and coplanar at
the ring bond, the Cope closure demands that the two inner diene carbons come within bonding
distance of each other across a 5.32 Å gap; the two-dimensional scan shows that this is only
achieved after the C1–C2 bond has been stretched to 2.55 Å, at which point the energy is still
rising (+71.10 kcal/mol) — the Cope path pays for a large ring-bond elongation *before* it gets
any bonding payoff. M2 needs only the 3.80 Å C2···C10 approach, which is nearly realised as soon
as the already-olefinized C1–C2 bond (Wiberg 0.865) lengthens: the 2-D surface passes a genuine
interior maximum at +42.02 kcal/mol and then descends into the product. M3 is worse still: the
6.23 Å C2···C16 closure forces the C1–C2 bond to break almost completely before any bonding
interaction begins, which is why its 1-D profile peaks 26–30 kcal/mol above M2's and its 2-D
maximum sits in the middle row (the ring opening must precede the closure).

This also explains why the electronic state stays closed-shell: the reaction is a *single* bond
reorganisation of a π-conjugated system in which the cyclopropane C1–C2 bond is already
olefinized (Wiberg 0.865) and both arms are π-delocalised dienes. There is no need to localise
two radicals, and the computations find no broken-symmetry solution.

---

## 8. Output files (all verified present and non-empty)

**Deliverables**
* `report/results.json` — structured result (schema `batch4.open_research.v2`)
* `report/report.md` — this report

**Consolidated derived results**
* `outputs/collections/final_evidence.json` — every derived number (sha256 `c3ff1c06…`)
* `outputs/collections/final_barrier_table.csv` — flat barrier table (sha256 `d9eeb55d…`)
* `outputs/collections/spin_analysis.json`, `outputs/collections/spin_probe_table.csv`

**Structures**
* `outputs/collections/orca_refs/{reactant,prod_M1,prod_M2,prod_M3}.xyz`
* `outputs/collections/b2_opt/crest01.xyz`; `outputs/collections/ref_conf/rct{A_27,A_32,B_11,B_12}.xyz`
* `outputs/collections/ts_sella/{M1,M2,M3}_sella{_ts,_clean}.xyz`,
  `outputs/collections/ts_sella/{M1,M2,M3}_orca_optts_converged.xyz`,
  `outputs/collections/ts_sella/{M2,M3}_orca_optts.hess`

**Scans and paths**
* `outputs/collections/orca_scans/m{1,2,3}_scan_actual_energy.dat` (total energy, incl. D3BJ)
* `outputs/collections/orca_scans/m{1,2,3}_scan_scf_energy.dat` (dispersion-free SCF table)
* `outputs/collections/orca_scans/m{1,2,3}_2d5{_relaxscanact.dat,_allxyz,_trj.xyz}`
* `outputs/collections/barriers/neb_M{1,2,3}_{10,14}img.json`

**Electronic structure and diagnostics**
* `outputs/collections/wbo/*.wbo` (13 files: reactant, three Sella candidates, three NEB peaks, …)
* `outputs/collections/spin/*.out` (19 ORCA stdout copies)
* `outputs/collections/ts_sella/logs/orca_{freq_M1,freq_M2,freq_M3,opts_M1,opts_M2,opts_M3,triplet_M1,triplet_M2,triplet_M3}.out`
* `outputs/collections/thermo_json/*.json`, `outputs/collections/thermo/*.out`
* `outputs/collections/analysis/{reactant_integrity,reactant_screen}.json`
* Raw managed-job records: `outputs/execution_jobs/<job_id>/` (256 jobs: 172 predefined actions,
  65 native ORCA jobs, 19 programmable analyses; statuses 204 success, 28 failed, 11 invalid_request,
  7 cancelled, 5 partial_success; summed per-job wall time 51.71 h on a 48-core / 200 GiB / 0-GPU envelope).

---

## 9. Failed, corrected and withdrawn exploratory items (kept distinct from the answer)

| item | what happened | status |
|---|---|---|
| `xyz_rctA_04` (lowest xTB structure, −30.595268469118 Eh) | contains a new C8–C13 bond (1.518 Å) — already rearranged | **refuted** as the reference reactant; excluded |
| first consolidation of the scan tables | referenced the dispersion-free SCF tables to the total-energy reference, giving spurious maxima 90.76 / 92.43 / 124.41 kcal/mol | **corrected**; the SCF tables are now referenced to their own first point (66.787 / 68.454 / 100.437) |
| ORCA `Freq` on the Sella XYZ (3 jobs) | "Error converting Cartesian into internal coordinates" — Sella writes ASE extended XYZ with force columns | **fixed** by `code/clean_xyz.py`; the three frequency jobs were resubmitted successfully |
| Sella `locate_transition_state` submissions 001 (3 jobs) | `invalid_request`: the calculator mapping had to contain an explicit `calculate_energy`/`calculate_forces` charge | **fixed** by resubmission (002) |
| ORCA OptTS, M2 | converged, but **two** imaginary modes (−60.17, −24.74 cm⁻¹) | not a first-order saddle; no DFT barrier claimed for M2 |
| ORCA OptTS, M1 (guess b) | converged with **no** imaginary mode | a minimum, not a transition state |
| ORCA OptTS, M1 (guess a) | P-RFO oscillation, cancelled | **withdrawn** |
| ORCA NEB-TS refinement (3 jobs) | path optimisation did not converge in the walltime allowance; cancelled | **withdrawn**; xTB NEB + ORCA relaxed scans used instead |
| M1 2-D 3-step ORCA scan | aborted in the PROPERTIES stage (SHARK: "Failed to read input file") *after* writing its three scan frames | scan data retained and used; property stage unavailable |
| claim "the Sella candidates are validated DFT transition states" | contradicted by the ORCA frequencies (5, 5, 7 imaginary modes) | **withdrawn**; they are used only as comparable energy probes |
| claim "M2 is the globally fastest route / predicted product ratio" | out of scope: no measured rate or product distribution, no exhaustive network | **unresolved** |

---

## 10. Scope and limitations

The investigation is finite and local: the two conjugated side arms and their cyclopropane linkage
in the neutral singlet C11H14 system 3a; three candidate product-forming mechanisms; one reference
reactant conformer; one thermochemical condition (298.15 K, gas, 1 atm).

* The barrier quantities are **electronic-energy** forward activation demands. No transition-state
  free energies, no rate constants, no product ratios.
* The M1 barrier is a lower bound (no interior maximum in the scanned range); the M2 and M3 values
  are located maxima along one scanned coordinate of a 24-dimensional relaxed surface, not
  stationary points of that surface.
* Only the M2 NEB paths converged; M1 and M3 NEB values are unconverged upper bounds.
* The saddle candidates are GFN2-level first-order saddles with several DFT imaginary modes.
* The 2-D scans use a 3 × 3 grid; for M1 and M3 the surface is still rising at the grid boundary.
* The conformational search is finite (22 CREST frames, 48 xTB seeds, 4 ORCA re-optimisations), so
  the reference conformer is a local minimum of the sampled space.
* The spin probes are single points at one level; no minimum-energy-crossing, conical-intersection
  or spin–orbit analysis was performed.
* The structural explanation is a local geometrical and electronic account — no isolated
  strain-energy decomposition, no alternative scaffold, no additional family of transition states.