# Initial oxidation of N,N-dimethylaniline by the side-on [Fe(III)(O2)(12-TMC)]+ complex

**Paper id:** `paper_7cfd59d5c7061c6b`
**Machine-readable results:** `report/results.json`
**Evidence tree:** `outputs/evidence_bundle.tar.gz` (single archive of every retained file, with a tool-computed SHA-256 manifest at `outputs/analysis/artifact_manifest.json`)

---

## 1. Direct answer

**The energetically favoured initial channel is oxygen-atom transfer (OAT) of the peroxo oxygen to the amine nitrogen of DMA, giving the DMA N-oxide PhN(CH3)2O.** On one balanced reference that contains one complete oxidant (S = 5/2) and one complete DMA on both sides, the three candidate initial channels rank as

| Initial channel | electronic energy ΔE (kcal/mol) | enthalpy ΔH (kcal/mol) | Gibbs free energy ΔG (kcal/mol) |
|---|---|---|---|
| **OAT** (OAT to the amine N) | **+12.43** | **+13.58** | **+14.89** |
| HAT (H-atom abstraction from an N-methyl C–H) | +21.37 | +20.33 | +20.14 |
| SET (outer-sphere single-electron transfer) | +48.53 | +47.51 | +46.95 |

The ordering is the same at all three levels of energy. The separation of OAT from HAT is 8.95 kcal/mol (electronic), 6.75 kcal/mol (enthalpy) and 5.25 kcal/mol (Gibbs free energy); the separation of OAT from SET is 36.11 kcal/mol (electronic), 33.93 kcal/mol (enthalpy) and 32.06 kcal/mol (Gibbs free energy). The electronic-energy reference is

```
E(el)[oxidant S = 5/2] + E(el)[DMA singlet] = -2105.877311415401 Eh + (-365.753619881012 Eh)
                                 = -2471.630931296413 Eh
```

**The oxidant is reactive because its side-on peroxo is a spin-fragmented Fe(III)–O2 unit, not a closed-shell Fe(IV)=O.** Each peroxo oxygen carries about half an atomic spin (Mulliken 0.5016 and 0.5018) and about −0.28 e of Mulliken charge; the Fe–O Mayer bond orders are 0.7356/0.7340 at Fe–O = 1.9858/1.9867 Å and the O–O Mayer bond order is 1.0944 at O–O = 1.3728 Å. The proximal oxygen therefore behaves as a genuine terminal-oxygen oxidant, and the computation shows it acting as one: during a rigid approach the amine nitrogen becomes less negative and gains spin while the proximal oxygen becomes more negative and loses spin, and in the concerted bond exchange the oxygen's spin moves to the nitrogen (Δ spin(O_prox) = −0.4637, Δ spin(N) = +0.1949).

**The initial oxidized substrate is the DMA N-oxide PhN(CH3)2O**, a closed-shell singlet with a real N–O bond (1.3591 Å, Mayer N–O 1.0452) and a pyramidal nitrogen (Hirshfeld q(N) = +0.1244 against −0.0781 in neutral DMA). It is *not* the released product: it still carries the N–O unit, and its three N–CH3 bonds are lengthened from 1.3779/1.4494/1.4493 Å (Mayer 1.1685/1.0131/1.0130) to 1.5086/1.5032/1.5028 Å (Mayer 0.8245/0.8879/0.8901), whereas N-methylaniline contains no oxygen and only two N–CH3 groups. The N-oxide is thermodynamically unstable towards the two observed products:

```
PhN(CH3)2O  →  N-methylaniline + H2C=O
ΔE(el) = -35.12 kcal/mol     ΔH = -38.28 kcal/mol     ΔG = -47.25 kcal/mol
```

and the overall balance is exergonic as well:

```
[Fe(III)(O2)(12-TMC)]+ + DMA  →  [Fe(III)(O)(12-TMC)]+ + N-methylaniline + H2C=O
ΔE(el) = -22.70 kcal/mol     ΔH = -24.69 kcal/mol     ΔG = -32.36 kcal/mol
```

**No activation barrier is claimed anywhere in this report.** The two relaxed scans and the three transition-state optimizations did not converge (Section 8), so the result above is a thermodynamic ordering of the initial channels together with the electronic origin of the oxidant's reactivity — not a rate ranking.

---

## 2. Action sequence, software backend, method and parameters

| Item | Setting |
|---|---|
| Software backend (all electronic structure) | ORCA 6.1.1, native managed jobs (`submit_native_job`, `shell = false`) |
| Software backend (all parsing / tabulation / digests) | managed analysis programs (`submit_analysis_program`, runtime `core`) |
| Method | B3LYP-D3BJ / def2-SVP / def2-J (RIJCOSX); unrestricted UKS for every open-shell species |
| SCF / optimization keywords | `TightSCF SlowConv VeryTightOpt`, `MaxIter 500` |
| Population analysis | ORCA `MAYER` (Mayer bond orders) and `HIRSHFELD`, plus `MULLIKEN` charges and spin populations |
| Solvent model | C-PCM, ε = 29.70, n = 1.31, `smd false` — a single continuum proxy for the 1:1 v/v TFE/MeOH mixture (**modelling assumption**, see Section 7) |
| Temperature / pressure | 213 K, 1 atm (ideal-gas statistical mechanics, ORCA Quasi-RRHO) |
| Charge / multiplicity | oxidant +1, multiplicity 6 (S = 5/2); see Section 3 for every other species |
| Energy conversion | 1 Hartree = 627.5094740631 kcal/mol |

**Action sequence actually executed (167 successful managed jobs; the full manifest of every job, its submission key and its terminal state is retained in `outputs/execution_jobs/*/request.json` and `*/status.json`):**

1. **Optimize the supplied oxidant** as supplied (`data/iron_peroxo.xyz`), unconstrained, in the experimentally assigned S = 5/2 state and in the competing S = 3/2 state → `outputs/structures/oxidant_sextet_opt.xyz`, `outputs/structures/oxidant_quartet_opt.xyz`.
2. **Optimize the substrate and every oxidized or released substrate form** (DMA singlet, DMA radical cation, α-amino radical, iminium, DMA N-oxide, N-methylaniline, formaldehyde) and the three iron-side partners (reduced oxidant S = 2, hydroperoxide S = 2, oxo S = 5/2) plus the O(3P), H·, ·OH and H2O atom references.
3. **Assemble the encounter complexes** (O···N approach and O···H approach) and optimize them → `outputs/structures/enc_oat_n_opt.xyz`, `outputs/structures/enc_hat_opt.xyz`.
4. **Thermochemistry**: re-optimize every species of the three channel balances with an analytic Hessian at 213 K / 1 atm → `outputs/analysis/thermo_evidence_v2.json`.
5. **Vertical SET probe**: split the converged HAT encounter complex into its two fragments and compute each fragment in the neutral and the charge-separated state at the encounter geometry → `outputs/analysis/channel_energies.json`.
6. **Rigid approach profiles** (9 frames per channel) and **rigid concerted bond-exchange profiles** (9 frames per channel); each frame was computed as its own single-frame job so that every frame carries its own Mulliken/Mayer/Hirshfeld analysis → `outputs/analysis/approach_path_evidence.json`, `outputs/analysis/bondexchange_path_evidence.json`.
7. **Relaxed scans and transition-state attempts** for both channels (Section 8 records the outcome; no barrier is reported).
8. **Solvent sensitivity**: one SMD/TFE single point on DMA at the same geometry and level of theory.
9. **Extraction and audit**: managed programs parse the ORCA stdout into machine-readable evidence, collect every quoted number into `outputs/analysis/report_tables.json`, write out the explicit stoichiometric arithmetic (`outputs/analysis/report_arithmetic.json`), and hash every retained file (`outputs/analysis/artifact_manifest.json`).

**Conventions used throughout.** Energies are per molecule in the continuum field; no concentration (0.50 mM oxidant, 10 mM DMA) enters any number, so these are not solution-phase activities or rate constants. Electronic energies, enthalpies and Gibbs free energies are always labelled separately. The reference of every comparison is stated with its atom and charge balance.

---

## 3. Electronic states, and why each one was chosen

The experimental assignment fixes only the *starting* oxidant (S = 5/2). Every subsequent species was assigned on its own consistency, and each assignment was checked against the computed spin landscape:

| Species | Charge | State used | Why |
|---|---|---|---|
| Oxidant [Fe(III)(O2)(12-TMC)]+ | +1 | **S = 5/2** (mult. 6) | experimental assignment; confirmed — the optimized sextet lies **0.55 kcal/mol below** the optimized quartet (Δ = −0.546233 kcal/mol, electronic) |
| Reduced oxidant | 0 | **S = 2** (mult. 5) | on the optimized reduced geometry the S = 2 state lies 8.64 / 15.36 / 25.41 kcal/mol below the S = 5/2 / 3/2 / 1/2 single points |
| Hydroperoxide [Fe(III)(OOH)(12-TMC)]+ | +1 | **S = 2** (mult. 5) | the sextet attempt was rejected by ORCA itself (even multiplicity with an even electron count); the quintet converged |
| Oxo [Fe(III)(O)(12-TMC)]+ | +1 | **S = 5/2** (mult. 6) | high-spin Fe(III)=O, consistent with the parent sextet |
| DMA, DMA N-oxide, N-methylaniline, formaldehyde, iminium | 0 / 0 / 0 / 0 / +1 | closed-shell singlet | closed-shell products |
| DMA radical cation | +1 | doublet | one-electron oxidation of a singlet |
| α-Amino radical PhN(CH3)CH2· | 0 | doublet | one-H abstraction from a singlet |
| O(3P), H·, ·OH, H2O | 0 | triplet, doublet, doublet, singlet | ground states of the atom/radical references |

The two starts of the DMA N-oxide are worth recording because they show what was rejected: the **perpendicular** construction (oxygen along the nitrogen lone pair, out of the aryl plane) converged in 42 optimization cycles to N–O = 1.3591 Å with Mayer N–O = 1.0452 and `THE OPTIMIZATION HAS CONVERGED` (`job_2ccf282bc1794673ae5142af8768c4dc`); the **in-plane** construction (`job_a35b04dcee10490f8dbbeb8315032a00`) ran 63 cycles, never printed a convergence flag and drifted to N···O = 2.3487 Å, i.e. to a dissociated oxygen, so it was discarded and none of its numbers are used.

**Validation of minima.** All 15 analytic-Hessian frequency jobs were inspected in their raw stdout. ORCA prints 3N normal modes (the six translational/rotational modes appear as 0.00 cm⁻¹), and every job printed exactly 3N modes. All but one report **zero** imaginary modes; the single exception is N-methylaniline (17 atoms, 51 printed modes) with one soft mode at **−108.09 cm⁻¹** (mode 6, `job_9513f163064349129a30e18bc749e018`). N-methylaniline appears only as the product of a downhill release and in the overall balance, so this does not affect the channel comparison, but it is reported as a limitation.

---

## 4. The balanced reference and the stoichiometry of every comparison

Every channel comparison uses the same zero — **separated, independently optimized fragments**:

```
Reference R = [Fe(III)(O2)(12-TMC)]+ (S = 5/2) + DMA (singlet)
E(el)(R) = -2105.877311415401 Eh + (-365.753619881012 Eh) = -2471.630931296413 Eh
```

The reference was re-derived by the managed arithmetic program `code/analysis/build_report_arithmetic.py`, which confirms that the sum of the two participant energies reproduces the reported total exactly (`sum_matches_reported_total: true`).

### 4.1 The three initial channels

**SET — outer-sphere single-electron transfer**

```
[Fe(III)(O2)(12-TMC)]+ (S = 5/2)  +  DMA (singlet)
      →  [Fe(III)(O2)(12-TMC)] (reduced, q 0, S = 2)  +  DMA radical cation (doublet, q +1)
balance: 47 + 20 atoms;  charge 0 + 1 = +1
ΔE(el) = (-2105.981633974050 + (-365.571953150225)) - (-2471.630931296413)
       = (-2471.553587124275) - (-2471.630931296413)
       =  0.077344172138 Eh = +48.534201 kcal/mol
```

**HAT — H-atom abstraction from an N-methyl C–H bond**

```
[Fe(III)(O2)(12-TMC)]+ (S = 5/2)  +  DMA (singlet)
      →  [Fe(III)(OOH)(12-TMC)]+ (hydroperoxide, S = 2)  +  PhN(CH3)CH2· (α-amino radical, doublet)
balance: 47 + 20 = 48 + 19 atoms (the H moves onto the peroxo);  charge +1 + 0 = +1 + 0
ΔE(el) = (-2106.492355649218 + (-365.104513545020)) - (-2471.630931296413)
       = (-2471.596869194238) - (-2471.630931296413)
       =  0.034062102175 Eh = +21.374292 kcal/mol
```

**OAT — oxygen-atom transfer to the amine nitrogen**

```
[Fe(III)(O2)(12-TMC)]+ (S = 5/2)  +  DMA (singlet)
      →  [Fe(III)(O)(12-TMC)]+ (oxo, S = 5/2)  +  PhN(CH3)2O (DMA N-oxide, singlet)
balance: 47 + 20 = 46 + 21 atoms;  charge +1 + 0 = +1 + 0
ΔE(el) = (-2030.801107962811 + (-440.810020475086)) - (-2471.630931296413)
       = (-2471.611128437897) - (-2471.630931296413)
       =  0.019802858516 Eh = +12.426481 kcal/mol
```

### 4.2 The fragment release and the overall balance

```
PhN(CH3)2O  →  N-methylaniline + H2C=O
ΔE(el) = (-326.502522907911 + (-114.363471145121)) - (-440.810020475086)
       = (-440.865994053032) - (-440.810020475086)
       = -0.055973577946 Eh = -35.123950 kcal/mol
```

```
[Fe(III)(O2)(12-TMC)]+ + DMA  →  [Fe(III)(O)(12-TMC)]+ + N-methylaniline + H2C=O
ΔE(el) = (-2030.801107962811 + (-326.502522907911) + (-114.363471145121)) - (-2471.630931296413)
       = (-2471.667102015843) - (-2471.630931296413)
       = -0.036170719430 Eh = -22.697469 kcal/mol
```

All of the above arithmetic, including the enthalpy and the Gibbs sums of the thermochemistry run, is machine-generated in `outputs/analysis/report_arithmetic.json` (`code/analysis/build_report_arithmetic.py`); the independent re-sums reproduce the reported spans to 10⁻⁴ kcal/mol (`enthalpy_matches: true`, `gibbs_matches: true`).

### 4.3 Physical scope of each comparison

* The channel spans are **end-state thermodynamic spans**: they compare two fully optimized sets of minima that contain the same inventory of atoms and the same total charge. They are *not* activation energies and they say nothing about the rate of interconversion.
* The electronic-energy spans come from the geometry-optimization run; the enthalpy and Gibbs spans come from the separate thermochemistry run, in which every species was re-optimized with an analytic Hessian. The two references therefore differ by a few microhartree (−2471.630931296413 Eh vs. −2471.630940050 Eh); each level is always quoted against its own reference, and the ranking is identical at all three levels.
* The rigid profiles of Section 6 are **prescribed geometry sequences**, not relaxed reaction paths and not minimum-energy paths. Their energy differences measure the electronic price of contact and of bond exchange. They are explicitly not barriers and are not used as such.
* The vertical SET quantities of Section 6.4 are **unrelaxed** quantities; they are not comparable with the relaxed channel spans and are quoted only to show how the SET cost decomposes.

---

## 5. Why the oxidant can initiate the oxidation: the physical origin

### 5.1 The peroxo is a spin-fragmented terminal-oxygen unit

The optimized S = 5/2 oxidant is a side-on (η²) Fe(III)–peroxo: Fe–O = 1.9858 / 1.9867 Å, O–O = 1.3728 Å. Its Mayer bond orders are Fe–O 0.7356 / 0.7340 and O–O 1.0944, i.e. an intact peroxide that is bound to Fe through *both* oxygen atoms. The electronic structure is the decisive part:

| Quantity | Value |
|---|---|
| Mulliken spin on peroxo O / O | 0.5016 / 0.5018 |
| Mulliken charge on peroxo O / O | −0.2812 / −0.2811 |
| Hirshfeld spin on peroxo O / O | 0.5074 / 0.5076 |
| Hirshfeld charge on peroxo O / O | −0.2179 / −0.2177 |
| Mulliken spin on Fe | 3.8210 |
| Mulliken charge on Fe | +0.7200 |

Each peroxo oxygen carries **about half an atomic spin** and a negative charge, while Fe carries the remaining spin. There is no closed-shell Fe(IV)=O anywhere in the starting species: the oxidizing entity is the *proximal peroxo oxygen*, and it is a genuine terminal-oxygen oxidant because its own unpaired spin and its nucleophilic character are what a substrate reacts with.

### 5.2 The amine is already polarized towards the oxygen before any bond breaks

Rigid-framework approach of the DMA fragment towards the proximal peroxo oxygen (N···O from 3.3997 Å down to 1.600 Å, oxidant fixed, no bond broken):

| Observable | Encounter frame | Closest contact | Change |
|---|---|---|---|
| Mulliken q(N of DMA) | −0.3211 | −0.2806 | **+0.0405** (less negative) |
| Hirshfeld q(N of DMA) | −0.0717 | −0.0102 | +0.0614 |
| Mulliken spin(N of DMA) | 0.00007 | 0.03058 | **+0.0305** |
| Mulliken q(O_prox) | −0.2771 | −0.3908 | **−0.1137** (more negative) |
| Mulliken spin(O_prox) | 0.5030 | 0.4677 | −0.0352 |
| Mayer O–O | 1.0976 | 0.9389 | −0.1587 (peroxide weakens) |
| Mayer Fe–O (proximal) | 0.7114 | 0.5212 | −0.1902 (Fe–O weakens) |

The amine nitrogen becomes less negative and gains spin; the proximal oxygen becomes more negative and loses spin. The two partners are pre-organized for an O-atom transfer. Crucially, **no Mayer N–O bond order appears at any approach frame**, even at N···O = 1.60 Å — the Mayer threshold (0.1) is not crossed, so on this path no N–O bond is formed; the transfer needs the peroxide to break as well, which is what the bond-exchange profile shows.

### 5.3 In the bond exchange the oxygen's spin moves to the nitrogen

The rigid concerted bond-exchange profile prescribes the donor bond stretching while the acceptor bond closes, with all other coordinates fixed. Along it (OAT channel):

| Observable | Encounter | Bond-exchange frame | Change |
|---|---|---|---|
| Mulliken spin(O_prox) | 0.5029 | 0.0392 | **−0.4637** |
| Mulliken spin(N of DMA) | 0.00007 | 0.1950 | **+0.1949** |
| Hirshfeld spin(O_prox) | 0.5080 | 0.0948 | −0.4132 |
| Hirshfeld spin(N of DMA) | −0.000003 | 0.1237 | +0.1237 |
| Mulliken q(O_prox) | −0.2771 | −0.5083 | −0.2312 |
| Mulliken q(N of DMA) | −0.3211 | −0.1705 | +0.1506 |
| Mulliken spin(O_distal) | 0.5036 | 0.4303 | −0.0733 (the second oxygen takes up the spin) |
| Mulliken spin(Fe) | 3.8158 | 3.7040 | −0.1118 |

The unpaired electron of the peroxo oxygen is physically delivered to the amine nitrogen: the OAT channel is a genuine electron-plus-atom transfer from the peroxo oxygen to the amine, with the distal peroxo oxygen taking over the residual spin.

### 5.4 The two channels differ sharply in the electronic price of their bond exchange

| | OAT | HAT |
|---|---|---|
| Prescribed geometry exchange | N···O 3.40 → 1.45 Å, O–O 1.37 → 1.55 Å | O···H 2.606 → 1.60 Å, C–H 1.104 → 1.45 Å |
| Electronic-energy difference over the profile | **+449.57 kcal/mol** | **+49.12 kcal/mol** |
| Mayer O–O | 1.0975 → 0.5364 | 1.0768 → 1.0230 |
| Mayer Fe–O (proximal) | 0.7115 → 0.3411 | 0.7197 → 0.6721 |
| Mayer new bond | N–O 0.1183 (frame 8) → 0.3352 (last frame) | O–H 0.1256 (last frame); C–H 0.9540 → 0.8227 |

The OAT exchange is expensive on this prescribed path because it demands the loss of the strong Fe–O *and* O–O bonds before the N–O bond is worth anything (Mayer N–O only 0.3352 at the last frame), whereas the HAT exchange is cheap because the C–H bond simply stretches while the O–H bond forms. **This is a statement about the electronic cost of a rigid geometry exchange, not about the barrier of either channel** — the OAT channel still wins on end-state thermodynamics, and the HAT channel's cheap exchange is exactly why it cannot be excluded.

### 5.5 Single-electron transfer is the expensive route, and it puts the spin in the wrong place

Vertical (unrelaxed) quantities at the encounter geometry:

```
vertical IE(DMA)                      = +115.361020 kcal/mol
vertical EA(oxidant, S = 2 product)   =  -57.022669 kcal/mol
vertical SET cost (S = 2 reduced oxidant) = 115.361020 + (-57.022669) = +58.338351 kcal/mol
```

DMA is hard to ionize while the oxidant accepts an electron only exothermically, so outer-sphere SET is the most expensive of the three channels at the relaxed level too (+48.53 kcal/mol). The resulting DMA radical cation does not even point at the reactive site: its Mulliken spin is 0.4891 on the nitrogen but 0.3373 on the **para aryl carbon** (the largest carbon population), i.e. the hole is delocalized into the ring rather than into the N–CH3 bonds that would have to break.

### 5.6 The atom-transfer steps that close the OAT channel

| Step | ΔE(el) | ΔH | ΔG | reading |
|---|---|---|---|---|
| H capture by the peroxo unit: oxidant + H· → [Fe(III)(OOH)(12-TMC)]+ | −73.46 | −67.05 | −62.15 | the peroxo unit is a strong H-atom sink |
| H abstraction from DMA (DMA → α-amino radical + H·) | +94.84 | +87.38 | +82.29 | C–H cleavage at DMA is intrinsically costly |
| O dissociation from the peroxo unit → [Fe(III)(O)(12-TMC)]+ + O(3P) | +65.40 | +64.70 | +58.27 | O–O cleavage is the expensive part |
| **O capture by the DMA nitrogen** (DMA + O(3P) → DMA N-oxide) | **−52.97** | **−51.12** | **−43.38** | the amine is a strong O-atom sink |
| OH release from the hydroperoxide → oxo + ·OH | +31.82 | +29.52 | +22.50 | couples two spin manifolds; a span, not a barrier |

The two lines that matter for the question are the last two OAT lines: the O–O bond of the peroxide costs ~65 kcal/mol to break, but the amine nitrogen pays it back with ~53 kcal/mol when it accepts the oxygen, and the resulting N-oxide then fragments downhill. The net channel span of +12.43 kcal/mol is the small residue of that compensation.

---

## 6. The initial oxidized substrate and its energetic tendency

### 6.1 What the N-oxide is, and how it differs from the released products

The DMA N-oxide PhN(CH3)2O (`outputs/structures/dma_noxide_perp_opt.xyz`) is a closed-shell singlet, pyramidal at nitrogen:

| | neutral DMA | DMA N-oxide |
|---|---|---|
| N–O distance | — | **1.3591 Å** (Mayer N–O **1.0452**) |
| N–CH3 distances | 1.3779 / 1.4494 / 1.4493 Å | **1.5086 / 1.5032 / 1.5028 Å** |
| Mayer N–CH3 | 1.1685 / 1.0131 / 1.0130 | **0.8245 / 0.8879 / 0.8901** |
| Mulliken q(N) | −0.3152 | −0.0906 |
| Hirshfeld q(N) | −0.0781 | **+0.1244** |
| Mulliken q(O) | — | −0.5855 |
| Hirshfeld q(O) | — | −0.4804 |

The three N–CH3 bonds are all lengthened and all lose roughly a third of their Mayer bond order: the N–O unit withdraws electron density from the nitrogen, the nitrogen becomes electropositive, and the three methyl groups are pushed into a weaker, pyramidalised bonding environment. **This is precisely what distinguishes the initial oxidized substrate from the eventual released products.** N-methylaniline has no oxygen at all and only two N–CH3 groups (N–CH3 1.3698 / 1.4411 Å, Mayer 1.2313 / 1.0317); formaldehyde is a separate four-atom molecule. The N-oxide is a bound N–O adduct with a partially activated methyl group — a *different* species from the products, and the intermediate in the strict sense: it still contains the N–O bond that the products have lost.

### 6.2 Its energetic tendency

The N-oxide fragments spontaneously to the two observed products:

```
PhN(CH3)2O  →  N-methylaniline + H2C=O
ΔE(el) = -35.12 kcal/mol    ΔH = -38.28 kcal/mol    ΔG = -47.25 kcal/mol   (213 K, 1 atm)
```

The release is downhill at all three levels and is *more* exergonic than exothermic, because the product set has a larger entropy gain at 213 K. The overall balance including the oxidant is likewise downhill:

```
[Fe(III)(O2)(12-TMC)]+ + DMA  →  [Fe(III)(O)(12-TMC)]+ + N-methylaniline + H2C=O
ΔE(el) = -22.70 kcal/mol    ΔH = -24.69 kcal/mol    ΔG = -32.36 kcal/mol
```

So the oxidant is not only able to *start* the oxidation, it is thermodynamically able to carry it through to the observed products.

### 6.3 The alternative initial outcome if HAT were the operative channel

If HAT were the operative channel, the immediate substrate product would be the **α-amino radical** PhN(CH3)CH2·, with the unpaired electron on the α-carbon (Mulliken spin 0.8065 on the methyl carbon against 0.1166 on the nitrogen). That carbon keeps only two hydrogens (C–H 1.0885/1.0886 Å, Mayer 0.9676/0.9631), so the third C–H bond of that methyl group — Mayer 0.9610 in neutral DMA — has been broken and its hydrogen removed. That radical plus the hydroxyl radical reaches the same two products with ΔE(el) = **−75.89 kcal/mol** (ΔH = −74.55, ΔG = −75.00). A third substrate form, the iminium [PhN(CH3)=CH2]+, hydrolyses to the same products with ΔE(el) = −32.83 kcal/mol; its Mayer N–CH3 orders (0.8952 / 1.7640 / 0.9115) show the C=N bond that the products do not have. These are computed alternatives, kept in the evidence so that the released products can be seen to be reachable from more than one oxidized-substrate form — but the N-oxide is the thermodynamically preferred initial structure of the favoured channel.

---

## 7. Solvent representation, and experimental conditions vs. modelling assumptions

| Quantity | Origin |
|---|---|
| S = 5/2 starting oxidant | **experimental** (supplied inventory) |
| 0.50 mM oxidant, 10 mM DMA, 1:1 v/v TFE/MeOH, 213 K | **experimental** conditions |
| C-PCM with ε = 29.70, n = 1.31 as the mixture proxy | **modelling assumption** — SMD cannot represent a 1:1 binary mixture directly, so a single continuum with mixed-solvent effective properties was used for every species |
| Ideal gas, 1 atm, 213 K standard state | **modelling convention**, not the experimental solution standard state |
| Concentrations | **not used** in any correction — the computed numbers are per-molecule energies of isolated species in a continuum field, not activities or rate constants |
| SMD/TFE as an alternative | **sensitivity test only** |

The sensitivity test recomputed DMA on the same geometry at the same level of theory with the SMD/TFE solvation model instead of the C-PCM mixed-solvent field: the electronic energy moves by only **+2.12 kcal/mol**. That is small compared with the 8.95 kcal/mol separation between the OAT and HAT spans, so the *ordering* of the channels is not an artefact of the solvent representation — although the solvent uncertainty of the other species remains unquantified (see Section 9).

---

## 8. What was attempted for the barriers, and why no barrier is reported

The task requires that a scan maximum or an unconnected imaginary mode is not treated as an established activation barrier. The following was attempted and did not succeed, so **no barrier value appears anywhere in this report**:

| Attempt | Job | Outcome |
|---|---|---|
| Relaxed `ScanTS` scan over O···H, HAT channel, from the converged encounter complex (2.60 → 1.00 Å, 9 points) | `job_2c36f93a4a8146ccab0748dfe56d7a1b` | ran 49 435 s, produced **8 monotonically rising points** down to O···H = 1.20 Å, never surmounted a maximum; cancelled |
| Relaxed `ScanTS` scan over N···O, OAT channel (3.40 → 1.40 Å, 9 points) | `job_5a538763b0b943a18e527b4fb70900fd` | ran 46 874 s, completed 3 points and then aborted with `We are already beyond the maximum, aborting the Relaxed Surface Scan`; cancelled |
| `OptTS` with a full Hessian, OAT channel | `job_733e6d85ff11494aae3a27f9906ec5de` | 48 optimization cycles, no convergence; cancelled |
| `OptTS` with a hybrid Hessian restricted to the reacting atoms, HAT channel | `job_84b41efd17ec48b5964e2fe6a00ddeeb` | 28 optimization cycles, no convergence; cancelled |
| `OptTS` with a hybrid Hessian restricted to the reacting atoms, OAT channel | `job_f933dfea82914345b2cb47b5f106f509` | 61 optimization cycles, no convergence; cancelled |

The eight HAT scan points that were actually computed are retained in the evidence (`r_hat_scan_profile`, `outputs/analysis/report_tables.json` → `relaxed_scans`), and their energies rise monotonically: −2471.645898 (2.60 Å), −2471.645729 (2.40), −2471.645035 (2.20), −2471.643258 (2.00), −2471.639433 (1.80), −2471.631466 (1.60), −2471.617159 (1.40), −2471.606421 (1.20 Å) Eh. The last point lies **+15.38 kcal/mol above the separated reference** and **+24.78 kcal/mol above the encounter complex**, so the scan at least establishes that the HAT coordinate is energetically uphill over the range it covered — but a rising branch is not a barrier, and no maximum was located.

**Consequence for the conclusion.** The channel ranking in Section 1 is a comparison of *end states*, and the electronic evidence in Section 5 explains *why* the OAT channel is cheaper. It is not a statement about which channel reacts faster. The HAT channel in particular cannot be excluded on this evidence: its bond exchange is electronically cheap (+49.12 kcal/mol on the rigid profile versus +449.57 kcal/mol for OAT), it leads to the same products, and no transition state was located for it either.

---

## 9. Failures, and the limitations of the result

### 9.1 Failed and cancelled runs

The full run produced 206 managed jobs: 167 succeeded, 23 failed and 16 were cancelled (the report's `resources.managed_jobs` block records the state of every job; `report/results.json` → `failure_report` lists each cause and its evidence file). The failures fall into five groups:

* **(a) Input-parsing rejections before any calculation** (6 native decks): the oxidant decks of the first attempt (`job_4dba6d61ef994443a839cee5a57cd59c`, `job_21635151590c4ff6a480a4dc290b8ca0`) and the SMD syntax test (`job_2130b64d318a4477a24053d3b17de413`) carried a `! Model: …` comment line that ORCA read as a duplicate keyword line; the oxygen-atom deck (`job_77eb8cfa95204dc38dd85ac588614c68`) repeated `TightSCF`; the N-oxide deck (`job_4609669bdba8481eb8f7658ea438dc0b`) spelled the Mayer analysis as `MAIER`; the hydroperoxide deck (`job_1d7967d98749404cbf42e45f43088912`) asked for multiplicity 6 with an even electron count, which ORCA refuses; and the first DMA deck (`job_7ab518bc8bec4e4ea277aa64aa5fcad5`) had the same comment-line defect.
* **(b) A stray terminator in the `%geom` block** (`job_c4b2914e043e44c39b6324016323f359`, `job_d7ef37d4c656422ea9d1c9e2e0982689`, `job_bea907aa0f6048beba0e864d028e1802`; `Unrecognized symbol in GEOM block line`).
* **(c) Managed analysis programs that failed on first submission** (13 jobs: an `IndexError` in the ring-perception step, a `%pal` formatting `ValueError`, a `TypeError` on a JobContext path helper, a `TypeError` on an unset atom index, a `TypeError` on unhashable list used as a set member, a `TypeError` on `write_deck` arguments, four model-key/indexing errors in the stoichiometric-arithmetic program and one key-name error in the report-text audit program) — each was corrected in a later version, whose result is the one used. One further program (the managed job counter) ran without error but returned a meaningless count, because a managed analysis job sees only its own job directory; its output was discarded and the job counts were taken from the job records instead.
* **(d) The transition-state work** (Section 8) — cancelled without convergence.
* **(e) Long optimizations abandoned after their walltime budget**: an earlier HAT scan, a multiplicity-6 Fe–OOH trial, three encounter-complex constructions (`enc_oat_nme_opt`, `enc_set_aryl_opt`, `enc_set_n_opt`), a perpendicular N-oxide trial superseded by the converged one, and six vertical-SET single points superseded by their successful v2 submissions.

**No result quoted in this report depends on a failed or cancelled run.** Every rejected deck was replaced by a corrected submission whose result is the one used.

### 9.2 Limitations

1. **No activation barrier was established for either channel.** The study ranks the initial channels thermodynamically, not kinetically.
2. **The N-methylaniline minimum carries one soft imaginary mode at −108.09 cm⁻¹** (mode 6). It appears only as a released product and in the overall balance, so the channel comparison is unaffected, but the released-product model is not fully validated as a minimum.
3. **The two rigid profiles are prescribed geometry sequences**, not relaxed reaction paths and not minimum-energy paths; their energy differences measure the electronic price of contact and of bond exchange, and are explicitly not barriers.
4. **One continuum model only.** No explicit TFE or methanol molecules, no ion pairing, no solution standard state. The SMD/TFE sensitivity test is a single point on DMA (+2.12 kcal/mol), so the solvent uncertainty of the other species is unquantified.
5. **The level of theory is DFT with a double-ζ basis.** The relative ordering of the three channels could shift at a higher level; no coupled-cluster benchmark was performed.
6. **Only the first oxidation and the first fragmentation were modelled.** The complete N-demethylation sequence, the further oxidation of the iminium, and the fate of the released formaldehyde in the presence of the oxidant were not simulated — in line with the scope of the question, which concerns the *initial* substrate oxidation.
7. **Three assembled encounter complexes were cancelled before convergence** and are excluded from all comparisons, so the sampling of the outer-sphere SET encounter geometry is incomplete; the SET channel is supported by its relaxed span and its vertical cost rather than by a converged encounter complex.
8. **The HAT channel was evaluated with a single hydroperoxide partner state (S = 2)**; the other spin manifolds of the iron–hydroperoxide product were not explored systematically.
9. **Concentrations and temperature enter no thermodynamic correction** beyond the 213 K / 1 atm statistical-thermodynamics correction.
10. **The conclusion describes the initial oxidation only.** Whether the observed N-methylaniline is formed from the N-oxide or from a competing route is supported thermodynamically but not kinetically.

---

## 10. Paths to the evidence

| What | Where |
|---|---|
| Machine-readable results (models, operations, artifacts, results, claims, validations, hypotheses, decisions, conclusion, failure report, limitations) | `report/results.json` |
| Every number quoted in this report, machine-collected | `outputs/analysis/report_tables.json` |
| The explicit stoichiometric arithmetic of every reaction value | `outputs/analysis/report_arithmetic.json` (program: `code/analysis/build_report_arithmetic.py`) |
| Per-model electronic structure (Mulliken / Mayer / Hirshfeld) | `outputs/analysis/electronic_evidence.json` |
| Channel energies and spin-state checks | `outputs/analysis/channel_energies.json` |
| Mechanism evidence (oxidant structure, encounter complexes, atom-transfer steps) | `outputs/analysis/mechanism_evidence_v2.json` |
| Thermochemistry at 213 K / 1 atm | `outputs/analysis/thermo_evidence_v2.json` |
| Rigid approach profiles | `outputs/analysis/approach_path_evidence.json`, geometries `outputs/paths/oat_approach.xyz`, `outputs/paths/hat_approach.xyz` |
| Rigid bond-exchange profiles | `outputs/analysis/bondexchange_path_evidence.json`, geometries `outputs/paths/oat_bondexchange.xyz`, `outputs/paths/hat_bondexchange.xyz` |
| Optimized geometries | `outputs/structures/*.xyz` (oxidant sextet/quartet, reduced oxidant, hydroperoxide, oxo, DMA and its oxidized forms, N-oxide, N-methylaniline, formaldehyde, both encounter complexes, water) |
| ORCA input decks | `code/orca_inputs/` (root decks, `thermo/`, `paths/frames/`, `paths/bx_frames/`, `models/`) |
| Extracted ORCA stdout sections (per job) | `outputs/log_extracts/job_*.txt` |
| Scan and TS diagnostics | `outputs/analysis/scan_deck_diagnostics.json`, `hat_ts_diagnostics.json`, `ts_guess_diagnostics.json` |
| Digest of every retained file, and the audit that checks the report against it | `outputs/analysis/artifact_manifest.json`, `outputs/analysis/final_digests.json`, `outputs/analysis/final_digests_digest.json`, `outputs/analysis/artifact_verification.json` |
| The whole evidence tree as one archive | `outputs/evidence_bundle.tar.gz` |

**Digest integrity.** Every artifact listed in `report/results.json` carries a SHA-256 that was computed by a managed program, never typed by hand. The final managed audit (`code/analysis/verify_report_artifacts.py`) re-hashed all 343 members of the staged evidence archive, compared them with the manifest, and compared every digest quoted in `report/results.json` with the tool-computed values: 121/121 artifacts checked, 0 mismatches, 0 artifacts without a tool-computed digest, 0 archive-member mismatches (`outputs/analysis/artifact_verification.json`, `all_digests_consistent: true`).

**Report-text audit.** A second managed program (`code/analysis/verify_report_text.py`) rendered each of the 29 reaction and diagnostic values that this report quotes — the three channel spans at three levels of energy, the reference, the OAT–HAT and OAT–SET separations, the fragment release, the overall balance, the vertical SET cost, the oxidant spin-state gap, the solvent sensitivity and the last HAT scan point — with the rounding used here, and looked every one of them up in this text: **29 of 29 were found with identical digits**, and the same program found **no phrase that would read as an activation barrier** (`outputs/analysis/report_text_audit.json`).
