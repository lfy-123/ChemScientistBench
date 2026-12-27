# Molecular electronic evidence for the IR780 / Cy1 / Cy2 sensitization contrast and its triplet-energy compatibility with rubrene

## 1. Direct answer

**The electronic evidence behind the sensitization contrast is that the three chromophores place their
triplet state in different places and at different energies.** Cy2 puts a large share of its
relaxed-T1 spin density on the selenium atoms (0.617 of the 2 electrons, Mulliken; 0.623 Loewdin)
and its Se-containing backbone dominates its frontier orbitals; its adiabatic triplet sits
**+0.509 eV above** the rubrene triplet, so it cannot sensitize rubrene by triplet-energy
transfer. IR780 and Cy1 keep their triplet spin essentially on the carbon/nitrogen chromophore
(the Cl of IR780 carries -0.002, the two I atoms of Cy1 carry +0.002 of the triplet spin density),
and their adiabatic triplets sit **-0.049 eV and -0.132 eV below** the rubrene triplet, i.e. they
are energetically compatible with (in fact downhill to) rubrene.

Atomic identity and atomic participation are different things. Cy1 contains the heaviest atom
present (I, Z = 53) yet iodine carries essentially none of its triplet spin density, while Cy2's
selenium carries a large share. The computed evidence therefore supports a *participation and
state-energy* explanation, not an atomic-number one.

All numbers below are computed in this run with ORCA 6.1.1 and are backed by retained logs and
managed analysis outputs; every table states the molecular identity, geometry, charge, state,
solvent treatment and energy reference used.

---

## 2. Computed systems and their computational treatment

| Molecule | Identity graph | Charge | Heavy atoms | Ring systems (SSSR) | Aromatic atoms |
|---|---|---|---|---|---|
| IR780 | C36H44ClN2+ (complete cation, no counterion) | +1 | Cl(1) | 6 / 9 / 9 | 12 |
| Cy1 | C34H38ClI2N2+ (complete cation, no counterion) | +1 | Cl(1), I(2) | 6 / 9 / 9 | 12 |
| Cy2 | C27H29N2O2Se2+ (complete cation, no counterion) | +1 | Se(2) | 9 / 9 | 15 |
| rubrene | C42H28 (neutral) | 0 | none | 6 / 6 / 6 / 6 / 18 | 42 |

Source: `data/<name>_identity.json`; consistency checks in
`outputs/structures/structure_report.json` (formula, charge, atom and bond counts, element
inventory all agree with the RDKit all-explicit-H graph) and
`outputs/diagnostics/diagnostics.json` (ring systems). The three sensitizers differ in framework
as well as in heavy element, so they are **not** an atom-substitution series.

**Reference treatment (used for every headline number).** ORCA 6.1.1; `wB97X-D3` range-separated
hybrid with D3 dispersion; `def2-SVP` + `def2/J`, with the def2-ECP applied automatically to I and
Se; RIJCOSX; SMD implicit solvation with chloroform as the solvent; `TightSCF`, `%scf MaxIter 500`.
Triplet calculations are unrestricted (UKS) with multiplicity 3, charge +1 for the sensitizers and
0 for rubrene. D3 and D3BJ were used where stated.

**Workflow (all steps are managed jobs).**

1. `code/build_structures.py` (job `job_534a1d3e49074a3e99d9941cf048a7f2`): ETKDGv3 embedding
   (seed 20261207, 60 conformers), MMFF94s/UFF relaxation, all-atom geometries with a per-atom
   identity map (`outputs/structures/atoms_<name>.json`) linking xyz index -> identity atom id.
2. ORCA native jobs: S0 optimisation, TD-DFT vertical excitations at the S0 minimum, and
   unrestricted delta-SCF T1 optimisation, for each of the four molecules.
3. `code/parse_orca.py` (job `job_bd06c9d979984c3aa2b7af54b0f6b8ca`): parses the retained stdout
   into per-job records (`outputs/orca_parsed/`).
4. `code/adiabatic_gaps.py` (job `job_74ed897ad8584fd6929d6bd7f79117a9`): computes the vertical
   diagram, the adiabatic gaps, the signed margins and the own-ZPE comparison
   (`outputs/analysis/adiabatic_gaps.json`, `.csv`, `margins.csv`).
5. `code/element_evidence.py` (job `job_b2213168a3d54835b249e8cbceec55a2`): element-resolved spin
   density and frontier-orbital participation (`outputs/analysis/element_evidence.json`).
6. `code/extract_geometries.py` / `code/extract_best_traj.py`: geometry provenance and the Cy2
   trajectory analysis.

---

## 3. Required result 1 - state-resolved vertical diagram at each S0 minimum

Vertical TD-DFT (full TD-DFT, `nroots 8`, `triplets true`, `tda false`, NTO on) at the relaxed S0
geometry of each molecule, referenced to **that molecule's own electronic S0 energy at that same
geometry**, in eV:

| Molecule | S1 | T1 | T2 | dominant T1 configuration | <S²> (S1 / T1 / T2) |
|---|---|---|---|---|---|
| IR780 | 1.962 | 0.538 | 2.394 | MO144 -> MO145 (HOMO->LUMO), weight 0.913 | 0.0 / 2.000000 / 2.000000 |
| Cy1 | 1.984 | 0.609 | 2.357 | MO160 -> MO161 (HOMO->LUMO), weight 0.802 | 0.0 / 2.000000 / 2.000000 |
| Cy2 | 2.260 | 1.028 | 2.718 | MO143 -> MO144 (HOMO->LUMO), weight 0.918 | 0.0 / 2.000000 / 2.000000 |
| rubrene | 2.655 | 0.660 | 2.369 | MO139 -> MO140 (HOMO->LUMO), weight 0.862 | 0.0 / 2.000000 / 2.000000 |

State identification is not taken from the root index: the singlet roots carry <S²> = 0 and the
triplet roots <S²> = 2.000000, and every T1 is dominated by a single HOMO->LUMO excitation, with
the NTO donor/acceptor pairs giving the same electron-hole picture (NTO occupancy 0.95 for the
S1 transition in each sensitizer).

**These are vertical quantities and are not the same as the relaxed adiabatic gaps of section 4,
nor are they experimental absorption maxima.** A second, independent vertical measure is the
delta-SCF T1 energy at the S0 geometry (first cycle of each triplet optimisation):
IR780 1.050 eV, Cy1 1.039 eV, Cy2 2.467 eV, rubrene 1.517 eV. This is a delta-SCF state model and
is not the same as the TD-DFT vertical excitation; both are reported so that the vertical and
adiabatic definitions are not conflated.

**Method calibration.** Two reference hydrocarbons were computed in the same treatment to test the
absolute scale of the vertical triplet energies: benzene T1 = 3.726 eV (experimental ~4.2 eV) and
naphthalene T1 = 2.367 eV (experimental ~3.9 eV). The method therefore reproduces the state
**ordering and identity** but underestimates these absolute triplet gaps by roughly 0.8-1.5 eV.
The diagram is used accordingly: for ordering and character, not for absolute energies.

---

## 4. Required result 2 - electronic adiabatic T1 gaps for all four molecules

Definition (electronic only, no ZPE, no thermal term):

```
dE_T1,ad(M) = E_T1(R_T1) - E_S0(R_S0)
```

with the S0 and T1 geometries **separately relaxed in the same treatment**
(wB97X-D3 / def2-SVP / def2-J / SMD(chloroform)), each state's energy taken from the ORCA
`FINAL SINGLE POINT ENERGY` of its own optimisation, converted with
1 Hartree = 27.211386245988 eV.

| Molecule | E(S0, R_S0) / Eh | E(T1, R_T1) / Eh | gap / Eh | **gap / eV** | <S²>(T1) | T1 minimum check |
|---|---|---|---|---|---|---|
| IR780 | -1966.339577166535 | -1966.302789500387 | 0.036787666 | **1.001** | 2.026 | no imaginary modes |
| Cy1 | -2482.112893853199 | -2482.079131276115 | 0.033762577 | **0.919** | 2.029 | no imaginary modes |
| Cy2 | -6107.325646910997 | -6107.268357544793 | 0.057289366 | **1.559** | 2.149 | no imaginary modes |
| rubrene | -1615.811443608817 | -1615.772844588272 | 0.038599021 | **1.050** | 2.067 | no imaginary modes |

**ZPE/thermal corrections are reported separately, not folded in.** Using the analytic ZPE of each
molecule's own S0 and T1 frequency calculations, the separately defined own-ZPE-corrected gaps are
IR780 0.964 eV, Cy1 0.884 eV, Cy2 1.513 eV, rubrene 0.976 eV (ZPE differences -0.00136, -0.00127,
-0.00171, -0.00273 Eh respectively). These are a different quantity from the requested electronic
gap and are reported only as a comparison.

**Relaxation history and minima.** IR780, Cy1 and rubrene converged normally
("THE OPTIMIZATION HAS CONVERGED"). The Cy2 T1 optimisation oscillated for 84 cycles without meeting
the convergence criteria while its energy fluctuated over 0.031 Eh; the lowest-energy trajectory
geometry was extracted (`outputs/analysis/traj_scan.json`, `code/extract_best_traj.py`) and the
optimisation was restarted from it with a reduced trust radius (`%geom Trust 0.10`), which
converged (<S²> = 2.149). The retained structure is `outputs/structures/Cy2_T1.xyz`. The Cy2 S0
geometry carries two small imaginary modes (-9.45 and -3.25 cm⁻¹), so the Cy2 gap is the least
secure of the four.

---

## 5. Required result 3 - molecular explanation of the sensitization contrast

### 5.1 Element-resolved participation in the electronic states

Relaxed-T1 spin density, summed by element over the atoms of each element using the retained
per-atom identity maps (Mulliken; Loewdin in `outputs/analysis/element_evidence.json`):

| Molecule | heavy-element spin | C | N | Se | H | Cl | I |
|---|---|---|---|---|---|---|---|
| IR780 | **-0.002 (Cl)** | 1.617 | 0.380 | – | 0.004 | -0.002 | – |
| Cy1 | **+0.002 (I)** | 1.620 | 0.362 | – | 0.015 | +0.001 | +0.002 |
| Cy2 | **+0.617 (Se)** | 1.261 | 0.097 | **0.617** | -0.019 | – | – |
| rubrene | none | 2.034 | – | – | -0.034 | – | – |

Frontier-orbital participation (per-MO atom populations, 0.1 % printing threshold, so lower
bounds; Mulliken, Loewdin in the same file):

* **Cy2** – the occupied MO at -8.02 eV is 46.0 % Se / 45.3 % C, and the lowest virtual orbital at
  +0.58 eV is 47.5 % Se / 50.5 % C: the Se-containing backbone *is* the chromophore frontier.
* **IR780** – the frontier orbitals are C/N dominated (e.g. HOMO -7.19 eV: 82.5 % C, 14.1 % N,
  0.0 % Cl; LUMO -1.98 eV: 87.2 % C, 9.1 % N, 1.6 % Cl).
* **Cy1** – HOMO -7.22 eV is 79.8 % C / 14.8 % N with 2.2 % I; the deep I-rich MOs at -9.13 and
  -8.66 eV (46.9 % and 25.0 % I) lie well below the frontier and do not carry the triplet.
* **rubrene** – all frontier orbitals are >98 % C.

### 5.2 How the energy separations and the participation relate to the observed contrast

The observed contrast is a kinetic one: triplet quantum yields of 7 % (IR780), 9 % (Cy1) and 23 %
(Cy2) for the same sensitizer/rubrene mixtures. The computed electronic quantities that vary
across the three sensitizers are (i) the triplet **energy** relative to rubrene and (ii) the
**spatial extent** of the triplet state:

* Cy2 is the only sensitizer whose frontier and triplet density are centred on the heavy element.
  Its adiabatic triplet lies 0.509 eV **above** the rubrene triplet, so triplet-energy transfer
  to rubrene is energetically uphill: Cy2 is the odd one out in the energy ordering.
* IR780 and Cy1 keep the triplet on the carbon/nitrogen chromophore, with the heavy atom
  essentially uninvolved, and their triplets lie **below** the rubrene triplet, so both are
  energetically able to sensitize it.
* Heavier is not "better": Cy1's iodines (Z = 53) carry essentially no triplet spin density, while
  Cy2's selenium (Z = 34, *lighter* than iodine) carries 0.617 of it. The heavy-atom identity
  therefore does not by itself order the three sensitizers, and no relation based on atomic number
  can be read off these calculations.

**What this evidence does and does not establish.** The computed quantities are electronic
structure only. No spin-orbit coupling, ISC rate, transfer rate or upconversion efficiency was
computed (explicitly outside the required scope). The correspondence between the computed
triplet energies and spin densities and the supplied yields is therefore *consistent with* an
explanation in which the triplet state's spatial character and energy relative to the acceptor
matter, but the causal link to the yields is **not demonstrated** here. The three sensitizers also
differ in framework (IR780/Cy1: 6/9/9 ring systems; Cy2: 9/9), so the contrast cannot be
attributed to the heavy element alone.

---

## 6. Required result 4 - signed donor-minus-rubrene adiabatic margins

Definition (matched for donor and acceptor):

```
margin_D = dE_T1,ad(D) - dE_T1,ad(rubrene)      [eV, signed]
```

Negative means the donor triplet lies **below** the rubrene triplet (energetically downhill for
triplet-energy transfer to rubrene); positive means it lies above.

**Reference treatment (wB97X-D3 / def2-SVP / SMD(chloroform), independently relaxed S0 and T1 for
both sides):**

| Donor | dE_T1,ad(donor) / eV | dE_T1,ad(rubrene) / eV | **margin / eV** | own-ZPE-corrected margin / eV |
|---|---|---|---|---|
| IR780 | 1.001 | 1.050 | **-0.049** | -0.012 |
| Cy1 | 0.919 | 1.050 | **-0.132** | -0.092 |
| Cy2 | 1.559 | 1.050 | **+0.509** | +0.537 |

**Energy compatibility.** IR780 and Cy1 are triplet-energy compatible with rubrene under the
computed definitions - their donor triplets lie below the acceptor triplet, so energy is available
for the transfer. Cy2 is not: its triplet sits 0.509 eV above the rubrene triplet, which rules out
the downhill triplet-energy-transfer channel that the other two can access.

**Comparison of the three margins.** The ordering Cy2 (+0.509) > IR780 (-0.049) > Cy1 (-0.132) is
stable, but the margins are of the order of the method's own convention sensitivity, so they
order the sensitizers rather than quantify them.

### 6.1 Sensitivity to the energy convention

Each variant changes exactly one convention and is applied to donor and acceptor alike; donor and
acceptor errors are computed **separately** in each variant and are not assumed to cancel.

| Variant | functional | solvent | geometries | IR780 margin | Cy1 margin | Cy2 margin |
|---|---|---|---|---|---|---|
| reference | wB97X-D3 | SMD(chloroform) | relaxed per state | -0.049 | -0.132 | +0.509 |
| d3bj_relaxed | wB97X-D3BJ | SMD(chloroform) | relaxed per state | -0.074 | -0.147 | +0.583 |
| d3bj_fixed | wB97X-D3BJ | SMD(chloroform) | fixed wB97X-D3/SMD | -0.078 | -0.151 | +0.471 |
| gas_fixed | wB97X-D3 | gas phase | fixed wB97X-D3/SMD | -0.021 | -0.147 | +0.459 |
| m062x_fixed | M06-2X | SMD(chloroform) | fixed wB97X-D3/SMD | -0.099 | -0.200 | +0.643 |

Reading of this table:

* **Sign and ordering are robust.** Cy2's margin is positive in all five variants (+0.459 to
  +0.643 eV) and Cy1's is negative in all five (-0.132 to -0.200 eV).
* **The IR780 magnitude is not resolved.** Its margin moves from -0.021 to -0.099 eV across the
  variants and is -0.012 eV when the own-ZPE correction is applied, i.e. the reference value
  (-0.049 eV) lies inside the convention-sensitivity range. Only the *sign* is established for
  IR780.
* **The fixed-geometry rows are explicitly not relaxed state energies.** They isolate the energy
  convention; they are labelled as such in `outputs/analysis/adiabatic_gaps.csv`
  (`geometry_note` column).
* **This spread is a sensitivity range, not a total error bound.** It covers five one-sided
  convention changes only. It excludes basis-set error, conformational error (one conformer per
  molecule), spin-contamination error (up to <S²> = 2.149 for Cy2), and any state-character error.
  The absolute TD-DFT triplet energies are additionally biased low by ~0.8-1.5 eV relative to the
  benzene/naphthalene references, which is a further reason not to read the margins as
  quantitative.

---

## 7. Scope and limitations

* Isolated complete chromophores **without counterions**, treated with a matched DFT/SMD protocol
  plus matched sensitivity variants. The calculations are **not** measurements of the 10 µM
  sensitizer / 1.5 mM rubrene argon-saturated chloroform mixtures: aggregation, concentration
  quenching, specific solute-solvent interactions and the 830 nm excitation are not modelled.
* Out of scope and not computed: Cy3, films, the full upconversion mechanism, absolute ISC and
  transfer rates, upconversion efficiency, explicit spin-orbit coupling, and atom-substitution
  controls.
* The Cy2 T1 relaxation required a trust-radius restart after 84 non-converged cycles and the Cy2
  S0 geometry has two small imaginary modes; the Cy2 gap and margin are less secure than the
  other three.
* Element participation percentages are truncated by ORCA at a 0.1 % printing threshold and are
  therefore lower bounds; Mulliken/Loewdin partitions are method-dependent and are not spin-orbit
  matrix elements.
* Two first TD-DFT attempts (IR780, Cy1) were killed by the 32 000 MB job memory limit and produced
  no results; both were re-run successfully with reduced `%maxcore`, `%pal nprocs` and `nroots`.
  No reported number depends on a failed attempt.

---

## 8. Retained evidence - where to look

| Content | Path |
|---|---|
| Structured result file (objects, methods, hypotheses, decisions, records, quantities, claims, artifacts, limitations) | `report/results.json` |
| Adiabatic gaps, vertical diagram, margins, ZPE comparison, all five variants | `outputs/analysis/adiabatic_gaps.json`, `outputs/analysis/adiabatic_gaps.csv` |
| Signed donor-minus-rubrene margins | `outputs/analysis/margins.csv` |
| Element-resolved spin density and frontier participation | `outputs/analysis/element_evidence.json`, `outputs/analysis/element_evidence.csv` |
| Parsed ORCA records (energies, orbital energies, TD-DFT states, NTO pairs, spin populations) | `outputs/orca_parsed/orca_summary.json`, `outputs/orca_parsed/orca_parsed.json` |
| Per-MO element participation table | `outputs/orca_parsed/element_participation.csv` |
| Relaxed S0 and T1 geometries (all atoms) | `outputs/structures/<mol>_opt.xyz`, `outputs/structures/<mol>_T1.xyz` |
| Per-atom identity maps | `outputs/structures/atoms_<mol>.json` |
| Cy2 T1 optimisation trajectory analysis (oscillation and restart) | `outputs/analysis/traj_scan.json` |
| Geometry provenance table | `outputs/analysis/optimized_geometries.json` |
| Identity/charge/bond consistency and ring diagnostics | `outputs/structures/structure_report.json`, `outputs/diagnostics/diagnostics.json` |
| Retained ORCA stdout logs for every calculation | `outputs/orca_logs/*.log` |
| Native ORCA input decks | `code/orca/*.inp` |
| Managed analysis programs | `code/build_structures.py`, `code/parse_orca.py`, `code/adiabatic_gaps.py`, `code/element_evidence.py`, `code/extract_geometries.py`, `code/extract_best_traj.py`, `code/diagnostics.py` |

Native calculation jobs are identified by their `submission_key` in
`outputs/execution_jobs/<job_id>/request.json`; the key analysis jobs are
`build_structures_v2`, `parse_orca_v7`, `adiabatic_gaps_v2`, `element_evidence_v1`,
`extract_geometries_v1`, `extract_best_traj_v1` and `diagnostics_v1`.