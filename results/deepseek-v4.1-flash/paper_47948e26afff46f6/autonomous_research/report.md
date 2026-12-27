# Local N–C versus O–C bond-formation competition in the quinoxalin-2(1H)-one / methyl 2-diazo-2-phenylacetate system

**Case `case_13`.** Companion machine-readable file: `report/results.json`.

---

## 1. Direct answer

Two candidate products were supplied for the reaction of quinoxalin-2(1H)-one (**A**) with methyl 2-diazo-2-phenylacetate (**B**) in dichloromethane under 467 nm irradiation: an **N-connected** product `P_N` and an **O-connected** product `P_O`. Both have composition C17H14N2O3, charge 0, multiplicity 1.

**The local bond-formation competition gives two criteria that disagree, and the disagreement is the result.**

| Criterion (all at r2SCAN-3c / C-PCM ε = 8.93 / 298.15 K, 1 atm) | Value | Favours |
|---|---|---|
| Product stability, `G(P_N) − G(P_O)` | **−8.07 kcal/mol** | **P_N** |
| Formation barrier, `ΔG‡(N) − ΔG‡(O)` = `G(TS_N) − G(TS_OCO)` | **+15.94 kcal/mol** | **P_O** |

* **Thermodynamically, the N-connected product `P_N` is the more stable local product** by 8.07 kcal/mol in Gibbs energy (−8.53 in electronic energy, −8.34 in enthalpy).
* **Kinetically, on the common precursor, the only located stage-1 saddles put the O channel lower** by 15.94 kcal/mol (electronic-energy analogue 16.46).
* **But that kinetic number is not usable as a selectivity criterion**: both saddles are floppy adduct-surface saddles with |ν_imag| ≈ 55 cm⁻¹ and imaginary eigenvectors dominated by methyl/aryl hydrogen motions rather than the forming C5–X bond, and the two saddle geometries are not structurally homologous.
* An independent probe reinforces the O side of the story: an optimisation started as N-attack with **C5···N1 constrained to exactly 2.6000 Å** relaxed to an **O-connected** structure with the proton on C5 (see §4).
* Therefore the local comparison **does not reproduce a clean kinetic preference for N-connectivity**. What it establishes is a modest thermodynamic preference for `P_N` plus a barrier ordering that, taken at face value, would favour `P_O` — and nothing about the observed product.

**What this does *not* establish:** the identity, yield or N/O preference of the product actually formed. The task data file supplies none of these, and none was inferred from any external source. Upstream photochemical carbene generation (`B → carbene + N₂`, +15.25 kcal/mol in ΔG at this level, no barrier computed), excited-state events under 467 nm, triplet-surface chemistry, complete spin networks, populations and yields are all outside this local model.

---

## 2. Model, states and standards

**Level of theory (MOD1).** ORCA 6.1.1, `! r2SCAN-3c TightSCF Opt Freq` (or `OptTS`), C-PCM with ε = 8.93 (dichloromethane). Thermochemistry at **298.15 K, 1 atm**, ideal gas, rigid-rotor harmonic oscillator, **no frequency scaling, no quasi-harmonic correction**. `H` = E + ZPE + thermal correction; `G` = H − T·S. All energies are electronic energies, enthalpies or Gibbs energies of separately optimised isolated species in the continuum.

**Common local precursor (MOD2).**

```
R = A_lactam  +  B_carbene_min
  = C8H6N2O   +  C9H8O2          =  C17H14N2O3      (N2 already released)
    charge 0, multiplicity 1 (singlet)
```

`A_lactam` is the neutral lactam with **N1–H intact** (N1–H = 1.015 Å); `B_carbene_min` is the singlet (methoxycarbonyl)(phenyl)carbene. Both channels are referenced to this **same** R, so the precursor cancels exactly in every N-versus-O difference.

**Proton and electron inventory.** R contains one acidic proton (N1–H). Both channels deliver the same net transformation at C5: the carbene carbon becomes tetravalent and the former N1 proton ends up on C5. Electrophilic centre: **C5** (carbene carbon). Nucleophilic sites on A: **N1** (lactam nitrogen) and **O1** (lactam carbonyl oxygen).

**Two-stage mechanism.** Because the concerted bond-formation + proton-transfer saddles did not converge to clean first-order saddles (§6), each channel is described as:

* **stage 1** — C5–X bond formation with N1–H held intact → zwitterionic adduct (`Ylide_N` on the N side, `TS_OCO` on the O side);
* **stage 2** — relocation of the N1 proton onto C5 → neutral product (`P_N` or `P_O`).

**Important correction to the precursor.** The first singlet-carbene geometry was **not a minimum**: it has one imaginary frequency at −190.69 cm⁻¹. Displacing it ±0.25 Å along that eigenvector gave two re-optimisations that converged to the **same zero-imaginary-frequency structure**, 11.38 kcal/mol (electronic) below the stored geometry (the two agree to 0.0046 kcal/mol). That corrected minimum is `B_carbene_min` and is used as the primary precursor; the saddle-referenced numbers are reported separately as a sensitivity case (M31, M32).

---

## 3. Action sequence

1. `data/molecules.json` → RDKit ETKDGv3 embedding + MMFF94 → starting XYZ geometries (job `job_d60b6b7411c149a395a3209e881ad131`).
2. Eight monomer/small-species Opt+Freq jobs in ORCA 6.1.1 (`A_lactam`, `A_lactim`, `A_amidate`, `B_diazo`, `B_diazonium`, `B_carbene_s`, `B_carbene_t`, `N2`).
3. Two Opt+Freq jobs for the candidate products `P_N` and `P_O`.
4. Opt+Freq for the N-attack zwitterionic adduct `Ylide_N`; OptTS+Freq for the O-branch saddle `tsOCO`; OptTS+Freq for the N-branch saddle `nadd_ts_190`; OptTS+Freq attempts at concerted saddles `tsN2` and `tsO2`.
5. Diagnosis of the singlet-carbene imaginary mode from its stored `.hess`, then two displaced Opt+Freq restarts, both converging to the same minimum.
6. Constrained Opt at C5···N1 = 2.6000 Å (zero-based `{ B 21 0 C }`).
7. Programmatic post-processing (all under managed JobContext jobs): `.hess` normal-mode assignment, covalent-graph connectivity verification with SHA-256 of every cited file, vibrational audit of every cited log, and the final arithmetic table.

Software: ORCA 6.1.1. Method: r2SCAN-3c. Solvent: C-PCM, ε = 8.93. T = 298.15 K. Standard state: ideal gas, 1 atm.

---

## 4. Key intermediate results

### 4.1 Products — identity confirmed from the geometry, not from an atom-order assumption

A covalent graph was rebuilt for each final geometry with `r_cut = 1.30 × (r_cov,i + r_cov,j)` (r_cov: H 0.31, C 0.76, N 0.71, O 0.66 Å).

| | `P_N` | `P_O` |
|---|---|---|
| Connectivity | C5–**N1** 1.4680 Å; N1 has 3 heavy neighbours and **0 H** | C5–**O_new** 1.4393 Å; O_new also bonded to C13 (1.3504 Å) |
| Second lactam N | N(row 16) 2-coordinate, 0 H | N(row 15) and N(row 22) both 2-coordinate, 0 H |
| Transferred proton | H bonded only to C5 at **1.0982 Å** | H bonded only to C5 at **1.0953 Å** |
| Verdict | **N-connected** | **O-connected** |

Both are true minima (0 imaginary frequencies, 108 modes) and both terminated normally.

### 4.2 Formation barriers on the common precursor R

| State | ν_imag (cm⁻¹) | E (Ha) | G (Ha) | ΔE vs R (kcal/mol) | ΔG vs R (kcal/mol) |
|---|---|---|---|---|---|
| R = A + B_carbene_min | — | −991.150785728 | −990.945404270 | 0.00 | 0.00 |
| `TS_OCO` (O stage 1) | −53.11 | −991.191638185 | −990.959209370 | −25.64 | **−8.66** |
| `TS_N` (N stage 1) | −55.35 | −991.165410430 | −990.933810600 | −9.18 | **+7.28** |
| `Ylide_N` (N adduct) | 0 (min) | −991.173228871 | −990.942119460 | −14.08 | +2.06 |
| `P_N` | 0 (min) | −991.262552216 | −991.028465280 | −70.13 | −52.12 |
| `P_O` | 0 (min) | −991.248957880 | −991.015603080 | −61.60 | −44.05 |

Two facts must be stated plainly: **(i)** on the separated precursor, `ΔG‡(O) = −8.66 kcal/mol` is *negative* — the O saddle lies below R, so there is no Gibbs barrier at all on that reference; **(ii)** the N branch does have a genuine local barrier **once its own adduct is formed**: `G(TS_N) − G(Ylide_N)` = **+5.21 kcal/mol**.

(Table entries are individually rounded from the full precision Hartree values, so a difference of two displayed entries can differ from the directly computed difference by 0.01 kcal/mol; e.g. 7.28 − 2.06 = 5.22 by display but `(−990.933810600) − (−990.942119460) = 0.008308860 Ha × 627.5094740631 = 5.21`. Every reported difference is computed from the Hartree values, never from rounded entries.)

### 4.3 The constrained N-approach probe

`p2N_260`: Opt with `{ B 21 0 C }` fixing C5···N1 at 2.6000 Å. The constraint acted (returned distance 2.6000 Å) and the optimisation converged — **to an O-connected structure**: O(row 3) bonded to C2 (1.3483 Å) and C5 (1.4332 Å), the proton on C5 (C–H 1.0945 Å), neither N carrying hydrogen. Energy: **+1.44 kcal/mol above `P_O`** and +9.97 above `P_N`. No frequency calculation was run on this point, so it is a point on a constrained surface, not a stationary point.

### 4.4 Saddle character — why the barrier comparison is weak

Imaginary-mode assignment from the stored `.hess` files (deterministic `(dim+1)`-line chunk reader; 22/22 chunks parsed, 0 skipped for each saddle):

| Saddle | ν_imag | Atoms carrying >30 % of the maximum single-atom displacement |
|---|---|---|
| `TS_OCO` | −53.11 | H31 (1.000), H28 (0.983), H30 (0.969), H27 (0.940), C11 (0.575), C10 (0.556), C8 (0.553), C7 (0.533) — all 2.5–4.7 Å from C5 |
| `TS_N` | −55.35 | H28 (1.000), H27 (0.980), **O14 (0.945)**, H31 (0.798), H30 (0.738), H32 (0.681), C8 (0.626), C7 (0.618) |
| `TS_N_concerted` (rejected) | −36.83 | **O14 (1.000)**, H32, H35, H34, C13, H36, H31, C15 |

**Neither retained saddle has a dominant C5–X stretch in its imaginary eigenvector.** They are first-order saddles by the Hessian count, but they are floppy saddles of the loose adduct surfaces, and their Gibbs energies carry large harmonic entropy from low-frequency modes.

### 4.5 Carbene reference and spin state

| Quantity | Value |
|---|---|
| Stored carbene, imaginary frequency | −190.69 cm⁻¹ (1 mode) |
| Stored saddle → corrected minimum, ΔE | +11.38 kcal/mol |
| Stored saddle → corrected minimum, ΔG | +10.92 kcal/mol |
| Triplet − singlet (corrected min), ΔE | **−2.02 kcal/mol** |
| Triplet − singlet (corrected min), ΔG | −3.15 kcal/mol |
| Lactim − lactam tautomer, ΔE | +6.57 kcal/mol |

---

## 5. Stoichiometry and arithmetic

### 5.1 Overall reaction (for orientation only; not the comparison basis)

```
C8H6N2O (A)  +  C9H8N2O2 (B)  ->  C17H14N2O3 (P)  +  N2
atom balance: C 8+9 = 17 ; H 6+8 = 14 ; N 2+2 = 4 = 2 + 2 ; O 1+2 = 3
```

| Reaction | ΔE (kcal/mol) | ΔH | ΔG |
|---|---|---|---|
| A + B → `P_N` + N₂ | −41.13 | −40.80 | **−36.87** |
| A + B → `P_O` + N₂ | −32.60 | −32.46 | **−28.80** |

Arithmetic (Gibbs):
```
[G(P_N) + G(N2)] - [G(A) + G(B)]
  = (-991.028465280 + -109.520421380) - (-493.029905580 + -607.460222930) Ha
  = -0.058758150 Ha x 627.5094740631 = -36.87 kcal/mol
[G(P_O) + G(N2)] - [G(A) + G(B)]
  = (-991.015603080 + -109.520421380) - (-493.029905580 + -607.460222930) Ha
  = -0.045895950 Ha x 627.5094740631 = -28.80 kcal/mol
```

### 5.2 The two decisive numbers, written out

```
Product discrimination, subtraction order (P_N) - (P_O):
  dG = (-991.028465280) - (-991.015603080) Ha
     = -0.012862200 Ha x 627.5094740631 = -8.07 kcal/mol   -> P_N more stable

Barrier discrimination, subtraction order dG‡(N) - dG‡(O):
  dG = [G(TS_N) - G(R)] - [G(TS_OCO) - G(R)]
     = G(TS_N) - G(TS_OCO)
     = (-990.933810600) - (-990.959209370) Ha
     = +0.025398770 Ha x 627.5094740631 = +15.94 kcal/mol  -> O saddle lower
```

### 5.3 Full arithmetic table for every metric

All values: `(products) − (references)` in Hartree × 627.5094740631 kcal/mol. Generated mechanically in `outputs/execution_jobs/job_85405ff555594ae1b8113e58b63e89f7/outputs/final_metrics2.json` and re-derived independently by the audit job; the same table is embedded verbatim in `report/results.json` under `arithmetic_table`.

| id | quantity | arithmetic | value |
|---|---|---|---|
| M01 | P_N − R, E | (−991.262552216) − (−493.125276547 + −498.025509181) | −70.13 |
| M02 | P_N − R, H | (−990.965153540) − (−492.988871040 + −497.868944280) | −67.36 |
| M03 | P_N − R, G | (−991.028465280) − (−493.029905580 + −497.915498690) | −52.12 |
| M04 | P_O − R, E | (−991.248957880) − (−493.125276547 + −498.025509181) | −61.60 |
| M05 | P_O − R, H | (−990.951869610) − (−492.988871040 + −497.868944280) | −59.02 |
| M06 | P_O − R, G | (−991.015603080) − (−493.029905580 + −497.915498690) | −44.05 |
| M07 | P_N − P_O, E | (−991.262552216) − (−991.248957880) | −8.53 |
| M08 | P_N − P_O, H | (−990.965153540) − (−990.951869610) | −8.34 |
| M09 | P_N − P_O, G | (−991.028465280) − (−991.015603080) | **−8.07** |
| M10 | TS_OCO − R, E | (−991.191638185) − (−493.125276547 + −498.025509181) | −25.64 |
| M11 | TS_OCO − R, G = ΔG‡(O) | (−990.959209370) − (−493.029905580 + −497.915498690) | −8.66 |
| M12 | TS_N − R, E | (−991.165410430) − (−493.125276547 + −498.025509181) | −9.18 |
| M13 | TS_N − R, G = ΔG‡(N) | (−990.933810600) − (−493.029905580 + −497.915498690) | +7.28 |
| M14 | ΔG‡(N) − ΔG‡(O) = G(TS_N) − G(TS_OCO) | (−990.933810600) − (−990.959209370) | **+15.94** |
| M15 | ΔE‡(N) − ΔE‡(O) = E(TS_N) − E(TS_OCO) | (−991.165410430) − (−991.191638185) | +16.46 |
| M16 | Ylide_N − R, E | (−991.173228871) − (−493.125276547 + −498.025509181) | −14.08 |
| M17 | Ylide_N − R, G | (−990.942119460) − (−493.029905580 + −497.915498690) | +2.06 |
| M18 | TS_N − Ylide_N, G | (−990.933810600) − (−990.942119460) | +5.21 |
| M19 | A+B → P_N+N₂, G | (−991.028465280 + −109.520421380) − (−493.029905580 + −607.460222930) | −36.87 |
| M20 | A+B → P_O+N₂, G | (−991.015603080 + −109.520421380) − (−493.029905580 + −607.460222930) | −28.80 |
| M21 | A+B → P_N+N₂, E | (−991.262552216 + −109.507570943) − (−493.125276547 + −607.579302400) | −41.13 |
| M22 | A+B → P_O+N₂, E | (−991.248957880 + −109.507570943) − (−493.125276547 + −607.579302400) | −32.60 |
| M23 | B_diazo → carbene+N₂, G | (−497.915498690 + −109.520421380) − (−607.460222930) | +15.25 |
| M24 | stored carbene saddle − min, E | (−498.007371811) − (−498.025509181) | +11.38 |
| M25 | stored carbene saddle − min, G | (−497.898099030) − (−497.915498690) | +10.92 |
| M26 | triplet − singlet carbene, E | (−498.028725895) − (−498.025509181) | −2.02 |
| M27 | triplet − singlet carbene, G | (−497.920512740) − (−497.915498690) | −3.15 |
| M28 | p2N_260 − P_O, E | (−991.246658597) − (−991.248957880) | +1.44 |
| M29 | p2N_260 − P_N, E | (−991.246658597) − (−991.262552216) | +9.97 |
| M30 | A_lactim − A_lactam, E | (−493.114811839) − (−493.125276547) | +6.57 |
| M31 | sensitivity: TS_OCO − (A + stored carbene), G | (−990.959209370) − (−493.029905580 + −497.898099030) | −19.58 |
| M32 | sensitivity: TS_N − (A + stored carbene), G | (−990.933810600) − (−493.029905580 + −497.898099030) | −3.64 |

Each line above is to be read as `(...) Ha = Δ Ha × 627.5094740631 = value kcal/mol`; the full strings including the Δ and the conversion are in `report/results.json`.

---

## 6. What was tried and failed (retained, not hidden)

* **Concerted N saddle `tsN2`** — OptTS converged, but to `C5–N1 = 2.8535 Å` with the proton still on N1 (1.0572 Å) and one imaginary frequency at −36.83 cm⁻¹ dominated by an **ester oxygen**. This is a loose librational saddle, not a bond-forming saddle. **Rejected.**
* **Concerted O saddle `tsO2`** — did not converge to a first-order saddle. **Discarded.**
* **Four constrained-profile jobs** (`profN_260`, `profN_210`, `profO_260`, `profO_210`) used **one-based** atom indices in ORCA `%geom Constraints`; `profO_260` relaxed to `C5–O1 = 5.33 Å` instead of 2.60 Å. **All four invalid and discarded.**
* **Constrained approach retries** `p2N_210`, `p2O_260`, `p2O_210` (and an earlier `p2O_260`) failed with *"ORCA finished by error termination in Startup"* without an identified scientific cause; repeated submissions failed the same way. Only `p2N_260` produced a usable result.
* **O-branch proton-transfer constrained points** (`ptO2_160`, `ptO2_210`) preset an unphysical C5–H distance of 0.7007 Å and were not run.
* The job that produced `p2N_260` (`job_c50b6eaa99044f598a9b7a4e1233c2d6`) sits in the registry as `needs_reconciliation` (owner unverified) even though its input, log and geometry are present and were read successfully.
* **No IRC** was run from either retained saddle.

---

## 7. Scope and limitations

1. **Local comparison only.** The comparison is between two singlet pathways from one pre-formed carbene plus the neutral lactam. Photochemical generation of the carbene, the fate of the released N₂, cage effects, excited-state pathways, triplet reactivity, populations and yield are not modelled.
2. **Precursor assumption dominates the absolute numbers.** Moving from the stored (saddle) carbene geometry to the true minimum shifts every ΔG by ~10.9 kcal/mol; the N−O differences are unaffected because R cancels. Both reference sets are reported (M11/M13 vs M31/M32).
3. **The barrier difference is not a selectivity number.** ΔG‡(O) is negative on R, so the O channel has no Gibbs barrier on that reference at all; the two saddles are structurally dissimilar floppy complexes; the harmonic entropy of their low-frequency modes is the least reliable quantity in the whole calculation.
4. **Stage 2 is unquantified.** No proton-relocation saddle exists on either branch.
5. **Single conformer per channel.** No conformer search or Boltzmann averaging.
6. **Continuum solvation.** No explicit DCM, no counterion, no concentration correction; "1 atm ideal gas" standard state for a 0.10 M solution is the usual approximation and not corrected.
7. **Spin state.** The corrected singlet carbene is 2.02 kcal/mol *above* the triplet in electronic energy; the singlet-only comparison is therefore not a comparison of ground-state pathways, and 2 kcal/mol is within method uncertainty.
8. **Tautomer/speciation.** Only the lactam tautomer (N1–H intact) was used as the nucleophile; the lactim is 6.57 kcal/mol higher and the amidate is a different species entirely.

### Answer in one sentence

> On the common local precursor R = A_lactam + singlet carbene, the **N-connected product `P_N` is thermodynamically favoured by 8.07 kcal/mol in Gibbs energy**, but the **only located stage-1 saddles place the O channel 15.94 kcal/mol lower**, and because those saddles are floppy, structurally dissimilar adduct-surface complexes (|ν_imag| ≈ 55 cm⁻¹, no C5–X stretch character) with a *negative* apparent ΔG‡ on the O side, **this local model does not yield a defensible kinetic N/O preference** — it yields a thermodynamic preference for `P_N` and no reliable kinetic discrimination.

---

## 8. Output files

Every path below was verified to exist, with size and SHA-256 recorded in `outputs/execution_jobs/job_509ac61499ea4ac991b91e78bff8cab3/outputs/verify_report.json`.

**Reactants and controls**

| Species | Job | Input | Log | Geometry |
|---|---|---|---|---|
| `A_lactam` | `job_7ea63a014db444e1923f6115cc92e5d6` | `opt_A_lactam.inp` | `stdout.log` | `opt_A_lactam.xyz` |
| `A_lactim` | `job_15f45169807b4175bd37b90ae0a499e7` | `opt_A_lactim.inp` | `stdout.log` | `opt_A_lactim.xyz` |
| `A_amidate` | `job_cb6f07f32f69481fb37925723b7e005b` | `opt_A_amidate.inp` | `stdout.log` | `opt_A_amidate.xyz` |
| `B_diazo` | `job_76787887de6648af81e8bd9deb675671` | `opt_B_diazo.inp` | `stdout.log` | `opt_B_diazo.xyz` |
| `B_diazonium` | `job_e44f9fe85f134e0390211baede7abcac` | `opt_B_diazonium.inp` | `stdout.log` | `opt_B_diazonium.xyz` |
| `B_carbene_s` (saddle) | `job_ef11c8d605d1408f8f1ae3f6179a5aa1` | `opt_B_carbene_s.inp` | `stdout.log` | `opt_B_carbene_s.xyz`, `opt_B_carbene_s.hess` |
| `B_carbene_min` | `job_b824753a6bb14833984434ad16727093` | `cbs_minus.inp` | `stdout.log` | `cbs_minus.xyz` |
| `B_carbene_min` (check) | `job_29d754740bf2484fbd14b4f617eea49f` | `cbs_plus.inp` | `stdout.log` | `cbs_plus.xyz` |
| `B_carbene_t` | `job_67254524a1524f31a18abf23cf7b8c0a` | `opt_B_carbene_t.inp` | `stdout.log` | `opt_B_carbene_t.xyz` |
| `N2` | `job_5d1b81dce32c4ef788fe299e2697c78c` | `opt_N2.inp` | `stdout.log` | `opt_N2.xyz` |

**Products, adducts, saddles**

| Species | Job | Input | Log | Geometry |
|---|---|---|---|---|
| `P_N` | `job_009cd598494b4e3fa4dde58ce8cbf45b` | `opt_P_N.inp` | `stdout.log` | `opt_P_N.xyz` |
| `P_O` | `job_f88d916f634b4cf1934714aeff2057e5` | `opt_P_O.inp` | `stdout.log` | `opt_P_O.xyz` |
| `Ylide_N` | `job_2cc421eb3456465b9f4f39bb9b1abc70` | `ylideN.inp` | `stdout.log` | `ylideN.xyz` |
| `TS_OCO` | `job_8499632f23bf49c5b85a6222be80a408` | `tsOCO.inp` | `stdout.log` | `tsOCO.xyz`, `tsOCO.hess` |
| `TS_N` | `job_b89e6825a6ab418da3af2faa0fcb8807` | `nadd_ts_190.inp` | `stdout.log` | `nadd_ts_190.xyz`, `nadd_ts_190.hess` |
| `TS_N_concerted` (rejected) | `job_bdde37d54a6d43c88767540854551a3c` | `tsN2.inp` | `stdout.log` | `tsN2.xyz`, `tsN2.hess` |
| `p2N_260` (constrained) | `job_c50b6eaa99044f598a9b7a4e1233c2d6` | `p2N_260.inp` | `stdout.log` | `p2N_260.xyz` |

All of the above live under `outputs/execution_jobs/<job_id>/`.

**Analysis artefacts**

| Content | Path |
|---|---|
| Final arithmetic table (32 metrics + sensitivity) | `outputs/execution_jobs/job_85405ff555594ae1b8113e58b63e89f7/outputs/final_metrics2.json` |
| Raw ORCA energies + first arithmetic layer | `outputs/execution_jobs/job_b42f9ec0b49a4d22a8cea321da66b658/outputs/report_numbers.json` |
| Imaginary-mode assignment of the three saddles | `outputs/execution_jobs/job_075647aaca584340aebccbcdb603db13/outputs/mode_assignment.json` |
| Constrained-point geometry check | same job, `outputs/extra_points.json` |
| Carbene mode diagnosis + displaced geometries | `outputs/execution_jobs/job_d4ba2e47de9c4d788def24846a8e2534/outputs/carbene_diag.json`, `outputs/disp_geom/` |
| Carbene saddle-vs-minimum comparison | `outputs/execution_jobs/job_59fd757715c34912a2bf921755957f35/outputs/carbene_min.json` |
| Vibrational audit of every cited log | `outputs/execution_jobs/job_08931b337c104f639d31d11ac8164070/outputs/freq_audit.json` |
| File hashes + covalent-graph connectivity | `outputs/execution_jobs/job_509ac61499ea4ac991b91e78bff8cab3/outputs/verify_report.json` |
| Self-consistency audit of `results.json` | `outputs/execution_jobs/job_7f611f2dd8c84dccba7e8052e4b9421e/outputs/audit.json` |

**Programs written for the post-processing** (all under `code/`, all executed as managed JobContext jobs): `assign_modes6.py`, `verify_report_prog.py`, `freq_audit2.py`, `final_metrics2.py`, `carbene_min.py`, `displace_carbene.py`, `audit_report.py`, `build_structures.py`, `build_profile2.py`, `build_pt_o.py`.

---

## 9. Validation summary

| Check | Result |
|---|---|
| All cited logs terminated normally | yes (every species used in a number) |
| Every minimum: 0 imaginary frequencies | `A_lactam` 51 modes, `A_lactim` 51, `A_amidate` 48, `B_diazo` 63, `B_diazonium` 66, `B_carbene_min` 57, `B_carbene_t` 57, `N2` 6, `P_N` 108, `P_O` 108, `Ylide_N` 108 |
| Every saddle: exactly 1 imaginary frequency | `TS_OCO` −53.11, `TS_N` −55.35, `TS_N_concerted` −36.83 (rejected on geometrical grounds) |
| Chemical assignment of saddles | imaginary eigenvectors assigned atom-by-atom from `.hess`; none dominated by C5–X stretch (documented as a limitation) |
| Product identity | established by rebuilding the covalent graph from the final geometry, independent of atom order |
| Composition guard | differences computed only between species with identical composition C17H14N2O3; `A_amidate` (C8H5N2O⁻) and `B_diazonium` (C9H9N2O2⁺) are excluded from all differences |
| Arithmetic | all 32 metric values re-derived from their own printed terms by an independent audit job; 0 discrepancies |
| References and schema | all 22 evidence ids, 32 metric ids and 9 claim ids resolve; no forbidden property names; `report/results.json` schema keys present |
| File citations | every cited input/log/geometry/`.hess` staged as a declared job input, so all 49 paths were proven to exist with recorded SHA-256 |