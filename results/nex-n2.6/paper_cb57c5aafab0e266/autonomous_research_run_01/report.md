# Probe P: molecular accounts of the bisulfite, peroxide and viscosity responses

**Direct answer.** All three responses of probe P are modulations of one and the same excited state — the bright donor(xanthene-NPh₂)→acceptor(quinolinium) intramolecular charge-transfer (ICT) state at ~2.31 eV (537.8 nm, f = 1.71) of the intact cation. The three stimuli act on three different parts of that framework, which is why the channels are distinct:

1. **Bisulfite → green channel.** HSO₃⁻ adds across the linker C34=C35 (Michael-type addition, one H plus one SO₃⁻ across the double bond). This *covalently breaks* the donor–π–acceptor conjugation. The bright visible ICT transition collapses (f drops from 1.71 to 0.05/0.02) and the principal absorption moves to the UV (352–355 nm, donor-localized). The lowest remaining state of the adduct is a weak, blue-shifted donor→acceptor CT state (417 nm for BSA_A, 481 nm for BSA_B) — the source of the green emission. The thermodynamic adduct is **BSA_B (SO₃⁻ on the acceptor-side carbon C35)**, 4.83 kcal/mol below BSA_A; both regioisomers give the same photophysical account, so the green-channel conclusion is independent of the regioselectivity debate.
2. **H₂O₂ → orange channel.** Oxidation of aryl-B(pin) → phenol (species OX) does *not* interrupt the chromophore: the S1 of OX is the same bright ICT state at 535.8 nm (f = 1.67), essentially identical to P (537.8 nm, f = 1.71), with equally similar UV bands (372.7/333.7 nm vs 374.6/333.2 nm). The orange response is a **modulation of the intact dye's red ICT state** (slightly blue-shifted, slightly weakened after donor substitution), not a new emissive species.
3. **Viscosity → red channel.** Static evidence identifies which torsion matters. Donor-side twisting (D1, C17-C18-N19-C20) has a shallow ground-state profile (minimum ~30°, perpendicular only +6.4 kcal/mol above the minimum) and **keeps S1 bright at every angle** (f = 1.73–1.80; 549.0 nm planar → 525.6 nm perpendicular): it gates the *color*, not the brightness. Twisting about the linker double bond (D3, C34=C35 → 90°) **extinguishes the visible band entirely** (no state in 400–750 nm with f > 0.04) — the classic dark TICT configuration of hemicyanine dyes. Viscosity-dependent red enhancement is therefore consistent with suppression of linker torsion (a kinetic/dynamic effect on the nonradiative decay channel), while a *static donor-twist dark-state* account is excluded by the computed surfaces.

**How far does the common explanation apply?** At the framework level it applies fully: every channel is the same ICT state being perturbed. At the mechanism level the explanations genuinely differ — covalent interruption (bisulfite), donor substitution (peroxide), conformational/dynamic gating (viscosity). There is no single molecular change that accounts for all three.

---

## 1. System, connectivity and charge states

All structures were built from the supplied mapped SMILES (atom maps 1–62; linker C34=C35; E-configuration retained). The salt is the bromide of the P cation; the computations treat the dye cation (implicit water) and the neutral adducts.

| species | formula | charge | connectivity |
|---|---|---|---|
| P | C55H50BN2O3⁺ | +1 | intact hemicyanine: xanthene/triarylamine donor – trans-CH=CH – N-benzyl-4-(Bpin)quinolinium acceptor |
| OX | C49H39N2O2⁺ | +1 | H₂O₂ product: aryl-B(pin) → aryl-OH; π-system otherwise intact |
| BSA_A | C55H51BN2O6S | 0 | bisulfite adduct, SO₃⁻ at C34 (donor side), H added at C35 |
| BSA_B | C55H51BN2O6S | 0 | bisulfite adduct, SO₃⁻ at C35 (acceptor side), H added at C34 |

Both adducts are the cationic dye plus one HSO₃⁻ across C34=C35 (net neutral); they differ only in which carbon carries the sulfonate. Saturating the double bond is what removes the π-conjugation between donor and acceptor.

## 2. Methods (see `report/results.json` → `reproducibility` for full settings)

- **Structures:** RDKit mapped-SMILES editing → ETKDG/MMFF94 conformers (150 per species, 0.5 Å RMSD prune) → GFN2-xTB (tblite/ASE, gas phase) ranking + refinement.
- **Geometry optimizations:** ORCA 6.1.1, r2SCAN-3c, C-PCM(water), Normal convergence, strict charge/multiplicity declaration (+1 for P/OX, 0 for the adducts; all singlets).
- **Excited states:** TDA-TDDFT, CAM-B3LYP/def2-SVP, C-PCM(water), 30 singlet roots, on the optimized geometries; wavefunctions exported via `orca_2json`.
- **Analysis:** per-MO diagonal atom populations → fragment-resolved hole/particle weights; Gaussian-broadened absorption envelope (**FWHM = 0.30 eV**); **main band = envelope maximum within 400–750 nm** (low-energy weak states and out-of-window bands retained in the state tables).
- **Torsions:** GFN2-xTB relaxed scans (15° chain, exact rigid pre-rotation, FixInternals constraints); TDA-TDDFT single points at selected scan geometries; one constructed 90° linker-twist geometry (rigid rotation, no optimization).

## 3. Bisulfite response (green channel)

**Regioisomer decision (relaxed r2SCAN-3c/C-PCM water, identical formula/charge):**

```
E(BSA_A) = -3110.033766578538 Ha   (SO3- at C34)
E(BSA_B) = -3110.041467543448 Ha   (SO3- at C35)
ΔE = E(B) - E(A) = -0.007700964910 Ha × 627.509474 kcal/mol/Ha = -4.833 kcal/mol
→ BSA_B lower by 4.83 kcal/mol (≈ 3.5×10³ : 1 at 298 K)
```

Earlier comparisons were discarded as unreliable: GFN2 gas phase favored A by 12.9 kcal/mol, and r2SCAN-3c *single points on unrelaxed GFN2 geometries* favored B by 7.9 kcal/mol — neither evaluated energies on geometries optimized at the same level. The relaxed comparison above is the decisive one.

**Photophysics (water, vertical TDA-TDDFT):**

| quantity | P | OX | BSA_A | BSA_B |
|---|---|---|---|---|
| S1 energy (eV / nm) | 2.305 / 537.8 | 2.314 / 535.8 | 2.972 / 417.2 | 2.579 / 480.8 |
| S1 f | 1.707 | 1.673 | **0.053** | **0.024** |
| main band, 400–750 nm (nm) | 537.9 | 535.8 | 417.0 (edge) | 480.7 |
| principal band, whole spectrum | S1 537.8 nm | S1 535.8 nm | S2 352.2 nm (f=1.00) | S3 354.7 nm (f=0.89) |
| S1 hole / particle (donor/acceptor) | 0.79 / 0.45 | 0.79 / 0.45 | 0.94 / 0.88 | 0.94 / 0.89 |

In P and OX the S1 hole sits on the donor (0.79) — the classic ICT state. In the adducts the S1 becomes an almost pure donor→acceptor CT state (hole 0.94 donor, particle 0.88 acceptor) but with ~30–70× less oscillator strength, and the strong absorption (S2/S3) is donor-localized UV. **The visible ICT band is bleached by the addition — this is the molecular origin of the green channel.**

![Broadened absorption envelopes](report/images/spectra.svg)

## 4. H₂O₂ response (orange channel)

Oxidation removes the electron-poor B(pin) and installs a phenol, but leaves the conjugated donor–π–acceptor scaffold intact. Computed S1: 535.8 nm / f = 1.67 (OX) vs 537.8 nm / f = 1.71 (P); UV bands equally matched (372.7/333.7 vs 374.6/333.2 nm). The orange response is therefore the **same bright ICT state, slightly blue-shifted and slightly weakened** by the donor modification. Because vertical absorption — not emission — was computed, the fine orange-vs-red emission split between the H₂O2 and viscosity channels is assigned inferentially (relaxed-state/Stokes and H-bonding effects on OX are beyond the static vertical calculations; see Limitations).

## 5. Viscosity response (red channel)

- **D1 donor twist (GFN2 relaxed scan, start 33.80°):** 0°: −3.75, 15°: −5.08, 30°: **−5.52 (min)**, 45°: −4.99, 60°: −3.51, 75°: −1.39, 90°: +0.86 kcal/mol. Planar and perpendicular conformations are both thermally accessible (barrier ~6.4 kcal/mol from the minimum to 90°).
- **TDA-TDDFT at the scan endpoints:** planar (0°) S1 = 549.0 nm, f = 1.733; perpendicular (90°) S1 = 525.6 nm, f = 1.798. **S1 stays bright at all donor twists** — donor twisting tunes the band by ~23 nm but does not quench it. A static donor-twist TICT account is therefore *not* supported.
- **D3 linker twist (C34=C35 → 90°, built by rigid rotation of the optimized P):** the visible band collapses — no state in 400–750 nm carries f > 0.04 (`strongest_state_in_window: null`; envelope maximum falls at the window edge, 749.6 nm). The lowest TDA states become near-dark low-energy charge-separated states (S1 0.25 eV, f = 0.0008; diradicaloid — TDA-qualitative only, but π-overlap collapse at a 90° twisted double bond is robust physics).

**Interpretation:** the red-emitting state is the planar bright ICT state; torsion about the linker leads to a dark TICT-like configuration that opens a nonradiative decay channel. High viscosity suppresses that torsion dynamically, enhancing red emission. The viscosity *dependence* itself is kinetic and was not simulated (no TS searches, frequencies or trajectories — not required); what the static calculations establish is *which coordinate* gates the brightness and *which do not*.

![D1 torsion profile](report/images/torsion_D1.svg)

## 6. What was tried and dropped

- **CREST conformational searches** crashed (SIGSEGV in tblite OpenMP) for the large species; replaced by the MMFF94 + GFN2 pipeline above.
- **Full (non-TDA) TDDFT** for OX exceeded the 32 GB job memory limit; TDA with a 96 GB cap was used throughout.
- **D2 core/linker relaxed scan** (C8-C11-C34-C35) produced intact geometries but unphysical GFN2 energies (+185 to +333 kcal/mol; semiempirical SCF instability at twisted geometries). Dropped and documented; the conformational question is covered by D1 + D3.

## 7. Limitations

See `report/results.json` → `limitations`. Principal items: vertical excitations only (no emission/Stokes simulation); TDA/CAM-B3LYP/def2-SVP with implicit solvent; diagonal Mulliken hole/particle approximation; diradicaloid D3 geometry treated only qualitatively; regioselectivity addressed thermodynamically only; no explicit counterion/ion-pair chemistry.

## 8. Reproducibility

Software, settings and the complete artifact index (structure metadata, optimized geometries, per-species photophysics JSONs and state tables, torsion scans, twisted-geometry record, figures, and all analysis codes) are listed in `report/results.json` → `reproducibility`. Key artifacts: `outputs/execution_jobs/job_805b34df3c214921b69d753430e1fc49/outputs/structures/metadata.json`, the four `*_photophysics.json` analyses under `outputs/execution_jobs/<job>/outputs/analysis/`, `outputs/execution_jobs/job_c54b819ede1c4639a3f51b5cdd8b4e40/outputs/torsion/P_D1_scan.json`, and the figures `report/images/spectra.svg` and `report/images/torsion_D1.svg`.
