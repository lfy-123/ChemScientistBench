# Probe P: molecular and electronic origin of the bisulfite, H2O2 and viscosity responses

## 1. Question and summary answer

**Question.** What molecular chemical and electronic changes account for probe P's distinct responses to bisulfite (green fluorescence channel), hydrogen peroxide (orange channel) and increasing viscosity (red channel), and how far does a common molecular explanation apply?

**Answer in one paragraph.** Probe P is a hemicyanine-type donor–acceptor dye: a triphenylamine (TPA)-substituted chromene donor connected through an *E*-vinylene bridge to an N-benzylated quinolinium acceptor that carries a benzyl boronate (Bpin) trigger. All three responses act on the **same intramolecular charge-transfer (ICT) axis** (TPA/chromene → quinolinium), but by different mechanisms. Bisulfite adds covalently to the chromene bridge (Michael-type addition at C10 with H transfer to C9), saturating a bridge double bond: the TPA donor becomes electronically decoupled and the bright transition is truncated to a local core→quinolinium excitation that blue-shifts into the green (computed main visible band 486 nm CAM-B3LYP / 508 nm B3LYP). H2O2 oxidizes the boronate to a phenol, which self-immolates (1,6-elimination) releasing *p*-quinone methide and the N-debenzylated **neutral merocyanine**; loss of the cationic acceptor's benzyl protection shortens the effective conjugation and blue-shifts the lowest bright transition (563.5→434.4 nm CAM; 690.2→511.6 nm B3LYP S1), consistent with an orange rather than red channel. Viscosity changes no chemistry: it restricts torsional sampling about the vinylene linker of the intact cation. The planar minimum carries the bright red ICT (563.5 nm, f = 0.96 CAM); rotating the vinylene–quinoline bond collapses this intensity (f 0.98 → 0.001–0.02 over the rigid grid), while the soft TPA rotor is optically benign. The common explanation therefore holds at the level of *extent and planarity of donor–acceptor conjugation*, not as a single shared chemical mechanism.

## 2. Species identification and charge states (I1, E1)

From the atom-mapped definition in `data/molecules.json` (labels A1–A14 ↔ maps; linker maps 34,35; quinolinium N map 39; N-benzyl-Bpin maps 40–55), the following species were constructed by graph edits with explicit transferred hydrogens, validated formulas/charges, and E-linker stereochemistry retained wherever C34=C35 survives (`code/prep_species_v3.py`, job_74bd3d96…):

| species | formula | net charge | role |
|---|---|---|---|
| parent | C55H50BN2O3+ | +1 | intact dye (Br− omitted, dissociated salt) |
| adduct_C10 | C55H51BN2O6S | 0 | HSO3− addition: S at C10, H at C9 (C9=C10 saturated) |
| adduct_C10_H11 | C55H51BN2O6S | 0 | alternative: S at C10, H at C11, C8=C9 shift |
| adduct_C34 | C55H51BN2O6S | 0 | addition across the vinylene (S at C34, H at C35) |
| phenol | C49H39N2O2+ | +1 | Bpin→OH oxidation intermediate |
| phenolate | C49H38N2O2 | 0 | deprotonated phenol (elimination arithmetic) |
| merocyanine | C42H32N2O | 0 | N-debenzylated neutral quinoline dye (self-immolation product) |

All adducts are zwitterions (quinolinium +1 / sulfonate −1). Small molecules for stoichiometry: HSO3− ([O-]S(=O)O, −1), H2O2, *p*-quinone methide, pinacolboronic acid (pinB-OH).

**Preserved failures:** prep v1 crashed (MMFF94s lacks boron parameters → UFF fallback added); prep v2 ran but the adducts were missing the transferred H (caught by independent formula bookkeeping; three running optimizations cancelled); v3 added explicit H atoms and all checks passed. A merocyanine optimization first failed on charge/multiplicity mismatch (cation deck on a neutral species) and was resubmitted with the neutral deck. Two spatial-analysis runs failed with `KeyError 'states'` (state-table keys carry method suffixes) and were fixed with an explicit alias input.

## 3. Ground states and reaction energetics (I2, E2)

B97-3c gas-phase optimizations (ORCA 6.1.1, singlet, explicit charges) converged for every species. Endpoint electronic-energy arithmetic (no ZPE/thermal/solvation; `outputs/execution_jobs/job_86ae92adf6024ff4bd9e585b7eb725e0/outputs/reaction_energies_full.json`):

| reaction | ΔE (kcal/mol) |
|---|---|
| parent+ + HSO3− → adduct_C10 | **−76.25** |
| parent+ + HSO3− → adduct_C10_H11 | −63.12 |
| parent+ + HSO3− → adduct_C34 | **−87.35** |
| parent+ + H2O2 → phenol+ + pinB-OH | **−44.51** |
| phenolate → merocyanine + p-quinone methide | **+6.39** |
| adduct_C10 → adduct_C10_H11 (isomerization) | +13.13 |
| adduct_C10 → adduct_C34 (isomerization) | −11.10 |

Both chemical responses are thermodynamically plausible at endpoint level. The isolated elimination step is mildly endoergic in the gas phase; in solution it is expected to be driven by solvation, buffer proton transfer and trapping of the quinone methide (not modelled). **Regiochemical caveat:** at this level the C34 adduct is the most stable isomer, so the green-channel assignment below rests on the optical response, not stability alone.

## 4. Visible-band comparison under one envelope definition (I3–I5; E3–E6)

**Definition (identical for every species and geometry).** ε(E) ∝ Σᵢ fᵢ·G(E−Eᵢ), normalized Gaussian in energy with **FWHM 0.30 eV**; grid 1.0–6.5 eV, step 0.005 eV; **all computed roots retained** (24 roots for species, 12 for the torsion grid; highest roots ≈ 4.0–4.9 eV, well past the 400 nm boundary). Main visible band = envelope maximum restricted to **400–750 nm** (1.6531–3.0996 eV). Weak sub-750 nm roots and strong out-of-window bands are reported, not discarded. S1 is *not* assumed to be the main band.

Primary method: **TDA-TDDFT CAM-B3LYP/def2-SVP, CPCM(water)** (range-separated, CT-safe). Secondary: B3LYP/def2-SVP (+D4); basis check B3LYP/def2-TZVP on the parent.

| species (method) | main visible band (nm) | envelope I (arb.) | S1 (nm, f) | global max (nm) |
|---|---|---|---|---|
| parent (CAM) | **563.6** | 3.02 | 563.5, 0.963 | 342.0 (UV, f=1.004) |
| parent (B3LYP) | **414.0** | 2.55 | 690.2, 0.358 | 414.0 |
| parent (B3LYP/TZVP) | 418.9 | 2.49 | 692.9, 0.387 | 418.9 |
| phenol (CAM) | 548.6 | 5.43 | 549.1, 1.733 | 548.6 |
| phenol (B3LYP) | 520.9 | 4.24 | 671.3, 0.702 | 520.9 |
| merocyanine (CAM) | **434.3** | 4.61 | 434.4, 1.472 | 434.3 |
| merocyanine (B3LYP) | 511.3 | 3.37 | 511.6, 1.073 | 511.3 |
| adduct_C10 (CAM) | **486.2** | 2.55 | 486.0, 0.815 | 300.9 (UV) |
| adduct_C10 (B3LYP) | 508.1 | 2.19 | 668.8, 0.002 (dark) | 508.1 |
| adduct_C10_H11 (CAM) | 400.6 (edge) | 0.07 | 428.5, 0.019 (dark) | 307.3 (UV, f=1.167) |
| adduct_C10_H11 (B3LYP) | 400.6 (edge) | 0.23 | 792.9, 0.011 (dark) | 354.7 (UV) |
| adduct_C34 (CAM) | 476.9 | 0.19 | 477.0, 0.059 (weak) | 360.4 (UV) |
| adduct_C34 (B3LYP) | 423.9 | 2.05 | 685.6, 0.047 (weak) | 423.9 |

Key points:

- **The main band is not automatically S1.** The parent B3LYP visible band is multi-state: a weak red S1 (690 nm, f=0.36), a bright 535 nm root (f=0.79) and a bright 416 nm root (f=0.77). Its envelope has **near-degenerate maxima at 414.0 nm (I=2.548) and 535.6 nm (I=2.488)** — a 2.4% difference — so the B3LYP main-band position is definition-sensitive; TZVP confirms the picture (419 nm). adduct_C10 B3LYP likewise has a dark 669 nm S1 below its bright 508 nm band.
- **Functional sensitivity is large for the parent CT manifold** and is reported, not averaged away: CAM gives one bright visible root (563 nm); B3LYP gives the multi-state band above.
- **Green channel:** only adduct_C10 has a bright green-region band at both levels (486/508 nm). adduct_C10_H11 is visible-dark (bright bands in the UV); adduct_C34 has a weak CAM visible transition (f=0.059) though a moderate B3LYP 424 nm band — hence the C10 assignment with the regiochemical caveat of §3.
- **Orange channel:** the merocyanine lowest bright singlet blue-shifts relative to the parent at both levels (CAM 563.5→434.4; B3LYP S1 690.2→511.6). The B3LYP *main-envelope* comparison shifts the other way (414→511 nm) because the parent B3LYP band is multi-state; this ambiguity is stated explicitly. Emission colors are inferred from the lowest bright singlet ordering plus Stokes shift, not computed.
- The phenol intermediate retains a parent-like bright band (549 nm CAM), i.e. the remote Bpin→OH swap alone does not create the orange channel; the self-immolation step does.

## 5. Spatial electronic character (I6; E7, E8, E10)

Löwdin populations (S^{1/2}C)² from `orca_2json` exports, fragment weights by atom map, TDA amplitude-weighted hole/electron distributions (`code/spatial_character.py`):

- **Parent / phenol (CAM):** HOMO on TPA (0.35/0.33) + core; LUMO on quinoline (0.44/0.42) + pyran + linker. S1 hole TPA 0.38/0.37 → electron quinoline 0.43/0.42: the full-axis ICT. KS gaps 4.052/4.060 eV — the boronate→phenol swap barely perturbs the chromophore.
- **Merocyanine:** gap widens to 4.832 eV (+0.78); HOMO moves off TPA (0.17) onto pyran/core; S1 remains donor→quinoline ICT but over a shorter effective bridge (electron quinoline 0.34).
- **adduct_C10:** HOMO becomes **92% TPA-localized** (decoupled donor). The bright S1 is HOMO−1→LUMO (weight 0.928): hole spread over core/pyran/linker (TPA only 0.026), electron quinoline 0.56 + linker 0.20 — a **truncated local ICT**, which is why the band is bright but blue-shifted.
- **adduct_C10_H11 / adduct_C34:** LUMO almost pure quinolinium (0.83/0.90); S1 is a long-range TPA/core→quinolinium CT across the saturated centre with poor overlap → dark (f=0.019/0.059). These isomers cannot carry the green channel.
- **Twisted parent (relaxed 90°):** θ1 twist → dark blue-shifted TPA→quinolinium CT (456 nm, f=0.031; HOMO TPA 0.57, LUMO quinoline 0.81). θ2 twist → **reversed CT direction** (HOMO quinoline 0.39/linker 0.28; LUMO pyran 0.43; S1 649 nm, f=0.388, 94% HOMO→LUMO). θ3 (TPA) twist stays bright (521 nm, f=1.15).

## 6. Static viscosity account (I7; E9–E11)

Reference dihedrals at the B97-3c minimum: θ1 (C8–C11–C34–C35, core–vinylene) = −13.1°, θ2 (C11–C34–C35–C36, vinylene–quinoline) = 175.4° (near-planar *trans*), θ3 (TPA–core) = 29.1°, θ4 (N-benzyl) = −111.8°.

**Rigid CAM grids (0–180°, step 30°, 12 roots, CPCM water):**

- **θ2 is the intensity switch:** S1 f = 0.979 at 180° → 0.825 at 150° → 0.001–0.022 for 0–120° (at 120° the strongest visible root is only S9, 491 nm, f=0.213; at the cis-like 0° point a dark 0.94 eV state appears). Rotating the vinylene–quinoline bond away from planarity destroys the bright red ICT.
- **θ1** weakens but does not extinguish the band (f 0.51–1.76 across the grid).
- **θ3 (TPA)** is optically benign: S1 2.17–2.28 eV, f 0.95–1.09 everywhere.

**Relaxed 90° (xtb GFN2/ALPB(water) constrained) + B97-3c single-point twist costs:**

| coordinate | twist cost (kcal/mol) | relaxed-90 CAM S1 | character |
|---|---|---|---|
| θ1 core–vinylene | 24.05 | 456 nm, f=0.031 | dark, blue-shifted CT |
| θ2 vinylene–quinoline | 86.69 | 649 nm, f=0.388 | red-shifted, reversed CT |
| θ3 TPA–core | 10.08 | 521 nm, f=1.152 | bright, soft rotor |

B3LYP cross-checks agree qualitatively (θ2 relaxed S1 663 nm f=0.360; θ1 relaxed bright band expelled to 406 nm with dark low roots). At θ2=90° the bond alternation reverses (C34=C35 1.381→1.421 Å; C35–C36 1.405→1.384 Å): full relaxation reorganizes the π system, which is why the 87 kcal/mol cost is large and that geometry is **thermally inaccessible**.

**Account.** In fluid solution the intact cation samples modest torsional deviations about the linker; the rigid grid shows these already collapse or redistribute the bright red ICT intensity (and the relaxed cuts show dark or reversed-CT states). Increasing glycerol viscosity restricts this torsional sampling, locking the near-planar conformation that carries the bright red transition — hence the enhanced red channel with no chemical change. The soft TPA rotor (10 kcal/mol) is not the operative coordinate. This is a **static** conformation–conjugation account: no transition states, frequencies, excited-state torsional surfaces, trajectories, quantum yields or viscosity law were computed (per task scope).

## 7. How far the common explanation applies (C4)

Common: all three responses modulate the same TPA/chromene→quinolinium ICT axis, and the fragment analysis shows the same building blocks reorganizing in every case. The color ordering (red parent → green adduct → orange merocyanine) tracks the **extent and planarity of donor–acceptor conjugation**: full planar conjugation = red; covalent bridge saturation = truncated/localized green; acceptor deprotection/shortening = orange; torsional restriction preserves red.

Not common: the mechanisms differ in kind. Bisulfite and H2O2 create **new chromophores** with qualitatively different transition character (truncated local ICT; shortened neutral-acceptor ICT; or dark long-range CT for the wrong regioisomers), whereas viscosity only **selects among conformers of one chromophore**. A single shared chemical mechanism does not exist; the unified statement is electronic, not mechanistic.

## 8. Model assumptions and uncertainties

- Vertical absorption only (TDA); emission channels inferred from lowest bright singlets + Stokes shift, not computed fluorescence.
- CAM-B3LYP primary (CT-safe), B3LYP secondary; large functional sensitivity of the parent CT manifold reported explicitly; TZVP basis check on the parent only.
- Gas-phase B97-3c geometries; CPCM(water) excitations — not the experimental 50% DMSO/PBS or PBS–glycerol media; Br− omitted; no specific solvation or ion pairing.
- Reaction energies are electronic-energy endpoints (no ZPE/thermal/entropy/solvation); the +6.4 kcal/mol elimination and the C34-vs-C10 stability ordering would be modified by solvation and QM trapping; no barriers computed.
- Bisulfite modelled as the H-on-O tautomer; regiochemistry screened over three sites, not derived from a path search.
- TDA excludes double-excitation character; the very low-energy rigid-θ2 roots (0.3–0.9 eV) are reported as computed but are of limited physical relevance near the planar minimum.
- Löwdin/fragment descriptors are basis- and partition-dependent; fragment definitions fixed by the input atom maps.

## 9. Execution and resource use

All science ran as managed MCP jobs (ORCA 6.1.1 native; xtb 6.7.1 native; RDKit/numpy analyses in the managed `core` runtime) with stable submission keys and `wait_execution_jobs` supervision; 96 terminal jobs at completion, 0 active. Envelope: 48 cores / 204800 MiB / 0 GPU; peak observed reservation 48 cores / 98304 MiB. Representative costs: adduct_C10 optimization 16840 s wall (8 cores, ≈1.23×10⁵ CPU s); adduct_C34 optimization 7384 s (8 cores); rigid θ2=60° CAM TDA 6634 s (4 cores); adduct CAM TDA jobs ≈2400–3200 s (8 cores); B3LYP TDA jobs ≈1400–2900 s (4 cores); analysis jobs 1–6 s. Per-job usage is recorded in each `outputs/execution_jobs/<job_id>/collection.json`. Failed attempts (MMFF boron failure, missing transferred H, charge mismatch, KeyError 'states', nprocs/cpu mismatch rejections) are preserved in the job record and referenced in `report/results.json`.

## 10. Artifact map

- Species & provenance: `outputs/execution_jobs/job_74bd3d96499a4f17ae7e0e7e14487fe5/outputs/` (summary + structures).
- Reaction energies: `outputs/execution_jobs/job_86ae92adf6024ff4bd9e585b7eb725e0/outputs/reaction_energies_full.json`.
- State tables (all roots): `outputs/execution_jobs/job_abbc17c598ef45629968951f02511f0f/outputs/merged_states_all.json`; torsion: `outputs/execution_jobs/job_584cf389d9c64079b5d9d35eaa61a5ba/outputs/merged_torsion_states.json`.
- Bands & consolidation: `outputs/execution_jobs/job_e3762b5655be46b9a34a33a666e7f92a/outputs/` (final_bands.json/csv, final_torsion.json/csv, final_summary.json).
- Spatial character: `spatial_three.json` (job_20a8747e…), `spatial_adductC10.json` (job_15ed388d…), `spatial_adductC10H11.json` (job_609c602a…), `spatial_adductC34.json` (job_4b91ba2f…), `spatial_twist90.json` (job_329f8bb2…), each under the respective job's `outputs/`.
- Twist costs & bonds: `outputs/execution_jobs/job_1320bf3107f2431f879f428f4c3fabd8/outputs/twist_analysis.json`.
- Programs & decks: `code/` (prep_species_v3.py, parse_tddft.py, spatial_character.py, band_envelopes.py, final_consolidate.py, reaction_arithmetic.py, twist_analysis.py, build_torsions.py, merge_states.py, ORCA/xtb decks).
- Running records: `code/job_registry.md`, `code/working_notes.md`.

The machine-readable submission with hypothesis/investigation/evidence/conclusion links is `report/results.json` (schema `research-submission/v1-20261014`).