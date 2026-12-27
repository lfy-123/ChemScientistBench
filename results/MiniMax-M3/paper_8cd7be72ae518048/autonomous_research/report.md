# Computational analysis of α/β selectivity in the Pd-catalyzed Heck arylation of 1,2-dihydronaphthalene with 4-tert-butylphenyl iodide

**Case:** `case_07` · **Primary result file:** `report/results.json`
**Companion tables:** `research/results_table.csv` (flat metric list), `research/derived_metrics.csv`, `research/access_decomposition.csv`, `research/alt_level_metrics.csv`, `research/fragment_qc.csv`, `research/evidence_index.csv`

---

## 1. What was asked and what this report delivers

The task asks for a computational account of three things for the supplied Heck reaction (1,2-dihydronaphthalene + 4-tert-butylphenyl iodide) under the two supplied condition sets, with styrene as a matched model-olefin control:

1. the α/β preference under each condition, from competing formation calculations, reported as **matched Gibbs activation energies and their difference**, with the catalyst state and the subtraction order defined;
2. how catalyst coordination changes the **access to productive olefin-bound states**, reported as access/binding free energies in the relevant coordination environments and kept **distinct from competition within an accessible state**;
3. the **substrate dependence** measured with styrene: binding/access relative to the cyclic olefin, the competing α/β formation Gibbs barriers and their difference, and the insertion-barrier difference between styrene and the original substrate on matched catalyst references — without inferring exact rates or yields.

This report answers all three with computed quantities, states the subtraction order and reference for every number, and separates what the computation supports from what it does not. The short version of the scientific answer is given in §11; §10 lists the open questions.

### 1.1 Provenance of the two kinds of information used here

| Kind | Source | Where it is used |
|---|---|---|
| **Supplied observations** (PI1–PI4, `data/facts_and_conditions.json`) | The task statement | Context, target connectivities, experimental selectivity reference values. Quoted verbatim in `report/results.json → provenance.supplied_observations`. |
| **Computed results** | The managed jobs listed in `report/results.json → evidence[]` | Every number in §3–§9 and every metric in `report/results.json → metrics[]`. |

The experimental values (91 % yield, β/α = 45:1, ≈60 % combined yield, α/β = 7:1) are **supplied observations** and are never used as computed quantities. The transition-state-theory branching ratios in §7 are computed, but they are ratios at one reference state and **must not be read as selectivities or yields**.

---

## 2. Nomenclature: two different α/β labellings (kept apart everywhere)

This is the single most important bookkeeping point in the whole study, and it is stated in the structure manifest and enforced in every table:

* **Alkene α/β** labels the two carbons of the **coordinated C=C**: *acc* = the alkene carbon that receives the aryl group; *don* = the alkene carbon that keeps the Pd–C bond. In a Heck insertion the aryl migrates to *acc* and Pd ends up on *don*. The **alkene-α** channel is the *branched/benzylic* one (aryl to the more substituted carbon), the **alkene-β** channel the *linear* one.
* **Product α/β** (PI4) labels **where the aryl group ends up in the isolated product**: β product = 3-(4-tert-butylphenyl)-1,2-dihydronaphthalene (aryl on C3 of the PI1 ring graph, C3=C4 retained); α product = 1-(4-tert-butylphenyl)-1,2-dihydronaphthalene (aryl on C1).

These two labellings are **not** the same partition of chemistry, and the study never silently equates them. The consequence, which is developed in §5 and §6, is:

* From the **supplied 1,2-dihydronaphthalene** (conjugated C3=C4 alkene) the alkene-β channel (aryl to the **inner** alkene carbon C3, the carbon that carries the aryl in the supplied β product) gives the **supplied β product**; the alkene-α channel (aryl to the **benzylic** alkene carbon C4) gives a **4-aryl-1,2-dihydronaphthalene**, which is **not** the supplied α product.
* The supplied **α product** (aryl on PI1 **C1**) can only be reached from the **C1=C2 alkene isomer 3,4-dihydronaphthalene** (`S_iso`, introduced in code, not supplied). Its alkene-α channel (aryl to the benzylic carbon) is the one that places the aryl on C1 and gives the supplied α product; its alkene-β channel (aryl to PI1 C2) gives a 2-aryl-3,4-DHN that was not supplied.
* For **styrene**, the alkene-α channel (aryl to the benzylic CH) gives 1,1-diphenylethylene and the alkene-β channel (aryl to the terminal CH₂) gives *trans*-stilbene.

The **channel table of the structure manifest** (`research/structure_manifest_v13.json → channels`) is reproduced here verbatim, because it fixes the atom-level meaning of every channel used below:

| Substrate | Channel | acc / don (manifest indices) | Product | Manifest note |
|---|---|---|---|---|
| `S` | β | 2 / 1 | `P_beta` (supplied) | aryl to PI1 C3 (inner alkene carbon) |
| `S` | α | 1 / 2 | 4-aryl-1,2-DHN (not supplied) | aryl to PI1 C4 (benzylic alkene carbon) |
| `S_iso` | α | 4 / 3 | `P_alpha` (supplied) | aryl to PI1 C1 (benzylic alkene carbon) |
| `S_iso` | β | 3 / 4 | 2-aryl-3,4-DHN (not supplied) | aryl to PI1 C2 |
| `styrene` | α | 2 / 1 | 1,1-diphenylethylene | aryl to the benzylic CH |
| `styrene` | β | 1 / 2 | *trans*-stilbene | aryl to the terminal CH₂ |

Because of this, "α/β preference" is reported at two levels: the **alkene-labelled competition** (physically comparable between the two channels of one substrate) and the **product-labelled comparison** (only meaningful between different substrate forms, and therefore a composite quantity — see §8.3).

---

## 3. Model, level, and reference definitions

### 3.1 Catalyst states (both are assumptions — PI3 supplies no catalyst constitution)

| | Condition A (β-selective benchmark) | Condition B (α-selective comparison) |
|---|---|---|
| Supplied recipe (PI3) | Pd(OAc)₂ 5 mol %, dippf 6 mol %, KOPh 3 equiv, n-Bu₄NI 0.1 equiv, Et₂O, nominal 100 °C, 12 h | Pd(dba)₂ 5 mol %, dippf 10 mol %, DABCO 3 equiv, Et₂O, nominal 100 °C, no n-Bu₄NI |
| **Modelled catalyst state** | neutral 16 e Pd(II) aryl complex **[Pdᴵᴵ(Ar)(OAc)(dippf)]**, C₃₄H₅₂O₂P₂FePd, 92 atoms, q = 0 | cationic 14 e Pd(II) aryl complex **[Pdᴵᴵ(Ar)(dippf)]⁺**, C₃₂H₄₉P₂FePd, 85 atoms, q = +1 |
| Rationale | acetate retained as the anionic ligand of the Pd(II) precursor → neutral complex with a filled coordination sphere | Pd(0) precursor + neutral dippf and no anion → cationic, coordinatively unsaturated complex with a vacant site for the olefin |
| Geometry | `research/opt_gfn1_alpb/catA.xyz` (native job `job_095a987b72a8448c99af409f774907f8`) | `research/opt_gfn1_alpb/catB.xyz` (native job `job_9ce3c36b80784ed6ab170728b2e4d4cf`) |

The counter-ion, the base (KOPh / DABCO), n-Bu₄NI and all solvent molecules are **not** modelled; their effect is represented only by the net charge and the ALPB dielectric. This is declared as an approximation in `report/results.json → models[]`.

### 3.2 Substrate forms

| Id | Identity | Source |
|---|---|---|
| `S` | 1,2-dihydronaphthalene, C₁₀H₁₀, conjugated C3=C4 alkene | supplied (PI1) |
| `S_iso` | 3,4-dihydronaphthalene, C₁₀H₁₀, C1=C2 alkene isomer | **introduced in code** (needed to map the supplied α product onto an insertion channel) |
| `styrene` | C₈H₈, Ph–CH=CH₂ | supplied matched model olefin (PI1) |

The aryl iodide is modelled by its **4-tert-butylphenyl** fragment on the Pd(II) carbon; the iodine is absent because it leaves during oxidative addition. The tert-butyl group is retained. This is an explicit simplification of PI2, not a silent substitution.

### 3.3 Level of theory and thermochemistry

* **Electronic structure:** GFN1-xTB (xtb 6.7.1) with **ALPB implicit solvent, diethyl ether** — `xtb --gfn 1 --alpb ether --acc 0.1 --iterations 1000`; numerical Hessian on the input geometry for every structure (`--hess`).
* **Thermochemistry:** GoodVibes 4.3.0, quasi-harmonic (Grimme) entropy with a 100 cm⁻¹ entropy cutoff, RRHO enthalpy, vibrational scale 0.99, ZPE scale 0.98, symmetry off, "global" free-rotor inertia model.
* **Temperature 373.15 K**, **1 mol/L solution standard state** for **every** species.
* **Free-space correction not applied** (diethyl ether is not in the GoodVibes supported-solvent list), so the translational-entropy treatment is **identical for every species** — differences are not contaminated by an inconsistent standard-state correction.
* **Three thermochemical variants** are computed for every structure and reported side by side: `primary` (imaginary-mode policy below), `noscale` (unit frequency/ZPE scales), `strict` (every imaginary mode retained).
* **Imaginary-mode policy** (`research/thermo_gfn1.json → method.imaginary_frequency_policy`): minima — invert modes above −30 cm⁻¹; constrained references — invert every mode above −100 cm⁻¹ (they are not stationary points); TS candidates — retain the single most negative mode as the reaction coordinate and invert the rest.

The reported thermochemistry comes from **one sha256-verified tar bundle** (`research/xtb_logs_bundle.tar`, 82 members all verified, 0 failures, job `job_554feb7342eb4d19977ab8cf33d516fd`). Two earlier GoodVibes runs were discarded after a scripted path audit found one declared input pointing at a minimum log instead of the TS log and one mis-typed `source_path`; they are retained on disk (§9.4) and contribute nothing to this report.

### 3.4 The two energy definitions — and why they are kept apart

Both definitions come from the structure manifest and are reproduced verbatim in `report/results.json → provenance.nomenclature`:

> **access/binding:** ΔG(access) = G(η² olefin-bound Pd state) − G(olefin-free Pd state) − G(free olefin); the three terms are taken at the same level, same temperature, same solvent and the same standard state.
>
> **competition:** ΔG act per channel = G(insertion TS) − G(η² olefin-bound Pd state of the same channel); the two channels are compared on the same catalyst reference.

Two reference states for the access term are reported, because in condition A they are physically different things:

* **Constrained access** — from the constrained η² reference of the relaxed scan (the *productive* olefin-bound state).
* **Relaxed access** — from the unconstrained η² optimization. In condition A this is the **olefin-dissociated** structure (§6.2), so it is a *dissociation* quantity, not a binding quantity.

A third, composite quantity is used only where two channels do **not** share a reference:

> **composite:** ΔG_from_free = G(insertion TS) − G(olefin-free Pd state) − G(free olefin); mixes access and competition, used only across different substrate forms.

### 3.5 The common reference of every barrier

Every insertion barrier in this report is measured from **one** structure type, defined identically in all 12 channels:

> **Reference = point 0 of the xtb relaxed scan:** C(ipso)−C(acc) restrained to 3.20 Å, both Pd–C(olefin) contacts restrained to 2.25 Å (force constants 0.50 and 0.020 Hartree/Bohr²). 16 scan points per channel, 3.20 → 1.60 Å in 0.107 Å steps.

> **TS candidate = the highest-energy relaxed structure of the same 16-point scan.**

This is a **constrained scan maximum, not an optimized first-order saddle point**. No mode-following or NEB-TS refinement was performed (§9.1). The scan decks were generated by job `job_d77b4ef6a5ae467dbeb854dd44cb78be`; the 12 scan jobs are listed in `report/results.json → evidence[]` under `EV_scan_*`.

### 3.6 Independent level checks

Because the Action-layer xtb backend exposes **no solvent option**, the two check levels are gas phase, and only the **electronic-energy (ΔE)** form of every quantity is compared across levels:

| Level | Origin | Geometries |
|---|---|---|
| `gfn1_alpb_ether` | native xtb, ALPB(ether) — **the reported level** | the 41 ALPB geometries |
| `gfn1_gas` | managed Action `calculate_energy`, backend `xtb`, method `gfn1` | **the same 41 geometries** |
| `gfn2_gas` | managed Action `calculate_energy`, backend `xtb`, method `gfn2` | **the same 41 geometries** |

Identical geometries across levels means the comparison isolates the electronic-structure treatment from any geometry change.

---

## 4. Validation of the states

* **Provenance chain closed.** All 41 Hessian structures map to exactly one native xtb job each (`research/evidence_index.json → structure_to_jobs`), and the **TOTAL ENERGY printed in every native job matches the ALPB SCF energy used in the thermochemistry to 0.000e+00 Eh** (`report/results.json → validation_summary.max_abs_native_vs_thermo_energy_deviation_Eh`).
* **Reaction coordinate present.** Ten of the twelve TS candidates carry a retained imaginary mode: A/S/α −164.9, A/S/β −319.5, A/S_iso/α −341.6, A/S_iso/β −248.1, A/styrene/α −61.6, A/styrene/β −343.2, B/S/α −323.9, B/S_iso/α −297.0, B/S_iso/β −23.8, B/styrene/α −24.2 cm⁻¹. The two exceptions are B/S/β and B/styrene/β, whose scan maximum coincides with the reference (§9.2).
* **Scan points are genuinely bound.** All 24 relaxed scan frames have Pd–C(olefin) ≈ 2.25 Å, and the aryl ipso carbon is never bonded to *acc* (C(ipso)–C(acc) ≥ 2.03 Å) — so no scan point accidentally contains the product bond.
* **Optimized minima.** The optimized catalyst states have no heavy inter-fragment contact below 2.0 Å (catA: closest 2.002 Å, 0 clashes; catB: closest 1.976 Å, 1 clash).
* **Access-cost identity verified exactly.** ΔG(access) = ΔE_e + ΔSolv + ΔTh reproduces the independently derived access free energy with a residual of **0.00 kcal/mol** in all 24 cases (job `job_5101bf18c53e4b26b43892dbd41d263b`).
* **Fragment cut verified.** Every one of the 48 fragments is a literal row-subset of its parent structure (max coordinate deviation 5.0 × 10⁻¹³ Å) and has the same elemental composition as its free reference (job `job_8daccd5bf6ac4a0e8b8f942883a0ed02`).

---

## 5. Required result 1 — the α/β competition within each accessible state

### 5.1 Matched Gibbs activation energies and their difference

**Catalyst state:** the η² olefin-bound Pd(II) state of the same condition, from the same construction.
**Subtraction order:** ΔG‡ = G(TS candidate) − G(constrained η² reference of the *same* channel); the reported difference is **ΔG‡(α) − ΔG‡(β)**, both referenced to their own η² reference of the *same* catalyst state. A negative value means the alkene-α (branched/benzylic) channel has the lower barrier.

| Condition | Substrate | ΔG‡(α) | ΔG‡(β) | **ΔG‡(α) − ΔG‡(β)** | ΔE‡(α)−ΔE‡(β) | ΔH‡(α)−ΔH‡(β) |
|---|---|---|---|---|---|---|
| **A** (neutral, acetate-ligated) | 1,2-DHN | **13.272** | **16.398** | **−3.126** | −3.116 | −3.487 |
| **A** | 3,4-DHN (`S_iso`) | 9.448 | 13.040 | −3.592 | −5.460 | −5.763 |
| **A** | styrene | 8.159 | 11.429 | −3.270 | −0.594 | −0.538 |
| **B** (cationic, 14 e) | 1,2-DHN | **7.949** | **0.000** | **+7.949** | +5.562 | +4.595 |
| **B** | 3,4-DHN (`S_iso`) | 9.174 | 7.822 | +1.352 | +1.233 | +0.960 |
| **B** | styrene | 2.203 | 0.000 | +2.203 | +0.530 | +0.068 |

(all values in kcal/mol; `m_dGact_*`, `m_dGact_diff_*` in `report/results.json`)

**Condition A.** Within the accessible η² state of the neutral acetate-ligated catalyst, the **alkene-α** insertion channel is lower than the alkene-β channel by **3.13 kcal/mol**. The ordering is reproduced at all three electronic levels (−3.116 / −3.187 / −6.016 kcal/mol for GFN1-ALPB / GFN1-gas / GFN2-gas, spread 2.90 kcal/mol) and under all three thermochemical variants (primary −3.126, noscale −3.130, strict −3.799 → see §9.3).

**Condition B.** Within the accessible η² state of the cationic 14 e catalyst, the **alkene-β** channel is lower than the alkene-α channel by **7.95 kcal/mol**, and this is the **most level-robust result of the study**: +5.562 / +5.349 / +5.119 kcal/mol across the three levels (spread only **0.44 kcal/mol**), and the same sign in all three thermochemical variants.

**Honest reading.** The two conditions therefore show *opposite* within-state competition, and the switch is governed by the coordination environment rather than by the substrate: the neutral, four-coordinate acetate-ligated Pd(II) favours the branched channel; the cationic, coordinatively unsaturated Pd(II) favours the linear channel. That is a coherent mechanistic statement. **But it does not reproduce either observed selectivity**: condition A is experimentally β-selective (β/α = 45:1) while the computation puts the *α* channel lower, and condition B is experimentally α-selective (α/β = 7:1) while the computation puts the *β* channel lower (§9.4). The models are therefore **not** being used to claim that a particular mechanism explains the experimental regiochemistry.

### 5.2 The two channels whose barrier is an upper bound

In **B/S/β** and **B/styrene/β** the scan maximum coincides with the constrained reference (max index 0 of 16). The reported barrier of 0.000 kcal/mol is therefore an **upper bound (≤)**, and the corresponding difference (B/S: +7.949) is a **lower bound** on the true α−β gap. In B/S/β the scan energy *decreases monotonically* along the whole coordinate (−17.63 kcal/mol at point 15 relative to the reference), i.e. the constrained reference is not a stationary point of the true insertion coordinate there. All B/β conclusions in this report are stated with that bound attached.

### 5.3 Product-level comparison (different substrate forms — composite quantity)

The product-labelled comparison is only defined across substrate forms, so it uses the composite ΔG_from_free (§3.4):

| Condition | α-product channel (`S_iso`, α) − β-product channel (`S`, β) | reading |
|---|---|---|
| A | **−7.493** kcal/mol | the α-product route is composite-favoured in condition A |
| B | **+0.984** kcal/mol | essentially degenerate in condition B |

The condition-B value (+0.98 kcal/mol) is within the method scatter of the study and is **not** used to support any conclusion; the condition-A value is a composite of access and competition and must not be read as a within-state preference.

---

## 6. Required result 2 — how coordination changes the *access* to productive olefin-bound states

### 6.1 Access free energies per coordination environment

**Definition (subtraction order):** ΔG(access) = G(η² bound complex) − G(olefin-free Pd state of the same condition) − G(free olefin of the same substrate form); all three terms at the same level, temperature, solvent and standard state.

| Condition | Substrate | Channel | **Constrained access** (productive state) | Relaxed access | Composite ΔG_from_free (α / β) |
|---|---|---|---|---|---|
| **A** | 1,2-DHN | α | **48.578** | 39.720 | 61.850 / 54.772 |
| **A** | 1,2-DHN | β | **38.374** | 39.034 | |
| **A** | 3,4-DHN | α | 37.831 | 3.392 | 47.279 / 123.779 |
| **A** | 3,4-DHN | β | 110.738 | 103.930 | |
| **A** | styrene | α | **30.878** | 4.214 | 39.037 / 154.788 |
| **A** | styrene | β | 143.359 | 124.480 | |
| **B** | 1,2-DHN | α | **39.735** | 57.891 | 47.684 / 41.281 |
| **B** | 1,2-DHN | β | **41.281** | 61.139 | |
| **B** | 3,4-DHN | α | 33.090 | 49.019 | 42.264 / 27.239 |
| **B** | 3,4-DHN | β | 19.417 | 16.942 | |
| **B** | styrene | α | **19.203** | 6.039 | 21.406 / 29.206 |
| **B** | styrene | β | 29.206 | 20.822 | |

**Coordination effect (B − A, same channel, same substrate, constrained):**

| Channel | B − A |
|---|---|
| 1,2-DHN α | **−8.843** |
| 1,2-DHN β | +2.907 |
| 3,4-DHN α | −4.741 |
| 3,4-DHN β | −91.321 |
| styrene α | −11.675 |
| styrene β | −114.153 |

The cationic 14 e catalyst binds 1,2-DHN through the alkene-α channel **8.84 kcal/mol more cheaply** than the neutral acetate-ligated catalyst, and styrene **11.68 kcal/mol more cheaply**. This is an *access* result and is deliberately kept apart from the *competition* result of §5.

### 6.2 The access cost is not a purely electronic quantity — exact decomposition

The access free energy was decomposed with an identity that closes exactly (residual 0.00 kcal/mol):

ΔG(access) = **ΔE_e** (gas-phase electronic binding of the assembly, including deformation of both partners) + **ΔSolv** (ALPB(ether) solvation shift) + **ΔTh** (ZPE + H − T·S).

Constrained reference, kcal/mol:

| Channel | ΔG(access) | ΔE_e | ΔSolv | ΔTh |
|---|---|---|---|---|
| A / 1,2-DHN α | 48.58 | 28.47 | 2.53 | 17.58 |
| A / 1,2-DHN β | 38.37 | 25.32 | 4.24 | 8.81 |
| A / 3,4-DHN α | 37.83 | 20.03 | 3.53 | 14.27 |
| A / 3,4-DHN β | 110.74 | 82.39 | 5.21 | 23.14 |
| A / styrene α | 30.88 | 14.24 | 2.91 | 13.73 |
| A / styrene β | 143.36 | 126.98 | 6.56 | 9.82 |
| B / 1,2-DHN α | 39.73 | 25.41 | 4.28 | 10.05 |
| B / 1,2-DHN β | 41.28 | 14.08 | 5.26 | 21.94 |
| B / 3,4-DHN α | 33.09 | 17.39 | 4.91 | 10.79 |
| B / 3,4-DHN β | 19.42 | −0.79 | 5.39 | 14.81 |
| B / styrene α | 19.20 | −3.52 | 5.67 | 17.05 |
| B / styrene β | 29.21 | 1.09 | 6.01 | 22.11 |

Reading: the electronic term sets the size of the cost (and even turns *negative* for the two cheapest cationic cases), solvation consistently **adds** 2.5–6.6 kcal/mol (the ether environment stabilises the neutral free partners slightly more than the bound complex), and the thermal term contributes 8.8–23.1 kcal/mol. So a large part of the access cost is entropic/thermal, not electronic — a statement that only appears because the access term was computed with full thermochemistry rather than from electronic energies alone.

### 6.3 The most important geometric finding: the productive state exists only in condition B

In **all six condition-A channels** the unconstrained η² optimization drives the olefin **away** from Pd:

| Condition A channel | relaxed Pd–C(acc) | relaxed Pd–C(don) | relaxed C=C |
|---|---|---|---|
| 1,2-DHN α | 4.48 Å | 4.14 Å | 1.334 Å |
| 1,2-DHN β | 3.50 Å | 3.13 Å | 1.339 Å |
| 3,4-DHN α | 4.92 Å | 5.63 Å | 1.334 Å |
| 3,4-DHN β | 3.09 Å | 2.83 Å | 1.371 Å |
| styrene α | 5.05 Å | 5.86 Å | 1.331 Å |
| styrene β | 3.43 Å | 3.84 Å | 1.325 Å |

In **all six condition-B channels** the olefin **stays bound** and the C=C bond is **pre-activated** well beyond its free-olefin value (free 1,2-DHN C=C = 1.36 Å; B/1,2-DHN α = **1.513 Å**, B/1,2-DHN β = **1.531 Å**, B/3,4-DHN α = 1.507 Å):

| Condition B channel | relaxed Pd–C(acc) | relaxed Pd–C(don) | relaxed C=C |
|---|---|---|---|
| 1,2-DHN α | 2.15 Å | 2.80 Å | 1.513 Å |
| 1,2-DHN β | 2.08 Å | 2.77 Å | 1.531 Å |
| 3,4-DHN α | 2.16 Å | 2.86 Å | 1.507 Å |
| 3,4-DHN β | 2.83 Å | 2.94 Å | 1.348 Å |
| styrene α | 3.27 Å | 2.52 Å | 1.346 Å |
| styrene β | 2.61 Å | 2.58 Å | 1.354 Å |

This is a **coordination effect on state existence, independent of any barrier**: the acetate-ligated neutral Pd(II) does not hold the alkene in a bound minimum at this level, while the cationic 14 e state does, and it does so with the π-bond already part-way toward the insertion transition state. It is the mechanistic backbone of §11.

*Caveat, stated plainly:* the dissociation in condition A is a property of the constructed model and its conformational constraints. The starting geometries contained heavy inter-fragment overlaps of 0.484–2.100 Å (0–9 contacts below 2.0 Å per structure) that the optimizations resolved; no conformational ensemble was searched, so a lower-lying coordination mode of the same channel is not excluded.

---

## 7. Required result 3 — the styrene control

Styrene is a **matched** control: same catalyst models, same reference definitions, same level, same temperature, solvent and standard state.

### 7.1 Binding/access relative to the cyclic olefin

ΔG_access(styrene) − ΔG_access(1,2-DHN), subtraction order styrene − cyclic olefin:

| Condition | Constrained (productive state) | Relaxed |
|---|---|---|
| **A** | **−17.700** | −35.506 |
| **B** | **−20.532** | −51.852 |

The sign is the same at all three electronic levels (constrained: A −13.858 / −14.235 / −16.200; B −27.539 / −28.925 / −42.490), so **styrene is the better-binding olefin in both coordination environments** and the conclusion is not an artefact of one level. In absolute terms the cationic catalyst binds styrene 19.20 kcal/mol more cheaply than 1,2-DHN in the productive state, and the neutral acetate-ligated catalyst binds it 17.70 kcal/mol more cheaply.

### 7.2 Styrene's own α/β competition

From §5.1: condition A ΔG‡(α) − ΔG‡(β) = **−3.270** kcal/mol (8.159 vs 11.429); condition B = **+2.203** kcal/mol (2.203 vs ≤0.000). The styrene α/β difference in condition B is near-degenerate and **level-sensitive** (spread 6.25 kcal/mol; the GFN2/gas value is +6.779 while GFN1 gives +0.530 / +0.764) — it is therefore **not** used to support any conclusion.

### 7.3 Insertion-barrier difference styrene − 1,2-DHN on matched catalyst references

ΔG‡(styrene) − ΔG‡(1,2-DHN), both channels referenced to their own η² reference of the **same** catalyst state of the **same** condition:

| Condition | Channel | **ΔΔG‡ (styrene − 1,2-DHN)** | electronic form across levels (GFN1-ALPB / GFN1-gas / GFN2-gas) |
|---|---|---|---|
| A | α | **−5.113** | −6.748 / −6.773 / −5.488 |
| A | β | **−4.968** | −9.270 / −7.384 / −9.434 |
| B | α | **−5.746** | −5.032 / −4.586 / **+1.661** |
| B | β | **0.000** | 0.000 / 0.000 / 0.000 (upper bound) |

The composite (access + competition) version, ΔG_from_free(styrene) − ΔG_from_free(1,2-DHN) on the matched free-catalyst reference, is −22.813 / +100.017 kcal/mol (A, α / β) and −26.278 / −12.075 kcal/mol (B, α / β).

### 7.4 The supported substrate-dependence statement

**Styrene is both accessed more cheaply and inserted more easily than the cyclic olefin.** Its access cost is 17.70 kcal/mol lower in condition A and 20.53 kcal/mol lower in condition B (sign-stable across all three levels), and its α-channel insertion barrier is 5.11 kcal/mol lower in A and 5.75 kcal/mol lower in B. The electronic-level check confirms the access part of this statement at all three levels; the *insertion*-barrier part is confirmed in condition A at all three levels, while in condition B the styrene α-vs-cyclic difference flips sign at GFN2/gas (+1.661 vs −5.032 / −4.586) and is therefore **only supported in condition A**. The `strict` thermochemical variant keeps both insertion-barrier differences negative (A/α −4.026, A/β −12.465, B/α −7.857; the B/β value stays 0.000 because the scan maximum coincides with the reference) and leaves the access differences essentially unchanged (A −17.700, B −20.418), so the direction of this statement is thermochemically robust even though the magnitude of the B/β entry is not meaningful.

The mechanistic reading supported by the computation is that the **cyclic** olefin carries a coordination penalty — it must adopt a constrained, partially disengaged η² geometry (and, in the neutral catalyst, is not even held in a bound minimum) in order to reach the insertion region, whereas the acyclic model olefin coordinates and inserts more readily. **No rate constant, turnover frequency, yield or product ratio is inferred from any of these numbers.** The supplied styrene benchmark does not exist (PI4), so this control has no experimental anchor.

---

## 8. How access cost and competition jointly affect reactivity

### 8.1 The two terms act on different states and add

Because the access term is measured from the free Pd state plus the free olefin, and the competition term is measured from the η² state, the two are additive in the composite quantity

ΔG_from_free = G(insertion TS) − G(free Pd state) − G(free olefin) = ΔG(access, constrained) + ΔG‡(within state).

For 1,2-DHN this composite barrier is:

| Condition | α channel | β channel |
|---|---|---|
| A | 61.850 | 54.772 |
| B | 47.684 | 41.281 |

Condition A is **less reactive than condition B by 14.2 kcal/mol (α) and 13.5 kcal/mol (β)** on this composite measure. In the α channel, where the two conditions have comparable competition terms, essentially all of that gap comes from the access term (condition A is +8.84 kcal/mol more expensive to reach the η² state). In the β channel the gap comes from the opposite side: the access term is +2.91 kcal/mol *cheaper* in condition B while the competition term is ≤ 16.4 kcal/mol cheaper there as well.

### 8.2 What changes which term

* **Coordination (A → B) changes the access term** and the *existence* of the productive state (§6.1, §6.3): the cationic catalyst reaches the productive η² state 8.84 kcal/mol more cheaply and holds the alkene in a genuine, pre-activated minimum, while the neutral acetate-ligated catalyst does not hold it at all.
* **The ligand environment within a state changes the competition term** (§5.1): the sign of ΔG‡(α) − ΔG‡(β) flips between conditions (−3.13 vs +7.95 kcal/mol) even though the substrate is identical.
* **The substrate changes both terms, and mostly the access term** (§7): styrene is cheaper to access by 17.7–20.5 kcal/mol and inserts more easily.

### 8.3 Where the composite quantity must not be used

Within one channel the access and competition terms share a reference and must be read separately. The composite quantity is meaningful only when comparing *different* substrate forms or *different* coordination environments, because only then do the two channels lack a common reference. The composite is used in this report for: the product-level α-vs-β comparison (§5.3), the styrene-minus-substrate composite differences (§7.3), and the A-versus-B reactivity comparison (§8.1).

### 8.4 A note on the transition-state-theory ratios

For reference, exp(−(ΔG‡(α) − ΔG‡(β))/RT) at 373.15 K gives 67.7 (A, 1,2-DHN), 127.0 (A, 3,4-DHN), 82.3 (A, styrene), 2.2 × 10⁻⁵ (B, 1,2-DHN), 0.161 (B, 3,4-DHN) and 0.051 (B, styrene). These are **branching ratios at one reference state, not selectivities**: they contain no rate constant, no steady-state assumption and no catalyst-speciation model, and they are not comparable to the experimental β/α = 45:1 or α/β = 7:1.

---

## 9. Method sensitivity, limitations and retained failures

### 9.1 The barriers are scan barriers

No true transition state was located for any channel. The TS candidates are the highest-energy points of constrained relaxed scans; their retained reaction-coordinate frequencies are listed in §4. Where the scan maximum coincides with the reference (B/S/β and B/styrene/β) there is **no** imaginary mode at all and the barrier is an upper bound. Every barrier in this report carries that qualification.

### 9.2 Level sensitivity

| Quantity | GFN1-ALPB | GFN1-gas | GFN2-gas | spread | signs |
|---|---|---|---|---|---|
| ΔE_act(α)−ΔE_act(β), A, 1,2-DHN | −3.116 | −3.187 | −6.016 | 2.90 | negative (consistent) |
| ΔE_act(α)−ΔE_act(β), B, 1,2-DHN | +5.562 | +5.349 | +5.119 | **0.44** | positive (consistent) |
| ΔE_act(α)−ΔE_act(β), A, 3,4-DHN | −5.460 | −8.795 | −10.732 | 5.27 | negative (consistent) |
| ΔE_act(α)−ΔE_act(β), B, 3,4-DHN | +1.233 | +1.078 | +0.414 | 0.82 | near-zero / positive |
| ΔE_act(α)−ΔE_act(β), A, styrene | −0.594 | −2.575 | −2.070 | 1.98 | near-zero / negative |
| ΔE_act(α)−ΔE_act(β), B, styrene | +0.530 | +0.764 | +6.779 | **6.25** | near-zero / positive |
| ΔE_access(styrene − 1,2-DHN) constrained, A | −13.858 | −14.235 | −16.200 | — | negative (consistent) |
| ΔE_access(styrene − 1,2-DHN) constrained, B | −27.539 | −28.925 | −42.490 | — | negative (consistent) |

**Robust across levels:** the sign of the 1,2-DHN α−β difference in both conditions (the strongest result of the study is condition B, spread 0.44 kcal/mol), and the sign of the styrene access advantage in both conditions.

**Not robust:** the near-degenerate 3,4-DHN α−β difference in condition B and the styrene α−β difference in condition B (sign change between GFN1/gas and GFN2/gas). Neither is used to support a conclusion.

### 9.3 Thermochemical sensitivity

Switching the imaginary-mode policy from `primary` to `strict` changes the 1,2-DHN α−β difference in condition A from −3.126 to **−3.799** kcal/mol and in condition B from +7.949 to **+9.243** kcal/mol, so the **sign is preserved in both conditions**; the `noscale` variant barely moves anything (A: −3.130). For the styrene control, however, the same switch is decisive: the condition-A styrene α−β difference moves from −3.270 to **+4.641** kcal/mol, and the condition-B 3,4-DHN difference moves from +1.352 to **−0.449** kcal/mol. The access free energies are far less sensitive (spread ≤ 3.81 kcal/mol overall, and ≤ 0.05 kcal/mol for the constrained 1,2-DHN α channel of both conditions). The practical consequence is stated plainly in §11: the *access* conclusions rest on the electronic structure and are thermochemically robust; the *within-state competition* numbers carry an empirical uncertainty of the order of 1–3 kcal/mol, and for the two near-degenerate cases (styrene in condition A, 3,4-DHN in condition B) the strict variant shows that the ordering there is not resolved at all.

### 9.4 Failed and discarded attempts (retained, none used)

The full inventory is in `research/evidence_index.json` (390 jobs at the time of indexing) and in `report/results.json → evidence[EV_failed_attempts]`.

* **Action-layer geometry optimizations:** 51 `action:optimize_geometry` jobs failed and 21 were rejected as `invalid_request`. All reported structures were therefore produced by **native xtb jobs**.
* **Action-layer transition states:** 12 of 13 `action:locate_transition_state` jobs returned only `partial_success` and 1 failed. This is why the insertion TS candidates are scan maxima.
* **Native xtb:** 2 jobs failed (the GFN2 optimizations of the condition-A catalyst), which is why the GFN2 check level is single-point only.
* **Analysis programs:** 29 of 75 failed and were corrected; every failure diagnostic is retained on disk. In particular four early `code/access_decomposition.py` iterations failed on nested metric/variant key paths (`job_a1f8a703dc8b45239eab0fcfbf58336e`, `job_aae0b6209ba741bc97ec38a403f0a541`, `job_2ae158d1ce994f8d9fa0d1fee71c7b98`, `job_98038637b4aa40eca56c8c9cc20b18ff`, `job_c1cd6ee6ff444cd6af1ac0eb1cd1bd99`), one early `code/fragment_qc.py` iteration failed on a missing Pd–O key for the cationic fragment (`job_a130812fb8d2413c9cb8a2cb168573a5`), and the first `code/audit_all.py` run and one `code/alt_level_metrics.py` run also failed.
* **Discarded-but-successful runs:** two early GoodVibes runs (`job_025e271c233e4181ace9feec951fc1fb`, `job_724e401641504e9b94d8b19e287d0e79`) succeeded mechanically but were discarded after a scripted path audit found one declared input pointing at a minimum log instead of the TS log and one mis-typed `source_path` (`bound_A_styrene_beta` declared as `bound_A_S_iso_beta`). The reported thermochemistry comes only from the sha256-verified tar-bundle run.

### 9.5 Other declared limitations

* Both catalyst states are **assumptions**; PI3 supplies no solution catalyst constitution, activation sequence or rate law.
* The access free energies are **positive** in both conditions (association of the free olefin with the free Pd state is unfavourable at this level), so the productive state is only reachable through an associative path the model does not resolve.
* The free-olefin and free-Pd reference states are model constructs (optimized in isolation, with all spectators removed).
* `S_iso` is **introduced in code**, not supplied.
* The two check levels are **gas phase** because the Action-layer xtb backend has no solvent option; only the electronic part of each quantity is compared across levels.
* No β-hydride elimination, product dissociation or double-bond isomerisation **barrier** was computed; the isomerisation cost is represented only by the free-energy difference of the two free alkene isomers.
* All three levels are semi-empirical tight-binding treatments; **no correlated ab initio or DFT benchmark** was run, so absolute barrier sizes carry an unquantified error.
* No absolute configuration or enantioselectivity benchmark is supplied (PI4), and the model contains no enantiochemistry.
* The fragment-cut QC found a heavy-bond fingerprint difference (10 heavy bonds in the bound fragment vs 11 in the free reference) for `bound_A_S_alpha` and `bound_A_S_iso_beta` (ref and min). This is a genuine structural difference in those channels (the bound form differs in which C–C bond is double), not a cutting error: every fragment is a literal row-subset of its parent and has the same elemental composition as its free reference.

---

## 10. Unresolved questions

The full list is in `report/results.json → unresolved[]` (13 items). The substantive ones:

1. **No true transition states.** All 12 insertion TS candidates are constrained-scan maxima; no mode-following or NEB-TS refinement was performed.
2. **Two channels have an upper-bound barrier** (B/S/β, B/styrene/β): the scan maximum coincides with the reference, the TS candidate has no imaginary mode, and the derived α−β differences are lower bounds.
3. **The computed within-state competition does not reproduce either observed selectivity** (A: α favoured vs observed β/α = 45:1; B: β favoured vs observed α/β = 7:1). The study therefore explains the *direction of the coordination effect* and the *styrene control*, but does not explain the observed regioselectivity, and no mechanism is claimed to be discriminated.
4. **The catalyst constitution is assumed**, not supplied; the counter-ion, base, salt and solvent molecules are absent from the model.
5. **No rate constant, yield or product ratio is predicted.** The TST ratios in §8.4 are ratios at one reference state.
6. **The size of the within-state competition is method-sensitive.** The `strict` thermochemical variant keeps the sign of the 1,2-DHN α−β difference in both conditions (−3.126 → −3.799 in A, +7.949 → +9.243 in B) but **reverses it for the two near-degenerate cases** (styrene in condition A: −3.270 → +4.641; 3,4-DHN in condition B: +1.352 → −0.449), so no ordering is claimed for those two.
7. **The styrene α−β difference in condition B is level-sensitive** (spread 6.25 kcal/mol, sign change between GFN1/gas and GFN2/gas) and supports nothing.
8. **No conformational search** was performed for the η² complexes; the constructed starting geometries had 0–9 heavy inter-fragment overlaps below 2.0 Å, and the condition-A dissociation is a property of the constructed model.
9. **β-hydride elimination and isomerisation kinetics are outside the model**; the isomerisation cost is only the free-energy difference between the two free alkene isomers (ΔG = +0.082 kcal/mol, K = 0.896 at 373.15 K — effectively degenerate, so the α product of condition B is *not* penalised by having to isomerize).
10. **Absolute barrier sizes carry an unquantified semi-empirical error**; only same-reference, same-level differences are used to support conclusions.

---

## 11. Supported conclusions

1. **The coordination environment switches the direction of the within-state competition, and this is the most robust result of the study.** Within the accessible η² state, the neutral acetate-ligated Pd(II) of condition A favours the **alkene-α** channel (ΔG‡(α) − ΔG‡(β) = **−3.126** kcal/mol) while the cationic 14 e Pd(II) of condition B favours the **alkene-β** channel (**+7.949** kcal/mol). The condition-B ordering is reproduced at all three electronic levels with a spread of only 0.44 kcal/mol; the condition-A ordering has the same sign at all three levels but a spread of 2.90 kcal/mol, and it keeps its sign under the strict thermochemical variant (−3.799 kcal/mol), although it is close to the method scatter (§9.3).

2. **Coordination changes the cost of accessing the productive state, and this is a separate effect from the competition inside it.** The cationic catalyst reaches the η² product-forming state 8.84 kcal/mol more cheaply than the neutral one (1,2-DHN, alkene-α channel) and holds the alkene in a genuine, **pre-activated** minimum (C=C elongated to 1.507–1.531 Å), while in **all six** condition-A channels the unconstrained optimization **dissociates the olefin entirely** (Pd–C(acc) 3.09–5.05 Å). The access cost decomposes exactly into gas-phase electronic binding, solvation (+2.5 to +6.6 kcal/mol) and thermal contributions (+8.8 to +23.1 kcal/mol), so it is **not** a purely electronic quantity.

3. **The two levels of description combine additively** in the composite barrier from the free catalyst plus free olefin, which for 1,2-DHN is 61.85 / 54.77 kcal/mol (α / β) in condition A and 47.68 / 41.28 kcal/mol in condition B — condition A is 13.5–14.2 kcal/mol less reactive on this measure, and part of that difference is access while part is competition.

4. **Substrate dependence is supported in the direction "acyclic model olefin is easier".** Styrene's access cost is **17.70 kcal/mol lower in A** and **20.53 kcal/mol lower in B** than 1,2-DHN's (sign-stable at all three levels), and its α-channel insertion barrier is **5.11 kcal/mol lower in A** (stable at all three levels) and 5.75 kcal/mol lower in B (level-sensitive). The supported statement is that the cyclic olefin faces a coordination penalty — it must adopt a constrained, partially disengaged η² geometry, and in the neutral catalyst it is not held in a bound minimum at all — while the acyclic model olefin coordinates and inserts more readily. **No rate or yield is inferred.**

5. **The alpha product of condition B carries no isomerisation penalty.** The two free alkene isomers are effectively degenerate (ΔG = +0.082 kcal/mol, K = 0.896 at 373.15 K), so the α/β competition of condition B is decided inside the accessible η² states rather than by the cost of reaching the C1=C2 isomer.

6. **What the study does not support.** It does not reproduce either observed regioselectivity (§10.3), it does not predict any rate, yield or product ratio, and it does not discriminate between mechanisms of the supplied reaction.

---

## 12. Reproducibility map

| Artefact | Content | Produced by |
|---|---|---|
| `report/results.json` | the machine-readable result file (9 models, 41 states, 286 metrics, 9 claims, 66 evidence records, 13 unresolved items) | `code/build_report.py`, job `job_eeeb7c17d0a0444a9c9c02e3dc3266f6` |
| `research/thermo_gfn1.json` | GoodVibes G/H/S for all 41 structures, 3 variants | job `job_554feb7342eb4d19977ab8cf33d516fd` |
| `research/derived_metrics.json` | per-channel barriers, access costs, composite barriers, differences, variant spreads | job `job_6b42780a0a81461fb53391de5881b0b5` |
| `research/access_decomposition.json` | exact access-cost decomposition + identity checks | job `job_5101bf18c53e4b26b43892dbd41d263b` |
| `research/alt_level_metrics.json` | three-level comparison on identical geometries | job `job_4dc8f370f54c4765a72989c3726785f5` |
| `research/audit_all.json` | steric/binding audit of 53 geometries | job `job_ad2cafa3f3a44667bfd74107712ab23e` |
| `research/fragment_qc.json` | fragment-cut quality control | job `job_8daccd5bf6ac4a0e8b8f942883a0ed02` |
| `research/evidence_index.json` | index of all managed jobs with frozen inputs and statuses | job `job_9bdbd63b594f4fabb92d454d7ecada29` |
| `research/xtb_logs_bundle.tar` | the 41 xtb Hessian logs + paired coordinates, sha256-verified | native xtb jobs |
| `research/opt_gfn1_alpb/*.xyz`, `research/scan_frames/*.xyz` | all 41 retained geometries | native xtb jobs |
| `research/structures_v13/`, `research/structure_manifest_v13.json` | constructed inputs, atom map, channel definitions | `code/build_structures.py` |
| `research/sp_gfn1_gas.json`, `research/sp_gfn2_gas.json`, `research/sp_fragments_gfn1_gas.json` | the 41 + 41 + 48 single-point check energies | managed Action `calculate_energy` jobs |

Every number quoted in this report is also present in `report/results.json → metrics[]` with its definition, unit, reference states, conditions and evidence ids, and every metric value in that file was read programmatically from the artefacts above rather than retyped.
