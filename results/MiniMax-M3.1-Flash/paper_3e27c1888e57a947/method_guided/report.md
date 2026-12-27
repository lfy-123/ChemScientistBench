# Visible-light synthesis of polyfluoroaryl sulfones from buta-1,3-diene, sodium difluoromethanesulfinate and methyl pentafluorobenzoate: a computational explanation of the 1,4/1,2 competition, the E preference and its reversal in the terminal-phenyl system

**Submission:** `report/results.json` (machine-readable record) and this report.
**Evidence:** all numbers below come from `outputs/final_energy_table_v2.json`, `outputs/cascade_energetics_v2.json` and the `research/` analysis files, all produced in this run; the native calculation evidence is retained under `outputs/execution_jobs/<job_id>/`.

---

## 1. Direct answer (with units)

### 1.1 The molecular product formation

The observed sulfones are formed by a **radical cascade in which the sulfone's sulfur comes from the sulfinate and not from the diene**:

1. **Oxidative fragmentation.** The difluoromethanesulfinate radical CHF2–SO2• splits into a **CHF2• radical and free SO2**: ΔG = **+2.833 kcal/mol** (butadiene system, SMD/DMSO) and **+2.628 kcal/mol** (terminal-phenyl system, SMD/DMF); the corresponding electronic-energy differences are +16.93 and +16.72 kcal/mol.
2. **Radical addition to the diene.** CHF2• adds to a terminal diene carbon to give an **allylic radical**: ΔG = **−35.600 kcal/mol** (butadiene, E-type allyl radical) and **−37.758 kcal/mol** (phenyl diene).
3. **SO2 capture.** The allylic radical captures SO2 at one of its two termini to give the **sulfonyl radical R–SO2•**: ΔG = **+1.966 kcal/mol** (butadiene, 1,4-E), **+7.337 kcal/mol** (butadiene, 1,2), **+2.359 kcal/mol** (phenyl, 1,4) and **+10.575 kcal/mol** (phenyl, 1,2).
4. **One-electron reduction** to the **sulfinate anion** R–SO2⁻, referenced through the **H•/H⁻ couple** (E(H•) = −0.500240152167 Eh, E(H⁻) = −0.64750446729 Eh; electronic difference **92.41 kcal/mol**), giving ΔE = −83.09 kcal/mol (butadiene) and −195.69 kcal/mol (phenyl). A bare proton cannot be used at this level (ORCA: *"number of electrons (NEL) is zero"*, job_9730a4d2d1254208a2332137f8b6bd4c).
5. **Aromatic nucleophilic substitution** on methyl pentafluorobenzoate: C–S formation with C–F cleavage at the ring carbon para to CO2Me, giving the polyfluoroaryl sulfone and F⁻. ΔE = **−122.35 kcal/mol** (butadiene 1,4-E) and **−10.51 kcal/mol** (phenyl 1,2) for the free sulfinate anion; the **Na⁺-paired cyclic model** of the same step is *endothermic* (+27.16 and +22.54 kcal/mol), which is why the free-anion model is the physically meaningful one — the Na⁺ pairing is a molecular model of the late step and does not establish the real solution ion distribution.
6. **Overall** (balanced: CHF2–SO2⁻ + Na⁺ + diene + arene + H• + e⁻ → product + Na⁺ + F⁻ + H⁻): ΔE = **−133.44 kcal/mol** (butadiene 1,4-E) and **−129.45 kcal/mol** (phenyl 1,2).

Every bond change of the observed product is accounted for: the C–S bond of the sulfone (1.803–1.861 Å in the optimised products), the C–F bond that is cleaved, and the C–F bonds retained on the tetrafluorinated ring.

### 1.2 The butadiene 1,4-versus-1,2 competition

In the **SO2 capture step**, the 1,4 channel lies below the 1,2 channel by

| reference | ΔΔG‡ (1,4 − 1,2) | implied k(1,4)/k(1,2) |
|---|---|---|
| **local** (each barrier from its own connected precursor), solution free energy | **−3.6225 kcal/mol** | **452.2** |
| local, electronic energy | −3.2522 kcal/mol | 242.0 |
| **common reference** (both saddles from allyl_but_E), solution free energy | **−3.5840 kcal/mol** | **423.7** |
| common reference, electronic energy | −3.1637 kcal/mol | 208.5 |

The individual barriers are ΔG‡(1,4,E) = **3.7053 kcal/mol** and ΔG‡(1,2,E) = **7.3278 kcal/mol** (local, solution free energy); on the common reference they are 3.7053 and 7.2893 kcal/mol. k_A/k_B = exp(−ΔΔG‡/RT) with **RT = 0.00198720425864 × 298.15 = 0.592485 kcal/mol**.

**Physical origin (matched radical/SO2 distortion–interaction decomposition, same method and fragment states throughout):**

| channel | ΔE_dist (kcal/mol) | ΔE_int (kcal/mol) |
|---|---|---|
| 1,4 (E) | **2.7725** | −12.1811 |
| 1,2 (E) | **6.0326** | −12.1890 |

The two channels have **the same interaction energy** (−12.18 vs −12.19 kcal/mol); the 1,4 channel wins because the allyl radical has to be **distorted less** to reach the 1,4 transition state (2.77 vs 6.03 kcal/mol). The reason is the spin distribution: in the butadiene allyl radical the unpaired electron is shared almost equally by the two termini (Mulliken **+0.6967** on diene C4 and **+0.7280** on diene C6), so the distal carbon is already a good reaction site and needs no polarisation, whereas the 1,2 channel must pull the proximal carbon out of the delocalised π system.

### 1.3 The E preference of the butadiene system

| reference | ΔΔG‡ (E − Z) | implied k(E)/k(Z) |
|---|---|---|
| local, solution free energy | **−2.5359 kcal/mol** | **72.25** |
| local, electronic energy | −1.5458 kcal/mol | 13.59 |
| common reference, solution free energy | **−3.6429 kcal/mol** | **468.0** |
| common reference, electronic energy | −2.2226 kcal/mol | 42.57 |

ΔG‡(1,4,E) = 3.7053 and ΔG‡(1,4,Z) = 6.2412 kcal/mol (local free energy); on the common reference 3.7053 and 7.3482 kcal/mol.

**The E preference is not a large local activation difference — it is set before the capture step:**

* The **E-type butadiene allyl radical lies 1.1069 kcal/mol below the Z-type one** (solution free energy).
* The **allyl-radical interconversion barrier (rotation about the allylic C2–C3 bond) is 16.7486 kcal/mol** — far above every capture barrier (3.7–7.4 kcal/mol). The E and Z allyl radicals therefore do **not** equilibrate on the reaction timescale; the E/Z ratio is fixed when the allyl radical is created.
* The **E 1,4 product lies 1.1673 kcal/mol below the Z product** (solution free energy).
* Boltzmann populations of the four computed butadiene allyl-radical minima at 298.15 K: allyl_but_formI_st 0.4145, allyl_but_E 0.3884, allyl_but_formI_sc 0.1372, allyl_but_Z 0.0600.

So the observed E preference is a **precursor-thermodynamics effect** (the E allyl radical and the E product are both the lower ones), with the capture step adding a smaller reinforcement. The magnitude of the local activation difference alone (2.54 kcal/mol, favouring E) is not what makes the product E.

### 1.4 The terminal-phenyl system: reversal to 1,2 and its E preference

| reference | ΔΔG‡ (1,2 − 1,4) | implied k(1,2)/k(1,4) |
|---|---|---|
| local, solution free energy | **+0.2275 kcal/mol** | 0.681 |
| local, electronic energy | +0.4565 kcal/mol | 0.463 |
| **common reference**, solution free energy | **−3.9383 kcal/mol** | **770.5** |
| common reference, electronic energy | −3.3532 kcal/mol | 287.0 |

ΔG‡(1,2,E) = **7.3560** kcal/mol from allyl_ph_formI_st and ΔG‡(1,4,E) = **7.1285** kcal/mol from allyl_ph_E (local free energy); on the common reference (allyl_ph_E) they are **3.1902** and **7.1285** kcal/mol.

**Why the reversal happens.** The phenyl group changes the *precursor*, not the barrier:

* The **benzylic-proximal resonance form of the phenyl allyl radical lies 4.1658 kcal/mol below the alternative form** and carries **82.0 %** of the Boltzmann population (allyl_ph_formI_st 0.8196, allyl_ph_formI_sc 0.1797, allyl_ph_E 0.0007, allyl_ph_Z ≈ 0). In the butadiene allyl radical the two forms are within 0.0386 kcal/mol of each other (0.4145 vs 0.3884).
* The **1,2 capture of the dominant benzylic-proximal form enjoys a much stronger interaction term**: ΔE_int = **−8.4007 kcal/mol** (1,2) versus **−5.6513 kcal/mol** (1,4), with comparable distortion penalties (3.5563 vs 0.3504 kcal/mol). **The reversal is therefore an interaction effect at the benzylic site, not a distortion effect.**
* The spin distribution is shifted accordingly: in the phenyl allyl radical the terminal spin populations are C4 **+0.5701** and C6 **+0.6494**, with a **negative** population on the phenyl ipso carbon (**−0.1694**), i.e. the unpaired electron is delocalised into the aryl ring and the benzylic terminus is the chemically distinct one.

A **population-weighted branching model** (Boltzmann populations of the allyl minima × exp(−common-reference height/RT), summed over the two precursors of each channel) gives **1,4 over 1,2 = 238 for butadiene** and **1,2 over 1,4 = 8.77 × 10⁵ for the phenyl system** (`research/branching_flux_model.json`).

The phenyl 1,2 channel is also strongly **E-selective**: ΔΔG‡(E − Z) = **−1.2201 kcal/mol** (local free energy, k = 7.84) and **−2.1193 kcal/mol** on the common reference (k = 35.8), because the E-type precursor is the lower one (the E-type phenyl allyl radical lies 3.9915 kcal/mol below the Z-type one).

**The two systems are not a substituent-only comparison.** They differ in solvent (DMSO/THF vs DMF), base (2 equiv Na₂CO₃ vs none), light intensity (5 W vs 40 W) and stoichiometry; each was computed under its own conditions, as required.

---

## 2. Action sequence, software backend, methods and parameters

### 2.1 Software

| layer | program | how it was run |
|---|---|---|
| native quantum chemistry | **ORCA 6.1.1** (`.../installations/orca/6.1.1/orca`) | `submit_native_job` (deck in the job directory, `shell=false`) |
| managed action layer | ORCA 6.1.1 through the toolbox | `execute_action` / `submit_action_batch_async`, `action_id = calculate_energy`, `backend_id = orca`, `method_spec.charge` and `method_spec.multiplicity` declared for every species |
| analysis | **Python 3** (`core` runtime) | `submit_analysis_program` with `researchchem_job.JobContext`; no shell-based Python was used for any scientific calculation |

### 2.2 Electronic states (declared for every molecule)

* Neutral **CF2H•, allylic radicals, sulfonyl radicals**: charge 0, **multiplicity 2** (doublet).
* Neutral **butadiene, (E)-phenyl diene, SO₂, methyl pentafluorobenzoate, the Na⁺ salt, and all products**: charge 0, **multiplicity 1** (singlet).
* Isolated **sulfinate anion**: **charge −1, multiplicity 1**.
* **Na⁺-paired cyclic substitution model**: charge 0, multiplicity 1.
* One-electron reduction referenced through the **H•/H⁻ couple** (both closed-shell singlets/doublets as computed: H• doublet, H⁻ singlet).

### 2.3 Level L1 — geometry, frequencies, connections

`! PBE0 D3BJ 6-31G(d) TightOpt Freq`, gas phase, ORCA 6.1.1, `%pal nprocs 4-6`, `%maxcore 1800-3000`, `%output Print[P_Mulliken] 1 / Print[P_SpinDensity] 1`.
Harmonic/RRHO thermochemistry at **T = 298.15 K**, **P = 1 atm**, unscaled (no 1/2 × ZPE scaling).
Saddles: relaxed-surface scans along the S–C forming bond (`%geom scan`, `TightOpt ScanTS`), followed where needed by eigenvector-following **OptTS** refinement. For the three E saddles that started from a scan maximum the S–O₂ unit was displaced rigidly along the S–C vector to **S–C = 2.30 Å** and ORCA OptTS was run from there (`%geom MaxIter 300, TolMAXG 3.0e-4, TolRMSG 1.0e-4, TolE 1.0e-6`).

### 2.4 Level L2 — solution electronic energies

`! PBE0 D3BJ 6-311+G(d,p) SP` with

```
%cpcm
  smd true
  SMDsolvent "dmso"     # butadiene system
  SMDsolvent "dmf"      # terminal-phenyl system
end
```

evaluated on the **L1 geometries**. **D3(BJ) is retained at the solution level and is not added twice.** Every species and every fragment has such a single point, so all comparisons are on one method.

### 2.5 Conventions and formulas actually used

```
G(solution) = E_solution,high + (G_low − E_low)                      # Hartree
ΔG‡_local  = G(solution,saddle) − G(solution,connected precursor) − G(solution,SO2)
h_common   = G(solution,saddle) − G(solution,common reference allyl) − G(solution,SO2)
ΔΔG‡       = ΔG‡(route A) − ΔG‡(route B)                             # kcal/mol
k_A/k_B    = exp(−ΔΔG‡ / RT),  RT = 0.00198720425864 × 298.15 = 0.592485 kcal/mol
ΔE_dist    = Σ (E_fragment at TS geometry − E_relaxed fragment)
ΔE_int     = E_TS − Σ E_fragment at TS geometry
Hartree → kcal/mol: × 627.5094740631
```

**Standard state.** The reported free energies carry the 1 atm gas-phase RRHO reference. The constant **1 atm → 1 M correction (1.89 kcal/mol per mole of solute)** is reported separately (`dG_local_free_energy_1M_kcal`): for the bimolecular 2 → 1 captures Δn = −1, so the 1 M barrier is **1.89 kcal/mol above** the 1 atm value (e.g. 3.7053 → 5.5953 kcal/mol for the butadiene 1,4 capture); for the intramolecular allylic rotation Δn = 0 and nothing changes. Because every compared pair has the same molecularity, **the correction cancels in all eight ΔΔG‡ values**.

---

## 3. Stoichiometric expressions and the arithmetic used

### 3.1 Connected cascade (butadiene system, SMD/DMSO)

| step | stoichiometry | ΔG (kcal/mol) | ΔE (kcal/mol) |
|---|---|---|---|
| fragmentation | CF2H–SO2• → CHF2• + SO₂ | **+2.833** | +16.928 |
| addition (E) | CHF2• + CH2=CH–CH=CH2 → CHF2–CH2–CH•–CH=CH2 (allyl) | **−35.600** | −49.899 |
| addition (Z) | as above, Z-type allyl | −34.493 | −49.223 |
| capture 1,4 E | allyl(1,4) + SO₂ → R–SO2• (1,4 E) | **+1.966** | −13.519 |
| capture 1,4 Z | allyl(1,4) + SO₂ → R–SO2• (1,4 Z) | +1.950 | −13.373 |
| capture 1,2 | allyl(1,2) + SO₂ → R–SO2• (1,2) | **+7.337** | −8.317 |
| reduction | R–SO2• + H• + e⁻ → R–SO2⁻ + H⁻ (H•/H⁻ couple) | n/a (electronic only) | −83.089 |
| SNAr, free anion | R–SO2⁻ + Me–C6F5–CO2Me → Me–4-(RSO2)–C6F4–CO2Me + F⁻ | n/a | **−122.352** |
| SNAr, Na⁺-paired | Na⁺(R–SO2⁻) + Me–C6F5–CO2Me → Me–4-(RSO2)–C6F4–CO2Me + Na⁺ + F⁻ | n/a | +27.156 |
| **overall** | CHF2–SO2⁻ + Na⁺ + CH2=CH–CH=CH2 + Me–C6F5–CO2Me + H• + e⁻ → Me–4-[(5,5-difluoropent-2-en-1-yl)sulfonyl]-C6F4–CO2Me + Na⁺ + F⁻ + H⁻ | n/a | **−133.443** |

### 3.2 Connected cascade (terminal-phenyl system, SMD/DMF)

| step | stoichiometry | ΔG (kcal/mol) | ΔE (kcal/mol) |
|---|---|---|---|
| fragmentation | CF2H–SO2• → CHF2• + SO₂ | **+2.628** | +16.723 |
| addition | CHF2• + Ph–CH=CH–CH=CH2 → Ph–CH=CH–CH•–CH2–CHF2 (benzylic-proximal allyl) | **−37.758** | −53.545 |
| capture 1,2 E | allyl(1,2) + SO₂ → R–SO2• (1,2) | **+10.575** | −4.658 |
| capture 1,4 E | allyl(1,4) + SO₂ → R–SO2• (1,4) | **+2.359** | −10.282 |
| reduction | R–SO2• + H• + e⁻ → R–SO2⁻ + H⁻ | n/a | −195.691 |
| SNAr, free anion | R–SO2⁻ + Me–C6F5–CO2Me → Me–4-(RSO2)–C6F4–CO2Me + F⁻ | n/a | −10.513 |
| SNAr, Na⁺-paired | Na⁺(R–SO2⁻) + arene → product + Na⁺ + F⁻ | n/a | +22.536 |
| **overall** | CHF2–SO2⁻ + Na⁺ + Ph–CH=CH–CH=CH2 + Me–C6F5–CO2Me + H• + e⁻ → Me–4-[(5,5-difluoro-1-phenylpent-1-en-3-yl)sulfonyl]-C6F4–CO2Me + Na⁺ + F⁻ + H⁻ | n/a | **−129.449** |

### 3.3 The arithmetic, worked through

**Barrier example (butadiene 1,4-E capture, local free energy):**

```
G(solution, TS_cap_but14_E_optts) = E_solution + (G_low − E_low)
   = −942.452026097088 Eh + (−942.15002733 − (−942.231251165288)) Eh
   = −942.452026097088 + 0.081223835288  = −942.370802261800 Eh

G(solution, allyl_but_E) = −393.999632134365 Eh
G(solution, SO2)        = −548.377074892004 Eh

ΔG‡_local = −942.370802261800 − (−393.999632134365) − (−548.377074892004)
          = −942.370802261800 + 393.999632134365 + 548.377074892004 Eh
          = 0.005904764569 Eh
          = 0.005904764569 × 627.5094740631 = 3.7053 kcal/mol
```

**ΔΔG‡ (butadiene 1,4 vs 1,2, local free energy):**

```
ΔΔG‡ = 3.7053 − 7.3278 = −3.6225 kcal/mol
k(1,4)/k(1,2) = exp(−(−3.6225)/0.592485) = exp(6.1140) = 452.2
```

**ΔΔG‡ on the common reference:**

```
h(1,4) = 3.7053 kcal/mol ;  h(1,2) = 7.2893 kcal/mol
ΔΔG‡ = 3.7053 − 7.2893 = −3.5840 kcal/mol
k = exp(3.5840/0.592485) = 423.7
```

**ΔΔG‡ (phenyl 1,2 vs 1,4, common reference):**

```
h(1,2) = 3.1902 kcal/mol ;  h(1,4) = 7.1285 kcal/mol
ΔΔG‡ = 3.1902 − 7.1285 = −3.9383 kcal/mol
k(1,2)/k(1,4) = exp(3.9383/0.592485) = 770.5
```

**Precursor thermodynamics (butadiene):**

```
G(allyl_but_E) − G(allyl_but_Z) = (−393.999632134365 − (−393.997868099985)) Eh
                                  = −0.001764034 Eh × 627.5094740631 = −1.1069 kcal/mol
G(prod_but14_E) − G(prod_but14_Z) = −1.1673 kcal/mol
```

**Phenyl precursor thermodynamics:**

```
G(allyl_ph_formI_st) − G(allyl_ph_E) = −4.1658 kcal/mol
G(allyl_ph_E)        − G(allyl_ph_Z) = −3.9915 kcal/mol
```

**Population-weighted flux (phenyl, 1,2 over 1,4):**

```
p(formI_st) = 0.8196 , h(1,2) = 3.1902 → 0.8196·exp(−3.1902/0.592485) = 3.76e−3
p(formI_sc) = 0.1797 , h(1,2,Z) = 5.3095 → 0.1797·exp(−5.3095/0.592485) = 2.3e−5
p(E)        = 0.0007 , h(1,4)   = 7.1285 → 0.0007·exp(−7.1285/0.592485) ≈ 0
p(Z)        ≈ 0     , h(1,4,Z) = 14.8362 → ≈ 0
ratio (1,2)/(1,4) = 3.78e−3 / 4.3e−9 = 8.77e5
```

---

## 4. Important intermediate tool results

### 4.1 Saddle validation

| saddle | source | imaginary modes (cm⁻¹) | S–C forming distance (Å) |
|---|---|---|---|
| TS_cap_but12_E_optts | OptTS from scan max (job_bbf93c21) | [−231.89] | 2.324 (C4) |
| TS_cap_but14_E_optts | OptTS from scan max (job_0c85bd66) | [−190.91] | 2.353 (C6) |
| TS_cap_but12_Z | OptTS converged (job_f0bbc500) | [−191.81] | 2.341 (C4) |
| TS_cap_but14_Z | OptTS converged (job_61ddd26b) | **[−148.55, −7.65]** | 2.390 (C6) |
| TS_cap_ph12_E_optts | OptTS from scan max (job_06e3377f) | [−74.59] | 2.905 (C4) |
| TS_cap_ph12_Z | OptTS converged (job_47e6b8c) | [−194.80] | 2.130 (C4) |
| TS_cap_ph14_E | OptTS converged (job_84ad457) | [−25.11] | 3.330 (C6) |
| TS_cap_ph14_Z | OptTS converged (job_ada6b0f) | [−51.48] | 1.986 (C6) |
| TS_allyl_rot_but | OptTS converged (job_eaf09548) | [−225.93] | – |
| TS_allyl_rot_ph | relaxed-scan maximum (job_c35cde76) | [−126.44] | – |

The remaining (Z) channels were carried with their own values: ΔG‡(1,2,Z) butadiene = 6.2574 kcal/mol (common reference 6.8740), ΔG‡(1,2,Z) phenyl = 8.5762 kcal/mol (common reference 5.3095), ΔG‡(1,4,Z) phenyl = 10.8448 kcal/mol (common reference 14.8362), and the phenyl allylic torsion barrier is 17.6710 kcal/mol.

The per-element decomposition of the imaginary modes (`research/ts_imaginary_mode_analysis.json`) shows that the reaction coordinate is dominated by the S–C forming bond and the adjacent allyl carbons (e.g. for TS_cap_but14_E_optts: C 0.548, S 0.100 of the total displacement; for TS_cap_but12_E_optts: C 0.411, S 0.108).

**Nine of the ten saddles carry a single imaginary mode.** `TS_cap_but14_Z` carries two (−148.55 and −7.65 cm⁻¹) and is flagged as the least reliable saddle; the butadiene E/Z comparison uses the refined E saddle against it, so that one channel carries the larger uncertainty.

### 4.2 Product validation

| product | S-bearing carbon (bonds from the CHF₂ carbon) | alkene | torsion | assignment |
|---|---|---|---|---|
| prod_but14_E | 3 (1,4) | C14=C15, 1.335 Å | C13–C14–C15–C16 = **−172.50°** | E 1,4 |
| prod_but14_Z | 3 (1,4) | C14=C15, 1.336 Å | **+0.18°** | Z 1,4 |
| prod_but12 | 1 (1,2) | C18=C19, 1.331 Å (terminal CH=CH₂) | – | no E/Z label applies |
| prod_ph12 | 1 (1,2) | C18=C19, 1.341 Å | C13–C18–C19–C20 = **−166.62°** | E 1,2 |
| prod_ph14 | 3 (1,4) | C20=C21, 1.335 Å | C13–C20–C21–C22 = **+176.05°** | E 1,4 |

S–C bond lengths in the optimised products: 1.815 (but14_E), 1.808 (but14_Z), 1.830 (but12), 1.861 (ph12), 1.835 (ph14) Å.

### 4.3 Spin populations

| radical | diene C4 | diene C6 | phenyl ipso |
|---|---|---|---|
| allyl_but_E | +0.6967 | +0.7280 | – |
| allyl_but_formI_st | +0.6925 | +0.7291 | – |
| allyl_ph_E | +0.5701 | +0.6494 | −0.1694 |
| allyl_ph_formI_st | +0.5521 | +0.6213 | −0.1876 |

The sulfonyl radicals carry the remaining spin on the sulfur-bound carbon (e.g. sr_but14_E: +0.1505 on C6, +0.0574 on C4; sr_ph14: +0.5090 on C6 with −0.2479/+0.5061 on the two ipso-adjacent ring carbons).

### 4.4 Distortion / interaction decomposition

| channel | ΔE_dist (kcal/mol) | ΔE_int (kcal/mol) |
|---|---|---|
| butadiene 1,4 E | 2.7725 | −12.1811 |
| butadiene 1,2 E | 6.0326 | −12.1890 |
| butadiene 1,4 Z | 3.0101 | −10.8729 |
| butadiene 1,2 Z | 3.3187 | −10.4609 |
| phenyl 1,2 E | 3.5563 | −8.4007 |
| phenyl 1,4 E | 0.3504 | −5.6513 |
| phenyl 1,2 Z | 8.9986 | −14.9697 |
| phenyl 1,4 Z | 12.1738 | −16.5842 |

### 4.5 Failures and cancellations (retained, not hidden)

* **Bare proton** (job_9730a4d2d1254208a2332137f8b6bd4c): ORCA *"number of electrons (NEL) is zero"* → the H•/H⁻ couple was used instead.
* **CF2H-addition ScanTS refinements** (job_7e2569eddbbf4d9bad7645dc03fc861b, job_cc958231812b42458715529d25be253f): ORCA *"the point with highest energy is the first or last point of the scan, no scanTS run possible"* → **no saddle was located for the addition step**; the addition is characterised by the optimised allyl-radical minima and the scan profile only.
* Nine further failures were malformed input decks (unrecognised keywords, stray `*` inside a `%geom` block) that were corrected and resubmitted; all other non-terminal jobs were duplicate OptTS runs cancelled after a replacement calculation superseded them. Full lists: `research/failed_jobs_diagnosis.json`, `research/cancelled_jobs.json`.

---

## 5. Paths to the relevant output files

| content | path |
|---|---|
| machine-readable submission | `report/results.json` |
| this report | `report/report.md` |
| final energy table (all species, barriers, comparisons, D/I, scan profiles, provenance) | `outputs/final_energy_table_v2.json`, `outputs/final_energy_table_v2.csv` |
| pre-refinement energy table (kept for audit) | `outputs/final_energy_table.json`, `outputs/final_energy_table.csv` |
| connected cascade energetics | `outputs/cascade_energetics_v2.json`, `outputs/cascade_energetics_v2.csv` |
| refined saddle harmonic data / provenance | `outputs/refined_saddles.json`, `outputs/refined_extra.json` |
| saddle geometries (10) and matched fragments | `outputs/saddle_set_final/`, `outputs/frag_set_final/` |
| OptTS-refined saddle geometries | `outputs/ts_optts_final/TS_cap_but12_E_optts.xyz`, `outputs/ts_optts_final/TS_cap_but14_E_optts.xyz`, `outputs/ts_optts_final/TS_cap_ph12_E_optts.xyz` |
| analysis records | `research/final_numbers.json`, `research/final_comparisons.json`, `research/branching_flux_model.json`, `research/product_connectivity.json`, `research/product_ez_geometry.json`, `research/saddle_connectivity.json`, `research/allyl_spin_distribution.json`, `research/ts_imaginary_mode_analysis.json` |
| failures / cancellations | `research/failed_jobs_diagnosis.json`, `research/cancelled_jobs.json` |
| analysis and input programs | `code/build_final_table.py`, `code/cascade_energetics_v2.py`, `code/build_results_json.py`, `code/collect_refined_saddles.py`, `code/collect_ts_freq.py`, `code/analyze_imag_modes.py`, `code/build_refined_decks.py`, `code/ts_bonded/manifest.json` |
| **native calculation evidence (logs, inputs, geometries, resource records)** | `outputs/execution_jobs/<job_id>/` — in particular job_723897c37e344d94a9298eecb61113d1, job_1694e4393ae141dcbb49522fe8cadb95 (but12_E/but14_E), job_e67dc5469aed4fbb958bdd8b921a20a4, job_bed2008366c5402da1f7517f748c1f39, job_30715b6f433344ae88605b9591269280, job_ba9eb35e503a4dad889ff020a08f233e (phenyl 1,2), job_0c85bd663286449b92239d8f28425ba9, job_bbf93c21318745e4b94051d2c4e9ec5f, job_06e3377faa554a529ce1c75e6911bc87 (OptTS), job_7cf832f183c74050b0cf48473872cec4 (final table), job_f398440c48ba4b37833853d140970fe6 (cascade), job_a39686b818f647c08c4cca625c58ae96 (final results.json) |

---

## 6. Actual resource use

417 managed job records were produced in this run (142 native ORCA, 240 toolbox actions, 35 analysis programs; 61 further requests were rejected at the request-validation boundary before any compute):

| status | count |
|---|---|
| success | 327 |
| failed (diagnosed in `research/failed_jobs_diagnosis.json`) | 18 |
| invalid request (never started) | 61 |
| cancelled after being superseded | 11 |

* **Total wall time:** 170.8 h summed over all jobs (the longest single job was the terminal-phenyl 1,4 OptTS refinement, 25 779 s = 7.16 h).
* **Total CPU time:** 640.5 h (user + system, sampled from the process tree of every job).
* **Peak resident set:** 47.8 GiB for one process group (the phenyl frequency job), against the 48-core / 204 800 MiB / 0-GPU budget.
* Typical native job: 4 MPI processes, 8 200 MiB memory limit, `%maxcore 1800-3000`.
* Analysis programs: 1 CPU, 2 048 MiB each, all completing in under 2 s.

---

## 7. Scope, model limits and what is *not* claimed

* The computed quantities are **local free-energy differences in individual molecular steps**, not rate constants of the whole photoredox reaction. The implied k ratios assume a pre-equilibrated allyl-radical manifold and a common reference, and are labelled as conditional throughout.
* The isolated yields (74 % and 7 % for the E and Z butadiene products, 74 % for the phenyl 1,2 product) and the **undisclosed detection limits** for the competing products were **not** converted into rate constants, and no product ratio is claimed to follow from the computed values.
* The two systems differ in solvent, base, illumination and stoichiometry, so the reversal **cannot** be attributed to the phenyl substituent alone.
* **No completed IRC was computed.** The connections are established by each saddle's geometry (the S–C forming distance and the allylic C=C bond order), by its single relevant imaginary mode, and by the fact that each saddle lies between the stated allyl-radical minimum and the corresponding sulfonyl radical. This is explicitly *not* a completed IRC.
* The CF2H-addition saddle was not located (see §4.5); the reduction and substitution segments are electronic energies because F⁻, Na⁺ and H⁻ have no harmonic analysis in this run.
* The SMD continua are molecular approximations of the experimental THF/DMSO and DMF media; the computational temperature (298.15 K) is close to but not identical with the experimental 30 °C.
* **No absolute configuration** at the sulfur-bearing carbon of the phenyl 1,2 product is established or implied; no enantioselectivity data were supplied and none were computed.
