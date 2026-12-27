# Molecular account of the emission responses of 5-methoxyflavone in solution and PVA films

## Direct answer

The computations support a three-part molecular account:

1. **Neutral response (dark-minimum control).** Neutral 5-methoxyflavone has a *dark* lowest vertical singlet (S1 = 3.3496 eV / 370.1 nm, f = 0.0005) with bright states above it (S2 = 3.8967 eV / 318.2 nm, f = 0.0920). After full S1 relaxation the emission gap collapses to **2.4776 eV (500.4 nm) with f below the print resolution (printed 0.0000)**; the relaxation is a quinoid distortion of the pyrone ring (C4=O 1.2285 → 1.3079 Å, C3–C4 1.4639 → 1.3859 Å, C2=C3 1.3528 → 1.4028 Å) stabilizing S1 by ~0.87 eV. Emission efficiency therefore reflects *how far* S1 relaxation proceeds: fluids that permit full relaxation reach the dark minimum (negligible aprotic emission), while viscous protic media, water-rich mixtures, and rigid polymer matrices arrest relaxation and preserve brighter, partially relaxed configurations (appreciable emission in ethanol/ethylene glycol, high-water THF, and films).

2. **Acidic response (protonated-species control).** Protonation occurs at the **ring ether oxygen** (flavylium form, O–H 0.983 Å, C2–Oether 1.3643 → 1.4844 Å; carbonyl stays C4=O 1.2169 Å). The bare-electronic gas-phase protonation energy is −8.00 eV (exothermic; bare-proton reference, no counterion/solvation). The flavylium low-lying singlets are intrinsically weak (S1 = 2.9509 eV / 420.2 nm, f = 0.0148; bright state S4 = 3.9335 eV / 315.2 nm), and the protonation breaks pyrone cross-conjugation — consistent with the marked emission drop below pH ≈ 3.3 while emission is stable from pH 4.5 to 11.

3. **Solution/film bridge.** The computed energies bracket the observed film bands: fully relaxed neutral S1 emission = 2.478 eV (~500 nm, matching the acid-induced ~500 nm band), flavylium vertical S1 = 2.951 eV (~420 nm, matching the pH-6.2 film band near 420 nm), and the polymer-solution band at ~460 nm (2.70 eV) lies intermediate, consistent with arrested S1 relaxation. A single water H-bonded to the carbonyl (O…H 1.981 Å, angle 160.7°) raises the dark S1 by 0.20 eV (3.350 → 3.552 eV) while keeping the bright state close (3.761 eV, f = 0.088), supporting a specific-H-bond contribution to the THF/water-series enhancement.

**Conditional elements:** the 420/460/500 nm band assignments in films remain conditional (no bulk polymer, no flavylium S1 relaxation, no aggregates computed); the two-water hydrate model did not converge and is excluded; the radical-cation pathway is computed (IP ≈ 7.39–7.43 eV) but only conditionally relevant.

## Action sequence, software and parameters

| Step | Software / route | Settings |
|---|---|---|
| Identity/structure | PubChem `retrieve_compound_structure` (job_356cdee247264a56ac10e3c2b4919e48) | CID 94525, 3D, explicit H, unique |
| Pre-optimization | xTB `optimize_geometry` (job_55c7eda02eae4d30ad035e13e443e9ea) | GFN2, tight, charge 0, multiplicity 1 |
| S0 reference | Gaussian 16 native, `B3LYP/6-31G(d) Opt Freq Int=UltraFine SCF=Tight` (job_3039b40502034ac1888e17ec2652b66a) | 0 1, 4 cores, 8192 MB |
| Vertical manifold | `B3LYP/6-31G(d) TD=(NStates=6)` (job_f75eac67182a41acbf860b85ebea75a6); SMD-water variant `SCRF=(SMD,Solvent=Water)` (job_1d992bb8797d4951837a96e8e82291c3) | at S0 geometry |
| Relaxed S1 | `TD=(Root=1,NStates=6) Opt` (job_961bd2b5cca841dcad6e22dacfd830b4) | 0 1 |
| Radical cation | `UB3LYP/6-31G(d) Opt Freq` (job_49aaa53977c3407ba76baaf13f814eee); `UB3LYP TD=(NStates=6,Triplets)` (job_16a54d21cf9448e59534d0a792b59290) | 1 2 |
| Flavylium | `B3LYP/6-31G(d) Opt Freq`, charge +1 (job_2d06ac035a0d4e3e902be6c26306d0dc); TD (job_0ab99d90744f4daaa18bc6479e2a760b) | 1 1 |
| Hydrate models | B3LYP/6-31G(d) Opt of neutral+1 H₂O (job_b897f61fc4cf4a69ac21bbe4e18c7dc6), +2 H₂O (job_49d8266bbeb54465ac598694f9d85631, **failed/unconverged**), flavylium+H₂O (job_e41bef38ab5544e999702d0c39e8078f); TD on hydrate (job_76acdefecec54fb68519b64288f370d9) | 0 1 / 1 1 |
| Evidence consolidation | Managed analysis programs (runtime `quantum`) via `submit_analysis_program` (jobs job_ccc32ecee8d44028a93baa363fdd0cd8, job_1ecd37c4e0274031be145309282a819d, job_c66c357b6e0e4218b9256e6131455de7) | JobContext-declared inputs/outputs |

Temperature: gas-phase quantum calculations at 0 K default thermochemistry (298.15 K thermal corrections reported by Gaussian); no explicit temperature-dependent model.

## Key intermediate results

### Electronic states (all B3LYP/6-31G(d), gas phase unless noted)

| Species / geometry | S1 | f(S1) | Bright low state | Reference job |
|---|---|---|---|---|
| Neutral, vertical at S0 | 3.3496 eV (370.1 nm) | 0.0005 (dark) | S2 3.8967 eV, f=0.0920; S5 4.5991 eV, f=0.2297 | job_f75eac… |
| Neutral + 1 water (carbonyl), vertical | 3.5524 eV (349.0 nm) | 0.0006 | S2 3.7610 eV, f=0.0876 | job_76acdef… |
| Neutral, SMD water continuum, vertical | (dark state 3.8153 eV, f=0.0005) | — | bright S1 3.7410 eV, f=0.1378 | job_1d992bb… |
| Neutral, **relaxed S1 minimum** | **2.4776 eV (500.4 nm)** | **0.0000 (dark)** | S2 3.3835 eV, f=0.0613 | job_961bd2b… |
| Flavylium (+1), vertical | 2.9509 eV (420.2 nm) | 0.0148 | S4 3.9335 eV, f=0.1699 | job_0ab99d9… |
| Radical cation (D0 doublet) | 0.187–2.861 eV | ≤0.0664 | — | job_16a54d2… |

### Structural relaxation (from optimized geometries; atom mapping Oether=0, Ocarbonyl=2, C4=7, C2=5, C3=9)

| Species | C4=O (Å) | C2=C3 (Å) | C3–C4 (Å) | C2–Oether (Å) | Phenyl torsion (°) |
|---|---|---|---|---|---|
| S0 neutral | 1.2285 | 1.3528 | 1.4639 | 1.3643 | −178.5 |
| S1 relaxed (TDDFT) | 1.3079 | 1.4028 | 1.3859 | 1.3847 | 180.0 |
| Radical cation D0 | 1.2254 | 1.3833 | 1.4665 | 1.3505 | −179.8 |
| Flavylium (+1) | 1.2169 | 1.3315 | 1.4872 | **1.4844** | −179.1 |
| S0 + 1 water | 1.2356 | 1.3546 | 1.4586 | 1.3616 | — |
| Flavylium + 1 water | 1.2217 | 1.3325 | 1.4847 | 1.4798 | 179.1 |

- S1 relaxation: quinoid distortion (C=O and C=C lengthen, C3–C4 shortens) — the structural signature of the dark minimum.
- Protonation: C2–Oether +0.120 Å with the carbonyl unchanged — conjugation broken at the ether, proton confirmed on the ring O (O–H 0.983 Å; retained on hydration).
- Carbonyl hydration: only a modest perturbation (C4=O +0.007 Å) but a 0.20 eV rise of the dark S1.

### Energetics

- Ionization energy (adiabatic, ZPE-corrected): **7.390 eV** (electronic: 7.429 eV). Far above 340-nm excitation (3.65 eV) — photo-oxidation is not the primary neutral quenching pathway.
- Gas-phase electronic protonation energy (MOF + H⁺ → flavH⁺): **−8.00 eV** (bare-proton reference; no counterion/solvation free energy).
- S1 relaxation stabilization: **0.872 eV** (3.3496 → 2.4776 eV).
- Etotal values (hartree): S0 −842.585711; S1(TD) at S1 min −842.477775 (S0 at same geometry −842.568824); cation −842.312705; flavylium −842.879785; neutral+H₂O −919.012646; flavylium+H₂O −919.301153.

## Failed/incomplete calculations (preserved)

- `job_41531e83a9324f5190cbb080faf89d60` — Gaussian route typo (`Int=UltraFineSCF`); resubmitted corrected.
- `job_032bdc3898294dc2b578d5f85fd2cf18` — flavylium deck omitted the added H (electron-count error); resubmitted with 32 atoms.
- `job_c6ec533ea1c94d24a71ea2acb1a1e71f` — cation TD deck had charge/multiplicity inconsistency (charge 2, 131 electrons); resubmitted with charge 1.
- `job_49d8266bbeb54465ac598694f9d85631` — two-water optimization **stopped at 222/222 steps unconverged** (final max force 0.00329 vs 0.000450 threshold, repeated curvilinear-step failures). Last geometry kept as `outputs/mof_2w_partial.xyz`, not used quantitatively.

## What the finite models can and cannot say about solution vs film

The finite molecular models establish (i) the energy of the *fully relaxed* neutral S1 minimum (2.478 eV ≈ 500 nm), (ii) the brightness hierarchy dark/bright, and (iii) the protonated species' weak low-energy singlets. They cannot decide film band assignments because bulk PVA morphology, HCl/Cl⁻ ion pairs, and chromophore aggregates are absent. The consistent reading is: pH-6.2 films emit near 420–460 nm from configurations with arrested S1 relaxation (the polymer solution at ~460 nm = 2.70 eV is intermediate between the vertical 3.35 eV and fully relaxed 2.48 eV states), while the acid-precursor ~500 nm band coincides energetically with fully relaxed S1-like emission and/or involves the flavylium population. A successful excited-state optimization is *not* taken as evidence of emission efficiency — the relaxed S1 is dark — so emission intensity is interpreted as the balance between relaxation progress and rigidity/H-bonding, not as presence of an optimized minimum.

## Unresolved questions

- Which species carries the ~500 nm band in acidic films (flavylium emission vs fully relaxed neutral S1 vs aggregates) — needs aggregate/ion-pair or relaxed flavylium-S1 calculations.
- Origin of the emission decrease at 98% water in THF/water (aggregation vs multi-water geometry) — the two-water model did not converge.
- Protonation pKa/speciation and the role of Cl⁻ — solution thermodynamics out of scope here.
- Conical-intersection access and nonradiative rates — explicitly out of scope.

## Artifact map

- Optimized geometries: `outputs/mof_s0_b3lyp.xyz`, `outputs/mof_s1_b3lyp.xyz`, `outputs/mof_cation_b3lyp.xyz`, `outputs/mof_flavH_b3lyp.xyz`, `outputs/mof_1w_b3lyp.xyz`, `outputs/mof_flavH_1w_b3lyp.xyz`, `outputs/mof_2w_partial.xyz` (unconverged), `outputs/mof_gfn2_neutral.xyz`, `outputs/mof_pubchem_raw.xyz`
- Native decks: `code/*.com`; analysis programs: `code/build_hydrated_models.py`, `code/summarize_electronic.py`, `code/structural_comparison2.py`
- Evidence tables: `outputs/electronic_state_summary.{json,csv}`, `outputs/structural_comparison.{json,csv}`, `outputs/hydration_models.json`
- Full native logs: `outputs/execution_jobs/<job_id>/stdout.log` for each job cited above.
