# Molecular electronic evidence for the IR780 / Cy1 / Cy2 sensitization contrast and its compatibility with rubrene

**Paper:** `paper_e0791c047a731974`
**Question:** What molecular electronic evidence explains the sensitization contrast of IR780, Cy1 and Cy2, and what does it establish about their triplet-energy compatibility with rubrene?

---

## 1. Direct answer

**Why the three sensitizers differ (triplet yields: IR780 7%, Cy1 9%, Cy2 23%).** Two computed electronic factors both favour Cy2, and their ordering reproduces the observed yield ordering:

1. **Heavy-atom participation in the relevant states — not atomic number.** Cy2's two selenium atoms are part of the chromophore ring system and mix directly into the π frontier orbitals that form S1 and T1: they carry **11.4% of the HOMO, 8.2% of the LUMO and 19.8% of the HOMO−1** density, and **10.4% of the relaxed-T1 spin density**. Cy1's two iodine atoms — although heavier (Z = 53 vs 34) — sit as substituents that barely mix with the polymethine π system: **~2.4–3.0% of the HOMO/LUMO** and **~1.1% of the T1 spin**. IR780's chlorine is similar: **0.1–2.7%** and **0.6%**. A pure atomic-number hypothesis (I > Se > Cl ⇒ yield I > Se > Cl) is therefore **refuted by the electronic structure**: Cy1 has the heaviest atoms but Cy2 has the efficient ISC. Spin–orbit coupling acts where the spin density lives — on the ring atoms of Cy2.
2. **A smaller S1–T1 gap.** Vertical S1−T1 separations are **Cy2 0.835 eV < Cy1 0.871 eV < IR780 0.979 eV**, again matching Cy2 > Cy1 > IR780. This is a secondary, reinforcing factor (its spread, 0.14 eV, is near the method's resolution).

**Compatibility with rubrene.** The electronic adiabatic T1 gaps (wB97X-D4/def2-TZVP/CPCM(CHCl₃), isolated molecules, no ZPE) are:

| molecule | E_T1,adiabatic (eV) | donor − rubrene margin (eV) |
|---|---|---|
| IR780 | 0.947 | **−0.168** |
| Cy1 | 0.959 | **−0.157** |
| Cy2 | 1.142 | **+0.027** |
| rubrene | 1.115 | — |

Only **Cy2** lies at or above rubrene's triplet; its margin is slightly exergonic/thermoneutral, while Cy1 and IR780 are endergonic by ≈0.15 eV (≈6 kT at 298 K). The **sign** of every margin is unchanged under a ZPE-corrected convention (Cy2 +0.051, Cy1 −0.137, IR780 −0.148 eV) and under B3LYP-D3BJ at fixed geometries (Cy2 +0.059, Cy1 −0.131, IR780 −0.031 eV). The Cy2 margin is small (~1 kT), so it establishes **conditional thermodynamic compatibility**, not a large resolved driving force — and the comparison says nothing about transfer *rates*, which were not computed.

---

## 2. What was done, and why

The workflow followed `computational_route.md` and consists of six stages. Every scientific calculation ran through the managed Chemistry toolbox layers (native ORCA/CREST/xtb jobs and managed analysis programs); `data/` was read only.

| stage | what | why | software / parameters |
|---|---|---|---|
| 1. Structures | 3D structures from the four supplied mapped SMILES, preserving stereochemistry and explicit H atoms; CREST conformer search | correct starting geometries and dominant conformers | RDKit ETKDGv3 + MMFF94s; **CREST/GFN2-xTB**, ALPB chloroform, `-quick`, correct charge; 12 cores |
| 2. S0 minima | geometry optimizations for all four molecules | S0 reference geometries and E_S0(R_S0) | **ORCA 6.1.1, wB97X-D4/def2-TZVP, CPCM(CHCl₃), RIJCOSX, TightSCF, defgrid3**; def2-ECP on I; 12 cores, 3500 MiB/core |
| 3. Vertical states | TDDFT, 10 singlet + 10 triplet roots at each S0 minimum | required S1/T1/T2 diagram and state identification | same functional/basis/solvent, LR-CPCM non-equilibrium, NTO analysis requested |
| 4. Relaxed triplets | unrestricted (UKS, multiplicity 3) geometry optimizations | adiabatic gaps E_T1(R_T1) − E_S0(R_S0) | same protocol; <S²> monitored (2.026–2.065) |
| 5. Sensitivity | B3LYP-D3BJ single points at fixed geometries; GFN2-xTB Hessians for ZPE | test the margins against functional and energy-convention changes | ORCA B3LYP-D3BJ/def2-TZVP/CPCM(CHCl₃); xtb `--hess --alpb chloroform` |
| 6. Participation | per-atom Mulliken gross populations of frontier MOs (from `orca_2json` MO + overlap export); Löwdin spin populations of T1 | element-resolved heavy-atom participation (SOC proxy) | orca_2json + managed numpy programs; pop_k(A)=Σ_{μ∈A,ν} C_μk S_μν C_νk |

**Method notes and pitfalls handled.**
- ORCA's "Total Energy" excludes the D4 dispersion term; "FINAL SINGLE POINT ENERGY" includes it. All gaps use the latter consistently.
- TDDFT jobs print `FINAL SINGLE POINT ENERGY` = SCF + excitation + D4 — this must **not** be used as E_S0; the S0 reference always comes from the S0 optimization job.
- ORCA numbers triplet roots continuously after the singlets (states 11–20 with `nroots 10`); the parser filters on the printed multiplicity.
- def2-ECP on iodine removes 28 core electrons, so Cy1's HOMO/LUMO are 160a/161a (not 165a/166a); the population program validates every AO→atom mapping and asserts populations sum to 1.
- Three structure-generation attempts failed on RDKit API differences (explicit-H handling) before the working recipe (`SmilesParserParams` with `removeHs=False`) was found; these are recorded as failed attempts, not hidden.

All four identity checks passed exactly (formula, charge, atom count, canonical SMILES): IR780 C₃₆H₄₄ClN₂⁺ (83 atoms), Cy1 C₃₄H₃₈ClI₂N₂⁺ (77), Cy2 C₂₇H₂₉N₂O₂Se₂⁺ (62), rubrene C₄₂H₂₈ (70).

---

## 3. Intermediate results

### 3.1 State-resolved vertical diagram at the S0 minima (eV)

| dye | S1 (f) | T1 | T2 | S1−T1 | state character |
|---|---|---|---|---|---|
| IR780 | 2.076 (f=2.22) | 1.097 | 2.556 | 0.979 | S1/T1: HOMO(144a)→LUMO(145a) ππ* (T1 weight 0.92); T2: HOMO−1→LUMO + HOMO→LUMO+1 |
| Cy1 | 2.326 (f=2.02) | 1.455 | 2.578 | 0.871 | S1/T1: HOMO(160a)→LUMO(161a) ππ* (0.71–0.82); T2 involves I-rich 157a/158a (up to 40% I) |
| Cy2 | 2.217 (f=2.67) | 1.382 | 2.644 | 0.835 | S1/T1: HOMO(143a)→LUMO(144a) ππ* (0.84–0.88); T2: HOMO−1(142a, 19.8% Se)→LUMO + HOMO→LUMO+1 |

T2 lies above S1 for every dye, so the near-resonant ISC channel is S1→T1. These **vertical** energies are geometry-dependent bookkeeping at the S0 minimum — they are *not* the adiabatic gaps of §3.2 and *not* experimental absorption maxima: the computed S1 values exceed the measured λmax of these heptamethine cyanines (~790–830 nm, 1.5–1.6 eV) by ≈0.5–0.6 eV, the expected behaviour of a range-separated hybrid on a long cyanine. Internal comparisons at one level are the meaningful output.

### 3.2 Adiabatic T1 gaps and donor−rubrene margins (eV)

| molecule | E_T1,ad (electronic) | ΔZPE (xtb) | margin (electronic) | margin (ZPE-corr.) | margin (B3LYP, fixed geom.) |
|---|---|---|---|---|---|
| IR780 | 0.9472 | −0.045 | −0.168 | −0.148 | −0.031 |
| Cy1 | 0.9587 | −0.045 | −0.157 | −0.137 | −0.131 |
| Cy2 | 1.1421 | −0.040 | **+0.027** | **+0.051** | **+0.059** |
| rubrene | 1.1152 | −0.065 | — | — | — |

Rubrene's computed T1 (1.115 eV) sits within 0.025 eV of its experimental value (~1.14 eV), which supports using it as the acceptor reference. Each margin is a **difference of two separately computed adiabatic gaps** — no donor/acceptor error cancellation was assumed. The sign of every margin is stable across all three conventions; the *magnitudes* are not (IR780 spans −0.03 to −0.17 eV), which is why the ranges are reported as sensitivity, not error bounds. B3LYP was evaluated at fixed wB97X-D4 geometries (a fixed-geometry sensitivity, not an independent relaxed result).

### 3.3 Element-resolved participation (the mechanistic evidence)

| dye | heavy atom | HOMO % | LUMO % | HOMO−1 % | T1 spin % |
|---|---|---|---|---|---|
| IR780 | Cl | 0.14 | 2.26 | 2.65 | 0.59 |
| Cy1 | 2 I + Cl | 2.98 (I 2.44) | 2.42 | 22.05 | 1.06 |
| Cy2 | 2 Se | **11.41** | **8.23** | **19.78** | **10.44** |

Cy1's lower occupied orbitals (157a/158a) *are* iodine-rich (up to 40% I), but they feed T2 (2.578 eV), which lies above S1 — not the S1→T1 channel. The structural difference between Cy1 and Cy2 (iodine substituents vs ring selenium) is thus expressed electronically, exactly as the task's observation anticipated.

### 3.4 Intermediate-file locations

- Initial and CREST structures: `outputs/structures/` (+ `structure_summary.json`)
- DFT-optimized S0/T1 geometries: `outputs/orca_parsed/geometries/*_{S0,T1}_opt.xyz`
- Parsed ORCA records: `outputs/orca_parsed/*_parsed.json`
- Frontier-orbital populations: `outputs/analysis/mo_populations_{ir780,cy1,cy2}.json`
- Consolidated numbers: `outputs/analysis/final_summary.json`
- All ORCA input decks and analysis programs: `code/`
- Machine-readable deliverable: `report/results.json`

---

## 4. Conclusions and scope

1. The state diagram (§3.1), the adiabatic gaps and margins (§3.2) and the participation analysis (§3.3) together explain the sensitization contrast through **electronic participation + energy matching**, and refute a pure atomic-number explanation.
2. **Only Cy2 is thermodynamically compatible with rubrene** (margin ≥ 0 under all conventions tested); Cy1 and IR780 are ~0.15 eV endergonic. This establishes a driving-force (thermodynamic) statement about triplet transfer in solution — not a rate statement. No explicit transfer-rate, SOC-matrix-element or kinetic calculation was performed (out of scope), and the computed margins relate to, but do not simulate, the 10 μM dye / 1.5 mM rubrene argon-saturated chloroform experiments.

## 5. Limitations

- Computed vertical S1 energies overestimate the experimental absorption maxima by ~0.5–0.6 eV (range-separated hybrid on a long cyanine); the diagram is for internal comparison, not direct spectral comparison.
- Single-reference TDDFT/UKS; partial CT/quinoidal character of the cyanine states; no multi-reference treatment.
- Mild spin contamination in the triplets (<S²> = 2.026–2.065; largest for rubrene).
- Isolated ions, implicit CPCM chloroform; no counterions, explicit solvent or ion pairing.
- The Cy2 margin (~1 kT) is small; its sign is robust, its magnitude is conditional on the method. Sensitivity ranges are not total error bounds.
- ZPE corrections from GFN2-xTB Hessians at DFT geometries; B3LYP at fixed geometries.
- No production-level DFT Hessian for the S0/T1 stationary points (minimum character rests on optimizer convergence plus xtb Hessians).
- Only the CREST global-minimum conformer per molecule was carried to DFT.
- Experimental triplet yields were explained, not refitted; SOC matrix elements and ISC/transfer rates were not computed.

*Full machine-readable record (all quantities, provenance, artifact hashes, hypotheses and decisions): `report/results.json`.*
