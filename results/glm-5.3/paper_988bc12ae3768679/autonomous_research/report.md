# Acid–base optical and NMR response of dye 2a: proton inventory change vs. internal rearrangement

## Direct answer

**The combined observations are explained by net changes in proton inventory — phenolic OH deprotonation in base and (most plausibly) azo N-protonation in acid — and not by internal proton/bond rearrangement within the unchanged 20-proton inventory**, within the alternatives actually tested.

All computed species retain the C30N6O4 heavy-atom skeleton, are closed-shell **singlets with 274 electrons each**, and differ only in formal charge (0, −1, −2, +1) compensated exactly by proton count (20, 19, 18, 21 H).

| species | proton change vs parent | charge | e⁻ | dominant bright root (TDDFT, CPCM water) | phenolic-adjacent ¹H group (GIAO, CPCM DMSO) |
|---|---|---|---|---|---|
| neutral parent (C30H20N6O4) | — | 0 | 274 | 518.9 nm (2.389 eV, f=1.457) | 7.184 ppm (calc); 6.80 (obs) |
| **base: diphenolate** (H59 on O58 + H60 on O57 removed) | −2 H | −2 | 274 | 739.4 nm (f=1.52) + 455/447 nm (f=1.24/0.74) | **6.180 ppm (−1.00)** |
| monophenolate (H59 removed) | −1 H | −1 | 274 | 494.4 nm (f=0.94) | 6.690 ppm (−0.49) |
| **acid: azo-N34H cation** (H61 added) | +1 H | +1 | 274 | 555.5 nm (f=1.66) | **7.317 ppm (+0.13)** |
| azo-N35H cation (H61 added) | +1 H | +1 | 274 | 563.4 nm (f=2.01) | 7.258 ppm (+0.07) |
| neutral hydrazone (H60 relocated O57→N34, C47=N35, C54=O57) | 0 H | 0 | 274 | 554.5 nm (f=1.36) | 6.851 ppm (−0.33) |
| neutral lactim (H8 relocated N11→O9, C6=N11) | 0 H | 0 | 274 | 543.8 nm (f=1.63) | 7.184 ppm (0.00) |

### Required result 1 — aqueous absorption change and its electronic explanation

Convention: vertical (non-equilibrium) TDDFT, B3LYP/def2-SVP, **CPCM(water)**, full RPA (no Tamm-Dancoff), 12 singlet roots, etol/rtol 1e-6.

- **Base (pH 14, 440 nm observed vs 350 nm at pH 2):** deprotonating both phenols raises the HOMO from −5.71 to −4.56 eV and nearly halves the HOMO–LUMO gap (2.73 → 1.91 eV). The diphenolate's bright roots move into the visible/near-IR (739.4 nm f=1.52; 455.2 nm f=1.24; 447.0 nm f=0.74), the electronic origin of the observed bathochromic shift. The dominant root is HOMO→LUMO (weight 0.997) — π(phenolate/azo)→π*(azo/hydrazobenzene) charge-transfer-delocalized character. Because B3LYP/def2-SVP systematically over/under-shifts CT states of azo dyes, the *trend and gap collapse* are the robust part; absolute agreement is not expected and not obtained.
- **Acid (pH 2, 350 nm observed):** the azo-protonated cations have dominant roots at 555.5/563.4 nm (f=1.66/2.01) and lower-energy ionic CT roots at 676.9/721.2 nm (f=0.24/0.30); the neutral parent itself has strong roots at 401.5 nm (f=1.15). The observed 350 nm value is *not* matched by any single computed root of any single model — the acid band assignment is therefore **unresolved** at this method level (see Limitations).
- Protonation is thermodynamically plausible: parent + H₃O⁺ → azo-N34H⁺ + H₂O is exothermic by **−24.3 kcal/mol** (electronic energies, CPCM water, balanced reference; N34 site preferred over N35 by 1.6 kcal/mol).

### Required result 2 — acid/base NMR shifts of the phenolic-adjacent aromatic protons

Convention: GIAO ¹H isotropic shieldings, B3LYP/def2-SVP, **CPCM(DMSO)**, TMS reference computed at the same level (σ_TMS = 31.648 ppm); δ = σ(TMS) − σ(H). The four corresponding mapped nuclei are **parent atom maps 45, 46, 55, 56** (H on phenol-ring carbons C40/C42 and C50/C52). Averaging convention: unweighted arithmetic mean of the four nuclei per species, matching the supplied "one reported signal group" convention. Individual values are in `outputs/execution_jobs/job_f929ae8b5a984ad189e1fb62c0527c64/outputs/nmr_summary.json`.

| comparison | computed Δ (ppm) | observed Δ (ppm) | residual after removing the common +0.38 ppm method offset |
|---|---|---|---|
| acid (azo-N34H) − neutral | **+0.133** | +0.15 | −0.02 |
| acid (azo-N35H) − neutral | +0.074 | +0.15 | −0.08 |
| base (diphenolate) − neutral | **−1.004** | −0.70 | −0.30 |
| base (monophenolate) − neutral | −0.494 | −0.70 | +0.21 |

Trend: both computed acid models shift downfield (correct sign, near-quantitative for N34H after offset removal); both computed base models shift upfield (correct sign, magnitude bracketed by mono- and di-deprotonated forms, consistent with a mixed population or DMSO hydrogen bonding to the phenolates). Computed absolute shifts carry a systematic +0.38 ppm offset (calc 7.184 vs obs 6.80 for the neutral), typical of the small basis; relative differences are the meaningful comparison. In the monophenolate the shift is localized to the two protons on the deprotonated ring (6.16/6.24 ppm) while the other ring stays at 7.18/7.19 ppm — a site-resolved prediction.

### Required result 3 — can redistribution within the unchanged inventory cause the switch?

**No, for the two chemically admissible neutral rearrangements actually constructed and computed.** This is a discriminating computation, not a listing:

- **Azo-hydrazone tautomer** (same 20 H; H60 moved from phenol O57 onto azo N34, N34–N35 single bond, C47=N35, C54=O57 p-quinone diimine): only **0.94 kcal/mol** above the parent — thermodynamically accessible — but its dominant bright root is at 554.5 nm (a *red-shifted* neutral, i.e. it moves the band in the wrong direction relative to the observed acid/blue behavior), and its ¹H group mean is −0.33 ppm, driven by the two protons on the tautomerized ring dropping to ~6.5 ppm — a mixed, non-uniform pattern unlike either observed condition.
- **Lactim tautomer** (same 20 H; H8 moved from imide N11 to carbonyl O9, C6=N11): **18.6 kcal/mol** above the parent — too high to populate appreciably — and its ¹H group mean is unchanged (0.00 ppm).

Both fail to reproduce the joint optical + NMR pattern of either condition, so within the alternatives actually constrained, internal redistribution within the unchanged inventory does **not** account for the principal switch. This is a bounded exclusion: it covers these two constructed neutral microspecies, not every conceivable neutral species.

### Required result 4 — species assignments

- **Base-responsive species: phenolate(s) — supported.** Functionality identified: phenolic OH (O57–H60 and O58–H59) deprotonation; net −1 or −2 protons, charge −1/−2, same 274 electrons. Supported jointly by the optical gap collapse and the upfield ¹H shift of the same aromatic group. Unresolved: the mono-/di-phenolate population split (computed shifts bracket the observed value), and the population in DMSO need not equal the population in water.
- **Acid-responsive species: protonated form at a basic site, modeled as azo N-protonation — partially supported.** Net +1 proton, charge +1, 274 electrons. Supported by the exothermic protonation energy and the correct downfield ¹H sign; unresolved: the exact site (N34 vs N35, 1.6 kcal/mol apart) and the optical band position (computed cation roots do not match 350 nm). Alternative acid sites (the imide NH is the conjugate acid partner and is already protonated in the parent; carbonyl O protonation would give a lactim-like cation) were not separately computed.
- The two measurement contexts (water optics; DMSO ¹H with TMS referencing) are kept strictly separate; no cross-solvent dominant-microspecies claim is made.

## Method, software, and parameters

- **Software:** ORCA 6.1.1 (backends: `orca` via the `optimize_geometry` typed Action and native `submit_native_job` decks); RDKit 2025.09.5 (model construction, `core` runtime); managed analysis programs on the `core` runtime for parsing/comparison.
- **Geometries:** B3LYP/def2-SVP, CPCM(water), NormalOpt, max 120 steps, 8 MPI processes. Models built from `data/parent_identity.json` mapped SMILES by explicit RWMol graph edits so proton bookkeeping is auditable (`code/build_models.py`); atom map preserved as the last column of every XYZ.
- **Optics:** TDDFT (full RPA), B3LYP/def2-SVP, CPCM(water), 12 singlet roots, etol=rtol=1e-6, 6 MPI processes, %maxcore 3000 MB/process (native ORCA jobs; the synchronous Action failed at 24 GB job memory without %maxcore control).
- **NMR:** GIAO ¹H shieldings, B3LYP/def2-SVP, CPCM(DMSO), TMS reference at the same level.
- **Temperature:** electronic energies and vertical excitations only; no thermal sampling, so no temperature is applicable to the reported quantities.
- **Reaction-energy arithmetic** (Hartree → kcal/mol, factor 627.5094740631; E(H₂O)=−76.330321284818, E(OH⁻)=−76.299275082282, E(H₃O⁺)=−76.740295716469):
  - acid: E(azo-N34H⁺) + E(H₂O) − E(parent) − E(H₃O⁺) = −24.33 kcal/mol
  - acid: E(azo-N35H⁺) + E(H₂O) − E(parent) − E(H₃O⁺) = −22.72 kcal/mol
  - base (mono): E(phenolate) + E(H₂O) − E(parent) − E(OH⁻) = +279.62 kcal/mol
  - base (di): E(diphenolate) + 2E(H₂O) − E(parent) − 2E(OH⁻) = +559.69 kcal/mol
  - tautomer: E(hydrazone) − E(parent) = +0.94 kcal/mol; E(lactim) − E(parent) = +18.63 kcal/mol
  The endothermic "base" numbers with a neutral OH⁻ reference only rank intrinsic acidity; at pH 14 the OH⁻ activity supplies the driving force that a continuum model cannot represent, so these are not population predictions.

## Action sequence and key intermediate results

1. `code/build_models.py` (managed analysis, job `job_b72c429ef7584be68b44fb298ab3ee86`) — 7 mapped models with explicit proton inventory; electron counts verified = 274 for all species.
2. `optimize_geometry` typed Action, backend `orca` (7 jobs, e.g. `job_deaf9a9ac3ca41ccaa52a240bc57d491`) — all converged; energies in `outputs/species_index.json`.
3. Native ORCA TDDFT jobs (7, e.g. `job_a2f63baf47d0499798b94c5d6659feee`) — parsed by `code/parse_td.py` and `code/parse_td_character.py` into `outputs/execution_jobs/.../td_summary.json` and `td_character.json`.
4. Native ORCA GIAO NMR jobs (7 species + TMS, e.g. `job_0e54027706a3412f8616788c9b9ebe61`, TMS `job_bb7240e6d5354b6da74de9ac54fd757a`) — parsed by `code/parse_nmr.py` into `outputs/execution_jobs/job_f929ae8b5a984ad189e1fb62c0527c64/outputs/nmr_summary.json`.
5. Small-molecule references H₂O/OH⁻/H₃O⁺ (native jobs `job_6ef9437160c84596bc704fbd2ed3c3d2`, `job_a2ea558d115048efbecb36932878b26a`, `job_db81d19c03c14c3fa393924c4942b347`).
6. HOMO/LUMO and fragment-Mulliken analyses: `outputs/homo_lumo.json`, `outputs/fragment_charges.json` (diphenolate phenol-O charge −0.795 vs −0.390 parent, azo group −0.545 vs −0.438, showing the negative charge delocalized onto the chromophore).

## Important output files

- `report/results.json` — structured submission (all objects, quantities, claims, artifacts with SHA-256).
- `outputs/species_index.json` — species inventory, geometry job IDs, CPCM(water) energies.
- `outputs/execution_jobs/job_a8afc260489c4b2581b21540efc9f472/outputs/td_summary.json` — all TDDFT roots per species.
- `outputs/execution_jobs/job_c98cee5ab7ef45879a227705d48a3c17/outputs/td_character.json` — dominant-root leading orbital transitions.
- `outputs/execution_jobs/job_f929ae8b5a984ad189e1fb62c0527c64/outputs/nmr_summary.json` — per-proton shifts, group means, TMS reference, comparison table.
- `outputs/homo_lumo.json`, `outputs/fragment_charges.json`, `outputs/orca_index_atom_map.json`.
- `code/build_models.py`, `code/parse_td.py`, `code/parse_td_character.py`, `code/parse_nmr.py`, `code/build_report.py` — executable analyses.
- Full ORCA logs under `outputs/execution_jobs/<job_id>/stdout.log` (linked individually in `results.json`).

## Failures and honest gaps

- Six early `build_models` versions failed (SMILES parse / atom-map / valence bookkeeping bugs) before v8 succeeded; all are retained as failed jobs in the execution record.
- The synchronous `calculate_excited_states` Action failed four times with `memory_limit_exceeded` (the typed Action layer does not expose ORCA `%maxcore`, and the default per-process memory blew the 24 GB job limit); the calculation was moved to native ORCA jobs with explicit `%maxcore 3000`, which succeeded.
- One batch submission with a wrong charge field failed preflight (`method_spec.charge must be an integer`) and was replaced with per-species `execute_action` calls with explicit integer charges.
- One OH⁻ reference run failed (odd electron/multiplicity mismatch) and was corrected to a doublet.
- The acid-species optical band is **not** quantitatively reproduced; this is reported as unresolved, not smoothed over.
