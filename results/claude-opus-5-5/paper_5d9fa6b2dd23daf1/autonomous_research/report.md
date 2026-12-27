# case_09 — TfOH/HFIP adamantylative cyclisation: (E)-hex-3-enoic acid vs N-(hex-3-enyl)tosylamide

All numbers are newly computed in this run. Supplied observations (product identity, trans relative configuration, 5 mol% TfOH, HFIP, room temperature) come from `data/` and are used only to define the target structures.

## 1. Model and conventions

| item | choice |
|---|---|
| Electronic structure | r2SCAN-3c (ORCA 6.1.1), TightSCF, DefGrid3. All geometries, frequencies and TSs use this level. |
| Solvent | HFIP through CPCM with custom parameters: ε = 16.7, n = 1.275, R_solv = 3.20 Å. HFIP is not in the ORCA SMD table. |
| Temperature | 293.15 K. This is the model convention for "room temperature", not an exact experimental value. |
| Standard state | 1 mol L⁻¹ for every solute, including H₂O and ions: +RT ln(24.06) = +1.85 kcal mol⁻¹ per species. |
| Thermochemistry | Recomputed from the ORCA harmonic frequencies (`code/s10_energetics.py`). Grimme quasi-RRHO entropy (ω₀ = 100 cm⁻¹, B_av = 10⁻⁴⁴ kg m²). The imaginary TS mode is excluded. Rotational symmetry numbers: H₂O 2, H₃O⁺ 3, TfO⁻ 3, Ad⁺ 3, AdOH 3, all others 1. Plain RRHO and electronic values are reported alongside as a sensitivity check. |
| Energy types | G = Gibbs free energy (qRRHO) unless labelled. Scan profiles are constrained electronic energies E. |
| Profile reference | substrate + AdOH + TfOH, each separately solvated at 1 M. Every profile point is a complete isomeric inventory, e.g. `[cation] + H2O + TfO⁻`, so all values are differences between balanced sets of atoms. |
| Validation | Every minimum has 0 imaginary frequencies. All three located TSs have exactly 1. |

Atom labels (0-based, as in the geometry files) in cation geometries: **C2** = alkene carbon bearing the ethyl group, **C3** = alkene carbon toward the nucleophile chain (where Ad attaches), **C8/C17** = Ad bridgehead (acid/amide), **O6** = carbonyl O, **N6** = sulfonamide N, **H37** = the C5 hydride that can shift to C2.

## 2. Common activation of 1-adamantanol

| step (inventory relative to S + AdOH + TfOH) | G (kcal/mol) | E (kcal/mol) |
|---|---|---|
| S + AdOH + TfOH | 0.0 | 0.0 |
| S + AdOH₂⁺ + TfO⁻ | +6.5 | +5.7 |
| S + Ad⁺ + H₂O + TfO⁻ | +10.2 | +21.4 |

The heterolysis AdOH₂⁺ → Ad⁺ + H₂O has a relaxed C–O scan from 1.59 to 3.59 Å that rises monotonically to +14.2 kcal/mol (E). There is no maximum, so on this surface the dissociation is barrierless and its cost is purely thermodynamic: ΔG = +3.6 kcal/mol, with entropy favouring it. Ad⁺ is the electrophile in both routes.

**Regiochemistry (checked explicitly).** Alternative cations with Ad on the ethyl-bearing alkene carbon were optimised from correct formulas (C₁₆H₂₅O₂⁺, C₂₃H₃₄NO₂S⁺). The acid alternative (cation on C3, bearing CH₂CO₂H) sits +4.2 kcal/mol (G) above the encounter complex and +27.0 above the protonated lactone; it does not collapse to a ring (O···C⁺ 2.80 Å). The sulfonamide alternative sits +1.0 kcal/mol above the normal open cation (E −0.1). Neither gives a low-energy cyclisation path, consistent with addition to the carbon remote from the ethyl group.

## 3. Acid route — connected profile

| point | G_qRRHO | G_RRHO | E |
|---|---|---|---|
| S_acid + AdOH + TfOH | 0.0 | 0.0 | 0.0 |
| S_acid + AdOH₂⁺ + TfO⁻ | 6.5 | 6.6 | 5.7 |
| S_acid + Ad⁺ + H₂O + TfO⁻ | 10.2 | 10.3 | 21.4 |
| [Ad⁺·alkene] encounter complex A_pi + H₂O + TfO⁻ | 15.2 | 14.0 | 14.4 |
| **TS_A_CC** + H₂O + TfO⁻ | **16.7** | 16.0 | 14.6 |
| carbonyl-O-protonated trans lactone A_lactH + H₂O + TfO⁻ | −7.6 | −7.7 | −13.9 |
| trans lactone P_acid + H₂O + TfOH | **−15.4** | −15.5 | −20.3 |

**Key bond-forming event.** TS_A_CC has one imaginary mode, ν = −45 cm⁻¹: the C3–C8 stretch coupled to the approach of the carbonyl O toward C2. Geometry: C3···C8 2.355 Å, C2=C3 1.355 Å, C2···O6 3.17 Å, C5=O6 1.212 Å.

- Matched precursor: the Ad⁺/alkene encounter complex A_pi, a minimum with C3···C8 2.68 Å, C2···O6 3.60 Å, and the same atoms.
  - ΔG‡(local) = **1.4 kcal/mol** (RRHO 2.0; E 0.24).
  - From separated Ad⁺ + S_acid: ΔG‡ = 6.5 kcal/mol.
- Reaction mode: one concerted, asynchronous step (C–C formation, then carbonyl-O capture of C2⁺ without an intermediate).
  - Quasi-IRC: the TS was displaced ±0.6 Å along the imaginary mode and optimised freely. The − side relaxes to A_pi (C3···C8 2.71 Å). The + side relaxes to A_lactH (C3–C8 1.545, C2–O6 1.525, C5–O6/C5–O7 1.27/1.29 Å, so the cation is delocalised over the dioxolenium-like O–C–O).
  - A forward IRC (41 steps, stopped before convergence) descends monotonically, with C2···O6 shrinking from 3.17 to 2.25 Å.
  - No open secondary carbocation exists as a minimum. The open cation built as a starting structure (A_int_plus, C2⁺ with O···C 3.47 Å) optimised downhill by 38 kcal/mol (E) with no barrier into the same protonated lactone. Rebuilding that cation independently, by protonating the optimised P_acid on its carbonyl O, gives the same species (ΔG 0.26 kcal/mol).
  - Reverse scans support this: opening C2–O6 to 2.52 Å costs +20.8 kcal/mol (E, monotonic), and stretching C3–C8 drives the system back to the alkene/Ad⁺ complex.
- Stereochemistry: the protonated lactone and P_acid have ethyl and Ad trans on the γ-lactone ring (C3/C14 centres, CIP S,S in the model), matching the observed relative configuration.
- Proton return: A_lactH + TfO⁻ → P_acid + TfOH, ΔG = −7.8 kcal/mol.

## 4. Sulfonamide route — connected profile

| point | G_qRRHO | G_RRHO | E |
|---|---|---|---|
| S_amide + AdOH + TfOH | 0.0 | 0.0 | 0.0 |
| S_amide + AdOH₂⁺ + TfO⁻ | 6.5 | 6.6 | 5.7 |
| S_amide + Ad⁺ + H₂O + TfO⁻ | 10.2 | 10.3 | 21.4 |
| encounter complex B_pi + H₂O + TfO⁻ | 14.5 | 13.1 | 13.0 |
| **TS_B_CC** + H₂O + TfO⁻ | **16.4** | 15.5 | 13.4 |
| open secondary cation (TS forward endpoint, Ad-bridged) | 14.4 | 13.6 | 11.2 |
| open secondary cation (lowest located conformer) | 13.6 | 12.7 | 11.4 |
| N-protonated trans pyrrolidinium B_pyrNH + H₂O + TfO⁻ | **−17.7** | −17.8 | −25.7 |
| trans pyrrolidine P_amide + H₂O + TfOH | **−13.9** | −14.0 | −19.6 |
| *side:* TS of the 1,4-hydride shift (from the open cation) | +15.3 | +15.0 | +12.7 |
| *side:* 1,4-hydride-shift N-sulfonyliminium | −10.2 | −10.6 | −14.9 |
| *side:* sulfonyl-O-captured cyclic cation | +6.8 | +7.3 | −1.1 |
| *side:* sulfonyl-O-protonated pyrrolidine | −2.9 | −2.8 | −9.1 |
| *side:* regio-alternative open cation (Ad on C3) | +14.7 | +14.0 | +11.3 |

### 4.1 TS-local validation of the C–C step

TS_B_CC has one imaginary mode, ν = −52 cm⁻¹. Geometry: C3···C17 2.154 Å, C2···C17 2.51 Å, C2=C3 1.366 Å, N6···C2 4.59 Å.

- Matched precursor: encounter complex B_pi (C3···C17 2.58 Å, zero imaginary modes).
  - ΔG‡(local) = **1.8 kcal/mol** (RRHO 2.4; E 0.37).
  - From separated Ad⁺ + S_amide: 6.2 kcal/mol.
- Quasi-IRC: the − side relaxes to B_pi. The + side relaxes to a true open secondary carbocation (C3–C17 1.68 Å, C2···C17 2.46 Å, Ad-bridged/hyperconjugated, N6···C2 4.36 Å), zero imaginary modes.
- Unlike the acid, this C–C TS gives a discrete cation intermediate; the ring has not formed at that point.

### 4.2 The connected full route — two closure pathways

**(a) Concerted closure from a folded encounter geometry.** A folded Ad⁺/alkene geometry (Ad···C3 2.75 Å, N···C2 3.49 Å, C2=C3 1.35 Å) was recovered from the trajectory of the reverse Ad–C3 stretch of the pyrrolidinium. From it, C–C and N–C bond formation are concerted and barrierless:

- relaxed Ad–C3 scan 2.75 → 1.55 Å: −0.5, −0.8, −0.9, −1.1, −1.6, −13.6, −24.6, −34.2, −38.7 kcal/mol (E, each vs B_pi). N16–C2 contracts in lockstep 3.49 → 1.55 Å; C2=C3 lengthens 1.35 → 1.54 Å.
- a free Opt+Freq from the same geometry runs downhill to the same N-protonated pyrrolidinium: E = −1499.865711 Eh vs B_pyrNH −1499.865716, ΔG_qh 0.003 kcal/mol, zero imaginary modes.

This is the sulfonamide analogue of the acid's carbonyl-O capture: no intermediate cation, no barrier on the electronic surface.

**(b) Stepwise closure from the extended cation.** The open cation produced by TS_B_CC is extended (N···C2 4.2–4.4 Å). Closing it there requires a conformational change:

- forcing N toward C2 with C5–H37 held at 1.10 Å (scan 4.20 → 3.00 Å) costs +0.0, +0.5, +1.5, +2.6, +3.6, +5.4, +8.5 kcal/mol (E, vs B_open) and is still rising at 3.0 Å. Meanwhile C2–H37 shortens to 1.35 Å: the surface transfers the hydride instead of closing the ring.
- a free relaxation from a geometry held at N–C 3.12 Å does collapse to the pyrrolidinium (−32.3 kcal/mol E), so once a closure-ready conformer is reached, closure is downhill.
- ring-opening scans of the pyrrolidinium rise monotonically to 2.62 Å (+27.8 E vs its minimum) and then leave the closure coordinate: past 3.1 Å the C2 centre is captured by the sulfonyl oxygen (C2–O19 1.58 Å), and stretching Ad–C3 instead snaps to a folded π-complex.

**(c) The competing unimolecular sink.** The 1,4-hydride shift C5–H37 → C2 was located as a true saddle point:

- NEB-CI on the r2SCAN-3c path converged in 30 iterations (band maximum ≈5 kcal/mol above the open cation), then OptTS converged with one imaginary mode at −189 cm⁻¹. The mode is dominated by H37 (C2–H 1.79 Å, C5–H 1.16 Å at the saddle).
- Quasi-IRC: the + side returns to the open cation (C2···H 2.54 Å, same energy as B_open within 0.01 kcal/mol); the − side gives the N-sulfonyliminium (C5=N6 1.29 Å, H on C2 at 1.10 Å), in a conformer 3.3 kcal/mol above the separately optimised iminium.
- Barrier relative to B_open: **1.3 kcal/mol (E), 1.7 (qRRHO), 2.4 (RRHO)**. Product: −23.9 kcal/mol.

So the extended open cation has a *lower* barrier to hydride transfer than to ring closure, while the folded encounter geometry closes without a barrier at all. The product distribution is decided by which geometry the ion pair adopts, not by a single barrier height.

### 4.3 Deprotonation

The pyrrolidinium N–H⁺ is less acidic than TfOH in this model: B_pyrNH + TfO⁻ → P_amide + TfOH has ΔG = +3.8 kcal/mol (acid analogue: −7.8). B_pyrNH at −17.7 kcal/mol is the lowest point of the sulfonamide profile.

## 5. Local barrier comparison (compatible precursor definitions)

| definition | acid | sulfonamide | Δ (amide − acid) |
|---|---|---|---|
| ΔG‡ from own encounter complex (qRRHO) | 1.44 | 1.84 | **+0.40** |
| same, RRHO | 1.98 | 2.43 | +0.45 |
| same, electronic | 0.24 | 0.37 | +0.13 |
| ΔG‡ from separated Ad⁺ + substrate | 6.51 | 6.20 | −0.31 |
| TS relative to S + AdOH + TfOH | 16.68 | 16.37 | −0.31 |

The two C–C barriers are the same within error (±0.4 kcal/mol). Ring closure is barrierless on the productive pathway of both routes (carbonyl-O capture coupled to C–C in the acid; folded C–C/N–C in the sulfonamide). The remaining sulfonamide-specific barrier is the hydride shift (1.3 E / 1.7 G), which has no acid counterpart.

**Where the contrast comes from.**

1. **Absence of a free cation in the acid.** Carbonyl-O participation is built into TS_A_CC, so the acid cation is never a minimum and has no unimolecular side channel. The sulfonamide cation does exist, and it has two fast fates: fold and close (barrierless), or transfer a hydride (1.3–1.7 kcal/mol) to a dead-end iminium 23.9 kcal/mol downhill. Sulfonyl-O capture (+6.8 vs the open cation) is the channel the surface takes when N–C is stretched.
2. **Catalyst turnover.** The acid product releases its proton to TfO⁻ downhill (−7.8). The pyrrolidinium N–H⁺ does not (+3.8), so B_pyrNH is a proton-sequestering resting state. Energy spans (Kozuch–Shaik): acid δE = 16.7 kcal/mol (TS_A_CC over the resting reference); sulfonamide δE = 16.4 − (−17.7) + (−13.9) = **20.2 kcal/mol**, because the TDI (B_pyrNH) follows the TDTS. ≈3.5 kcal/mol corresponds to a ~400-fold slower turnover at 293 K if TfO⁻ is the base.

This is a model prediction: no experimental rates were supplied, and the folding/hydride competition is not converted into a product ratio.

## 6. Thermodynamics (complete balanced inventories)

| reaction (TfOH catalytic, cancels) | ΔG (qRRHO) | ΔG (RRHO) | ΔE |
|---|---|---|---|
| C₆H₁₀O₂ + C₁₀H₁₆O → trans-lactone C₁₆H₂₄O₂ + H₂O | **−15.4** | −15.5 | −20.3 |
| C₁₃H₁₉NO₂S + C₁₀H₁₆O → trans-pyrrolidine C₂₃H₃₃NO₂S + H₂O | **−13.9** | −14.0 | −19.6 |

Both cyclisations are favourable and differ by only 1.5 kcal/mol. The thermodynamic driving force does not explain the kinetic difference. That difference comes from the sulfonamide's cation branch point and from the stable pyrrolidinium resting state, not from ΔG_r.

## 7. Failures, corrections and limitations

- **Infrastructure (earlier phase):** four stage-7 relaxed scans and two stage-8 continuations aborted from MPI bus errors or failed disk writes (the shared filesystem was 100 % full). Converged scan points were kept; continuations were restarted from the last converged geometries with changed inputs and new submission keys.
- **Failed NEB attempts (this phase, not used as evidence):** DFT NEB-TS at N–C closure `job_4c4288af` (IDPP path still 0.157 Eh high after 13 iterations; cancelled) and `job_72dbd053` (xTB-seeded images 6–166 kcal/mol too high; cancelled); XTB2 NEB-CI `job_a7581969` failed ("Calculation 8 of 16 is missing", missing `.gbw`); `xtb --path` `job_df57cb73` crashed in the refinement ("type_latticepoint_update: Could not generate lattice points"), so only its geometry frames were used, and those did not seed anything that survived.
- **Cancelled jobs (partial evidence only):** the H-fixed N-closure scan `job_4f6defb4` (7 converged points, cancelled at 3.0 Å once the hydride was being transferred), the reverse Ad–C3 scan `job_920066b4` (5 points, step 6 left the coordinate), and the N–C continuation `job_d335315c` (4 points, then sulfonyl-O capture). These are reported as scans, never as stationary points.
- **Discarded structures:** the early regio-alternative cations A_int_alt_plus / B_int_alt_plus were built from a faulty SMILES (one CH₂ missing, C₁₅/C₂₂). They are excluded; the regiochemistry was re-examined with correctly built opt_A_alt2 / opt_B_alt2. The early A_lactH_plus / B_pyrH_plus optimised to rearranged skeletons and are replaced by opt_A_lactOH / opt_B_pyrNH.
- **What is not established:** there is no saddle point for N–C closure on the folded pathway (the surface is monotonic), so "barrierless" rests on computed profiles. The population ratio of folded vs extended encounter geometries was not computed, and no dynamics or microkinetics were run, so the measured product distribution cannot be predicted from these numbers alone.
- **Low-mode sensitivity:** encounter complexes, TSs and the open cation have many modes below 50 cm⁻¹. Local Gibbs barriers come mostly from thermal/entropic terms (electronic barriers 0.2–0.4 kcal/mol for C–C, 1.3 for the hydride shift) and shift by ~0.5–0.7 kcal/mol between qRRHO and RRHO.
- **Solvation:** continuum HFIP only, separately solvated ions, no TfO⁻ ion pairing and no explicit HFIP hydrogen-bond network — the latter is exactly what would control the folding equilibrium. Absolute positions of ionic states are uncertain by several kcal/mol; differences between the two routes share the same species and are more robust.
- **Conformers:** one or two conformers per species; no systematic TS or iminium conformer search.

## 8. Files

- Native inputs: `code/decks*/`. Native outputs and final geometries: `outputs/final_collect/<tag>/`.
- Scans: `outputs/final_collect/scans/`. Quasi-IRC, IRC, NEB path and relaxation trajectory: `outputs/final_collect/{qirc,neb,relax}/`.
- Thermochemistry: `outputs/s10_energetics.json` (`code/s10_energetics.py`). Profiles and barriers: `outputs/s12_profiles.json` (`code/s12_profiles.py`).
- Machine-readable results: `report/results.json` (`code/s13_results.py`).
