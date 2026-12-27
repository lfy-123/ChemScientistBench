# Conformational dependence of ¹J(¹¹⁹Sn,¹³C) in three SnBu₃ heterocycles: a Fermi-contact effect with a scaffold-dependent structural reporter

**Molecules** 6 (C₁₇H₃₆OSn, 2-(tributylstannyl)tetrahydropyran), 7 (C₁₆H₃₄O₂Sn, 2-(tributylstannyl)-1,3-dioxane), 13 (C₁₆H₃₄S₂Sn, 2-(tributylstannyl)-1,3-dithiane). Atom ids as supplied: Sn = 5, ring carbon C14 = 14, ring atoms C15/X16/C17/X18/Y19 = 15/16/17/18/19, butyl α-carbons C4/C6/C10 = 4/6/10, H on C14 = 47.

**One-paragraph answer.** The conformational dependence of the ring ¹J(¹¹⁹Sn,¹³C14) is carried by the Fermi-contact term: FC is 96.9–97.8 % of the ring total J in every conformer and accounts for 89.0–98.5 % of each axial/equatorial contrast, while PSO, SD and DSO together move by only 1.2–5.8 Hz. The sign of the contrast is *not* common to the three scaffolds — ΔJ(eq−ax) = +64.3 Hz (6), +52.8 Hz (7) and −81.9 Hz (13) — and none of the local descriptors of the ring Sn–C14 bond (bond length, Mayer bond order, local s character) reproduces it: the bond length predicts 140/209/36 Hz of FC change with the wrong sign for 13, and a butyl-calibrated s-character model predicts the wrong sign for 6 and 7. The one structural coordinate whose axial/equatorial direction agrees with the FC change in all three scaffolds is the through-space Sn···O/S contact distance (r = 0.84; partial r = 0.84 at fixed r(Sn–C14), versus r = 0.02 for r(Sn–C14) at fixed contact), and it also explains the sign inversion, because the contact geometry itself is inverted (Sn···O short in the axial form, Sn···S long in the axial form). That explanation transfers as a *mechanism* but only partly as a *cause*: with r(Sn–C14) held fixed and only the contact moved, 10.7 % (6) and 18.5 % (7) of the contrast is recovered and the sign is wrong for 13, whose chair the constraint destroys. The relativistic treatment actually used is X2C scalar relativity with picture-change correction of the magnetic operators; removing it reduces |J| by a factor 2.9–3.4 and scales the contrast by 0.43–0.44 without changing any sign.

---

## 1. What was calculated, with what, and in what order

### 1.1 Software and backends

| Item | Value |
|---|---|
| Electronic structure | **ORCA 6.1.1** (Program Version 6.1.1 – RELEASE), executed as native jobs through `submit_native_job` |
| Conformer generation | RDKit ETKDGv3 + UFF, programmable job in the `core` analysis runtime |
| Analysis | Python 3.11 + numpy, programmable jobs in the `core` runtime, via the `researchchem_job` JobContext contract |
| Predefined catalog actions | 4 submitted, all cancelled before execution; no catalog action contributed a result |

### 1.2 Methods (as recorded in `methods` of `results.json`)

* **m-opt** — `! PBE0 D3BJ X2C x2c-SVPall x2c/J RIJCOSX Opt TightOpt TightSCF`, `%geom MaxIter 250`, 6 cores × 1800 MB. Optimisation of the complete molecule with all three n-butyl chains (55 atoms for 6, 53 for 7 and 13).
* **m-ssc** — production couplings: `! PBE0 X2C x2c-TZVPall-s x2c/J RIJCOSX TightSCF DEFGRID2`, with

  ```
  %eprnmr
    Nuclei = all Sn { ssall, ist = 119 }
    Nuclei = all C  { ssall, ist = 13 }
    SpinSpinAtomPairs {4 3} {4 5} {4 9} {4 13}
    PrintReducedCoupling true
  end
  ```

  ORCA numbers nuclei from zero, so the four pairs are the mapped bonds Sn–C4, Sn–C6, Sn–C10 and Sn–C14. Isotope labels in the output confirm `119Sn gnA = -2.095` and `13C gnB = 1.405` for every pair.
* **m-ssc-nr** — identical deck with the `X2C` keyword removed (nonrelativistic one-component Hamiltonian, same all-electron x2c basis, same geometry and functional). Run for 6 and 13, both forms.
* **m-ssc-b3lyp** — identical deck with `B3LYP` instead of `PBE0` (same geometry, basis, grid). Run for 6 and 13, both forms.
* **m-ssc-grid** — `VeryTightSCF DEFGRID3` repeat of m6 axial, everything else identical.
* **m-lmo** — `%loc LocMet PM, Occ true, Virt false` with `Print[P_Mayer] 1`, `Print[P_ReducedOrbPop_M] 1`, `Print[P_BondOrder_L] 1`: Pipek–Mezey localisation plus Mayer/Loewdin/Mulliken analysis.
* **m-permo** — `NoIter MORead` from the localised `lmo.loc` with `Print[P_ReducedOrbPopMO_L] 1`: per-MO Loewdin reduced orbital populations (Sn 5s/5p, C 2s/2p inside each Sn–C bond LMO).
* **m-confopt** — constrained optimisation used as an electronic-structure probe: `%geom Constraints { B i j value C }` with zero-based indices, either one distance (Sn···chalcogen pushed to the other form's value) or two distances (r(Sn–C14) held at the parent value while the contact is pushed).
* **m-confgen**, **m-analysis** — see `methods` in `results.json`.

### 1.3 Action sequence (chronological, managed jobs)

1. `09:01–09:07` conformer generation attempts (2 failures, 1 success) and an orientation diagnostic.
2. `09:09–10:27` SnMe₄ and CH₄ pilot calculations. Two decks were rejected because the `%eprnmr` block preceded the coordinates; after fixing that, the calibration series ran: SnMe₄ PBE0/B3LYP/TPSS with X2C, SnMe₄ without X2C at the same all-electron basis, SnMe₄ without X2C using def2-TZVP, and CH₄ ¹J(C,H).
3. `10:53–10:56` production conformer selection (`job_545f27e1e2bf4885a21c2d1cbe775760`).
4. `10:59–13:20` six geometry optimisations (2 × 6, 2 × 7, 2 × 13).
5. `13:56–14:41` six production 1J runs, the two 6-form nonrelativistic controls, and the six LMO/population runs.
6. `14:41–15:00` remaining nonrelativistic controls (13) and six per-MO population printouts.
7. `15:16–15:25` main analysis (two failures, then success at `job_a85ef89607484a1c998010f7bc629a70`).
8. `16:11–17:57` first probe round: single-constraint optimisations, four B3LYP runs, the numerical-resolution repeat, and the 1J calculations at the clamped geometries.
9. `19:20–20:55` second probe round: two-constraint contact-isolation optimisations and their 1J calculations.
10. `21:33–22:27` final analyses: v4 coupling analysis (`job_09b8602a63004f19a6721c92ef73616f`), explanatory-reach tests, contact bond orders, descriptor reconciliation, canonical number table, and assembly of `report/results.json`.

All scientific computation ran as managed jobs; the shell was used only to inspect files, locate job directories and compute SHA-256 hashes.

### 1.4 Deliverables and machine-readable evidence

| Path | Content |
|---|---|
| `report/results.json` | Schema-conformant records, quantities, claims, artifacts |
| `report/report.md` | This document |
| `outputs/execution_jobs/job_09b8602a63004f19a6721c92ef73616f/outputs/coupling_analysis_v4.json` | Full conformer table, contrasts, geometry, deformation, resolution, regressions |
| `outputs/execution_jobs/job_09b8602a63004f19a6721c92ef73616f/outputs/snc_bond_table_v4.csv` | Flat per-bond table (24 Sn–C bonds) |
| `outputs/execution_jobs/job_d30590af86ec40169248ca61cd6f905a/outputs/explanatory_reach.json` | Partial correlations, LOOCV, scaffold-held-out prediction |
| `outputs/execution_jobs/job_7a4b11588e224fda8e1334f6dde0e404/outputs/contact_bond_orders.json` | Sn–C and Sn···O/S bond orders |
| `outputs/execution_jobs/job_5ccc2345cb6d4c39936c6e00ce092ab6/outputs/descriptor_reconciliation.json` | Pooled vs within-scaffold descriptor slopes |
| `outputs/execution_jobs/job_b7146100bfd0421eb9fd9512f00e7cca/outputs/report_numbers.json` | Canonical number table used by both deliverables |

---

## 2. Required result 1 — the six conformers, ring and butyl couplings

Geometry: PBE0-D3BJ/X2C/x2c-SVPall. Couplings: PBE0/X2C/x2c-TZVPall-s at that geometry, ¹¹⁹Sn/¹³C, sign convention of γ(¹¹⁹Sn) < 0 (all values negative; the reduced K is positive). Energies are electronic only.

| Conformer | ring J | FC | PSO | SD | DSO | ring K | r(Sn–C14) | Sn···O/S | butyl C4 | butyl C6 | butyl C10 | butyl mean | ring − mean | E (Eh) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 axial | −400.56 | −389.59 | +6.91 | −17.59 | −0.28 | 353.6 | 2.1808 | 2.894 | −284.76 | −274.93 | −248.77 | −269.49 | −131.08 | −6919.267357 |
| 6 equatorial | −336.29 | −328.06 | +7.50 | −15.45 | −0.28 | 296.8 | 2.2129 | 3.058 | −209.85 | −257.34 | −230.58 | −232.59 | −103.70 | −6919.265960 |
| 7 axial | −505.46 | −489.63 | +3.19 | −18.71 | −0.31 | 446.2 | 2.1843 | 2.926 | −293.76 | −281.29 | −263.43 | −279.49 | −225.97 | −6955.146086 |
| 7 equatorial | −452.65 | −442.65 | +5.25 | −14.94 | −0.31 | 399.6 | 2.2322 | 3.074 | −236.45 | −233.02 | −193.09 | −220.85 | −231.79 | −6955.138536 |
| 13 axial | −209.60 | −204.35 | +10.18 | −15.17 | −0.26 | 185.0 | 2.1907 | 4.778 | −265.98 | −262.45 | −267.71 | −265.38 | +55.78 | −7602.895727 |
| 13 equatorial | −291.49 | −285.00 | +8.67 | −14.88 | −0.28 | 257.3 | 2.1988 | 3.564 | −253.35 | −332.72 | −248.05 | −278.04 | −13.45 | −7602.903591 |

All values in Hz except K (10¹⁹ T J⁻²), distances (Å) and energies (Eh). SD/FC is < 0.001 Hz for every pair and is omitted. The ring K follows J by a constant factor K/J = −0.8827223 (spread 3.6 × 10⁻⁶ over the six conformers), which is exactly the isotope factor 4π²/(h γ_Sn γ_C) and therefore confirms that one isotope pair and one sign convention were used throughout.

**Signed contrasts ΔJ(eq − ax)** and how they resolve:

| Scaffold | ΔJ ring | ΔFC | ΔPSO | ΔSD | ΔDSO | ΔJ(butyl mean) | per arm (C4/C6/C10) | |J|ax/|J|eq | relative change | ΔE(ax−eq) |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | **+64.28** | +61.53 | +0.59 | +2.14 | +0.01 | +36.90 | +74.91 / +17.59 / +18.20 | 1.191 | 16.0 % | −0.88 |
| 7 | **+52.81** | +46.99 | +2.06 | +3.76 | +0.004 | +58.64 | +57.30 / +48.28 / +70.34 | 1.117 | 10.4 % | −4.74 |
| 13 | **−81.89** | −80.65 | −1.52 | +0.29 | −0.02 | −12.66 | +12.63 / −70.27 / +19.66 | 0.719 | 39.1 % | +4.93 |

Hz for couplings; kcal mol⁻¹ for ΔE (PBE0-D3BJ/x2c-SVPall electronic energies, no ZPE or thermal correction).

**Resolution.** The protocol's numerical sensitivity was measured by repeating m6 axial with `VeryTightSCF DEFGRID3`: the ring total moves by 2.507 Hz and the butyl values by 2.2–2.9 Hz. Every ring contrast is therefore 21–33 times the numerical noise, and the largest butyl-arm contrast (74.9 Hz) is ≈30 times it. Two further checks bound the *model* uncertainty rather than the noise: the functional (B3LYP vs PBE0 at identical geometry) changes the contrast by +7 % (6) and −1 % (13) while changing the absolute level by 7–14 %; and the two-constraint probes reproduce r(Sn–C14) to 4 × 10⁻⁵ Å of the parent value, so the residual geometry change in those probes is the contact and the relaxation it induces.

**Observations on this table that matter below.** (i) The three butyl arms of one molecule are inequivalent: their spread is 36.0/47.5 Hz (6), 30.3/43.4 Hz (7) and 5.3/84.7 Hz (13), so no single arm is a proxy for the ring. (ii) Nevertheless the butyl *mean* follows the sign of the ring contrast in all three scaffolds, which is the first indication that the conformational change is not confined to the ring bond. (iii) The ring/butyl-mean ratio ranges from 0.79 (13 axial) to 2.05 (7 equatorial), so the ring bond is not simply "one more Sn–C bond"; the anomeric position and the ring itself matter.

---

## 3. Required result 2 — which response terms carry the conformational change

The decomposition is total J = DSO + PSO + FC + SD + SD/FC, isotropic. Component closure (sum of the five terms minus the printed total) is ≤ 0.001 Hz for all 24 Sn–C pairs — a check that the parsing and the printed decomposition are self-consistent.

* **FC share of the ring total** is 0.9726 (6 ax), 0.9755 (6 eq), 0.9687 (7 ax), 0.9779 (7 eq), 0.9750 (13 ax), 0.9777 (13 eq): FC is 96.9–97.8 % of the total everywhere.
* **FC share of the contrast** (ΔFC/ΔJ) is 0.957 (6), 0.890 (7), 0.985 (13). The non-FC shift is +2.74 Hz (6), +5.83 Hz (7) and −1.24 Hz (13).
* PSO is the only non-FC term that is systematically large (3.2–10.2 Hz) and it follows the same direction as FC in 6 and 7 (both positive Δ), so it does not oppose the contact term. SD is uniformly negative (14.9–18.7 Hz) and varies little; DSO is < 0.35 Hz.

**Total versus dominant component.** Stated precisely: the total J is what would be compared with experiment, and the total is what carries the sign pattern; but the *change* between conformers is a contact-mechanism effect. The distinction matters for 13, where the total changes by 39 % of its magnitude — a large relative change — while PSO and SD remain nearly constant; the change is FC with a small PSO counter-contribution (−1.52 Hz).

**Connection to mapped electronic interactions.** The FC term at C14 is a property of the *ring* Sn–C14 bond (mapped atoms Sn 5 and C14 14), not of the three butyl bonds (Sn–C4, Sn–C6, Sn–C10), and this is visible directly in the data: the four bonds have quite different FC (ring −204 to −490 Hz, butyl arms −188 to −333 Hz) and different responses. The electronic-structure descriptors used below therefore refer explicitly to the Sn–C14 bond LMO unless stated otherwise; the Sn···O/S contacts involve the *ring* chalcogen atoms X18/O19 (mapped 18/19, and for 7 also O15), i.e. the atoms two and three bonds from C14 inside the heterocycle, not the butyl chains.

---

## 4. Required result 3 — electronic factors, and how far a common explanation reaches

### 4.1 What the electronic structure actually looks like in the four bonds

From the Pipek–Mezey localisation and per-MO Loewdin populations (percentages are Loewdin populations inside the Sn–C bond LMO):

| Conformer | Mayer BO(Sn–C14) | Sn 5s % (bond LMO) | C14 2s % | s product | Sn 5s (atomic) | σ*(Sn–C14) gap (Eh) |
|---|---|---|---|---|---|---|
| 6 ax | 0.8456 | 7.7 | 12.3 | 0.947 | 9.198 | 0.664 |
| 6 eq | 0.9095 | 8.7 | 13.7 | 1.192 | 9.242 | 0.664 |
| 7 ax | 0.8244 | 6.9 | 15.6 | 1.076 | 9.302 | 0.640 |
| 7 eq | 0.9013 | 8.5 | 16.9 | 1.436 | 9.256 | 0.623 |
| 13 ax | 0.8328 | 8.0 | 10.5 | 0.840 | 9.180 | 0.599 |
| 13 eq | 0.8097 | 8.0 | 11.4 | 0.912 | 9.225 | 0.602 |

The four Sn–C bonds are normal covalent single bonds (Mayer order 0.81–0.94; Loewdin 0.81–0.94). The Sn···O/S contacts are not: their Loewdin bond orders are 0.072–0.098 (7 contacts above the 0.05 print threshold; the two Sn···S contacts of 13 axial are below it and are reported as censored, not as zero), an order of magnitude smaller, and they decay with distance (Pearson r = −0.90, Spearman −0.86). The chalcogen lone-pair LMOs retain at most 1.4 % Sn character, so there is no significant n→Sn delocalisation in the ground-state orbital picture.

### 4.2 Hypothesis 1 — the ring Sn–C14 bond length (rejected)

r(Sn–C14) changes by 0.032 Å (6), 0.048 Å (7) and 0.008 Å (13). Across the six conformers, ring FC correlates with r(Sn–C14) at r = −0.12 (r² = 0.013). Using the slope obtained from the 18 butyl Sn–C bonds of the same molecules (4369 Hz Å⁻¹, r = 0.82 within that set) to translate the *observed* ring bond-length changes into FC changes gives 140, 209 and 36 Hz, against 62, 47 and −81 Hz observed — wrong magnitude and wrong sign for 13. Partial correlation confirms it: at fixed contact distance, ring FC and r(Sn–C14) are uncorrelated (r = 0.025).

### 4.3 Hypothesis 2 — local s character of the ring bond (rejected)

Fermi contact requires s character at both nuclei, so the natural descriptor is the product of the Sn 5s and C 2s populations of the Sn–C14 bond LMO. Two independent tests fail:

1. **Calibration transfer.** Fitting FC against this product on the 18 butyl arms is already poor (r = −0.29, rms 31 Hz). Applying that calibration to the ring bonds predicts ΔFC(eq−ax) = −51 Hz (6) and −75 Hz (7), opposite to the observed +62 and +47 Hz; only 13 agrees in sign (−15 predicted vs −81 observed).
2. **Direction of the s character itself.** The C14 2s population *increases* from axial to equatorial in all three scaffolds (+1.4, +1.3, +0.9 percentage points) and Sn 5s increases in 6 and 7, yet |FC| decreases in 6 and 7 and increases in 13. No monotone function of these ground-state s populations can produce the sulfur inversion.

The physical reason is that the FC term is a property of the *perturbed* (triplet) spin density at the two nuclei, not of the ground-state gross atomic s population. This report establishes the failure of the descriptor, and states the reason, but does not compute the spin-density decomposition that would demonstrate it directly (see limitations).

### 4.4 Hypothesis 3 — the Sn···O/S through-space contact (established as correlate, revised as cause)

The nearest Sn···chalcogen distance behaves qualitatively differently from the local descriptors:

| | 6 ax → eq | 7 ax → eq | 13 ax → eq |
|---|---|---|---|
| Sn···O/S (Å) | 2.894 → 3.058 | 2.926 → 3.074 | 4.778 → 3.564 |
| ring FC (Hz) | −389.6 → −328.1 | −489.6 → −442.6 | −204.4 → −285.0 |

Across the six conformers FC vs this distance gives r = 0.838 (r² = 0.70). More telling, the two descriptors are nearly orthogonal: the partial correlation of FC with the contact distance at fixed r(Sn–C14) is 0.836, while the partial correlation of FC with r(Sn–C14) at fixed contact is 0.025. The within-scaffold slopes all have the same sign (+377, +317, +66 Hz Å⁻¹) as the pooled slope (+122), unlike the bond-order and bond-length slopes, which change sign between the pooled and within-scaffold analyses (bond order: −538 pooled vs +963/+611/+3491 within; bond length: −622 pooled vs +1916/+981/−9880 within).

**This is also the explanation of the sign inversion between oxygen and sulfur scaffolds**, and it is a structural, not a correlational, statement: a closer contact accompanies a larger |FC| in every scaffold, and the contact geometry is inverted in 13. In 6 and 7 the axial form has the short Sn···O contact (2.89, 2.93 Å, the O19 lone pairs pointing at Sn); in 13 the axial form has the *long* Sn···S contacts (4.78 Å) because the larger C–S–C angles and longer C–S bonds swing the sulfur atoms away, while the equatorial form brings one sulfur to 3.56 Å. The same rule ("shorter contact → larger |FC|") therefore gives opposite signs for the two chalcogenides. The contact bond order tracks the same order (0.098/0.083 for 6, 0.097/0.084 for 7, and 0.072 for the only printed 13 contact), with a rank correlation to FC of −0.61 (more contact order → more negative FC), stable under leave-one-out (range −0.94 to −0.37, never changing sign).

**But it is only a partial cause.** Two constrained-geometry experiments test it directly (both recomputed with the production 1J method):

* *Deformation probe* (push only the Sn···chalcogen distance to the other form's value, let everything else relax): recovers 24.3 % (6), 63.2 % (7) and 15.9 % (13) of the full contrast.
* *Contact-isolation probe* (hold r(Sn–C14) at the parent value **and** push the contact): recovers 10.7 % (6) and 18.5 % (7) of the contrast; for 13 it gives −4.0 %, i.e. the wrong sign, but the constraint destroys the chair there (ring torsions −17°, 42°, −67°, 76°, −58°, 26° instead of an alternating ±60° pattern), so that number describes a distorted structure rather than an isolated contact change.

So the contact carries roughly a fifth of the contrast in the oxygen scaffolds when the bond length is frozen, and the rest must come from the framework relaxation that accompanies it (C–C–C angles at C14, the C14–H47 orientation, the butyl arm rotation). The contact is best described as *the most sensitive structural reporter of the Sn coordination environment*, not as the cause of the FC change.

### 4.5 Explanatory reach across the oxygen and sulfur scaffolds

Three statements survive; three do not.

**Transfers.** (i) The response term: FC dominates the total and the contrast in all three scaffolds, so the mechanism is the same contact-type mechanism. (ii) The direction of the contact change relative to the FC change: shorter contact ↔ larger |FC| in all three. (iii) The participation of the butyl arms: their mean follows the ring contrast sign in all three, showing the change is a property of the Sn coordination sphere as a whole.

**Does not transfer.** (i) The local bond-length and bond-order descriptors, whose pooled and within-scaffold slopes have opposite signs. (ii) A predictive quantitative model: leave-one-out cross-validation of ring FC gives q² = −0.96 (bond order), −0.14 (contact distance), −0.21 (s product), −1.58 (bond length) — all worse than predicting the mean — and the best single descriptor (C14 2s) reaches only q² = 0.40 with 74 Hz rms error, comparable to the 47–82 Hz contrasts themselves. (iii) Scaffold-to-scaffold prediction of the contrast: fitting the contact model on two scaffolds and predicting the third gives the right sign for all three but errors of −37.5 Hz (6), −34.0 Hz (7) and −208.9 Hz (13).

**Why the reach is limited.** The pooled correlations are dominated by scaffold offsets (13 has a systematically weaker ring coupling, −204/−285 Hz, than 6 and 7), while the scientific question is about the *within-scaffold* change. Any descriptor that ranks scaffolds correctly by accident will look good pooled and fail within. This is exactly what happens to the Mayer bond order and the bond length, and it is why the contact distance — which ranks conformers correctly *within* each scaffold and keeps one sign — is the more meaningful correlate, even though it too is not predictive.

### 4.6 What would be needed to close the mechanism

The evidence supports "FC-dominated, contact-sensitive, scaffold-dependent" by elimination (all local descriptors fail) plus controlled geometry manipulation. It does not show *how* the contact modulates the spin density at C14. Two routes are open: a coupled-perturbed/decomposition analysis of the FC term into contributions from individual occupied and virtual orbitals (the σ/σ* pair of Sn–C14, the O/S lone pairs, and the Sn 5p manifold), or a spin-density difference plot. Neither was run, so the mechanistic claim is stated with that gap explicit.

---

## 5. The relativistic treatment actually used, its implications and limitations

**Identification from the program settings and output, not from the basis name.** The production decks request `X2C` explicitly, and ORCA 6.1.1 reports:

```
===> : Setting %rel PictureChange = 2
Relativistic Method            ... X2C
Scalar-relativistic X2c transformation in RKB enabled
Spin-dipole/Fermi contact integrals       ... YES(X2C)
Nucleus-orbit integrals                   ... YES(X2C)
Response of the X2C decoupling matrix     ... Included
```

The calculation is therefore **X2C two-component scalar-relativistic**, with the magnetic operators picture-change corrected (`PictureChange = 2`) and with the response of the decoupling matrix included. There is **no spin-orbit (Breit–Pauli) contribution** to J: the Hamiltonian is scalar, and ORCA's SSC module adds no Breit–Pauli term here. The `x2c` prefixes on the basis sets are consistent with this choice but are not evidence for it — the nonrelativistic controls use the *same* all-electron basis (`x2c-TZVPall-s`) with `X2C` removed, which is what makes the comparison below meaningful.

**How large the effect is, from comparable calculations.** Removing X2C at identical geometry, basis and functional:

| Scaffold | ring J (no X2C), ax / eq | ring J (X2C), ax / eq | X2C/NR ratio, ax / eq | ΔJ (no X2C) | ΔJ (X2C) | contrast ratio |
|---|---|---|---|---|---|---|
| 6 | −1162.32 / −1014.00 | −400.56 / −336.29 | 0.345 / 0.332 | +148.32 | +64.28 | 0.433 |
| 13 | −710.82 / −896.13 | −209.60 / −291.49 | 0.295 / 0.325 | −185.31 | −81.89 | 0.442 |

The same switch on SnMe₄ (same basis, B3LYP) gives −1717.74 → −552.54 Hz, a ratio of 0.322. Note that this is much larger than a "scalar-relativistic correction to the basis" would be: it is the effect of the two-component Hamiltonian on the contact spin density at Sn, and it is why an effective-core-potential basis was rejected. With def2-TZVP (Sn 28-core ECP) the nonrelativistic ¹J(Sn,C) of SnMe₄ collapses to −0.489 Hz, because the ECP removes exactly the core region that carries the FC mechanism.

**Implications.** Absolute ¹J(¹¹⁹Sn,¹³C) values from a nonrelativistic treatment are not interpretable at this level — they are 3× too large in magnitude. The *conformational trends*, however, survive: relativity scales the contrast by 0.43–0.44 and changes no sign. A trend analysis would therefore be qualitatively robust to the relativistic treatment, whereas an absolute comparison with experiment would not be.

**Limitations.** (i) Spin–orbit coupling to J is absent and is not quantified; no spin–orbit-capable calculation exists in this run, so a treatment-dependent change for that part is not claimed. (ii) Only scaffolds 6 and 13 were repeated nonrelativistically; 7 has no nonrelativistic counterpart. (iii) The X2C/NR difference is a *difference between two models*, not a correction to experiment.

---

## 6. Internal consistency checks performed

| Check | Result |
|---|---|
| Component closure (DSO+PSO+FC+SD+SD/FC − total) | ≤ 0.001 Hz for all 24 Sn–C pairs |
| K/J constancy across conformers | −0.8827223 ± 3.6 × 10⁻⁶ |
| Isotope labels in every SSC log | ¹¹⁹Sn (g = −2.095), ¹³C (g = 1.405) |
| Numerical sensitivity (VeryTightSCF/DEFGRID3 repeat) | 2.51 Hz ring, 2.2–2.9 Hz butyl |
| Functional sensitivity (B3LYP vs PBE0) | contrast ratio 1.07 (6), 1.01 (13); level 0.86–0.93 |
| Ring pucker after optimisation | all six conformers are chairs, torsions 51–68°, alternating signs |
| Anomer assignment after optimisation | Sn–C14–C15–C16 / Sn–C14–Y19–C18 = 172/178 (6 ax), −75/72 (6 eq), −177/177 (7 ax), −72/72 (7 eq), 172/−171 (13 ax), −60/59 (13 eq) — consistent with the axial/equatorial labels |
| Constrained structures | contact-isolation probes reproduce r(Sn–C14) to 4 × 10⁻⁵ Å; 13 probes lose the chair (reported) |
| Atom mapping | Sn 5, C14 14, C4/C6/C10 ≠ ring; ORCA zero-based indices handled explicitly (this was the source of two early analysis failures) |

---

## 7. Failed or superseded steps (recorded, not hidden)

* Two SnMe₄ pilot decks (`job_721b6a04…`, `job_94f8fc62…`) and one earlier variant were rejected by ORCA because the `%eprnmr` block preceded the coordinates; one further attempt hit `ScanATENSOR: Illegal Atom number (-1)`. Fixed by block ordering and by using element-based nucleus selection.
* Two analysis programs (`job_f1e07125…`, `job_606305f5…`) failed on the mapped-versus-zero-based pair-key mismatch, and one (`job_08994e98…`) was rejected because it generated an input name dynamically. Superseded by `job_a85ef896…` and then `job_09b8602a…`.
* A first contact-bond-order parser (`job_2ccd3683…`) matched nothing because ORCA prints `B(  4-Sn, 19-O )` with spaces; a second (`job_f09b3906…`) crashed on a censored (unprinted) bond order. Both are superseded by `job_7a4b11588…`, which parses both the Mayer and the Loewdin lists and reports censored entries explicitly.
* Four predefined catalog actions were submitted and cancelled before execution; they produced no result and are excluded from the resource tally's engine count.

---

## 8. Limitations

1. **Scalar relativity only** — no spin–orbit contribution to J, and none quantified.
2. **No experimental anchoring** — absolute J values are not compared with measured data; the functional spread is 7–14 % on the level.
3. **Single conformers** — one chair per (scaffold, form) class chosen by force-field ranking; no Boltzmann weighting, solvation or vibrational averaging. No population-averaged coupling is claimed, and the reported energy differences (−0.88, −4.74, +4.93 kcal mol⁻¹) are electronic energies only.
4. **Small-sample statistics** — six conformers (nine points with the probes). Negative LOOCV q² for every one- and two-descriptor model means the correlations rank but do not predict.
5. **Constraint artefacts** — constrained optimisations fix distances, not electronic structure; the 13 probes destroy the chair.
6. **Censored bond orders** — the Loewdin list is truncated at 0.05, so two Sn···S contacts of 13 axial are reported as below-threshold rather than measured.
7. **Descriptor interpretation** — gross atomic and per-MO s populations are ground-state quantities; the FC term depends on the perturbed spin density. The failure of the s-character descriptor is demonstrated; the underlying spin-density decomposition is not.
8. **Butyl mean** — an arithmetic mean over three inequivalent arms, used only as a same-molecule reference.

---

## 9. Resource use

57 ORCA native jobs (170.4 core-hours of engine time, 25.1 h wall), 32 programmable analysis jobs (680 s, < 1 core-hour), and 4 catalog actions cancelled shortly after submission (169.7 core-hours of reservation, no engine time). Total recorded allocation across the 93 jobs with a recorded end time: 141 968 s wall, 340.6 core-hours; per-job detail is in `outputs/execution_jobs/<job_id>/status.json`.

---

## 10. Bottom line

Across 6, 7 and 13, the conformational dependence of ¹J(¹¹⁹Sn,¹³C14) is a Fermi-contact effect of the ring Sn–C14 bond, triggered by the Sn coordination environment rather than by the local length or s character of that bond, and reported most sensitively by the Sn···O/S contact distance — which also explains, through its inverted geometry, why the sulfur scaffold responds with the opposite sign to the two oxygen scaffolds. The explanation reaches all three scaffolds as a mechanism and as a qualitative rule, but not as a quantitative model: the local descriptors invert between the pooled and within-scaffold analyses, cross-validated prediction fails, and a scaffold-held-out model errs by tens to hundreds of Hz. Roughly a fifth of the contrast in the oxygen scaffolds can be attributed to the contact itself when the bond length is frozen; the remainder is the relaxation of the rest of the framework, which the present probes cannot separate for 13.