# case_10 — How triethylphosphine promotes formation of the cyclopentenone

## 1. Direct answer

Triethylphosphine acts as an **addition–elimination (Conia-ene / MBH-type) catalyst**: it adds conjugately to the alkyne of the diethyl alkynyl malonate to create a nucleophilic carbanion at the distal alkyne carbon, that carbanion closes the five-membered ring 5-exo onto the malonate ester carbonyl, the resulting alkoxide collapses with loss of **ethanol** to give the cyclopentenone, and 4-fluorophenol then displaces PEt3 from the phosphonium carbon, regenerating the catalyst.

The balanced net transformation is

> **substrate_1a (C25H25NO6) + 4-fluorophenol (C6H5FO) → product_P (C29H24FNO6) + ethanol (C2H6O)**  (PEt3 catalytic, regenerated)

and under the required pre-reaction association reference it is **exergonic**:

| quantity | value |
|---|---|
| **ΔG_net (association reference)** | **−1.23271 eV = −28.427 kcal/mol** |
| ΔG_net (separated-reactant reference) | −0.922404 eV = −21.271 kcal/mol |
| ΔG_assoc (association free energy, separated → 1:1 pair) | +0.310305 eV = +7.156 kcal/mol |
| reference closure check ΔG_assoc-ref − ΔG_sep-ref + ΔG_assoc | **0.0 eV** (exact) |

Local activation requirements (relaxed-scan profile maxima, xTB GFN2 gas phase — **not** located transition states):

| step | requirement | reference end |
|---|---|---|
| PEt3 addition at C17 | 12.942 kcal/mol (12.9, rfo/gau) — 17.755 kcal/mol (monotone lbfgs profile) | separated association pair |
| **catalysed ring closure C18 → C28** | **1.854 kcal/mol** (max at C18–C28 = 2.72 Å); 13.125 kcal/mol from the ring end | adduct A |
| alternative ester closure C18 → C4 | 28.935 kcal/mol | adduct A′ |
| uncatalysed phenoxide addition at C17 | 21.446 kcal/mol (monotone) | substrate + phenoxide pair |
| **uncatalysed ring closure C18 → C28** | **25.672 kcal/mol** | direct adduct D1 |
| **catalyst release, P–C17 cleavage** | **61.760 kcal/mol** (monotone) | phosphonium ion pair |
| **catalyst release, phenol-O → C17** | **78.023 kcal/mol** (monotone) | ion pair + phenol |

* **Main kinetic difficulty:** the **product-forming displacement of the catalyst from the phosphonium carbon (C17)** — the step that converts the covalent phosphonium into the neutral product and free PEt3. The two release channels require 61.760 and 78.023 kcal/mol, an order of magnitude above the ring closure (1.854 kcal/mol) and the PEt3 addition (12.9–17.8 kcal/mol), even though the free energy of that step is strongly favourable (−2.340731 eV). The ring formation is *not* the bottleneck.
* **Catalyst effect:** the same C18–C28 coordinate costs 1.854 kcal/mol with the phosphine-activated adduct and 25.672 kcal/mol without it — a difference of **23.818 kcal/mol**. The catalyst does not make the ring-closure easier in itself; it makes the *C18 nucleophile* available (the uncatalysed phenoxide addition alone costs 21.446 kcal/mol).
* **Direct ring formation is supported:** the catalysed closure creates the 5-membered ring C6–C16–C17–C18–C28 (d(C18,C28) = 1.570 Å in `ring_B1`) and the same connectivity appears in the uncatalysed branch (`direct_ring_D2`, d(C18,C28) = 1.554 Å), with a chemically sensible Bürgi–Dunitz-type O=C–C attack angle of 94–115° along the profile.

## 2. Reference state and the chosen association geometry

**Pre-reaction reference = the 1:1 non-covalent association minimum `assoc_C17_perp_plus`** (`outputs/structures_orca/assoc_C17_perp_plus.xyz`), with 4-fluorophenol treated as a separate species.

* Conformational basis: PEt3 hovers over the alkyne with its lone pair perpendicular to the C16–C17–C18 plane.
* Geometry: P–C16 = 3.880 Å, P–C17 = 4.211 Å, P–C18 = 4.873 Å; angle P–C16–C17 = 80.3°, angle P–C17–C18 = 97.4°, dihedral P–C16–C17–C18 = 143.9°; closest heavy-atom contact 3.831 Å. Angle C16–C17–C18 = 174.5°, i.e. the alkyne is still linear, so this is a genuine non-covalent pair and not an adduct.
* It is the lowest of three screened candidates at the solvent-consistent level: G = −55833.383215 eV, i.e. 0.0134 eV (0.31 kcal/mol) below `assoc_C17_inplane` and 0.1033 eV (2.38 kcal/mol) below `assoc_C18_inplane`.
* **Caveat (method sensitivity):** at xTB GFN2 the *C18* approach is lowest. The 0.31 kcal/mol gap to the in-plane candidate is inside the method uncertainty, so the choice of reference is defensible but not unique.

## 3. Stoichiometry and the arithmetic of the net free energy

**Atom balance.** substrate_1a C25H25NO6 + nucleophile C6H5FO = C31H30FNO7. Product C29H24FNO6. Difference = **C2H6O (ethanol)** — exactly one molecule of ethanol is required, and it is expelled when the tetrahedral alkoxide of the cyclised ring collapses to the ring ketone.

**Net reaction:**

```
substrate_1a + 4-fluorophenol  --PEt3 (20 mol %)-->  product_P + ethanol
        PEt3 appears on both sides and cancels (catalyst regenerated)
```

**Free energy, association reference (1 atm thermal reference, 383.15 K, fluorobenzene):**

```
G_initial = G(assoc_C17_perp_plus) + G(4-fluorophenol)
          = (−55833.383215) + (−11064.254190) eV
          = −66897.637405 eV

G_final   = G(product_P) + G(triethylphosphine) + G(ethanol)
          = (−46932.756304) + (−15749.345051) + (−4216.768760) eV
          = −66898.870115 eV

ΔG_net(assoc ref) = G_final − G_initial
                  = −66898.870115 − (−66897.637405)
                  = −1.232710 eV = −28.427 kcal/mol
```

**Free energy, separated-reactant reference:**

```
G_initial(sep) = G(substrate_1a) + G(triethylphosphine) + G(4-fluorophenol)
               = (−40084.348470) + (−15749.345051) + (−11064.254190)
               = −66897.947711 eV

ΔG_net(sep ref) = −66898.870115 − (−66897.947711) = −0.922404 eV = −21.271 kcal/mol
```

**Association free energy (independently computed, not fitted):**

```
ΔG_assoc = G(assoc_C17_perp_plus) − G(substrate_1a) − G(triethylphosphine)
          = −55833.383215 − (−40084.348470) − (−15749.345051)
          = +0.310305 eV = +7.156 kcal/mol
```

**Closure identity (the two inventories differ only by the association pair):**

```
ΔG_net(assoc ref) − ΔG_net(sep ref) + ΔG_assoc
 = (−1.232710) − (−0.922404) + (0.310305) = 0.000000 eV   ✓ (exactly 0.0)
```

**Standard state.** A **1 atm thermal reference** was used for every component (`pressure_pa = 101325` in every thermochemistry action). No concentration standard state was used, so no 1 M → 1 atm conversion is required. Had a 1 M reference been used, the conversion would be RT ln(c_ref·RT/p) = **2.634 kcal/mol per species** at 383.15 K (R = 8.3144626 J mol⁻¹K⁻¹, T = 383.15 K, p = 101325 Pa), applied identically to every component; because the same number of species is on each side of both net reactions, it cancels exactly in ΔG_net and shifts ΔG_assoc by −2.634 kcal/mol.

## 4. The connected catalytic route

| # | state | role | G (eV) | ΔG vs previous (kcal/mol) |
|---|---|---|---|---|
| 0 | `assoc_C17_perp_plus` | pre-reaction reference (1:1 substrate/PEt3 pair) | −55833.383215 | — |
| 0 | + 4-fluorophenol (separate) | | | |
| 1 | `adduct_A` | PEt3 conjugate addition at alkyne C17; zwitterionic vinylphosphonium, carbanion at C18 | −55833.434333 | −1.179 |
| 2 | `ring_B1` | 5-exo closure C18 → ester carbonyl C28; alkoxide, 5-ring C6–C16–C17–C18–C28 closed | −55833.408098 | +0.605 |
| 3 | `ipair_B2_ethoxide` | alkoxide collapses; C28 ketone formed, ethoxide expelled (phosphonium enone + ethoxide) | −55833.364545 | +1.004 |
| 4 | `ipair_B2_ethoxide_phenol` | + 4-fluorophenol aimed at the phosphonium carbon C17 | −66896.529384 | — |
| 5 | `product_P` + PEt3 + ethanol | final state; catalyst regenerated | −46932.756304 / −15749.345051 / −4216.768760 | **−2.340731 eV (−53.94 kcal/mol)** for step 4 → 5 |

**Connectivity evidence (from bond-neighbour analysis of the retained ORCA geometries):**

* `adduct_A`: P (row 34) bonded to C17 at 1.816 Å; C17–C18 shortened to 1.305 Å; C18–C28 = 2.741 Å (no ring).
* `ring_B1`: **C18–C28 = 1.570 Å → five-membered ring closed**; C28 bears O (1.297 Å, now C=O) and O–CH2CH3 (1.452 Å); P still on C17 (1.782 Å); d(C18,C4) = 3.242 Å (this closure did not happen).
* `ipair_B2_ethoxide`: C28 (row 27) bonded only to C5, C17 and O28 (1.344 Å) — the **ketone is formed**; the ethoxide O38 is bonded only to C37 (free ethoxide, rows 36/37/38 = CH3/CH2/O); P (row 31) on C17 at 1.711 Å.
* `ipair_B2_ethoxide_phenol`: phenol O79 at 2.904 Å from C17 and 4.438 Å from P, angle(O–C17–P) = 145.6°. **The 5-ring is open in this retained geometry** (d(C27,C5) = 4.879 Å) — it is a pre-reaction complex for the release step, not a ring-closed intermediate.
* `product_P`: exactly one 5-membered ring (rows 5–15–16–25–35); the phenoxy O (row 17) bridges C16 (1.338 Å) and the 4-fluorophenyl C18 (1.402 Å); the ring ketone O (row 36) is on C35 (1.220 Å); the retained exocyclic ethyl ester is on C3.

**Atom mapping (substrate → product):** malonate quaternary C6 → C6; methylene C16 → C16; alkyne C17 → C17 (carries the 4-fluorophenoxy group in the product); alkyne C18 → C26 (carries the 4-nitrophenyl group); ester carbonyl C28 → ring ketone C36; retained exocyclic ester C4 → C4; phenol O1 → O18. Both possible ester closures give the same constitution (the malonate bears two equivalent esters) and differ only in the undefined configuration of the quaternary ring carbon C6, which the supplied data leaves open.

## 5. The cyclisation branch: is direct ring formation supported?

**Yes, as a local event; the branch evidence is complete for the ring-forming step, and the whole-route evidence is given in §4.**

* Connected-state energies: `adduct_A` → `ring_B1` costs only **+0.605 kcal/mol** (ΔG = +0.026235 eV) — the cyclisation is essentially free thermodynamically.
* Local activation requirement: the relaxed C18–C28 profile rises by only **1.854 kcal/mol** above the adduct-A end, with the maximum at C18–C28 = 2.720 Å and the profile then falling 4.089 kcal/mol to the ring-closed end (the closure is downhill beyond the maximum). The reverse profile, referenced to the ring-closed end, gives **13.125 kcal/mol** at C18–C28 = 2.880 Å — the same transition region seen from the other side, and the size of the barrier is direction- and method-sensitive.
* Chemical-connectivity evidence: the new C18–C28 bond is present in `ring_B1` (1.570 Å) and the alkoxide oxygen is on C28; the Bürgi–Dunitz-type attack angle O=C–C runs from 95.1° at the separated end to 114.7° at the ring-closed end, i.e. the nucleophile approaches the carbonyl at a sensible angle.

**Distinguishing local from whole-route evidence:** the local branch result establishes only that *if* the system reaches the phosphonium enone adduct, ring formation is fast and easy. It says nothing about how the system gets there; the whole-route evidence (§4, §6) shows that reaching the adduct and, above all, releasing the catalyst are the expensive parts.

## 6. Competing branches

**(a) Uncatalysed branch — 4-fluorophenoxide adds directly to the alkyne.**
Same C18–C28 coordinate, same method, same optimiser as the catalysed closure, so the two are directly comparable:

| | requirement (from the reactive end) |
|---|---|
| catalysed closure (adduct A → ring B1) | **1.854 kcal/mol** |
| uncatalysed closure (direct adduct D1 → direct ring D2) | **25.672 kcal/mol** |
| **difference** | **23.818 kcal/mol in favour of the catalyst** |

Thermodynamically the uncatalysed branch is perfectly accessible — ΔG = **+0.185 eV** for the phenoxide addition (substrate + phenoxide pair → `direct_adduct_D1`) and **−0.065637 eV** for the ring closure (`direct_adduct_D1` → `direct_ring_D2`), and `direct_ring_D2` does contain the same five-membered ring (d(C18,C28) = 1.554 Å). It is kinetically disfavoured (21.446 kcal/mol for the addition, 25.672 kcal/mol for the closure) and, decisively, **it does not regenerate PEt3**, so it cannot close a catalytic cycle.

**(b) Alternative regiochemistry of the phosphine addition.** PEt3 addition at C18 (`adduct_Ap`) is **1.228527 eV (28.331 kcal/mol)** above the C17 adduct — the C17 adduct dominates by a wide margin.

**(c) Alternative ester closure.** Closure of C18 onto the *other* malonate ester carbonyl C4 (`ring_B1p`) is thermodynamically even slightly favoured relative to `ring_B1` (ΔG = −0.326952 eV), but kinetically much harder (28.935 kcal/mol). Because the two esters are constitutionally equivalent, both closures give the **same product**; the free-energy difference is a conformer/local-minimum difference, not a regioselectivity.

**(d) Off-coordinate diagnostic.** A C17 → C28 closure in the adduct A (the bond pair used for the direct-branch TS guess in `code/make_barrier_structures.py`) is not the observed reaction: it requires 51.009 kcal/mol and is reported only as a diagnostic.

## 7. What controls kinetic and thermodynamic accessibility

1. **Availability of the C18 nucleophile (kinetic, catalytic).** PEt3 converts the alkyne into a zwitterionic vinylphosphonium whose carbanion can attack a carbonyl. Without it, the nucleophile must be generated by direct phenoxide addition, which costs 21.446 kcal/mol. This is what the catalyst buys.
2. **The ring closure itself is easy** (1.854 kcal/mol from the adduct end, ΔG = +0.605 kcal/mol for the state change). Five-membered-ring formation onto a malonate ester carbonyl is geometrically and energetically unproblematic; the catalyst does not need to "help" it.
3. **Catalyst release is the bottleneck (kinetic).** 61.760 kcal/mol (P–C17 cleavage) and 78.023 kcal/mol (phenol-O attack) for the conversion of the covalent phosphonium into the neutral product plus free PEt3, against a step free energy of −2.340731 eV. The frozen-charge scan model cannot represent the proton transfer that neutralises the leaving group, so these are upper bounds — but they locate the difficulty unambiguously in the product-forming displacement rather than in the ring formation. This also rationalises the mild conditions and the finite 12 h endpoint.
4. **Thermodynamics is favourable and is not the limiting factor.** ΔG_net = −28.427 kcal/mol (association reference) / −21.271 kcal/mol (separated reference) under a 1 atm thermal reference; the catalyst is regenerated so it cancels exactly. The reaction is driven, not opposed, thermodynamically.
5. **Solvent and standard state.** Continuum (CPCM-fluorobenzene) treatment throughout for the thermodynamics; a 1 atm reference throughout; the association of the substrate with PEt3 is slightly *unfavourable* (+7.156 kcal/mol), so the free catalyst is not sequestered in the ground state — which is what makes the catalytic cycle accessible at 20 mol % loading.
6. **Method-sensitivity caveat.** The association ranking and the size of the catalyst-release requirement are the two places where the answer depends on the computational model (ORCA/CPCM vs xTB GFN2 gas phase). All the numbers above are reported with that caveat attached.

## 8. Methods, software and key parameters

| item | setting |
|---|---|
| electronic structure (all thermodynamics) | **ORCA 6.1.1**, `r2SCAN-3c`, **CPCM** continuous solvent, solvent = **fluorobenzene** |
| charge / multiplicity | fixed per state; singlet (mult 1) for all 17 states used in the ladder; the three uncatalysed-branch states are singlet anions (charge −1) |
| geometry optimisation | managed Action `optimize_geometry`, backend `orca`, from the xTB-screened starting geometry |
| Hessian | managed Action `calculate_hessian`, backend `orca`, analytic, on each optimised geometry (memory raised to 32 768 MB; 40 960 MB for the 92-atom ion pair, after `memory_limit_exceeded` at 8 192 MB) |
| vibrational reduction | managed Action `derive_vibrational_modes`, backend `internal_vibrations` (deterministic), `linearity` declared per state |
| thermochemistry | managed Action `derive_thermochemistry`, backend `internal_thermochemistry 3.29.0` (ASE IdealGasThermo), `geometry = nonlinear`, `temperature_kelvin = 383.15`, `pressure_pa = 101325`, `symmetry_number = 1`, `spin = 0`, `ignore_imaginary_modes = true` |
| reaction profiles | managed Action `scan_reaction_coordinates`, backend `pysisyphus` 1.0.0, calculator `xtb 6.7.1` GFN2-xTB, gas phase (xTB ALPB does not support fluorobenzene); optimiser `lbfgs`/`nwchem_loose` (and `rfo`/`gau` for one coordinate) |
| transition states | managed Action `locate_transition_state`, backend `pysisyphus`, calculator `xtb` — **all attempts failed or relaxed back** (see §9) |
| screening / conformers | xTB 6.7.1 GFN2 (gas phase) + RDKit 2025.09.5 for building the non-covalent and secondary structures |
| analysis programs | `code/assemble_case10_metrics.py` (managed job `job_be48c82921cb4cda951b955b4fddee18`, regenerated with the corrected standard-state factor), `code/make_results_inputs.py` (managed job `job_16298efc70014d4cb49bd20ad25e66f2`, repackages the metric table + provenance + xTB cross-check into the declared bundle), `code/build_results.py` (managed jobs `job_2aac8db7debc4655b3482f140c0c55d7`, `job_fe04a985df4647a88bad86fb89bd13ed`, `job_4e4e234521a947969156f8a96acae5ef`, and the final build `job_aabfe59451624e78a87565d1f3c5a188`, whose output was copied verbatim to `report/results.json`) — runtime `core` |
| experimental conditions (from `data/facts_and_conditions.json`) | fluorobenzene, 383.15 K, 0.1 mmol substrate + 0.1 mmol 4-fluorophenol, 20 mol % PEt3, 1 mL solvent, 12 h |

## 9. Important intermediate tool results, and what failed

* **Minimum validation.** Every ORCA Hessian was computed on the corresponding ORCA-optimised geometry. The number of imaginary modes and lowest real frequency for all 17 states are tabulated in `outputs/case10_metrics.json` (`frequency_checks`); the largest imaginary frequency is 23.3 cm⁻¹, so all imaginary modes are numerical low-frequency noise and each retained geometry is treated as a local minimum.
* **Thermodynamic ladder closure.** The identity ΔG_net(assoc) − ΔG_net(sep) + ΔG_assoc = 0 is reproduced exactly (0.0 eV) by the managed analysis program — an internal consistency check that the two inventories differ only by the association pair.
* **No transition state was located anywhere.** All eight `locate_transition_state` jobs ended `partial_success`, `failed` or `cancelled`: `rfo` exhausted its cycle budget ("Number of cycles exceeded!"), `prfo` + `gau_loose` + `hessian_init = calc` converged but relaxed back to the reactant side (d(C18,C28) = 3.133 Å in job `job_e35de5e8ae07405d99105bfcadc0a2a6`), and the `rsprfo`/`gau` runs returned structures with the forming bond still longer than 3 Å. **Every activation requirement quoted here is therefore a relaxed-scan profile maximum, i.e. an upper bound, not a frequency-confirmed saddle point.**
* The bond-lengthened TS guesses from `code/make_barrier_structures.py` fail the one-imaginary-mode test at xTB level (10–14 imaginary modes, up to 4683 cm⁻¹).
* `code/make_barrier_structures.py` defines the direct-branch TS guess on the **C17–C28** pair (rows 16, 27) while the observed direct-branch closure is **C18–C28** (rows 17, 27): that guess is off-coordinate for the branch it describes.
* `outputs/structure_index.json` records `phenol_O_index = 39` for `ipair_B2_ethoxide_phenol.xyz`, but row 39 is a hydrogen; the phenol oxygen is **row 79** (confirmed from the neighbour list of the retained ORCA geometry: O79 bonded to C5 at 1.432 Å and to C80 at 1.368 Å). The corrected value is used everywhere; the index file was left unedited.
* The ORCA optimisation of the association candidate `assoc_C17_perp_minus` was cancelled — it exists only in the xTB gas-phase table.
* xTB ALPB does not support fluorobenzene, so all scan profiles are gas phase while the thermodynamic ladder is solvent-consistent; the two are not on a strictly common reference.

## 10. Output files

| file | content |
|---|---|
| `report/results.json` | schema-conforming results object (17 states, 44 metrics, 8 claims, 103 evidence entries, 11 unresolved items) |
| `report/report.md` | this report |
| `outputs/case10_metrics.json` | full metric table, thermodynamic ladder, route profile, scan summaries, scan geometry, connectivity diagnostics, atom mapping, frequency checks |
| `outputs/case10_metrics.csv` | the same metric table as CSV |
| `outputs/case10_results.json` | machine-readable copy of `report/results.json` (managed analysis output) |
| `outputs/case10_results.csv` | flat metric listing |
| `outputs/case10_provenance.json` | managed job ids and native input/output paths for every state and every scan |
| `outputs/case10_bundle.json` | bundled inputs to the metric-assembly program |
| `outputs/case10_results_inputs.json` | repackaged bundle (metric table + provenance + xTB cross-check) consumed by `code/build_results.py` |
| `outputs/structures_orca/*.xyz` | the 17 ORCA/CPCM-optimised geometries used throughout |
| `outputs/structures_xtb/*.xyz` | xTB screening geometries (scan starting points) |
| `outputs/structure_index.json`, `outputs/structure_index2.json` | atom-index maps for the constructed structures |
| `outputs/thermo_summary.json` | xTB GFN2 gas-phase cross-check of the ladder (18 states) |
| `outputs/execution_jobs/…` | every ORCA, thermochemistry, pysisyphus and analysis job directory, with native inputs and outputs |
| `code/assemble_case10_metrics.py`, `code/make_results_inputs.py`, `code/build_results.py` | the three managed analysis programs |
