# Dye 2a: what molecular changes explain the acid–base optical and NMR response?

**Paper id:** `paper_988bc12ae3768679`
**Study:** reversible solution acid–base response of the mapped neutral parent C30H20N6O4 (dye 2a), tested against the supplied aqueous absorption maxima (350 nm at pH 2, 440 nm at pH 14) and the supplied aromatic-proton NMR signal group near the phenolic groups (6.95 ppm acid, 6.80 ppm neutral, 6.10 ppm base; DMSO, TMS reference).

---

## 1. Summary of the answer

**The switch is a net change in the proton inventory, not a redistribution inside the unchanged neutral inventory.**

* **Base side (pH 14, 440 nm).** The only computed candidate that places an *intense* vertical transition at the observed 440 nm is the **mono-phenolate** of the parent — one phenolic OH removed, C30H19N6O4⁻, net charge −1. At B3LYP-D3BJ/def2-SVP with SMD(water) it gives a root at **442.6 nm (2.8014 eV, f = 1.096)**, and that root's excited-minus-ground Mulliken charge flows **out of the central imide core into the azo/phenol-D arm** (core −0.149 e, arm A/phenol-D +0.267 e, arm B/phenol-C −0.117 e). The same species is the *only* candidate whose DMSO aromatic shifts reproduce the observed base downshift in the right direction and roughly the right size: mean of the four mapped phenolic-adjacent protons **6.349 ppm vs 6.902 ppm for the neutral parent, i.e. −0.553 ppm against an observed −0.70 ppm** (residual +0.249 ppm). The phenolic-deprotonation *pattern* is reproduced too: of the four mapped protons, the two on the deprotonated ring (H55, H56) move by −1.264 and −0.936 ppm while the two on the still-protonated ring (H45, H46) move by only −0.139 and +0.128 ppm — a ring-selective response, exactly what loss of one phenolic OH should give.

* **Acid side (pH 2, 350 nm).** **imideH** (proton added to the central imide nitrogen N12; C30H21N6O4⁺) gives by far the most intense root in the 330–370 nm window of any candidate (**349.9 nm, f = 0.548**, next strongest 0.181) and an aromatic mean of **6.942 ppm vs 6.902 ppm for the neutral, i.e. +0.040 ppm against an observed +0.15 ppm** (residual −0.008 ppm). **azoH_N35** (proton added to the azo nitrogen N35 that carries ring D) matches the acid NMR even more closely (mean 6.963 ppm, residual +0.013 ppm) but its own 350 nm root is much weaker (353.5 nm, f = 0.110) and its dominant band lies at 527 nm (f = 2.80). The acid-side evidence therefore identifies *a monoprotonated cation*, and the imide N-H is the best single candidate on the joint optical+NMR criterion, but the acid assignment is **weaker than the base assignment** and remains only partially identified.

* **The neutral-rearrangement route fails the test that was applied to it.** The internally rearranged azo–hydrazone forms were built and computed with the *same* proton inventory as their exchange counterparts (hydrazone_neutral: H20, 0; phenolate_hydrazone: H19, −1). Within a fixed inventory the absolute energies are directly comparable, and both rearranged forms are the **higher-energy isomer**: +9.66 kcal/mol (ΔG = +11.08 kcal/mol) for the neutral pair and +11.86 kcal/mol (ΔG = +11.91 kcal/mol) for the anion pair. At 298.15 K the Boltzmann fractions of the rearranged forms are 7.6 × 10⁻⁹ and 1.9 × 10⁻⁹ respectively. Their computed observables also differ from the exchange models in the direction that matters: the rearranged anion's 438.1 nm root (f = 0.523) has a *different* charge-flow character from the phenolate band (core +0.168, arm A −0.190, arm B +0.024 — no coherent core-to-arm flow, in contrast to the phenolate's core → arm-A flow), and it gives a DMSO mean of 5.798 ppm (−1.104 ppm vs neutral), i.e. roughly 1.6× the observed base shift.

  This bounds the conclusion: the neutral-rearrangement route is excluded **for the two specific isomers computed here** (the azo–hydrazone form of the neutral parent and the azo–hydrazone form of the monoanion). It is *not* a claim that every neutral microspecies of C30H20N6O4 has been eliminated.

* **What cannot be inferred jointly.** The water optics and the DMSO NMR are different solvents with different proton activities, and the nominal pH labels do not transfer to DMSO. The base assignment is jointly supported (both observables agree for the mono-phenolate), but the acid assignment is supported by the two observables only *conditionally* (imideH is best on the joint criterion; azoH_N35 is best on NMR alone). No solution population is claimed for either regime, and the site of protonation within the acid-side cation is not uniquely identified.

---

## 2. Candidate inventory, atom mapping and electronic bookkeeping

All candidates are built from the supplied mapped parent `data/parent_identity.json` (C30H20N6O4, atom maps 1–60) with the C30N6O4 heavy-atom skeleton preserved in every case (`code/build_decks2.py`, job `job_88dddb89f83c4eb1a9cc6a9ad9c49bd3`; inventory `outputs/candidate_inventory_v2.json`).

| candidate | formula | H | net charge | e⁻ | multiplicity | proton change | where |
|---|---|---|---|---|---|---|---|
| `neutral_parent` | C30H20N6O4 | 20 | 0 | 274 | 1 (closed shell) | — | reference |
| `phenolate_mono` | C30H19N6O4⁻ | 19 | −1 | 274 | 1 | **removed** | phenolic O57–H60 |
| `phenolate_di` | C30H18N6O4²⁻ | 18 | −2 | 274 | 1 | **removed ×2** | O57–H60 and O58–H59 |
| `azoH_N35` | C30H21N6O4⁺ | 21 | +1 | 274 | 1 | **added** | azo N35 (ring-D side) |
| `azoH_N34` | C30H21N6O4⁺ | 21 | +1 | 274 | 1 | **added** | azo N34 (ring-A side) |
| `phenolH_A` | C30H21N6O4⁺ | 21 | +1 | 274 | 1 | **added** | phenolic O57 (oxonium) |
| `imideH` | C30H21N6O4⁺ | 21 | +1 | 274 | 1 | **added** | central imide N12 |
| `imide_deprot` | C30H19N6O4⁻ | 19 | −1 | 274 | 1 | **removed** | imide N12–H7 |
| `hydrazone_neutral` | C30H20N6O4 | 20 | 0 | 274 | 1 | **relocated** | H60 → azo N34 (map 65); ring D quinoid (C54=O57, C47=N35) |
| `phenolate_hydrazone` | C30H19N6O4⁻ | 19 | −1 | 274 | 1 | **relocated + removed** | H60 → azo N34 (map 65), H59 removed from O58; ring D quinoid |

Every candidate is isoelectronic with the neutral parent (274 electrons) and closed-shell, as the route document requires for proton-exchange candidates.

**Proton-inventory verification from the optimised geometries.** For every optimised structure (both solvents) the analysis program locates each hydrogen's nearest N/O heteroatom and classifies it as covalently bound (< 1.30 Å) or not (`outputs/evidence_summary.json`, `proton_inventory_from_final_geometries`). The intended edits are confirmed and no unintended proton migration is found: e.g. in `phenolate_mono` (water) H7 and H8 remain on N12/N11 (1.015 Å) and H59 remains on O58 (0.971 Å), while H60 is gone and O57 carries the negative charge; in `phenolate_hydrazone` the relocated H65 sits on N34 (1.025 Å) and neither O57 nor O58 bears hydrogen. Bond lengths confirm the intended bond-order change: the C54–O57 bond lengthens from 1.3545 Å (neutral) to 1.2658 Å (mono-phenolate) and the N34=N35 azo bond lengthens from 1.2589 to 1.2777 Å.

**Graph symmetry — an identification limit that must be stated up front.** An exhaustive automorphism search over the supplied parent graph (element- and degree-compatible backtracking, then bond-order verification) finds **32 automorphisms**, and they interchange the two phenolic sites O57–H60 ↔ O58–H59, the two imide nitrogens N11–H8 ↔ N12–H7, and the four target protons 45, 46, 55, 56 with each other (`outputs/joint_assessment_final.json`, `symmetry`). The computed neutral parent confirms this: H45 = H55 = 7.032 ppm and H46 = H56 = 6.772 ppm; H7 = H8 = 6.982/6.984 ppm, H59 = H60 = 4.971/4.970 ppm. Consequently **"a mono-phenolate" and "an imidic cation" are each one compound, not two**, and no calculation in this run can select one of the two symmetry-equivalent rings. All ring-specific statements below are therefore statements about "the deprotonated ring" versus "the still-protonated ring", never about ring C versus ring D as such.

---

## 3. Methods and conventions

All electronic-structure work was executed as **managed ORCA 6.1.1 native jobs** (`submit_native_job`), and all parsing/analysis as **managed Python analysis programs** (`submit_analysis_program`, runtime `core`). No scientific calculation was run through an unmanaged interpreter.

| stage | method | settings | purpose |
|---|---|---|---|
| A | RDKit graph construction | mapped parent, explicit alternating double bonds, ETKDGv3 + MMFF94 embedding | candidate inventory and ORCA decks |
| C/D | geometry optimisation | `! B3LYP D3BJ def2-SVP TightSCF SlowConv Opt SMD(DMSO\|water)`, `%pal nprocs 8`, `%maxcore 2500`, `%scf MaxIter 500`, `%geom MaxIter 250` | equilibrium structures in both solvents |
| C | GIAO NMR | `! … SMD(DMSO) NMR` + `%eprnmr / Ori = GIAO / Nuclei = all H { shift }` **after** the `* xyzfile` line | DMSO isotropic shieldings of every H |
| D | vertical TD-DFT | `! … SMD(water) FMOPop`, `%tddft NROOTS 20 / IROOTLIST 1..20 / TROOTLIST 1..20 / UPOP TRUE` | water absorption and HOMO/LUMO populations |
| G | all-root UPOP | as D with `UPOP TRUE` for all 20 roots | excited-state Mulliken charges of **every** root, so that dark roots near 350/440 nm are not mistaken for the observed bands |
| F | NumFreq | `! … SMD(water) NumFreq`, `%pal nprocs 8`, `%maxcore 2500` | thermal corrections and 298.15 K Gibbs energies |
| F | phenol/phenoxide calibration | phenol and phenoxide at the same level, same GIAO convention, same TMS reference | model-system scale for "removing a phenolic proton" |
| I | functional robustness | same geometry, same solvent convention, **PBE0-D3BJ/def2-SVP** | does the assignment survive a change of functional? |
| L/M | corrected optical analysis | re-parsing of the raw managed ORCA stdout | see the parsing note below |

**A parsing correction that changed the optical numbers, and is reported here in full.** The ORCA absorption table has the columns

```
Transition | Energy(eV) | Energy(cm-1) | Wavelength(nm) | fosc(D2) | D2 (au**2) | DX | DY | DZ (au)
```

and two rows per root index N: a triplet-coupled `N-3A` row (always fosc = 0) and a singlet `N-1A` row. Two defects in the earlier optical analysis were found while re-checking the managed output against the program semantics, and both were corrected by re-parsing the *same* managed ORCA stdout (stage L, `code/analyze_band_final.py`, job `job_be995fba313c4a38b2b75f9ce8ae6e7c`):

1. **Oscillator strength.** The printed column `fosc(D2)` *is* the dimensionless oscillator strength: for every singlet row of every species it satisfies `fosc(D2) = (2/3)·ΔE[Hartree]·D2`, and `D2 = DX² + DY² + DZ²`. Both identities are verified numerically for all 20 singlet roots of all 20 runs (`all_singlet_f_identities_hold` and `all_singlet_d2_identities_hold` are true everywhere in `outputs/band_final.json`). The earlier analysis treated the `fosc(D2)` column as if it were `D2` and multiplied by (2/3)ΔE a second time, which understated every intensity by a factor of about 12. **All oscillator strengths quoted in this report are the corrected ones**; the earlier values were too small by that factor and are not used anywhere.
2. **Spin label and root index.** The earlier parser collapsed the `N-3A` and `N-1A` rows of a root index onto one state number, so a "nearest root to 440 nm" could be a *triplet-coupled* (dark) row and the reported root indices were those of the triplet rows. In addition, the all-root runs contain UPOP blocks for the triplet states as well, and the earlier packing script labelled every Mulliken block with the last seen `IROOT n` header, so the triplet block of the last root overwrote the singlet block of that root. The corrected analysis keeps singlet and triplet rows separate and takes the charge flow from the singlet UPOP block of *exactly the same root index*.

**Conventions fixed once and never refitted.**

* **NMR:** δ(H) = σ(TMS) − σ(sample), GIAO isotropic shieldings, single TMS reference used for every species (B3LYP σ(TMS) = 31.3052 ppm; PBE0 σ(TMS) = 31.2186 ppm). The four mapped protons 45, 46 (ring C) and 55, 56 (ring D) are reported **individually**; the mean over the four is a reporting convenience only, because the supplied observation is a *group* signal and not four separately resolved measurements.
* **Optical:** vertical TD-DFT(TDA) with **state-specific (non-equilibrium, ε∞) linear-response SMD(water)** on the SMD(water) equilibrium-optimised geometry — the same convention for every candidate, so acid/base band comparisons are like-for-like. Energies in eV, wavelengths in nm, dimensionless f as printed by ORCA and cross-checked against f = (2/3)·ΔE[Ha]·|μ|².
* **Proton reference:** species with different proton counts are **never** compared by absolute energy. Both regimes have a balanced reference at the same level in SMD(water):
  * acid couple **AH⁺ + H₂O → A + H₃O⁺** (H₃O⁺ optimised in the same solvent);
  * base couple **HA + OH⁻ → A⁻ + H₂O** (OH⁻ optimised in the same solvent).
  Where a numerical frequency calculation exists for every member, the same reactions are reported as ΔG at 298.15 K.
* **Within a fixed inventory** (same formula, same charge, same solvent) absolute energies *are* directly comparable, which is exactly what the neutral-rearrangement test needs.

---

## 4. Result 1 — the aqueous absorption change

All candidates were computed with the same 20-root, same-convention TD-DFT; the UPOP stage supplies the excited-state Mulliken charges of **every** root, so the band nearest 350 nm or 440 nm is identified by its own intensity and character rather than by assuming S1 is the observed band.

### 4.1 The 440 nm band (B3LYP-D3BJ/def2-SVP)

| candidate | nearest singlet root to 440 nm | λ / nm | E / eV | f | dominant root | strongest root in 330–370 nm | strongest root in 400–480 nm |
|---|---|---|---|---|---|---|---|
| **phenolate_mono** | **6** | **442.6** | **2.8014** | **1.0964** | 6 (442.6 nm, f = 1.096) | 13 (360.1 nm, f = 0.181) | **6 (442.6 nm, f = 1.096)** |
| phenolate_hydrazone | 6 | 438.1 | 2.8299 | 0.5230 | 3 (522.0 nm, f = 0.891) | 14 (348.4 nm, f = 0.125) | 6 (438.1 nm, f = 0.523) |
| hydrazone_neutral | 4 | 441.2 | 2.8103 | 0.1899 | 1 (532.0 nm, f = 0.955) | 15 (337.2 nm, f = 0.097) | 5 (426.9 nm, f = 0.327) |
| phenolate_di | 6 | 447.1 | 2.7729 | 0.0484 | 1 (718.6 nm, f = 0.776) | 15 (343.2 nm, f = 0.145) | 11 (406.7 nm, f = 0.713) |
| imide_deprot | 6 | 434.1 | 2.8564 | 0.0226 | 5 (482.1 nm, f = 2.412) | 13 (340.9 nm, f = 0.053) | 7 (406.8 nm, f = 0.029) |
| azoH_N34 | 6 | 434.0 | 2.8565 | 0.0203 | 2 (539.3 nm, f = 1.222) | 15 (339.7 nm, f = 0.167) | 5 (463.6 nm, f = 0.040) |
| azoH_N35 | 7 | 429.5 | 2.8866 | 0.0102 | 3 (527.2 nm, f = 2.799) | 16 (353.5 nm, f = 0.110) | 5 (476.5 nm, f = 0.344) |
| phenolH_A | 5 | 432.9 | 2.8643 | 0.0017 | 6 (421.3 nm, f = 1.103) | 10 (353.1 nm, f = 0.062) | 6 (421.3 nm, f = 1.103) |
| imideH | 5 | 446.5 | 2.7770 | 0.0001 | 1 (597.9 nm, f = 1.847) | 15 (349.9 nm, f = 0.548) | 7 (405.1 nm, f = 1.278) |
| neutral_parent | 5 | 400.8 | 3.0938 | 0.0000 | 8 (394.7 nm, f = 1.560) | 12 (346.3 nm, f = 0.078) | 5 (400.8 nm, f = 0.000) |

Only **phenolate_mono** places an intense transition *at* the observed 440 nm: its 442.6 nm root (f = 1.096) is by far the strongest root of that candidate and lies 2.6 nm from the observation. The neutral parent has **no root at all** between 400 and 500 nm with any intensity (its 400.8 nm root is exactly dark and its strongest root is at 394.7 nm), so the neutral parent cannot carry the observed 440 nm band at all. phenolH_A has a comparably strong 421.3 nm band (f = 1.103) but 19 nm off the observation and on the wrong chemical side (a cation cannot be the pH-14 species).

### 4.2 Spatial electronic character of the 440 nm band

Fragment-resolved excited-minus-ground Mulliken charge (central imide core / arm A = azo N34=N35 + ring D + phenol D / arm B = azo N33=N36 + ring C + phenol C), taken from the singlet UPOP block of the *same* root index:

| candidate | root | core | arm A (phenol D) | arm B (phenol C) | reading |
|---|---|---|---|---|---|
| **phenolate_mono** | 6 (442.6 nm, f = 1.096) | **−0.149** | **+0.267** | −0.117 | charge moves **out of the core into the azo/phenol-D arm** |
| phenolate_hydrazone | 6 (438.1 nm, f = 0.523) | +0.168 | −0.190 | +0.024 | flow *into* the core, no net arm transfer — the opposite spatial character |
| hydrazone_neutral | 4 (441.2 nm, f = 0.190) | +0.141 | −0.117 | −0.026 | flow into the core, no net arm transfer |
| neutral_parent | 5 (400.8 nm, f = 0.000) | −0.165 | +0.082 | +0.084 | no root with intensity in the 440 nm region |
| imide_deprot | 6 (434.1 nm, f = 0.023) | +0.308 | −0.110 | −0.197 | flow into the core; band essentially dark |
| phenolate_di | 6 (447.1 nm, f = 0.048) | −0.088 | +0.669 | −0.582 | internal arm-A ↔ arm-B redistribution, not a core → arm transfer |

The supporting orbital picture (FMOPop, fragment populations) for the mono-phenolate: the HOMO is 92 % localised on arm A/phenol-D and the LUMO is 61 % on the central imide core, i.e. the dominant 442.6 nm transition is a **phenolate-D → imide-core** charge-transfer transition. The neutral parent by contrast has a nearly symmetric HOMO (40 % arm A, 40 % arm B) and a core-localised LUMO (60 %). The rearranged anion inverts the HOMO/LUMO localisation relative to the phenolate (HOMO 94 % arm B, LUMO 58 % arm A). The anion therefore changes *both* the excitation energy and the direction of the charge transfer, and the observed 90 nm red shift is the signature of the phenolate donor.

### 4.3 The 350 nm band (B3LYP-D3BJ/def2-SVP)

Every candidate has a root within a few nm of 350 nm, but the intensities separate them:

| candidate | nearest singlet root to 350 nm | λ / nm | E / eV | f | strongest root in 330–370 nm | f |
|---|---|---|---|---|---|---|
| **imideH** | 15 | **349.9** | 3.5437 | **0.5480** | 15 (349.9 nm) | **0.5480** |
| phenolate_di | 14 | 344.9 | 3.5944 | 0.1370 | 15 (343.2 nm) | 0.1452 |
| phenolate_hydrazone | 13 | 351.1 | 3.5309 | 0.0948 | 14 (348.4 nm) | 0.1253 |
| azoH_N35 | 16 | 353.5 | 3.5078 | 0.1104 | 16 (353.5 nm) | 0.1104 |
| neutral_parent | 12 | 346.3 | 3.5802 | 0.0781 | 12 (346.3 nm) | 0.0781 |
| phenolH_A | 10 | 353.1 | 3.5118 | 0.0617 | 10 (353.1 nm) | 0.0617 |
| azoH_N34 | 13 | 349.8 | 3.5443 | 0.0169 | 15 (339.7 nm) | 0.1667 |
| hydrazone_neutral | 12 | 355.2 | 3.4909 | 0.0046 | 15 (337.2 nm) | 0.0968 |
| imide_deprot | 12 | 354.4 | 3.4989 | 0.0001 | 13 (340.9 nm) | 0.0533 |
| phenolate_mono | 14 | 350.2 | 3.5407 | 0.0000 | 13 (360.1 nm) | 0.1812 |

**imideH** is the only candidate whose 350 nm root is both well placed (349.9 nm, Δ = −0.1 nm) and clearly the most intense in the whole 330–370 nm window (f = 0.548, three times the next strongest). This is the acid-side optical anchor. Importantly, in imideH that 349.9 nm root is a *secondary* state: its dominant root is at 597.9 nm (f = 1.847) and its second-strongest at 405.1 nm (f = 1.278) — so identifying the observed band with S1 would have given the wrong answer, which is why the all-root UPOP stage was run. The mono-phenolate, symmetrically, has a *dark* root at 350.2 nm, so the base-side species contributes nothing at 350 nm.

### 4.4 Functional robustness of the optical assignment (PBE0)

The same geometries, the same solvent-response convention and the same root analysis were repeated with **PBE0-D3BJ/def2-SVP** (10 water TD-DFT jobs, `outputs/stage_i/`):

| candidate | nearest singlet root to 440 nm | λ / nm | f | dominant root | strongest root in 330–370 nm |
|---|---|---|---|---|---|
| phenolate_mono | 6 | 421.4 | 1.1337 | 4 (471.1 nm, f = 1.151) | 10 (365.8 nm, f = 0.444) |
| phenolate_hydrazone | 5 | 451.2 | 0.3111 | 3 (495.7 nm, f = 1.257) | 13 (338.0 nm, f = 0.258) |
| hydrazone_neutral | 4 | 419.1 | 0.1874 | 1 (505.1 nm, f = 1.031) | 10 (359.2 nm, f = 0.373) |
| phenolate_di | 5 | 444.5 | 0.1592 | 1 (663.2 nm, f = 0.879) | 14 (334.4 nm, f = 0.404) |
| imide_deprot | 5 | 458.9 | 0.0364 | 4 (464.0 nm, f = 3.466) | 10 (345.0 nm, f = 0.012) |
| azoH_N34 | 5 | 442.4 | 0.0347 | 2 (511.4 nm, f = 1.236) | 8 (368.0 nm, f = 0.336) |
| azoH_N35 | 6 | 433.7 | 0.0193 | 3 (511.2 nm, f = 2.638) | 10 (358.9 nm, f = 0.509) |
| phenolH_A | 4 | 444.1 | 0.7005 | 5 (400.4 nm, f = 0.716) | 7 (362.8 nm, f = 0.188) |
| imideH | 5 | 420.3 | 0.0001 | 1 (559.3 nm, f = 2.061) | 15 (334.3 nm, f = 0.327) |
| neutral_parent | 4 | 480.5 | 0.0010 | 3 (481.9 nm, f = 2.384) | 12 (330.2 nm, f = 0.054) |

The **ordering** of the candidates by band character is preserved: the mono-phenolate remains the only species with a strongly allowed band in the 400–480 nm region that is also the strongest root of its own spectrum, and the neutral parent still has no intense 440 nm root. But the **absolute 442.6 nm agreement is functional-specific**: with PBE0 the mono-phenolate's strong band moves to 421.4 nm (f = 1.134) and its 471.1 nm root becomes the dominant one, i.e. a −21 nm shift of the red-shifted band. The acid-side 350 nm anchor is weaker under PBE0 as well (imideH's 351.4 nm root falls to f = 0.076, and the strongest root in the 330–370 nm window becomes that of the ring-D-side azo cation azoH_N35, 358.9 nm with f = 0.509, ahead of the neutral rearrangement isomer's 359.2 nm root with f = 0.373). This is a genuine limitation of the optical half of both assignments and is carried into the claims.

---

## 5. Result 2 — the local NMR response of all four mapped protons

Solvent **DMSO**, reference **TMS** (σ(TMS) = 31.3052 ppm, one reference for every species), GIAO isotropic shieldings on the B3LYP/SMD(DMSO) optimised geometry. δ = σ(TMS) − σ(sample).

### 5.1 Absolute shifts, per mapped proton (B3LYP)

| candidate | H45 | H46 | H55 | H56 | mean | acid−neutral | base−neutral | residual vs 6.95 | residual vs 6.10 |
|---|---|---|---|---|---|---|---|---|---|
| neutral_parent | 7.032 | 6.772 | 7.032 | 6.772 | 6.902 | — | — | −0.048 | +0.802 |
| **phenolate_mono** | 6.893 | 6.900 | **5.768** | **5.836** | **6.349** | — | **−0.553** | −0.601 | **+0.249** |
| phenolate_hydrazone | 5.751 | 5.160 | 6.103 | 6.177 | 5.798 | — | −1.104 | −1.152 | −0.302 |
| phenolate_di | 5.824 | 5.753 | 5.172 | 5.758 | 5.627 | — | −1.275 | −1.323 | −0.473 |
| imide_deprot | 6.967 | 6.725 | 6.738 | 6.992 | 6.856 | — | −0.046 | −0.094 | +0.756 |
| hydrazone_neutral | 6.897 | 6.903 | 6.193 | 6.117 | 6.528 | — | −0.374 | −0.422 | +0.428 |
| **imideH** | 6.812 | 7.079 | 6.931 | 6.945 | **6.942** | **+0.040** | — | **−0.008** | +0.842 |
| **azoH_N35** | 6.914 | 6.907 | 6.914 | 7.116 | **6.963** | **+0.061** | — | **+0.013** | +0.863 |
| azoH_N34 | 6.329 | 6.884 | 7.059 | 7.208 | 6.870 | −0.032 | — | −0.080 | +0.770 |
| phenolH_A | 6.997 | 6.197 | 8.130 | 7.871 | 7.299 | +0.397 | — | +0.349 | +1.199 |

**Supplied observations:** acid 6.95 ppm, neutral 6.80 ppm, base 6.10 ppm → acid−neutral = **+0.15 ppm**, base−neutral = **−0.70 ppm**.

### 5.2 Per-proton changes relative to the neutral parent (the discriminating pattern)

| candidate | ΔH45 | ΔH46 | ΔH55 | ΔH56 | mean Δ |
|---|---|---|---|---|---|
| **phenolate_mono** | −0.139 | +0.128 | **−1.264** | **−0.936** | **−0.553** |
| phenolate_hydrazone | −1.281 | −1.612 | −0.929 | −0.595 | −1.104 |
| phenolate_di | −1.208 | −1.019 | −1.860 | −1.014 | −1.275 |
| imide_deprot | −0.065 | −0.047 | −0.294 | +0.220 | −0.046 |
| hydrazone_neutral | −0.135 | +0.131 | −0.839 | −0.655 | −0.374 |
| **imideH** | −0.220 | +0.307 | −0.101 | +0.173 | **+0.040** |
| **azoH_N35** | −0.118 | +0.135 | −0.118 | +0.344 | **+0.061** |
| azoH_N34 | −0.703 | +0.112 | +0.027 | +0.436 | −0.032 |
| phenolH_A | −0.035 | −0.575 | +1.098 | +1.099 | +0.397 |

The **ring-selective pattern** is the strongest NMR discriminator. Loss of one phenolic proton (phenolate_mono) shifts only the two protons of the deprotonated ring (H55, H56) by about −1 ppm and leaves the other ring essentially untouched (H45, H46: −0.139, +0.128). The observed base shift of −0.70 ppm is 65 % of the model-system phenol→phenoxide calibration (−1.077 ppm for the aromatic protons of the same ring, computed with phenol and phenoxide at the identical level, solvent and TMS reference), and the computed mono-phenolate change (−0.553 ppm) is 51 % of that same calibration. The observed change therefore sits *between* "no phenolic deprotonation" and "one full phenolic deprotonation on this ring", and the phenolate model reproduces both the sign and roughly the magnitude. The rearrangement models put the change on the wrong protons (the neutral hydrazone moves H55/H56 but leaves the other ring alone, though with a different magnitude and a different electronic structure; the anionic hydrazone moves *all four* protons by 0.6–1.6 ppm).

### 5.3 Neutral reference and the observed neutral signal

The computed neutral parent gives a mean of 6.902 ppm against the observed 6.80 ppm — a residual of **+0.102 ppm** that applies to every species as a common offset of the level of theory (no measurement error bars were supplied, so no tolerance is invented). All residuals below are quoted with that offset in mind.

### 5.4 Functional robustness of the NMR assignment (PBE0)

With PBE0-D3BJ/def2-SVP and its own single TMS reference (σ = 31.2186 ppm), on the same DMSO geometries:

| candidate | PBE0 mean | residual vs 6.95 | residual vs 6.10 |
|---|---|---|---|
| neutral_parent | 7.076 | +0.126 | +0.976 |
| **phenolate_mono** | **6.527** | −0.423 | **+0.427** |
| phenolate_hydrazone | 5.973 | −0.977 | −0.127 |
| **azoH_N35** | **7.134** | **+0.184** | +1.034 |
| **imideH** | **7.115** | **+0.165** | +1.015 |
| imide_deprot | 7.033 | +0.083 | +0.933 |
| hydrazone_neutral | 6.706 | −0.244 | +0.606 |
| phenolH_A | 7.471 | +0.521 | +1.371 |
| phenolate_di | 5.801 | −1.149 | −0.299 |

The **qualitative** conclusions are functional-independent: the mono-phenolate is still the only candidate whose DMSO shift is close to the observed 6.10 ppm base signal (residual +0.427 ppm with PBE0, +0.249 ppm with B3LYP); the dianion and the anionic rearrangement remain far too low; the cation candidates remain near the acid signal. The **absolute residuals roughly double** under PBE0 (a systematic offset of the whole scale), so the base residual should be read as "+0.25 to +0.43 ppm depending on functional", not as a single number.

---

## 6. Result 3 — can redistribution within the unchanged neutral inventory account for the switch?

**The test.** Two internally rearranged isomers were built with the *same* proton inventory as their exchange counterparts and were optimised, characterised and compared with them under exactly the same conditions:

* `hydrazone_neutral` (H20, 0) — the phenolic H60 relocated to azo N34, ring D in the quinoid pattern (C54=O57, C47=N35) — versus `neutral_parent` (H20, 0);
* `phenolate_hydrazone` (H19, −1) — the same internal rearrangement combined with loss of the other phenolic proton, so that it has exactly the same inventory as `phenolate_mono` — versus `phenolate_mono` (H19, −1).

Within a fixed inventory the two members have the same formula, the same charge and the same solvent, so their absolute energies are directly comparable without any proton reference.

**Thermodynamic result (SMD(water), B3LYP-D3BJ/def2-SVP; ΔG from numerical frequencies at 298.15 K):**

| pair | ΔE / kcal mol⁻¹ | ΔG / kcal mol⁻¹ | Boltzmann fraction of the rearranged isomer at 298.15 K |
|---|---|---|---|
| hydrazone_neutral vs neutral_parent | +9.66 | +11.08 | **7.6 × 10⁻⁹** |
| phenolate_hydrazone vs phenolate_mono | +11.86 | +11.91 | **1.9 × 10⁻⁹** |

Both rearranged forms are the higher-energy isomer of their own inventory and are thermally negligible at 298.15 K. (A caveat on the balance: the neutral parent and phenolate_mono carry one and two soft imaginary modes of −7.1/−20.1/−6.2 cm⁻¹, i.e. a methyl-like torsion and a shallow ring mode, not a saddle point of a chemical step; the rearranged forms, the dianion and the imidic anion have no imaginary modes. This does not affect the isomer comparison but it is the reason the electronic and free-energy differences differ by ~1.4 kcal mol⁻¹.)

**Observable-level result.** The rearrangement also fails on the observables themselves, not only on energetics:

* 440 nm band: the rearranged anion has a bright 438.1 nm root (f = 0.523) whose charge flow is **into the core** (core +0.168, arm A −0.190, arm B +0.024) with no net core-to-arm transfer — the opposite spatial character to the phenolate band, whose flow is core → arm A/phenol-D (−0.149 / +0.267). The neutral rearranged form's nearest 440 nm root (441.2 nm, f = 0.190) has the same "flow into the core" signature, and its dominant root is at 532 nm with the flow arm A → core (core −0.442, arm A +0.588).
* 350 nm band: the neutral hydrazone's strongest root in the 330–370 nm window is 337.2 nm (f = 0.097), i.e. 13 nm from the observation and 5–6× weaker than the imidic cation's 349.9 nm root.
* NMR: the rearranged anion gives 5.798 ppm (−1.104 ppm), roughly 1.6× the observed −0.70 ppm and further from it than the exchange model (+0.249 ppm residual). The neutral rearranged form gives 6.528 ppm, i.e. it would shift the *neutral* signal by −0.374 ppm, which the observation does not support.

**Arithmetic cross-check (explicitly a fit, not a population).** If the observed base signal were a two-species mixture of phenolate_mono and phenolate_hydrazone, matching 6.10 ppm would require ≈55 % mono-phenolate / 45 % rearranged anion under B3LYP (23 % / 77 % under PBE0). The computed free-energy difference of the pair (11.9 kcal mol⁻¹, i.e. a population ratio of ~10⁹:1) is incompatible with any such mixture. The mixture arithmetic is therefore *not* a viable population model, and it is reported only to show that the thermochemistry excludes it.

**What is and is not excluded.** The neutral-rearrangement route is excluded **for the two chemically admissible azo–hydrazone isomers computed here**, on three independent grounds (thermodynamics, band character, NMR magnitude). This does **not** claim that every neutral microspecies of C30H20N6O4 has been eliminated: other neutral tautomers or proton-shifted neutral forms (e.g. proton transfers to the imide nitrogens or to N11/N12 that keep the net charge zero and the formula unchanged) were not computed in this run, and the statement "redistribution inside the unchanged neutral inventory cannot account for the principal switch" is bounded to the rearrangement that was actually built, optimised and tested.

---

## 7. Result 4 — joint species assignment, and what remains unresolved

### 7.1 Acid-responsive species (pH 2, 350 nm)

| evidence | imideH | azoH_N35 | others |
|---|---|---|---|
| strongest root in 330–370 nm (B3LYP) | **349.9 nm, f = 0.548** | 353.5 nm, f = 0.110 | ≤ 0.181 (phenolate_mono 360.1 nm) |
| Δ aromatic mean vs neutral | +0.040 (obs +0.15) | +0.061 (obs +0.15) | phenolH_A +0.397 (too big) |
| residual vs observed 6.95 ppm | **−0.008** | +0.013 | azoH_N34 −0.080, neutral −0.048 |
| PBE0 check | 351.4 nm root falls to f = 0.076; NMR residual +0.165 | NMR residual +0.184 | under PBE0 the azoH_N35 358.9 nm root (f = 0.509) becomes the strongest 330–370 nm root of any candidate |

**Assignment (partial).** The acid-responsive species is **a monoprotonated cation of the parent (C30H21N6O4⁺) formed by adding a proton to the central imide nitrogen N12** (`imideH`); it is the best joint candidate because it simultaneously supplies the most intense 350 nm band in the whole candidate set (f = 0.548, three times the next) and an aromatic shift within 0.01 ppm of the observed acid signal. The functional-robustness check weakens the optical half of this statement (the 350 nm root is not robust in intensity), and the alternative azo-protonated cation `azoH_N35` matches the *NMR* slightly better than imideH and cannot be excluded on NMR grounds alone.

**Unresolved.** (i) The site of protonation in the acid regime — imide N-H vs azo N-H — is not uniquely identified; the two candidates differ by 0.021 ppm in the calculated aromatic mean, far below any meaningful tolerance, and by 0.019 ppm in the PBE0 residual in the opposite direction. (ii) The absolute intensity of the 350 nm band is small compared with the long-wavelength bands and is functional-dependent, so the acid band assignment rests more on the NMR than on the optics. (iii) No population is claimed.

### 7.2 Base-responsive species (pH 14, 440 nm)

| evidence | phenolate_mono | phenolate_hydrazone | others |
|---|---|---|---|
| strong band at 440 nm (B3LYP) | **442.6 nm, f = 1.096** | 438.1 nm, f = 0.523 | none stronger nearer; neutral parent has no 400–500 nm root at all |
| charge flow of that band | **core → arm A (phenol D)**: −0.149 / +0.267 | **flow into the core**: +0.168 / −0.190 | — |
| Δ aromatic mean vs neutral | **−0.553** (obs −0.70) | −1.104 | dianion −1.275, imidic anion −0.046, neutral hydrazone −0.374 |
| residual vs observed 6.10 ppm | **+0.249** | −0.302 | +0.756 to +0.802 for neutral/cationic |
| per-proton pattern | ring-selective (−1.26/−0.94 on the deprotonated ring, −0.14/+0.13 on the other) | all four protons moved by 0.6–1.6 ppm | — |
| PBE0 check | mean 6.527, residual +0.427; strong band 421.4 nm (f = 1.134) | mean 5.973, residual −0.127 | — |
| balanced base couple (HA + OH⁻ → A⁻ + H₂O) | ΔE = −40.22, **ΔG = −40.03 kcal mol⁻¹** | ΔE = −38.03, ΔG = −39.19 kcal mol⁻¹ | imidic anion ΔG = −38.49; 2nd deprotonation ΔG = −30.13 |

**Assignment (well supported at the functional level).** The base-responsive species is the **mono-phenolate of the parent (C30H19N6O4⁻)**: one phenolic OH removed, net charge −1, 274 electrons, closed-shell singlet. This is the only candidate that is simultaneously (i) the only one with an intense transition at 440 nm, (ii) the one whose band has the charge-transfer character expected of a phenolic donor (phenolate → imide core, with the HOMO 92 % on the phenolate arm and the LUMO 61 % on the core), and (iii) the one whose DMSO aromatic shifts reproduce both the size and the ring-selectivity of the observed base downshift. The two other phenolic candidates are excluded on the evidence: the **dianion** overshoots the shift by a factor of ~1.8 (−1.275 vs −0.70) and its 440 nm root is weak (f = 0.048), and the **imidic anion** barely moves the signal (−0.046 ppm) and has no allowed band near 440 nm (f = 0.023 at 434.1 nm).

**Unresolved.** (i) The absolute 442.6 nm agreement is functional-specific (442.6 nm with B3LYP, 421.4 nm with PBE0 on the same geometry); the *ordering* of candidates is stable, the absolute wavelength is not. (ii) Because the parent graph has an automorphism interchanging the two phenolic sites, the assignment identifies "a phenolic OH" but cannot distinguish which of the two symmetry-equivalent rings is deprotonated. (iii) The residual +0.249 ppm (B3LYP) / +0.427 ppm (PBE0) against the observed base signal is retained, not explained; part of it is the common +0.102 ppm level-of-theory offset seen already for the neutral parent. (iv) The observed base shift corresponds to about 65 % of a full phenol→phenoxide aromatic shift on one ring, so a partial (non-stoichiometric) population or a second minor species is possible and is not excluded.

### 7.3 What can and cannot be inferred jointly across water optics and DMSO NMR

* The **water** and **DMSO** measurements were made on nominally different samples: the pH labels are aqueous activities and the DMSO samples carry their own proton activity. Nothing in this run connects them quantitatively.
* Consequently a species may be dominant in one medium and not in the other. The base assignment happens to be jointly supported because the *same* structural change (phenolic deprotonation) explains both an intense 440 nm band in water and the ring-selective −0.55 ppm aromatic shift in DMSO — but this is a consistency argument, not a shared population measurement.
* The acid assignment is *not* jointly robust: the two best NMR candidates (imideH, azoH_N35) are separated by 0.021 ppm, and the optical discriminator that would separate them (the intensity of the 350 nm band) is functional-dependent — under PBE0 the imideH 350 nm root drops to f = 0.076 and the strongest 330–370 nm root of any candidate becomes that of the *azoH_N35* cation (358.9 nm, f = 0.509), which is itself the better NMR candidate.
* A single matching band or a single matching proton shift is never used on its own here: the base assignment requires band position **and** intensity **and** charge-flow character **and** the per-proton NMR pattern **and** a balanced proton reference to agree.

---

## 8. Honest statement of what was and was not computed

* **Computed and retained:** 10 mapped candidates with full proton/charge/electron bookkeeping; 24 equilibrium optimisations (11 species × 2 solvents + H2O/OH⁻/H3O⁺ in water); 11 GIAO-NMR jobs in DMSO (10 species + TMS); 10 vertical TD-DFT jobs in water (5 roots each) plus 10 all-root (20 roots, UPOP) jobs; 8 numerical-frequency jobs (H2O, OH⁻, neutral parent, hydrazone, phenolate_mono, phenolate_hydrazone, imide_deprot, phenolate_di); a phenol/phenoxide calibration pair; and a full PBE0 repeat of the water TD-DFT (10 jobs) and DMSO GIAO NMR (11 jobs). All of this ran as observable managed jobs (95 native ORCA jobs, 46 managed analysis jobs in this run; 141 jobs in total of which 20 failed early for input-format or parser reasons and were corrected).
* **Not computed / not claimed:** explicit aqueous speciation or pH–population curves; finite-temperature MD or explicit-solvent treatment; excited-state (TDDFT-derived) NMR; any second basis set; any candidate beyond the ten listed; any neutral tautomer other than the azo–hydrazone rearrangement; any statement about the relative population of the acid-side candidates; any statement about the 350 nm band's absolute intensity beyond what the computed oscillator strengths show.
* **Known weaknesses:** (i) the base assignment's absolute wavelength agreement is functional-specific; (ii) the acid 350 nm band is much weaker than the long-wavelength bands and its intensity ranking is not robust; (iii) the +0.102 ppm (B3LYP) level-of-theory offset against the observed neutral signal is systematic and uncalibrated; (iv) the neutral parent and phenolate_mono carry 1–2 soft imaginary modes, so their free energies are approximate; (v) the DMSO "acid/neutral/base" conditions are nominal labels whose actual proton activity is unknown; (vi) the optical numbers in this report were **corrected** after the first pass (the oscillator strength had been scaled wrongly by a factor of ≈12 and the singlet/triplet rows of a root index had been collapsed), so the corrected values are the ones used throughout and the earlier ones are superseded.

---

## 9. Reproduction trail

| stage | managed jobs (submission keys) | analysis program | outputs |
|---|---|---|---|
| A — candidate inventory | `cand_build_v6` (job `job_3066ff253abf4cb7a903db9390e58b4e`), `build_decks2` (job `job_88dddb89f83c4eb1a9cc6a9ad9c49bd3`) | `code/build_decks2.py` | `outputs/candidate_inventory_v2.json`, `outputs/decks/*.inp` |
| C — DMSO opt + GIAO NMR | `opt_dmso_*_v1`, `nmr_dmso_*_v1` | — | `outputs/stage_c/geom/*.xyz`, `outputs/stage_e2/combined_nmr.txt` |
| D — water opt + TD-DFT | `opt_water_*_v1`, `tddft_water_*_v1` | — | `outputs/stage_d/geom/*.xyz`, `outputs/stage_e2/combined_tddft.txt` |
| F — NumFreq + calibration | `freq_water_*_v1`, `calib_*_v1` | — | `outputs/stage_f/combined_freq.txt` |
| G/H — all-root UPOP | `upop_water_*_v1` (10 jobs) | `code/analyze_upop.py` (job `job_22ac34900a34459fa585acfe2521657f`) | `outputs/upop_migration.json`, `outputs/upop_migration.csv` |
| E — evidence tables | `stageE_v14` (job `job_9ba87dc6a2774e5f97523b3777a5b284`) | `code/analyze_evidence.py` | `outputs/evidence_summary.json`, `outputs/nmr_evidence.csv`, `outputs/optical_evidence.csv` |
| H — joint assessment + symmetry | `stageH_v3` (job `job_b03dc687cb3440518de7a05f1cfc06f1`) | `code/build_joint_assessment.py` | `outputs/joint_assessment.json`, `outputs/joint_assessment.csv` |
| I — PBE0 robustness | 21 native jobs; `stageI_v3` (job `job_59830ec734e3471b8d6a38d5dac82ae9`) | `code/analyze_robustness.py` | `outputs/robustness_summary.json`, `outputs/robustness_summary.csv` |
| J — balanced proton reference | `stageJ_v4` (job `job_2e47f9f3f03c45f3ba52c4bec87cb0f3`) | `code/analyze_proton_reference.py` | `outputs/proton_reference.json`, `outputs/proton_reference.csv` |
| **L — corrected optical bands** | `stageL_band_final_v2` (job `job_be995fba313c4a38b2b75f9ce8ae6e7c`) | `code/analyze_band_final.py` | **`outputs/band_final.json`, `outputs/band_final.csv`** |
| **M — joint scorecard (corrected)** | `stageM_joint_assessment_final_v1` (job `job_bb290f416b254a358825bf2193630bca`) | `code/build_joint_assessment_final.py` | **`outputs/joint_assessment_final.json`, `outputs/joint_assessment_final.csv`** |

All native stdout is retained under `outputs/execution_jobs/<job_id>/` and packed into the record bundles under `outputs/stage_e2/`, `outputs/stage_f/`, `outputs/stage_g/` and `outputs/stage_i/`; the raw per-run optical stdout is retained under `outputs/stage_g/logs/` and `outputs/stage_i/logs/` (the input of stage L); the ORCA decks and final geometries are retained under `outputs/decks/`, `outputs/stage_c/`, `outputs/stage_d/`, `outputs/stage_f/`, `outputs/stage_g/`, `outputs/stage_h/` and `outputs/stage_i/`.

**Resource accounting for this run:** 141 managed jobs (121 successful, 20 failed and corrected), of which 95 native ORCA and 46 managed analysis; summed job wall time 332 604 s; 484.5 core-hours of sampled user+system CPU time.
