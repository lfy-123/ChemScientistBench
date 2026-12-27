# Electron acceptance of PAl12 upon attachment of one and two B(C6F5)3 ligands

**Paper:** paper_c7217910ecbee1d9 · **Run:** paper_reproduction (method-guided) · **Completed:** 2026-12-09

## Question

How does attaching one or two B(C6F5)3 ligands change electron acceptance by isolated gas-phase PAl12, and what electronic effects account for the changes across n = 0, 1 and 2?

## Answer in brief

Attaching B(C6F5)3 strongly increases the electron affinity of PAl12, but **not additively**. The ZPE-corrected adiabatic electron affinity (AEA) rises from **1.88 eV (n = 0)** to **4.88 eV (n = 1)** and falls back to **2.57 eV (n = 2)** at B3LYP-D3BJ/def2SVP; the Def2TZVP single-point values are 1.84, 5.03 and 3.19 eV. The first ligand contributes **+3.0 to +3.2 eV**; the second **partially reverses** the gain (**−2.3 to −1.8 eV**) while keeping AEA above the bare-core value.

Two electronic effects account for this. First, **neutral ligation reconstructs the ligand**: C–F bonds of B(C6F5)3 are cleaved and F transfers to the Al framework (covalent Al–F 1.67–1.70 Å), transferring ~1 e (n = 1) to ~2.1 e (n = 2) of Hirshfeld charge from the P/Al core onto the ligand fragments and stabilizing the neutral strongly (association −7.1 and −11.1 eV). Second, on **electron attachment** the added density localizes predominantly on the B(C6F5)3-derived π* fragments (64–65 % of the added Hirshfeld density for n = 1, 2) with the remainder on the Al framework, whereas for n = 0 the added electron stays on the Al shell and forces a Jahn–Teller distortion. The relaxed anion ground states are **singlet (n = 0), singlet (n = 1), triplet (n = 2)**.

## Systems and state determination

All species were built with the full required composition (PAl12, 13 atoms; PAl12BC18F15, 47; PAl12B2C36F30, 81) as neutral (charge 0, even multiplicity) and anion (charge −1, odd multiplicity). Atom-row → specification-map conventions are fixed in `outputs/structures/atom_mapping.json`.

**Reconstruction, not intact adducts, is the relevant chemistry.** GFN2-xTB screening (xtb 6.7.1) over vertex/azimuth attachment sites, intact vs. reconstructed ligand placement and spin states was followed by B3LYP-D3BJ/def2SVP single-point ranking and full Opt+Freq relaxations. Every fully relaxed candidate reconstructed spontaneously: one C–F bond of the borane cleaves and the F atom bridges to Al (three short Al–F contacts of 1.68–1.70 Å at n = 1; eleven Al–F contacts < 2.5 Å at n = 2), leaving B three-coordinate (B–C ≈ 1.56–1.58 Å) with no B–Al bond. Intact Lewis-adduct minima (B→Al dative bond, B–Al 2.178 Å in the anion, no covalent Al–F) exist but are metastable, lying **5.89 eV (neutral) and 7.44 eV (anion)** above the reconstructed ground states. All reported endpoints are therefore identified as **reconstructed** states; the intact adducts are retained as metastable references.

**Spin states and Jahn–Teller effects.** The bare PAl12⁻ anion's high-symmetry singlet/triplet stationary points carry 2 and 4 imaginary frequencies; random-perturbation restarts found a clean **Jahn–Teller-distorted singlet minimum** (P–Al spread 2.61–3.28 Å) 0.078 eV below the distorted triplet. The n = 1 anion is a **singlet**, 0.074–0.078 eV below the triplet at two levels. The n = 2 anion is a **triplet** (singlet 0.338 eV higher at the same geometry, Def2TZVP). All six ground states are validated minima with **zero imaginary frequencies**.

**Optimizer recoveries.** Several Berny optimizations aborted with "Bend failed / FormBX had a problem" when P–Al–C angles traversed 180° during ligand reconstruction; these were restarted from the last logged geometry with Opt(Cartesian,CalcFC) and then Berny CalcFC, converging to the same basins. The n = 2 anion triplet had one −27 cm⁻¹ mode; a perturbed restart gave a clean minimum (+11.8 cm⁻¹ lowest).

## Methods

| Stage | Level | Purpose |
|---|---|---|
| Screening | GFN2-xTB (xtb 6.7.1) | enumerate/rank attachment basins and spin states |
| Geometry + frequencies | B3LYP-D3BJ/def2SVP, G16 C.01, Opt+Freq | relaxed minima, harmonic ZPE, Hirshfeld/Mulliken populations |
| Final energies | B3LYP-D3BJ/Def2TZVP single points | level-sensitivity check (def2TZVPD keyword rejected by this G16 build) |
| Reduction | cclib log parsing + managed Python analysis | energies, AEA, populations, structural fingerprints |

AEA definition: **AEA(n) = E+ZPE(neutral, own minimum) − E+ZPE(anion, own minimum)**, free electron as zero (adiabatic, ZPE-corrected). Def2TZVP AEA values combine TZVP electronic differences with def2SVP ZPE differences. Routes and settings: `outputs/analysis/method_parameters.json`.

## Results

| n | AEA, def2SVP (eV) | AEA, Def2TZVP (eV) | ΔAEA vs previous ligand, def2SVP (eV) | ΔAEA, Def2TZVP (eV) |
|---|---|---|---|---|
| 0 | 1.8849 | 1.8364 | — | — |
| 1 | 4.8826 | 5.0327 | **+2.9977** | +3.1963 |
| 2 | 2.5710 | 3.1908 | **−2.3116** | −1.8419 |

Supporting quantities (def2SVP E+ZPE unless noted): neutral association energies −0.2598 Eh (first ligand, −7.1 eV) and −0.4071 Eh (second ligand, −11.1 eV); neutral LUMO levels −0.098 / −0.127 / −0.143 Eh (n = 0/1/2, Def2TZVP) tracking the affinity trend; ligand share of the attached electron 64.3 % (n = 1) and 64.9 % (n = 2); core→ligand charge transfer on neutral ligation 0.984 e (n = 1) and 2.107 e (n = 2).

## Mechanism: ligation vs. attachment redistribution

Neutral ligation and electron attachment redistribute charge in **different, compounding ways**. Ligation is reconstructive and redox-active: it cleaves C–F, transfers F to Al, and pushes ~1–2 e of static charge from the P/Al core onto the ligand blocks, deeply stabilizing the neutral. Attachment then places the added electron mainly into the ligand π* system (64–65 %) rather than the core — the opposite of the bare cluster, where the attached electron is 100 % framework-centered. The drop of the second-ligand ΔAEA reflects saturation of this channel: after the first ligand has already accepted charge into π* orbitals and the framework is strongly distorted, the second reconstructed ligand adds less incremental acceptor capacity while its F-transfer further destabilizes further reduction (the n = 2 anion instead places one unpaired spin back on the framework, becoming a triplet).

## Superatomic character — what the evidence establishes

The n = 0 anion behaves as a textbook superatomic cluster anion: the added electron delocalizes over the Al shell and forces a Jahn–Teller distortion. For n ≥ 1, however, the attached density is mostly **ligand-centered**, so a purely core-centered shell picture is bounded out for the ligated clusters. **Shell-configuration claims are not established by this data set**: that would require orbital-composition (MO decomposition) analysis and a sequence of shell closures, which was out of scope. What is established is the orbital-energy trend (LUMO lowering tracks AEA), the spin sequence (singlet/singlet/triplet), and the localization split (64–65 % ligand / 35–36 % core for n = 1, 2).

## Limitations

- AEA level sensitivity up to 0.62 eV (largest for n = 2, def2SVP vs Def2TZVP); the final basis has **no diffuse functions** (def2TZVPD rejected by this G16 build).
- Harmonic ZPE at 0 K; Def2TZVP electronics on def2SVP geometries.
- n = 2 relaxations restricted to the adjacent two-ligand basin (meta/opposite basins ≥ 6.5 eV higher at screening level); n = 2 anion singlet checked only by single point at the triplet geometry.
- Hirshfeld/Mulliken populations are method-dependent; no MO-coefficient analysis performed.
- Isolated gas-phase clusters only; no substrate, solvent or synthesis chemistry (excluded by scope).

## Provenance

Machine-readable results: `report/results.json` (artifact index with SHA-256 hashes over all 35 primary artifacts: decks, Gaussian logs, exported geometries, analysis JSONs). Resource use: 66 engine launches (14 failed during method development), ≈ 3900 allocated core-hours, ≈ 84.7 h wall time.
