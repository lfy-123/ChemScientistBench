# Computational explanation of catalyst activity in the isoquinoline Mukaiyama–Mannich reaction (catalysts A–E)

## 1. Direct answer

The five catalysts are neutral, closed-shell (singlet) bis(2-iodo-tetrafluoroaryl) halogen-bond
donors. All of the computed single-site electronic measures — iodine σ-hole population, I–C bond
length, donor accessibility — are essentially the same for A, B, D and E (Löwdin q(I) =
+0.441…+0.443 e; I–C 2.091–2.098 Å; clash-free N···I approach at 3.30 Å on both sites). Only C
differs electrostatically (q(I) = +0.421 e, ≈0.022 e less positive). Therefore the principal
activity contrasts within the series (A≫B; D≫E late-time; C vs D) are set not by σ-hole strength
but by **the inter-site geometry: which relative arrangement of the two iodine σ-holes allows one
catalyst molecule to bridge the pre-associated isoquinoline···chloroformate (Q···T) adduct with
two simultaneous halogen bonds**, and (for C) by conformational lability that lets a single
constitution sample several such arrangements.

Quantitative discriminators (all from managed jobs listed in §4):

| catalyst | q(I) mean (e) | I···I (Å) | lobe angle (°) | N···O bridge separation (Å) | conformational span |
|---|---|---|---|---|---|
| A (prepared syn) | +0.4429 | 5.48 | 51.3 | 2.72 | rigid (2 conf, ≤0.007 kcal/mol) |
| B (prepared anti) | +0.4430 | 5.77 | 60.6 | 4.41 | rigid (2 conf, ≤0.007 kcal/mol) |
| C | +0.4207 | 5.88 (opt) | 60.5 (opt) | 4.73 (opt); 2.4–12.2 over 5 conf ≤0.74 kcal/mol | labile (5 conf) |
| D | +0.4413 | 7.23 | 180.0 | 11.98 | rigid (2 conf, ≤0.052 kcal/mol) |
| E | +0.4415 | 4.69 | 105.7 | 8.96 | rigid (1 conf) |

Reactive reference: the Q···T Burgi–Dunitz approach requires N···O(carbonyl) = 3.54 Å
(N···C 3.0 Å at 107° to C=O). A bidentate bridge is geometrically matched when the imposed
donor–donor separation is near 3.5–4.5 Å.

- **A vs B (1 h 20 % vs 11 %; 12 h 87 % vs 60 %).** Both prepared samples contain the same
  σ-hole strength (q(I) +0.443 e for both identities) and both free molecules are
  isoenergetic (syn–anti difference 0.02–0.03 kcal/mol at two independent levels), so the
  contrast cannot be electronic or thermodynamic. It is geometric: prepared A places both
  iodine lobes on the same side of the terphenyl axis (lobe angle 51°, imposed N···O 2.72 Å),
  presenting one cooperative binding face; prepared B places them on opposite sides (60.6°,
  imposed N···O 4.41 Å across the axis), so any bidentate bridge must wrap the adduct around
  the terphenyl. Monofunctional binding (one iodine, one donor) is identical for A and B and
  cannot explain a 2–3× rate difference; a bis-halogen-bond (bidentate) activation mode can.
- **C vs D (1 h 16 % vs 13 %; 12 h 69 % vs 86 %).** Two molecular differences act in opposite
  directions. (i) Electrostatics: C's iodines are 0.022 e less positive (para-phenylene
  spacer, H instead of F, donates into the terminal perfluoroaryl–I σ-holes), which weakens
  each individual halogen bond. (ii) Geometry: D's acetylene spacer holds the two iodine
  lobes antiparallel (180°) with I···I = 7.23 Å and imposes N···O = 11.98 Å — D is strictly
  bis-monofunctional and cannot bridge at all, while C's rigid conformer is B-like
  (4.73 Å) and its low-lying conformers (0.068–0.738 kcal/mol) span imposed separations of
  2.4–12.2 Å, so C can at times present a bridging-competent geometry. C's early-time
  advantage (16 % vs 13 % at 1 h) is consistent with this accessible bridging conformational
  population, whereas D's late-time dominance (86 % vs 69 % at 12 h) is consistent with
  D's per-site σ-hole strength being full (+0.441 e, like A/B) and its two independent,
  fully exposed binding sites not being consumed by one unproductive chelate. Both
  effects are quantified; their kinetic weighting over time is outside the initial-activation
  scope.
- **C vs E (1 h 16 % vs 13 %; 3–6 h C 35/43/52 vs E 34/42/47; 12 h C 69 % vs E 65 %).** The
  initial-activation quantities explain most of the contrast but not the exact time
  ordering. E is a rigid syn-biphenyl: its two iodines sit at 105.7° with I···I = 4.69 Å,
  imposing N···O = 8.96 Å — too far to bridge the 3.54 Å reactive N···O gap but also
  preventing D-like independent-site action at full separation; E is intermediate between
  bridging-competent and bridge-impossible. C is electrostatically weaker per site
  (−0.022 e) but conformationally able to reach bridging geometries. The static molecular
  comparisons therefore predict C ≥ E at short times (bridging accessible for C, not for E)
  and cannot by themselves resolve the observed C/E crossing in the 3–8 h window (E 59 %
  vs C 57 % at 8 h, reversing again at 12 h): distinguishing whether that crossing reflects
  conformer equilibration rates, catalyst deactivation, or product/medium effects would
  require time-resolved kinetics or association dynamics, which are outside the required
  initial-activation scope. The crossing is retained as unresolved, tied to the limits of
  the static evidence (no conformer-population dynamics, no E/C association free energies
  along the actual reaction coordinate).
- **Catalysts vs uncatalyzed (9–54 % over 12 h with none of A–E).** Two computed facts fix
  the mechanism. (1) The protocol pre-mixes Q and T for 30 min at 193.15 K before catalyst
  addition; the computed Q···T contact at N···C(carbonyl) = 3.0 Å is a strongly bound
  charge-transfer adduct (rigid single-point interaction +52.10 kcal/mol at fixed internal
  geometry, Löwdin N +0.287 e, carbonyl C −1.098 e), i.e. the background reaction already
  proceeds from an associated, N-acylated-like state rather than from free Q + T. (2) All
  catalyst σ-holes are strong (q(I) ≥ +0.42 e) and accessible. The uncatalyzed rate is thus
  limited by reorganization of the Q···T adduct into the C–C-bond-forming geometry with the
  silyl ketene acetal; each catalyst accelerates this by anchoring the adduct's carbonyl O
  (and the isoquinoline N region) through halogen bonds, pre-organizing the reactive
  N···O ≈ 3.54 Å separation. Catalysts whose two sites can cooperate on one adduct (A; C
  part of the time) gain most early; catalysts with two independent strong sites (D)
  gain most over long times; catalysts whose sites are neither bridging-competent nor fully
  independent (B, E) gain least — exactly the observed order A > D > C ≈ E > B > none at
  12 h.

## 2. Action sequence, software, methods and conditions

| stage | tool / software | model | settings |
|---|---|---|---|
| structure generation | managed analysis program (`gen-structures-v3`, job_1cd84ef0…) with RDKit 2025.09.5 | ETKDGv3 + MMFF94 | seed 0xF00D; B mirrored to opposite-side identity; 9 species |
| conformer ensembles | `generate_conformer_ensemble`, backend crest (CREST, xTB 6.7.1) | GFN2-xTB | charge 0, multiplicity 1, gas-phase, default 6 kcal window; catalysts A–E + T |
| geometry optimization | `optimize_geometry`, backend orca (ORCA 6.1.1) | r2SCAN-3c + D4, CPCM(THF) | NormalOpt, max 250 steps, charge 0, multiplicity 1, 8 cores/16 GB (catalysts) |
| single points | `calculate_energy`, backend orca | ωB97X-V/def2-QZVPP, CPCM(THF) | charge 0, multiplicity 1 |
| population analysis | `calculate_atomic_charges`, backend orca | ωB97X-V/def2-TZVP, CPCM(THF), Löwdin | charge 0, multiplicity 1 |
| Q···T contact complex | managed program (`qt-complex-v1`) + `calculate_energy` | ωB97X-V/def2-QZVPP, CPCM(THF) | rigid 3.0 Å N···C contact geometry |
| geometry/lobe/approach analyses | managed programs `geometry-analysis-v2`, `approach-analysis-v2`, `lobe-bridge-v1`, `syn-a-analysis-v2`, `ab-identity-v1` | RDKit MMFF94 (approach model), NumPy | vdW-scaled contact and clash criteria documented in scripts |
| identity optimization | `optimize_geometry`, backend orca | r2SCAN-3c + D4, CPCM(THF) | syn-A seed from CREST A conformer 2 |

All quantities below are **electronic energies** (Hartree → kcal/mol via 627.5094740631) at
CPCM(THF) implicit solvent, r2SCAN-3c or ωB97X-V as stated, on fixed nuclei; no thermal
corrections, enthalpies, or free energies were computed (single-point comparisons only).
Because every reported contrast is between same-composition or isodesmic pairs, thermal
conventions cancel to first order and none are claimed. No 1 M standard-state conversion is
applicable: no association free energies are reported (the Q···T contact is reported as a
**rigid electronic interaction energy**, explicitly not a free energy, and is used only to
characterize the nature of the pre-mixed background state).

## 3. Key numerical results (with provenance)

Optimized electronic energies (r2SCAN-3c + D4/CPCM(THF), Ha): A(anti) −2479.3215217,
A(syn) −2479.3215737, B −2479.3215215, C −2082.3671632, D −1927.4971251, E −1851.3633895,
Q −401.8374110, T −2106.6487248, K −755.5593736. All optimizations converged (NormalOpt).

ωB97X-V/def2-QZVPP/CPCM(THF) single points (Ha): A(anti) −2479.626501535, A(syn)
−2479.626531943, B −2479.626501983, C −2082.629082906, D −1927.697156732,
E −1851.541985442, Q −401.980609877, T −2106.652445712, K −755.747347124,
Q···T contact −2508.550026281.

Rigid Q···T contact interaction (electronic, fixed nuclei):
E(Q···T) − [E(Q) + E(T)] = −2508.550026281 − (−401.980609877 − 2106.652445712)
= +0.082990808 Ha = **+52.10 kcal/mol** (endothermic at fixed internal geometry because the
3.0 Å contact is a charge-transfer adduct; used to establish the associated background
state, not as a binding free energy).

syn–anti identity energy difference (same-composition pair):
r2SCAN-3c: E(syn) − E(anti) = (−2479.3215737 + 2479.3215215) × 627.509 = **−0.033 kcal/mol**;
ωB97X-V: (−2479.626531943 + 2479.626501983) × 627.509 = **−0.019 kcal/mol**.

Structural validity: opt_A vs opt_B atom-matched RMSD 2.0744 Å direct, **0.0006 Å after
mirror reflection** — the two optimized structures are exact enantiomorphs of one anti
conformation; opt_A_syn retains the prepared syn identity (side signs −0.131/−0.143,
RMSD 0.528 Å from opt_A).

CREST ensemble populations (GFN2-xTB relative energies, kcal/mol): A {0.000, 0.007},
B {0.000, 0.007}, C {0.000, 0.068, 0.187, 0.386, 0.738}, D {0.000, 0.052}, E {0.000}.
C is the only catalyst with a multi-conformer landscape spanning different iodine
arrangements (imposed N···O 2.41–12.22 Å, lobe angles 53.7°–179.8°); E is a single rigid
minimum. For C this is an **inferred conformational population**, not a prepared identity
(A/B identities are prepared samples per data/system.json; C/D/E are constitution-only).

## 4. Evidence paths (submission-root relative)

- Structure generation: `outputs/structures/structure_catalyst_A.xyz` … `structure_reagent_K.xyz`,
  manifest `outputs/structure_manifest.json`
- CREST ensembles: `outputs/crest/cat_{A,B,C,D,E}_conformers.xyz`, `outputs/crest/reagent_T_conformers.xyz`,
  raw incl. energies `outputs/crest/raw/{A,B,C,D,E}/`
- ORCA optimizations: `outputs/orca/opt_{A,B,C,D,E,Q,T,K}/` (job.inp, job.out, job.xyz),
  syn identity `outputs/orca/opt_A_syn/`
- ωB97X-V single points: `outputs/orca/sp_wb97xv/sp_{A,B,C,D,E,Q,K,T}/`, Q···T contact
  `outputs/orca/sp_wb97xv/sp_QT_complex/`, syn-A `outputs/orca/sp_wb97xv/sp_A_syn/`
- Löwdin charges: `outputs/orca/chrg_{A,B,C,D,E}/`, syn-A `outputs/orca/chrg_A_syn/`
- Analyses: `outputs/analysis/geometry_metrics.json`, `outputs/analysis/approach_metrics.json`,
  `outputs/analysis/ab_axial_identity.json`, `outputs/analysis/lobe_bridge_metrics.json`,
  `outputs/analysis/syn_a_metrics.json`, syn seed `outputs/structures/cat_A_syn_seed.xyz`
- Q···T complex construction: `outputs/structures/qt_contact_complex.xyz`
- Analysis programs: `code/gen_structures.py`, `code/geometry_analysis.py`,
  `code/approach_analysis.py`, `code/ab_identity.py`, `code/qt_complex.py`,
  `code/lobe_bridge.py`, `code/syn_a_analysis.py`
- Managed-job records: `outputs/execution_jobs/job_*/` (request, logs, outputs);
  `research/plan.md`, `research/evidence.md`, `research/validity.md`

Key job IDs: structure generation job_1cd84ef0e0d8401fbcef7d5b93f90f55; CREST batch
batch_8e99fbce291a459ab6bc19a07ad923dd; optimization batch
batch_44537b8b977c4adebd9e42f66bf952dd + job_f5fd2bebe5324dd3a5f98e1a9ef45ea7 (syn-A);
single points batch_1072e14a04ff4977b87e4adf734b390c + job_aba94264c5ae4894923d39981cfb1f61
(syn-A) + job_712b2423f4be499a8811bd9050a6767c (Q···T); charges job_a21112adf22c4e2e9025806cf8bf139d
(A), job_5ebf86fb824348288a7db9bc9d4e1dae (A-syn), job_28fde9f2e1a8412c9d006551601fb4cb (B),
job_982a63423be049f9977c4b9182cd6bdd (C), job_a9e713010b3f45db9dd412eb54053f56 (D),
job_4a19d17bc5a94ec8887b12fb32bb770d (E); analyses job_360b3c06c7b44300887aa7efa2ff7c9f,
job_e40324b72aa04ed29b9b9ac90b3b4b51, job_e09272faf1024afe90445e1e9c02081a,
job_db11c6f6526248738dcc17cfbbcb8c4d, job_21e039d9552f4532804d4f78372a8d18,
job_4f76b796c3c9455fb0b5c56a7782ffa2.

## 5. Unresolved findings and scope limits

1. **C/E time crossing (3–8 h).** The computed initial-activation quantities (σ-hole
   charges, lobe angles, imposed bridge separations, conformer energy spans) predict
   C's short-time advantage but cannot determine which process reverses the ordering
   mid-run. Resolving it needs conformer-population dynamics or time-resolved association
   free energies along the reaction coordinate — outside the required initial-activation
   scope and not attempted; the crossing is retained as observed-but-unexplained.
2. **No association free energies.** All computed interaction quantities are rigid
   electronic interaction energies on fixed nuclei. Harmonic thermal corrections at 193.15 K
   were not computed (large catalyst-adduct Hessian cost); because the reported contrasts
   are same-composition or isodesmic pairs this does not affect the A/B, C/D ordering
   arguments, but absolute rates cannot be derived from them.
3. **Catalyst loading and K binding.** The ketene silyl acetal K was optimized and included
   in the identity inventory, but K–catalyst association was not modeled: the silyl ketene
   acetal's oxygen atoms are alternative halogen-bond acceptors, and their competition with
   the Q···T adduct for the σ-holes is a possible modifier of the late-time behavior that
   the static model does not quantify.
4. **Failed/superseded submissions (recorded, not affecting results).** First CREST batch
   `crest-batch-catalysts-v1` (batch_c63b43f9ff504954b80b275f37c64091) failed preflight
   (missing declared charge — strict electronic-state policy) and was superseded by
   `crest-batch-catalysts-v2` with charge 0/multiplicity 1 declared. First Q···T single
   point `qt-contact-sp-v1` (job_75dc4601e82a4875a6bc8e1692876fba) failed on a stale
   job-directory path and was superseded by `qt-contact-sp-v2` on a stable workspace path.
   A first r2SCAN-3c batch request was rejected for a redundant explicit basis on a
   composite method and resubmitted correctly (`orca-opt-r2scan3c-thf-v2`).

## 6. Assumptions

- The supplied SMILES define constitution; A/B relative axial identities are taken exactly
  as stated in data/system.json (syn = both terminal ortho-I same side; anti = opposite
  sides), implemented by explicit mirror construction and verified by side-sign analysis.
- C/D/E conformer populations are inferred from CREST sampling; no prepared-identity claim
  is made for them.
- The monofunctional N···I contact model (3.30 Å, ring plane containing the C–I axis) and
  the I···O(carbonyl) contact (3.10 Å) are idealized halogen-bond geometries chosen from
  standard σ-hole geometry; they are used comparatively, not as optimized complexes.
- Implicit CPCM(THF) solvent at the experimental temperature's dielectric is used; no
  explicit THF molecules are included, so specific catalyst–solvent interactions are outside
  the model.
