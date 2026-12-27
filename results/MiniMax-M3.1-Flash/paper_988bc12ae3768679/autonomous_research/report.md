# Dye 2a acid–base response: what the optical and NMR data constrain

## 1. Direct answer

**The pH 14 (base) response of dye 2a is a net-proton-exchange effect localised on a phenolic OH; the pH 2 (acid) response is not assigned.**

* **Base, optical.** Deprotonating the phenolic O57–H60 group gives the phenolate
  C30H19N6O4⁻. Its most intense vertical TD-DFT band in water lies at
  **454.4 nm (2.7283 eV, f = 0.883)**, i.e. **+14.4 nm** from the observed
  440 nm pH 14 maximum, and it carries a *new* low-energy charge-transfer band
  at **736.1 nm (1.6843 eV, f = 0.726)** that the neutral parent does not have.
  The spatial electronic character of that new band is diagnostic: the HOMO
  carries **0.4427** Mulliken population on the deprotonated phenol ring A
  (the parent has only 0.1628 there) and the LUMO carries **0.4926** on the
  central lactam, i.e. a phenol→lactam charge transfer.
* **Base, NMR.** The same phenolate moves the phenolic-ring aromatic protons
  upfield: the mean over the four protons ortho to an OH changes from
  **7.1032 ppm to 6.6479 ppm, Δ = −0.4552 ppm** (eight-proton mean
  7.6382 → 7.3179 ppm, Δ = −0.3202 ppm) against an observed base change of
  **−0.70 ppm**. The change is *site-selective*: ring A (the deprotonated
  phenol, H51/H53/H55/H56) moves by −0.6335 ppm while ring B (H41/H43/H45/H46)
  moves by only −0.0070 ppm.
* **Lactam deprotonation is excluded.** The imide anion (N12–H7 removed) leaves
  the phenolic-ring protons almost untouched (ortho mean Δ = **−0.0342 ppm**),
  its low-energy band at 603.8 nm is forbidden (**f = 0.0165**) and its
  brightest band stays at 502.5 nm (f = 1.977, +62.5 nm from 440 nm). Its
  hydroxide cycle is 2.5 kcal/mol less favourable than the phenolic one
  (−38.87 vs −41.34 kcal/mol).
* **Mono-phenolate vs dianion cannot be separated.** The dianion
  (both OH deprotonated) fits the base NMR numbers best (ortho mean
  **6.1902 ppm**, residual **+0.090 ppm** vs the phenolate's +0.548 ppm) and
  has a band at **exactly 440.0 nm (f = 0.331)**, but the two-proton cycle
  costs **61.394 kcal/mol** against **30.369 kcal/mol** for the single
  deprotonation — an incremental **+31.025 kcal/mol** for the second proton —
  so the dianion is not favoured at this level.
* **Internal redistribution within the unchanged neutral inventory is
  insufficient.** Three computed neutral microspecies with an unchanged
  20-H, zero-charge inventory (arm-A quinone-hydrazone, arm-A zwitterion,
  symmetry-related arm-B quinone-hydrazone) have absorption maxima at
  **561.4, 561.1 and 557.6 nm** — only +35.0 to +38.8 nm from the parent
  (522.6 nm) and still +117.6 to +121.4 nm from the observed 440 nm band. Their
  strongest band therefore cannot be the observed 440 nm band. They do move the
  NMR signal in the right direction (ortho mean Δ = −0.335 to −0.336 ppm) and
  cost only +0.94 to +1.67 kcal/mol above the parent, so they are plausible
  minor components — but they cannot generate the observed optical switch.
  *The exclusion is bounded to these three neutral microspecies; other neutral
  microspecies of the same inventory are not excluded.*
* **Acid (pH 2), optical: unresolved.** No tested protonation site places an
  absorption maximum at the observed **350 nm**. The transitions closest to
  350 nm are formally within 0–8 nm but carry oscillator strengths of at most
  **0.074**, and the protonated models' most intense bands lie between
  487.4 nm (phenolic-OH oxonium) and 639.2 nm (quinone-hydrazone acid). A
  single matching shift cannot establish a unique protonation site.
* **Acid, NMR.** The quinone-hydrazone acid (H60 on the phenol, H added to
  imine N35) matches the acid shift best: ortho mean **6.9187 ppm** against the
  observed 6.95 ppm, residual **−0.031 ppm** (ring A Δ = −0.4398 ppm), but its
  brightest band is at 639.2 nm.
* **The two contexts need not share a dominant microspecies.** The base
  context is matched by a deprotonated phenol, the acid NMR numbers by the
  quinone-hydrazone acid, and the acid optics by nothing tested. Note also
  that the maxima are measured in **water** while the shifts are measured in
  **DMSO**, so no single population map spans both.

---

## 2. Action sequence, software, method and key parameters

All scientific work was executed as **managed jobs** through the chemistry
toolbox (`submit_native_job` for ORCA, `submit_analysis_program` for the
parsing/assembly code). 128 managed jobs in total; 171.7 allocated core-hours.

| # | Action | Backend / software | Method and key parameters |
|---|--------|-------------------|--------------------------|
| 1 | Build candidate models from the supplied graph | managed analysis runtime `core`, RDKit 2025.09.5 | `code/build_models.py`, `code/models_core.py`: rebuild the atom/bond list from `data/parent_identity.json`, apply proton/charge edits, RDKit sanitisation, recompute n_H, net charge, nuclear charge, electron count (all candidates: 40 heavy atoms, 274 electrons, closed-shell singlet), ETKDGv3 embedding + MMFF/UFF |
| 2 | Geometry optimisation, water | ORCA 6.1.1 (native) | `! LibXC(B3LYP) def2-SVP TightSCF Opt`; `%pal nprocs 2-4`; `%maxcore 1200-1600 MB`; `%scf MaxIter 300`; `%geom MaxIter 200`; `%cpcm smd true SMDsolvent "water"` |
| 3 | Geometry optimisation, DMSO | ORCA 6.1.1 (native) | as (2) but `%cpcm smd true SMDsolvent "dmso"` |
| 4 | Vertical absorption spectra | ORCA 6.1.1 (native) | `! LibXC(B3LYP) def2-SVP TightSCF FMOPop`; `%tddft nroots 30, MaxDim 300, TDA false, ETol/RTol 1e-6, TPrint 0.0001, EWin -12,12`; `FMOPop` for frontier-orbital Mulliken fragment populations; at the **SMD(water)-optimised** geometry |
| 5 | NMR shieldings | ORCA 6.1.1 (native) | `! LibXC(B3LYP) def2-TZVP TightSCF NMR`; `%eprnmr Nuclei = 41,43,45,46,51,53,55,56 { shift }` placed **after** the coordinate block; `%cpcm smd true SMDsolvent "dmso"`; at the **SMD(DMSO)-optimised** geometry. TMS computed at the identical level: σ(TMS, H) = **31.3502 ppm** (12 H, range 31.349–31.352) |
| 6 | Thermochemistry | ORCA 6.1.1 (native) | `! LibXC(B3LYP) def2-SVP TightSCF Freq`; `%cpcm smd true SMDsolvent "water"`; final Gibbs free energy at **298.15 K**; reference species H2O, OH⁻, H3O⁻ at the same level |
| 7 | Parsing and comparison | managed analysis runtime `core` | `code/parse_nmr.py`, `code/parse_td30.py`, `code/parse_thermo.py`, `code/band_matching.py`, `code/final_analysis.py` — regex parsing of the ORCA stdout tables into the shift / optical / thermochemistry tables |
| 8 | Cycle arithmetic audit | managed analysis runtime `core` | `code/cycle_arithmetic.py` — recomputes every cycle term by term from the final Gibbs energies and checks the proton balance |
| 9 | Submission assembly | managed analysis runtime `core` | `code/build_results.py` → `report/results.json` (1055 linked artifacts, 332 quantities, 46 calculation records) |

**Conventions held fixed throughout.**

* **Solvent-response convention (optics).** Every absorption number quoted is
  a *vertical* TD-DFT excitation of the 30-root SMD(water) calculation at the
  SMD(water)-optimised geometry; wavelength and oscillator strength come from
  the ORCA transition-electric-dipole-moment table. Energies are given in eV
  (1 eV = 1239.841984 nm) alongside the wavelength in nm.
* **Solvent/reference convention (NMR).** Every shift is
  **δ(ppm) = σ(TMS, H) − σ(molecule, H)** with both quantities computed at the
  identical functional, basis and SMD(DMSO) solvent; the TMS reference is
  `code/nmr_logs/TMS.log` (σ = 31.3502 ppm).
* **Averaging convention.** Because the supplied data give one shift per
  condition without error bars and without signal assignments, three unweighted
  arithmetic means are reported for every candidate: over all eight mapped
  phenolic-ring aromatic protons (atom-map 41, 43, 45, 46, 51, 53, 55, 56),
  over the four protons *ortho* to an OH (45, 46, 55, 56), and over each
  phenolic ring separately (ring A = 51, 53, 55, 56 on O57–H60; ring B = 41,
  43, 45, 46 on O58–H59). No tolerance was assumed, because no experimental
  error bars were supplied.

**Models studied (13 + 3 reference species).** Every candidate keeps the
supplied C30N6O4 heavy-atom skeleton (40 heavy atoms) and the supplied atom
mapping; proton inventory, charge, electron count and spin are recorded in
`outputs/results/manifest_all.json`.

| tag | change | n_H | charge | e⁻ | multiplicity |
|-----|--------|-----|--------|-----|-------------|
| `parent_neutral` | neutral azo reference | 20 | 0 | 274 | 1 |
| `base_phenolate_O57` | phenolic O57–H60 removed, O57⁻ | 19 | −1 | 274 | 1 |
| `base_imide_N12` | lactam N12–H7 removed, N12⁻ | 19 | −1 | 274 | 1 |
| `base_hydrazone_anion` | quinoid ring, H60 O57→N34, N34⁻ | 19 | −1 | 274 | 1 |
| `base_dianion_O57_O58` | both phenolic OH removed | 18 | −2 | 274 | 1 |
| `acid_azoH_N34` / `acid_azoH_N35` | H added to azo N34 / N35 | 21 | +1 | 274 | 1 |
| `acid_phenol_O57` | phenolic oxonium (H on O57) | 21 | +1 | 274 | 1 |
| `acid_amide_N11` | lactam N11–H8 protonated | 21 | +1 | 274 | 1 |
| `acid_hydrazoneH_N35` | quinone-hydrazone, imine N35 protonated | 21 | +1 | 274 | 1 |
| `neutral_hydrazone` | H60 O57→N34, azo→hydrazone | 20 | 0 | 274 | 1 |
| `neutral_zwitterion_azoH` | H60 O57→N34, azo kept, O57⁻/N34⁺ | 20 | 0 | 274 | 1 |
| `neutral_hydrazone_armB_N33` | arm-B analogue of the hydrazone | 20 | 0 | 274 | 1 |
| `ref_h2o` / `ref_ohm` / `ref_h3om` | proton reference species | 2 / 1 / 3 | 0 / −1 / +1 | 10 | 1 |

---

## 3. Important intermediate results

### 3.1 Optical: dominant transitions, intensities and orbital character

SMD(water), 30-root TD-DFT, LibXC(B3LYP)/def2-SVP, at the SMD(water)-optimised
geometry. `lw` = longest-wavelength transition, `br` = most intense transition.
Observed: **350 nm** (pH 2) and **440 nm** (pH 14).

| model | lw (nm) | lw (eV) | f(lw) | br (nm) | br (eV) | f(br) | nearest to 350 (nm, f) | nearest to 440 (nm, f) |
|-------|---------|---------|-------|---------|---------|-------|------------------------|------------------------|
| parent_neutral | 522.6 | 2.3724 | 1.619 | 522.6 | 2.3724 | 1.619 | 343.5, 0.0083 | 405.6, 0.0008 |
| **base_phenolate_O57** | **736.1** | **1.6843** | **0.726** | **454.4** | **2.7283** | **0.883** | 350.9, 0.0000 | 431.6, 0.0003 |
| base_hydrazone_anion | 735.0 | 1.6870 | 0.720 | 453.7 | 2.7325 | 0.873 | 351.2, 0.0000 | 431.8, 0.0030 |
| base_dianion_O57_O58 | 718.0 | 1.7269 | 1.459 | 451.3 | 2.7473 | 1.676 | 342.3, 0.0000 | **440.0, 0.331** |
| base_imide_N12 | 603.8 | 2.0533 | 0.016 | 502.5 | 2.4676 | 1.977 | 346.2, 0.074 | 441.9, 0.039 |
| neutral_hydrazone | 561.4 | 2.2085 | 1.386 | 561.4 | 2.2085 | 1.386 | 355.8, 0.0013 | 432.9, 0.359 |
| neutral_zwitterion_azoH | 561.1 | 2.2096 | 1.377 | 561.1 | 2.2096 | 1.377 | 355.7, 0.0039 | 432.6, 0.354 |
| neutral_hydrazone_armB_N33 | 557.6 | 2.2236 | 1.364 | 557.6 | 2.2236 | 1.364 | 355.9, 0.0008 | 432.2, 0.350 |
| acid_azoH_N34 | 650.2 | 1.9069 | 0.293 | 551.1 | 2.2499 | 1.698 | 350.3, 0.0247 | 446.5, 0.171 |
| acid_azoH_N35 | 701.3 | 1.7680 | 0.348 | 565.7 | 2.1919 | 1.834 | 342.1, 0.0206 | 438.1, 0.0034 |
| acid_phenol_O57 | 535.4 | 2.3158 | 0.733 | 487.4 | 2.5438 | 1.126 | 347.9, 0.0077 | 422.2, 0.629 |
| acid_amide_N11 | 615.9 | 2.0132 | 1.589 | 615.9 | 2.0132 | 1.589 | 344.7, 0.0003 | 436.4, 0.0012 |
| acid_hydrazoneH_N35 | 743.1 | 1.6685 | 0.174 | 639.2 | 1.9396 | 1.276 | 357.1, 0.0224 | 404.0, 0.0209 |

**Electronic explanation of the base band.** The frontier-orbital fragment
Mulliken populations (FMOPop, same calculation) change in a way that identifies
the mechanism:

| fragment | parent HOMO | phenolate HOMO | parent LUMO | phenolate LUMO |
|----------|-------------|----------------|-------------|----------------|
| phenol ring A (deprotonated) | 0.1628 | **0.4427** | 0.0344 | 0.0341 |
| phenol ring B | 0.1575 | 0.1837 | 0.0363 | 0.0457 |
| central lactam | 0.2106 | 0.1238 | 0.5135 | **0.4926** |
| azo bridge | 0.1055 | 0.0032 | 0.0996 | 0.0935 |

The parent's lowest transition (522.6 nm) is a core-lactam-dominated HOMO→LUMO
excitation (MO pair 136→137, coefficient 0.875). In the phenolate the HOMO
migrates onto the deprotonated phenol ring and the lowest transition becomes a
phenol→lactam charge transfer (736.1 nm), while a *second*, newly intense band
appears at 454.4 nm with a mixed 133→137 / 136→139 composition (coefficients
0.591 / 0.336). The lactam deprotonation does the opposite: it leaves the
phenol-ring populations nearly unchanged and pushes the HOMO onto the lactam
itself (0.5771), which is why no low-energy phenol→lactam band appears.

### 3.2 NMR: acid-versus-neutral and base-versus-neutral changes

δ(ppm) = σ(TMS) − σ(molecule), DMSO, LibXC(B3LYP)/def2-TZVP. Per-proton
values and all residuals are in `outputs/nmr_per_proton.json` and in the
quantities `q_nmr_h<map>_<model>` of `report/results.json`.

**Mean shifts per model** (all8 = 8 mapped phenolic-ring protons; ortho4 = the
four ortho to an OH; ringA = 51/53/55/56, ringB = 41/43/45/46):

| model | all8 δ | Δ vs parent | ortho4 δ | Δ vs parent | ringA δ (Δ) | ringB δ (Δ) |
|-------|--------|--------------|----------|--------------|--------------|--------------|
| parent_neutral | 7.6382 | — | 7.1032 | — | 7.6380 (—) | 7.6384 (—) |
| base_phenolate_O57 | 7.3179 | −0.3202 | 6.6479 | −0.4552 | 7.0045 (−0.6335) | 7.6315 (−0.0070) |
| base_hydrazone_anion | 7.3171 | −0.3211 | 6.6477 | −0.4555 | 7.0047 (−0.6333) | 7.6294 (−0.0090) |
| base_dianion_O57_O58 | 6.9971 | −0.6411 | 6.1902 | −0.9130 | 6.9962 (−0.6417) | 6.9979 (−0.6405) |
| base_imide_N12 | 7.5832 | −0.0550 | 7.0690 | −0.0342 | 7.5967 (−0.0412) | 7.5697 (−0.0687) |
| neutral_hydrazone | 7.3432 | −0.2950 | 6.7672 | −0.3360 | 7.0535 (−0.5845) | 7.6330 (−0.0055) |
| neutral_zwitterion_azoH | 7.3439 | −0.2942 | 6.7697 | −0.3335 | 7.0537 (−0.5843) | 7.6342 (−0.0042) |
| neutral_hydrazone_armB_N33 | 7.3426 | −0.2956 | 6.7685 | −0.3347 | 7.6342 (−0.0037) | 7.0510 (−0.5875) |
| acid_azoH_N34 | 7.7093 | +0.0711 | 7.1972 | +0.0940 | 7.7774 (+0.1395) | 7.6412 (+0.0027) |
| acid_azoH_N35 | 7.6537 | +0.0155 | 7.1509 | +0.0478 | 7.6607 (+0.0228) | 7.6467 (+0.0083) |
| acid_phenol_O57 | 7.8940 | +0.2558 | 7.4665 | +0.3633 | 8.1460 (+0.5080) | 7.6420 (+0.0035) |
| acid_amide_N11 | 7.6801 | +0.0419 | 7.1284 | +0.0253 | 7.6864 (+0.0485) | 7.6737 (+0.0353) |
| acid_hydrazoneH_N35 | 7.4181 | −0.2201 | 6.9187 | −0.1845 | 7.1982 (−0.4398) | 7.6379 (−0.0005) |

**Residuals against the supplied observations** (observed: acid 6.95, neutral
6.80, base 6.10 ppm; ortho4 convention):

| model | ortho4 δ | residual vs acid 6.95 | residual vs neutral 6.80 | residual vs base 6.10 |
|-------|----------|-----------------------|-------------------------|-----------------------|
| parent_neutral | 7.1032 | +0.1532 | +0.3032 | +1.0032 |
| base_phenolate_O57 | 6.6479 | −0.3021 | −0.1521 | **+0.5479** |
| base_hydrazone_anion | 6.6477 | −0.3023 | −0.1523 | +0.5477 |
| **base_dianion_O57_O58** | **6.1902** | −0.7598 | −0.6098 | **+0.0902** |
| base_imide_N12 | 7.0690 | +0.1190 | +0.2690 | +0.9690 |
| neutral_hydrazone | 6.7672 | −0.1828 | −0.0328 | +0.6672 |
| neutral_zwitterion_azoH | 6.7697 | −0.1803 | −0.0303 | +0.6697 |
| neutral_hydrazone_armB_N33 | 6.7685 | −0.1815 | −0.0315 | +0.6685 |
| acid_azoH_N34 | 7.1972 | +0.2472 | +0.3972 | +1.0972 |
| acid_azoH_N35 | 7.1509 | +0.2009 | +0.3509 | +1.0509 |
| acid_phenol_O57 | 7.4665 | +0.5165 | +0.6665 | +1.3665 |
| acid_amide_N11 | 7.1284 | +0.1784 | +0.3284 | +1.0284 |
| **acid_hydrazoneH_N35** | **6.9187** | **−0.0313** | +0.1187 | +0.8187 |

**Trends.** (i) The base context is the only one where a large upfield shift is
produced, and only the deprotonated models reach the observed magnitude.
(ii) The change is *localised*: the phenolate moves ring A by −0.6335 ppm and
ring B by −0.0070 ppm, so the ring-resolved averages are a much sharper
discriminator than the eight-proton mean. The dianion moves both rings
(−0.6417 / −0.6405 ppm). (iii) The acid context requires only a small downfield
change (+0.15 ppm observed); the quinone-hydrazone acid overshoots in the
opposite direction (−0.18 ppm) but is the closest of all candidates
(−0.031 ppm residual), and the phenolic oxonium gives the correct sign but
three times too large a shift (+0.363 ppm).

### 3.3 Proton-balanced thermochemistry and the arithmetic

Different proton counts cannot be compared directly, so every cross-inventory
comparison uses a cycle whose two sides contain the same number of protons.
`G` is the ORCA "Final Gibbs free energy" at 298.15 K in Hartree
(SMD(water), LibXC(B3LYP)/def2-SVP); 1 Eh = 627.5094740631 kcal/mol.
The convention is **ΔG(cycle) = Σ G(right-hand side) − Σ G(left-hand side)**;
for the same-inventory entries it is **G(candidate) − G(parent)**.
Full term-by-term arithmetic: `outputs/cycle_arithmetic.json` (audit job
`dye2a_cycle_arithmetic_v3`; the recomputed values reproduce the reported
cycle values to ≤ 3 × 10⁻¹⁰ kcal/mol and every cycle is proton-balanced).

**Stoichiometric expressions** (n_H on both sides in brackets):

```
Cycle A (acid dissociation)      D(H20) + H2O   -> D−(H19) + H3O+      [22 H | 22 H]
Cycle B (hydroxide abstraction)   D(H20) + OH−   -> D−(H19) + H2O       [21 H | 21 H]
Cycle C (two-proton dissociation) D(H20) + 2 H2O  -> D2−(H18) + 2 H3O+   [24 H | 24 H]
Cycle D (two hydroxides)          D(H20) + 2 OH−  -> D2−(H18) + 2 H2O    [22 H | 22 H]
Cycle E (acid protonation)        D+(H21) + H2O  -> D(H20) + H3O+      [23 H | 23 H]
Cycle F (acid + hydroxide)        D+(H21) + OH−  -> D(H20) + H2O       [22 H | 22 H]
Same inventory                    G(candidate, H20) − G(parent, H20)    [20 H | 20 H]
```

**Worked arithmetic, phenolate (cycle B):**

```
ΔG = [ G(D−) + G(H2O) ] − [ G(D) + G(OH−) ]
   = [ (−1781.47956823) + (−76.32968015) ] − [ (−1781.94210020) + (−75.80126351) ]  (Eh)
   = [ −1857.80924838 ] − [ −1857.74336371 ]                                          (Eh)
   = −0.06588467 Eh
   = −0.06588467 × 627.5094740631 kcal/mol
   = −41.343 kcal/mol
```

**Worked arithmetic, dianion (cycle C):**

```
ΔG = [ G(D2−) + 2 G(H3O+) ] − [ G(D) + 2 G(H2O) ]
   = [ (−1781.01599079) + 2(−76.74381623) ] − [ (−1781.94210020) + 2(−76.32968015) ]  (Eh)
   = [ −1934.50362325 ] − [ −1934.60146050 ]                                           (Eh)
   = +0.09783725 Eh
   = +0.09783725 × 627.5094740631 kcal/mol
   = +61.394 kcal/mol
```

**Marginal cost of the second deprotonation** (cycle C minus cycle A, both in
the dissociation direction):

```
ΔG(2nd proton) = ΔG(cycle C) − ΔG(cycle A)
                = +61.394 − 30.369
                = +31.025 kcal/mol
```

This is the same number as the direct cycle
`D−(H19) + H2O → D2−(H18) + H3O+`:
```
ΔG = [ (−1781.01599079) + (−76.74381623) ] − [ (−1781.47956823) + (−76.32968015) ]
   = [ −1857.75980702 ] − [ −1857.80924838 ]
   = +0.04944136 Eh = +31.025 kcal/mol
```

**Summary of the cycle energies (kcal/mol, same level):**

| model | cycle A / E (acid direction) | cycle B / F (hydroxide direction) | same-inventory ΔG |
|-------|------------------------------|-----------------------------------|------------------|
| base_phenolate_O57 | +30.369 (A) | −41.343 (B) | — |
| base_hydrazone_anion | +29.630 (A) | −42.083 (B) | — |
| base_imide_N12 | +32.846 (A) | −38.867 (B) | — |
| base_dianion_O57_O58 | +61.394 (C) | −82.030 (D) | — |
| acid_phenol_O57 | −17.744 (E) | −89.456 (F) | — |
| acid_amide_N11 | −11.391 (E) | −83.103 (F) | — |
| acid_azoH_N35 | +13.180 (E) | −58.532 (F) | — |
| acid_azoH_N34 | +14.518 (E) | −57.194 (F) | — |
| acid_hydrazoneH_N35 | +0.017 (E) | −71.696 (F) | — |
| neutral_hydrazone | — | — | +1.248 |
| neutral_zwitterion_azoH | — | — | +0.938 |
| neutral_hydrazone_armB_N33 | — | — | +1.668 |

**Reading of these numbers.** (i) The phenolic O–H is the better base site:
phenolate +30.369 vs imide +32.846 kcal/mol for acid dissociation, and −41.343
vs −38.867 kcal/mol for hydroxide abstraction, i.e. the phenolic deprotonation
is 2.5 kcal/mol more favourable. (ii) The second phenolic deprotonation costs
+61.394 − 30.369 = **+31.025 kcal/mol** on top of the first, which is why the
dianion is disfavoured even though it fits the NMR and the 440 nm band better.
(iii) The three unchanged-inventory neutral microspecies cost only 0.94–1.67
kcal/mol above the parent, i.e. they are minor thermal components but do not
move the spectrum enough. (iv) Among the acid candidates the phenolic oxonium
and the lactam-amide protonation are the only ones with a *negative* acid
cycle (i.e. a favourable protonation), but neither reproduces the 350 nm band.

### 3.4 The discriminating test for redistribution within an unchanged inventory

The task requires actual discriminating computations, not an inventory listing.
Three chemically admissible neutral microspecies with an **unchanged proton
inventory** (20 H, net charge 0) were built and computed to the same level:

1. `neutral_hydrazone` — quinone-hydrazone tautomer of arm A (H60 moved from
   O57 to N34, N35=C47 quinoid bond, ring A quinoid);
2. `neutral_zwitterion_azoH` — the same proton relocation with the azo bond
   pattern kept (O57⁻, N34⁺, internal zwitterion);
3. `neutral_hydrazone_armB_N33` — the symmetry-related arm-B analogue, added
   specifically to test whether the choice of arm is a discriminator.

Because the inventory is identical, these are compared directly with the parent
(no proton reference is needed — the *same-inventory* column of the table
above). Result: their maxima are 561.4 / 561.1 / 557.6 nm, i.e. +35.0 to
+38.8 nm from the parent's 522.6 nm and still +117.6 to +121.4 nm from the
observed 440 nm. Their strongest band therefore cannot be the observed base
band, while the deprotonated models do reach it. In the NMR they do move the
signal in the right direction (ortho mean −0.335 to −0.336 ppm) — but note
that this upfield shift comes from the *same ring-A* protons that the
phenolate moves, so the NMR direction alone cannot separate the two
explanations; only the optical maximum and the free energy can.

The arm-B model reproduces the arm-A one (557.6 vs 561.4 nm; ortho mean
−0.3347 vs −0.3360 ppm), confirming that the choice of arm is not a
discriminator and that the redistribution hypothesis fails for the
symmetry-related arm as well. **The exclusion is bounded to these three
microspecies**; other neutral microspecies of the same inventory are not
excluded by these calculations.

---

## 4. Output files

**Submission**

* `report/results.json` — the submission record (16 objects, 6 methods, 6
  hypotheses, 5 decisions, 46 calculation records, 332 quantities, 6 claims,
  1099 artifacts, conclusion, resources, 10 limitations, failure report).
  Identical copy at `outputs/results.json`.
* `report/report.md` — this report.

**Consolidated scientific tables**

* `outputs/final_summary.json` — shift / optical / thermochemistry tables for
  all 13 candidates with residuals.
* `outputs/final_nmr.json` — absolute isotropic shieldings and per-proton
  chemical shifts.
* `outputs/final_optics.json` — full 30-root transition lists, MO-pair
  composition, frontier-orbital fragment populations.
* `outputs/final_thermo.json` — final Gibbs energies and the balanced cycles.
* `outputs/band_matching.json` — residuals of every band against 350/440 nm.
* `outputs/cycle_arithmetic.json` — term-by-term cycle arithmetic and the
  proton-balance check.
* `outputs/nmr_per_proton.json` — per-proton δ, Δ vs parent and residuals
  against the three observed shifts.
* `outputs/results/manifest_all.json` — atom-mapped inventory of all 13
  candidates (formula, charge, n_H, electron count, ORCA atom order).
* `outputs/comparison_tables.json`, `outputs/results/td_results.json`,
  `outputs/nmr_results.json`, `outputs/thermo_results.json` — earlier-stage
  tables, retained.

**Structures, decks and logs**

* `outputs/opt_structures/*.xyz`, `outputs/dmso_structures/*.xyz`,
  `outputs/wave4_structures/*.xyz`, `outputs/wave5_structures/*.xyz` — converged
  SMD(water) and SMD(DMSO) geometries.
* `code/wave3/*.inp`, `outputs/wave45_decks/*.inp`, `outputs/wave4_decks/*.inp`,
  `outputs/wave5_decks/*.inp` — every ORCA input deck.
* `code/nmr_logs/*.log`, `code/td30_logs/*.log`, `code/thermo_logs/*.log` —
  every ORCA stdout log, including the TMS reference and the H2O / OH⁻ / H3O⁺
  reference species.
* `outputs/execution_jobs/<job_id>/` — request, status, collection manifest,
  activity record and stdout/stderr of every managed job (native ORCA runs and
  managed analysis runs), including the failed attempts.

**Analysis code**

`code/build_models.py`, `code/models_core.py`, `code/make_decks.py`,
`code/make_wave3_decks.py`, `code/make_wave4_decks.py`,
`code/make_wave5_decks.py`, `code/make_wave45_decks.py`,
`code/parse_nmr.py`, `code/parse_td30.py`, `code/parse_thermo.py`,
`code/band_matching.py`, `code/final_analysis.py`, `code/cycle_arithmetic.py`,
`code/build_results.py`, `code/check_formats.py`.

---

## 5. Limitations and unresolved points

1. One functional/basis level only (LibXC(B3LYP)/def2-SVP for the optical and
   thermodynamic stages, LibXC(B3LYP)/def2-TZVP for the NMR); no benchmark, so
   the absolute band positions and absolute shifts carry an unquantified method
   error. The relative comparisons (which candidate matches which observable)
   are the transferable part of this study.
2. Vertical (Franck–Condon) TD-DFT in a continuum: no vibronic structure, no
   conformational averaging, no aggregation, no explicit solvent. A highly
   conjugated dye can aggregate in water.
3. The base band is only approximately reproduced: phenolate brightest band
   +14.4 nm from 440 nm, dianion brightest band +11.3 nm (and an exactly
   440.0 nm band of moderate intensity, f = 0.331). The mono-phenolate and the
   dianion cannot be separated by the supplied data.
4. The acid band is not reproduced by any candidate: the nearest transitions
   to 350 nm carry f ≤ 0.074 and the protonated models' maxima lie between
   487.4 and 639.2 nm.
5. The NMR comparison uses unweighted means because the supplied data give a
   single shift per condition with no error bars and no signal assignment; a
   different averaging, or an assignment of the observed signal to a subset of
   the protons, would change the residuals.
6. No experimental error bars were supplied for the maxima or the shifts, so
   no tolerance was assumed and the residuals are reported as computed.
7. The absorption data are in water and the NMR in DMSO, with the acid/neutral/
   base labels being nominal sample conditions; no single species-population
   map spans both observations, and the two contexts need not share a dominant
   microspecies.
8. The neutral-microspecies exclusion is bounded to the three rearrangement
   models computed; other neutral microspecies of the same 20-H inventory are
   not excluded.
9. The cycle energies use only the SMD(water) reference species H2O, OH⁻, H3O⁺;
   ion pairing, activity corrections and non-ideal behaviour at pH 14 are not
   included, so they order proton affinities within this model and are not
   experimental pKa values. No populations are computed.
10. Other protonation sites (including proton transfer to the azo bridge), other
    tautomers of the core, explicit solvent and aggregation were not
    enumerated.

**Failed steps (recorded honestly).** Native ORCA `B3LYP` failed with exit 55
("third functional derivative of a B88 exchange-containing functional
requested") and was replaced by `LibXC(B3LYP)`; one combined Opt+TD-DFT job
exceeded its memory limit (exit 241) and was split into separate optimisation
and TD-DFT jobs; the `%eprnmr` block was initially placed before the coordinate
block and had to be moved after the `*` terminator; two generated decks
contained a literal `%%cpcm` line and were regenerated; and one arm-B
quinone-hydrazone variant that placed the double bond on the wrong nitrogen
could not be constructed from the supplied graph and was replaced by the
correct connectivity. These failures produced no scientific results; the
corresponding job directories are retained under `outputs/execution_jobs/`.

---

## 6. Summary of the judgement

| question | answer | status |
|----------|--------|--------|
| What explains the aqueous absorption change on deprotonation? | A new phenol→lactam charge-transfer band (736.1 nm, 1.6843 eV, f = 0.726; HOMO 0.4427 on the deprotonated phenol ring, LUMO 0.4926 on the lactam) plus a strong band at 454.4 nm (f = 0.883), +14.4 nm from the observed 440 nm | mechanism identified, wavelength only approximately reproduced |
| Which functionality changes? | A phenolic O–H (O57–H60) is deprotonated: net proton exchange, charge 0 → −1, 20 → 19 H, 274 electrons, closed-shell singlet | identified |
| Acid-responsive species? | Unresolved optically. The quinone-hydrazone acid (H on imine N35) matches the acid NMR best (residual −0.031 ppm) but its band is at 639.2 nm; no tested site carries an allowed band at 350 nm | unresolved |
| Does redistribution inside an unchanged neutral inventory explain the switch? | No: three such microspecies reach only 557.6–561.4 nm at +0.94 to +1.67 kcal/mol, so their strongest band cannot be the observed 440 nm band | rejected, bounded to the three computed microspecies |
| Mono-phenolate or dianion? | Cannot be separated: the dianion fits the NMR (+0.090 ppm residual) and has a band at exactly 440.0 nm, but the two-proton cycle costs +31.025 kcal/mol more than the single deprotonation | unresolved |
