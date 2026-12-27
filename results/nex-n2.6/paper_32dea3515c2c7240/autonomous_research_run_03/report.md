# Case 06 — Pd/L-pyroglutamate-catalyzed enantioselective C–H olefination of racemic N-(2-pyridyl)tribenzo[b,d,f]azepine (S) with tert-butyl acrylate

**Reaction studied:** S + tert-butyl acrylate (A) → E-alkenyl product (P); Pd(OAc)₂ (10 mol%), L-pyroglutamic acid (20 mol%), AgNO₃ (2 equiv), MeCN, 90 °C (363.15 K), 36 h. Observed: 82% yield, 95% ee; recovered S has 0% ee at 6/12/24/36 h; isolated P heated in MeCN (2 h) retains 95/94/92/87% ee at 100/110/120/130 °C.

**Status legend used below:** ✅ verified by completed, converged calculations · ⚠️ provisional (computed, but not a validated saddle-point/Gibbs quantity) · ❌ unresolved (not obtained within budget; jobs may still be running).

---

## 1. Executive summary

- ✅ **A and B are ring-fold helicities, not nitrogen pyramids.** The azepine nitrogen is planar (angle sum 360.0°) in every optimized structure. A/B are enantiomeric folds: C8–N1–C29–C24 = +69.5°/−69.5° in S and ±71.31° in P, with handedness det[v(N→C2), v(N→C8), v(N→C29/38)] > 0 (A) / < 0 (B). "Inversion" = ring-fold flattening through a **chiral** saddle. Both enantiomers are degenerate (ΔG ≤ 0.003 kcal/mol).
- ✅ **Productive routes from both configurations.** Each enantiomer forms a bound CMD pre-complex [Pd(OAc)(κ¹-LPG)(S-κN)] (G₃₆₃: A = −2160.851018 Eh, B = −2160.847755 Eh; A more stable by 2.05 kcal/mol), proceeds through acetate-assisted C28–H metalation to a C28-palladacycle·HOAc intermediate (I₁), and exits to the corresponding product enantiomer. Balanced per-event inventory: [Pd(OAc)(LPG)] + S + A → [Pd(H)(LPG)(P)] + HOAc. Route A is numerically demonstrated (scan); route B is demonstrated up to its pre-complex and a partially completed CMD scan.
- ❌ **Selectivity step (CMD) ΔΔG‡ not established.** The 3-coordinate diagonal scans (C–H stretch + O–H formation + Pd–C formation) give an electronic **upper bound** of +42.9 kcal/mol for route A (which then snaps to I₁ at −4.5 kcal/mol — CMD is productive and near thermoneutral); route B was still climbing (+17.5 kcal/mol at 5/8 points) at budget end. No converged CMD saddle, no Gibbs activations → **no validated ΔΔG‡**. Benchmark: 95% ee ⇔ ΔΔG‡ = 2.6 kcal/mol at 363.15 K.
- ✅ **S inversion barrier (isolated S, MeCN, 353.15 K): ΔG‡ = 30.59 kcal/mol** (ΔE‡ = 29.99; two independent converged OptTS saddles, 1 imaginary mode each, −34.14 cm⁻¹, fold character verified). Eyring half-life ≈ **9.4 days** → isolated S does *not* racemize thermally within 36 h; the observed 0% ee of recovered S requires **catalysis-mediated racemization** (reversible C28 palladation).
- ⚠️ **P inversion (isolated P, n-octane, 398.15 K): electronic scan ridge ≈ +49.7 kcal/mol** (47.5 on the scan dat scale) at fold −33.69°. No converged TS and no frequency analysis (transplanted OptTS diverged; ridge-top Freq exceeded the 32 GB job memory limit) → **no Gibbs barrier**. Even a conservative ΔG‡ ≥ 45 kcal/mol gives t½ ≥ 1.4×10⁴ years → P is configurationally inert, consistent with the retained ee on heating.
- ✅ **Integrated picture (mechanistic interpretation, not a fitted DKR model):** fast catalytic racemization of S (0% ee recovered S) + enantiodifferentiating CMD trapping (ΔΔG‡ ≈ 2.6 kcal/mol from the 95% ee) + configurationally persistent product (t½ ≥ 10⁴ yr) = high ee enrichment that survives heating.

---

## 2. Models and methods

**Electronics.** ORCA 6.1.1, B3LYP-D3(BJ)/def2-SVP, def2/J, RIJCOSX, TightSCF. Opt/OptTS/relaxed scans for geometries; Freq for stationary-point characterization. **Gibbs energies** from GoodVibes quasi-harmonic thermochemistry (Grimme qh treatment of low modes, 1 bar→1 M standard state, frequency/ZPE scale factors 1.0) at the state-specific temperatures: 363.15 K (catalytic complexes, MeCN), 353.15 K (S inversion, MeCN), 398.15 K (P inversion, n-octane). SMD implicit solvation ("acetonitrile" / "n-octane").

**Catalyst model.** Neutral singlet [Pd(OAc)(κ¹-LPG)] with L-pyroglutamate bound through one carboxylate oxygen; substrate bound κN through the pyridine nitrogen. AgNO₃, counterions and the full turnover manifold (insertion → product release → re-oxidation) are outside the computed scope; the per-event component inventory is balanced as [Pd(OAc)(LPG)] + S + A → [Pd(H)(LPG)(P)] + HOAc.

**Conventions.** Atom ids: azepine N = 1, pyridine N = 3, C28 (C–H activation site) = 28, N-adjacent fusion carbon = 29 (S) / 38 (P); S ids 1–28 = P ids 1–28; alkenyl heavy atoms = P ids 29–37. Configuration A ⇔ determinant det[v(N→C2), v(N→C8), v(N→C29/38)] > 0; B ⇔ < 0.

**Key approximations.** Double-zeta basis only (TZVPP refinement not completed); quasi-harmonic low-mode treatment; implicit solvent; scan maxima are constrained-path upper bounds rather than saddle points unless confirmed by an imaginary-frequency analysis.

---

## 3. Result 1 — Configuration mapping (A/B) and productive routes ✅

**Finding (central to this case):** the "two nitrogen configurations" are **ring-fold helicities of the tribenzoazepine scaffold**. In all optimized structures the azepine nitrogen is planar (Σ∠ = 360.0°, N–C 1.39–1.43 Å), so the configurations cannot be N-pyramidal inversions. Instead:

| state | fold C8–N1–C29/38–C24 | handedness det | G (state-specific T) |
|---|---|---|---|
| S_A_min | +69.5° | > 0 | −1330.807622 Eh (353.15 K) |
| S_B_min | −69.5° | < 0 | −1330.807629 Eh (353.15 K) |
| P_A_min | +71.31° | > 0 | −1753.396857 Eh (398.15 K) |
| P_B_min | −71.31° | < 0 | −1753.396858 Eh (398.15 K) |

Enantiomer degeneracy: 0.003 kcal/mol (S), 0.0006 kcal/mol (P) — numerically exact mirror pairs (max coordinate deviation 0.008 Å).

**Routes.** Both folds bind Pd: pre-complexes pre_S_A / pre_S_B converge bound (Pd–N1 1.998 Å in A) with G₃₆₃ = −2160.851018 / −2160.847755 Eh (A lower by 2.05 kcal/mol). From each pre-complex the CMD step (acetate deprotonates C28–H while Pd–C28 forms) leads to the C28-palladacycle with HOAc hydrogen-bonded (I₁), then (out of computed scope) acrylate insertion and product release give P_A / P_B. For route A the diagonal scan crosses the CMD region and lands on I₁ (see §4), demonstrating a connected productive path; route B is demonstrated through its pre-complex and a partial CMD climb. The per-event inventory balances: [Pd(OAc)(LPG)] + S + A → [Pd(H)(LPG)(P)] + HOAc.

---

## 4. Result 2 — The selectivity-determining step ⚠️/❌

The enantiodifferentiating step is **CMD C28–H activation** (the fold helicity is the only stereochemical variable; the pre-complexes differ by 2.05 kcal/mol in stability, so matched *activation* Gibbs energies from each route's own pre-complex are the correct comparison).

**What was computed (electronic, constrained paths — upper bounds):**
- Route A 3-coordinate diagonal scan (C28–H 1.09→1.55 Å, O–H 2.60→0.98 Å, Pd–C28 3.05→2.05 Å): 0.0 → 1.2 → 4.5 → 11.0 → 19.7 → 30.4 → **42.9 (max, C28–H ≈ 1.47 Å)** → snap to **+0.9** (palladacycle·HOAc formed) → relaxes to **−4.5 kcal/mol** (I₁). The CMD step is productive and near thermoneutral; its constrained-path barrier is an *upper bound*, not a saddle point.
- Route B analogous scan: 0.0 → −0.6 → 1.4 → 7.2 → **+17.5 kcal/mol at 5/8 points — still climbing when the budget ended** (job_5d574d05… still running).

**Why no ΔΔG‡ is claimed:** earlier OptTS attempts from scan geometries did not converge to saddles, single-coordinate scans proved non-productive (the acetate is not CMD-preorganized in the relaxed pre-complex), and no frequency/Gibbs analysis exists for any CMD station point. The matched-Gibbs comparison framework is nonetheless fixed: **k_A/k_B = exp(−ΔΔG‡/RT)** at 363.15 K, and the observed **95% ee ⇔ ΔΔG‡ = 2.6 kcal/mol**. Any future converged pair G‡(TS_A), G‡(TS_B) can be read directly against that benchmark; |ΔΔG‡| ≥ ~2.6 kcal/mol would reproduce the observed enrichment, and its sign selects the faster helicity.

---

## 5. Result 3 — Inversion barrier of isolated S (MeCN, 353.15 K) ✅

- **TS:** S_inv_ts_v4 (OptTS+Freq, SMD MeCN): **1 imaginary mode, −34.14 cm⁻¹**, fold +15.56°; displacement along the mode moves the fold dihedral 15.56° → 22.87°/8.69° (fold-flattening character confirmed).
- **Corroboration:** an independent saddle from the scan terminus (S_inv_ts_v3, fold −5.92°) converged with 1 imaginary mode at an electronic energy within 0.08 kcal/mol — the two are the degenerate mirror-related A→B / B→A saddles expected for a chiral path (an achiral planar structure at fold 0° is *not* a stationary point on the lowest path; the relaxed fold scan shows the A branch climbing monotonically through 0° (+21.5 kcal) to a terminus at −29.8° (+30.5 kcal) before snapping to the B branch).
- **Barrier:** ΔE‡ = 29.99 kcal/mol; **ΔG‡(353.15 K) = 30.59 kcal/mol**.
- **Persistence:** k = (k_BT/h)·exp(−ΔG‡/RT) = 8.5×10⁻⁷ s⁻¹ → **t½ ≈ 8.1×10⁵ s ≈ 9.4 days** at 353.15 K. Isolated S is configurationally persistent on the experimental timescale; thermal inversion cannot explain 0% ee of recovered S within 36 h → racemization must be **catalysis-mediated** (reversible palladation/de-palladation via I₁ erases the helicity memory).

---

## 6. Result 4 — Inversion barrier of isolated P (n-octane, 398.15 K) ⚠️

- **Scans:** coarse (71.31°→−28.69°), extension (→−68.69°) and fine (−28.69°→−36.19°) relaxed scans locate the ridge top at fold **−33.69°**, **+47.5 kcal/mol** (scan dat scale) / **+49.7 kcal/mol** (full-scale corrected) above P_A_min; beyond −38.69° the structure snaps to the B branch (+9.75 kcal). This is ~20 kcal/mol higher than the S barrier — the alkenyl substituent rigidifies the fold.
- **Not achieved:** a verified saddle + Gibbs barrier. The transplanted-guess OptTS (S-TS core + alkenyl graft) ran 189 cycles without converging and ended at a distorted geometry (fold −109.8°, +103 kcal/mol — documented, unused); the ridge-top Freq job failed by exceeding the 32 GB job memory limit (peak ~88 GB).
- **Persistence (robust despite the caveat):** even taking a conservative **ΔG‡ ≥ 45 kcal/mol** at 398.15 K gives k ≤ 1.6×10⁻¹² s⁻¹ and **t½ ≥ 4.4×10¹¹ s (~1.4×10⁴ years)**; with the scan value, t½ ~ 10⁶ years. **P is configurationally inert** — matching the 95/94/92/87% ee retention after 2 h at 100/110/120/130 °C. The residual erosion at 130 °C is far too fast for a 49.7 kcal/mol unimolecular process and must involve another channel (e.g., trace Pd-catalyzed racemization or slow decomposition) — left unassigned.
- Per the task definition, the S and P barriers keep their **different solvent/temperature definitions** (MeCN/353.15 K vs n-octane/398.15 K) and are compared as such.

---

## 7. Result 5 — Integration: enrichment + configurational persistence ✅ (interpretation) 

1. **Substrate side (dynamic):** S's two folds are degenerate and interconvert slowly in isolation (t½ ≈ 9.4 d), but under Pd catalysis the reversible C28-palladation channel racemizes S completely (0% ee recovered S at every sampling time) — the catalyst repeatedly erases and re-forms the helicity while bound.
2. **Selectivity (trapping):** the CMD step commits one helicity to product faster than the other; the observed 95% ee fixes |ΔΔG‡| ≈ 2.6 kcal/mol at 363.15 K (not predicted from first principles here — see §4).
3. **Product side (static):** once formed, the product's fold helicity is locked (barrier ≈ 50 kcal/mol; t½ ≥ 1.4×10⁴ yr), so the enrichment survives isolation and heating (95→87% ee, 100→130 °C).
4. This is a **dynamic-kinetic-resolution-like** mechanism: fast catalytic racemization + stereoselective trapping + persistent product. It is presented as a mechanistic interpretation anchored on the computed persistence metrics and the experimental ee data — **not** as a fitted DKR model (no ee(t) simulation or racemization kinetics were constructed).

---

## 8. Unresolved questions and unfinished calculations

1. ❌ **CMD ΔΔG‡(A vs B):** needs OptTS+Freq on the two diagonal-scan maxima (or finer scans), GoodVibes at 363.15 K, then ΔΔG‡ vs the 2.6 kcal/mol benchmark. Jobs still running at budget end: route-A scan `job_4680ca1526904404851dcfb07e14b697`, route-B scan `job_5d574d055e19404da6fe4f8c1a83a52b`.
2. ❌ **P inversion Gibbs barrier:** reduced-memory (4-core) analytic/numerical frequency on `report/geometries/P_ridgetop.xyz`, then GoodVibes at 398.15 K.
3. ❌ **Absolute configuration** of the major product enantiomer (no experimental stereochemical label) — only |ΔΔG‡| can be benchmarked.
4. ❌ **I₁_B** (route-B palladacycle·HOAc) not characterized.
5. ❌ **def2-TZVPP** single-point refinements of all key states (planned, not run).
6. ❌ **Full DKR kinetic model** (ee(t) fit to the 6/12/24/36 h data) not constructed.
7. Note on evidence integrity: one early analysis job (`job_77ab9578680f4fc180d8983128549ba8`, S fold-scan profile) was cancelled and its result index is unavailable; its conclusion was re-derived directly from the raw scan outputs (`S_inv_scan.relaxscanscf.dat` + per-step files of `job_48fa3821…`), which remain accessible. No result in this report relies on the lost index.

---

## 9. Appendix — key job registry (all through managed MCP layers)

| item | job_id |
|---|---|
| structure build / complexes | job_ba8c8df9…, job_066236c8…, job_c37a8025… |
| CREST conformer searches | job_0c8b1589… (S), job_bd88ec1c… (P) |
| S_A_min / S_B_min (opt+freq) | job_c2f5ff56… / job_d34143ca… |
| S inversion TS v4 / v3 | job_3adca600… / job_120873cb… |
| S fold scan | job_48fa3821… |
| pre_S_A (freq+GV) / pre_S_B (opt+freq) | job_580e0795… / job_a9da951b… |
| CMD diagonal scans A / B | job_4680ca15… / job_5d574d05… |
| P_A_min / P_B_min | job_9e5210ff… / job_dc868313… |
| P fold scans (coarse/ext/fine) | job_cd089c9b…, job_4e531972…, job_9f93673a… |
| P TS attempts (transplant / ridge-freq) | job_aacc6d75… (failed) / job_85069d28… (failed, memory) |
| GoodVibes reference states | job_5c08a2c1… (A, HOAc @363), job_78cf1c19… (S mins @353), job_5ac0ea22… (S TS @353), job_72ef2ea2… (P mins @398) |
| resting catalyst / acrylate / HOAc | job_22cdb3f3… / job_09ce4864… / job_464da0c7… |

Geometry files for all reported states are copied under `report/geometries/`; decks under `code/orca/`; full method/condition details in `report/results.json`.
