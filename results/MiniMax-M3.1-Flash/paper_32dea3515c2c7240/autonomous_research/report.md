# case_06 — Pd/L-pyroglutamic-acid olefination of racemic S: productive pathways of the two N configurations, and configurational interconversion of isolated S and P

**Submission identifier:** `case_06`
**Machine-readable results:** `report/results.json` (81 metrics, 19 states, 61 evidence records, 7 claims, 12 unresolved items)
**Flat metric table:** `outputs/report_results_table.csv`

---

## 1. Direct answer (with units)

**The two nitrogen configurations of racemic S are not kinetically distinguishable at the
productivity-determining step, and both S and P are configurationally labile under the
conditions at which they were compared. The computed results therefore fail on both
sides to explain the supplied observations: they are too weak to explain the 95% product
ee, and too strong to explain the near-retention of that ee on heating.**

| Question | Computed answer | Value |
|---|---|---|
| Productive step that distinguishes the two N configurations | pyridine-N-directed **concerted metalation–deprotonation (CMD) C–H activation at C28** through the acetate base | — |
| CMD activation requirement, configuration A (electronic energy) | 36.7736 kcal/mol | `cmd_activation_requirement_A_electronic` |
| CMD activation requirement, configuration B (electronic energy) | 36.7976 kcal/mol | `cmd_activation_requirement_B_electronic` |
| **Difference, A − B (electronic energy)** | **−0.0240 kcal/mol** | `cmd_activation_requirement_difference_A_minus_B_electronic` |
| CMD activation requirement, A / B (secondary Gibbs estimate at 363.15 K) | 32.1324 / 32.2029 kcal/mol | `cmd_activation_requirement_A_gibbs_estimate_363_15`, `..._B_...` |
| **Difference, A − B (Gibbs estimate at 363.15 K)** | **−0.0705 kcal/mol** | `cmd_activation_requirement_difference_A_minus_B_gibbs_estimate_363_15` |
| Implied rate ratio of the two configurations at 363.15 K | 1.034 (electronic) to 1.103 (Gibbs estimate) | `predicted_selectivity_ratio_from_electronic_requirement_363_15`, `..._gibbs_estimate_...` |
| ee a simple two-way competition could deliver at 363.15 K | ≈ 0.049 (4.9%) | `implied_product_ee_from_commanded_competition_363_15` |
| **Isolated S in MeCN, 353.15 K — inversion barrier?** | **No barrier.** Relaxed-scan span 0.1023 kcal/mol, no interior maximum; barrier/kT = 0.146 | `isolated_S_inversion_scan_span_orca_353_15`, `isolated_S_inversion_barrier_over_kT_353_15` |
| Isolated S, G(S_B) − G(S_A) | +0.00033 kcal/mol (degenerate) | `isolated_S_gibbs_B_minus_A_353_15` |
| Isolated S, G(planar-N) − G(S_A) | −0.8190 kcal/mol (planar state **below** the minima) | `isolated_S_gibbs_planarN_minus_A_353_15` |
| **Isolated P in n-octane, 398.15 K — inversion barrier?** | **No barrier.** Wide relaxed-scan span 0.4756 kcal/mol, no interior maximum; barrier/kT = 0.601 | `isolated_P_inversion_scan_span_orca_398_15_wide`, `isolated_P_inversion_barrier_over_kT_398_15` |
| Isolated P, G(P_B) − G(P_A) | +0.0292 kcal/mol | `isolated_P_gibbs_B_minus_A_398_15` |
| Isolated P, G(planar-N) − G(P_A) | −0.0472 kcal/mol (planar state **below** the minima) | `isolated_P_gibbs_planarN_minus_A_398_15` |

The three conditions are kept strictly separate, as the task requires:
**(i)** isolated neutral S in acetonitrile at **353.15 K**; **(ii)** isolated neutral P in
n-octane at **398.15 K**; **(iii)** the catalytic reaction in acetonitrile at **363.15 K**
for 36 h. The S/P comparison is therefore *not* a same-condition rate ordering.

---

## 2. Structures, configuration labels, and the productive route

### 2.1 Configuration convention (used identically everywhere)

The azepine nitrogen of S (N-(pyridin-2-yl) tribenzoazepine, C24H15F3N2) is three-coordinate —
two aryl carbons plus the pyridin-2-yl carbon — and is the only stereocentre in the molecule.
Its two mirror-image configurations are labelled by the sign of the scalar triple product

```
tp = det[ v(N→C2pyr), v(N→C8), v(N→X3) ]      (three unit N→substituent vectors)
A : tp < 0        B : tp > 0        planar N : |tp| < 5e-3
```

with X3 = C29 (XYZ row 28) for S and all S-derived complexes, and X3 = C38 (XYZ row 37) for P.
The equivalent improper dihedral C2pyr–N–C8–X3 runs **+176.86° (A) → 180.00° (planar) →
−176.86° (B)**. The full audit of every retained structure is in
`outputs/execution_jobs/job_a9b1dc24b11042e7bdeeb4d616730aee/outputs/configuration_audit_table.csv`
(`ev_configuration_audit`).

> **Filename inversion — must be read before reusing the files.** The matched-pair file
> names are *inverted* with respect to these convention labels: `cat_A_matched.xyz` carries
> label **B** (tp = +0.2972, dihedral −157.027°) and `cat_B_matched.xyz` carries label **A**
> (tp = −0.2972, dihedral +157.027°). This happens because the reference nitrogen had
> already relaxed to label B during the GFN2 optimisation, and because xTB's dihedral sign
> convention is the opposite of the triple-product convention. **Every statement in this
> report refers to the convention labels, never to the file names.**

### 2.2 The productive route (items 1 and 2)

```
                    pyridine-N-directed CMD C–H activation at C28
   Pd(II) resting  ─────────────────────────────────────────────▶  σ-arylpalladium
   complex (S via                (acetate = internal base)          (Pd–C28 bond,
   the pyridine N,                                                   AcOH formed)
   acetate, L-pyroglu-                                                    │
   tamate)                    ┌────────────────────────────────────────┘
        │                     │  migratory insertion of tert-butyl acrylate
        │                     ▼                     (NOT computed)
        │              Pd–alkyl intermediate
        │                     │  β-hydride elimination           (NOT computed)
        ▼                     ▼
   P, configuration retained:  P_A from A, P_B from B   (E-CH=CH-C(=O)OtBu)
```

* **Resting complex** — square-planar Pd(II) with κ¹-O L-pyroglutamate + acetate; the
  pyridine nitrogen of S bound to Pd. 67 atoms: substrate rows 0–43, Pd row 44,
  L-pyroglutamate rows 45–59, acetate rows 60–66. The vacant site trans to the acetate is
  where C28 binds during cyclopalladation.
* **σ-arylpalladium** — the C28–H proton is placed on the linear O(acetate)–C28 axis at
  O–H = 1.02 Å (the CMD product geometry), giving the Pd–C28 σ bond and acetic acid from
  the acetate base.
* **The C–H activation step is verified to be a genuine chemical step** (reaction-mode
  evidence, `ev_cmd_ts_mode_assignment`): the numerical Hessian on each matched scan
  maximum carries **two** significant imaginary frequencies — **−597.81 and −10.80 cm⁻¹**
  (A) and **−597.65 and −10.94 cm⁻¹** (B), out of 201 modes — and the dominant-mode
  displaced geometry shows

  | internal coordinate | A (Δ/Å) | B (Δ/Å) | reading |
  |---|---|---|---|
  | C28–H28 | −0.16264 | −0.16252 | C–H bond breaking |
  | H28–O(acetate) | +0.04516 | +0.04561 | proton transfer to the acetate base |
  | Pd–C28 | +0.02026 | +0.02082 | metal–carbon bond forming |
  | Pd–O(acetate) | −0.0000800 | −0.0000931 | acetate stays bound to Pd (≤9.3×10⁻⁵ Å) |

* The four matched minima (two resting complexes, two σ states) each have **0** imaginary
  frequencies (195 degrees of freedom; 201 modes printed in `vibspectrum`, none below
  −0.5 cm⁻¹), and all four `xtb --ohess` optimisations converged
  (`ev_xtb_ohess_cat_A_matched`, `..._cat_B_...`, `..._sigma_A_...`, `..._sigma_B_...`).

**Complete catalyst turnover is out of scope** (task statement) and was not computed: the
migratory insertion and β-hydride elimination steps were not calculated at any level, and
the E-selectivity of the product is not modelled. The connectivity P_A/P_B ← σ-state is
asserted from the supplied product structure, not from a computed insertion path.

### 2.3 Key-state Gibbs energies and activation requirements (item 1)

GFN2-xTB/ALPB-MeCN, `xtb --ohess` + `xtb thermo`, 1 mol/L standard state, charge 0,
multiplicity 1:

| state | G(353.15 K) / Eh | G(363.15 K) / Eh | G(398.15 K) / Eh |
|---|---|---|---|
| cat_A_matched | −126.163409 | −126.167315 | −126.181574 |
| cat_B_matched | −126.163655 | −126.167563 | −126.181833 |
| σ_A_matched | −126.145077 | −126.148968 | −126.163173 |
| σ_B_matched | −126.140027 | −126.143882 | −126.157958 |

Differences (value(X) − value(Y)):

| quantity | 353.15 K | 363.15 K | 398.15 K |
|---|---|---|---|
| G(cat_B) − G(cat_A) | −0.15451 | −0.15577 | −0.16267 kcal/mol |
| G(σ_B) − G(σ_A) | +3.16914 | +3.19173 | +3.27268 kcal/mol |
| G(σ_A) − G(cat_A) | +11.50335 | +11.51276 | +11.54665 kcal/mol |
| G(σ_B) − G(cat_B) | +14.82700 | +14.86025 | +14.98199 kcal/mol |

The **activation requirement** is reported primarily as a **total electronic energy**
difference between the constrained maximum and the *first* (resting) point of the *same*
relaxed d(Pd–C28) scan, because the scan maximum carries two imaginary modes and its
vibrational partition function is therefore not a proper thermodynamic quantity:

```
ΔE‡(A) = E_elec(point 6) − E_elec(point 1)
        = (−126.496231561619 − (−126.554834041452)) Eh × 627.5094740631 kcal/mol/Eh
        = 36.773611 kcal/mol
ΔE‡(B) = (−126.496244463908 − (−126.554885145331)) Eh × 627.5094740631
        = 36.797583 kcal/mol
ΔE‡(A − B) = 36.773611 − 36.797583 = −0.023972 kcal/mol
```

A **secondary thermodynamic estimate** is formed as G(T) = E_elec + G_contribution(T), with
G_contribution(T) the “G(T)/Eh” column of `xtb thermo` for the same geometry:

```
ΔG‡(A, 363.15 K) = (E_elec(A peak) + G_contrib(A peak, 363.15 K))
                  − (E_elec(cat_A) + G_contrib(cat_A, 363.15 K)) = 32.132423 kcal/mol
ΔG‡(B, 363.15 K) = 32.202908 kcal/mol
ΔG‡(A − B, 363.15 K) = −0.070485 kcal/mol
```

This estimate is reported as a secondary quantity only, never as the primary barrier.

### 2.4 The distinguishing step, and the artefact that nearly hid it (item 2)

The **first** attempt compared two *independently built* complexes and appeared to give a
large discrimination: 36.7736 kcal/mol (A) vs 25.7493 kcal/mol (B), a difference of
**+11.0243 kcal/mol**. That comparison is **invalid**, and the reason is measured directly
(`ev_coordination_diagnostics`): the two independently built complexes are *different
frameworks*, not different configurations of one framework.

| descriptor | independent A | independent B | matched A/B (identical) |
|---|---|---|---|
| d(Pd–N_pyr) / Å | 1.9886 | 2.0285 | 1.9886 |
| d(Pd–C28) / Å | 2.2224 | 2.1837 | 2.2224 |
| bite angle C28–Pd–N_pyr / ° | 80.645 | 93.615 | 80.645 |
| d(N_pyr–C28) / Å | 2.7307 | 3.0728 | 2.7307 |

Their scan maxima also differ in *absolute* energy by 66.92 kcal/mol
(`matched_peak_energy_A_minus_B` = 0.0081 kcal/mol for the matched pair vs 66.92 kcal/mol
for the unmatched pair), which is the signature of two different chemical species, not of
two configurations.

To isolate the nitrogen configuration, a **strictly matched pair** was built
(`code/build_matched_complexes.py`, `ev_matched_complex_builder`): one framework, one atom
numbering, one ligand arrangement, one pyridyl torsion — the *only* difference being that
the azepine nitrogen (row 0) is reflected through the plane of its three σ-bonded
neighbours (rows 1 = pyridin-2-yl C2, 7 = benzo C8, 28 = benzo C29). The matched σ pair
was built the same way from those geometries (`code/build_matched_sigma.py`).

**Result on the matched pair:** ΔE‡(A − B) = **−0.0240 kcal/mol** and
ΔG‡(A − B) = **−0.0705 kcal/mol** (identical to 5 decimal places at 353.15 K and
363.15 K, −0.0717 kcal/mol at 398.15 K). The two configurations are kinetically
indistinguishable at this step.

**Consequence for the selectivity.** With kB·T = 0.72165 kcal/mol at 363.15 K:

```
k_A/k_B = exp( −(ΔG‡_A − ΔG‡_B) / (kB·T) ) = exp(0.070485 / 0.721653) = 1.1026   (Gibbs estimate)
k_A/k_B = exp( −(ΔE‡_A − ΔE‡_B) / (kB·T) ) = exp(0.023972 / 0.721653) = 1.0338   (electronic)
ee = (k_A − k_B)/(k_A + k_B) = (1.1026 − 1)/(1.1026 + 1) = 0.0488  ≈ 4.9 %
```

for a simple irreversible two-way competition from an equimolar start with an identical
post-activation fate. This is a **first-order illustration of the discriminating power of
the modelled step**; it is not a dynamic kinetic resolution model and **no experimental ee
is fitted to it**.

### 2.5 A caveat that bounds this whole comparison

The matched CMD scans relax into **configuration B at every one of the 12 points**
(`ev_scan_configuration_labels`), and the matched catalyst-bound nitrogen-inversion scans
(150°→210°) pass **A → planar → B** monotonically with **no interior maximum** (spans
3.0344 kcal/mol for A and 3.0226 kcal/mol for B, `ev_matched_n_inversion_scan_A/B`).
At GFN2 level the catalyst-bound azepine nitrogen is therefore **not configurationally
locked**: the catalyst erases the configuration. The near-identical matched CMD profiles
follow from that, and it is *not* established that a more rigid or more realistic catalyst
model would discriminate the configurations either.

---

## 3. Isolated S in acetonitrile at 353.15 K (item 3)

### 3.1 State energies

ORCA 6.1.1, `! r2SCAN-3c TightSCF Opt Freq`, SMD acetonitrile, `%freq Temp 353.15`,
charge 0, multiplicity 1; GoodVibes 4.3.0 thermochemistry at `--conc 1.0` (1 mol/L
standard state), `--qs grimme --fs 100`.

| quantity | value (kcal/mol) | metric id |
|---|---|---|
| G(S_B) − G(S_A) | **+0.000332** | `isolated_S_gibbs_B_minus_A_353_15` |
| E(S_B) − E(S_A) | −0.000158 | `isolated_S_electronic_B_minus_A_353_15` |
| G(planar-N S) − G(S_A) | **−0.818954** | `isolated_S_gibbs_planarN_minus_A_353_15` |
| E(planar-N S) − E(S_A) | +0.014230 | `isolated_S_electronic_planarN_minus_A_353_15` |
| G(S_B) − G(S_A), Grimme mRRHO alternative | +0.002213 | `isolated_S_gibbs_B_minus_A_353_15_quasiharmonic_alternative` |
| G(planar-N S) − G(S_A), Grimme mRRHO alternative | −0.416448 | `isolated_S_gibbs_planarN_minus_A_353_15_quasiharmonic_alternative` |

Arithmetic (GoodVibes `gibbs_free_energy`, standard undamped RRHO vibrational entropy):

```
ΔG(S_B − S_A) = (−1332.196075839609 − (−1332.196076369303)) Eh × 627.5094740631
              = +0.000332 kcal/mol
ΔG(planarN − S_A) = (−1332.197381455484 − (−1332.196076369303)) Eh × 627.5094740631
                   = −0.818954 kcal/mol
```

The two configurations are **degenerate**, and the constrained planar-nitrogen state lies
**0.819 kcal/mol below** the pyramidal minima in Gibbs energy even though it is 0.0142
kcal/mol *above* S_A in electronic energy — the ordering reversal comes from the
vibrational contribution of the flattened nitrogen. The conclusion is unchanged under the
Grimme mRRHO treatment (τ = 100 cm⁻¹), which is reported alongside for exactly this reason.

### 3.2 The inversion profile (the barrier evidence)

The planar-N state is a *constrained* stationary point, not a located saddle point (see
§6, failed transition-state searches). The barrier evidence therefore comes from two
independent relaxed scans, at two different levels of theory:

**(a) ORCA r2SCAN-3c/SMD-MeCN relaxed dihedral scan, 176.86° → 195.00°, 12 points**
(`ev_orca_S_wide_scan`, profile in `ev_orca_scan_profile_summary`):

| point | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dihedral / ° | 176.86 | 178.51 | 180.16 | 181.81 | 183.45 | 185.10 | 186.75 | 188.39 | 190.04 | 191.69 | 193.34 | 195.00 |
| ΔE vs profile min / kcal/mol | 0.0000 | 0.0051 | 0.0153 | 0.0276 | 0.0409 | 0.0547 | 0.0681 | 0.0805 | 0.0911 | 0.0985 | 0.1020 | 0.1023 |
| N configuration | A | A | **planar** | B | B | B | B | B | B | B | B | B |

The profile is **monotonically increasing with no interior maximum**; its total span is
**0.1023 kcal/mol**. Because it rises all the way from A to B and carries the planar
nitrogen at point 3, it contains **no inversion barrier at all** — the effective barrier is
the terminal 0.1023 kcal/mol.

**(b) GFN2-xTB/ALPB-MeCN relaxed dihedral scan, 150° → 210°, 12 points**
(`ev_isolated_S_gfn2_scan`): span **1.8352 kcal/mol**, **no interior maximum**, labels
A×6 → B×6, dihedral 150.67° → 176.78° → −177.88° → −150.52°.

**Barrier/kT = 0.1023 / 0.70178 = 0.146.**

### 3.3 Assessment

**Isolated S is not configurationally stable in acetonitrile at 353.15 K.** Pyramidal
inversion of the azepine nitrogen is thermally free: the two configurations are degenerate,
the planar state is below them in Gibbs energy, and both independent relaxed scans pass
smoothly from A through planar to B without a maximum. Consequently, any residual ee of
*recovered* S cannot be attributed to a nitrogen-inversion barrier of S itself; if the
recovered S is racemic (as the supplied observation states), that is what this calculation
predicts.

**Scope:** this result belongs to acetonitrile at 353.15 K. It must not be silently
transferred to the catalytic condition (acetonitrile, 363.15 K, 36 h) or to the product
condition (n-octane, 398.15 K). For reference, at the catalytic temperature
ΔG(S_B − S_A) = +0.000275 kcal/mol (`isolated_S_gibbs_B_minus_A_363_15`).

---

## 4. Isolated P in n-octane at 398.15 K (item 4)

### 4.1 State energies

ORCA 6.1.1, `! r2SCAN-3c TightSCF` (+ `Opt` for the constrained state), SMD n-octane,
`%freq Temp 398.15`, charge 0, multiplicity 1; GoodVibes as above.

| quantity | value (kcal/mol) | metric id |
|---|---|---|
| G(P_B) − G(P_A) | **+0.029161** | `isolated_P_gibbs_B_minus_A_398_15` |
| E(P_B) − E(P_A) | +0.000115 | `isolated_P_electronic_B_minus_A_398_15` |
| G(planar-N P) − G(P_A) | **−0.047162** | `isolated_P_gibbs_planarN_minus_A_398_15` |
| E(planar-N P) − E(P_A) | +0.030396 | `isolated_P_electronic_planarN_minus_A_398_15` |
| G(P_B) − G(P_A), Grimme mRRHO alternative | +0.010484 | `isolated_P_gibbs_B_minus_A_398_15_quasiharmonic_alternative` |
| G(planar-N P) − G(P_A), Grimme mRRHO alternative | −0.017808 | `isolated_P_gibbs_planarN_minus_A_398_15_quasiharmonic_alternative` |

```
ΔG(P_B − P_A) = (−1755.218269378850 − (−1755.218315850251)) Eh × 627.5094740631
              = +0.029161 kcal/mol
ΔG(planarN − P_A) = (−1755.218391007129 − (−1755.218315850251)) Eh × 627.5094740631
                   = −0.047162 kcal/mol
```

### 4.2 The inversion profile, and a rejected result

**The wide scan is the one that counts.** A narrow 8-point scan (176.74° → 183.27°) had
appeared to show an interior maximum of +0.0853 kcal/mol at 182.337°. That maximum is a
**truncation artefact of an incomplete scan**: the completed wide 12-point scan
(176.74° → 195.00°) is monotonically rising with **no interior maximum** and a total span
of only **0.4756 kcal/mol**. The narrow scan is retained in the submission as an explicitly
**rejected** comparison (`isolated_P_inversion_scan_span_orca_398_15_narrow_rejected`,
`ev_orca_P_narrow_scan`).

| point | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dihedral / ° | 176.74 | 178.40 | 180.06 | 181.72 | 183.38 | 185.04 | 186.70 | 188.36 | 190.02 | 191.68 | 193.34 | 195.00 |
| ΔE vs profile min / kcal/mol | 0.0000 | 0.0067 | 0.0313 | 0.0657 | 0.1121 | 0.1646 | 0.1753 | 0.2310 | 0.2887 | 0.3507 | 0.4136 | 0.4756 |
| N configuration | A | A | **planar** | B | B | B | B | B | B | B | B | B |

Independent corroboration: GFN2-xTB/ALPB-**hexane** (a declared proxy — the xTB ALPB
parameter set has no n-octane) relaxed scan 150° → 210°, span **3.0455 kcal/mol**, **no
interior maximum**, A → B (`ev_isolated_P_gfn2_scan`).

**Barrier/kT = 0.4756 / 0.79121 = 0.601.**

### 4.3 Assessment

**Isolated P is not configurationally stable in n-octane at 398.15 K.** The two
configurations are near-degenerate, the planar-nitrogen state lies 0.047 kcal/mol *below*
P_A in Gibbs energy, and the relaxed profile carries the configuration A → planar → B with
no maximum anywhere, so the effective inversion barrier is ≈ 0.48 kcal/mol at most — half
a kT.

**Scope:** this result belongs to n-octane at 398.15 K. For reference, in the catalytic
solvent and temperature ΔG(P_B − P_A) = −0.0287 kcal/mol
(`isolated_P_gibbs_B_minus_A_363_15`): configuration B is marginally favoured in
acetonitrile at 363.15 K.

### 4.4 Comparing the S and P inversion requirements

| | S | P |
|---|---|---|
| Solvent | acetonitrile | n-octane |
| Temperature | 353.15 K | 398.15 K |
| Relaxed-scan span (electronic energy) | 0.1023 kcal/mol | 0.4756 kcal/mol |
| Independent GFN2 scan span | 1.8352 kcal/mol | 3.0455 kcal/mol (hexane proxy) |
| G(config B − config A) | +0.00033 kcal/mol | +0.02916 kcal/mol |
| G(planar-N − config A) | −0.81895 kcal/mol | −0.04716 kcal/mol |
| Barrier/kT | 0.146 | 0.601 |

**These are not a same-condition rate ordering.** They differ in *both* solvent and
temperature, and the difference between the two computed spans is dominated by the
different solvent and by the different molecular size (44 vs 63 atoms, and hence very
different low-frequency mode densities), not by a genuine barrier trend. The only
defensible qualitative statement is that **in both of their own conditions the azepine
nitrogen inversion is thermally easy**, and that the P value is the larger of the two by a
margin this work cannot attribute.

---

## 5. Integration (item 5)

The two result sets point in opposite directions from the supplied observations, and this
is the substance of the answer.

**On product enrichment.** The only productive step that distinguishes the nitrogen
configurations in the modelled cycle is the CMD C–H activation, and on a strictly matched
pair it does so by 0.024 kcal/mol (electronic) or 0.070 kcal/mol (Gibbs estimate) — a rate
ratio of 1.03–1.10 and a simple-competition ee of ≈ 5%. The supplied observation is a
**95% product ee**. The modelled step is therefore **far too weak to explain the
enrichment**; the origin of the enrichment must lie elsewhere — a configuration-dependent
association or insertion step, the chiral L-pyroglutamate environment in a way the present
neutral resting-state model does not capture, or a catalyst effect that the GFN2/ALPB
model of a single-acetate, counter-ion-free Pd(II) complex cannot represent. Note also
that the resting complex as modelled is **achiral** apart from the L-pyroglutamate, and
that at GFN2 level the catalyst-bound nitrogen is not configurationally locked at all
(§2.5), so the model is intrinsically limited as a source of selectivity.

**On configurational stability.** The computed inversion of P in n-octane at 398.15 K has
a barrier/kT of 0.601 and a planar-nitrogen state *below* the minima — i.e. P racemises
readily. The supplied observation is that isolated P retains 95% → 87% ee after 2 h at
100–130 °C. The computed inversion is therefore **far too fast to explain the observed
retention**; the reported retention must reflect the experimental matrix (e.g. the sample
not being fully racemised to begin with, or a slower pathway than pyramidal inversion), not
a large computed inversion barrier.

**The supported inference.** A two-sided negative:
1. the C–H activation step as modelled does **not** discriminate the nitrogen
   configurations, so the product enrichment must originate outside the modelled step; and
2. the isolated-product ee retention is **not** explained by nitrogen pyramidal inversion
   of P under the stated conditions.

**Explicitly not claimed:** this is **not** a complete dynamic kinetic resolution model,
**no** exact ee is predicted, and **no** experimental observation was used as an input to
any calculation. The ≈ 5% ee figure is a first-order illustration of the discriminating
power of the modelled step, not a prediction of the experimental outcome.

---

## 6. Component inventory, stoichiometry, and what could not be computed

### 6.1 Inventory at the catalytic condition (acetonitrile, 363.15 K)

| component | formula | G / Eh | charge | modes | evidence |
|---|---|---|---|---|---|
| tert-butyl acrylate | C7H12O2 | −424.195508 | 0 | 57, 0 imag. | `component_gibbs_energy_acrylate_363_15` |
| acetate | C2H3O2⁻ | −228.565645 | −1 | 15, 0 imag. | `component_gibbs_energy_acetate_363_15` |
| acetic acid | C2H4O2 | −229.029373 | 0 | 17, **1 imag. at −75.65 cm⁻¹** | `component_gibbs_energy_AcOH_363_15` |
| S_A | C24H15F3N2 | −1332.198726 | 0 | 126, 0 imag. | `ev_goodvibes_S_A_363` |
| S_B | C24H15F3N2 | −1332.198725 | 0 | 126, 0 imag. | `ev_goodvibes_S_B_363` |
| P_A | C31H25F3N2O2 | −1755.210721 | 0 | 183, 0 imag. | `ev_goodvibes_P_A_363` |
| P_B | C31H25F3N2O2 | −1755.210767 | 0 | 183, 0 imag. | `ev_goodvibes_P_B_363` |

### 6.2 The net reaction free energy was **not** computed, and why

The natural expression for the net transformation is

```
S (C24H15F3N2) + tert-butyl acrylate (C7H12O2)  →  P (C31H25F3N2O2) + acetic acid (C2H4O2)
```

**This expression is not atom-balanced.** Left: C31 H27 F3 N2 O4. Right: C33 H31 F3 N2 O4.
It is short by 2 H and 2 C — balancing it requires two H₂O on the right, which is not part
of the supplied chemistry. It also mixes a neutral organic species with the **monoanionic**
acetate (−1) without a consistent charge and proton inventory.

Consequently, the corresponding number produced by the consolidation script
(`code/consolidate_energies.py`, `balanced_reaction_free_energies_kcal_per_mol`) is
**DEFECTIVE** — it evaluates an unbalanced, charge-inconsistent expression and returns
about −142 975 kcal/mol. **That value is not used anywhere in this submission**, and it is
flagged in `unresolved` so that it is not mistaken for a result. The individual component
Gibbs energies above *are* valid and are reported; only the unbalanced combination of them
is withheld.

### 6.3 Retained failed attempts (no scientific result taken from them)

| what | jobs | outcome |
|---|---|---|
| ORCA optimisation + frequencies of the 67-atom Pd(II) resting complex (A, B) | `job_00c8d938…` (24 417 s), `job_7b4a3b79…` (24 422 s) | cancelled without “THE OPTIMIZATION HAS CONVERGED” |
| ORCA optimisation + frequencies of the σ-arylpalladium complex (A, B) | `job_7f70898d…`, `job_13660b05…` | cancelled without convergence |
| ORCA relaxed CMD scans at the catalyst level (9 attempts) | `job_c1f64edc…`, `job_79eef660…`, `job_96852e9…`, `job_95c79a6…`, `job_f89a9b0…` (cancelled); `job_5185799f…`, `job_3c9b2a83…` (scan-syntax error), `job_5dcc638e…` (SCAN syntax error), `job_b8a5d08…` (failed) | no ORCA-level CMD barrier |
| ORCA transition-state searches for the S and P nitrogen inversion (6 attempts) | `job_e66def02…`, `job_7a07d529…`, `job_da697947…`, `job_f5d3cda1…` (cancelled); `job_0f01bb60…`, `job_a7216ca8…` — *“Error (ORCA_GSTEP): could not find the Hessian file!”* | no first-order inversion saddle point for S or P |
| ORCA Opt+Freq of P in n-octane (A, B) | `job_cbc8c4f1…`, `job_c362f8c6…` | cancelled **after** convergence; the converged geometries were salvaged and only the frequency jobs re-run (`job_c20a42be…`, `job_66969aa1…`) |
| frozen-diagonal CMD diagnostic scan | `job_a6971e12…` | cancelled deliberately; no result taken |

**Consequence:** the catalyst level of this work is **GFN2-xTB/ALPB-MeCN only**; there is
no ORCA-level catalyst barrier and no optimised inversion transition state, which is why
the inversion barriers are reported from constrained planar-nitrogen stationary points plus
two independent relaxed scans (one DFT, one semi-empirical).

---

## 7. Software, methods, parameters, and the action sequence

### 7.1 Software stack

| stage | software | version | method / settings |
|---|---|---|---|
| conformer generation | RDKit (core runtime) | 2025.09.5 | ETKDGv3, MMFF94s |
| DFT isolated species, scans | **ORCA** | 6.1.1 | `! r2SCAN-3c TightSCF [Opt] [Freq]`, SMD (`%cpcm smd true SMDsolvent "…"`), `%freq Temp`, `%geom MaxIter`, `%pal nprocs 2–12`, `%maxcore 1500–3500` |
| catalyst-level DFT attempts | ORCA | 6.1.1 | same, `Opt Freq` on the 67-atom complex (all failed/cancelled) |
| catalyst level | **xTB** | 6.7.1 | GFN2 (`--gfn 2`), ALPB (`--alpb acetonitrile` / `hexane`), `--chrg 0 --uhf 0`; constrained scans via `$constrain` + `$scan` + `$opt maxcycle=250`; Hessians via `--hess` / `--ohess` |
| thermochemistry | **xTB** | 6.7.1 | `xtb thermo --temp 353.15,363.15,398.15 geom.xyz hessian` → `G(T)/Eh` column |
| thermochemistry | **GoodVibes** | 4.3.0 | `--temp K --conc 1.0 --qs grimme --fs 100 --bav global --vscal 1.0 --zpe-vscal 1.0 --json result.json` |
| analysis | core runtime | numpy 2.4.6 | `code/*.py` — label audit, coordination diagnostics, scan profiles, TS-mode assignment, consolidation |

### 7.2 Action sequence actually executed (all jobs retained under `outputs/execution_jobs/`)

1. **Conformer generation** (RDKit) → `code/S_A_conv_mecn.xyz`, `S_B_conv_mecn.xyz`,
   `P_A_conv_octane.xyz`, `P_B_conv_octane.xyz`, `acrylate.xyz`, `acetate.xyz`,
   `acetic_acid_fixed.xyz`.
2. **Isolated-S/P DFT** (ORCA, `Opt Freq`): `job_489f0618…` (S_A, 353.15 K),
   `job_1d86eae3…` (S_B), `job_a3433b52…` (planar-N S, constrained),
   `job_cfbaba21…` / `job_4a139919…` (P_A / P_B, 363.15 K),
   `job_c20a42be…` / `job_66969aa1…` (P_A / P_B frequencies, n-octane, 398.15 K),
   `job_e7ab7ec7…` (planar-N P, constrained). All converged, all with **0 imaginary modes**
   except the fragment caveats noted below.
3. **Fragment DFT**: `job_e9675085…` (acrylate, `Freq`), `job_968124bd…` (acetate, `Opt Freq`),
   `job_a0215a64…` (acetic acid, `Opt Freq`).
4. **Thermodynamics**: GoodVibes 4.3.0 on each ORCA output → `result.json`; consolidated in
   `job_0d723f30…`.
5. **Catalyst construction** (agent-authored, core runtime): `job_e4bec81e…` (matched pair),
   `job_92085f3a…` (matched σ pair), `job_6d327b64…` (scan peak extraction).
6. **Catalyst-level DFT attempts**: nine ORCA CMD scans and four ORCA Opt+Freq runs — all
   failed or cancelled (§6.3).
7. **Catalyst level at xTB**: `job_04b66f83…` / `job_f22043a0…` (`--ohess` on the matched
   resting complexes), `job_8589d0eb…` / `job_82ee7ad8…` (`--ohess` on the matched σ states),
   `job_e2151780…` / `job_febd0dc2…` (numerical Hessians on the two CMD scan maxima),
   `job_0961032c…` / `job_1773bede…` (matched CMD scans),
   `job_f1ffa8c7…` / `job_ae4bee45…` (unmatched CMD scans — rejected comparison),
   `job_f301c9a5…` / `job_f9a0a32d…` (catalyst-bound N-inversion scans),
   `job_04d3f617…` / `job_4b29bb0d…` (isolated S / P GFN2 inversion scans),
   `job_d3961451…`, `job_e90e36f0…`, `job_fd148f9c…`, `job_6c412002…`,
   `job_c683cc67…`, `job_3f5f141e…` (`xtb thermo` at three temperatures).
8. **DFT relaxed inversion scans** (ORCA): `job_52b36f32…` (S, MeCN, wide),
   `job_d9fe8fbf…` (P, n-octane, narrow — superseded),
   `job_96c4f812…` (P, n-octane, wide).
9. **Analyses**: `job_a9b1dc24…` (label audit), `job_c9a3d0de…` (coordination
   diagnostics), `job_843b9ea0…` (scan configuration labels), `job_c03efae0…` (CMD TS mode
   assignment), `job_d2224c74…` (ORCA scan profile summary), `job_17a9683e…` (isolated
   GFN2 inversion scans), `job_720d0072…` (consolidated energy table),
   `job_0d723f30…` (ORCA/GoodVibes consolidation), `job_5aa0120e…` (this submission’s
   `report/results.json`).

### 7.3 Energy definitions used throughout

| quantity | definition | reference |
|---|---|---|
| CMD activation requirement | **total electronic energy** difference between the constrained maximum and the first point of the *same* GFN2-xTB/ALPB-MeCN relaxed scan | first point of that scan |
| Gibbs estimate of the activation requirement | G = E_elec(geometry) + G_contribution(T) from `xtb thermo` | matched resting state of the same configuration |
| xTB Gibbs energy | G(T) = TOTAL ENERGY (`xtb --ohess`) + G(T) contribution (`xtb thermo`), 1 mol/L standard state | — |
| ORCA Gibbs free energy | GoodVibes 4.3.0 `gibbs_free_energy` (RRHO) at 1 mol/L; Grimme mRRHO alternative reported alongside | — |
| inversion profile | **total electronic energy** span of the relaxed dihedral scan; absence of an interior maximum means no barrier | profile minimum |
| subtraction order | a quantity named `<X>_minus_<Y>` is always **value(X) − value(Y)** | — |

Low-frequency treatment: the primary GoodVibes values use the standard undamped RRHO
vibrational entropy; the Grimme mRRHO quasi-harmonic values (τ = 100 cm⁻¹) are reported
alongside for every inversion comparison so that the conclusion can be checked against a
different low-frequency treatment. The acetic-acid fragment retains one soft torsional
imaginary mode at −75.65 cm⁻¹, so its Gibbs energy is approximate.

---

## 8. Where every number comes from

`report/results.json` is generated by a single reproducible program,
**`code/build_report_results.py`** (managed job `job_5aa0120e66bb406db5248d40ccb67bfa`,
runtime `core`, numpy 2.4.6), which reads seven retained analysis outputs and writes
`report_results.json` + `report_results_table.csv`. No number in this report was retyped:
each is read from a retained native artefact.

| retained artefact | job id | supplies |
|---|---|---|
| `outputs/final_derived_energies.json` | `job_720d00727cda4d9a8f6cef103dc64685` | all CMD scan barriers, xTB Gibbs energies and differences, Gibbs activation estimates, kT, ORCA differences |
| `outputs/derived_energies.json` | `job_0d723f306b9f4f98a016818bd5fa34c3` | ORCA/GoodVibes absolute Gibbs energies and the electronic-energy counterparts |
| `outputs/orca_scan_profile_summary.json` | `job_d2224c74acfa465280c95c985ba573b9` | the three ORCA relaxed inversion profiles, their per-point dE and configuration labels |
| `outputs/isolated_inversion_scans.json` | `job_17a9683e1cd64014acadfe4d58153256` | the two GFN2 isolated inversion scans |
| `outputs/configuration_audit_table.csv` | `job_a9b1dc24b11042e7bdeeb4d616730aee` | the configuration label of every retained structure |
| `outputs/coordination_diagnostics_table.csv` | `job_c9a3d0de0f2a456f88dde06089410276` | Pd-coordination descriptors (the framework-artefact diagnosis) |
| `outputs/cmd_ts_assignment.json` | `job_c03efae027a94dfd84fb088c4251e333` | the dominant-mode internal-coordinate analysis of the two CMD maxima |
| `outputs/scan_configuration_labels_table.csv` | `job_843b9ea04a0d46f3b81e90cad41b1a8c` | the configuration label of every point of the four matched xTB scans |

Native inputs and outputs for every calculation are listed per `evidence_id` in
`report/results.json` (`native_input`, `native_output`, `calculation_type`, `settings`,
`validation`, `geometry_files`).

---

## 9. Open questions (12 items, also in `results.json → unresolved`)

1. No ORCA-level catalyst barrier exists (all four 67-atom Opt+Freq runs cancelled).
2. All nine ORCA relaxed CMD scans failed or were cancelled → the CMD activation
   requirement is an electronic-energy quantity along a GFN2 scan, not a DFT Gibbs barrier.
3. All six ORCA inversion transition-state searches failed or were cancelled → no
   first-order saddle point for S or P; barriers inferred from constrained planar-N states
   and two independent relaxed scans.
4. The net reaction free energy was not computed: the expression is not atom-balanced
   (left C31H27F3N2O4 vs right C33H31F3N2O4; two H₂O needed) and mixes a neutral species
   with the monoanionic acetate. The unbalanced value (≈ −142 975 kcal/mol) produced by
   `code/consolidate_energies.py` is defective and is not used.
5. The catalytic inventory is not closed: Pd(OAc)₂ supplies two acetate per Pd, and
   AgNO₃ (2.0 equiv), nitrate and free ligand are absent from the modelled resting complex.
6. The only configuration-discriminating thermodynamic quantity found at the GFN2 level is
   ΔG(σ_B − σ_A) = +3.19 kcal/mol at 363.15 K, but **both** matched σ states relaxed to
   nitrogen label A, so it is not a reliable configuration comparison.
7. The matched CMD scans relax to configuration B at all 12 points and the matched
   catalyst-bound inversion scans run A → planar → B with no maximum (spans 3.03/3.02
   kcal/mol) → the catalyst-bound nitrogen is not configurationally locked at GFN2 level.
8. The matched-pair **file names are inverted** relative to the convention labels.
9. The acetic-acid fragment has one soft imaginary mode at −75.65 cm⁻¹.
10. xTB ALPB has no n-octane; hexane was used as a declared proxy for the isolated-P
    GFN2 scan (the ORCA result uses genuine SMD n-octane).
11. The insertion and β-hydride-elimination steps were not computed at any level; the
    E-selectivity is not modelled.
12. One conformer per configuration was carried to the DFT level; no conformational search
    was repeated for the catalyst complexes.

---

## 10. Provenance of the supplied observations (not computed here)

The observations below are **supplied experimental facts** from
`data/facts_and_conditions.json` and were used only as the target to be explained. **No
observation was used as an input to any calculation**, and none of them appears in the
`metrics` array of `report/results.json`.

| id | content |
|---|---|
| PI1 | identity of S, P and L; S supplied as an equal mixture of two mirror-image N configurations with **no preferred N configuration**; L = (S)-5-oxopyrrolidine-2-carboxylic acid |
| PI2 | Pd(OAc)₂ / L-pyroglutamic acid / AgNO₃ in MeCN, 90 °C (363.15 K), 36 h; S 0.1 mmol, acrylate 4 equiv, Pd 10 mol %, L 20 mol %, AgNO₃ 2.0 equiv, 2.0 mL MeCN |
| PI3 | 82% isolated yield, 95% ee product |
| PI4 | three separate conditions: isolated S in MeCN at 353.15 K; isolated P in n-octane at 398.15 K; catalytic reaction in MeCN at 363.15 K for 36 h |
| PI5 | P yields 27/41/63/82% at 6/12/24/36 h; product ee 95%; recovered S ee 0% at each time; isolated P in MeCN for 2 h at 100/110/120/130 °C → ee 95/94/92/87% |

Because no preferred nitrogen configuration is supplied, the A/B labels used throughout are
purely computational handles, not CIP descriptors; no CIP assignment is claimed.
