# case_09 — TfOH/HFIP cyclisation of an E-alkenyl acid and of an E-alkenyl sulfonamide

**Case:** `case_09`  **Primary result file:** `report/results.json`

---

## 1. Direct answer

**The acid route is a cationic intramolecular-trapping cyclisation and it is now characterised at the level of two validated transition states.** TfOH O-protonates 1-adamantanol to give the 1‑adamantyl cation; the cation adds to the chain-side alkene carbon of the E-alkenyl acid (substrate JSON atom 4) through a validated saddle point (**TS1_acid**, one imaginary mode at −100.03 cm⁻¹, **ΔG = +5.293 kcal/mol** from the encounter complex and **+8.231 kcal/mol** from the separated adamantyl cation + substrate), generating a secondary carbocation on the ethyl-bearing carbon (JSON atom 3). That cation is captured intramolecularly by the carboxyl group. The computed resting state of this branch is **not** an open carbocation but a **cyclic oxocarbenium** (I_acid, carbonyl O1···C15 = 1.4946 Å), and the final bond-forming event is a **1,2-oxygen swap**: the carbonyl oxygen detaches while the hydroxyl oxygen attacks, closing the γ-lactone. This step is a validated first-order saddle point (**TS2_acid**, one imaginary mode at −62.78 cm⁻¹, located by a climbing-image NEB path and frequency-validated on the NEB-TS geometry) with **ΔG = +30.588 kcal/mol** from I_acid (quasi-harmonic +31.682; electronic +34.600). Deprotonation by triflate gives the neutral **trans** adamantyl γ-lactone.

**The sulfonamide route could not be completed to the same standard: no validated local transition state exists for the N-capture step.** The connected profile energies *were* computed (the sulfonamide intermediate lies 20.249 kcal/mol below the separated adamantyl cation + sulfonamide; the protonated pyrrolidine lies 9.740 kcal/mol below that intermediate and 2.780 kcal/mol below the separated reagents), and the product connectivity (N···C3 = 1.4822 Å) and the trans relative configuration were computed. But every transition-state search for the N17–C3 bond formation failed — OptTS with 8 imaginary modes (TS1_amide) and 20 (TS2_amide), a relaxed scan that never terminated normally, and an NEB-TS run that produced no single-point energy at all. The root cause was diagnosed (a C16 hydrogen squeezed into the C16–N17 bond in the seed; the nitrogen was *not* over-protonated) and repaired, but the six-point constrained ladder run afterwards was unconverged at five of six points. **Consequently the requested difference of local activation free energies between the two substrate classes is not determinable and is reported as `null`, not as an estimate.**

**Thermodynamics does not distinguish the two substrate classes; only the local kinetics can.** The balanced net reactions are **−13.325 kcal/mol** (acid) and **−14.138 kcal/mol** (sulfonamide) — a difference of only **−0.813 kcal/mol**, which is inside the method error of the level used. Both cyclisations are exergonic to essentially the same extent, so the reactivity contrast must live in the activation barriers, and that is precisely the quantity measured for the acid route and missing for the sulfonamide route.

---

## 2. Method, models and conditions

| Item | Setting |
|---|---|
| Electronic structure | ORCA 6.1.1, **wB97X-D3 / def2-SVP**, `TightSCF` |
| Optimisation | `TightOpt` (minima), `OptTS` (transition states), climbing-image **NEB-TS** (path) |
| Frequencies | analytic Hessian on the final geometry (`Freq`) |
| Solvent | ORCA **CPCM**, custom **ε = 26.74, refrac = 1.374** (HFIP-like continuum); no explicit solvent or counterion molecules |
| Charges / spins | declared inline in every `* xyz charge mult` block; all species closed-shell singlet |
| Temperature | **293.15 K** (computational convention for the solution free energies; the preparative observations were made at unspecified room temperature and are *not* claimed to be exactly 293.15 K) |
| Standard state | `solution_1mol_l` (1 M ideal solution) |
| Thermochemistry | GoodVibes 4.3.0 (Action `derive_thermochemistry`, backend `goodvibes`): RRHO enthalpy, Grimme quasi-harmonic entropy with a 100 cm⁻¹ cutoff, global free-rotor inertia model, no symmetry correction |
| Profiles | Action `analyze_reaction_free_energy_profile`, backend `goodvibes`, `profile_ensemble_mode = gconf`; YAML definitions `code/profiles/acid_route_stage1.yaml` (8 points) and `code/profiles/amide_route_stage1.yaml` (7 points) |
| Conversion | 627.5094740631 kcal/mol per Hartree; 2625.4996394799 kJ/mol per Hartree |

**Declared simplifications.** Single conformer per species (no conformational search); continuum solvent without ion pairing (triflate is treated as a free anion); double-zeta DFT; RRHO/QH free energies; ideal-gas-in-solution translational/rotational entropies.

**Numbering.** Chemical numbering (C1 = carboxyl carbon) and the JSON atom IDs of `data/molecules.json` are separate systems. The explicit map is retained in `outputs/execution_jobs/job_b71a2703156c4e32ab99b4f54dc22d6c/outputs/model_manifest.json` under `chemical_numbering_map.substrate_to_product_atom_map`: for the acid, substrate JSON 1→17, 2→16, 3→15, 4→4, 5→3, 6→2, 7→1, 8→18; for the sulfonamide, 1→1 … 17→27 (identity). Adduct roles: acid {1 carbonyl O, 2 carboxyl C, 3 CH₂α, 4 CH_Ad, 5 adamantyl bridgehead, 15 CH_Et_cation, 16 Et-CH₂, 17 Et-CH₃, 18 nucleophilic O}; sulfonamide {1 Et-CH₃, 2 Et-CH₂, 3 CH_Et_cation, 4 CH_Ad, 5 bridgehead, 15/16 ring CH₂, 17 N, 18 S, 19/20 S=O, 21–27 aryl}.

---

## 3. Action sequence (what was actually run)

All chemistry was executed as observable managed jobs (`submit_native_job` for ORCA, `submit_analysis_program` for the analysis programs, `execute_action` for the GoodVibes `derive_thermochemistry` and `analyze_reaction_free_energy_profile` actions).

1. **Build models and decks** — `code/build_models.py` → job `job_b71a2703156c4e32ab99b4f54dc22d6c` (success): 3D models, the numbering map, the ORCA decks, 88 structural checks.
2. **ORCA optimisations + frequencies** — 19 species (`code/orca/<SPECIES>/input.inp`), each a `TightOpt TightSCF Freq` job, all with the CPCM block above (job ids in §7).
3. **Transition states of the acid route** — `TS1_acid` (`OptTS Freq`, job `job_837e5dc8e87c45138357d86235ae1d7a`) and the ring closure by **NEB-TS** (job `job_7e0093f745e34b2ab0db59b378d18b2f`, 7 images) followed by `Freq` on the converged saddle point (`code/orca/TS2_acid_nebts_freq/input.inp`, job `job_66c30ccff95641aeae990365cf153a1f`).
4. **Thermochemistry** — 19 `derive_thermochemistry` Action jobs (one per species) + 2 `analyze_reaction_free_energy_profile` Action jobs (`job_bd771f76cf194478af30a4182b6a35e7` acid, `job_446a34e514c54058983a5faf6ab76aeb` sulfonamide) → assembled by job `job_ec6a9ce2a4514e26b23116072054cf14`.
5. **Analysis programs** (all managed, `submit_analysis_program`): `analyze_geometries.py` (job `job_48cba76949e9450d991f161d0d26cea8`), `analyze_stereo.py` (job `job_891cad4e58cd4f6fac4e8c02c5157fb6`), `analyze_stereochem.py` (job `job_8b55b43d4bee42e3a27f2b472bd911dc`), `assemble_derived.py` (job `job_b8c45e5c236f4359b57333d41397801f`).
6. **Sulfonamide N-capture** — `prepare_amide_profile.py` (job `job_3fe31aa73c224f4d8ad9700f46b12f66`, success: repaired seed + 6 ladder decks + OptTS/NEB decks), then 6 constrained ladder jobs, 1 N-capture OptTS job, 1 open-cation OptFreq job — **all of these failed or were cancelled** (§8).

**Important intermediate tool results.** `validate_output_contract` is called at the end (§10). The failed native jobs are retained, not deleted: `job_c975db90bb2d453eba013270e8d13fb6` (memory-limit failure at 15 542 160 KB peak against a 15 000 MB limit, return code 241, after the optimisation had converged), `job_5ef7e179a2a84928aa030570f22e9276` (same failure mode for the open encounter complex), `job_24ea8212049943c18ad156a7247420a1` and `job_f27b9d89ffcd4cf592d189b6d06521cf` ("no clash-free opening found"), `job_066b6344efc1469d95e8af5686954466` (ORCA inline-XYZ parse bug in the v1 preparation program), `job_7dc34d5d89de4703a42fe43e97980fc3` (NameError in the v1 stereochemistry program).

---

## 4. Acid route — connected profile, energies and mechanism

### 4.1 Connected profile (Gibbs, 293.15 K, 1 M solution; zero = `S_acid + AdOH + TfOH`)

| # | profile point | ΔG / kcal mol⁻¹ | Δqh-G / kcal mol⁻¹ |
|---|---|---|---|
| 0 | `S_acid + AdOH + TfOH` | 0.000 | 0.000 |
| 1 | `S_acid + AdOH2+ + TfO⁻` | +11.895 | +11.816 |
| 2 | `S_acid + Ad_cation + H2O + TfO⁻` | +27.210 | +27.133 |
| 3 | `Cplx_acid + H2O + TfO⁻` | +30.148 | +31.964 |
| 4 | **`TS1_acid + H2O + TfO⁻`** | **+35.441** | +36.083 |
| 5 | `I_acid + H2O + TfO⁻` | −3.497 | −3.541 |
| 6 | `P_acidH_plus + H2O + TfO⁻` | +13.565 | +13.525 |
| 7 | `P_acid + H2O + TfOH` | **−13.325** | −13.446 |

TS2_acid sits at **+27.091 kcal/mol** from the same reference (`G(TS2_acid)+G(H2O)+G(TfO⁻) − [G(S_acid)+G(AdOH)+G(TfOH)]`). **The highest point of the acid route measured from the separated reagents is TS1_acid, not the ring closure** — the rate-limiting event of the whole route is the adamantyl C–C bond formation.

### 4.2 The two validated transition states

**TS1_acid — adamantyl C–C bond formation (OptTS).** One imaginary mode at **−100.03 cm⁻¹**, 122 real modes (43 atoms). Geometry: Ad_bridgehead···CH_Ad **2.3941 Å** (forming bond), CH_Ad···CH_cation **1.3552 Å**, CH₂α···CH_Ad 1.4996 Å — an early, reactant-like addition. Energies: G = −773.947699237561 Eh (qh −773.944935647856), E_scf = −774.295581759825 Eh.
- ΔG from Cplx_acid = `−773.947699237561 − (−773.956133929803)` = 0.008434692242 Eh → **+5.293 kcal/mol** (qh +4.119; E_scf +1.591)
- ΔG from Ad_cation + S_acid = `−773.947699237561 − (−389.343079305843 + −384.617737070364)` = 0.013117138647 Eh → **+8.231 kcal/mol**

**TS2_acid — ring closure (NEB-TS + Freq).** One imaginary mode at **−62.78 cm⁻¹**, 122 real modes. G = −773.961005883813 Eh, qh-G = −773.959262075453 Eh, E_scf = −774.310371792183 Eh. Its geometry is **identical** (max coordinate difference 0.0 Å) to the converged NEB-TS saddle point (`outputs/execution_jobs/job_7e0093f745e34b2ab0db59b378d18b2f/input_NEB-TS_converged.xyz`), so it is the frequency-validated version of that path.
- ΔG from I_acid = `−773.961005883813 − (−774.009750314753)` = 0.048744430941 Eh → **+30.588 kcal/mol**
- qh: `−773.959262075453 − (−774.008081132933)` = 0.048819057480 Eh → **+31.682 kcal/mol**
- E_scf: `−774.310371792183 − (−774.365510309779)` = 0.055138517596 Eh → **+34.600 kcal/mol**

The climbing-image NEB path (7 images, electronic energies relative to image 0 = I_acid) is **0.00 → 31.58 → 38.50 → 37.80 → 35.12 → 29.38 → 18.31 kcal/mol**; the highest image (38.500) is the climbing image and the subsequent saddle-point optimisation lowered it to TS2_acid. This is an *electronic* path, not a free-energy path.

### 4.3 Reaction mode of the local bond-forming event (1,2-oxygen swap)

| structure | O1(carbonyl)···C15 | O18(hydroxyl)···C15 | C2···O1 | C2···O18 |
|---|---|---|---|---|
| I_acid | **1.4946 Å** (bond) | 3.4915 Å | 1.2662 Å | 1.2712 Å |
| TS2_acid | 3.1523 Å | 3.5619 Å | 1.2079 Å | 1.3338 Å |
| P_acidH_plus | 3.5741 Å | **1.5087 Å** (bond) | 1.1723 Å | 1.4626 Å |

Along the NEB path O1···C15 lengthens 1.4946 → 2.0823 → 3.1663 → 3.5786 → 3.8138 → 3.5924 → 3.5741 Å while O18···C15 shortens 3.4915 → 3.4977 → 3.3675 → 3.0079 → 2.6220 → 1.7987 → 1.5087 Å; C2···O1 shortens 1.2662 → 1.2079 → 1.1723 Å and C2···O18 lengthens 1.2712 → 1.3338 → 1.4626 Å. So the event is **not** a first-time hydroxyl attack: the lactone ring is already closed through the carbonyl oxygen in I_acid, and the final step exchanges the two oxygens while the carbonyl is restored.

**Endpoint / connectivity evidence.** P_acid (42 atoms, neutral C₁₆H₂₄O₂) has C2···O1 = 1.2039 Å and C2···O18 = 1.3378 Å — the C(OH)···C(=O) of a γ-lactone; the ring O1–C2–C3–C4–C15 is closed. A partially optimised **open** (non-cyclised) acid carbocation lies **+5.226 kcal/mol** above I_acid at the same level (E_scf −774.357181925075 vs −774.365510309779) and 43.999 kcal/mol below separated Ad_cation + S_acid, so the cyclic oxocarbenium is the lower-energy isomer and the open carbocation is not the resting state.

### 4.4 Proton and component bookkeeping

```
S_acid + AdOH + TfOH  →  S_acid + AdOH2+ + TfO−  →  S_acid + Ad_cation + H2O + TfO−
   →  Cplx_acid + H2O + TfO−  →  TS1_acid + H2O + TfO−  →  I_acid + H2O + TfO−
   →  P_acidH_plus + H2O + TfO−  →  P_acid + H2O + TfOH
```
Every profile point is a stoichiometric sum of independently computed species of identical total charge (+1 with triflate, 0 for the neutral endpoints) and multiplicity, so the sums are free energies. The water produced by loss of the adamantyl OH and the triflate anion are explicit components at every stage; TfOH is regenerated at the end and does not appear in the net inventory. The new bonds are always **5–4** (adamantyl bridgehead to the former chain-side alkene carbon) and **18–15** (the O(acid)–C(cation) bond).

---

## 5. Sulfonamide route — what was established and what was not

### 5.1 Connected profile (Gibbs, 293.15 K, 1 M solution; zero = `S_amide + AdOH + TfOH`)

| # | profile point | ΔG / kcal mol⁻¹ | Δqh-G / kcal mol⁻¹ |
|---|---|---|---|
| 0 | `S_amide + AdOH + TfOH` | 0.000 | 0.000 |
| 1 | `S_amide + AdOH2+ + TfO⁻` | +11.895 | +11.816 |
| 2 | `S_amide + Ad_cation + H2O + TfO⁻` | +27.210 | +27.133 |
| 3 | `Cplx_amide + H2O + TfO⁻` | −5.431 | −4.835 |
| 4 | `I_amide + H2O + TfO⁻` | +6.960 | +7.981 |
| 5 | `P_amideH_plus + H2O + TfO⁻` | −2.780 | −2.800 |
| 6 | `P_amide + H2O + TfOH` | **−14.138** | −13.350 |

**This profile contains no transition state**, so its highest point is a minimum and it does not identify the rate-limiting step of this route.

Two structural caveats are material and are retained rather than hidden:
* **`Cplx_amide` is not an encounter complex.** N···C3 = **1.5386 Å** — an ordinary C–N bond; the species is already a cyclised pyrrolidinium, although it occupies the "encounter complex" slot of the profile. The genuinely open alternative (`Cplx_amide_alt`, N···C3 = **5.0337 Å**, E_scf −1498.960450149 Eh) is only **+0.008 kcal/mol** higher — the two are nearly isoenergetic — but its optimisation (job `job_5ef7e179a2a84928aa030570f22e9276`) died on the memory limit *after* converging and has no frequency data.
* **`I_amide` is mis-specified.** N···C3 = 2.567 Å (not bonded), but the nitrogen still carries **two** hydrogens and a spurious four-membered C3–C4–C15–C16 ring is present; it is not a clean open carbocation precursor.

Relative to the separated adamantyl cation + substrate, the sulfonamide intermediate I_amide is **−20.249 kcal/mol** (acid: I_acid −30.707 kcal/mol) and the protonated pyrrolidine P_amideH_plus is −29.990 kcal/mol.

### 5.2 The local N-capture transition state: not validated

| attempt | job | outcome |
|---|---|---|
| `TS1_amide` OptTS | `job_8bf0074ef9234373bb5b863afc58a8c3` | 183 cycles, **8 imaginary modes** (−218.21, −205.18, −187.36, −179.66, −165.11, −96.84, …), not converged |
| `TS2_amide` OptTS | `job_8566b7177c2847449c030320ba0c8909` | cancelled at 10 cycles, **20 imaginary modes** (incl. −14089.94, −13716.64) |
| `TS2_amide` scan | `job_8d0d2b62419c440f81dbab6af0794ab3` | cancelled at 166 cycles; converged but **not normally terminated** (one mode at −37.46) |
| `TS1_amide` scan | `job_168e5cfd77f74f499494db37e0cc4b28` | cancelled at 118 cycles (one mode at −10.53) |
| `NEB-TS` for N-capture | `job_a012934dd986406cabff4adb8a2baf1a` | cancelled, **0 single-point energies** |
| N-capture OptTS (repaired seed) | `job_26140b8c2f424e258e813b171807f429` | cancelled at 108 cycles (E = −1498.720794533079; N···C3 3.1575 Å, N···C16 2.4382 Å — deformed, no frequencies) |
| open-cation OptFreq | `job_c975db90bb2d453eba013270e8d13fb6` | **failed** on the 15 000 MB memory limit after the optimisation converged (E = −1498.891588589579; N···C3 2.5847 Å, N···C16 1.2912 Å) — no frequencies, so no free energy |

**Root cause (diagnosed, not guessed).** The seed used for all of these attempts carried a **C16 hydrogen squeezed into the C16–N17 bond**: row 52 sits 1.0946 Å from C16 and 0.7016 Å from N17, with a C16–N–H angle of **26.62°**. The nitrogen was *not* over-protonated — 34 hydrogens is the correct count for C₂₃H₃₄NO₂S⁺. The repair relocates that hydrogen (to 2.459993, 0.602075, 1.619927 Å) and is documented in `outputs/execution_jobs/job_3fe31aa73c224f4d8ad9700f46b12f66/outputs/seed_diagnostics.json`.

**Constrained ladder after the repair** (`%geom Constraints { B 2 16 <d> C } end`, six separate constrained optimisations along d(N17,C3)):

| d(N17,C3) / Å | job | state | E_scf / Eh | converged | N···C16 / Å |
|---|---|---|---|---|---|
| 3.8 | `job_8a82490d6de94fd58bee35dcbba245c7` | cancelled | −1498.906810707688 | no | 3.6307 |
| 3.4 | `job_f078f420821f4686be1597546562e9da` | **success** | −1498.900863309987 | **yes** | 3.6180 |
| 3.0 | `job_b2091f2a05414acdb9a610290339664e` | cancelled | −1498.860022403258 | no | 3.1542 |
| 2.5 | `job_76dc7d2584bc46a683cab4d4fb7e2792` | cancelled | −1498.915945481583 | no | 1.4725 |
| 2.1 | `job_1e6fa1bda67e4587a7f94fbf10a2ea00` | cancelled | −1498.781321629590 | no | 2.4986 |
| 1.8 | `job_575bc4e2d87d43abb44319eeeb55f2d3` | cancelled | −1498.936853866939 | no | 1.4898 |

Between the two points in which the N–C16 bond stays intact (2.5 → 1.8 Å) the electronic energy **falls** by 13.120 kcal/mol, i.e. **no maximum was located** along that coordinate. Because five of the six points are unconverged, **this is not a validated barrierless claim** — it is an indication only.

### 5.3 Product connectivity and configuration (sulfonamide)

P_amide is neutral C₂₃H₃₃NO₂S with N···C3 = **1.4822 Å** and N···S = 1.6489 Å: the five-membered pyrrolidine N17–C16–C15–C4–C3 is closed, and by the ring-face criterion it is **trans** (+0.0506 / −1.6977 Å for the two exocyclic substituents).

---

## 6. Comparison of the two routes, and the balanced inventories

### 6.1 Balanced inventories and net free energies

**Acid route**
```
S_acid (C6H10O2) + AdOH (C10H16O)  →  P_acid (C16H24O2) + H2O        (TfOH regenerated)
ΔG = G(P_acid) + G(H2O) − G(S_acid) − G(AdOH)
   = −773.603419624330 + −76.340036490702 − (−384.617737070364) − (−465.304484009545)
   = −0.021235035123 Eh  →  −13.325 kcal/mol  =  −55.753 kJ/mol
```
(qh: −0.021428291891 Eh → **−13.446 kcal/mol**; the profile's final point reproduces this value, `acid_final_point_matches_inventory = true`.)

**Sulfonamide route**
```
S_amide (C13H19NO2S) + AdOH (C10H16O)  →  P_amide (C23H33NO2S) + H2O   (TfOH regenerated)
ΔG = G(P_amide) + G(H2O) − G(S_amide) − G(AdOH)
   = −1498.055904331866 + −76.340036490702 − (−1109.068926333893) − (−465.304484009545)
   = −0.022530479130 Eh  →  −14.138 kcal/mol  =  −59.154 kJ/mol
```
(qh: −0.021274766714 Eh → **−13.350 kcal/mol**; `amide_final_point_matches_inventory = true`.)

**Difference (sulfonamide − acid) = −14.138089109299 − (−13.325185722012) = −0.812903387287 kcal/mol.** Atoms and charge balance on both sides; the catalyst does not appear in either inventory.

**Driving direction.** Both reactions are product-favoured, driven by breaking the adamantyl C–O bond, forming the new ring and forming water. Because the two net free energies differ by less than 1 kcal/mol — smaller than the expected error of wB97X-D3/def2-SVP + CPCM — the correct statement is that the two substrates are **thermodynamically indistinguishable at this level**, not that the sulfonamide is "slightly more favourable". Any difference in rate must therefore come from the activation barriers.

### 6.2 Local activation energies and the kinetic contrast

| quantity | acid | sulfonamide |
|---|---|---|
| validated local transition states | **2** (TS1_acid, TS2_acid) | **0** |
| local ΔG from the precursor | **+30.588** (qh +31.682, E_scf +34.600) from I_acid; **+5.293 / +8.231** for TS1_acid from the complex / from separated fragments | **not determinable** (no validated TS; metric `amide_local_transition_states_validated` = 0) |
| difference (sulfonamide − acid) | — | **not determinable** (metric `local_barrier_difference_status` = 1 of 2 required) |
| precursor relative to separated fragments | I_acid −30.707 kcal/mol (cyclic oxocarbenium) | I_amide −20.249 kcal/mol |
| capture step ΔG | I_acid → P_acidH_plus **+17.062** | I_amide → P_amideH_plus **−9.740** |
| ladder along the forming bond | NEB path with a maximum at +38.500 (electronic) | no maximum found in the two internally consistent ladder points (−13.120 kcal/mol between 2.5 and 1.8 Å) |

*(In `report/results.json` the two quantities that cannot be expressed as a number are recorded as status metrics with numeric values so that the file satisfies the schema: `amide_local_transition_states_validated` = 0 (count of validated sulfonamide N-capture transition states) and `local_barrier_difference_status` = 1 (number of the two required local activation free energies that could be determined). No barrier value is invented for the sulfonamide.)*

**What the calculations support.** The acid route is forced through a genuine, sizeable saddle point because its cation is captured *intramolecularly from a closed-ring oxocarbenium* through a 1,2-oxygen swap: the OH oxygen must become the ring oxygen while the carbonyl oxygen is expelled and the carbonyl restored. The sulfonamide route has no pre-formed ring, its precursor is **10.46 kcal/mol less well organised** (−20.249 vs −30.707 kcal/mol below the separated fragments), and its capture is **thermodynamically downhill** (−9.740 kcal/mol), with the constrained ladder giving no sign of a maximum along the N–C3 coordinate. On that evidence the sulfonamide N-capture is *less clearly rate-limiting* than the acid ring closure, and the reagent-side of both routes is identical (the electrophile generation is the same chemistry in both).

**What the calculations do not support.** The requested numerical difference of local activation free energies cannot be given, because the sulfonamide value was never determined. The "less clearly rate-limiting" reading rests on an unconverged ladder and on relative well depths, not on a validated sulfonamide transition state; it is a hypothesis, not a result. Note also that the acid branch's overall rate-limiting step is in fact TS1_acid (+35.441 kcal/mol from the reagents), not TS2_acid — so the acid route's kinetic difficulty lies in forming the C–C bond and then re-arranging the oxygen framework, whereas the sulfonamide branch's difficulty, wherever it lies, is not identified at all.

---

## 7. Stereochemistry

The supplied constraints are **ring-face** constraints (`data/README.md`: P_acid centres [4,15], substituents [5,16], ring [2,3,4,15,18], trans; P_amide centres [4,3], substituents [5,2], ring [3,4,15,16,17], trans). The correct test is the sign of each exocyclic substituent's signed distance from the mean plane of the five ring atoms (opposite signs = trans). Evaluated on the computed geometries:

| species | substituent 1 / Å | substituent 2 / Å | assignment |
|---|---|---|---|
| acid Cplx_acid | +0.8731 | −0.0149 | trans |
| acid TS1_acid | −0.1549 | +0.4463 | trans |
| acid I_acid | −1.5499 | +1.4271 | trans |
| acid P_acidH_plus | −1.6226 | +1.5044 | trans |
| **acid P_acid** | **−1.5786** | **+1.5478** | **trans** |
| sulfonamide Cplx_amide | −0.1562 | +0.0693 | trans |
| sulfonamide P_amideH_plus | +0.0482 | −1.8206 | trans |
| **sulfonamide P_amide** | **+0.0506** | **−1.6977** | **trans** |

The trans relationship therefore holds continuously along the whole computed acid path and is retained in the optimised sulfonamide product, matching the supplied constraint. The independent model-manifest checks give the same verdicts on the pre-optimisation geometries (P_acid −0.5608/+0.8565; P_amide +0.0423/−1.7688). **Caveat:** the H–C–C–H torsion is a poor cis/trans proxy for a five-membered ring (the acid product gives 75.8°, which a naive torsion criterion would misread as "not trans"); it is reported only as a secondary descriptor in `outputs/execution_jobs/job_891cad4e58cd4f6fac4e8c02c5157fb6/outputs/stereo_table.csv`. Only the *relative* configuration is established; the absolute configuration is not, because the choice of enantiotopic alkene face is not resolved.

---

## 8. Non-minima and other caveats carried forward

| species | imaginary mode / cm⁻¹ | consequence |
|---|---|---|
| `AdOH2_plus` | −233.78 | the "proton transferred" profile point is an upper bound |
| `S_amide` | −59.71 | the sulfonamide substrate is not a strict minimum; the sulfonamide profile is correspondingly uncertain |
| `P_amideH_plus` | −74.80 | the sulfonamide "protonated pyrrolidine" point is an upper bound |
| `TS1_acid` | −100.03 | **validated** transition state |
| `TS2_acid` | −62.78 | **validated** transition state |

Additional retained caveats: the open sulfonamide encounter complex optimisation (job `job_5ef7e179a2a84928aa030570f22e9276`) and the open sulfonamide carbocation OptFreq (job `job_c975db90bb2d453eba013270e8d13fb6`) both died on the memory limit *after* their optimisations converged, so neither has frequency data; the open acid carbocation optimisation (job `job_fc734fb6356447d09a31331136a1a5f3`) was cancelled after 34 cycles and is not a converged minimum; the direct OptTS for the acid ring closure (job `job_8561dfba3f444bbc891bf9773db03ec7`) did not converge (four imaginary modes) and was superseded by the NEB-TS route.

---

## 9. Where the numbers live

| content | path |
|---|---|
| Per-species energies, charges, multiplicities, mode counts, ZPE, G, qh-G | `outputs/execution_jobs/job_ec6a9ce2a4514e26b23116072054cf14/outputs/species_table.csv` |
| Full thermochemistry report (19 species + both profiles + balanced inventories + consistency checks) | `outputs/execution_jobs/job_ec6a9ce2a4514e26b23116072054cf14/outputs/thermochemistry_report.json` |
| Both profiles, tabulated | `outputs/execution_jobs/job_ec6a9ce2a4514e26b23116072054cf14/outputs/profile_table.csv` |
| All derived metrics with their arithmetic | `outputs/execution_jobs/job_b8c45e5c236f4359b57333d41397801f/outputs/derived_quantities.json` and `.../derived_table.csv` |
| Connectivity/geometry audit (distances, bonds, H counts, atom-index map) | `outputs/execution_jobs/job_48cba76949e9450d991f161d0d26cea8/outputs/geometry_audit.json` |
| Ring-face (cis/trans) analysis | `outputs/execution_jobs/job_8b55b43d4bee42e3a27f2b472bd911dc/outputs/stereochem_table.csv` |
| Torsion descriptors + per-image NEB reaction mode | `outputs/execution_jobs/job_891cad4e58cd4f6fac4e8c02c5157fb6/outputs/stereo_analysis.json` |
| Chemical-numbering map, 88 model checks | `outputs/execution_jobs/job_b71a2703156c4e32ab99b4f54dc22d6c/outputs/model_manifest.json` |
| NEB path of the acid ring closure | `outputs/execution_jobs/job_7e0093f745e34b2ab0db59b378d18b2f/input.NEB.log`, `input_NEB-TS_converged.xyz`, `input_NEB-CI_converged.xyz`, `input_MEP_trj.xyz` |
| Retained ORCA logs (19) | `outputs/thermo_logs/*.log` |
| Retained ORCA decks | `code/orca/<SPECIES>/input.inp` (also `code/orca/NEB_acid_ts2_input.inp`, `code/orca/TS2_acid_nebts_freq/input.inp`) |
| Retained geometries | `code/geometries/*.xyz` (byte-identical to the corresponding jobs' `input.xyz`) |
| Profile definitions | `code/profiles/acid_route_stage1.yaml`, `code/profiles/amide_route_stage1.yaml` |
| Seed-repair diagnostics (sulfonamide) | `outputs/execution_jobs/job_3fe31aa73c224f4d8ad9700f46b12f66/outputs/seed_diagnostics.json` |

---

## 10. Honest summary of what is established and what is not

**Established by the calculations.** The acid mechanism: TfOH → adamantyl cation → separated encounter complex → validated C–C bond-forming saddle point (+5.293 / +8.231 kcal/mol) → cyclic oxocarbenium (30.707 kcal/mol below the separated fragments) → validated 1,2-oxygen-swap saddle point (+30.588 kcal/mol) → protonated trans lactone → neutral trans lactone; the trans relative configuration is maintained along the whole path. The sulfonamide connectivity (N–C3 bond in the product), its trans relative configuration, the connected profile energies, and the fact that its net reaction free energy equals the acid one to within 0.81 kcal/mol.

**Not established.** The sulfonamide local activation free energy, and hence the numerical difference of local activation free energies between the two substrate classes — reported as `null` with the reason rather than estimated. The ladder indication of a downhill N-capture is suggestive only (five of six points unconverged). The sulfonamide "encounter complex" profile point is in fact a cyclised product, and I_amide is a mis-specified intermediate. No complete 1,1/1,2 regioisomer network, no competing-adduct survey, no yield prediction, and no absolute stereochemistry.

**Scope.** All free energies are 293.15 K solution free energies *by computational convention*; the preparative observations were made at unspecified room temperature and are not claimed to be exactly 293.15 K. Single conformers, a continuum solvent and a double-zeta basis mean absolute barriers carry several kcal/mol of method error; the internal *comparison* between the two substrate classes is at least consistently constructed, since both use the same level, continuum, temperature and reference convention.

`validate_output_contract` was run against `submission_schema.json` after these files were written; the structured result is reported in the final response.
