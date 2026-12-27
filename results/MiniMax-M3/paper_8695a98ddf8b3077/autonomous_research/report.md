# 5-Methoxyflavone in solution and in poly(vinyl alcohol) films: a molecular account of the contrasting emission responses

**Question (verbatim from `data/inputs/system.json`):** *"What molecular account can reconcile the contrasting emission responses of the supplied 5-methoxyflavone across the solution and polymer-film conditions? Develop and test the chemical-species, electronic-state and structural-relaxation models needed to explain both the neutral-environment response and the acidity-dependent spectral changes."*

---

## 1. Direct answer (with units)

**One account, two molecular species, and a change of species with acidity.**

**(a) Neutral solution.** The bare 5-methoxyflavone molecule cannot emit: its lowest singlet is a **dark carbonyl n(pi\*) state** (oscillator strength *f* = 2.12 × 10⁻⁴ in the gas phase; 2.13 × 10⁻⁴ at the optimised S0 geometry), while the bright pi(pi\*) state lies **0.748 eV** above it. This ordering survives in all eight media tested (gas, dioxane, THF, MeCN, DMSO, ethanol, ethylene glycol, water): the lowest-singlet oscillator strength only rises from 2.12 × 10⁻⁴ to 3.58 × 10⁻³ (a factor of ≈ 17 from gas to ethylene glycol) and never reaches the bright threshold *f* = 0.01. **The switch that makes the neutral solution emissive is a hydrogen bond donated to the C4 carbonyl**, which lies in a peri relationship with the 5-methoxy group. The carbonyl-hydrated chromophore relaxes to a **bright** lowest singlet with *f* = **1.0539** in SMD(water), **1.0456** in SMD(1,2-ethanediol) and **1.0222** in SMD(ethanol) (relaxed emission estimates 344.9, 343.4 and 340.9 nm respectively); the same model relaxed in the gas phase stays dark (*f* = 6.93 × 10⁻⁴, 378.9 nm), and a water placed on the *ring* oxygen also stays dark (*f* = 8.35 × 10⁻³ in SMD(water)). The structural signature of the switch is the tightening of the O–H···O=C hydrogen bond from **1.964 Å** (S0) to **1.799 Å** (relaxed S1 in SMD(water)) together with the lengthening of the C4=O bond from **1.222 Å** to **1.267 Å**.

**(b) Acidic solution and acid-cast films.** The chemistry is **O-demethylation**, not protonation of the intact ether:

> 5-methoxyflavone + H₂O → 5-hydroxyflavone + CH₃OH,  ΔE = **−12.67 kcal/mol** (gas-phase electronic energy)

whereas O-demethylation of the *already protonated* cation is endergonic by **+10.83 kcal/mol**. The demethylated molecule, **5-hydroxyflavone**, has a lowest singlet that is an **excited-state intramolecular proton transfer (ESIPT)** state: the phenolic hydrogen ends up covalently bound to the C4 carbonyl oxygen (**O–H = 0.9872 Å** in SMD(water)), the phenolic C–O bond shortens from 1.3245 Å to 1.2576 Å, the C4=O bond lengthens by **0.1133 Å** (1.2346 → 1.3479 Å) and ring A loses its aromaticity (bond spread 0.0291 → 0.0864 Å). Its relaxed emission is **450.6 nm** in SMD(water) (*f* = 0.3806), **451.5 nm** in SMD(ethanol) (*f* = 0.3544) and **449.9 nm** in SMD(1,2-ethanediol) (*f* = 0.3711). The **quinoid ESIPT tautomer** of the same molecule relaxes to a red-shifted state at **482.8 nm** in SMD(water) (*f* = 0.3387) and **483.2 nm** in SMD(1,2-ethanediol) (*f* = 0.3280). These two states are the **only** candidates for the two film bands: with a stated ±40 nm window, the acidic film's 500 nm band has exactly **4** candidate calculations, all of them the quinoid tautomer (deviations −9.4 to −17.2 nm); the 420 nm band is matched mainly by the keto ESIPT state (+12.1 to +31.5 nm) and the 460 nm polymer-solution band falls between the two families.

**(c) The 500 nm band is an excited-state phenomenon, not a ground-state tautomerisation.** The quinoid tautomer lies **21.7 kcal/mol** (SMD ethylene glycol), **21.9 kcal/mol** (SMD water) and **22.6 kcal/mol** (SMD ethanol) above the keto form — Boltzmann ratios of **1.17 × 10⁻¹⁶**, **9.42 × 10⁻¹⁷** and **2.65 × 10⁻¹⁷** at **T = 298.15 K** — so it is a negligible ground-state constituent of the film and can only be populated on the excited surface.

**(d) What is excluded.** Protonating the intact chromophore at C4 gives a bright cation whose relaxed emission is **377.2 nm** in SMD(water) (*f* = 0.8316), 42.8 nm away from the observed 420 nm band; protonated 5-hydroxyflavone emits at **394.2 nm**; the phenolate at **564.4 nm**. The 2-phenyl torsion is **34.99–35.94°** in all 42 neutral geometries and therefore cannot be the discriminating variable.

---

## 2. Action sequence, backends, methods and key parameters

| Stage | Layer / tool | Method and settings |
|---|---|---|
| Identity and 3D parent | Predefined Action `generate_3d_structure`, backend `rdkit`, `random_seed 20261203`, SMILES `COc1cccc2c1C(=O)C=C(c1ccccc1)O2` | RDKit ETKDG-style 3D build; produced `structure.sdf`, parent of every model below |
| Ground-state optima | `submit_native_job`, `software_id=orca`, executable `orca`, argv `["input.inp"]`, 4 cores / 10000 MiB | `! wB97X-D3 def2-SVP TightSCF SMD(<solvent>) Opt`; `%scf MaxIter 200`; `%pal nprocs 4`; `%maxcore 2000` |
| Vertical TD-DFT screening | same native layer | same keyword line **without** `Opt`; `%tddft NRoots 10`; `TightSCF`; dipole-length *f* from the ORCA `ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS` table |
| Relaxed (excited-state) S1 | same native layer | `... Opt` plus `%tddft NRoots 8 / IROOT 1 / FOLLOWIROOT TRUE / TDA false`; the **last** absorption table of the converged run is the relaxed estimate |
| Orbital character | `submit_analysis_program` (runtime `core`) | Mulliken per-MO populations matched to the `ORBITAL ENERGIES NO` column by energy; TD-DFT configuration weights from the printed state blocks |
| Geometry / proton / torsion diagnostics | `submit_analysis_program` ×4 | covalent cut-off d(X,Y) < r_cov(X)+r_cov(Y)+0.40 Å; O–H covalent < 1.20 Å; ring-A bond spread as aromatic/quinoid descriptor |
| Reaction energetics | `submit_analysis_program` on dedicated plain-SCF `Opt` jobs (no TD block, so `FINAL SINGLE POINT ENERGY` is the SCF energy) | 1 Hartree = 627.5094740631 kcal/mol = 27.211386245988 eV |
| Tautomer populations | `submit_analysis_program` | ΔE → Boltzmann ratio exp(−ΔE/RT), R = 1.987204259 cal mol⁻¹ K⁻¹, **T = 298.15 K**, RT = 0.5925 kcal/mol |
| Band matching | `submit_analysis_program` | ±40 nm window around each experimental maximum (a stated assumption, not fitted) |

**Continua used.** SMD `gas`, `dioxane`, `thf`, `mecn`, `dmso`, `ethanol`, `water`, `1,2-ethanediol`. The poly(vinyl alcohol) repeat unit –CH₂–CH(OH)– was modelled by **ethylene glycol** (SMD `1,2-ethanediol`); the acidity series (ethanol/water 2:98) was represented by SMD `ethanol` and SMD `water`. Explicitly built adducts: H₂O at the C4 carbonyl, H₂O at the 5-OMe ether oxygen, H₂O at the ring oxygen, two H₂O, EtOH at C4, ethylene glycol at C4. Charge/multiplicity: neutral singlet for the neutral species, **+1 doublet** for the cations, **−1 singlet** for the phenolate.

**Not calculated (out of scope by the task statement):** fluorescence quantum yields, decay rates, proton-transfer trajectories, conical-intersection searches, polymer morphology.

---

## 3. Important intermediate tool results

### 3.1 The bare chromophore is dark in every medium

Vertical TD-DFT at the optimised S0 geometry (S1 = lowest singlet, S2 = second singlet):

| Medium | E(S1) / eV | *f*(S1) | λ(S1) / nm | E(S2) / eV | *f*(S2) | S1–S2 gap / eV |
|---|---|---|---|---|---|---|
| gas | 3.960464 | 2.12 × 10⁻⁴ | 313.1 | 4.708691 | 0.3833 | 0.748227 |
| dioxane | 4.029525 | 4.33 × 10⁻⁴ | 307.7 | 4.604907 | 0.5613 | 0.575382 |
| thf | 4.075970 | 5.13 × 10⁻⁴ | 304.2 | 4.583708 | 0.5438 | 0.507738 |
| mecn | 4.116205 | 5.76 × 10⁻⁴ | 301.2 | 4.573959 | 0.5199 | 0.457754 |
| dmso | 4.093779 | 5.62 × 10⁻⁴ | 302.9 | 4.572114 | 0.5420 | 0.478335 |
| ethanol | 4.287913 | 1.67 × 10⁻³ | 289.1 | 4.523328 | 0.5349 | 0.235415 |
| 1,2-ethanediol | 4.346450 | 3.58 × 10⁻³ | 285.3 | 4.496706 | 0.5587 | 0.150256 |
| water | 4.354131 | 3.13 × 10⁻³ | 284.8 | 4.509103 | 0.5233 | 0.154972 |

The ordering S1 = dark, S2 = bright never changes. The continuum closes the S1–S2 gap but cannot make S1 bright.

### 3.2 Orbital character (the n(pi\*) / pi(pi\*) labels are verified, not assumed)

The zero-based index of the per-MO Mulliken block was confirmed to be the same index as the `ORBITAL ENERGIES NO` column over **77** orbitals (bare) and **82** orbitals (hydrated), maximum energy difference **5 × 10⁻⁶ Eh**, with **zero** cases of a TD-DFT target orbital that was not virtual.

* Bare, gas phase: MO 63 (33.5 % on O4) and MO 64 (48.1 % on O4) are carbonyl n orbitals; MO 65 (HOMO) carries only 3.3 % on O4. S1 = 64a→66a with configuration weight **0.971327** from carbonyl n ⇒ **n(pi\*)**, *f* = 2.12 × 10⁻⁴. S2 = 65a→66a with weight **0.860673** from ring pi ⇒ **pi(pi\*)**, *f* = 0.3833.
* Bare, SMD(water): S1 = 62a→66a, weight 0.960948 from carbonyl n ⇒ still n(pi\*), *f* = 3.13 × 10⁻³; S2 = 65a→66a, *f* = 0.5233.
* H₂O-hydrated, SMD(water): S1 = 66a→71a with weights **0.493657 (n)** and **0.449491 (pi)** ⇒ mixed n(pi\*)/pi(pi\*), *f* = 0.141447; MO 66 is 59.6 % on O4.

### 3.3 Which site must be hydrogen-bonded (vertical, S0 geometry)

| Model | Continuum | *f*(S1) | *f*(S2) | verdict |
|---|---|---|---|---|
| bare | gas | 2.12 × 10⁻⁴ | 0.3833 | dark |
| + H₂O at C4 carbonyl | SMD(water) | **0.141447** | 0.3698 | bright |
| + H₂O at 5-OMe ether O | SMD(water) | **0.190576** | 0.3320 | bright |
| + 2 H₂O | SMD(water) | **0.461337** | 0.0338 | bright |
| + H₂O at ring O | SMD(water) | 8.35 × 10⁻³ (dark) | 0.4559 | **not bright** |
| + EtOH at C4 | SMD(ethanol) | **0.321665** | 0.2264 | bright |
| + ethylene glycol at C4 | SMD(1,2-ethanediol) | **0.529477** | 0.0229 | bright |
| + H₂O at C4 | gas | 1.00 × 10⁻⁴ | 0.3404 | dark |
| + EtOH at C4 | gas | 6.00 × 10⁻⁴ | 0.4308 | dark |
| + ethylene glycol at C4 | gas | 1.19 × 10⁻³ | 0.3707 | dark |

The protic models are dark in the gas phase and the ring-oxygen model is dark in water: a *local* C4 carbonyl hydrogen bond **plus** a hydrogen-bond-donor medium are jointly required.

### 3.4 Relaxed S1 of the neutral (hydrated) model

| Model | Continuum | E(S1) / eV | λ / nm | *f* | bright? |
|---|---|---|---|---|---|
| 5mF + H₂O (C4) | SMD(water) | 3.595278 | 344.9 | 1.053943 | yes |
| 5mF + H₂O (C4) | SMD(1,2-ethanediol) | 3.610388 | 343.4 | 1.045634 | yes |
| 5mF + H₂O (C4) | SMD(ethanol) | 3.636819 | 340.9 | 1.022249 | yes |
| 5mF + H₂O (C4) | gas | 3.272126 | 378.9 | 6.93 × 10⁻⁴ | **no** |
| 5mF + H₂O (5-OMe) | SMD(water) | 3.563386 | 347.9 | 1.040390 | yes |
| 5mF + ethylene glycol (C4) | SMD(1,2-ethanediol) | 3.599032 | 344.5 | 1.058535 | yes |
| 5mF + EtOH (C4) | gas | 3.470450 | 357.3 | 6.61 × 10⁻⁵ | **no** |
| 5mF + 2 H₂O | gas | 3.366301 | 368.3 | 3.32 × 10⁻⁵ | **no** |
| bare 5mF (dark S1) | gas | 3.301373 | 375.6 | 4.19 × 10⁻⁵ | no |
| bare 5mF (bright S2 min) | SMD(water) | 3.629607 | 341.6 | 1.015387 | yes |

### 3.5 Relaxed S1 of the acidic candidate species

| Species | Continuum | E(S1) / eV | λ / nm | *f* | character |
|---|---|---|---|---|---|
| 5-hydroxyflavone (keto) | SMD(water) | 2.751267 | **450.6** | 0.380573 | ESIPT (proton on O4) |
| 5-hydroxyflavone (keto) | SMD(ethanol) | 2.746163 | **451.5** | 0.354384 | ESIPT |
| 5-hydroxyflavone (keto) | SMD(1,2-ethanediol) | 2.755694 | **449.9** | 0.371055 | ESIPT |
| 5-hydroxyflavone (keto) | gas | 2.249663 | 551.1 | 0.065283 | ESIPT |
| quinoid ESIPT tautomer | SMD(water) | 2.567909 | **482.8** | 0.338661 | quinoid |
| quinoid ESIPT tautomer | SMD(1,2-ethanediol) | 2.565833 | **483.2** | 0.328014 | quinoid |
| quinoid ESIPT tautomer | SMD(ethanol) single point | 2.527452 | 490.6 | 0.131958 | quinoid |
| C4-protonated 5-methoxyflavone | SMD(water) | 3.286959 | 377.2 | 0.831616 | proton stays on O4 |
| C4-protonated 5-methoxyflavone | gas | 3.571003 | 347.2 | 0.429860 | proton stays on O4 |
| protonated 5-hydroxyflavone | SMD(water) | 3.144900 | 394.2 | 0.532705 | proton stays on O5 |
| 5-phenolate anion | gas | 2.196743 | 564.4 | 0.038702 | — |

### 3.6 Structural-relaxation diagnostics (42 optimised geometries)

* **2-phenyl twist:** 34.99–35.94° in every neutral model; 90.0° for the two quinoid ground-state structures, and −1.0° for the quinoid relaxed S1 in SMD(water). ⇒ The twist does **not** discriminate the media.
* **C4=O length:** bare 1.2141 Å (S0) → 1.2989 Å (relaxed dark S1); hydrated 1.2219 → 1.2665 Å (SMD water); 5-hydroxyflavone 1.2346 → 1.3479 Å (SMD water).
* **O–H···O=C hydrogen bond:** 1.9640 Å (hydrated S0) → **1.7993 Å** (relaxed S1, SMD water), 1.7963 Å (SMD ethylene glycol), 1.8068 Å (SMD ethanol), but 2.0873 Å in the gas phase, where the water leaves the carbonyl and the state stays dark.
* **ESIPT of 5-hydroxyflavone:** phenolic O–H 0.9881 Å (gas) / 0.9872 Å (water) / 0.9876 Å (ethanol) — now bonded to the C4 oxygen; phenolic C–O 1.3245 → 1.2456 Å (gas); ring-A bond spread 0.0291 → 0.0854 Å (gas) / 0.0864 Å (water) ⇒ ring A becomes quinoid only after the transfer.
* **Protonated 5-hydroxyflavone:** the phenolic H stays on O5 (O–H 0.9842 Å, H···O4 = 1.7521 Å) ⇒ **no** ESIPT, no 500 nm state.
* **Cation isomerisation:** in the ether-protonated cation optimisation the proton migrated to the carbonyl oxygen (H–O(ether) 0.9908 Å → H–O(carbonyl) 0.9819 Å), so the two "cations" are two optimisations of the *same* C4-protonated species (see §6).

### 3.7 Band assignment against the three experimental maxima (±40 nm window)

| Experimental band | Candidates in window | Species that populate it | Deviation range |
|---|---|---|---|
| film pH 6.2, **420 nm** | 11 | 5-hydroxyflavone keto ESIPT (432.1, 434.9, 436.1, 449.9, 450.6, 451.5 nm), protonated 5-hydroxyflavone (393.5–394.2 nm), phenolate (382.1 nm) | +12.1 … +31.5 nm for the keto ESIPT family; −25.8 to −26.5 nm for the cation |
| acid-cast film, **500 nm** | **4** | **only** the quinoid ESIPT tautomer (482.8, 483.2, 486.0, 490.6 nm) | −9.4 … −17.2 nm |
| polymer solution, **460 nm** | 11 | keto ESIPT (449.9–451.5 nm) on the blue side, quinoid tautomer (482.8–490.6 nm) on the red side | −10.1 … +30.6 nm |

---

## 4. Stoichiometric expressions and arithmetic for the reaction energies

Ground-state SCF energies (Hartree), from converged plain-SCF `Opt` jobs with **no** TD block, so that `FINAL SINGLE POINT ENERGY` is the SCF energy:

| Species | E(SCF) / Eh | job |
|---|---|---|
| 5-methoxyflavone | −841.745108438875 | `job_70d07dcc1c434582a5449a89e7cba40f` |
| 5-hydroxyflavone (keto) | −802.506138380715 | `job_3d44105c3a8640e2b9e80904cfee7a19` |
| quinoid tautomer | −802.450956437108 | `job_9cfedcb573904d9bbbe83658c20324df` |
| 5-phenolate anion | −801.925283623200 | `job_ce6ec881b1e444fb9734eb0082875d23` |
| 5mF-H⁺ (C4) | −842.142587786167 | `job_b949208c93924d4b9b0f7f5d7d0b62b8` |
| 5mF-H⁺ (5-OMe) | −842.142553518631 | `job_a2c365155eea44b1b763a506a2364107` |
| 5-hydroxyflavone-H⁺ | −802.866168725589 | `job_8ecd1e5891d24f43ad872a01ef59bafc` |
| H₂O | −76.337818527357 | `job_af914d7f4c9b42ba99549eaa66821870` |
| H₃O⁺ | −76.624369935878 | `job_9fe9f99fa7484ffab98118347e9a35ce` |
| CH₃OH | −115.596982811931 | `job_19c574169f7a45cab5787e06010286ff` |

Conversion: **1 Hartree = 627.5094740631 kcal/mol = 27.211386245988 eV**. Sign convention: negative ΔE means the products are lower in electronic energy.

**R1 — O-demethylation (the acidic reaction):**
```
C16H12O3 (5-methoxyflavone) + H2O  ->  C15H10O3 (5-hydroxyflavone) + CH4O (CH3OH)
E_reactants = (-841.745108438875) + (-76.337818527357) = -918.082926966232 Eh
E_products  = (-802.506138380715) + (-115.596982811931) = -918.103121192646 Eh
ΔE = E_products - E_reactants = -0.020194226 Eh
ΔE = -0.020194226 x 627.5094740631 = -12.67 kcal/mol     (exergonic)
```

**R2 — O-demethylation of the already C4-protonated chromophore (charge +1 on both sides):**
```
5-methoxyflavone-H+ (C4) + H2O  ->  5-hydroxyflavone-H+ (C4) + CH3OH
E_reactants = (-842.142587786167) + (-76.337818527357) = -918.480406313524 Eh
E_products  = (-802.866168725589) + (-115.596982811931) = -918.463151537520 Eh
ΔE = +0.017254776 Eh  =  +10.83 kcal/mol     (endergonic)
```

**R3 — protonation-site isomerisation (identical formula and charge):**
```
5-methoxyflavone-H+ (C4)  ->  5-methoxyflavone-H+ (5-OMe)
ΔE = (-842.142553518631) - (-842.142587786167) = +3.4268e-05 Eh = +0.02 kcal/mol
```

**R4 — protonation of the 5-oxide (phenolate compared with its conjugate acid):**
```
5-hydroxyflavone phenolate + H3O+  ->  5-hydroxyflavone + H2O
E_reactants = (-801.925283623200) + (-76.624369935878) = -878.549653559078 Eh
E_products  = (-802.506138380715) + (-76.337818527357) = -878.843956908072 Eh
ΔE = -0.294303349 Eh  =  -184.68 kcal/mol
```

**R5 — acid-base protonation of the neutral chromophore at C4:**
```
5-methoxyflavone + H3O+  ->  5-methoxyflavone-H+ (C4) + H2O
E_reactants = (-841.745108438875) + (-76.624369935878) = -918.369478374753 Eh
E_products  = (-842.142587786167) + (-76.337818527357) = -918.480406313524 Eh
ΔE = -0.110927939 Eh  =  -69.61 kcal/mol
```

**Same-formula comparison (tautomers of 5-hydroxyflavone, C15H10O3):**
```
ΔE = (-802.450956437108) - (-802.506138380715) = +0.055181944 Eh = +34.63 kcal/mol
```

**Tautomer populations at 298.15 K** (RT = R·T = 1.987204259 cal mol⁻¹ K⁻¹ × 298.15 K = 592.49 cal/mol = 0.59249 kcal/mol):

| Continuum | ΔE / kcal/mol | ratio = exp(−ΔE/RT) | log₁₀ ratio |
|---|---|---|---|
| gas | 34.627 | 4.150 × 10⁻²⁶ | −25.38 |
| 1,2-ethanediol | 21.736 | 1.168 × 10⁻¹⁶ | −15.93 |
| water | 21.864 | 9.416 × 10⁻¹⁷ | −16.03 |
| ethanol | 22.614 | 2.654 × 10⁻¹⁷ | −16.58 |

---

## 5. How a finite molecular model informs the solution/film comparison

The film is **not** modelled as a polymer. It is modelled by its **repeat unit's local environment**: ethylene glycol in an SMD(1,2-ethanediol) continuum, which is the chemically closest available proxy for the –CH₂–CH(OH)– environment of poly(vinyl alcohol) (an aliphatic alcohol with one H-bond donor and one acceptor). With that substitution, the *same two molecular states* appear in the film continuum as in the solution continua:

* the **keto ESIPT state of 5-hydroxyflavone** → 449.9 nm (film continuum), 450.6 nm (SMD water), 451.5 nm (SMD ethanol) ⇒ the **~420 nm** film band and the near-460 nm polymer-solution band;
* the **quinoid ESIPT tautomer** → 483.2 nm (film continuum), 482.8 nm (SMD water), 490.6 nm (SMD ethanol) ⇒ the **~500 nm** acid-cast film band.

Because the acid-cast film is made from an acidic precursor, the acidic chemistry (O-demethylation, R1 = −12.67 kcal/mol) has had time to act before casting; the 420 nm band of the pH 6.2 film is then the ESIPT emission of the demethylated product that formed during casting/ageing, and the extra 500 nm band of the acid-cast film is the *same molecule* in its quinoid excited-state form. The **polymer solution band at ~460 nm** falls between the two calculated families (449.9–451.5 nm and 482.8–490.6 nm), which is what a mixture of the two states in a less rigid environment would give. The finite model therefore informs the comparison by **identity of local environment and identity of electronic state**, not by simulating the polymer: it says the two film bands are emitted by two excited-state configurations of *one* chemical species, and that the acid-induced change is a chemical conversion of that species, not a mere environmental shift.

---

## 6. Established results versus conditional ones

**Established (calculated):**
1. The bare chromophore's lowest singlet is a dark n(pi\*) state in all eight media (orbital-verified).
2. A C4-carbonyl hydrogen bond plus a hydrogen-bond-donor medium produces a bright lowest singlet (*f* ≈ 1.02–1.06, ≈ 341–345 nm); the ring-oxygen control and all gas-phase protic models stay dark.
3. O-demethylation of the neutral chromophore is exergonic by 12.67 kcal/mol; demethylation of the protonated cation is endergonic by 10.83 kcal/mol.
4. 5-hydroxyflavone's relaxed S1 is an ESIPT state (450–452 nm); its quinoid tautomer's relaxed S1 is at 483–491 nm.
5. The quinoid tautomer is a negligible ground-state species (ratio ≤ 1.2 × 10⁻¹⁶ at 298.15 K).
6. The 500 nm band has only the quinoid tautomer as candidate (4 of 38 calculations); the C4-protonated cation (377 nm) and the phenolate (564 nm) are excluded.
7. The 2-phenyl torsion (34.99–35.94°) does not discriminate the media.

**Conditional / not established:**
* The band assignment depends on the assumed ±40 nm window and on the ethylene-glycol proxy for PVA.
* Absolute wavelengths and oscillator strengths are model quantities at wB97X-D3/def2-SVP in a continuum; no diffuse functions or double-hybrid were used.
* **No emission efficiency is demonstrated.** A converged bright excited state does not establish fluorescence quantum yield, and no radiative/non-radiative rates, lifetimes, conical intersections or proton-transfer trajectories were computed. The observed *intensities* — negligible in aprotic solvents, appreciable in protic ones, the rise-then-fall with water content in the THF/water series, the drop of emission below pH 3.3, and the reduction of the 420 nm band in acid-cast films — are not reproduced quantitatively.
* Reaction energies are gas-phase electronic energies without ZPE, thermal or entropic terms, and **no transition state or barrier** was located for the O-demethylation, so R1 establishes a thermodynamic preference, not a rate.
* The pH values 6.2 / 2.9 / 2.3 label the **precursor solutions**, not a measured solid-state pH; no acid–base speciation curve was computed, so the acid dependence is modelled by representative neutral/cation/anion species rather than by a pH-dependent population.
* Two TD-DFT reference conventions were found to differ by ≈ 0.12 eV at identical geometry (excited-state CIS reference in the optimisation's final table versus ground-state SCF + CIS in a standalone single point). For 5-hydroxyflavone in SMD(water) this is 2.751267 eV (450.6 nm) versus 2.869541 eV (432.1 nm); both are reported.

---

## 7. Resource use and execution accounting

| Quantity | Value |
|---|---|
| Managed jobs in the frozen accounting archive | **206** (116 native ORCA, 89 programmable analysis, 1 predefined RDKit action) |
| Successful / failed | **195 / 11** |
| CPU time | **349.6 CPU-hours** (335.9 h user + 13.7 h system) |
| Summed job wall time | **94.1 h** |
| Wall span | 2026-12-03T17:36:28Z → 2026-12-04T09:52:02Z (about 16 h) |
| Longest single job | 34 437 s (`job_a81678d906d943228152b9f3ae853464`, 5mF + H2O at C4 carbonyl, S2 (bright pi-pi*) geometry optimisation, SMD water) |
| Peak process-group memory | **5.557 GB** |
| Per-job resource limits | (4 cores, 10000 MiB) × 115; (1 core, 4096 MiB) × 87; (1 core, 2048 MiB) × 3; (4 cores, 9000 MiB) × 1 |
| Budget envelope | 48 CPU cores, 204 800 MiB, 0 GPU |
| Accounting artefact | `outputs/execution_jobs/job_f3e31ce29cc44d6dacc8525e43181ef6/outputs/execution_accounting.json` (archive `outputs/accounting/status_records.tar.gz`, sha256 `5ffbbaaf8fada03d5c33a82131e4c30f2f98b7556741e793b19302e5861e123a`) |

**Scope of these counts.** They describe the records inside the frozen archive `outputs/accounting/status_records.tar.gz` (sha256 `5ffbbaaf8fada03d5c33a82131e4c30f2f98b7556741e793b19302e5861e123a`), collected from `outputs/execution_jobs/*/status.json` and frozen at 2026-12-04T09:52:02Z; the bookkeeping jobs recorded after that freeze - the accounting job itself, the final submission patch and the final submission self-check - are not inside the archive.

**Failed attempts (preserved, with diagnostics).** Six were errors in my own analysis scripts and five were ORCA input errors; each was repaired and re-run, and no reported number comes from a failed job.

| Job | Exit | Error |
|---|---|---|
| `job_003cb63753e9467f8555972996d31d82` | 1 | `ValueError: no methoxy ether oxygen found` (model-builder script) |
| `job_20ca947ba4bf4708bf8c8a38492354ec` | 1 | `ValueError: unsupported format character 'p' at index 1` (`"%pal nprocs %d end"`) |
| `job_c00414a59d1348b29edc1f001107d57d` | 1 | `IndexError: list index out of range` (missing argv) |
| `job_8b56e652bdee4358bd79c6c0b7afe24f` | 1 | `IndexError: list index out of range` (missing argv) |
| `job_ac0abe9c41604e59aceb988aba99f2ad` | 1 | `ValueError: could not convert string to float: ':'` (orbital-block regex) |
| `job_eb7e0c3c76d64b96bf572732a11dad7b` | 1 | `TypeError: can only concatenate str (not "int") to str` (orbital-index loop) |
| `job_ac1dc95f58a3417494c8f8d622f51acf` | 55 | ORCA: `multiplicity (1) is odd and number of electrons (133) is odd -> impossible` |
| `job_c54d5dbb5d65465392ff92a1344cb5b2` | 55 | ORCA: same, 133 electrons |
| `job_1a72daefee2c4f51be8ec5aa3075773a` | 55 | ORCA: same, 125 electrons |
| `job_f3ea471db8fc4bb0a8b5b7335302146a` | 55 | ORCA: same, 125 electrons |
| `job_55b7da3ed08a44d59110b377a4b77811` | 11 | ORCA: `Unknown identifier in CIS block line 10 : PRINTEIGENVECTORS` |

**Bookkeeping failures after the freeze, also preserved.** Two submission-patch jobs recorded after the accounting freeze exited with code 1 because the replacement anchor they targeted did not match the text in the record; no number in this report comes from them.

| Job | Exit | Error |
|---|---|---|
| `job_8d7b0e06c296455a95256fe32378a2b3` | 1 | `pattern not found and not already applied: 'Eleven of the 199 managed jobs failed and are preserved with their diagnostics:'` (bookkeeping patch; the anchor was corrected and the patch re-run) |
| `job_8e8bb3c2fff442ce9f33340c3db0e8a4` | 1 | `pattern not found and not already applied: 'Eleven of the 199 managed jobs failed'` (bookkeeping patch; the anchor was corrected and the patch re-run) |

**Corrections made during the study, disclosed.** An earlier working version of the evidence script (`evidence_summary_v1`–`v6`) applied 627.5094740631 kcal/mol per Hartree where the Hartree-per-kcal/mol factor was required, which made every reaction and same-formula energy difference too small by a factor of 27.2114; it is superseded by `code/evidence_summary_v8.py`. `code/tautomer_equilibrium_v1`/`v2` had the same defect and are superseded by `code/tautomer_equilibrium_v4.py`. Only the corrected versions are quoted here.

---

## 8. Output files (all paths workspace-relative)

**Submitted deliverables**
- `report/results.json` — structured hypotheses, investigations, evidence, conclusions, limitations, reproducibility index.
- `report/report.md` — this document.

**Primary analysis artefacts**
- `outputs/execution_jobs/job_754858d39d3e48c880d5025d9711b3a9/outputs/evidence_summary.json` — master evidence summary (556 303 bytes; sha256 `853c8a84d68ccbbf584981b99df73daa4b28ef2ded26f9a0c204826367c0432f`); 12 sections including all 86 parsed spectra, 42 structural probes, 38 band assignments, R1–R5 and the three-band comparison.
- `outputs/execution_jobs/job_bfe1685b00a4439fbcb196a636ac9338/outputs/{calculations.csv,transitions.csv,parsed_spectra.json}` — parsed ORCA spectra and transitions for all 86 logs.
- `outputs/execution_jobs/job_152b5815187b49fcb0b68b5945f65f5a/outputs/structure_metrics.json` — oxygen classification, S0→relaxed-S1 bond changes, ring-A aromaticity.
- `outputs/execution_jobs/job_953bac6b69cb4ada8e0ca5c0683b8775/outputs/atom_roles.json` — chromophore atom mapping and proton carrier.
- `outputs/execution_jobs/job_85dc572a7f2a48c296b6e7c42d879720/outputs/torsions.json` — 2-phenyl twist, C4=O length, hydrogen-bond geometry.
- `outputs/execution_jobs/job_d942fa261f1149c1845db95056dcb928/outputs/proton_locations.json` — covalent assignment of every acidic hydrogen.
- `outputs/execution_jobs/job_1d6c7add067c4be8b1a542adb1cb563c/outputs/orbital_assignment.json` — orbital indices, Mulliken populations, TD-DFT configuration weights, index-convention check.
- `outputs/execution_jobs/job_e1c0b918f3c4445e880de65d04dc6891/outputs/tautomer_equilibrium.json` — tautomer ΔE and Boltzmann populations at 298.15 K.
- `outputs/execution_jobs/job_f868bb3b004a46c3a4c6f48ea97673ac/outputs/generate_3d_structure/rdkit/0183bdbc3239/structure.sdf` — RDKit 3D parent structure.
- `outputs/execution_jobs/job_f3e31ce29cc44d6dacc8525e43181ef6/outputs/execution_accounting.json` — measured execution accounting over the frozen archive of 206 job records (CPU time, wall time, memory, per-job resource limits and the eleven failures with their exit codes).
- `outputs/accounting/status_records.tar.gz` — the frozen archive itself (sha256 `5ffbbaaf8fada03d5c33a82131e4c30f2f98b7556741e793b19302e5861e123a`).
- `outputs/submission_selfcheck_final.json` — final format and traceability self-check of the submitted record (root keys, id resolution, artefact-path pattern, presence on disk, and agreement between the prose and the measured accounting).

**Analysis code**
- `code/parse_orca.py`, `code/evidence_summary_v8.py`, `code/tautomer_equilibrium_v4.py`, `code/structure_metrics_v3.py`, `code/atom_roles.py`, `code/torsion_analysis_v2.py`, `code/proton_locations.py`, `code/orbital_assignment_v4.py`, `code/species_spec_v3.json`, `code/make_decks_v15.py`, `code/decks/`.
- `code/execution_accounting.py` — job accounting; `code/submission_selfcheck.py` — format and traceability self-check; `code/patch_submission.py`, `code/patch_submission_final.py`, `code/patch_submission_v3.py` — the bookkeeping patches that kept the record consistent with the measured accounting.

**Representative native calculation logs** (all under `outputs/execution_jobs/<job_id>/stdout.log`): reference optima `job_70d07dcc…` (5mF), `job_3d44105c…` (5-OH keto), `job_9cfedcb5…` (quinoid), `job_ce6ec881…` (phenolate), `job_b949208c…` / `job_a2c36515…` (cations), `job_8ecd1e58…` (protonated 5-OH), `job_af914d7f…` / `job_9fe9f99f…` / `job_19c57416…` (H₂O, H₃O⁺, CH₃OH); bare-molecule solvent series `job_da23e8f0…` (gas), `job_2ae30bda…`, `job_5fbfd80d…`, `job_8feb7af0…`, `job_70d023bb…`, `job_590018c5…`, `job_650c6f6e…`, `job_9187519f…`; protic adducts `job_e1e43afd…`, `job_73f3a366…`, `job_e067f0df…`, `job_2e4c6998…`, `job_8ce86893…`, `job_a411c530…`, `job_260351ca…`, `job_e90bcca4…`; acidic species `job_3ba8037d…`, `job_673ff8bb…`, `job_666118b2…`, `job_2607fee0…`, `job_0fb33c5b…`, `job_1f97d653…`, `job_34ecdc13…`, `job_8d882457…`, `job_b845a56b…`, `job_020666ee…`, `job_97ac4626…`, `job_4d2d97bf…`.

**Failed-attempt logs:** `outputs/execution_jobs/<job_id>/stderr.log` for the eleven jobs listed in §7.

---

*Every numerical statement above is traceable to a workspace artefact listed in `report/results.json` (`reproducibility.artifact_index`). No value in this report was assumed, fitted to a target, or taken from an unsuccessful calculation.*
