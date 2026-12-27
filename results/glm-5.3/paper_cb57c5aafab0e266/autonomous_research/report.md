# Probe P responses to bisulfite, hydrogen peroxide and viscosity: a molecular electronic-structure account

## 1. Direct answer

Probe P is a bromide salt of an **N-benzylated 4-substituted quinolinium xanthene dye**: a diphenylamine/xanthene **donor** joined through a trans (E) vinylene linker (C34=C35) to a quinolinium **acceptor** whose N-benzyl arm carries a pinacol boronate, B(pin). All three responses are controlled by the same underlying electronic structure, but the three stimuli act on it at three different points:

| Response | Molecular change | Main visible absorption band (400–750 nm) | Lowest state |
|---|---|---|---|
| **Bisulfite** (green channel) | Covalent conjugate addition of HSO3⁻ across the linker C34=C35 double bond → zwitterionic β‑sulfonate (quinolinium N⁺/sulfonate O⁻); C34–C35 becomes a single bond (1.538 Å vs 1.380 Å) and the chromophore halves become nearly orthogonal (−96.9°) | **442.9 nm (2.799 eV)** — blue-shifted by **134 nm (0.65 eV)** vs parent | 803.1 nm, f = 0.11 (weak) |
| **Hydrogen peroxide** (orange channel) | Oxidative conversion of the peripheral aryl‑B(pin) into a phenol; the xanthene–vinylene–quinolinium π‑system and E linker stay fully intact (planar, C34=C35 1.381 Å) | **569.6 nm (2.177 eV)** — only **−7 nm (−0.03 eV)** vs parent | 703.1 nm, f = 0.53 (bright) |
| **Increasing viscosity** (red channel) | No chemical change: conformational gating. Twisting of the intact probe about the single bond C35–C36 flanking the linker collapses the frontier gap (xTB: 0.814 eV planar → 0.009 eV at 90° twist), destroys the bright visible band, and leaves only dark sub‑eV states; viscosity suppresses this torsional quenching so the planar, bright, emissive D–A charge-transfer state dominates | Parent band **576.8 nm (2.150 eV)** retained (planar form); twisted form has no bright visible transition | Planar S1 714.8 nm, f = 0.43 |

**Parent probe (reference):** main band **576.8 nm (2.150 eV)**, S1 at 714.8 nm (f = 0.43). S1 is *not* the main band for any species: the envelope maximum is set by the second (S2) root in the parent and product, and by the third (S3) root in the adduct.

**How far a common explanation applies.** The three responses share one electronic motif — a donor (diarylamine/xanthene) and an acceptor (quinolinium) joined by a conjugated bridge whose integrity sets the energy and brightness of the visible charge-transfer band. Beyond that motif the mechanisms diverge: bisulfite *breaks the bridge* (large blue shift, weak S1), peroxide *exchanges a peripheral substituent* (band retained, S1 slightly brighter), and viscosity *gates access to the twisted, non-emissive conformer of the unchanged molecule* (static conformational account only). The common explanation covers the identity and CT character of the states but not the response magnitudes.

## 2. Action sequence, software, methods and key parameters

1. **Structure generation** — RDKit ETKDG (`generate_3d_structure`, backend `rdkit`, seed 42) from the supplied mapped SMILES (`data/molecules.json`); the Br⁻ counterion was omitted from the quantum calculations (implicit-counterion/continuum approximation) because RDKit embedding requires a single connected graph.
2. **Geometry optimization** — GFN2-xTB (`optimize_geometry`, backend `xtb`, "normal" level), declared charge +1 (parent, H₂O₂ product) or 0 (zwitterionic adduct), multiplicity 1. All optimizations converged (gnorm < 5×10⁻⁴).
3. **Response-species construction** (connectivity resolved by the agent):
   * Bisulfite: graph edit of the parent (C34=C35 → C–C; S(=O)(=O)[O⁻] on C34; H on C35) — vinylogous Michael addition to the 9‑position of the xanthene acceptor.
   * H₂O₂: B(pin) → OH replacement on the para‑benzyl ring (standard oxidative hydrolysis of arylboronate esters).
4. **Vertical excited states** — ORCA 6.1.1 (`calculate_excited_states`, backend `orca`): TDDFT, B3LYP/def2‑SVP, CPCM(DMSO) (approximating the 50% DMSO/PBS medium), 40 singlet roots, energy/residual tolerances 1×10⁻⁶, strict charge/multiplicity declaration.
5. **Spectra and main-band definition** — `derive_uv_vis_spectrum` (internal_spectroscopy): Gaussian broadening, FWHM 0.3 eV, 400 points, 1.5–4.2 eV grid. The **main band is defined identically for all species as the maximum of the broadened envelope within 400–750 nm (1.653–3.100 eV)**; low-energy states below the window and stronger out-of-window bands were retained and are reported.
6. **Spatial electronic character** — native xTB jobs with `--molden`; a managed analysis program (`code/fragment_orbital_analysis.py`, runtime `core`) projected the HOMO/LUMO (±1) onto chemical fragments defined by the preserved atom maps (xanthene 1–14, diarylamine 15–33, linker 34–35, quinolinium/benzyl arm 36–62, sulfonate 63–66).
7. **Viscosity series** — rigid rotation of the quinolinium fragment about the C35–C36 single bond (φ₂ = 45°, 90°) of the optimized parent; ORCA **TDA** (12 roots, same level) plus xTB single points for the frontier gaps. TDA was used for the twisted conformers because full TDDFT at 90° failed with an ORCA RPA-subspace solver error; the planar parent was recomputed at the same TDA level for a like-for-like comparison.
8. **Reaction energies** (supporting identity only) — GFN2-xTB/ALPB(DMSO) single points on separately optimized species (HSO3⁻ anion, H₂O₂, pinacolboronic acid C₆H₁₃BO₃, plus the three probe species).
9. **Managed analyses** — `code/main_band_analysis.py` (main-band extraction, identical definition for all three species).

Temperature: none specified by the task; all results are 0 K vertical-excitation/endpoint values. Resource use: single ORCA jobs used 8–16 cores and 32–200 GB; total wall time ≈ 5.5 h of managed computation.

## 3. Important intermediate results

**Geometries (GFN2-xTB optimized):**
* Parent: E-linker dihedral (A11–C34=C35–Q4) = 0.0°, d(C34=C35) = 1.380 Å, φ₂(C34–C35–Q4) = 166.0°, φ₁(A10–A11–C34) = 173.4° → planar, fully conjugated.
* Bisulfite adduct: d(C34–C35) = 1.538 Å, d(C34–S) = 1.934 Å, dihedral(11,34,35,36) = −96.9°, dihedral(34,35,36,37) = 86.6°, d(C35–C36) = 1.467 Å → conjugation interrupted, halves orthogonal.
* H₂O₂ product: d(C34=C35) = 1.381 Å, E-linker dihedral = −0.3°, d(C44–O45) = 1.350 Å, N-benzyl arm twist 48.8° → chromophore unchanged.

**TDDFT states (B3LYP/def2-SVP/CPCM(DMSO), 40 roots; f = oscillator strength):**

| Species | S1 | S2 | S3 | Main band (envelope max) |
|---|---|---|---|---|
| Parent cation | 714.8 nm, f=0.43 (HOMO→LUMO) | 576.5 nm, f=0.65 (H−1→LUMO) | 425.2 nm, f=0.62 | **576.8 nm** (S2) |
| HSO3⁻ adduct | 803.1 nm, f=0.11 | 584.2 nm, f=0.007 (dark) | 442.5 nm, f=0.68 | **442.9 nm** (S3) |
| H₂O₂ product | 703.1 nm, f=0.53 | 569.1 nm, f=0.67 | 444.9 nm, f=0.009 | **569.6 nm** (S2) |

**Frontier-orbital fragment weights (xTB GFN2/ALPB(DMSO) molden projections):**

| Species | Orbital | Diarylamine donor | Xanthene | Linker | Quinolinium + arm |
|---|---|---|---|---|---|
| Parent | HOMO | **0.892** | 0.063 | 0.010 | 0.021 |
| Parent | LUMO | 0.022 | 0.391 | **0.130** | 0.452 |
| Adduct | HOMO | 0.094 | **0.605** | 0.044 | 0.134 |
| Adduct | LUMO | 0.002 | 0.076 | **0.037** | 0.831 |
| Product | HOMO | **0.883** | 0.069 | 0.011 | 0.023 |
| Product | LUMO | 0.024 | 0.399 | **0.128** | 0.443 |

→ Parent and product share the same donor→acceptor CT character; in the adduct the HOMO relocates onto the xanthene core, the LUMO onto the quinolinium, and the linker drops out of the LUMO (0.130 → 0.037), i.e. the two states live on disconnected fragments.

**Viscosity series (TDA/B3LYP/def2-SVP/CPCM(DMSO) + xTB gaps):**

| Conformer | xTB gap | Brightest state |
|---|---|---|
| Planar (φ₂=166°) | 0.814 eV | S2 538.3 nm, f = 1.048 |
| φ₂ = 45° | — | 12 roots all < 0.47 eV, dark |
| φ₂ = 90° | 0.009 eV | no bright root in 400–750 nm; SCF → near-degenerate charge-separated solution, GS +3.9 Eh above planar |

**Reaction energies (GFN2-xTB/ALPB(DMSO), identity support only):**
* P⁺ + HSO3⁻ → adduct: ΔE = +0.0219 Eh = **+57.5 kJ/mol**
* Ar‑B(pin)⁺ + H₂O₂ → Ar‑OH⁺ + pinB‑OH: ΔE = +0.0141 Eh = **+37.1 kJ/mol** (GFN2 is unreliable for B–O energetics; the experimental reaction is strongly exergonic under basic H₂O₂ — this value supports the *identity* of the product, not its thermodynamics)

## 4. Molecular account of the three responses

**Bisulfite (green channel).** HSO3⁻ attacks the vinylogous Michael acceptor at C34 of the C34=C35 linker; the resulting zwitterionic β‑sulfonate is the responsive species. The double bond is destroyed, the two chromophore halves twist to ~97°, the linker leaves the LUMO, and the main band jumps from 576.8 to 442.9 nm. The lowest state (803.1 nm, f = 0.11) is a weak, fragmented CT transition between orbitals localized on disconnected halves. Distinguishable optical behavior follows directly: a large blue shift plus a strongly weakened low-energy transition.

**Hydrogen peroxide (orange channel).** H₂O₂ oxidatively converts the aryl pinacol boronate into a phenol; the responsive species is the phenol cation with an intact, planar D–A chromophore. Its main band (569.6 nm) and S1 (703.1 nm, f = 0.53, slightly brighter than the parent's 0.43) are essentially the parent's, so the response is *not* a conjugation change but a peripheral substituent exchange on the acceptor arm.

**Viscosity (red channel).** The intact probe is planar in its relaxed state but has soft torsional coordinates about the single bonds flanking the E linker. Twisting about C35–C36 collapses the frontier gap (0.814 → 0.009 eV at xTB level) and at the DFT level drives the SCF into a near-degenerate charge-separated solution whose low roots are dark sub-eV states — the bright visible CT band disappears. This identifies the conformational coordinate that controls non-radiative decay: rotation of the quinolinium arm decouples donor and acceptor. Increasing glycerol content slows/freezes this torsional motion, so the planar, bright, emissive CT state (the red channel) dominates at high viscosity. **This is a static account**: it establishes the conformational coordinate and its electronic consequence, and it deliberately makes no claim about reaction rates, a viscosity law, or quantitative fluorescence yields.

## 5. Strength and limits of the interpretation

* *Strength:* the three species were computed at the same level with an identical main-band definition; the structural changes (bond lengths, torsions) and the orbital fragment analysis independently corroborate the state characters; the direction and relative magnitude of the spectral shifts are internally consistent.
* *Limits:* TDDFT B3LYP/def2-SVP CT energies carry ~0.2–0.3 eV uncertainty; the adduct regiochemistry/protonation was resolved chemically but not exhaustively computed; Br⁻ is treated only implicitly; GFN2-xTB B–O energetics are unreliable (reaction energies used for identity only); the twisted-conformer SCF solutions are near-degenerate, so their low roots are qualitative; no vibronic structure, temperature, emission spectra, frequencies, transition states, excited-state surfaces or trajectories were computed (out of scope); fluorescence channel colors are inferred from absorption-band positions and state characters, not computed emission.

## 6. Artifact paths

All primary artifacts are listed in `report/results.json` (`reproducibility.artifact_index`). Key files:

* Structures: `outputs/probe_P_cation_xtbopt.xyz`, `outputs/hso3_adduct_xtbopt.xyz`, `outputs/h2o2_oxidized_xtbopt.xyz`, `outputs/probe_P_cation_phi2_45.xyz`, `outputs/probe_P_cation_phi2_90.xyz`
* SMILES definitions: `outputs/probe_P_cation.smi`, `outputs/probe_P_hso3_adduct.smi`, `outputs/probe_P_h2o2_oxidized.smi`
* Excited states: `outputs/tddft_states_parent.json`, `outputs/tddft_states_hso3_adduct.json`, `outputs/tddft_states_h2o2_oxidized.json`, `outputs/tda_states_parent_planar.json`, `outputs/tda_states_parent_phi2_45.json`, `outputs/tda_states_parent_phi2_90.json`
* Spectra and band comparison: `outputs/spectrum_parent.json`, `outputs/spectrum_hso3.json`, `outputs/spectrum_h2o2.json`, `outputs/main_band_comparison.json`, `outputs/main_band_table.csv`
* Orbital character: `outputs/fragment_orbital_analysis.json`, `outputs/fragment_weights_table.csv`, molden files `outputs/*_molden.input`
* Reaction energies: `outputs/reaction_energies.json`
* Managed analyses: `code/fragment_orbital_analysis.py`, `code/main_band_analysis.py`
* Original job outputs: `outputs/execution_jobs/<job_id>/` (ORCA and xTB logs, e.g. `outputs/execution_jobs/job_7118af9a55f94f139794f25efade4602/`)
