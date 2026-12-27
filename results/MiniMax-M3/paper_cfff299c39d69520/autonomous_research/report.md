# Zn/proline-promoted Cadiot–Chodkiewicz coupling: catalyst, bond-forming chemistry, free-energy profile and the effect of heating to 125 °C

**Paper id:** `paper_cfff299c39d69520`  **Schema:** `autonomous-evidence-20261011`
**Machine-readable record:** `report/results.json` (17 models, 10 operations, 36 artifacts, 70 results, 12 claims, 8 validations)

---

## 1. Question and scope

The task asks for the molecular catalyst, the bond-forming chemistry and a *finite* product-formation free-energy profile that explain the Zn/proline-promoted coupling of

* **R1** = 4-ethynyltoluene (p-tolylacetylene), `Cc1ccc(cc1)C#C` — terminal alkyne,
* **R2** = 1-bromo-2-phenylacetylene (phenylethynyl bromide), `BrC#Cc1ccccc1` — 1-bromoalkyne,

with diethylzinc and L-proline as the precatalyst/ligand inventory and Cs₂CO₃ as base, in ethanol, experimentally at 125 °C. Results are reported at **298.15 K and 1 atm** (gas standard state, continuum solvent). Catalyst regeneration, a closed catalytic cycle, an energy span and a steady-state turnover frequency are **out of scope** and are not claimed anywhere in this report.

### 1.1 Level of theory and conventions

| item | choice |
|---|---|
| electronic structure | **r2SCAN-3c**, ORCA 6.1.1 |
| solvation | **SMD**, solvent *ethanol* (continuum; the task permits it) |
| thermal treatment | **GoodVibes 4.3.0**, RRHO enthalpy/entropy, symmetry correction off, imaginary frequencies retained (not projected out), `standard_state = gas_1atm` |
| temperatures | 298.15 K (primary) and 398.15 K (= 125 °C, comparison) |
| unit conversion | **kcal/mol = Eh × 627.5094740631** |
| electronic state | charge and multiplicity declared for every species; all species closed-shell singlets except where the anionic free species are charged −1 or −2 |
| code | all authored programs run as managed analysis jobs (`core` runtime); no interactive Python for any scientific number |

GoodVibes prints an explicit caution that the enthalpic and entropic terms of an SMD-solvated system cannot be safely separated. The free energies are therefore used as a *self-consistent internal comparison set*, and the temperature effect is quoted as the change of the **total** free energy rather than as an entropic driving force.

---

## 2. Answer in brief

1. **Catalyst.** Bis(L-prolinato)zinc(II), **Zn(Pro)₂**, generated in situ from Et₂Zn + 2 L-proline with expulsion of 2 ethane (−88.93 kcal/mol). Its activated form for the coupling is the **zinc acetylide Zn(Pro)(C≡C–Tol)**, formed by deprotonation of the terminal alkyne. The (S) configuration of the ligand is retained throughout.
2. **Bond-forming chemistry.** A Cadiot–Chodkiewicz coupling: a new **C(sp)–C(sp) bond** forms between C25 (the zinc-bound acetylide carbon) and C34 (the carbon that carried bromine); C34–Br33 breaks, Zn–Br33 forms, and the prolinate **nitrogen dissociates** while the carboxylate oxygen stays bound. The endpoint is the **η²-diyne adduct Zn(Pro)(Br)(η²-diyne)**; product release gives the free diyne and leaves **bromo(L-prolinato)zinc(II), ZnBrPro**, as the retained zinc species. Zinc is **Zn(II) throughout** — the coupling is a ligand substitution, not a redox step.
3. **Product.** **1-phenyl-4-(p-tolyl)buta-1,3-diyne** (C₁₇H₁₂), established from atom mapping.
4. **Profile.** On the balanced reference *Et₂Zn + 2 L-proline + R1–H + R2*: catalyst −88.93 → zinc acetylide −61.52 → pre-reactive complex −57.22 → product complex −90.07 → released product **−115.00 kcal/mol** (298.15 K). Overall ΔG = **−115.00 kcal/mol** at 298.15 K and −113.17 kcal/mol at 398.15 K. Every expression used is element- and charge-balanced.
5. **Principal activation *demand*.** The largest endothermic height among the tested product-forming transformations is the **deprotonation of the terminal alkyne**: +27.41 kcal/mol for the metal-bound prolinate and +26.78 kcal/mol for free L-prolinate, against only +4.51 kcal/mol for free carbonate. The C–C coupling itself is **exergonic** (−32.85 kcal/mol).
6. **What the activation energetics cannot establish.** **No local activation barrier exists** in this work. Four independent saddle-point searches failed; the only quantitative statement is a **lower bound of 1.17 kcal/mol** above the pre-reactive complex from a relaxed scan cancelled after 4 of 11 points. No rate-limiting step of an uncomputed full cycle is claimed.
7. **Effect of 125 °C.** The thermodynamics stay strongly favourable (−113.17 kcal/mol at 398.15 K); the haloalkyne association becomes more costly (+4.29 → +8.09 kcal/mol) so coupling *plus* association is 2.72 kcal/mol less exergonic; product release becomes 2.66 kcal/mol more exergonic. Because no barrier exists, the *rate* effect can only be stated **conditionally**: for an assumed constant barrier the Eyring ratio k(398.15 K)/k(298.15 K) is 7.7 × 10² at 15 kcal/mol and 6.4 × 10³ at 20 kcal/mol. This is an illustration with an assumed barrier and assumed activities — not a measured rate, turnover frequency or steady-state rate.

---

## 3. Evidence base

### 3.1 Species and structures

Seventeen species were carried through the work (table `outputs/species_table.csv`, provenance `outputs/structure_provenance.json`, construction manifest `outputs/structure_manifest.json`). Starting structures were built with RDKit ETKDGv3 + MMFF/UFF (`code/build_structures.py`, managed job) and every species was then optimized at r2SCAN-3c/SMD(ethanol) with a declared charge and multiplicity, and given a Hessian.

`outputs/structures/ZnPro2_optimized.xyz` was additionally treated twice: its analytic Hessian was corrupted and was replaced by an **ORCA NumFreq at the optimized geometry** (`job_dea2baa25c4f4fb290eecfb47f2b9951`, *"ORCA TERMINATED NORMALLY"*, one −31.59 cm⁻¹ mode).

### 3.2 Thermochemistry

* 16 species with Hessians were converted in **one** managed GoodVibes `scan_thermochemistry_temperature` job at **298.15 K and 398.15 K** (`job_049a1eeca10c4130ac217de1233b8ee8`; raw outputs `temperature_000.json`, `temperature_001.json`; the assembled table is `outputs/tempscan_298_398.json`).
* Zn(Pro)₂ has **no 398.15 K value**: it is not part of that scan and was treated separately by a dedicated GoodVibes job at 298.15 K only (`job_d81245e9cf8d49f7a26f14ac8b1de2db`; G(298.15) = −2580.291855 Eh).
* The profile assembly was done by the authored program `code/assemble_profile.py` (managed job `job_d2558a0c4c5c4adcb3e7dd32f4270a1a`) from those files alone — **no new chemistry**. Outputs: `outputs/free_energy_profile.json`, `outputs/free_energy_profile.csv`, `outputs/balance_check.json`.

### 3.3 Reaction-centre analysis

`code/analyze_reaction_centre.py` (managed job `job_ce2d09041dd0434097d10e4ecaff1e75`) parses the ORCA Hessian of the pre-reactive complex and both 47-atom complex geometries in a **single shared atom numbering**, identifies the nucleophilic and electrophilic sp carbons automatically (shortest C–Zn; carbon bonded to Br), and projects the imaginary mode onto the forming/breaking bond directions.

---

## 4. Result 1 — the supported active catalyst and its accessibility

**Balanced formation from the precatalyst inventory**

```
Et2Zn + 2 L-proline  ->  Zn(Pro)2 + 2 C2H6                ΔG(298.15) = −88.93 kcal/mol
```

Element- and charge-balanced (check `outputs/balance_check.json`); the overall net reaction is C₃₁H₄₁BrN₂O₄Zn on both sides.

**Activation of the terminal alkyne at the metal**

```
Zn(Pro)2 + R1-H  ->  Zn(Pro)(C#C-Tol) + L-proline         ΔG(298.15) = +27.41 kcal/mol
```

The metal-bound prolinate is a *poor* proton acceptor: deprotonating the terminal alkyne with it costs +27.41 kcal/mol, against +26.78 kcal/mol for free L-prolinate and only +4.51 kcal/mol for free carbonate. **Cs₂CO₃ is therefore the species that actually deprotonates the alkyne**; the prolinate is not a competitive base.

**Combined form (the only form available at both temperatures)**

```
Et2Zn + 2 L-proline + R1-H  ->  Zn(Pro)(C#C-Tol) + L-proline + 2 C2H6
        ΔG(298.15) = −61.52 kcal/mol      ΔG(398.15) = −59.74 kcal/mol
```

This is what makes the activated catalyst accessible in a chemically balanced way from the stated inventory. **The catalyst is Zn(Pro)₂ and the coupling-active species is the zinc acetylide Zn(Pro)(C≡C–Tol).**

**Stereochemistry.** The CIP descriptor at the proline α-carbon (priorities N > carboxyl C > ring CH₂ C > H) was computed from the signed volume of every optimized structure and calibrated against a canonical *R* reference tetrahedron (volume −3.463134). All seven proline-containing structures — L-proline, L-prolinate, Zn(Pro)₂, Zn(Pro)(C≡C–Tol), ZnBrPro, the pre-reactive complex and the product complex — give **S**. The ligand configuration is preserved.

---

## 5. Result 2 — coupling bond changes, mapped product connectivity, zinc oxidation state

### 5.1 Bond changes (identical atom numbering in both 47-atom complexes)

| quantity | pre-reactive complex | product complex | change |
|---|---|---|---|
| C25–C34 (new bond) | 3.9979 Å | **1.3421 Å** | bond formed |
| C34–Br33 | 1.7889 Å | **4.1831 Å** | bond broken |
| Zn–Br33 | 6.2202 Å | **2.2917 Å** | bond formed |
| Zn–N8 (prolinate N) | 2.0336 Å | **3.5055 Å** | **N dissociates** |
| Zn–O3 (carboxylate O) | 1.9349 Å | **1.8875 Å** | O retained |
| Zn–C25 | 1.8907 Å | 3.0061 Å | acetylide released from Zn |
| Zn–C34 / Zn–C35 | 4.8374 / 4.0937 Å | **2.3484 / 2.3014 Å** | η²-diyne binding |
| C25–C24 | 1.2237 Å | 1.2223 Å | triple bond kept |
| C34–C35 | 1.2111 Å | 1.2360 Å | triple bond relaxed |
| ∠Br33–C34–C35 | 178.94° | 61.90° | sp centre pyramidalises on Br loss |
| ∠C24–C25–C34 | 72.55° | 174.31° | linear diyne recovered |
| ∠C25–C34–C35 | 65.31° | 176.77° | linear diyne recovered |

The nucleophile attacks roughly perpendicular to the haloalkyne axis (∠C25–C34–C35 = 65° in the pre-complex), the sp carbon pyramidalises in the transition region, and the product diyne is the normal linear C≡C–C≡C unit.

### 5.2 Mapped product connectivity

The free product was reconstructed **independently** from its optimized geometry (all C–C contacts classified by length): a four-carbon chain with two triple bonds (1.2216 and 1.2213 Å) joined by one central single bond (1.3465 Å); one end is a six-membered aryl ring bearing **one methyl group** (p-tolyl), the other end is an unmethylated **phenyl**. The same reconstruction inside the zinc complex gives the chain **C24–C25–C34–C35** in the reactant numbering, i.e. *tolyl–C≡C–C≡C–phenyl*.

> **Product = 1-phenyl-4-(p-tolyl)buta-1,3-diyne, C₁₇H₁₂.**

### 5.3 Zinc oxidation state

Electron counting of the ligands gives **Zn(II) (d¹⁰, closed-shell singlet) in every zinc species**:

| species | ligands | formal Zn |
|---|---|---|
| Et₂Zn | 2 × ethyl(−1) | +2 |
| Zn(Pro)₂ | 2 × prolinate(−1) | +2 |
| Zn(Pro)(C≡C–Tol) | prolinate(−1) + acetylide(−1) | +2 |
| ZnBrPro | prolinate(−1) + bromide(−1) | +2 |
| Zn(Pro)(C≡C–Tol)(η²-R2) | prolinate(−1) + acetylide(−1) + neutral haloalkyne | +2 |
| Zn(Pro)(Br)(η²-diyne) | prolinate(−1) + bromide(−1) + neutral diyne | +2 |

The declared charge 0 / multiplicity 1 of every computed zinc species is consistent with this, and no computed Hessian shows an open-shell centre. **The coupling is a ligand substitution at zinc, not an oxidation/reduction step.** (This is a formal oxidation state from ligand charges and the declared total charge; atomic partial charges were not used.)

---

## 6. Result 3 — the balanced finite-path free-energy profile

### 6.1 The profile on one common balanced reference

Reference (ΔG ≡ 0 by definition): **Et₂Zn + 2 L-proline + R1–H + R2**.

| state | balanced composition | ΔG (298.15 K) | ΔG (398.15 K) |
|---|---|---|---|
| L0 reference | Et₂Zn + 2 L-proline + R1–H + R2 | 0.00 | 0.00 |
| L1 catalyst formed | Zn(Pro)₂ + 2 C₂H₆ + R1–H + R2 | **−88.93** | — (¹) |
| L2 zinc acetylide | Zn(Pro)(C≡C–Tol) + L-proline + 2 C₂H₆ + R2 | **−61.52** | −59.74 |
| L3 pre-reactive complex | Zn(Pro)(C≡C–Tol)(η²-R2) + L-proline + 2 C₂H₆ | **−57.22** | −51.66 |
| L4 product complex | Zn(Pro)(Br)(η²-diyne) + L-proline + 2 C₂H₆ | **−90.07** | −85.58 |
| L5 product released | ZnBrPro + diyne + L-proline + 2 C₂H₆ | **−115.00** | −113.17 |

(¹) Zn(Pro)₂ has thermochemistry at 298.15 K only, so L1 and the separated steps 1 and 2 are quoted at 298.15 K only; the *combined* activation state (L2) exists at both temperatures.

### 6.2 Stepwise free energies (all balanced)

| step | balanced expression | ΔG (298.15) | ΔG (398.15) |
|---|---|---|---|
| 1 catalyst formation | Et₂Zn + 2 L-proline → Zn(Pro)₂ + 2 C₂H₆ | −88.93 | — |
| 2 acetylide, bound prolinate as base | Zn(Pro)₂ + R1–H → Zn(Pro)(C≡C–Tol) + L-proline | +27.41 | — |
| 2b acetylide, carbonate as base | Zn(Pro)₂ + R1–H + CO₃²⁻ → Zn(Pro)(C≡C–Tol) + HCO₃⁻ + L-prolinate | +5.14 | — |
| 1+2 combined | Et₂Zn + 2 L-proline + R1–H → Zn(Pro)(C≡C–Tol) + L-proline + 2 C₂H₆ | −61.52 | −59.74 |
| 3 haloalkyne association | Zn(Pro)(C≡C–Tol) + R2 → Zn(Pro)(C≡C–Tol)(η²-BrC≡CPh) | +4.29 | +8.09 |
| 4 **C–C coupling** | Zn(Pro)(C≡C–Tol)(η²-R2) → Zn(Pro)(Br)(η²-diyne) | **−32.85** | −33.92 |
| 5 coupling + association | Zn(Pro)(C≡C–Tol) + R2 → Zn(Pro)(Br)(η²-diyne) | −28.56 | −25.84 |
| 6 **product release** | Zn(Pro)(Br)(η²-diyne) → ZnBrPro + diyne | **−24.93** | −27.59 |
| **net** | Et₂Zn + 2 L-proline + R1–H + R2 → ZnBrPro + diyne + L-proline + 2 C₂H₆ | **−115.00** | −113.17 |

### 6.3 The exchanged reservoirs

All reservoirs that are exchanged, and that must therefore appear in any balanced reference:

| reservoir | balanced expression | ΔG (298.15) | ΔG (398.15) |
|---|---|---|---|
| **base, free carbonate** | R1–H + CO₃²⁻ → R1(−) + HCO₃⁻ | **+4.51** | +4.45 |
| base, free L-prolinate | R1–H + L-prolinate → R1(−) + L-proline | +26.78 | +27.16 |
| **base, metal-bound prolinate** | Zn(Pro)₂ + R1–H → Zn(Pro)(C≡C–Tol) + L-proline | +27.41 | — |
| acetylide transmetalation | R1(−) + Zn(Pro)₂ → Zn(Pro)(C≡C–Tol) + L-prolinate | +0.64 | — |
| **acid, halide/prolinate exchange** | ZnBrPro + L-proline → Zn(Pro)₂ + HBr | −0.44 | — |
| proton transfer between reservoirs | L-prolinate + HCO₃⁻ → L-proline + CO₃²⁻ | +22.27 | +22.70 |
| ligand reservoir released on activation | one L-proline free | — | — |
| alkyl/alkyl protonolysis by-product | 2 C₂H₆ | — | — |

The last three rows of the base table are the quantitative form of one statement: **prolinate is far too weak a base to compete with carbonate** (protonating bicarbonate to carbonate costs +22.27 kcal/mol), so the proton removed from the terminal alkyne is carried by the carbonate/bicarbonate pair, and the retained zinc species after product release carries the **bromide** while one prolinate has been released as free L-proline.

### 6.4 Balance check

All **fourteen** balanced expressions used in the profile have **zero element residual and zero charge residual** (`outputs/balance_check.json`, `all_balanced: true`). The net reaction is C₃₁H₄₁BrN₂O₄Zn on both sides.

---

## 7. Result 4 — the principal activation *demand* (heights, not barriers)

### 7.1 The nine tested product-forming transformations

Each transformation was evaluated as the free-energy change of **that transformation on a common balanced reference**, i.e. as an **energy height between computed minima**.

| # | transformation | balanced expression | height (298.15 K) |
|---|---|---|---|
| T1 | terminal alkyne deprotonation by the **bound prolinate** | Zn(Pro)₂ + R1–H → Zn(Pro)(C≡C–Tol) + L-proline | **+27.41** |
| T2 | terminal alkyne deprotonation with the **carbonate** reservoir | Zn(Pro)₂ + R1–H + CO₃²⁻ → Zn(Pro)(C≡C–Tol) + HCO₃⁻ + L-prolinate | +5.14 |
| T3 | deprotonation by **free L-prolinate** | R1–H + L-prolinate → R1(−) + L-proline | +26.78 |
| T4 | deprotonation by **free carbonate** | R1–H + CO₃²⁻ → R1(−) + HCO₃⁻ | +4.51 |
| T5 | acetylide transmetalation | R1(−) + Zn(Pro)₂ → Zn(Pro)(C≡C–Tol) + L-prolinate | +0.64 |
| T6 | haloalkyne association | Zn(Pro)(C≡C–Tol) + R2 → pre-reactive complex | +4.29 |
| T7 | **C(sp)–C(sp) coupling** | pre-reactive complex → Zn(Pro)(Br)(η²-diyne) | **−32.85** |
| T8 | product release | Zn(Pro)(Br)(η²-diyne) → ZnBrPro + diyne | −24.93 |
| T9 | halide-for-prolinate exchange | ZnBrPro + L-proline → Zn(Pro)₂ + HBr | −0.44 |

**The principal activation demand is the deprotonation of the terminal alkyne**: +27.41 kcal/mol for the metal-bound prolinate (T1) and +26.78 kcal/mol for free L-prolinate (T3). If Cs₂CO₃ does the deprotonating, the same step costs only +4.51 to +5.14 kcal/mol (T4/T2). The C–C coupling that forms the product bond is **exergonic** and carries no thermodynamic penalty of its own.

### 7.2 Why this is a height and not a barrier — and what the difference means

* A **local activation barrier** is the free-energy difference between the immediately preceding minimum and the **saddle point of that one transformation**. It is the only quantity that enters a rate law.
* An **energy height** is measured from a fixed common reference to a state of the path. It therefore also contains the free energy of everything already consumed along the way.
* Numerically, the two differ by the height of the transformation's own reactant state above the common reference (for T7, the pre-reactive complex sits at −57.22 kcal/mol, so the product state is at −90.07 kcal/mol while the coupling step itself contributes −32.85 kcal/mol).

**Here only heights exist, because no saddle point was located.** The difference between the two quantities is therefore not a numerical correction that could be applied to the heights; it is a *missing calculation*. Consequently this report identifies **where the thermodynamic cost of the path lies (alkyne deprotonation)**, and explicitly does **not** identify a rate-limiting step of a full cycle.

### 7.3 The failure, stated explicitly

| attempt | outcome |
|---|---|
| ORCA OptTS from guess F (`TS_Mode { B 25 34 }`) | **cancelled** after 38 cycles; negative Hessian eigenvalues 9 → 8 → 5 → 3 → 2; TS-mode eigenvalue −0.0109 Eh/bohr²; the eigenvector is delocalized over the phenyl ring, not the coupling coordinate; last single point −5408.793689 Eh, no normal termination |
| ORCA OptTS from guess A (four-centre Zn–C–C–Br) | **error termination in LEANSCF** at cycle 2 (Last DIIS Error 1.05 × 10⁻³) |
| pysisyphus 1.0.0 `locate_transition_state` (rsprfo, gau, 200 cycles, Hessian from calculation) | **cancelled** at cycle 96: "Unexpected energy increase", trust radius collapsed to 0.1 au, `orca_2json` returning code 2 on every cycle |
| ORCA NEB saddle-point search | **cancelled** with the image ladder still descending |
| ORCA constrained relaxed-surface scan | **failed**: "GSTEP: could not impose initial constraints" |
| pysisyphus relaxed scan of the C25–C34 coordinate (fallback) | **cancelled** after **4 of 11** requested points; the electronic energy rises **monotonically** by **+1.17 kcal/mol** over the scanned fragment (7.559 → 3.400 Å); the first point reproduces the pre-complex electronic energy to within 0.005 kcal/mol |

Two consequences, both used honestly above:

1. **The +1.17 kcal/mol figure is a lower bound, not a barrier.** The scan maximum was never reached, so the only legitimate statement is *"the coupling activation energy exceeds 1.17 kcal/mol above the pre-reactive complex"*.
2. **The pre-reactive complex is a genuine minimum.** Its 141 modes contain exactly one imaginary frequency, −3.70 cm⁻¹, whose eigenvector is dominated by the tolyl-methyl hydrogens (atoms 26–32) and whose projection on the forming C25–C34 bond is only **−0.0033** (on the breaking C34–Br33 direction 0.0077, on Br–Zn −0.0066). It is a torsion, **not** evidence of a coupling transition state.

Per the submission protocol, no scan maximum, no program exit and no unconnected imaginary mode is reported as a barrier anywhere in this work.

---

## 8. Result 5 — the effect of heating to 125 °C

### 8.1 What the computed thermodynamics say (398.15 K computed independently)

| quantity | 298.15 K | 398.15 K | change |
|---|---|---|---|
| overall reaction ΔG | −115.00 | −113.17 | still strongly exergonic |
| haloalkyne association | +4.29 | +8.09 | **3.79 more costly** |
| coupling + association | −28.56 | −25.84 | **2.72 less exergonic** |
| intrinsic coupling step | −32.85 | −33.92 | 1.08 more exergonic |
| product release | −24.93 | −27.59 | **2.66 more exergonic** |
| combined activation state | −61.52 | −59.74 | 1.78 less exergonic |

Heating therefore does **not** destabilise the reaction thermodynamically. What it does is make the *association* of the 1-bromoalkyne with the zinc acetylide more costly (a purely entropic effect of bringing two species together) while making product release slightly more exergonic.

### 8.2 The conditional rate/timescale illustration

Because **no barrier was computed**, the rate effect of heating cannot be derived from these calculations. What can be given is an explicitly conditional illustration with a fully stated model:

* **Kinetic model:** transition-state theory for one bimolecular coupling event,
  `k2 = (kB T / h) / c(std) · exp(−ΔG‡ / RT)`, and `k_obs = k2 · a(Zn-acetylide) · a(R2)`.
* **Standard state:** c(std) = 1 M.
* **Reactant activities (assumed):** a(Zn-acetylide) = 0.010 M, a(R2) = 0.100 M.
* **Temperature assumption:** ΔG‡ is assumed **constant** between 298.15 K and 398.15 K, because no barrier exists to supply a temperature dependence.
* **Result:** a pseudo-first-order rate constant and its ratio.

| assumed ΔG‡ (kcal/mol) | k_obs(298.15 K) [s⁻¹] | k_obs(398.15 K) [s⁻¹] | ratio 398/298 | timescale at 298.15 K | timescale at 398.15 K |
|---|---|---|---|---|---|
| 10 | 2.91 × 10⁴ | 2.69 × 10⁶ | 9.3 × 10¹ | 3.4 × 10⁻⁵ s | 3.7 × 10⁻⁷ s |
| 15 | 6.28 | 4.85 × 10³ | 7.7 × 10² | 0.16 s | 2.1 × 10⁻⁴ s |
| 20 | 1.36 × 10⁻³ | 8.73 | 6.4 × 10³ | 7.4 × 10² s | 0.11 s |
| 25 | 2.94 × 10⁻⁷ | 1.57 × 10⁻² | 5.3 × 10⁴ | 3.4 × 10⁶ s | 64 s |
| 30 | 6.35 × 10⁻¹¹ | 2.83 × 10⁻⁵ | 4.5 × 10⁵ | 1.6 × 10¹⁰ s | 3.5 × 10⁴ s |

**What this establishes, and what it does not.** The illustration shows that the *size* of the rate increase on heating is steeply barrier-dependent: at a 15 kcal/mol barrier the reaction speeds up by ~10³, at 20 kcal/mol by ~10⁴. Because the actual barrier is unknown, the computed thermodynamics alone **cannot** predict the rate at 125 °C. Every number in the table is conditional on an assumed barrier and on assumed activities; none of them is a measured rate, a turnover frequency or a steady-state rate, and none of them identifies the coupling as rate-limiting.

---

## 9. Summary of supported conclusions and unresolved questions

### Supported

1. The active catalyst is **bis(L-prolinato)zinc(II)**, formed balanced from Et₂Zn + 2 L-proline + 2 ethane (−88.93 kcal/mol); the coupling-active form is the **zinc acetylide** (combined activation −61.52 kcal/mol at 298.15 K, −59.74 at 398.15 K). *(C_active_catalyst)*
2. The bond-forming event is a **C(sp)–C(sp) coupling** with Zn–Br formation and **prolinate N dissociation / O retention**, ending at **Zn(Pro)(Br)(η²-diyne)**; product release gives the diyne and the retained **ZnBrPro**. *(C_coupling_bond_changes)*
3. The product is **1-phenyl-4-(p-tolyl)buta-1,3-diyne**, mapped from the reactants. *(C_product_connectivity)*
4. **Zn(II) throughout**; the coupling is a ligand substitution, not redox. *(C_zinc_oxidation_state)*
5. A **balanced numerical profile** exists from the precatalyst to product release (−115.00 kcal/mol at 298.15 K), with all ligand/base/acid reservoirs identified. *(C_profile_balanced, C_reservoirs, C_balanced_expressions)*
6. The **principal activation demand** among the tested transformations is the **deprotonation of the terminal alkyne** (+27.41 / +26.78 kcal/mol), with carbonate making it cheap (+4.51). *(C_principal_activation_demand)*
7. The computed **temperature effect** to 398.15 K is thermodynamically benign. *(C_temperature_effect)*
8. The **(S) ligand configuration is retained** throughout. *(C_stereochemistry_retained)*

### Unresolved or partial

1. **The local activation barrier of the C(sp)–C(sp) coupling — and of every other transformation — is unresolved.** Four saddle-point searches failed; only a **+1.17 kcal/mol lower bound** is available. No rate-limiting step is identified. *(C_coupling_barrier_unresolved)*
2. The rate effect of 125 °C is **conditional only** on an assumed barrier and assumed activities. *(C_eyring_conditional)*
3. The principal activation demand is reported as a **height**, not a barrier, so the ranking locates the thermodynamic cost of the path but not the kinetic bottleneck. *(C_principal_activation_demand — outcome `partial`)*

### Further limitations

* Zn(Pro)₂ has **no 398.15 K thermochemistry**, so steps 1 and 2 are quoted at 298.15 K only (the combined form covers both temperatures).
* **Br⁻ has no computed free energy**; the halide reservoir is represented by molecular **HBr** only.
* Ions are treated as **free species** in a continuum solvent: no activity coefficients, no Cs⁺ pairing, no concentration effects.
* Several computed minima carry small soft imaginary modes (−3.70, −31.59, −9.02, −21.32, −26.33 cm⁻¹) that are torsions/librations; they were retained, not projected out.
* Only r2SCAN-3c/SMD was affordable for the 47-atom complexes; absolute free energies carry the usual semi-local error.
* Alternative zinc species (alkoxide, hydroxide, mono-prolinate) were **not** computed and are therefore not excluded.

---

## 10. Reproducibility map

| content | file |
|---|---|
| species inventory (formula, charge, multiplicity, role) | `outputs/species_table.csv` |
| structure construction provenance | `outputs/structure_manifest.json` |
| species → optimized geometry / Hessian job / optimization job | `outputs/structure_provenance.json` |
| G, H, S at 298.15 K and 398.15 K for 16 species | `outputs/tempscan_298_398.json` |
| GoodVibes for Zn(Pro)₂ (298.15 K) | `outputs/execution_jobs/job_d81245e9cf8d49f7a26f14ac8b1de2db/outputs/derive_thermochemistry/goodvibes/a3145eaf9161/thermochemistry.json` |
| ORCA NumFreq of Zn(Pro)₂ | `outputs/execution_jobs/job_dea2baa25c4f4fb290eecfb47f2b9951/stdout.log` |
| reaction-centre geometry and imaginary-mode analysis | `outputs/execution_jobs/job_ce2d09041dd0434097d10e4ecaff1e75/outputs/reaction_centre_analysis.json` (+ `reaction_centre_geometry.csv`) |
| pre-reactive complex Hessian | `outputs/execution_jobs/job_bba39ed9f345498cb59d48a745350362/outputs/calculate_hessian/orca/013ee42b3f2c/job.hess` |
| relaxed-scan fragment (4 of 11 points) | `outputs/execution_jobs/job_e2710902ac634af2a425d2c9ffd39f8f/outputs/scan_reaction_coordinates/pysisyphus/ffbfd18ab4fc/relaxed_scan.dat` |
| **assembled profile, ladder, reservoirs, balance check, geometry, connectivity, oxidation states, stereochemistry, Eyring illustration** | `outputs/free_energy_profile.json` (+ `free_energy_profile.csv`, `balance_check.json`) |
| authored analysis programs | `code/assemble_profile.py`, `code/analyze_reaction_centre.py`, `code/build_structures.py` |
| failed saddle-point searches (evidence) | `outputs/execution_jobs/job_204715fc403948fc9a27f1a2ca614f3e/`, `job_7e291bbae3ed4460920a3c6a8e286aa6/`, `job_1a43baa764c64a35b1ef5b3450cf0582/`, `job_758724f7a45941aca6433e876c318fa3/`, `job_2be05ce4c0734a73ae6a7d835565a234/` |
| machine-readable submission | `report/results.json` |

All file names, SHA-256 digests, model identities, operation records, result extraction locators and claim/validation links are in `report/results.json`.

---

## 11. Honest statement of what this work does *not* show

* It does **not** give a local activation barrier for the coupling. Every attempt to locate one failed; the +1.17 kcal/mol scan rise is a lower bound only.
* It does **not** identify a rate-limiting step, and it does **not** compute an energy span or a turnover frequency.
* It does **not** model the potassium/caesium carbonate as an ion pair, does not include aggregation, and does not include explicit solvent molecules; the carbonate reservoir is present as CO₃²⁻/HCO₃⁻ free ions.
* It does **not** exclude alternative zinc species or alternative active catalysts.
* It does **not** establish any asymmetric induction: the ligand is (S) throughout, but no chiral transition state was located.
* The rate numbers at 125 °C are an **illustration with an assumed barrier**, not a prediction of the experimental rate.
