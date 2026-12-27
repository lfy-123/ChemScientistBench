# Dye 2a: what molecular change explains the acid–base optical and NMR response?

**Paper:** paper_988bc12ae3768679 · **Mode:** method-guided reproduction · **Date:** 2026-12-07

## 1. Question

Dye 2a (neutral C30H20N6O4, mapped parent in `data/parent_structure.sdf`) shows, in water, an absorption
maximum at **350 nm at pH 2** and **440 nm at pH 14**, and, in DMSO, an aromatic-proton signal group
(maps **45, 46, 55, 56** — the protons adjacent to the two phenolic groups) at **6.95 ppm (acid),
6.80 ppm (neutral), 6.10 ppm (base)** vs TMS.

Which molecular changes explain this? In particular: is the switch driven by **net proton exchange**
(deprotonation in base, protonation in acid) or merely by **internal proton/bond rearrangement**
(azo ↔ hydrazone tautomerization) within the same atomic inventory?

## 2. Methods and conventions

| Strand | Level | Solvent | Notes |
|---|---|---|---|
| Pre-optimization | xTB 6.7.1 GFN2 + ALPB | water / DMSO | starting geometries only |
| Geometry | ORCA 6.1.1, r2SCAN-3c, TightOpt | CPCM(water) for optics/thermo; CPCM(DMSO) for NMR | 9 + 9 jobs, all converged |
| Absorption | TD-DFT CAM-B3LYP/def2-TZVP, 25 roots, LR-CPCM | CPCM(water) | vertical excitations; dominant 250–700 nm state; NTO/orca_2json Mulliken fragment character |
| ¹H NMR | GIAO PBE0/def2-TZVP | CPCM(DMSO) | δ = σ(TMS) − σ(sample); TMS computed at the same level (σ = 31.708 ppm) |
| Thermochemistry | r2SCAN-3c harmonic frequencies, 298.15 K | CPCM(water) | 0 imaginary modes for every species; balanced cycles HA + H2O → A⁻ + H3O⁺ and AH⁺ + H2O → A + H3O⁺ |

Conventions: **optics = water, NMR = DMSO** (kept distinct); atom order in candidate files = RDKit parse
order of the parent mapped SMILES (minus removed H, plus added H appended) — verified by checking that
every added H sits 0.98–1.03 Å from its planned heavy atom in the optimized geometry. The C30N6O4
skeleton and all atom maps are preserved; no synthesis, degradation, or redox was modeled.

Candidates (all built from the mapped parent): **neutral azo**, **mono-phenolate** (−H59),
**bis-phenolate** (−H59, −H60), **azo-protonated at N36 / N33**, **bis-azo-protonated** (+H61, +H62),
**carbonyl-O9-protonated**, **mono-hydrazone** (H59 → N33, ring quinoid), **bis-hydrazone**
(H59,H60 → N33,N34). Plus TMS, H2O, H3O⁺ for reference/thermochemistry.

## 3. Results

### 3.1 Optical (water, TD-DFT // r2SCAN-3c/CPCM(water))

| Species | λmax calc (nm) | f | Character of dominant transition | Observed |
|---|---|---|---|---|
| neutral azo | **406.6** | 3.13 | ππ*/CT: hole on both phenol+inner rings & core; particle 56% on central dione | (neutral not supplied) |
| mono-phenolate | 486.8 | 1.92 | phenolate→core CT | — |
| **bis-phenolate** | **495.4** | 3.31 | **phenolate→core CT: hole 61% on the two O⁻ rings, particle 66% on core** | **pH14 = 440** |
| mono-hydrazone | 439.4 | 2.12 | quinoid-side CT | — |
| bis-hydrazone | 446.7 | 3.79 | bis-quinoid CT | — |
| azo-H⁺ (N36) | 485.7 | 2.85 | red-shifted CT (secondary bright states 353.9/359.4 nm, f = 0.55/0.26) | — |
| azo-H⁺ (N33) | 457.2 | 2.63 | red-shifted CT | — |
| bis-azo-H⁺₂ | 504.0 | 3.91 | strongly red-shifted CT | — |
| **carbonyl-O9-H⁺** | **334.2** | 1.13 | excitation onto azo/inner-ring side, away from the protonated core | **pH2 = 350** |

TD-DFT runs ~55 nm long on the phenolate CT band (495 vs 440), so **shift directions and rough positions**
are the meaningful comparison. Directionally: only **deprotonation** reproduces the base red shift, and
only **carbonyl-O protonation** reproduces the acid blue shift; every azo-protonated candidate red-shifts.

### 3.2 ¹H NMR (DMSO, GIAO // r2SCAN-3c/CPCM(DMSO), Δδ vs computed neutral)

Computed neutral δ: H45 7.42, H46 7.63, H55 7.63, H56 7.41 (mean 7.52; observed neutral signal 6.80 →
constant **+0.72 ppm method offset**, so only Δδ is compared).

| Species | H45 | H46 | H55 | H56 | mean Δδ | pattern |
|---|---|---|---|---|---|---|
| mono-phenolate | −0.66 | −0.89 | −0.01 | +0.00 | **−0.39** | one ring only |
| **bis-phenolate** | −0.66 | −0.90 | −0.87 | −0.67 | **−0.78** (spread 0.03) | **uniform, both rings** |
| azo-H⁺ (N36) | +0.20 | +0.02 | +0.01 | +0.01 | +0.06 | small |
| bis-azo-H⁺₂ | +0.24 | −0.01 | −0.02 | +0.25 | +0.12 | small |
| carbonyl-O9-H⁺ | +0.11 | −0.08 | −0.20 | +0.25 | +0.02 | small, mixed |
| mono-hydrazone | −0.50 | −0.61 | −0.00 | −0.00 | **−0.28** | **one ring only** |
| bis-hydrazone | −0.40 | −0.72 | −0.61 | −0.50 | −0.56 (spread 0.32) | both rings, uneven |
| **Observed** | | | | | **base −0.70, acid +0.15** | |

The base observation (uniform −0.70 across all four protons) matches the **bis-phenolate** (−0.78,
spread 0.025 ppm) — the mono species shift only one ring. The acid observation (+0.15) is small and
**cannot discriminate** the protonation site (all acid candidates give +0.02 to +0.12).

### 3.3 Thermochemistry (r2SCAN-3c/CPCM(water), 298 K; all minima, 0 imaginary modes)

| Quantity | Value | Meaning |
|---|---|---|
| ΔG(mono-hydrazone − azo) | **+1.57 kcal/mol** | azo neutral is the stable tautomer (~7% hydrazone) |
| ΔG(bis-hydrazone − azo) | **+4.14 kcal/mol** | bis-hydrazone ~0.1% population |
| ΔG(O9-H⁺ − azo-N36-H⁺) | **+16.23 kcal/mol** | azo N is the thermodynamically preferred protonation site |
| pKa (phenol OH₁ / OH₂, cycle) | 29.6 / 29.2 | **absolute values unreliable** (CPCM anion solvation); direction only |
| pKa (azo AH⁺ / O9 AH⁺, cycle) | 18.1 / 6.2 | ordering meaningful; absolutes carry CPCM error |

## 4. Verdicts

1. **Base (pH 14) = bis-phenolate dianion — net loss of two phenolic protons.** Supported jointly:
   red shift to the phenolate→core CT band (495 calc vs 440 obs; neutral 407) **and** uniform upfield
   NMR shift (−0.78 calc vs −0.70 obs, both rings, spread 0.025 ppm). The mono-phenolate is the
   partial-deprotonation intermediate (ring-selective −0.39).

2. **Acid (pH 2) = net proton uptake; the 350 nm band carries carbonyl-O-protonated character.**
   The blue shift is reproduced **only** by the O9-protonated cation (334.2 nm); all azo-protonated
   candidates compute red-shifted bands (457–504 nm), refuting azo protonation as the observed acid
   species. The +0.15 ppm NMR change is compatible with every acid candidate.

3. **Internal redistribution alone is refuted.** Three independent discriminators: (i) both hydrazone
   tautomers are thermodynamically minor (+1.57/+4.14 kcal/mol); (ii) the accessible mono-hydrazone
   shifts only one ring (−0.28) vs the observed uniform −0.70 on both rings; (iii) no neutral tautomer
   can produce the 350 nm acid band — tautomerization only red-shifts (439/447 nm). The near-coincidence
   of the bis-hydrazone band (446.7 nm) with the observed base 440 nm is accidental and fails the joint
   test. **The observations require net proton exchange.**

4. **Unresolved (stated explicitly):** thermochemistry favors azo-N protonation over O-protonation by
   16.23 kcal/mol, while the observed 350 nm band matches only the O-protonated form. Net proton uptake
   in acid is certain; which site carries it in aqueous equilibrium is not settled by this evidence
   (candidate resolutions: CPCM solvation error on the cation gap, or an optically weak azo-protonated
   CT band whose intensity TD-DFT overestimates — its 353.9 nm secondary state, f = 0.55, is close to
   the observed maximum).

## 5. Provenance

All computations ran through the managed layers (xTB / ORCA 6.1.1 native jobs; RDKit + Python analysis in
the managed `core` runtime). Full job-id manifest: `code/run_plan.json`; per-job inputs/outputs under
`outputs/execution_jobs/job_*/`; final parsed results in
`outputs/execution_jobs/job_dda2d21212d9404d83d729248a6b51f4/outputs/analysis/results.json`
(with `uv_vis_table.csv`, `nmr_shifts.csv`, `thermo.csv`). ~78 job submissions, ≈125 core-hours.
Early analysis submissions (v1–v3) failed on script defects and were fixed and rerun (v4–v6); one TMS
NMR submission was resubmitted after a resource-validation failure. No data/ files were modified.
