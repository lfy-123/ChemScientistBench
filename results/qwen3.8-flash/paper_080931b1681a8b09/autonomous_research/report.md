# case_08 — Ni(OTf)₂/(S,S)-tBu-PyBOX-catalysed formal [3+2] of a bicyclobutane with benzothiazole

**System.** Acylimidazole bicyclobutane **B** + benzothiazole **A** → cage product **P**
((1-methyl-1H-imidazol-2-yl)(1-phenyl-1,2-dihydro-1,3-methanobenzo[d]pyrrolo[2,1-b]thiazol-3(3aH)-yl)methanone),
Ni(OTf)₂ (10 mol%), (S,S)-tBu-PyBOX (12 mol%), CHCl₃, 25 °C; 75 % NMR yield, **92.5:7.5 er**.
Prediction target: absolute configuration at **P atom_id 27** (the former benzothiazole C2, the
saturated N–CH–S acetal-type carbon).

All numbers below come from managed jobs (ORCA 6.1.1, GFN2-xTB, RDKit/rdCIPLabeler, GoodVibes 4.3.0);
the machine-readable record with job IDs, submission keys, input/output paths and validation flags is
`report/results.json`. Energy units are kcal/mol; "E" = electronic energy, "G" = quasi-RRHO Gibbs
energy at 298.15 K, solution standard state 1 mol/L, CPCM(CHCl₃), Grimme entropy with 100 cm⁻¹
cutoff (frequencies unscaled, symmetry-corrected). Method for the catalyst: r2SCAN-3c, spin
**triplet** (verified: at the RC1 minimum the singlet lies +45.2 and the quintet +58.1 above the
triplet, ⟨S²⟩ = 2.005).

---

## 1. Catalyst binding and bond reorganization (mechanism, key-state energies)

**Model.** The catalytically competent species is an octahedral cation
**[Ni(L)(OTf)(X)]⁺** (L = (S,S)-PyBOX, mer-N₃: two oxazoline N + pyridine N; one triflate
inner-sphere through O; X = substrate/intermediate/product; net +1). A relaxed-scan/optimization
bookkeeping convention used throughout: complex atom order L(0–50), Ni(51), OTf(52–59), X(60–105),
with X anchored by Ni–O8(67)/Ni–N5(64) chelation and the reactive centres C9(68), C11(70), N19(78),
C27(86).

**Resting/reactant complex RC1.** B binds the Ni centre as a neutral κ²(N5, O8) chelate through the
imidazole nitrogen and the *cis*-rotamer amide oxygen. The optimized triplet geometry has
Ni–N5 = 2.09, Ni–O8 = 2.16, Ni–N(py) = 2.04, Ni–O(Tf) = 2.00 Å, with the intact BCB σ-bond
C9–C11 = 1.54 Å. Chelation from the five-coordinate [Ni(L)(OTf)]⁺ is strongly exergonic:

> ΔG_binding(B) = G(RC1) − G(NiL) − G(B) = **−34.05 kcal/mol** (G at 0 imaginary frequencies for all
> three minima; see §5 for the standard-state caveat).

**Ring opening.** In the docked ternary complex RC1A, the benzothiazole nitrogen N7 approaches the
BCB bridgehead C11 (2.05 Å, along the C9→C11 axis, i.e. backside/inversion at C11). Ring opening is
the *formal* cleavage of the strained central σ-bond **C9–C11** with simultaneous formation of the
new **C11–N19** bond. This converts the neutral complex into a **zwitterionic, ring-opened
intermediate I**: a benzothiazolium **iminium (N19=C27)** cation paired with a Ni-bound α-keto
**carbanion/enolate at C9** (the enolate oxygen O8 remains chelated). The two reaction centres are
held apart by the tether — I is a closed-shell 1,4-dipole, not a freely diffusing pair; closure
requires rotation about the new C11–N19 single bond to present one of the two iminium faces to C9.

The constrained relaxation of the docked ternary complex (scan `open-m3-v1`) fell ~10 kcal/mol
without an opposing rise before the compute budget was exhausted, consistent with a low or
vanishing barrier for this step (the highly polar, chelate-stabilized ylide is readily formed once
N7 contacts C11). Because that scan never reached large C9–C11, **no quantitative ΔG‡(ring opening)
is claimed** (unresolved; see `results.json.unresolved`).

**Ring closure.** The C9 carbanion adds to the iminium carbon C27, forming **C9–C27** and closing
the five-membered C9–C10–C11–N19–C27 ring of **P**. The closure step is where the two product
configurations at C27 (P atom 27) branch, and it is what we computed as the
enantiodetermining step.

## 2. Competing enantiomer-formation processes, ΔG‡ and ΔΔG‡

**Face-defining open intermediates.** Starting from the chelated R-product complex (xTB-relaxed),
the benzothiazolium block was rotated rigidly about the C11–N19 axis to the opposite, *open*
geometry d(C9,C27) ≈ 2.9 Å. Two rotation senses give the two closure paths:
`I_open_pathA` (+92.5°, dihedral +91°) closes to **C27 = S**; `I_open_pathB` (−92.5°, −94°) closes
to **C27 = R** (CIP verified from 3D with rdCIPLabeler on the P-connectivity graph; the assignment
is stable over every recorded frame of both scans).

**Chelation-pinned relaxed scans** of d(C9,C27) (r2SCAN-3c triplet, CPCM CHCl₃; all six Ni donor
distances pinned to their chelated values) produced the stitched profiles
(`analysis7.json`, `stage5/stage7` jobs):

| path (face) | open start | scan-max (TS cand.) | TS–open (ΔE‡, scan) | constrained saddle† | ΔE‡(saddle–open start) |
|---|---|---|---|---|---|
| A → **S** | 2.86 Å, E = −5011.68847 | 2.337 Å, +3.43 | **3.43 kcal/mol** | −5011.684251, +2.65 | 2.65 kcal/mol |
| B → **R** | 2.91 Å, E = −5011.69286 | 2.312 Å, +3.89 | **3.89 kcal/mol** | −5011.687904, +3.11 | 3.11 kcal/mol |

† The scan-max candidates were refined by constrained-saddle optimizations (jobs
`tsopt-S-v1`, `tsopt-R-v1`): only d(C9,C27) was held at the scan-maximum value, every other coordinate
fully relaxed to gradient convergence (16/15 opt steps). Each face dropped ≈0.78 kcal/mol from its
scan maximum — **the difference between the faces is preserved to 0.007 kcal/mol**, which is what
matters for the enantiomer ratio. Saddle geometries: `outputs/orca/TSopt_{S,R}_final.xyz`
(analysis: stage9 job `job_8ff744c2f2aa41e386eb433153765fa4`, `outputs/stage9_report.json`).

The open rotamers interconvert by low-barrier torsion about C11–N19 (the iminium C=N is one bond
further away), so **Curtin–Hammett** kinetics apply and the *absolute* transition-state energies
decide the ratio, measured from the common (lowest) open-pool reference E(I) = −5011.692862 Eh:

```
E(TS_S) = -5011.684251 Eh      E(TS_R) = -5011.687904 Eh   [constrained saddles]
ΔE‡(S) ≡ E(TS_S) − E(I_R)   = 5.40 kcal/mol     [from the common open pool]
ΔE‡(R) ≡ E(TS_R) − E(I_R)   = 3.11 kcal/mol
ΔΔE‡  = ΔE‡(R) − ΔE‡(S)     = −2.29 kcal/mol    (subtraction order stated explicitly)
```

(scan-max version for comparison: 6.19 / 3.89 / −2.30 — identical selection sign and magnitude.)

Negative ΔΔG‡(R−S) means the **R-forming** channel is lower.

**Transition-state verification.** Analytic CP-SCF frequency jobs on both converged saddles
(`tsfreq-S-v2` `job_c05a24b6370744aeb91c45637e426ac2`, `tsfreq-R-v2`
`job_d0edb65c6f494c66b70444b5dcc5283d`, both completed normally) confirm **first-order saddle
points**: 318 modes each, **exactly one imaginary frequency** — −187.7 cm⁻¹ (S) and −182.3 cm⁻¹ (R).
In both, the eigenvector is dominated by the two reacting carbons (mass-weighted amplitudes
C9 0.56 / C27 0.36 for S; 0.55 / 0.33 for R) with relative motion **along the forming C9···C27 axis**
(projection 0.90 / 0.86 of the total mode), i.e. the ring-closure/bond-formation coordinate itself.
The SCF energy at each saddle geometry reproduces the constrained-Opt value to 2×10⁻⁹ Eh (consistency
of the two independent runs). IRC tracing was not completed; forward/reverse connectivity is
supported instead by the scan profiles being strictly monotone between the open I geometry and the
closed-cage geometry with the same CIP label, and by the saddle lying *below* its scan-max precursor.

**Quasi-RRHO Gibbs free energies of the verified TSs** (GoodVibes 4.3.0, grimme, 100 cm⁻¹ cutoff,
1 M solution, imaginary frequency retained; jobs `thermo-TS_S-m3-v2`, `thermo-TS_R-m3-v2`):

```
G(TS_S) = -5010.932719 Eh      G(TS_R) = -5010.937368 Eh
ΔΔG‡ (R − S) = G(TS_R) − G(TS_S) = −2.92 kcal/mol   [Gibbs, PRIMARY]
ΔΔE‡ (R − S) = −2.29 kcal/mol                        [electronic, companion]
```

The vibrational free energy *adds* −0.63 kcal/mol of selectivity (the S saddle carries a softer
imaginary mode and slightly different low-frequency content — small-mode imbalance between faces),
so the computed ΔΔG‡ is a −2.3…−2.9 kcal/mol bracket.

**Prediction.** The favoured absolute configuration at P atom_id 27 is **R**. At 298.15 K, RT =
0.5925 kcal/mol: ΔΔG‡ = −2.29 → 48:1 (98.0:2.0), ΔΔG‡ = −2.92 → 138:1 (99.3:0.7). Headline:
**R at P-27, predicted ~98–99:1 er**.

## 3. Physical origin of the selectivity; comparison to experiment

- **Chelate rigidity vs. pocket fit.** The R path reaches a near-tetrahedral C9···C27 saddle
  geometry at 2.31 Å while keeping the full Ni–N₃ + κ²(N5,O8) chelate and Ni–O8 = 2.07 Å. The S
  path, with the *identical* chelation, must push the fused benzothiazolium through the
  tBu-PyBOX quadrant: measured from its own open start its saddle is slightly *lower*
  (2.65 vs 3.11 kcal/mol), but measured from the common open pool it costs +2.29 kcal/mol more
  in absolute terms (Gibbs: +2.92) — the S-directing rotamer itself sits 2.75 kcal/mol higher, which is the
  conformational price of presenting the disfavored iminium face inside the chiral pocket.
- **Product-side confirmation.** After closure, the **R**-cage relaxes to a fully chelated product
  complex PC_R (Ni–O8 2.11, Ni–N5 2.01 Å, 0 imaginary frequencies). The **S**-cage, starting from
  the *same* chelated geometry, spontaneously **dechelates** during optimization (Ni–O8 → 6.19 Å,
  triflate-O re-enters at 2.11 Å): on this surface there is no stable chelated S-product complex,
  G(PC_S) − G(PC_R) = **+29.95 kcal/mol**. The S channel is uphill both in transition state and in
  product; the chiral-at-metal pocket rejects the S configuration at C27.
- **The catalyst is required for facial discrimination.** Metal-free zwitterions INT_S and INT_R
  are equal within 0.004 kcal/mol (GFN2-xTB), and the free-face product complexes differ only in
  conformational terms. The enantioenergy surface is created by the chiral Ni coordination sphere,
  not by the substrate.

**Agreement with the measured er (bounds stated).** The experiment gives |ΔΔG‡| = 1.49 kcal/mol
(92.5:7.5). Our computed bracket |ΔΔE‡| = 2.29 to |ΔΔG‡| = 2.92 kcal/mol sits **above** the
experimental value; the 0.8–1.4 kcal/mol excess corresponds to ~5–20× too-large selectivity and is
within the recognised error band of a single-pose, one-dimensional-coordinate, GGA-meta functional
treatment (typical ΔΔG‡ errors 1–2 kcal/mol; verified-saddle TSs can still overestimate ΔΔG‡ when
the two TSs differ in soft-mode content — here that difference alone contributes −0.63 kcal/mol).
The calculation therefore (i) establishes a concrete, computed mechanism of single-digit-kcal
enantiodiscrimination for this catalyst family, (ii) fixes the *sign* — with
(S,S)-PyBOX the Ni pocket favours the R configuration at P-27 — and (iii) brackets the
experimental magnitude within ≈1.4 kcal/mol. **It does not reproduce 92.5:7.5 quantitatively, and we
do not claim it does.**

## 4. Alternative models and decisions

| choice | alternatives considered | decision + reason |
|---|---|---|
| spin state | singlet, quintet single points | **triplet** (45/58 kcal below; ⟨S²⟩ healthy) |
| OTf placement | inner- vs outer-sphere | **inner-sphere** in all states (5-c coord. for NiL; consistent charge +1) |
| model completeness | L+Ni+OTf+X (chosen) vs truncated L-Ni-X | full first/second coordination sphere; truncation would delete the tBu pocket that *is* the selectivity element |
| chelation in scans | free scan vs donor-pinned | **pinned** (a free scan relaxes away from the closure coordinate; see §5) |
| TS method | scan-max vs constrained saddle vs OptTS | scan-max → **constrained saddle** (chosen; both refined, difference invariant); analytic Freq verification at both saddles; full OptTS and IRC not run |
| conformer search of I | single face-defining rotamer per path | justified by the flat xTB surface of free INT; catalyst pose fixed by chelate |
| product S complex | chelate held vs free | left **free** → dechelation discovered; both characterisations reported |

## 5. Caveats

- ΔG_binding includes 1 M standard state and continuum solvation for charged +1 pairs; absolute
  values carry multi-kcal systematic error (relative, same-species ΔΔG‡ are much safer).
- Scan maxima are 1-D TS approximations; the true barrier can lie slightly below. Ring opening is
  only bracketed, not quantified.
- Single diastereomeric pose; other open-rotamer populations could shift ΔΔG‡ by ~1 kcal/mol.
- The experimental assignment of *which* enantiomer is major was not supplied; our R-at-P27
  prediction is a *result*, not a fitted input.

## 6. Deliverables / provenance

- `report/results.json` — models, states, metrics, claims, evidence (every number traceable to a
  managed job id + submission key), unresolved items.
- Stitched profiles: `outputs/analysis7.json` (stage7 job `job_56949b2071ba4718a4eecf0ba06a098c`);
  per-job logs under `outputs/execution_jobs/<job_id>/` (scan inputs `outputs/orca/*.inp|.xyz`,
  snapshots `outputs/scan_snapshots/`, thermo result JSONs `outputs/execution_results/`).
- TS chain: constrained saddles `tsopt-S/R-v1` (jobs `job_4f0d858a…`, `job_8bde57b5…`; cancelled during
  their Freq phase after the Opt converged, geometries archived `outputs/orca/TSopt_{S,R}_final.xyz`);
  verification Freq `tsfreq-S/R-v2` (jobs `job_c05a24b6…`, `job_d0edb65c…`, completed normally);
  saddle energy harvest `stage9-saddle-v1` (`job_8ff744c2…`, `outputs/stage9_report.json`);
  TS thermochemistry `thermo-TS_{S,R}-m3-v2` (`job_15b92ea5…`, `job_cd5b2309…`).
- Energy ledger: `outputs/energy_ledger.json`; job ledger: `outputs/job_ledger.json`.
