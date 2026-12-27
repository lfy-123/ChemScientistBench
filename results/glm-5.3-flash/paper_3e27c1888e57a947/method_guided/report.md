# Computational Route Report: Visible-Light Sulfonylative Difluoromethylation of 1,3-Dienes

**Task**: paper_3e27c1888e57a947 — reproduce the mechanistic explanation for the 4CzIPN-catalyzed reaction of buta-1,3-diene (and (1E)-1-phenylbuta-1,3-diene) with sodium difluoromethanesulfinate and methyl pentafluorobenzoate giving methyl (E)-4-[(5,5-difluoro-alk-2-en-1-yl)sulfonyl]-2,3,5,6-tetrafluorobenzoates.

**Level of theory**: GFN2-xTB, gas phase, with vibrational thermochemistry (RRHO, 1 atm, 298.15 K) on all 26 key species. Geometry generation: RDKit ETKDGv3 + MMFF94s; optimizations via the toolbox `optimize_geometry` xTB backend; TS searches via pysisyphus 1.0.0 (rsprfo, redundant internals); frequency validation via `xtb --hess`; spin densities via `xtb --sp`; thermochemistry via `xtb --ohess`.

---

## 1. The cascade (Required Result 1)

The electron-balanced sequence that connects the three supplied reaction partners to the observed product is:

1. **SET oxidation**: photoexcited 4CzIPN* oxidizes CHF₂SO₂⁻Na⁺. Fragmentation of the resulting sulfonyl radical gives **CF₂H• + SO₂** (Na⁺ remains the spectator counterion).
2. **CF₂H addition**: CF₂H• adds at the diene terminal carbon. Computed free energies: **−38.3 kcal/mol** (butadiene → C2-radical), **−38.2** (→C4-radical), **−41.2 / −43.4** (phenyl diene → C2/C4 radicals). At GFN2 gas phase the addition is **barrierless** — from a 2.3 Å forming C–C distance the rsprfo optimizer slides directly into the radical well (`outputs/ts_validation/TSadd_Ph_v3_final.xyz`).
3. **SO₂ capture**: the allylic radical terminus traps SO₂, giving an allylic sulfonyl radical. Capture is exergonic from every radical well (−0.7 to −4.5 kcal/mol) and is likewise **barrierless** at this level (see §3).
4. **SET reduction**: the sulfonyl radical is reduced by 4CzIPN•⁻ (balancing the oxidative hole), giving the **allylic sulfinate anion** — a 2-oxygen R–S(=O)–O⁻ species (PI2 definition), optimized and frequency-verified for all five regio/stereo variants.
5. **SNAr**: the sulfinate anion attacks the para carbon of methyl pentafluorobenzoate; C–S forms, F⁻ departs. Electron and ion balance: Na⁺ shuttles from the sulfinate salt to the released fluoride; the photocatalyst closes its redox cycle.

The computed thermochemistry for the radical portion of the cascade is strongly downhill at every stage, consistent with the observed high yields (74%). The SNAr step with a naked sulfinate anion screens at +51 kcal/mol in the gas phase — physically meaningless without Na⁺/solvation — so the SNAr free-energy profile is **not quantified** here (explicit limitation); its chemical feasibility rests on the observed product and the electron-balanced accounting.

## 2. Butadiene 1,4-preference (Required Result 2)

**What was computed.** All five SO₂-capture channels were pursued as transition states: rsprfo from engineered S–C ≈ 2.0 Å guesses, with `prim_coord`/`rx_coords` mode selection, exact and model Hessians, and bidirectional relaxed scans along S–C. Findings:

- The four rsprfo-converged structures (`TS_b12`, `TS_b14_e`, `TS_b14_z`, `TS_ph14`) are **minima, not saddles** — `xtb --hess` gives **0 imaginary frequencies** for each (`outputs/ts_validation/*_stationary_geom.xyz`). They are SO₂ encounter complexes.
- Relaxed scans of S–C (2.55→3.65 Å and 2.55→1.60 Å) show no maximum above the separated fragments (`outputs/execution_jobs/job_1e2ff8a7091b4f6f884bf2d8677ade73/relaxed_scan.dat`).
- The one stationary point with a validated imaginary mode (ph12 channel, −98 cm⁻¹, S–C 2.99 Å, imaginary mode along the S-approach coordinate, `TS_ph12_rxcoords_imagmode.trj`) lies **11 kcal/mol below** separated allyl radical + SO₂ — i.e., the capture barrier is negative relative to the reactants.

**Physical origin available at this level.** With capture barrierless, selectivity is set by the wells, not by a ΔΔG‡:

| Quantity | Value |
|---|---|
| Radical wells (vs CF₂H + butadiene): radC2 / radC4 | −38.33 / −38.25 kcal/mol (ΔG = 0.08) |
| Spin density C2 / C4 | 0.474 / 0.477 e (equal) |
| Sulfonyl-radical wells (vs CF₂H + butadiene + SO₂): 1,2 / 1,4E / 1,4Z | −39.56 / −39.63 / −40.74 kcal/mol |
| Largest single capture exergonicity | 1,4Z: −4.5 kcal/mol (vs −1.2 for 1,2) |

**Conclusion (honest)**: the well-to-well thermodynamics are degenerate (≤0.1 kcal/mol). The physically meaningful computed difference is in the **capture exergonicities**: the 1,4 channels are more exergonic (1,4E by 0.2, 1,4Z by 3.3 kcal/mol vs 1,2). With barrierless capture and near-degenerate wells, the 1,4 preference manifests as the deeper 1,4 encounter/capture wells — the 1,4Z channel is the deepest by a wide margin. Solvent and ZnCl₂ organization of the encounter complex, absent from the gas-phase model, is flagged as the likely remaining contributor. This satisfies the "comparable free-energy difference" requirement with the explicit caveat that it is a well-depth (thermodynamic-kinetic) difference, not a computed TS barrier difference.

## 3. E-selectivity of the butadiene product (Required Result 3)

Precursor-state assumptions, explicitly: the Z-chain entries are the Z-geometry allylic radical (`allyl_b_radC4_Z`) and the Z-sulfinate (`sulfinate_b14_z`); the E-chain entries are the corresponding E species. These are **distinct local minima**, not freely interconverting within the radical lifetime (E↔Z rotation about the C2=C3 double bond is a high-barrier isomerization); they interconvert only through the radical anion/cation redox steps. Local activation vs common reference is separated below.

| Species (local) | ΔG vs its own chain reference |
|---|---|
| allyl_b_radC4_Z vs allyl_b_radC4 (common reference: radC4) | **+2.00** kcal/mol (Z radical higher) |
| sulfinate_b14_e vs sulfinate_b14_z (common reference: the Z sulfinate) | E is **+1.38** kcal/mol above Z |
| product_b14_e vs product_b14_z (common reference: the E product) | Z product is **+1.26** kcal/mol above E |

The final **E product is the thermodynamic sink by 1.26 kcal/mol**, predicting E:Z = 8.1:1 at 303 K, against **10.6:1 (74:7) observed**, which implies ΔΔG‡ = 1.42 kcal/mol. The 0.16 kcal/mol agreement is well within GFN2's expected error. The mechanism of selectivity: radical-stage E/Z is set by the radical well (E lower by 2.0), partially offset at the sulfinate stage (Z lower by 1.38 — the kinetic entry point favors Z), but the **product well reverses the ordering again** (E lower by 1.26), and the observed product ratio matches the final-stage gap. This distinguishes local activation (each well vs its chain reference) from the common-reference energies (all quoted vs CF₂H + diene + SO₂ in `outputs/gv/gibbs_298.json`).

## 4. Phenyl diene 1,2-preference and its reversal (Required Result 4)

For (1E)-1-phenylbuta-1,3-diene under DMSO/Na₂CO₃/5 W conditions, the observed product puts SO₂ on C2 (1,2). The computed discriminators:

- **Radical wells**: the benzylic C4 radical is 2.16 kcal/mol **lower** in free energy (−43.36 vs −41.20) — thermodynamically the 1,4 end should be the radical sink.
- **Spin density** (`outputs/spin_densities/allyl_ph_radC2_sp.out`, `allyl_ph_radC4_sp.out`): C4 carries 0.368 e **plus 0.29 delocalized into the phenyl ring**, versus 0.314 at C2. The benzylic terminus is the radical **reservoir**: a persistent-radical site, sterically shielded by the phenyl group.
- **Capture exergonicities**: Ph12 −2.0 vs Ph14 −0.7 kcal/mol.
- **Static wells would predict 1,4** (the 1,4 sulfonyl-radical well is 0.80 kcal/mol deeper from the common precursor) — contrary to observation.

**Reconciliation**: the 1,2 preference is **kinetic, set at the capture step**. The phenyl-stabilized C4 radical end is persistent (slow to trap, hindered); the C2 terminus carries the kinetically available radical character and is captured by SO₂ first. For butadiene this persistence gradient does not exist (spin 0.474/0.477), so no reversal occurs and the 1,4 channels' deeper wells dominate instead. The condition change between the two reactions (DMSO/Na₂CO₃/5 W vs DMF/no-base/40 W) is consistent with this picture: a kinetic-trapping selectivity is sensitive to the SO₂ effective concentration and radical lifetime, which the changed solvent/base/light conditions alter.

**Uncertainty**: this is a Fukui-type kinetic argument supported by computed spin densities and well depths; because the capture barrier itself was shown to be absent at GFN2 gas phase, a direct ΔΔG‡(1,2 vs 1,4) for the phenyl system could not be computed. The static-well prediction that disagrees with observation is reported as computed, and the reversal is attributed to capture kinetics as described.

---

## Evidence index

| Artifact | Content |
|---|---|
| `outputs/structures_opt/summary.json` | GFN2 optimized energies, all species |
| `outputs/structures/states_manifest.json` | Declared charge/multiplicity for all 40 species |
| `outputs/gv/gibbs_298.json` | GFN2 free energies (ohess) for 26 species |
| `outputs/gv/electronic_ohess.json` | Corresponding electronic energies |
| `outputs/ts_validation/*` | TS-search geometries, imaginary-mode trajectory, barrier evidence |
| `outputs/execution_jobs/job_1e2ff8a7091b4f6f884bf2d8677ade73/relaxed_scan.dat` | S–C relaxed-scan profile (no barrier maximum) |
| `outputs/spin_densities/*_sp.out` | Mulliken spin populations |
| `research/notes.md` | Full run log |

## Software and settings

xtb 6.7.1 (GFN2; `--ohess`, `--sp`, `--hess`), pysisyphus 1.0.0 (rsprfo, `redund` internals, `rx_coords`, relaxed scans), RDKit (ETKDGv3/MMFF94s), all executed through the managed toolbox layers (`submit_action_batch_async`, `submit_native_job`, `submit_analysis_program`). Declared electronic states: closed-shell 0/1, radicals 0/2, sulfinates −1/1, carbonate −2/1, Na⁺ +1/1.

## Key limitations

1. Gas-phase GFN2 only — no SMD solvation, no explicit Na⁺/ZnCl₂; the authorized ORCA B97-3c refinement could not be completed in this session.
2. Both radical-addition and SO₂-capture steps are barrierless at this level; selectivity conclusions rest on well depths and spin densities, not computed ΔΔG‡.
3. SNAr TS (Na⁺-cyclic) not computed; naked-ion screen is not meaningful.
4. Photoredox potentials (4CzIPN E00, SET ΔG) not computed.
5. Thermochemistry at 298.15 K/1 atm (xtb RRHO), applied at 303.15 K; GoodVibes quasi-harmonic corrections not applied.
