# Charge-separation destinations in the Pd2 donor/acceptor cages C_P and C_T

**Study question.** Which ligand or metal charge-separation destinations are energetically plausible in cages
C_P = cis-[Pd2(P)2(F)2]4+ and C_T = cis-[Pd2(T)2(F)2]4+ under explicit physical references, and how robust are
their relative driving tendencies to the supplied inputs and the remaining model uncertainty?

**Systems.** P = methyl-substituted phenothiazine (ditopic, terminal pyridyl nitrogens), T = triarylamine (ditopic,
terminal pyridyl nitrogens), F = fluorenone (ditopic acceptor). Each ligand bridges both Pd(II) nodes of the cage.
The intact +4 cations are treated in acetonitrile. Transfer rates, branching fractions, recombination lifetimes and
assembly kinetics are outside the scope of this study, and nothing below bears on them.

---

## 1. Direct answer

**Only the fluorenone (ligand) destinations are energetically plausible in the prescribed model; the metal
destinations are not.** Between the two ligand-acceptor channels the triarylamine cage C_T is the stronger
photoinduced charge-separation system.

| Channel | Expression (numerical) | ΔG (eV) | Plausible? |
|---|---|---|---|
| P\*→F in C_P | `0.47 − (−1.60) − 2.737 − 0.04` | **−0.707** | yes (exergonic) |
| T\*→F in C_T | `0.34 − (−1.49) − 2.880 − 0.04` | **−1.090** | yes (exergonic) |
| P\*→Pd in C_P | `0.47 − (−3.0146) − 2.737 − 0.04` | **+0.708** | no (uphill) |
| T\*→Pd in C_T | `0.34 − (−2.8732) − 2.880 − 0.04` | **+0.293** | no (uphill) |

The metal-channel values above use the reduction reference that is anchored on the measured fluorenone potential
(R2, section 6). Under the uncorrected route reference-model conversion the same two metal channels appear
strongly exergonic (−5.211 eV and −5.484 eV); that reference carries an absolute offset of +5.92 V (C_P) and
+5.78 V (C_T) on the Fc/Fc⁺ scale, demonstrated in section 6, so it is not used for the recommendation.

**Robustness.** The sign and the ordering of the two ligand-acceptor channels survive every perturbation tested:
the full supplied optical sensitivity envelope (−0.651 to −0.825 eV for P\*→F, −1.079 to −1.100 eV for T\*→F),
a geometry-specific Coulomb term (shift ≤ 0.0101 eV), and both continuum levels. The **absolute magnitudes** do
not: the supplied free-donor E_00 inputs exceed the computed cage-internal excitation gaps by 1.37–2.48 eV, and
if the computed free-ligand gap is used instead the balances shrink to −0.136 eV (C_P) and −0.383 eV (C_T) —
still exergonic, but only marginally.

**Chemical origin.** Both cages have the same ground-state donor/acceptor assignment (donor HOMO, fluorenone LUMO,
no metal character in either), and the metal is a much harder acceptor than fluorenone: the composition-identified
Pd level lies 1.41 eV (C_P) and 1.38 eV (C_T) above the fluorenone LUMO, and in the computed one-electron-reduced
cage the added electron goes to the fluorenone, not to the metal.

---

## 2. How the cages are built, and how the two scaffolds accommodate them

### 2.1 Ligand structural capability (the pre-condition)

For each ligand, RDKit ETKDGv3 conformers with MMFF94 energies and systematic torsion scans give the intrinsic
reach `L` (the separation of the two mapped pyridyl nitrogens) and the two Pd–N angles `β1, β2` of each
conformer. With a fixed Pd–N distance r = 2.05 Å, the separations a conformer can bridge are

```
A   = L − r(cos β1 + cos β2)
T1  = r sin β1 ,  T2 = r sin β2
D ∈ [ sqrt(A² + (T1−T2)²) , sqrt(A² + (T1+T2)²) ]
```

| Ligand | conformers | N···N reach (Å) | bridgeable Pd–Pd window (Å) |
|---|---|---|---|
| P | 117 | 16.138 – 19.563 | 16.348 – 23.089 |
| T | 49 | 16.331 – 18.391 | 15.076 – 20.650 |
| F | 169 | 13.421 – 14.384 | 14.629 – 17.397 |

`outputs/ligand_demand_report.json`, `outputs/execution_jobs/job_531a4d8771c948c8a15ee56aca004be3/outputs/ligand_demand_report.json`

### 2.2 Closure model and the failure it had to fix

The first closure model (`code/cage_assembly2.py`, job `job_b32f07c3d8404a499c2a477f124207d9`) matched only the
*lengths* of the four bridging lanes. For C_T it worked (max lane length error 0.06 Å, closure cost 1.15, and the
xTB relaxation kept all four bridges, Pd–Pd 14.555 Å). For C_P it failed: the best closure used P conformers whose
own (L, β1, β2) differed from the imposed lane geometry by up to 74.7°, and the xTB relaxation then lost one bridge
(only three N coordinated at Pd2, one F ligand 4.14 Å from Pd2).

The fix (`code/cage_assembly3.py`, job `job_2f6628d06a5744a78187eabcc85e3e8d`) adds a feasibility penalty
`W_V · violation²` with `W_V = 100 Å⁻²`, where `violation` is the amount by which the assembly's Pd–Pd distance
falls outside the Pd–Pd window of the ligand conformer actually used for that lane. The closure weights were fixed
a priori: `W_L = 1 Å⁻²`, `W_B = 1 rad⁻²`, `W_G = 1 rad⁻²`, `W_S = 0.02 kcal⁻¹mol⁻¹`, `W_V = 100 Å⁻²`;
Pd–N target 2.05 Å; grids D = 13.0–23.0 Å (0.5 Å), γ = 0–90° (15°), azimuth 0–150° (30°), offset 0–90° (30°),
followed by Nelder-Mead refinement. The closure cost is dimensionless and is a relative measure, not an energy.

### 2.3 Relaxation and production structures

Twelve candidate assemblies per cage (six unfiltered, six feasibility-filtered) were relaxed with
xTB 6.7.1 GFN2-xTB / ALPB acetonitrile (`--opt normal`, charge +4, multiplicity 1 through staged `.CHRG`/`.UHF`
files). Five of twelve C_P candidates and all twelve C_T candidates retain the complete topology; every unfiltered
C_P candidate loses at least one bridge, confirming the diagnosis above. The production structures are the
lowest-energy topology-complete candidates:

| | C_P (= CP_f2) | C_T (= CT_f0) |
|---|---|---|
| total energy (Eh) | −297.520612 | −407.650257 |
| Pd–Pd (Å) | 14.627 | 14.703 |
| square-planarity deviation, mean / max (°) | 2.144 / 3.678 | 1.104 / 2.348 |
| closure cost (dimensionless) | 22.793 | 3.516 |
| mean / max MMFF94 strain (kcal/mol) | 9.219 / 17.808 | 1.518 / 1.706 |
| max lane length error (Å) | 1.436 | 0.650 |
| max feasibility violation (Å) | 0.026 | 0.017 |

Structures: `outputs/opt_cages/cage_CP_prod_opt.xyz`, `outputs/opt_cages/cage_CT_prod_opt.xyz`;
selection record `outputs/execution_jobs/job_fcbf824359c14e0380d5fe85fe186078/outputs/cage_production_selection.json`.

### 2.4 Validation of the topology

`code/cage_structure_validation.py` (job `job_2de4933c73ee46fcb3d4f30d340725b9`) confirms for both production
structures:

* every ligand block matches its formula (P C27H17N3S, T C47H39N3O, F C23H14N2O);
* the two binding nitrogens of each ligand are the mapped **pyridyl** nitrogens, not the phenothiazine N10 and not
  the central triarylamine N;
* each Pd carries exactly four N donors, one from each ligand, with all eight Pd–N contacts in **1.985–2.021 Å**;
* all four ligands bridge both nodes;
* the **cis** arrangement is realised at both nodes: donor–donor N–Pd–N angles 90.79°/90.85° (C_P) and
  90.14°/89.86° (C_T); acceptor–acceptor angles 86.65°/86.65° (C_P) and 88.62°/88.60° (C_T).

### 2.5 What the accommodation difference means chemically

The triarylamine T accommodates the required Pd–Pd separation almost strainlessly; the phenothiazine P must bend
much further. The origin is geometric, not electronic: P's two ethynyl-pyridyl arms give a long N···N reach
(16.14–19.56 Å) that overlaps the much shorter F reach (13.42–14.38 Å) only narrowly, so the two ligands must
compromise on the same Pd–Pd distance and P pays in strain (mean 9.22 kcal/mol, max 17.81 kcal/mol). T's rigid
9,9-dimethylfluorenyl bridges give a reach (16.33–18.39 Å, Pd–Pd window 15.08–20.65 Å) that overlaps F's window
broadly, so the closure is nearly strainless (mean 1.52 kcal/mol). The consequence for the chemistry is that
C_P is the strained, strained-donor system while C_T is the geometrically comfortable one — and C_T is also the
one with the larger charge-separation driving force.

---

## 3. Ground-state electronic roles and their chemical origin

Molden output from xTB single points on the production geometries, with MO coefficients resolved to atoms using a
**Cartesian** d basis for the two Pd atoms (550 coefficients per MO in C_P, 742 in C_T — verified against the AO
count; a spherical reading of the xTB `[GTO]` block mis-assigns the last four basis functions of each Pd and
corrupts the Pd shares).

**C_P** (`code/orbital_analysis_prod.py`, job `job_89a6d39aa8af4209b889d8b58485540e`):

| orbital | energy (eV) | character |
|---|---|---|
| HOMO 276a | −9.772149 | 99.992 % donor (P): 71.65 % phenothiazine core, 19.30 % N10, 6.76 % ethynyl-pyridyl arms; Pd 0.006 % |
| LUMO 277a | −9.118355 | 99.973 % acceptor (F): 83.96 % fluorenone benzo core; Pd 0.019 % |
| metal level 295a | −7.703791 | Pd 55.12 % (Pd2 alone 52.27 %); lowest virtual with Pd share > 25 % |

**C_T**:

| orbital | energy (eV) | character |
|---|---|---|
| HOMO 378a | −9.482493 | 99.975 % donor (T): 27.47 % central amine N, 24.45 % fluorenyl A core, 21.31 % fluorenyl B core, 23.16 % anisyl ring |
| LUMO 379a | −9.086769 | 99.893 % acceptor (F): 52.06 % + 40.57 % benzo cores |
| metal level 397a | −7.703530 | Pd 49.80 % (Pd2 alone 49.80 %) |

Free ligands (isolated single points, jobs `job_a04775b05e1041849266459c60b38d2e`, `job_2ace86c90a8540b18e7a01a5a6623f08`,
`job_bfb659390aaa40239de14bd846b1914b`): HOMO P −9.322946 eV, T −9.287242 eV, F −10.217572 eV; HOMO–LUMO gaps
P 2.1658 eV, T 2.1727 eV, F 1.6460 eV.

**Chemical origin.** Both donors are amine-centred: P donates from the phenothiazine N10 embedded in a
butterfly-folded tricyclic core, T from the central triarylamine nitrogen delocalised into its extended fluorenyl
π system. The acceptor character of F resides in the electron-poor fluorenone carbonyl-bearing benzo rings. The
donor swap does not reverse the assignment — both cages have donor-HOMO / acceptor-LUMO with essentially no metal
character in either frontier orbital — and **T is the stronger donor**: its cage HOMO lies 0.2897 eV above P's.

**Independent corroboration from charge states.** The added electron and the hole were located directly
(`code/charge_state_analysis.py`, job `job_e610e3737b9744faa205696d33650f53`):

* +3 state (one electron added): the fractionally occupied frontier orbital is the F-dominated LUMO in both cages —
  C_P 277a, occupancy 0.7293, 98.42 % acceptor share, **0.45 % Pd**; C_T 379a, occupancy 0.8409, 98.50 % acceptor
  share, **0.50 % Pd**.
* +5 state (one electron removed): the hole is in the donor-dominated HOMO, 99.97 % (C_P) and 99.96 % (C_T) donor
  share, 0.02 % Pd.
* The Pd-localised level carries **no occupancy** in any computed charge state.

Computed redox energies (xTB, MeCN, fixed production geometry): first reduction −8.6715 eV (C_P) and −8.6590 eV
(C_T); first oxidation −10.1105 eV (C_P) and −9.7500 eV (C_T).

---

## 4. The four charge-separation balances

### 4.1 Prescribed expression and supplied inputs

```
ΔG_PET_model(D* → A) = E_ox(D) − E_red(A) − E_00(D) − E_C
```
with E_ox and E_red entered numerically in volts and E_00, E_C in eV, so the numerical expression is
`E_ox − E_red − E_00 − E_C`.

Supplied inputs (data/system.json, used unchanged):

| | C_P | C_T |
|---|---|---|
| E_ox (cage) | +0.47 V (MeCN) | +0.34 V (DMSO) |
| E_red(F) | −1.60 V (MeCN) | −1.49 V (DMSO) |
| E_00 (free donor) | 2.737 eV (P; envelope 2.681–2.855, MeCN) | 2.880 eV (T; envelope 2.869–2.890, DMSO) |
| E_C | 0.04 eV (supplied model input, ≈10 Å in MeCN) | 0.04 eV |

### 4.2 Arithmetic for all four channels

Ligand-acceptor channels (E_red = the supplied F-associated experimental potential):

```
P*→F in C_P : 0.47 − (−1.60) − 2.737 − 0.04 = −0.7070 eV
T*→F in C_T : 0.34 − (−1.49) − 2.880 − 0.04 = −1.0900 eV
```

Metal-acceptor channels (E_red = computed effective reduction reference, section 6):

```
P*→Pd in C_P : 0.47 − (−3.0146) − 2.737 − 0.04 = +0.7076 eV     (calibrated reference R2)
P*→Pd in C_P : 0.47 − ( 2.9038) − 2.737 − 0.04 = −5.2108 eV     (route conversion R1)
T*→Pd in C_T : 0.34 − (−2.8732) − 2.880 − 0.04 = +0.2932 eV     (calibrated reference R2)
T*→Pd in C_T : 0.34 − ( 2.9035) − 2.880 − 0.04 = −5.4835 eV     (route conversion R1)
```

Orderings (most to least favourable):

* R2 (calibrated): **T\*→F (−1.090) > P\*→F (−0.707) > T\*→Pd (+0.293) > P\*→Pd (+0.708)**
* R1 (route conversion): T\*→Pd (−5.484) > P\*→Pd (−5.211) > T\*→F (−1.090) > P\*→F (−0.707)

Source: `code/pet_balances.py`, job `job_f624b82a496e4e13bdd04cb7958f50e8`,
`outputs/execution_jobs/job_f624b82a496e4e13bdd04cb7958f50e8/outputs/pet_balances.json`.

---

## 5. Robustness of the four balances

`code/robustness_analysis.py` (job `job_f0803f39b0e940c28fc0ee4591ef6796`) and `code/excitation_analysis.py`
(job `job_b244e398dde041c6b4eb0b7c0a7d26d5`).

| test | P\*→F | P\*→Pd (R2) | T\*→F | T\*→Pd (R2) |
|---|---|---|---|---|
| E_00 at its low envelope bound (P 2.681, T 2.869 eV) | −0.651 | +0.764 | −1.079 | +0.304 |
| nominal (P 2.737, T 2.880 eV) | −0.707 | +0.708 | −1.090 | +0.293 |
| E_00 at its high envelope bound (P 2.855, T 2.890 eV) | −0.825 | +0.590 | −1.100 | +0.283 |
| sign stable over the whole envelope | yes | yes | yes | yes |
| max shift from geometry-specific E_C (eV) | 0.0089 | 0.0089 | 0.0101 | 0.0101 |

* **Coulomb term.** The computed donor-hole → acceptor-carbonyl separations are 9.839–12.863 Å (C_P, N10 → F
  carbonyl C) and 10.348–13.375 Å (C_T, central amine N → F carbonyl C). Scaling the supplied E_C as
  0.04 eV × 10 Å / r shifts any balance by at most 0.0101 eV, so the supplied E_C is a good match for C_T and a
  slight underestimate for C_P.
* **Continuum.** The metal-accepting level stays above the fluorenone level in both continua: ε_F − ε_Pd =
  −1.4146 eV (MeCN) and −1.4631 eV (DMSO) for C_P; −1.3832 eV and −1.4301 eV for C_T. The same orbital is picked
  by the composition criterion (Pd share > 25 %) in both, and the ordering is preserved.
* **Redox-state approximation.** The charge-state ladder gives first reduction −8.6715, second −8.1556, third
  −7.8840 eV for C_P (−8.6590, −8.0462, −7.7643 eV for C_T): a single-electron reduction reference carries up to
  ~0.79 eV of redox-state error. The computed first reduction changes little between continua (−8.6715 MeCN vs
  −8.6189 DMSO for C_P; −8.6590 vs −8.5996 eV for C_T).
* **Free-ligand → cage optical transfer (the dominant uncertainty).** The computed cage-internal vertical gaps are
  much smaller than the supplied free-donor E_00: charge-transfer gap 0.6538 eV (C_P) and 0.3957 eV (C_T);
  donor-local gap 1.3625 eV and 1.2232 eV. The supplied E_00 exceeds the CT gap by 2.0832 eV (C_P) and 2.4843 eV
  (C_T), and the donor-local gap by 1.3745 eV and 1.6568 eV. Substituting the computed free-ligand gap
  (P 2.1658 eV, T 2.1727 eV) gives ΔG = **−0.1358 eV** (C_P) and **−0.3827 eV** (C_T): still exergonic, but only
  marginally.

**What survives:** the two ligand-acceptor channels are exergonic in the nominal model and keep their sign and their
ordering (T\*→F more exergonic than P\*→F) under every perturbation tested. **What does not:** the absolute
margins, which are limited by the free-ligand/cage optical transfer, the mixed-solvent input set and the
N-hexyl-versus-N-methyl mismatch of the P optical/electrochemical inputs.

---

## 6. The metal-accepting reference: construction and justification

The metal channel needs a reduction potential for the metal-accepting state that is distinct from the
F-associated experimental potential. Two references were built and both are reported.

**R1 — route reference-model conversion** (`computational_route.md`, section 4):

```
E_red_eff [V vs Fc/Fc⁺] = −ε_Pd [eV] − 4.8
```

applied to the lowest-energy virtual orbital of the cage whose own Pd population share exceeds 25 %
(C_P 295a at −7.703791 eV; C_T 397a at −7.703530 eV) — the metal-accepting level is identified by **composition**,
not by orbital index. This gives E_red_eff = +2.9038 V (C_P) and +2.9035 V (C_T).

**Consistency test of R1.** The same conversion applied to the F-dominated cage LUMO — a level whose experimental
reduction potential is known — predicts **+4.3184 V** in C_P against the measured **−1.60 V**, and **+4.2868 V** in
C_T against the measured **−1.49 V**. R1 therefore carries an absolute offset of **+5.9184 V** and **+5.7768 V**
on the Fc/Fc⁺ scale.

**R2 — consistently calibrated reference.** The same model conversion, anchored on the measured F potential so
that the absolute offset cancels while the computed separation of the two accepting levels is preserved:

```
E_red_eff(Pd) = E_red(F)_exp + (ε_F − ε_Pd)
```

giving **−3.0146 V** (C_P) and **−2.8732 V** (C_T). R2 is the reference used for the recommendation because it is
the only one anchored on a measured potential. The two references differ by a common additive offset and therefore
give the *same* relative ordering of the two accepting levels; they differ in the *sign* of the metal-channel
balances, which is exactly why the metal conclusion is stated with the reference attached.

Two further observations support the calibrated picture independently of the reference choice: the metal-accepting
level lies 1.38–1.41 eV above the fluorenone level (so the metal is a much harder acceptor), and the added
electron in the computed reduced cage goes to the fluorenone with only 0.45–0.50 % Pd character.

---

## 7. Action sequence, software, methods and parameters

| step | tool | software / method | key parameters | artifacts |
|---|---|---|---|---|
| ligand build and conformer scans | `submit_analysis_program` (runtime `core`) | RDKit 2025.9.5, ETKDGv3 + MMFF94, NumPy/SciPy | torsion scans; 117 P / 49 T / 169 F conformers | `code/ligand_build.py`, `code/ligand_torsion_library.py`, `code/ligand_candidates.py`, `code/ligand_demand_scan.py` |
| feasibility-filtered cage closure | `submit_analysis_program` | NumPy grid search + SciPy Nelder-Mead | W_L 1 Å⁻², W_B 1 rad⁻², W_G 1 rad⁻², W_S 0.02, W_V 100 Å⁻²; r = 2.05 Å | `code/cage_assembly3.py`, `outputs/feasible_candidates/` |
| candidate relaxation (24 jobs) | `submit_native_job` | xTB 6.7.1, GFN2-xTB, ALPB acetonitrile | `--gfn2 --opt normal --alpb acetonitrile`; charge +4, spin 0 via staged `.CHRG`/`.UHF` | `outputs/opt_candidates/`, `outputs/feasible_opt/`, `outputs/opt_cages/` |
| production selection + topology validation | `submit_analysis_program` | geometry analysis, 2.35 Å Pd–N cut-off | complete-bridging criterion, then lowest energy | `code/select_production_cage.py`, `code/cage_structure_validation.py` |
| frontier-orbital analysis | `submit_native_job` + `submit_analysis_program` | xTB GFN2-xTB/ALPB-MeCN `--sp --molden`; Molden parser | Cartesian d basis for Pd (550 / 742 coefficients per MO) | `code/orbital_analysis_prod.py`, `outputs/molden/` |
| charge-state ladder | `submit_native_job` + `submit_analysis_program` | xTB single points at +1…+5 | +3 with 1 unpaired electron, +5 with none; MeCN and DMSO continua | `code/charge_state_analysis.py`, `code/robustness_analysis.py` |
| PET balances | `submit_analysis_program` | prescribed expression | E_C = 0.04 eV supplied; R1 and R2 references; optical envelopes; geometry-specific E_C | `code/pet_balances.py` |
| excitation-structure analysis | `submit_analysis_program` | vertical MO gaps with population-share criteria | donor share > 0.5, acceptor share > 0.5 | `code/excitation_analysis.py` |
| consolidation | `submit_analysis_program` | re-derivation of every quoted number | — | `code/final_summary.py`, `outputs/execution_jobs/job_0ce447a20ff943498065c08036671af5/outputs/final_summary.json` |
| ab initio feasibility probe | `submit_analysis_program` | PySCF 2.13.1 | def2/LANL2DZ/STO-3G for Pd; PCM/CPCM/SMD probes | `code/probe_pyscf.py`, `code/probe_pyscf_api.py` |

**Electronic structure.** xTB 6.7.1 GFN2-xTB with the ALPB continuum; acetonitrile for all production
calculations, DMSO for the solvent-sensitivity series. Charge +4 / multiplicity 1 for the ground state, +3 with
one unpaired electron, +5 with none. Geometries optimised with `--opt normal`, single points with `--sp --molden`.
All energies are at the xTB default electronic temperature of 300 K; **no thermal correction** was applied to any
reported energy, and no entropic or enthalpic term enters the PET balances (the prescribed expression contains
none).

**Budget.** 48 logical cores, 204 800 MiB memory, 0 GPU were available; every job ran on CPU only.

---

## 8. Resource use and failed attempts

* **104 jobs** submitted in total: **89 successful, 15 failed**. Sum of recorded job durations **7592.7 s
  (2.11 h)**; total CPU time (user + system) **20 887 s = 5.80 CPU-hours**; largest peak process-group RSS
  **2412 MiB**; wall-clock span of the run 6.47 h.
* **Failed attempts, preserved in place.** Two native xTB optimisations aborted with exit status 128
  (`job_b684b12074bc4b29842a6483c336c7c7`, `job_995995dff45140e58ca643b1c6caacea`) because charge and multiplicity
  had been passed as quoted command-line integers that xTB's parser rejects; the fix was staged `.CHRG`/`.UHF`
  files, and both were superseded by successful runs (`job_3bcc4213bcfc4c218917ed7692604e9b`,
  `job_db730b861afc4d31a884d1365df2cdb8`). Thirteen analysis programs aborted (`ligand_build_v1`,
  `ligand_torsion_v1..v3`, `build_cages_v2`, `orbital_analysis_v1/v2`, `cage_assembly_v3`,
  `orbital-analysis-prod-v1`, `charge-state-analysis-v1`, `robustness-analysis-v1`, `final-summary-v1`,
  `excitation-analysis-v1`) because of an RDKit kekulisation failure on the mapped SMILES of T and F, an
  undeclared output, a dynamically constructed input name or a mismatched channel key in the final summary; each
  was corrected and re-run, and the results reported here come from the successful re-runs.
* **A correlated ab initio benchmark was not possible.** The PySCF 2.13.1 probes (`job_c174f30ff79243d6b8593e9810145b0b`,
  `job_e52617c503974f2eb14c08316f54f22b`) found that this build cannot parse the def2 ECP data, offers only LANL2DZ
  (40 Pd basis functions) and STO-3G for Pd, and fails the PCM path on the RKS object
  (`'RKS' object has no attribute 'CPCM'`). The method therefore remained GFN2-xTB/ALPB, and the method error on
  absolute orbital energies is unquantified.

---

## 9. Limitations

1. Semi-empirical GFN2-xTB/ALPB electronic structure; no correlated ab initio benchmark was available, so absolute
   orbital and redox energies carry an unquantified method error.
2. The route conversion R1 is used as prescribed for one of the two metal references, but it carries an absolute
   offset of ≈ +5.8 to +5.9 V on the Fc/Fc⁺ scale (section 6); the calibrated R2 is the better-founded reference and
   both are reported rather than one being silently preferred.
3. The supplied optical inputs are **free-donor** values applied to intact cages, and the P optical input and C_P
   electrochemistry refer to the N-hexyl analogue of P while the defined ligand is N-methyl.
4. The input set mixes solvents: C_P electrochemistry and P optics in acetonitrile, C_T electrochemistry and T
   optics in DMSO; the cage calculations are all in the acetonitrile continuum.
5. The supplied E_C = 0.04 eV assumes a ≈10 Å charge-separation distance; the computed separations are
   9.84–12.86 Å (C_P) and 10.35–13.38 Å (C_T).
6. The supplied optical sensitivity envelopes are digitisation/normalisation sensitivities, not total error bounds;
   no total error bar is quoted for the balances.
7. The metal-accepting level is a **ground-state virtual** level; no same-medium excited-state charge-separated
   calculation and no new spectra were computed, and no coupling or kinetic quantities were derived.
8. No counterions, crystal solvent or second coordination sphere; the metal-accepting level is that of the isolated
   +4 cation as specified.
9. The cage structures are minima of the xTB surface only; no full conformational search on the assembled cage, and
   the closure model used rigid ligand conformers with a fixed Pd–N target of 2.05 Å.
10. The orbital population analysis required the Cartesian d basis for the two Pd atoms; a spherical reading of the
    xTB `[GTO]` block mis-assigns the last four basis functions of each Pd, so all Pd shares quoted here come from
    the Cartesian-basis parse verified against the MO coefficient counts.

---

## 10. Output files

**Submission** — `report/results.json`, `report/report.md` (this file).

**Analysis programs** — `code/ligand_build.py`, `code/ligand_torsion_library.py`, `code/ligand_candidates.py`,
`code/ligand_demand_scan.py`, `code/cage_assembly2.py`, `code/cage_assembly3.py`, `code/select_cage.py`,
`code/select_production_cage.py`, `code/cage_structure_validation.py`, `code/orbital_analysis_prod.py`,
`code/charge_state_analysis.py`, `code/pet_balances.py`, `code/robustness_analysis.py`,
`code/excitation_analysis.py`, `code/final_summary.py`, `code/probe_pyscf.py`, `code/probe_pyscf_api.py`;
charge/spin staging files under `code/xtb_input/`.

**Structures** — `outputs/opt_cages/cage_CP_prod_opt.xyz`, `outputs/opt_cages/cage_CT_prod_opt.xyz`;
relaxed candidates in `outputs/opt_candidates/` and `outputs/feasible_opt/`; pre-relaxation assemblies in
`outputs/cages/` and `outputs/feasible_candidates/`.

**Electronic-structure output** — `outputs/molden/cage_CP_prod_molden.input`, `cage_CT_prod_molden.input`,
the `*_plus3_*`, `*_plus5_*`, `*_dmso_*` variants, and `ligand_{P,T,F}_molden.input`.

**Analysis results** — `outputs/ligand_demand_report.json`, `outputs/atom_group_map.json`,
`outputs/candidate_index.json`, and the per-job JSON under `outputs/execution_jobs/<job_id>/outputs/`:
`job_531a4d8771c948c8a15ee56aca004be3` (ligand demand), `job_2f6628d06a5744a78187eabcc85e3e8d` (feasible closure),
`job_244cb5951cd34dee8aed76122220a916` / `job_fcbf824359c14e0380d5fe85fe186078` (candidate and production selection),
`job_2de4933c73ee46fcb3d4f30d340725b9` (structure validation), `job_89a6d39aa8af4209b889d8b58485540e` (orbital
analysis), `job_e610e3737b9744faa205696d33650f53` (charge states), `job_f624b82a496e4e13bdd04cb7958f50e8` (PET
balances), `job_f0803f39b0e940c28fc0ee4591ef6796` (robustness), `job_b244e398dde041c6b4eb0b7c0a7d26d5`
(excitation structure), `job_0ce447a20ff943498065c08036671af5` (consolidated summary),
`job_c174f30ff79243d6b8593e9810145b0b` / `job_e52617c503974f2eb14c08316f54f22b` (PySCF probes).

**Native calculation logs** — under `outputs/execution_jobs/<job_id>/` (for example
`job_33fd15eaedef4ebbba3990416e3f2f52/xtbopt.log` for the C_P production relaxation and
`job_dc7c8ec97a5b4b079469487acdac4d4f/xtbopt.log` for C_T).
