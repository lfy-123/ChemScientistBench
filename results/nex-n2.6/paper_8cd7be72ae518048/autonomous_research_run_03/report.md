# Case 07 — Pd/dippf-catalyzed Heck arylation of 1,2-dihydronaphthalene: computational study

## 1. Question and experimental frame

The task asks why the Heck reaction of 1,2-dihydronaphthalene (DHN) with 4-tert-butyl iodobenzene gives opposite regioisomers under two catalytic conditions:

- **Condition 1 (β-selective):** Pd(OAc)₂ (5 mol%), dippf (6 mol%), KOPh (3 eq), n-Bu₄NI (0.1 eq), Et₂O, 100 °C → 91 % yield, β/α = 45:1 (β product = 3-(4-tert-butylphenyl)-1,2-dihydronaphthalene).
- **Condition 2 (α-selective):** Pd(dba)₂ (5 mol%), dippf (10 mol%), DABCO (3 eq), Et₂O, 100 °C → ~60 % combined yield, α/β = 7:1 (α product = 1-(4-tert-butylphenyl)-1,2-dihydronaphthalene).

Three results were requested: (1) matched α/β Gibbs barriers and their difference under each condition; (2) how catalyst coordination changes access to olefin-bound states (binding/access free energies); (3) a styrene control (binding ratios, competing barriers, and styrene-vs-DHN insertion-barrier differences on matched references).

## 2. Computational protocol

All electronic-structure work was run through the managed toolbox (`submit_native_job`, ORCA 6.1.1) with charge and multiplicity declared on every input:

- **Level:** B3LYP-D3BJ/def2-SVP, def2-ECP on Pd/Fe/I, RIJCOSX + def2/J, CPCM diethyl ether (ε = 4.34, n = 1.3526) — the experimentally used solvent.
- **Minima:** Opt + analytic AnFreq (2 catalysts: neutral [Pd(dippf)(Ph)(I)] and cationic [Pd(dippf)(Ph)]⁺; 2 olefins: DHN and styrene; 4 olefin π-complexes).
- **Transition states:** OptTS with Calc_Hess, seeded from GFN-xTB distance-restrained guesses for the two insertion regio-routes (α = Ar→C4, the ring-adjacent olefinic carbon; β = Ar→C3) on both catalyst states and both olefins (8 searches).
- **Thermochemistry:** GoodVibes 4.3.0 at the reaction temperature, 373.15 K, harmonic, scale factor 1.0, over the completed ORCA outputs.
- **Diagnostics:** a Pd-coordination analysis of every optimized complex (nearest-neighbor elements/distances around Pd).

Every number below traces to the ORCA outputs and the GoodVibes result collected in `report/results.json` (`evidence` section; job logs under `outputs/execution_jobs/`).

## 3. What the calculations established

### 3.1 Catalyst reference states (reliable)

The neutral catalyst optimizes to the expected square-planar Pd(II) complex: Pd–C(aryl) 2.04 Å, Pd–P 2.35/2.48 Å, Pd–I 2.74 Å. The cationic 14-electron state [Pd(dippf)(Ph)]⁺ caps its vacant site with an intramolecular agostic C–H contact (H···Pd 2.54 Å) from a dippf isopropyl group. These are the references for conditions 1 and 2 respectively.

### 3.2 Olefin access and binding (computed, but ligand-labile)

Association free energies at 373.15 K, G(complex) − G(catalyst) − G(free olefin):

| catalyst state | olefin | ΔG_assoc (kcal/mol) |
|---|---|---|
| neutral | DHN | +23.82 |
| neutral | styrene | +22.41 |
| cationic | DHN | +59.92 |
| cationic | styrene | +17.60 |

All are endergonic, and the coordination diagnostics show why they must **not** be read as clean binding strengths: on optimization, the neutral-catalyst complexes expel iodide from Pd (Pd···I > 3.1–3.3 Å), the cationic DHN complex expels the dippf chelate completely (both P > 2.9 Å), and the cationic styrene complex dissociates one phosphine arm. The computed values therefore mix olefin binding with iodide/chelate redissociation. What the analysis *does* establish is that olefin capture by these catalysts is coupled to substantial ligand rearrangement — coordination access to the olefin-bound state is controlled by ligand lability (I⁻ and hemilabile phosphine dissociation), not by simple associative binding.

### 3.3 Insertion transition states (4 of 8 validated)

Validated first-order saddles (exactly one imaginary mode):

| route | catalyst state | ν_imag (cm⁻¹) | ΔG‡ vs separated references (kcal/mol) |
|---|---|---|---|
| α (Ar→C4) | neutral | −224.1 | 66.01 |
| β (Ar→C3) | cationic | −14.6 | 66.56 |
| β (Ar→Cβ) | neutral, styrene | −24.7 | 37.54 |
| α (Ar→Cα) | cationic, styrene | −26.2 | 37.92 |

The neutral-styrene-α stationary point carries two soft imaginary modes (−30.4/−28.5 cm⁻¹) and is not a clean saddle (ΔG‡ = 95.7 kcal/mol, indicative only). Three searches — **neutral-β, cationic-α, cationic-styrene-β** — collapsed to lower-lying ligand-rearranged structures with all-real frequencies (lowest +4.8/+5.0/+9.8 cm⁻¹), i.e. no saddle was found for those routes despite repeated restarts from the best available geometries.

### 3.4 Consequence for the α/β question

Because only one route per condition produced a validated saddle, the matched ΔΔG‡ = ΔG‡_α − ΔG‡_β under condition 1 and under condition 2 **could not be computed**. Moreover, the absolute barriers that were obtained (37–96 kcal/mol vs separated catalyst + olefin) are far above physical Heck barriers, which — together with the coordination analysis — identifies a reference-state mismatch: the located saddles/complexes have different ligand-dissociation states than the intact catalyst references. The computed ΔΔG‡ for the neutral-styrene pair (+58.1 kcal/mol) is therefore a diagnostic artifact, not a selectivity prediction. The experimentally observed switch (45:1 β under condition 1 vs 7:1 α under condition 2) remains **computationally unresolved** in this work.

## 4. Honest assessment and what a follow-up needs

The study delivered: (i) validated catalyst and olefin reference states; (ii) a complete documentation of the ligand-lability problem that any mechanistic model of this system must confront (iodide and hemilabile phosphine dissociation upon olefin capture); and (iii) four validated insertion saddles. It did **not** deliver the requested selectivity numbers, because the unrestrained complex/TS optimizations relax to ligand-dissociated structures. A follow-up should (a) re-optimize the π-complexes and TSs with the iodide/phosphine coordination retained (restraints or explicit counterion, e.g. K⁺/n-Bu₄N⁺·I⁻), (b) seed the TS searches from those complexes, (c) confirm each saddle with IRC, and (d) use quasi-harmonic (Grimme) Gibbs energies, which GoodVibes already computed, before quoting selectivities.

## 5. Artifact map

- ORCA inputs: `outputs/orca_inputs/*.inp`
- ORCA outputs/logs: `outputs/execution_jobs/<job_id>/stdout.log`
- GoodVibes 373.15 K result: `outputs/execution_jobs/job_02bee6e1d3f9436d9aa6dab2e7783123/result.json`
- Metrics and coordination diagnostics: `outputs/execution_jobs/job_91f3d4f7e4a04032bc6a53b272e928fa/outputs/analysis/metrics.json`, `.../metrics_summary.txt`, `outputs/execution_jobs/job_31e69ef6850e4262a4b328713eb19c6d/outputs/analysis/pd_coordination.txt`
- Recovered TS geometries: `outputs/execution_jobs/job_3541a588d6aa498ea1c6099de15ac811/outputs/geometries/`, `outputs/execution_jobs/job_3ed7c5f33f8d45d78776e216f5f52283/outputs/geometries/`, `outputs/execution_jobs/job_a03ff6ed38ec43c9b2ce06d6e6410bac/outputs/geometries/`, `outputs/geometries/`
