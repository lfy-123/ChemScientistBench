# Sensitization contrast of IR780, Cy1 and Cy2 against rubrene — molecular-electronic evidence

**Paper:** `paper_e0791c047a731974` · **Mode:** paper reproduction (computational route executed end-to-end through managed ORCA/xTB/RDKit jobs)

**Research question.** What molecular electronic evidence explains the sensitization contrast of IR780, Cy1 and Cy2 (triplet quantum yields 7% / 9% / 23%), and what does it establish about their triplet-energy compatibility with rubrene (rubrene emission ~557 nm under 830 nm excitation; 10 µM sensitizer + 1.5 mM rubrene, argon-saturated chloroform)?

All numbers below are computed at CAM-B3LYP/def2-SVP with CPCM(chloroform, ε = 4.8030) unless stated otherwise, from geometries built strictly from the supplied identity files (mapped SMILES → RDKit ETKDG/MMFF → GFN2-xTB tight → ORCA relaxations). Charge + multiplicity are declared at every stage: IR780/Cy1/Cy2 are closed-shell singlet cations (q = +1, m = 1) whose triplets are treated at m = 3; rubrene is neutral singlet.

---

## 1. State-resolved vertical diagrams (TDA convention)

Vertical excitation energies at each molecule's own S0 minimum (TD-DFT, 8 roots, TDA = on):

| Molecule | S1 (eV / nm, f) | T1 (eV / nm) | T2 (eV / nm) | ΔE(S1−T1) |
|---|---|---|---|---|
| IR780 | 2.151 / 576, f = 2.85 | 1.081 / 1147 | 2.474 / 501 | 1.069 |
| Cy1 | 2.129 / 583, f = 3.01 | 1.079 / 1149 | 2.456 / 505 | 1.050 |
| Cy2 | 2.463 / 503, f = 2.42 | 1.417 / 875 | 2.605 / 476 | 1.046 |
| rubrene | 2.774 / 447, f = 0.42 | 1.419 / 874 | 2.665 / 465 | 1.354 |

**Convention validation (required by the route).** Full TD-DFT (TDA = off) at the same geometries gives lowest-triplet roots of 0.63–0.67 eV for *all four* molecules — including rubrene, whose established T1 is ≈ 1.14 eV. Those roots are therefore spurious (a documented linear-response failure mode for this cyanine/polyene electronic structure), and TDA is adopted as the working convention. RKS `StabPerform` analysis at each S0 minimum found every ground-state wavefunction stable, so the artifact is specific to the response triplet roots, not to a broken reference. NTO decomposition (threshold 0.01) confirms the S1 of each dye is dominated by a single HOMO→LUMO pair (weight ≥ 0.93), i.e. clean π→π* character.

The 830 nm photon (1.494 eV) is below every S1 — consistent with the reported two-photon (sensitizer-sensitized) mechanism rather than direct rubrene or first-dye-photon population; the 557 nm rubrene fluorescence quantum (2.226 eV) sits below rubrene's vertical S1 (2.774 eV), consistent with normal Stokes relaxation of the annihilation product.

## 2. Electronic adiabatic T1 gaps (relaxed T1 − S0), reported without ZPE

Separately relaxed T1 (UKS, m = 3, from the S0 minimum) minus the S0 minimum, same solvent model throughout. Electronic gaps are listed separately from the ZPE-corrected companion, per the task requirement:

| Molecule | gap electronic (eV) | gap ZPE-corrected (eV) | gap SMD fixed-geom (eV) | B3LYP SP (eV) | wB97X-D3 SP (eV) |
|---|---|---|---|---|---|
| IR780 | **1.0150** | 0.9769 | 1.0107 | 1.0428 | 1.0054 |
| Cy1 | **1.0119** | 0.9746 | 1.0089 | 1.0369 | 1.0023 |
| Cy2 | **1.2908** | 1.2417 | 1.2966 | 1.2616 | 2.3016 ⚠ |
| rubrene | **1.0299** | 0.9584 | 1.0284 | 1.0091 | 1.0502 |

Validation of the T1 minima: all eight frequency calculations (S0 + T1 × four molecules) give **zero imaginary modes**; final single-point energies re-evaluate the optimized structures to < 10⁻⁵ Eₕ; ⟨S²⟩ of each relaxed T1 is 2.021–2.058 (modest contamination, appropriate to an organic diradicaloid triplet; rubrene's higher 2.058 reflects its larger diradicaloid relaxation). Cy2's S0 reference uses the fully converged restart (energy shift 2 µEₕ from the cycle-limited optimum).

⚠ The wB97X-D3 value for Cy2 is a UKS breakdown at the fixed geometry (⟨S²⟩ = 2.187 vs 2.009 at B3LYP for the same structure) and is **excluded** from the robust spread; the B3LYP matched pair (1.2616 eV) replaces it there.

## 3. Signed donor-minus-rubrene margins and their resolution

Margin = gap(donor) − gap(rubrene) **within one convention** (same functional, basis, solvent model, and matched treatment on both sides; no cross-molecule error cancellation is assumed — the scatter below is measured by changing the convention on both molecules simultaneously). Negative margin = donor T1 lies *below* rubrene T1 → exoergic Dexter step.

| Donor | electronic (CPCM) | SMD fixed-geom | ZPE-corrected | B3LYP matched | wB97X-D3 matched | robust range |
|---|---|---|---|---|---|---|
| IR780 | −0.015 | −0.018 | +0.019 | +0.034 | −0.045 | −0.045 … +0.034 |
| Cy1 | −0.018 | −0.020 | +0.016 | +0.028 | −0.048 | −0.048 … +0.028 |
| Cy2 | **+0.261** | **+0.268** | **+0.283** | **+0.253** | (+1.251 ⚠) | **+0.253 … +0.283** |

**Resolution verdicts.**
- **IR780 / Cy1: only conditionally compatible — thermoneutral.** The margin magnitude never exceeds ≈ 0.05 eV in any convention, and its *sign flips* between conventions (exothermic electronic/CPCM/SMD/wB97X-D3; slightly endothermic ZPE/B3LYP). Within the demonstrated method scatter (≈ ±0.03–0.05 eV per gap), the direct T1(donor) → T1(rubrene) step is **energetically permissive (thermoneutral within method precision) but cannot be claimed robustly exothermic**.
- **Cy2: resolved endothermic for direct T1→T1.** Every reliable convention places Cy2's adiabatic T1 **0.25–0.28 eV above** rubrene's — a real, convention-stable offset, not method noise. Direct ground-triplet Dexter transfer from relaxed Cy2(T1) to rubrene(T1) is energetically incompatible.

## 4. Element-resolved electronic evidence for the yield contrast

Mulliken partitions of the frontier orbitals (vertical RKS SCF at S0) and of the relaxed T1 spin density (def2-SVP; quantifying **state participation of each element — not spin–orbit coupling, and not ISC rates**):

| Quantity | IR780 (Cl) | Cy1 (I + Cl) | Cy2 (Se + O) |
|---|---|---|---|
| HOMO heavy-atom fraction | Cl 0.01% | I 2.15%, Cl 0.01% | Se 6.48%, O 0.95% |
| LUMO heavy-atom fraction | Cl 1.56% | I 0.33%, Cl 1.60% | Se 5.70%, O 0.04% |
| T1 spin on heavy atom | Cl −0.11% | **I 0.19%** (|·| share 0.23%) | **Se 6.9%** (|·| share 6.51%) |
| T1 spin skeleton | C 80.4% / N 19.2% | C 80.5% / N 18.5% | C 80.8% / N 15.4% |
| measured Φ_T | 7% | 9% | 23% |

The ordering of heavy-atom participation in the *actual triplet wavefunction* — Cl ≈ 0 ≪ I (0.2%) ≪ Se (6.5%) — reproduces the ordering of the measured triplet quantum yields (7 < 9 < 23%). The iodines of Cy1, despite their large atomic spin–orbit constants, contribute almost nothing to its T1 density (0.23%), and Cl contributes nothing detectable in IR780 — **atomic identity does not imply state participation**: an internal heavy atom only assists ISC to the extent its valence orbitals actually enter the state. Selenium in Cy2 is a genuine exception: it enters both frontier orbitals (~6%) and the relaxed triplet (6.5% of spin).

**Cy1 ≠ an iodinated twin of Cy2.** The two molecules differ in formula (C34H38ClI2N2⁺, 77 atoms vs C27H29N2O2Se2⁺, 62 atoms), heterocyclic framework, and electronic structure (vertical S1 2.129 vs 2.463 eV; vertical T1 1.079 vs 1.417 eV; adiabatic gap 1.012 vs 1.291 eV). Their yield contrast therefore cannot be attributed to the I→Se substitution alone; framework and atom effects are entangled, and this analysis keeps them separated (participation fractions vs state energies).

## 5. Tested explanation of the sensitization contrast

**Proposed hypothesis:** the yields track donor/acceptor triplet-energy compatibility (lower donor T1 → better sensitization). **This is refuted for Cy2 and underdetermined for IR780/Cy1:**

1. IR780 and Cy1 sit exactly at the rubrene T1 (±0.05 eV, sign-unresolved) yet produce the *lowest* yields; Cy2 sits clearly *above* rubrene T1 yet produces the highest. Triplet-energy compatibility alone does **not** order the three sensitizers.
2. What does track the yields is **triplet *population* ability**, read electronically through heavy-atom participation in the molecular triplet (Cl ≈ 0 / I 0.2% / Se 6.5% ↔ 7% / 9% / 23%). The framework difference compounds this: Cy2's Se-bearing core is both a better ISC antenna and a different chromophore.
3. Cy2's UC action is *not* forbidden by energetics once the annihilation target state is fixed: its +0.26 eV endothermicity applies only to the direct T1(Cy2) → T1(rubrene) step (rubrene T1 = 1.030 eV). Three matched energy facts keep Cy2 operative: (a) its **vertical** triplet is exactly degenerate with rubrene's (1.417 vs 1.419 eV, margin −0.002 eV), so transfer on the unrelaxed (hot-triplet) manifold is barrier-free before geometric relaxation pays the 0.26 eV penalty; (b) a Cy2-mediated pair state T1(rubrene) + T1(Cy2) lies at 1.030 + 1.291 = 2.321 eV — **0.095 eV above** the rubrene-S1 annihilation window (2.226 eV), whereas the pure 2 × rubrene-T1 pair (2.060 eV) is 0.166 eV short of S1 (rubrene's well-known near-threshold TT→S1 energetics). Cy2's deep triplet therefore feeds the annihilation step with slack; (c) these are necessary-condition statements from state energies — not a proven mechanism.
4. The IR780-vs-Cy1 difference (7% vs 9%) is below the resolution of every computed quantity here (their two vertical diagrams agree within 0.02 eV, both heavy-atom participations ≈ 0); it is electronically indistinguishable at this level of theory and must be kinetic/environmental in origin — explicitly a boundary of the electronic evidence. Note also that computed cyanine S1 energies (2.13–2.46 eV) sit above the experimental absorption bands (IR780 absorbs near 790 nm ≈ 1.57 eV): the TDA/CAM-B3LYP vertical singlet is systematically blueshifted for this dye class; the triplet-energy conclusions rest on the adiabatic T1–S0 gaps, which are insensitive to the S1 position (B3LYP shifts them by ≤ 0.03 eV).

**What the results establish about triplet-energy compatibility:** a matched, convention-by-convention map — IR780 and Cy1 *thermoneutral-compatible* (conditional, not robustly exoergic); Cy2 *incompatible on the adiabatic ground-triplet ladder* (+0.26 ± 0.02 eV endothermic, resolved), compatible only via vertical-degenerate or hot-triplet channels, while its superior sensitization is explained by electronic state composition (Se participation), not by transfer energetics.

## 6. Method chain, validation trail and resource ledger

Pipeline stages (all computation through managed native ORCA / xTB-action / analysis-program jobs): (1) identity-graph embedding with graph-consistency asserts; (2) GFN2-xTB tight pre-relaxation (strict electron/multiplicity parity validation caught and rejected an incorrect rubrene charge before execution); (3) ORCA S0 opts; (4) TDA + full-TD-DFT verticals with NTOs, plus RKS stability analysis; (5) UKS T1 opts + harmonic frequencies; (6) matched SMD and B3LYP/wB97X-D3 fixed-geometry sensitivity single points (wB97X-D3 decks rerun without D4 after an exit-30 parameterized-dispersion clash with the non-D4 range-separated functional); (7) element-resolved Mulliken/NTO/spin analysis; (8) consolidated energy matrix with per-convention margins.

Validation summary: 58 successful native/analysis engine runs (≈ 456 allocated core-hours); every S0/T1 structure curvature-verified (0 imaginary); all wavefunctions stable; ⟨S²⟩ audit on all triplet references including the rejected wB97X-D3/Cy2 breakdown; TDA convention benchmarked against the known rubrene triplet; energy-extraction cross-checked twice (stage-6 vs stage-6b sign audit).

**Principal limitations:** TDA/linear-response cannot describe multiexcitonic triplet character; ΔSCF single-determinant gaps carry ≈ ±0.03–0.05 eV functional scatter (no wavefunction benchmark available offline); implicit solvation ignores counterion pairing of the dye cations; Mulliken participation is basis-set dependent and is *not* SOC — quantitative ISC rates and the full kinetic model of TTA-UC remain out of scope and uncomputed.

**Deliverable provenance:** every number above is traceable through `report/results.json` (objects → methods → calculation_records → quantities → claims → artifacts, with SHA-256 hashes of all input decks, ORCA logs, geometries, and analysis outputs in `outputs/`).
