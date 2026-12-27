# Initial activation of the isoquinoline Mukaiyama-Mannich reaction by catalysts A-E

## 1. Direct answer

Catalysts A-E activate the isoquinoline Mukaiyama-Mannich reaction by forming halogen bonds from the sigma holes of their ortho aryl iodines to the carbonyl oxygen of the acylisoquinolinium cation QT+, which is the electrophile present when the catalyst is added because Q and T are premixed for 30 min at 193.15 K. Binding polarises the carbonyl and makes the attacked carbon more electrophilic (the charge change on the attacked carbon is negative wherever binding occurs, i.e. the carbon becomes more positive; the iminium-carbon change is -0.00073 to -0.005544 e over the 22 QT+ microstates and the chloroformate acyl-carbon change -0.008987 to +0.002905 e over the 22 chloroformate microstates (the attacked-carbon charge change is negative in every microstate that retains a halogen bond), while the catalyst-level values are -0.00166 to -0.00303 e for the QT+ iminium carbon with the free-catalyst populations and -0.00167 to -0.00429 e with the bound ensemble, and -0.00047 to -0.00246 e for the chloroformate acyl carbon; C=O elongation 0.0005-0.0062 A in every microstate that retains a halogen bond, QT+ HOMO-LUMO gap 2.3236 -> 2.0487 eV in the strongest chelate). (1) A versus B: the only molecular difference is the prepared axial arrangement of the two iodines. A's convergent C-I axes (50.46/47.90 degrees, I...I 5.513/5.670 A) allow a bidentate arrangement that B's antiparallel axes (180.00/177.16 degrees, I...I 8.235/8.221 A) forbid; A's QT+ binding is 111 times stronger than B's and its chloroformate binding 42 times stronger (K_eff(T) 662 against 16 mol^-1 L), which is why A gives 2.663x and B 1.172x over the uncatalysed reaction. In the competitive pre-equilibrium A holds 1.23e-4 mol/L of chloroformate and 5.30e-5 mol/L of QT+ while B holds 9.41e-6 and 1.54e-6 mol/L and leaves 95.6 % of its catalyst free; in the relaxed chloroformate complexes the bidentate constructions of A, C, D and E lose their strict halogen bond on relaxation (n_halogen_bonds_strict = 0, second C-I...O angle 27.8-116.9 degrees), so the A/B difference in this channel is a difference in binding free energy and in the accessibility of the bidentate arrangement rather than a retained two-centre halogen bond. (2) C versus D: the ethynyl spacer of D rigidly holds the sigma holes convergent (41.12 degrees, I...I 4.267 A) whereas the para-phenylene of C can rotate into an antiparallel arrangement (40.8 % of its population, 177.76-180.00 degrees, I...I 8.220 A) that forbids chelation; D's best chelate is more stable (dG(1 M) -17.845 against -14.120 kJ/mol, E_int -52.004 against -44.885 kJ/mol) and D also binds the chloroformate 102 times better, so D gives 2.678x against C's 1.461x. Both catalysts are however already saturated with QT+ in the competitive pre-equilibrium (99.1 % and 97.5 % of the catalyst inventory; 2.478e-4 against 2.437e-4 mol/L bound), so the QT+ channel cannot separate them and the measurable difference is carried by the chloroformate channel, where D holds 4.77e-6 mol/L against C's 6.44e-8 mol/L. C nevertheless keeps the better chelate geometry of the two - it is the only catalyst with a QT+ complex retaining two strict halogen bonds (3.140/3.109 A, 161.9/161.2 degrees) and the largest QT+ polarisation - so the C/D contrast is driven by the conformational accessibility and the chloroformate channel, not by the quality of C's best contact. (3) C versus E: E's peri biphenyl puts the two iodines close (4.354/4.622 A) but with the axes at 99.47/104.96 degrees, so neither of its chelate geometries retains a contact (4.31-4.49 A, 114.2-114.4 degrees) and its QT+ ensemble association free energy is +2.678 against C's -13.232 kJ/mol; in the competitive pre-equilibrium C holds 2.478e-4 mol/L of QT+ against E's 4.85e-5 mol/L (a factor of 5.11), which explains the C > E ordering at 1, 3, 4, 5, 6 and 12 h. That explanation stops at the 8 h crossing: the computed initial-activation equilibria are equilibrium, concentration-weighted and time-independent quantities that cannot produce the 2-point inversion (E would need 23.34 mol/L of QT+ to match C, 467 times the actual concentration; the 2-point difference is inside the rounding interval and every C/E rate window overlaps), so the cause of the crossing remains unresolved within the initial-activation scope, and it is not a conformational artefact of E (twist-minimum spread 0.270 kJ/mol, population swap changes K_eff(QT+) by a factor 0.86). (4) Catalyst versus uncatalysed: the enhancements D 2.678x, A 2.663x, C 1.461x, E 1.335x and B 1.172x are explained in part but not in full by the molecular comparison. What the calculations do establish is the mechanism and the inventory constraint: at 0.5 mol% the 2.5e-4 mol/L of catalyst is the limiting quantity, the two electrophiles compete for it, and the catalysts divide accordingly - C and D saturate their catalyst with QT+, A and E hold the chloroformate instead, and B leaves 95.6 % of the catalyst unbound. What they cannot establish is that the amount of bound chloroformate is what decides the rate: of the 10 catalyst pairs, 6 hold more bound chloroformate and are slower, and no single computed quantity reproduces the measured ordering (the total bound-state weighted activation index agrees for 8 of 10 pairs, the free-population weighted one for 9 of 10 and K_eff(T) for 7 of 10). The per-channel analysis instead bounds what each channel would have to deliver: a bound QT+ complex would have to be 94 (C), 346 (E), 345 (D) or 1569 (A) times faster than the uncatalysed pathway and a bound chloroformate complex 6.8 (E), 35 (A), 47 (B), 881 (D) or 17903 (C) times faster. All numbers are GFN2-xTB/ALPB(THF) with GoodVibes RRHO thermochemistry at 193.15 K, and the free energies are given in the raw gas-1-atm convention with the 1 mol/L conversion reported separately.

Units used throughout: free energies in kJ/mol, electronic interaction energies in kJ/mol, association constants in mol^-1 L (dimensionless equilibrium constant divided by the 1 mol/L standard concentration), concentrations in mol/L, distances in angstrom, angles in degrees, Mulliken charges in elementary charges, apparent rate constants in h^-1.

## 2. What the catalyst meets, and the models that were computed

`data/system.json` gives the mixing order as *Q and T at -80 C for 30 min; add catalyst, stir 5 min; add K*. The electrophile that is therefore present when the catalyst arrives is the **acylisoquinolinium cation QT+**, not the free chloroformate: 0.50 mmol of Q and 0.525 mmol of T in 10.0 mL of THF give c(QT+) = 0.05 mol/L and a residual free chloroformate of only 0.025 mmol = 0.0025 mol/L. This stoichiometric fact is the single most important input to the whole analysis, because the two possible halogen-bonded pools differ in absolute size by a factor of twenty.

Molecular models (all neutral closed-shell singlets, except the QT+ cation, also a closed-shell singlet; atom correspondence and element sequences are recorded in `code/model_manifest.json` and in the `systems` block of `report/results.json`):

| id | identity | model | formula | charge | mult | role |
|---|---|---|---|---|---|---|
| A | F12-ortho-iodo-p-terphenyl axial isomer A | code/structures_opt/AB_S1.xyz | C18F12I2 | 0 | 1 | catalyst |
| B | F12-ortho-iodo-p-terphenyl axial isomer B | code/structures_opt/AB_O1.xyz | C18F12I2 | 0 | 1 | catalyst |
| C | 1,4-bis(2-iodo-3,4,5,6-tetrafluorophenyl)benzene | code/structures_opt/C_S1.xyz | C18H4F8I2 | 0 | 1 | catalyst |
| D | 1,2-bis(2-iodo-3,4,5,6-tetrafluorophenyl)ethyne | code/structures_opt/D_S1.xyz | C14F8I2 | 0 | 1 | catalyst |
| E | 2,2′-diiodo-3,3′,4,4′,5,5′,6,6′-octafluorobiphenyl | code/structures_opt/E_t45.xyz | C12F8I2 | 0 | 1 | catalyst |
| Q | isoquinoline | code/structures_opt/Q.xyz | C9H7N | 0 | 1 | reagent |
| T | 2,2,2-trichloroethyl chloroformate | code/structures_opt/T.xyz | C3H2Cl4O2 | 0 | 1 | reagent |
| K | 1-methoxy-2-methyl-1-(trimethylsiloxy)prop-1-ene | code/structures_opt/K.xyz | C8H18O2Si | 0 | 1 | reagent |
| QT+ | acylisoquinolinium cation (2,2,2-trichloroethyl isoquinolinium-1-carboxylate) | code/structures_opt/QTplus.xyz | C12H9NO2Cl3+ | 1 | 1 | the electrophile that is present when the catalyst is added: Q and T are premixed for 30 min at 193.15 K before the catalyst is added, so the acylation has already happened; QT+ is also the uncatalysed reference state of the reaction |
| P | Methyl 1,2-dihydro-α,α-dimethyl-2-[(2,2,2-trichloroethoxy)carbonyl]-1-isoquinolineacetate | data/system.json | C17H18Cl3NO4 | 0 | 1 | isolated product; not calculated in this study (the scope is initial activation) |

A and B are **prepared atropisomers** and are treated as such: the conformational ensemble of each averages only over the twist classes of that same axial isomer (A: 2 minima, Gibbs spread 0.653 kJ/mol; B: 2 minima, spread 0.702 kJ/mol). For C, D and E the axial and torsional populations are **inferred** from the computed conformational energies and are reported as such (C 59.2 % same-side / 40.8 % opposite-side; D 30.9 % / 69.1 %; E two twist minima 0.270 kJ/mol apart, no axial population computed because every E grid job failed).

## 3. Action sequence, software, method and parameters

1. **Model construction** (Agent-authored programs, `code/build_free_models.py`, `code/build_E_models.py`, `code/build_ion.py`, `code/build_conformer_grid.py`, `code/build_complexes.py`): idealised geometric models of A/B/C/D with the axial identity imposed explicitly, E biphenyl twist models, the QT+ cation built from Q and T, a systematic axial/torsional grid, and 44 catalyst-electrophile complexes in a monodentate and a bidentate (chelate) mode, with a 36 x 24 torsion scan per chelate construction. The construction manifest is retained at `research/complex_manifest.json`.
2. **Native electronic structure**: 119 native `xtb` 6.7.1 (a45f05d) GFN2-xTB/ALPB(THF) jobs, `xtb <structure>.xyz --gfn 2 --ohess tight --alpb thf --chrg N --uhf 0`, i.e. a tight geometry optimisation followed by a GFN2-xTB Hessian, for every free catalyst, free electrophile, grid point and complex. Charge and multiplicity are declared for every job (`--chrg`/`--uhf`). The retained outputs (stdout, Mulliken charges, Wiberg bond orders, vibspectrum, optimised geometry) are in `research/staging/xtb_bundle.tar` and `research/staging/xtb_bundle/`; the species-to-job map is `research/label_to_job.json`.
3. **Thermochemistry**: GoodVibes 4.3.0 (`code/thermo_goodvibes.py`) over the retained native jobs - RRHO with Grimme quasi-harmonic entropy (`QS='grimme'`), `s_freq_cutoff` 100 cm-1, frequency and ZPE scale factors 1.0 (the GoodVibes Truhlar scaling database has no GFN2-xTB entry), uniform inversion of modes with |nu| < 25 cm-1. T = 193.15 K throughout.
4. **Analysis stages**: descriptors (`code/extract_descriptors.py`), association free energies (`code/association_analysis.py`), activation descriptors (`code/activation_analysis.py`), series comparison and time-course analysis (`code/series_comparison.py`), electronic interaction energies and validation (`code/final_validation.py`), stoichiometry and the C/E crossover (`code/extension_analysis.py`), the competition-aware pre-equilibrium (`code/preequilibrium_analysis.py`) and the checksum inventory (`code/artifact_inventory.py`). Every program was run through the managed programmable-analysis layer in the `goodvibes` runtime (`/inspire/.../ResearchChemBench/.envs/general-modern-openmpi5/bin/python`).

### Standard-state bookkeeping

- Raw thermal convention (primary, retained for every quantity): GoodVibes gas reference c = P/(R T) = 101.325 kPa / (8.3144621 J/(mol K) x 193.15 K) = **0.0630940 mol/L**.
- Conversion to the common 1 mol/L convention (reported separately): dG = R T ln(c_1M/c_gas) = **+4.437417 kJ/mol per species**; because an association converts two free species into one complex, the net conversion for an association free energy is **-4.437417 kJ/mol**.
- All `dG_assoc` values quoted as '1 mol/L' already carry that conversion; the raw gas-1-atm value is always retained alongside for every per-conformer entry (`research/association.json`, `research/activation.json`).
- Energies, enthalpies and free energies are kept distinct throughout: `E_int` is an electronic interaction energy, `dH_assoc` is an enthalpy, `dG_assoc` is a free energy.

### Halogen-bond criterion

A contact is called a halogen bond when, in the **relaxed** complex geometry, I...O <= 3.50 A (van der Waals radii I 1.98 + O 1.52) and C-I...O >= 120 deg (Cavallo). The stricter variant additionally requires I...O=C >= 90 deg, i.e. that the carbonyl oxygen and not the carbonyl carbon faces the sigma hole. Contact classes: linear (>= 120 deg), oblique (90-120 deg), backside (distance ok but the oxygen does not face the sigma hole), none (> 3.50 A).

One limitation of this criterion is disclosed because it matters for the mechanism. Only one QT+ microstate in the whole series retains TWO strict contacts (C_s2_QT_chelate), and **no** chloroformate microstate does: all eight relaxed T chelates have n_halogen_bonds_strict = 0, with the second C-I...O angle between 27.8 and 116.9 degrees and the shortest I...O distance between 3.34 and 4.10 A. The bidentate chloroformate constructions are nevertheless the most stable T microstates in free-energy terms for A, D and E, so they contribute to the reported binding free energies without being retained halogen bonds. Every statement about the chloroformate channel below says which of the two it rests on.

## 4. Results

### 4.1 The two activation channels and the catalyst inventory that limits them

At 0.5 mol% the flask holds 2.5e-4 mol/L of catalyst, and that - not the electrophile pool - is what limits how much electrophile can be held: the two electrophiles compete for the same catalyst, so the amount of either bound to it can never exceed 2.5e-4 mol/L. The stage-J competitive pre-equilibrium solves

```
[cat]     = c_cat / (1 + K_QT c(QT+) + K_T c(T))
[cat.QT+] = K_QT c(QT+) [cat]        [cat.T] = K_T c(T) [cat]
```

with c(QT+) = 0.05 mol/L and c(T) = 0.0025 mol/L (the stoichiometric excess of chloroformate after the 30 min premixing of Q and T). The table below gives, for each catalyst, how the catalyst inventory is divided and how much of each electrophile pool is thereby sequestered:

| catalyst | K_eff(QT+) / mol^-1 L | bound QT+ / mol/L | % of catalyst on QT+ | % of QT+ pool bound | K_eff(T) / mol^-1 L | bound T / mol/L | % of catalyst on T | % of T pool bound | free catalyst / mol/L |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 14.307 | 5.304e-05 | 21.2 % | 0.1061 % | 662.486 | 1.228e-04 | 49.1 % | 4.912 % | 7.415e-05 |
| B | 0.129 | 1.543e-06 | 0.6 % | 0.0031 % | 15.754 | 9.415e-06 | 3.8 % | 0.377 % | 2.390e-04 |
| C | 2315.075 | 2.478e-04 | 99.1 % | 0.4956 % | 12.033 | 6.440e-08 | 0.0 % | 0.003 % | 2.141e-06 |
| D | 3146.528 | 2.437e-04 | 97.5 % | 0.4874 % | 1230.572 | 4.765e-06 | 1.9 % | 0.191 % | 1.549e-06 |
| E | 17.046 | 4.850e-05 | 19.4 % | 0.0970 % | 1016.334 | 1.446e-04 | 57.8 % | 5.784 % | 5.691e-05 |

This table replaces the stage-G 'activated concentration', which multiplied the catalyst saturation fraction by the electrophile concentration and therefore exceeded the total catalyst inventory by a factor of 73 for C and 88 for D. Two consequences are immediate. First, the chloroformate channel is small in absolute terms whatever the catalyst does: the whole residual pool is only 0.0025 mol/L, so even a catalyst that holds all of it would hold 0.0025 mol/L. Second, C and D are already saturated with QT+ (99.1 % and 97.5 % of the inventory) and hold essentially the same amount of it (2.478e-4 against 2.437e-4 mol/L), so the QT+ channel cannot distinguish them; their whole measurable difference has to come from the chloroformate channel.

The other side of the same calculation is how fast each bound complex would have to be for the channel to carry the measured enhancement on its own. With beta the fraction of the free electrophile pool held by the catalyst and E the observed enhancement, the required per-complex acceleration is r = 1 + (E - 1)/beta:

| catalyst | QT+ channel: pool held | required per-complex acceleration | T channel: pool held | required per-complex acceleration |
|---|---|---|---|---|
| A | 0.1061 % | 1569.0x | 4.912 % | 34.9x |
| B | 0.0031 % | 5583.5x | 0.377 % | 46.8x |
| C | 0.4956 % | 94.1x | 0.003 % | 17903.2x |
| D | 0.4874 % | 345.3x | 0.191 % | 881.3x |
| E | 0.0970 % | 346.0x | 5.784 % | 6.8x |

These are large factors in every case, so neither channel can be the sole carrier of the measured enhancement on its own; they bound what the molecular picture has to deliver.

### 4.2 A versus B - the prepared atropisomer contrast

A and B are the same constitution, C18F12I2, and differ only in the axial arrangement of the two ortho iodines. The relaxed free-catalyst geometries reproduce that difference exactly:

| catalyst | I...I / A | C-I axis angle / deg | axes | bidentate chelate possible |
|---|---|---|---|---|
| A (A_t1) | 5.513 | 50.46 | convergent | yes |
| A (A_t2) | 5.670 | 47.90 | convergent | yes |
| B (B_t1) | 8.235 | 180.00 | antiparallel | no |
| B (B_t2) | 8.221 | 177.16 | antiparallel | no |

A can place both sigma holes on one carbonyl oxygen; B cannot make a chelate at all (all four attempted B chelate constructions were geometrically impossible because the iodines are farther apart than twice the target I...O distance). The electronic and free-energy consequences:

| complex | I...O / A | strict contacts | dG_assoc gas-1-atm / kJ/mol | dG_assoc 1 M / kJ/mol | dH_assoc gas-1-atm / kJ/mol | iminium C dq / e |
|---|---|---|---|---|---|---|
| A_t1_QT_mono | 2.9023 | 1 | 0.582 | -3.856 | -34.789 | -0.004332 |
| A_t2_QT_chelate | 3.5845 | 0 | 11.315 | 6.878 | -20.171 | -0.002664 |
| B_t1_QT_mono | 4.6457 | 0 | 7.542 | 3.104 | -22.265 | -0.001822 |
| B_t2_QT_mono | 4.6843 | 0 | 7.855 | 3.418 | -22.836 | -0.001553 |
| A_t2_T_chelate | 3.4754 | 0 | -6.129 | -10.566 | -41.632 | n/a |
| A_t2_T_mono | 2.8835 | 1 | -1.678 | -6.116 | -28.554 | n/a |
| B_t1_T_mono | 2.8928 | 1 | -0.080 | -4.518 | -26.105 | n/a |
| B_t2_T_mono | 2.9015 | 1 | 0.071 | -4.367 | -30.234 | n/a |

- **QT+ channel**: A K_eff = 14.307 mol^-1 L, dG_eff = -4.273 kJ/mol; B K_eff = 0.129 mol^-1 L, dG_eff = 3.288 kJ/mol. A/B ratio of K_eff = 110.8. B retains **no** halogen bond in either QT+ complex.
- **Chloroformate channel**: A K_eff = 662.486, B K_eff = 15.754 mol^-1 L (A/B = 42.1); the residual-T activation index is 4.829e-07 for A against 2.412e-08 e/mol/L for B (factor 20.0).
- **Observed**: A 2.663x, B 1.172x over the uncatalysed reaction; A minus B yield differences +9, +25, +37, +43, +40, +34, +27 percentage points at 1, 3, 4, 5, 6, 8 and 12 h.

**Answer 1.** The A/B contrast is a conformational-atropisomer effect: the same-side iodines of A give convergent C-I axes and make a bidentate arrangement reachable, which B's antiparallel axes forbid. The size of the effect differs by channel and the two channels have to be weighed against their own electrophile pools. In the QT+ channel the association constant is 111 times larger for A, but B starts from a very small number and retains no halogen bond at all. In the chloroformate channel the association constant is 42 times larger for A, yet the residual chloroformate pool is only 0.0025 mol/L against 0.05 mol/L of QT+, so the amount of chloroformate A actually holds converts that into a much smaller activation-index advantage: 63 times larger in the QT+ channel against 7.2 times in the chloroformate channel with the free populations, and 65 against 1.3 with the bound ensemble. In the competitive pre-equilibrium A holds 1.228e-04 mol/L of chloroformate against B's 9.415e-06 mol/L, and holds 5.304e-05 mol/L of QT+ against B's 1.543e-06 mol/L, while B leaves 95.6 % of the catalyst unbound. One qualification is explicit: in the relaxed chloroformate complexes the bidentate constructions retain NO strict halogen bond (all eight relaxed T chelates have n_halogen_bonds_strict = 0, the second C-I...O angle is 27.8-116.9 degrees and the shortest I...O distance 3.34-4.10 A), so the A advantage in this channel is a difference in binding free energy and in the accessibility of the bidentate arrangement, not a retained two-centre halogen bond.

### 4.3 C versus D - spacer rigidity

| catalyst | conformer | I...I / A | C-I axis angle / deg | axes | chelate possible |
|---|---|---|---|---|---|
| C (C_o1) | | 8.220 | 180.00 | antiparallel | no |
| C (C_o2) | | 8.221 | 177.76 | antiparallel | no |
| C (C_s1) | | 5.493 | 49.88 | convergent | yes |
| C (C_s2) | | 5.502 | 49.74 | convergent | yes |
| D (D_o1) | | 7.087 | 180.00 | antiparallel | no |
| D (D_o2) | | 6.903 | 153.12 | antiparallel | no |
| D (D_s1) | | 4.267 | 41.12 | convergent | yes |
| D (D_s2) | | 4.761 | 79.36 | convergent | yes |

| quantity | C | D |
|---|---|---|
| K_eff(QT+) / mol^-1 L (double average) | 2315.1 | 3146.5 |
| K_eff(QT+) ensemble-mean variant | 1754.6 | 640.1 |
| K_eff(QT+) retained-halogen-bond variant | 2241.6 | 3104.1 |
| best QT+ complex | C_s2_QT_chelate | D_s1_QT_chelate |
| dG_assoc of the best QT+ complex, 1 M / kJ/mol | -14.120 | -17.845 |
| E_int of the best QT+ complex / kJ/mol | -44.885 | -52.004 |
| strict halogen bonds retained in the best QT+ complex | 2 | 1 |
| K_eff(T) / mol^-1 L | 12.03 | 1230.6 |
| free-catalyst Gibbs spread / kJ/mol | 1.236 | 4.236 |
| same-side axial population | 0.592 | 0.309 |
| observed enhancement over uncatalysed | 1.461x | 2.678x |

C minus D yield differences +3, -14, -12, -9, -12, -21, -17 percentage points at 1, 3, 4, 5, 6, 8 and 12 h; the two apparent-rate windows are separated only in 1-3 h, where D is faster.

**Answer 2.** Three molecular differences account for the C/D contrast, and they can be separated. (i) Linker rigidity: D's ethynyl spacer keeps the C-I axes convergent (41.12 deg, I...I 4.267 A) so a chelate is always available, while C's para-phenylene can rotate into an antiparallel arrangement that carries 40.8 % of the population and forbids chelation. (ii) Association strength: with rigidity fixed, D's best chelate is 3.7 kJ/mol more stable than C's in the 1 mol/L convention and 7.1 kJ/mol more stable in the electronic interaction energy, and D's K_eff(QT+) is 3147 against 2315 mol^-1 L. (iii) Conformational softness: D's ensemble is 3.4 times softer than C's (4.236 against 1.236 kJ/mol) and its strongest microstate lies in a conformer of population 0.0325, so the ensemble-mean variant cuts D's K_eff to 640 while C only falls to 1755 - the D > C ordering is robust, its size is not. C nevertheless owns the better single chelate geometry of the two: C_s2_QT_chelate is the only QT+ complex in the whole series that retains two strict halogen bonds (3.1397 and 3.1094 A, C-I...O 161.88 and 161.19 deg), gives the largest carbonyl polarisation (acyl-carbon dq = -0.008987 e) and the largest QT+ gap narrowing (2.3236 -> 2.0487 eV), whereas D's second contact in D_s1_QT_chelate is 4.2715 A and therefore outside the halogen-bond range. Which of these differences can actually act is settled by the competitive pre-equilibrium: C and D are both already saturated with QT+ (99.1 % and 97.5 % of the catalyst inventory; 2.478e-4 against 2.437e-4 mol/L bound, a ratio of 1.017), so the QT+ channel cannot separate them and the difference has to be carried by the chloroformate channel, where D holds 4.77e-6 mol/L against C's 6.44e-8 mol/L (a factor of 74) from a pool twenty times smaller than QT+. The D advantage that actually produces the activity difference is in the chloroformate channel (K_eff(T) 1231 against 12.03 mol^-1 L, a factor of 102; the bound-state weighted chloroformate activation index 75 times larger).

### 4.4 C versus E - and where the initial-activation explanation stops

| catalyst | conformer | I...I / A | C-I axis angle / deg |
|---|---|---|---|
| C (C_o1) | | 8.220 | 180.00 |
| C (C_o2) | | 8.221 | 177.76 |
| C (C_s1) | | 5.493 | 49.88 |
| C (C_s2) | | 5.502 | 49.74 |
| E (E_t105) | | 4.622 | 104.96 |
| E (E_t45) | | 4.354 | 99.47 |

| complex | shortest I...O / A | C-I...O / deg | strict contacts | dG_assoc 1 M / kJ/mol |
|---|---|---|---|---|
| C_s2_QT_chelate | 3.1094 | 161.88, 161.19 | 2 | -14.120 |
| E_t105_QT_chelate | 4.4921 | 29.45, 114.16 | 0 | 2.604 |
| E_t45_QT_chelate | 4.3121 | 29.42, 114.42 | 0 | 2.768 |
| E_t105_QT_mono | 2.8821 | 179.14 | 1 | -5.457 |
| E_t45_T_mono | 2.9000 | 170.81 | 1 | -10.096 |
| C_s2_T_mono | 2.9484 | 173.13 | 1 | -5.059 |

- Ensemble QT+ association free energy (1 M): C -13.232 kJ/mol, E 2.678 kJ/mol; mono mode C -6.900, E -4.536 kJ/mol.
- Catalyst-bound QT+ (competitive pre-equilibrium): C 2.478e-04 mol/L against E 4.850e-05 mol/L (ratio 5.11); C's value is 99.1 % of the whole catalyst inventory of 2.50e-04 mol/L, i.e. C cannot bind more QT+ however much is present. Catalyst-bound residual T: E 1.446e-04 mol/L against C 6.440e-08 mol/L (ratio 2245), but the total bound-state weighted activation index of C is still 5.97 times that of E.
- Observed C minus E yield differences +3, +1, +1, +5, +5, -2, +4 percentage points at 1, 3, 4, 5, 6, 8 and 12 h. E leads only at 8 h, by 2 points, which lies inside the +/- 1.0 percentage point interval that the integer rounding of the two yields allows; every one of the six C-versus-E rate windows has overlapping rounding intervals.

**Answer 3.** The quantitative molecular comparison explains the C > E ordering that holds at 1, 3, 4, 5, 6 and 12 h, and it explains it structurally: C's convergent, long-reach sigma holes can bind the carbonyl oxygen twice (I...O 3.140 and 3.109 A, C-I...O 161.9 and 161.2 deg) whereas E's short-reach, near-right-angle arrangement (axes at 99.47 and 104.96 degrees) leaves its chelate geometries with 4.31-4.49 A contacts at only 114.2-114.4 degrees, so E keeps one monodentate contact at best. Quantitatively, in the competitive pre-equilibrium C holds 2.478e-04 mol/L of QT+ against E's 4.850e-05 mol/L, a factor 5.11, and C's share is 99.1 % of the whole catalyst inventory, so C is saturated and E is not; E's compensation in the other channel (bound T 1.446e-04 against C's 6.440e-08 mol/L, a factor 2245) still leaves the total bound-state weighted activation index of C 5.97 times that of E. The explanation stops at the 8 h crossing for a specific, quantitative reason: the computed quantities are equilibrium, concentration-weighted and time-independent, so they contain no term for the evolving electrophile pool, for catalyst speciation or for the non-monotonic behaviour of both series. Numerically, E would need 23.34 mol/L of QT+ to match C through the QT+ channel (the actual concentration is 0.050 mol/L, so the requirement is 467 times the real concentration), and although 4.70e-07 mol/L of free T would suffice through the T channel, the residual chloroformate pool is only 0.0025 mol/L. Reproducing the inversion from the observed yields would require C's apparent rate constant to rise by a factor 2.43 and E's to fall by a factor 0.36 between the 6-8 h and 8-12 h windows. The cause of the crossing therefore remains unresolved, and the resolution is not a conformational artefact of E: the two relaxed twist minima differ by 0.270 kJ/mol and exchanging their Boltzmann weights changes K_eff(QT+) from 17.046 to 14.653 mol^-1 L, a factor 0.860.

### 4.5 Catalyst versus uncatalysed reaction

The uncatalysed reaction runs on the free acylisoquinolinium cation: HOMO-LUMO gap 2.3236 eV, dipole 4.80 D, C=O 1.1909 A. The free chloroformate has a gap of 4.8269 eV and a C=O of 1.1861 A.

| catalyst | apparent k (1-12 h) / h^-1 | enhancement | catalyst-bound QT+ / mol/L | % of catalyst on QT+ | catalyst-bound T / mol/L | % of catalyst on T | iminium dq (bound) / e | acyl dq (bound) / e |
|---|---|---|---|---|---|---|---|---|
| A | 0.165189 | 2.663x | 5.304e-05 | 21.2 % | 1.228e-04 | 49.1 % | -0.003157 | 0.000253 |
| B | 0.072705 | 1.172x | 1.543e-06 | 0.6 % | 9.415e-06 | 3.8 % | -0.001671 | -0.002479 |
| C | 0.090621 | 1.461x | 2.478e-04 | 99.1 % | 6.440e-08 | 0.0 % | -0.004290 | -0.001859 |
| D | 0.166077 | 2.678x | 2.437e-04 | 97.5 % | 4.765e-06 | 1.9 % | -0.004207 | 0.001894 |
| E | 0.082778 | 1.335x | 4.850e-05 | 19.4 % | 1.446e-04 | 57.8 % | -0.003382 | -0.000098 |
| none (uncatalysed) | 0.062020 | 1.000x | 0 | 0 % | 0 | 0 % | - | - |

**Answer 4.** The catalysts raise the rate by binding the electrophile through the iodine sigma hole, and the computed consequences of that binding are the molecular signature of the promotion: the carbonyl C=O lengthens by 0.0005-0.0062 A in every microstate that retains a halogen bond, the attacked carbon becomes more positive (the charge change is negative wherever binding occurs: QT+ iminium carbon -0.00166 to -0.00303 e population-weighted and -0.00167 to -0.00429 e bound-state weighted, T acyl carbon -0.00047 to -0.00246 e free-weighted) and the QT+ HOMO-LUMO gap narrows from 2.3236 eV to 2.0487 eV in the strongest chelate. How much is promoted is then governed by the inventory: at 0.5 mol% the two electrophiles compete for 2.5e-4 mol/L of catalyst, and the catalysts divide accordingly - C and D put 99.1 % and 97.5 % of the catalyst on QT+ (2.478e-4 and 2.437e-4 mol/L), A and E put 49.1 % and 57.8 % on the chloroformate (1.228e-4 and 1.446e-4 mol/L) and only 21.2 % and 19.4 % on QT+, and B leaves 95.6 % of the catalyst unbound. That is why A reaches D's enhancement with a QT+ association constant 220 times smaller than D's: they hold different electrophiles.

The comparison also fixes the LIMIT of that explanation, and the limit is stated rather than glossed over. The catalyst-bound chloroformate does not order the catalysts the way the rate does:

| test | result |
|---|---|
| catalyst pairs holding more bound chloroformate but running SLOWER | 6 of 10 |
| catalyst pairs holding more bound chloroformate and running faster | 4 of 10 |
| the six discordant pairs | A_vs_D, A_vs_E, B_vs_C, B_vs_D, C_vs_E, D_vs_E |

And no single computed quantity reproduces the measured ordering either. Over the five catalysts, with the competition-aware bound concentrations:

| molecular quantity | Pearson r with the observed enhancement | concordant catalyst pairs |
|---|---|---|
| total activation index, bound-state weighted | 0.3087 | 8 of 10 |
| total activation index, free-population weighted | 0.5328 | 9 of 10 |
| QT+ activation index, free-population weighted | 0.3900 | 9 of 10 |
| catalyst-bound QT+ concentration | 0.3294 | 8 of 10 |
| catalyst-bound chloroformate concentration | 0.0924 | 4 of 10 |
| K_eff(T) | 0.5875 | 7 of 10 |
| K_eff(QT+) | 0.3626 | 8 of 10 |

The stage-G correlations that favoured the chloroformate channel (r = 0.807 for the residual-T index against 0.342 for the QT+ index) were computed from the inflated stage-G concentrations and are therefore not carried forward. What the molecular comparison does deliver is the per-channel requirement: to reproduce the measured enhancement, a bound QT+ complex would have to be 94 (C), 346 (E), 345 (D) or 1569 (A) times faster than the uncatalysed pathway, and a bound chloroformate complex 6.8 (E), 35 (A), 47 (B), 881 (D) or 17903 (C) times faster. These coefficients are a bounded diagnostic over five catalysts, not a fitted model and not a rate law.

## 5. Cross-checks and validity

- **Electronic vs free-energy consistency**: over all 44 built complexes, Pearson r(E_int, dH_assoc) = 0.9985 and r(E_int, dG_assoc) = 0.8332. The free-energy ordering is therefore not an artefact of the RRHO/entropy treatment.
- **Atom correspondence**: 44 of 44 built complexes reproduce the element sequence of the construction manifest exactly; the catalyst block occupies atoms [0, n_cat) and the electrophile block [n_cat, N), so the Mulliken charge changes are like-for-like index comparisons.
- **Matched components**: every complex is matched to the relaxed free-catalyst conformer it was built from and to the relaxed free electrophile; ensemble averages are reported separately and, for A and B, only over the twist classes of that same atropisomer.
- **Standard state**: raw gas reference c = 0.0630940 mol/L; conversion +4.437417 kJ/mol per species and -4.437417 kJ/mol per association; both conventions are kept side by side.
- **Imaginary modes**: 28 of 119 species have at least one inverted mode, worst 22.39 cm-1 (grid_C_S_tl90_tr90); the primary run inverts every mode with |nu| < 25 cm-1. The no-inversion sensitivity run shifts an individual Gibbs energy by up to 12.194 kJ/mol (A_t1_QT_chelate) - the same order as the C/D differences discussed above.
- **Mode counts**: all species have the expected 3N-6 modes except D_o2_T_mono (98 against 99); that complex is excluded from every quoted comparison.
- **Frequency scaling**: the GoodVibes Truhlar scaling database has no GFN2-xTB entry, so the unscaled GFN2-xTB Hessian is used (documented limitation).
- **A rejected criterion**: for one carbonyl oxygen to bind both sigma holes, the two extended C-I axes must meet 2.5-3.5 A beyond both iodines. No free-catalyst conformer of any catalyst satisfies this (the intersection lies 6.07-6.94 A from both iodines for the same-side A, C and D conformers; 2.39-2.48 A but with 3.36-4.75 A axis separation for D_s2 and E; and it does not exist beyond both iodines for B, the antiparallel C/D conformers or either E conformer). `bifurcated_geometry_compatible` is False for all 14 free-catalyst conformers, so this criterion is reported as a limitation and the chelation evidence rests on the relaxed complexes instead.
- **Robustness of the ordering**: the QT+ ordering D > C > E > A > B is preserved by the double-average variant (3147, 2315, 17.0, 14.3, 0.129 mol^-1 L) and by the retained-halogen-bond variant (3104, 2242, 16.2, 4.41, 0.0), but under the ensemble-mean variant D drops to 640 because its strongest microstate lies in a low-population conformer; the separation C >> {A, B, E} is robust under all three.
- **Apparent rate constants**: k = -ln[(1-f2)/(1-f1)]/(t2-t1) with the yield taken as the fraction converted and bounds from the +/- 0.5 percentage point integer rounding. This is an analysis of the supplied observations, not a mechanistic kinetic model; for A the 8-12 h window has no defined k because the yield falls from 88 % to 87 %.
- **Inventory consistency of the stage-J analysis**: [cat.QT+] + [cat.T] <= c_cat = 2.5e-4 mol/L for every catalyst and every channel, with the largest single value 2.478e-4 mol/L (C bound as QT+); the stage-J K_eff values were recomputed from the retained per-microstate data and reproduce the retained stage-F/stage-G constants exactly (difference 0.0 for all ten catalyst/channel combinations).
- **The chloroformate channel is tested, not assumed**: of the 10 unordered catalyst pairs, 6 hold more catalyst-bound chloroformate and are slower, so the amount of bound chloroformate cannot by itself be the carrier of the activity; no single computed quantity orders all five catalysts the way the measured enhancement does (concordance 8 of 10, 9 of 10 and 7 of 10 for the three best metrics).
- **The bidentate chloroformate constructions are not retained halogen bonds**: all eight relaxed T chelates have n_halogen_bonds_strict = 0 (second C-I...O angle 27.8-116.9 degrees, shortest I...O 3.34-4.10 A), so the chloroformate binding free energies are not evidence for a retained bidentate halogen bond. The bound-state charge analysis shows that the chloroformate activity of A and D is in fact carried by their MONODENTATE microstates (A_t2_T_mono, D_s1_T_mono), whose acyl-carbon charge changes are -0.002726 and -0.002289 e, whereas the dominant bidentate microstates of the same catalysts polarise the acyl carbon in the opposite direction.
- **The quoted numbers are audited against the retained evidence**: an offline program (`code/audit_report_numbers.py`, retained as `research/claim_audit.json`) re-derives 26 comparison numbers that the four answer paragraphs depend on (the A/B per-channel K_eff and activation-index ratios, the C/D chloroformate ratios, the C/E total bound-state index ratio, the five observed enhancements, the free-catalyst population fractions, the strict halogen-bond distances and the A/B iodine separations) from `research/preequilibrium.json`, `research/activation.json` and `report/results.json`, and all 26 occur verbatim in this text. Independently, every numeric token of this report was matched against the pool of 6400 retained values, their percentage renderings and their pairwise ratios: 0 tokens are unaccounted for, so no number quoted here is unattributable to the retained evidence.

## 6. Unresolved findings

1. **The cause of the C/E 8 h crossing is unresolved.** The initial-activation quantities are equilibrium, concentration-weighted and time-independent and cannot produce a change in the time ordering; the crossing is also inside the resolution of the supplied integer yields. A time-dependent kinetic model is outside the scope of this task.
2. **No CREST conformer ensemble exists** for any catalyst (four `generate_conformer_ensemble` Actions failed with 'CREST exited with code 1'), so the conformational sampling rests entirely on the Agent-authored grid and relaxed twist scans.
3. **E has no retained torsional grid point** (twelve native xTB jobs exited with status 128), so E's conformational population comes from two relaxed twist minima 0.270 kJ/mol apart and its axial population is reported as unknown.
4. **Individual association free energies carry an imaginary-mode uncertainty of up to 12.194 kJ/mol**, comparable with the C/D differences; the C/D ordering survives the ensemble variants, but its size does not.
5. **B is essentially inert** in the computed model: it retains no halogen bond in either QT+ complex, which is consistent with its 1.172x enhancement but leaves no room for a finer quantitative statement about a catalyst that does essentially nothing.
6. **No single computed quantity reproduces the measured ordering of all five catalysts.** The best of them - the total activation index with the free-population weighting - is concordant for 9 of the 10 catalyst pairs, and the bound-state weighted index for 8 of 10; the remaining discordant pairs are A_vs_C for the free-population weighted index and A_vs_C together with C_vs_D for the bound-state weighted index. The chloroformate channel specifically fails in 6 of the 10 pairs. This is the boundary of what the present molecular evidence explains, and it is reported as such rather than resolved by restating the mechanism.
7. **The bidentate chloroformate constructions do not retain halogen bonds.** All eight relaxed T chelates have n_halogen_bonds_strict = 0, so the chloroformate channel of A, D and E rests on monodentate contacts in the relaxed geometry even though the bidentate constructions are the more stable microstates in free energy. The molecular explanation of the chloroformate channel is therefore a statement about binding free energy and about the accessibility of a bidentate arrangement, not about a retained two-centre halogen bond.

## 7. Retained evidence and paths

All paths are relative to the submission root. SHA-256 checksums are computed from the retained files themselves by `code/artifact_inventory.py` and are listed in the `artifacts` block of `report/results.json` and in `research/artifact_inventory.csv`.

| path | role |
|---|---|
| `research/thermo_results.json` | stage C thermochemistry of all 119 species (GoodVibes RRHO + Grimme QS over GFN2-xTB/ALPB(THF)) |
| `research/thermo_table.csv` | stage C per-species thermochemistry table |
| `research/descriptors.json` | stage B electronic and geometric descriptors of 67 relaxed structures |
| `research/descriptors.csv` | stage B descriptor table |
| `research/association.json` | stage D association free energies, matched components, ensemble constants and validity block |
| `research/association_table.csv` | stage D association table |
| `research/complex_manifest.json` | construction manifest of the 56 attempted catalyst-electrophile complexes (44 built) |
| `research/activation.json` | stage E activation descriptors for all 44 complexes and the pairwise comparisons |
| `research/activation.csv` | stage E activation table |
| `research/series_comparison.json` | stage F catalyst-level constants, contact classification, sigma-hole descriptors and the time-course analysis |
| `research/series_table.csv` | stage F per-catalyst series table |
| `research/final_validation.json` | stage F2 electronic interaction energies, sigma-hole convergence test and the enhancement block |
| `research/final_table.csv` | stage F2 validation table |
| `research/extension.json` | stage G corrected stoichiometry, robustness variants and the quantified C/E crossover |
| `research/extension_table.csv` | stage G per-catalyst extension table |
| `research/preequilibrium.json` | stage J competition-aware pre-equilibrium of each catalyst with the two electrophiles, the per-channel ceilings, the required per-complex accelerations and the channel test |
| `research/preequilibrium_table.csv` | stage J flat per-catalyst pre-equilibrium table |
| `research/label_to_job.json` | map from every thermally treated species label to its native xTB job id |
| `research/staging/xtb_bundle.tar` | retained native xTB outputs (stdout, Mulliken charges, Wiberg bond orders, vibspectra and optimised geometries) for all 119 native jobs |
| `research/staging/xtb_bundle_index.json` | species label to retained bundle directory map |
| `research/staging/xtb_logs.tar` | retained xTB log archive |
| `research/staging/xtb_log_index.json` | native job to log archive map |
| `research/staging/complex_label_to_job.json` | complex label to native job map |
| `research/staging/free_job_sources.json` | free-catalyst label to native job map |
| `research/artifact_inventory.json` | stage H checksum and path inventory of the retained evidence |
| `research/artifact_inventory.csv` | stage H inventory table |
| `research/quantity_id_audit.json` | offline audit of the quantity-id graph of this report builder (created / referenced / dangling / orphaned identifiers) |
| `research/claim_audit.json` | offline audit of the numbers quoted in this report against the retained evidence: 26 named comparison quantities re-derived from the stage outputs, plus a sweep of every numeric token of report/report.md against the pool of retained values and their ratios |
| `research/claim_audit.csv` | the unmatched-token list of the claim audit (empty when every quoted number is traceable to the retained evidence) |
| `code/model_manifest.json` | built molecular models with atom indices, element sequences and axial descriptors |
| `code/build_free_models.py` | Agent-authored program that produced the retained evidence |
| `code/build_E_models.py` | Agent-authored program that produced the retained evidence |
| `code/build_ion.py` | Agent-authored program that produced the retained evidence |
| `code/build_conformer_grid.py` | Agent-authored program that produced the retained evidence |
| `code/build_complexes.py` | Agent-authored program that produced the retained evidence |
| `code/extract_descriptors.py` | Agent-authored program that produced the retained evidence |
| `code/thermo_goodvibes.py` | Agent-authored program that produced the retained evidence |
| `code/association_analysis.py` | Agent-authored program that produced the retained evidence |
| `code/activation_analysis.py` | Agent-authored program that produced the retained evidence |
| `code/series_comparison.py` | Agent-authored program that produced the retained evidence |
| `code/final_validation.py` | Agent-authored program that produced the retained evidence |
| `code/extension_analysis.py` | Agent-authored program that produced the retained evidence |
| `code/preequilibrium_analysis.py` | Agent-authored program that produced the retained evidence |
| `code/lint_quantity_ids.py` | Agent-authored program that produced the retained evidence |
| `code/audit_report_numbers.py` | Agent-authored program that produced the retained evidence |
| `code/diag_depth.py` | Agent-authored program that produced the retained evidence |
| `code/artifact_inventory.py` | Agent-authored program that produced the retained evidence |
| `code/structures_opt/AB_S1.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/AB_S2.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/AB_O1.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/AB_O2.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/C_S1.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/C_S2.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/C_O1.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/C_O2.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/D_S1.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/D_S2.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/D_O1.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/D_O2.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/E_t45.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/E_t105.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/Q.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/T.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/K.xyz` | relaxed molecular model (native xTB output) |
| `code/structures_opt/QTplus.xyz` | relaxed molecular model (native xTB output) |
| `outputs/execution_jobs/job_7a694853fc2743cf8b0b0a02be1ce87e/outputs/complexes/A_t1_QT_mono.xyz` | constructed catalyst-electrophile complex geometry (native xTB input) |
| `outputs/execution_jobs/job_7a694853fc2743cf8b0b0a02be1ce87e/outputs/complexes/A_t2_T_mono.xyz` | constructed catalyst-electrophile complex geometry (native xTB input) |
| `outputs/execution_jobs/job_7a694853fc2743cf8b0b0a02be1ce87e/outputs/complexes/B_t1_T_mono.xyz` | constructed catalyst-electrophile complex geometry (native xTB input) |
| `outputs/execution_jobs/job_7a694853fc2743cf8b0b0a02be1ce87e/outputs/complexes/B_t1_QT_mono.xyz` | constructed catalyst-electrophile complex geometry (native xTB input) |
| `outputs/execution_jobs/job_7a694853fc2743cf8b0b0a02be1ce87e/outputs/complexes/C_s2_QT_chelate.xyz` | constructed catalyst-electrophile complex geometry (native xTB input) |
| `outputs/execution_jobs/job_7a694853fc2743cf8b0b0a02be1ce87e/outputs/complexes/C_s2_T_mono.xyz` | constructed catalyst-electrophile complex geometry (native xTB input) |
| `outputs/execution_jobs/job_7a694853fc2743cf8b0b0a02be1ce87e/outputs/complexes/D_s1_QT_chelate.xyz` | constructed catalyst-electrophile complex geometry (native xTB input) |
| `outputs/execution_jobs/job_7a694853fc2743cf8b0b0a02be1ce87e/outputs/complexes/D_s1_T_mono.xyz` | constructed catalyst-electrophile complex geometry (native xTB input) |
| `outputs/execution_jobs/job_7a694853fc2743cf8b0b0a02be1ce87e/outputs/complexes/E_t105_QT_mono.xyz` | constructed catalyst-electrophile complex geometry (native xTB input) |
| `outputs/execution_jobs/job_7a694853fc2743cf8b0b0a02be1ce87e/outputs/complexes/E_t45_T_mono.xyz` | constructed catalyst-electrophile complex geometry (native xTB input) |
| `code/build_report.py` | Agent-authored program that assembles report/results.json and report/report.md from the retained evidence; its checksum is taken from its own staged source |
| `data/system.json` | supplied molecular identities, amounts, mixing order and conditions (not produced by this study) |
| `data/observations.json` | supplied measured product yields at seven time points (not produced by this study) |

Native execution records for every job are under `outputs/execution_jobs/<job_id>/` (`status.json`, `request.json`, `stdout.log`, `stderr.log`, `collection.json`); the species-to-job map is `research/label_to_job.json` and the retained native outputs are `research/staging/xtb_bundle.tar` (extracted under `research/staging/xtb_bundle/bundle/<job_id>/`).

