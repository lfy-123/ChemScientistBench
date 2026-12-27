# Explanation of the Ir(III)-catalysed annulation to an (M)-diaza[6]helicene

**System.** 3-(Phenanthren-4-yl)-1*H*-indazole + diphenylacetylene, Cp′Ir(III) catalyst
(Cp′ = 1-*tert*-butyl-2,3,4,5-tetramethylcyclopentadienyl), AgOTf/H2O, CH2Cl2, 323.15 K.
Given isolated-product facts: 82 % yield, 91 % ee, M helicity of
(M)-5,6-diphenylindazolo[3,2-a]naphtho[2,1-h]isoquinoline (C35H22N2).

**Model and conventions (stated once).** All species are neutral closed-shell singlets
(charge 0, multiplicity 1) — justified for d6 Ir(III) and d8 Ir(I) piano-stool
complexes. Method: GFN2-xTB (xtb 6.7.1) with ALPB(ch2cl2); geometries and Hessians
tight; absolute G(323.15 K) = E(–ohess) + `xtb thermo` RRHO correction (the submodule
prints the RRHO *contribution* with E = 0, so the electronic energy is added
explicitly). **Local pair** = G(product) − G(reactant) with identical atom sets and
index convention; **barriers** = path interior maximum above the reactant minimum
(explicitly upper bounds: every saddle image re-optimized to 0 imaginary modes; see
TS-evidence section). Unit: kcal/mol (1 Eh = 627.5095 kcal/mol). Everything runs
through managed jobs; native evidence stays in `outputs/execution_jobs/`.

---

## Result 1 — Connected energetics and molecular account of skeleton formation

The graph map (`outputs/stage1b_map.json`) pins the two new bonds: **Cbay–Ca** (C–C)
and **N2–Cb** (C–N), with helicity decided by which phenanthrene bay C–H is activated
(proM vs proP fold). The cycle on each fold:

| stage | species (L = chiral ligand manifold) | native bond evidence |
|---|---|---|
| pre-CMD | A_L (Ir–OH, κN arm closed, bay-H intact) | H_bay···O 1.19 Å contact |
| H transfer | AT_L (bay-H now on hydroxo O) | O–H 0.96 Å in IRC/AT endpoints |
| after CMD + H2O loss | B_L (Ir–Cbay) | **Ir–Cbay 2.095 Å** |
| alkyne complex, arm off | C (η2-alkyne) | Cbay···Ca 6.57 Å |
| insertion plateau | CT | Cbay···Ca 3.08 Å, one 8.9 cm⁻¹ inverted mode (shallow) |
| Ir-vinyl | D / E_L (arm re-closed) | **Cbay–Ca 1.488 Å** formed |
| after C–N reductive elimination | RT_L (Ir(I)) | **N2–Cb 1.456 Å** formed; no Ir–C(vinyl) left |
| released product | HELI (C35H22N2) + S1_L | helical arc descriptor below |

Energetics (323.15 K, local pairs, `outputs/stage9.json`): CMD H-transfer step
ΔG = −34.6; insertion plateau ΔG(CT−C) = −23.3 (to vinyl D: −24.4); reductive
elimination ΔG(RT−E) = −27.9. Every product-forming stage is downhill on this
surface; the *rates* are bounded by CMD (Result 4). The three bond-forming events
(C–H → C–C → C–N) build the indazolo-naphtho-isoquinoline belt, and the C–N closure
simultaneously reduces Ir(III)→Ir(I) and locks the helical arc.

**Model boundary.** Precursor activation (AgOTf/triflate exchange), catalyst
regeneration/oxidant chemistry, generality and photophysics are out of scope and were
not computed. The full dehydrogenation SUB+ALK → HELI+H2 is +92.3 kcal/mol at this
level — the *net* reaction needs the experimental oxidant; only the product-forming
core modeled here is downhill.

## Result 2 — Ligand effect on activation difficulty (controlled ligand-free comparison)

The chiral ligand is modelled bound through its hemilabile nitrile arm (L manifold);
the control is the otherwise-identical aquo/hydroxo-only manifold (W), same level of
theory, same reference convention (interior NEB maximum above the A minimum; both
path endpoints are native minima with matching formulas/index sets):

- ΔG‡(CMD, ligated) = **12.4 kcal/mol** (`nebCMDA-AT_L_proM-v1`; 1-D scan bracket 39.7)
- ΔG‡(CMD, ligand-free) = **28.0 kcal/mol** (`nebCMDA-AT_W_proM-v1`; scan bracket 56.8)
- ΔΔG‡ = **15.6 kcal/mol in favour of the ligated pathway**

Molecularly: the κN arm keeps Ir electron-poor and pre-folds the substrate so the bay
C–H sits 1.19 Å from the hydroxo O in A_L; the naked aquo complex pays the
arm-equivalent desolvation/entropic cost — its H-transfer step is uphill (+7.0 vs
−34.6 kcal/mol) and its CMD barrier roughly 15 kcal/mol higher. Both numbers are
explicit **upper bounds** (see TS-evidence honesty note below), but they are computed
under one identical convention, so the comparison is like-for-like.

## Result 3 — Why M helicity (competing fold free energies + stereochemical model)

The two folds (bay-face choices) compete first at insertion:

| quantity (323.15 K, local pairs) | proM (→ M-arc) | proP (→ P-arc) |
|---|---|---|
| ΔG(CT − C) | **−23.3** | **+46.1** |
| ΔG(D − C) | −24.4 | +105.6 |
| fold gap at E_L (arm-closed Ir-vinyl) | — | +17.8 (proP higher) |

So the M-setting face is selected *kinetically at the insertion stage* — the binaphthyl
backbone of the (Rₐ)-configured ligand (sign fixed by u·(v×w)>0 in
`data/identities.json`) blankets one quadrant of the piano stool, and only the bay face
that coils into the M arc reaches the alkyne without bay↔naphthyl clashes; the rival
fold must cross a plateau 46 kcal/mol above its own complex (and its product-side
species D_proP keeps a native imaginary mode). The choice is sealed by the C–N
reductive elimination (N2–Cb = 1.456 Å) after which the backbone is a closed
helicene. Helicity descriptors on native geometries (`outputs/heliclean_report.json`):
signed ring-arc twist −88.3° (M-fold fragment) vs +103.3°/+131.6° (P-fold fragments);
the relaxed mirror of HELI_proP returns its parent energy exactly (−91.919088 Eh),
verifying the pair are genuine helical anti-podes.

**Honest magnitude statement.** 91 % ee at 323.15 K corresponds to only
ΔΔG‡ = 1.49 kcal/mol; the computed fold gaps are tens of kcal/mol. They therefore
establish the *direction* (M) robustly but are not an ee prediction — GFN2-xTB
over-steepens these steric differentials, and no two-TS Curtin–Hammett fit was
attempted. Also flagged: neither relaxed released product passes an exact VF2 match
against the supplied product bond graph (bond-perception tolerance + one extra sp3
C–C link in the M candidate), so skeleton identity is carried by the metal-bound
bond-forming distances above rather than by the final free-product graph.

## Result 4 — Most difficult tested transformation vs the helicity-setting stage

On one convention (interior-path-maximum brackets, electronic scale, `outputs/stage9.json`,
E7): the **initial CMD C–H activation is the hardest tested product-forming step**
(12.4 kcal/mol on the productive ligated manifold; 39.7 scan bracket). The
helicity-setting stages are the easiest: the insertion plateau lies 23.3 kcal/mol
*below* its alkyne-complex reactant (worst scan bracket 37.3), and reductive
elimination on the productive fold is 27.9 kcal/mol downhill (8.6 kcal/mol relaxed-scan
bracket measured on the opposite fold). So **no, the kinetic bottleneck does not
coincide with the helicity-defining stage** — the ligand lowers the bottleneck step
while the selectivity is decided at a later, intrinsically easier stage. In the
ligand-free control the bottleneck remains CMD but 15.6 kcal/mol harder, which is
also why the ligand is needed at all.

## TS/connectivity evidence — exactly what was and was not achieved

- **Was achieved:** native Hessian classification of all 31 minima (+ imaginary-mode
counts from SETUP/inverting-freq lines); completed IRCs from CT_proM and AT_W_proP;
relaxed scans with interior behaviour for RE; NEB bands with SCC-clean images for
both CMD manifolds; saddle-image re-optimizations with full Hessians.
- **Was not achieved:** no step has a *located saddle with verified two-minimum IRC
connectivity*: both IRCs end inside their own shallow plateau (Cbay–Ca unchanged at
3.08 Å), the D_proP IRC stalled on xTB SCC non-convergence, and every NEB interior
maximum re-optimized to 0 imaginary frequencies. Consequently all barriers are
labelled upper bounds in the evidence records, and no imaginary-frequency claim is
made for any quoted TS. Long 152-atom RE/growing-string searches failed the same way
(SCC crash logs kept in `outputs/execution_jobs/`).

## Resource use (actual)

175 managed jobs (`outputs/final_job_ledger.json`): 109 success, 20 partial_success,
44 failed (mostly pysisyphus SCC/optimizer crashes and two NEB-input-type rejections,
each documented with logs), 2 invalid_request; ≈1.72 × 10⁵ CPU core-seconds total
within the 48-core / 200 GB budget; largest single wall-times ~45 min (NEB/IRC).
No data under `data/` was modified.

## Files

Machine-readable claims, quantities, definitions and artifact links:
`report/results.json`. Full artifact map: `research/index.md`. Key tables:
`outputs/G323_master.json`, `outputs/freq_class.json`, `outputs/stage9.json`,
`outputs/nebCMDA_profiles.json`, `outputs/saddle_freq.json`,
`outputs/heliclean_report.json`, `outputs/connectivity_qc.json`.
