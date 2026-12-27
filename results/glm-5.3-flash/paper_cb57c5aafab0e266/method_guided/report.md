# Molecular and electronic account of probe P's three distinct responses

**Probe P** is a bromide salt of a singly charged, N-benzylated 4-substituted quinolinium dye: a xanthene core bearing a para-diphenylamino donor, joined by an **E-vinylene linker** to the 4-position of a quinolinium ring whose N carries a para-boronate-benzyl (Bpin) group. This report answers, at the molecular and electronic level, why bisulfite gives a green fluorescence enhancement, hydrogen peroxide an orange enhancement, and increasing viscosity (PBS–glycerol) a red enhancement.

All computational evidence was produced through managed tools only (managed Action executions, native jobs, and audited programmable analysis jobs with `JobContext`), with strict electronic-state preflight of every submission.

---

## 1. Response species: connectivity and charge states resolved independently

| Species | Construction | Formula | Charge | Optimized geometry |
|---|---|---|---|---|
| **P_dye** (intact probe dye) | mapped SMILES as given, Br⁻ kept separate | C55H50BN2O3⁺ | +1 (quinolinium) | `outputs/species_build/P_dye_xtbopt.xyz` |
| **BS_regioA** | HSO₃⁻ added across linker C34=C35; H on C35, SO₃⁻ on C34 | C55H51BN2O6S | 0 (zwitterion: quinolinium +1 / sulfonate −1) | `outputs/optimized/BS_regioA_xtbopt.xyz` |
| **BS_regioB** | opposite regio-orientation: H on C34, SO₃⁻ on C35 | C55H51BN2O6S | 0 (zwitterion) | `outputs/optimized/BS_regioB_xtbopt.xyz` |
| **Pox_quin** | aryl-Bpin → phenol/phenoxide, then N-benzyl 1,6-elimination; benzyl-Bpin fragment (maps 40–55) removed, quinolinium n⁺ → neutral quinoline | C42H32N2O | 0 | `outputs/species_build/Pox_quin_xtbopt.xyz` |

Key bookkeeping facts (full audit in `outputs/species_build/build_summary.json`, `outputs/species_build/bisulfite_rebuild_summary.json`):

- The bisulfite channel is **net-neutral**: the +1 chromophore is balanced by the sulfonate of the added HSO₃⁻; the bisulfite H sits on the complementary linker carbon. RDKit cannot infer H on a carbon switching sp2→sp3 with three heavy neighbours, so the H was added as an explicit atom after sanitization — both adducts are even-electron (464 e⁻) and multiplicity-1 valid.
- The peroxide channel **neutralizes the chromophore**: quinolinium +1 → neutral quinoline (C42H32N2O), with the eliminated benzyl-phenolate leaving group tracked explicitly in the representation (retained in the P_dye/BS models, removed from Pox_quin).
- The E linker stereochemistry is preserved in P_dye and Pox_quin (optimized dihedrals −0.2° and −0.7°) and is destroyed only by the bisulfite addition itself. No species combines analytes.

Both bisulfite regio-orientations were carried through as unranked candidates; at the GFN2-xTB level BS_regioA lies **9.0 kcal/mol** below BS_regioB, but no selectivity claim is made (barriers are out of scope).

## 2. Absorption-band comparison under one consistent definition

**Method (identical for all species):** TDDFT **wB97X-D4/def2-SVP, CPCM(water), 40 singlet roots** on GFN2-xTB geometries, ORCA 6.1.1. Spectra broadened with a **Gaussian, FWHM 0.3 eV**; the **main band is the maximum of the identically broadened envelope within 400–750 nm** (3.100–1.653 eV). Coverage to ~170–185 nm (40 roots) guarantees the in-window maximum is a true window maximum, and all weak low-energy states are retained.

| Species | Main band in 400–750 nm | Envelope intensity | Global envelope max | S1 | Frontier gap |
|---|---|---|---|---|---|
| P_dye | **568.6 nm (2.181 eV)** = S1 | **1.621** | 568.6 nm | 568.6 nm, f=1.621 | 5.621 eV |
| BS_regioA | **none** (edge 400 nm, I=0.103) | — | 338.1 nm, I=1.191 | 338.6 nm, f=1.180 | 7.539 eV |
| BS_regioB | **none** (edge 400 nm, I=0.085) | — | 331.1 nm, I=1.099 | 340.6 nm, f=0.774 | 6.384 eV |
| Pox_quin | **402.8 nm (3.078 eV)** = S1 | **1.108** | 296.6 nm (I=1.13, out of window) | 402.6 nm, f=1.108 | 6.728 eV |

Data: `outputs/analysis/absorption_bands_summary.json`, `outputs/uvvis_envelope_summary.json`, `outputs/analysis/consolidated_photophysics.json`.

## 3. Spatial electronic character: fragments, orbitals, and per-state charge transfer

Fragment-resolved **exact Mulliken gross MO populations** were computed from the ORCA MO coefficients and overlap matrix, P_A(k) = Σ_{μ∈A} C_μk (S·C_k)_μ, with masks defined by atom-map number and heavy-atom ordering verified by element anchors in every job (`outputs/analysis/electronic_fragment_analysis_v4.json`). Per-state charge transfer Δq_A = Σ w·(pop_A(virt) − pop_A(occ)) is tabulated in `outputs/analysis/state_charge_transfer_v4.json`.

- **P_dye (intact):** HOMO is delocalized over xanthene (0.443), donor (0.290), vinylene (0.123) and quinoline (0.122); LUMO sits on quinoline (0.444) + xanthene (0.353) + vinylene (0.174). S1 is a **long-range donor→quinolinium ICT state**: Δq donor −0.333 e, quinoline +0.309 e — the strongly allowed, red 568.6 nm band.
- **BS adducts:** the saturated linker breaks the donor→acceptor conjugation. RegioA: LUMO moves entirely to the xanthene (0.768; quinoline 0.002) and S1 is xanthene-donor-localized (Δq donor −0.293 → xanthene +0.284; quinoline < 0.01). RegioB: LUMO is quinoline-localized (0.869) but disconnected from the donor HOMO (xanthene 0.566 + donor 0.397); the quinoline-acceptor state is S2 (3.889 eV, Δq quinoline +0.327) while S1 remains xanthene-localized. Frontier gaps widen by 0.8–1.9 eV; all strong bands leave the visible window.
- **Pox_quin (neutral quinoline):** frontier gap 6.728 eV (LUMO raised −1.494 → −0.286 eV by neutralization); LUMO on xanthene (0.441) + quinoline (0.347) + vinylene (0.169); S1 keeps moderate fragment-spanning ICT (Δq donor −0.187, quinoline +0.259) and stays a strong in-window band at 402.8 nm.

**Lowest-state vs visible-band character:** in P_dye and Pox_quin the lowest and visible-band states coincide (S1 = main band) and are fragment-spanning ICT states; in the bisulfite adducts the lowest states are localized on the xanthene-donor unit and the quinoline-acceptor states lie higher (regioB) or carry negligible intensity in-window (regioA).

## 4. The three responses

### Bisulfite → green enhancement (conjugation-breaking addition)
Bisulfite adds across the E-vinylene linker (both regio-orientations, explicit H/charge bookkeeping, net-neutral zwitterion). The π-bridge between the xanthene-donor chromophore and the quinolinium acceptor is removed: the 568.6 nm ICT band vanishes from the visible window, strong absorption retreats to 338/331 nm, and the frontier gap widens (5.621 → 6.384–7.539 eV). The surviving xanthene-donor chromophore with localized excitations replaces the parent's strongly coupled, low-energy ICT state — the molecular switch behind the green channel.

### H2O2 → orange enhancement (boronate oxidation + N-benzyl elimination)
Oxidation of the aryl-Bpin to phenol/phenoxide enables N-benzyl 1,6-elimination with explicit proton/charge bookkeeping: quinolinium +1 → **neutral quinoline** chromophore C42H32N2O. Neutralization raises the acceptor level and **blue-shifts the main band from 568.6 to 402.8 nm** while retaining a strong in-window ICT band (I = 1.108) — an intact but electronically shifted chromophore, distinct from both the parent and the bisulfite adducts.

### Viscosity → red enhancement (static rotor account of the intact probe)
The optimized intact probe (no chemical change in this channel) contains exactly the low-barrier single-bond rotors a viscous medium would immobilize: **N-phenyl dihedrals 83.9–99.7°** (near-orthogonal donor phenyls), a **50.5° quinolinium–benzyl C–N torsion**, and a **fragmented π-system** (largest conjugated fragment 27 of 51 sp² carbons, 10 fragments; `outputs/analysis/viscosity_structure_summary.json`). Its S1 is the strongly ICT, red-emitting 568.6 nm state. Increasing PBS–glycerol viscosity restricts these large-amplitude torsions, suppressing the torsional non-radiative pathway of the ICT state — the restricted-intramolecular-motion (RIM) account. This is **static ground-state evidence**: kinetics, viscosity laws, and excited-state torsional surfaces are excluded by scope, so the RIM link is mechanistic, not a rate law.

**How far a common explanation applies:** the three responses share only the xanthene-donor chromophore. Bisulfite acts by *destroying* the ICT conjugation, peroxide by *shifting* it through chromophore neutralization, and viscosity by *retarding the motion* of the intact ICT chromophore. The response species, charge states, and band positions are all distinct; no common molecular species or mechanism is imposed.

## 5. Calculation sequence (all through managed tools)

1. **Model building** — RDKit (managed programmable job): mapped-SMILES parsing, ETKDGv3 embedding, graph edits with explicit H/charge accounting. Artifacts: `outputs/species_build/build_summary.json`, `outputs/smiles/*.txt`.
2. **GFN2-xTB optimization** — managed `optimize_geometry` Action (xtb backend, optimization_level normal): all four species converged (gnorm ≤ 9.1×10⁻⁴).
3. **TDDFT** — managed `calculate_excited_states` Action on ORCA 6.1.1 (wB97X-D4/def2-SVP, CPCM water, 40 singlet roots; charge/multiplicity from xyz metadata). orca_2json JSON exports (MO coefficients, basis, S-matrix) retained per job.
4. **Envelope spectra** — managed programmable job: Gaussian FWHM 0.3 eV, main band = in-window envelope maximum.
5. **Fragment electronics** — managed programmable job (v4, anchors-verified atom ordering): exact Mulliken fragment populations + TD-DFT transitions.
6. **Structure/conjugation/torsion analysis** — managed programmable jobs: linker metrics, sp² census, conjugated-fragment perception, N-centered torsions.

Recorded failed/cancelled submissions (not used as evidence): one cancelled bisulfite-era job and two Pox_quin TDDFT memory-limit failures (65536 MB, 24576 MB); the successful Pox_quin run used cpu_cores=8, memory_mb=61440.

## 6. Limitations

Vertical TDDFT on xTB ground-state geometries with implicit CPCM(water) solvent (experiments: PBS/50% DMSO or PBS–glycerol); counterion excluded from the QM region; no emission, vibronic, or quantum-yield calculation; no barriers/TS for the addition or elimination steps; bisulfite regio-orientations ranked only by 9.0 kcal/mol xTB energy difference; the viscosity account is static structural/electronic evidence supporting RIM, not a kinetic model. See `results.json` limitations for the complete list.

## 7. Reproducibility

Software: RDKit; xtb 6.7.1 (GFN2); ORCA 6.1.1; NumPy analysis under managed programmable jobs. One identical protocol per stage for all species. Full artifact index in `results.json` (`reproducibility.artifact_index`), including per-species mapped SMILES (`outputs/smiles/`), optimized geometries, and every analysis JSON/CSV.
