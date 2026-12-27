# case_06 — Pd/L-pyroglutamate C–H olefination of an atropisomeric N-aryl substrate: two nitrogen configurations, productive CMD routes, and nitrogen/helix configurational stability

All numbers below are from calculations made in this run with ORCA 6.1.1 through the managed
execution interface. They are collected in `report/results.json` (metric ids are quoted in the
text). Nothing is taken from the source publication; the experimental values are the supplied
observations PI3–PI5.

---

## 1. What was computed, and with what

| Model | Composition | Medium | T / p |
|---|---|---|---|
| isolated S | C24H15F3N2, neutral singlet | CPCM acetonitrile | 353.15 K / 1 atm |
| isolated P | C31H25F3N2O2 (E alkene), neutral singlet | CPCM n-octane | 398.15 K / 1 atm |
| Pd model | Pd + S + pyroglutamate dianion, 59 atoms, neutral singlet | CPCM acetonitrile | 363.15 K / 1 atm |

Electronic structure: **B97-3c** (composite: def2-mTZVP basis, D3(BJ)+ABC dispersion, short-range
bond correction) with analytic SCF Hessians, `Opt`/`Freq`/`OptTS`/relaxed `Scan` in ORCA 6.1.1.
Solvation: CPCM with `smd false` and the named solvent. Standard state: ideal gas, 1 atm.
Gibbs energies are the ORCA `Final Gibbs free energy` values (harmonic RRHO with ORCA's
quasi-RRHO treatment of low frequencies). A **wB97X-D4/def2-TZVP** single point
(def2/J, RIJCOSX, matching CPCM solvent) was run on each key isolated geometry as an
independent check on the electronic-energy differences.

ΔG values use 627.509474 kcal mol⁻¹ per hartree; rate estimates use transition-state theory,
k = (k_BT/h)·exp(−ΔG/RT) with R = 0.0019872041 kcal mol⁻¹ K⁻¹ and RT = 0.7217 kcal mol⁻¹ at
363.15 K.

The Pd model is a **model**, not the catalyst: Pd(OAc)2, AgNO3, acetate, nitrate and the
C–H acid acceptor are omitted, and one Pd(II) centre carries one pyroglutamate dianion and one
neutral S. Only A-versus-B comparisons inside this model are meaningful. The
post-CMD protonation state of the ligand is not defined in this model, and no turnover is
modelled. These approximations are listed again in `models[*].approximations`.

---

## 2. The two nitrogen configurations of S (and of P)

Both configurations were built explicitly. Configuration B was generated as the exact x-mirror
image of A; a substrate-only superposition of the two optimised geometries gives an RMSD of
**0.000 Å** under an x-mirror and **3.94 Å** (S) / 3.47 Å (P) under any proper rotation, which
confirms that they are mirror images and not conformers.

Descriptor table (B97-3c minima, `outputs/descriptors.json`):

| state | N out-of-plane / Å | signed N volume / Å³ | biaryl twist D(C15–C16–C17–C18) |
|---|---|---|---|
| S config A | −0.218 | −0.183 | +41.2° |
| S config B | +0.218 | +0.183 | −41.2° |
| S planar N | 0.000 | 0.000 | +40.5° |
| P config A | +0.032 | +0.027 | +40.7° |
| P config B | −0.032 | −0.027 | −40.7° |
| P planar N | 0.000 | 0.000 | +40.6° |

Key observations:

* The azepine nitrogen **is pyramidal in S** (0.218 Å out of the C2–C8–C29 plane, 0.183 Å³ signed
  volume) but **almost planar in P** (0.032 Å, 0.027 Å³). The olefination that converts S into P
  therefore flattens the nitrogen.
* A and B differ in the sign of the N-pyramidalisation **and** the sign of the biaryl helix; the
  two descriptors are coupled by the ring fusion.
* The two configurations are exactly degenerate mirror minima:
  ΔG(B−A) = **−0.001 kcal mol⁻¹** for S (MeCN, 353.15 K) and **0.000 kcal mol⁻¹** for P
  (n-octane, 398.15 K) (`m_dG_S_A_minus_B`, `m_dG_P_A_minus_B`).
  The barrier-free degeneracy means the racemate is a 1:1 mixture of two equally stable
  enantiomeric conformers, as supplied.

Absolute energies (Eh) for reference:
S_A G = −1331.80881537, S_B G = −1331.80881635, S_planar G = −1331.80867800;
P_A G = −1754.71948989, P_B G = −1754.71948958, P_planar G = −1754.71766842.

---

## 3. The Pd-bound CMD route (results 1 and 2)

### 3.1 Building a chemically valid precursor

The starting geometry is a four-coordinate Pd(II) with a **six-membered palladacycle**
Pd–N3–C2–N1–C29–C28 (six atoms in the ring) and the pyroglutamate donors O45 (carboxylate) and
N53 (amide). Ring closure is the main geometric cost the substrate pays: in the isolated S
minimum |N3···C28| is 4.59 Å, whereas the optimised complexes hold it at 2.97–3.03 Å with an
N3–Pd–C28 bite angle of 90°, and the relaxed folding scan shows that compressing that distance
to only 3.45 Å already costs **7.26 kcal mol⁻¹** (`m_fold_cost`) and flips the sign of the N
pyramidalisation, so chelation and N inversion are mechanistically coupled.

The unconstrained optimisation behaved very differently for the two configurations:

* **B**: an intact palladacycle survives — Pd–N3 2.12, Pd–C28 2.03, Pd–O45 2.27,
  Pd–N53 2.01 Å, C28–H 1.09 Å, lactam N53–C51 1.35 Å (`preB_unc`, state `Pd_pre_B_unconstrained`).
* **A**: the complex rearranges — the aryl hydrogen migrates to the amide nitrogen (H44–N53
  1.02 Å), the pyridine detaches (Pd–N3 3.19 Å), and the lactam C51–N53 bond opens to 3.28 Å
  (`preA_unc`). Its Gibbs energy is 47.2 kcal mol⁻¹ **below** B, but it is not the same chemical
  state, so that number cannot be used as a competition energy.

To obtain a matched comparison, both configurations were then placed in the **same donor frame**
with the **same constraints** (C28–H 1.09 Å and Pd–N3 2.25 Å frozen), so that the only difference
is the handedness of the substrate:

* B: intact chelate, lactam closed, one clean minimum (`preB_match`,
  G = −1933.70808531 Eh).
* A: a substrate/ligand clash in the first frame was removed by rigidly rotating the
  pyroglutamate about the Pd–C28 axis; the resulting complex is intact
  (Pd–N3 2.25, Pd–C28 3.42, Pd–O45 2.02, Pd–N53 1.97 Å; lactam N53–C51 1.35 Å) but keeps one
  small imaginary mode (−19.4 cm⁻¹, ligand libration), so it is a constrained stationary point
  rather than a strict minimum (`preA_rot_match`, G = −1933.75377942 Eh).

All other attempts on A are retained as failures in `unresolved` (an independent docking that
opened the lactam; a Hydrogen placed on the amide N; an initial guess with a substrate H 0.77 Å
from Pd that ORCA rejected).

### 3.2 The CMD activation window

The reactive coordinate is the C28–H bond. For each configuration a **matched activation-window
point** was optimised with C28–H fixed at **1.600 Å**, Pd–N3 at **2.250 Å** and Pd–C28 at
**1.950 Å**, both in the same rotated, clash-free frame:

| | config A | config B |
|---|---|---|
| Pd–N3 / Å | 2.25 | 2.25 |
| Pd–C28 / Å | 1.95 | 1.95 |
| C28–H / Å | 1.600 | 1.600 |
| lactam N53–C51 / Å | 1.34 | 1.35 |
| imaginary mode / cm⁻¹ | −71.7 (H44 0.61, O45 0.40, O47 0.33) | −415.9 (98 % H44 along C–H) |
| G / Eh | −1933.70136440 | −1933.65706770 |

The imaginary mode in B is essentially pure C28–H motion, confirming that the scanned coordinate
is the reactive one. In A the same coordinate mixes with carboxylate libration.

**Barriers** (`m_dGdd_A`, `m_dGdd_B`, `m_ddG_local`):

* ΔG‡_A = G(window A) − G(precursor A) = **32.89 kcal mol⁻¹**
* ΔG‡_B = G(window B) − G(precursor B) = **32.01 kcal mol⁻¹**
* ΔΔG‡_local = ΔG‡_B − ΔG‡_A = **−0.88 kcal mol⁻¹**
* common-reference window separation: G(window B) − G(window A) = **+27.80 kcal mol⁻¹**
  (`m_dG_TS_common`)
* matched-precursor separation: G(precursor B) − G(precursor A) = **+28.67 kcal mol⁻¹**
  (`m_dG_precursor_offset`); 27.80 − 28.67 = −0.88, so the two routes are on one balanced
  reference: both profiles contain the identical 59-atom inventory (Pd + S + pyroglutamate²⁻),
  with no free co-fragments, so **no inventory offset is needed**.

**Both configurations therefore reach the CMD window over essentially the same barrier.** The
difference is under 1 kcal mol⁻¹, and it points the "wrong" way relative to 95 % ee: a 39:1
product ratio at 363.15 K needs 2.64 kcal mol⁻¹ (`m_required_ddG_for_95ee`), whereas
0.88 kcal mol⁻¹ corresponds to only 3.4:1, i.e. about 54 % ee (`m_ratio_from_ddG`).

**Caveat on the matching of the two precursors.** The two precursors are not perfectly matched.
In the B precursor Pd–C28 is already 2.03 Å (an agostic-type contact, Pd–H 2.45 Å), whereas in
the rotated-frame A precursor it is 3.42 Å (Pd–H 2.77 Å). Reaching the common window therefore
requires the A route to form the Pd–C bond over 1.47 Å while B contracts by only 0.08 Å. The
near-equality of the two window energies is partly a cancellation of that difference with the
different intrinsic stabilities of the two precursor conformers, and only the *precursor offset*
— not the near-equal ΔG‡ values — should be read as the model's selectivity statement.

**Where the discrimination actually sits in this model.** The matched precursors themselves differ
by 28.67 kcal mol⁻¹ (A lower). At 363.15 K that corresponds to an A:B population ratio of about
2 × 10¹⁷ (`m_population_A_over_B`). Because A and B are diastereomeric once the chiral
pyroglutamate is bound, a large offset is qualitatively expected; combined with the near-equal
local barriers, the model says that the *precursor* step, not C–H activation, distinguishes the two
configurations. This is the answer to "which productive step distinguishes them": in this model,
**precursor formation/diastereomeric selection**, with C–H activation following as a nearly
common step. The 28.7 kcal mol⁻¹ value is an upper bound — the A precursor is a constrained,
rotated-ligand structure, and the alternative independent docking gave a rearranged A complex
−47.2 kcal mol⁻¹ below B — so the robust statement is "large and A-favouring", not the number.

**Inventory and stoichiometry.** Both profiles are 59-atom, neutral, singlet Pd(L²⁻)(S) complexes:
Pd¹ + S¹ + pyroglutamate²⁻ = one neutral unit, and no free alkene, acetate, nitrate, proton or Ag⁺
appears in either profile, so the two A/B comparisons are internally balanced without any
free-fragment offset. The real catalytic cycle would additionally require alkene uptake,
acetate/nitrate/Ag⁺ spectators and a proton acceptor; those are outside this model and are the
reason the absolute barrier (≈32 kcal mol⁻¹) must not be compared with experimental rates.

**What these barriers are not.** They are activation-window points on a constrained C–H coordinate,
not located transition states: each carries an imaginary mode, and an `OptTS` search started from
the B window returned a structure with two imaginary modes (−415.9 and −853.1 cm⁻¹) rather than a
single C–H saddle (`tsB_attempt`). A parallel set of calculations in the original v5 frame, where
A's ligand was docked so that H44 ended up 1.04 Å from the amide N, gave −7.0 kcal mol⁻¹ for A and
32.0 for B; that A state is chemically wrong (the proton has already left the aryl carbon) and is
reported only as a failed construction.

---

## 4. Nitrogen inversion of isolated S (result 3) — MeCN, 353.15 K

The inversion coordinate is the pyramidalisation of N1, monitored by
D(C2–N1–C8–C29) and by the out-of-plane distance of N from the C2/C8/C29 plane.

* **Relaxed scan** of D(C2–N1–C8–C29) from −150° to −215° (14 points, all other coordinates
  relaxed, CPCM MeCN). After excluding the first point (which started from a different
  conformer and is 139.8 kcal mol⁻¹ higher — a starting-geometry artefact), **every point from
  −155° to −215° lies within 0.24 kcal mol⁻¹ of the minimum** (`m_scanS_rel_max`). The
  oop(N) descriptor varies smoothly from +0.224 Å through 0.000 Å at D = 180° to −0.264 Å,
  i.e. the scan crosses the planar nitrogen without a barrier.
* **Planar-N structure** (D = 180.0°, oop = 0.000 Å, taken from the scan):
  ΔG = **+0.086 kcal mol⁻¹** and ΔE = **+0.40 kcal mol⁻¹** relative to config A
  (`m_dG_inv_S`, `m_dE_inv_S`); the wB97X-D4/def2-TZVP electronic check gives **+0.58 kcal mol⁻¹**
  (`m_dG_inv_S_hybrid`).
* **Frequency check:** the planar structure has **no imaginary frequency** (lowest real mode
  12.8 cm⁻¹, versus 20.9 cm⁻¹ for the pyramidal minimum). It is therefore a *minimum*, not a
  saddle, at the B97-3c/CPCM level.
* **OptTS attempt:** started at the planar geometry, the saddle search returned to a pyramidal
  structure (oop −0.222 Å) with four imaginary modes (−30.8, −33.8, −14.0, −10.9 cm⁻¹) —
  no inversion saddle exists on this surface.

**Conclusion:** isolated S has **no resolution-limited nitrogen-inversion barrier** in MeCN at
353.15 K; the computed upper bound is 0.09 kcal mol⁻¹ (TST gives k ≈ 6.5 × 10¹² s⁻¹, a
sub-picosecond interconversion, `m_k_inv_S`). S cannot retain a nitrogen configuration on any
experimental timescale. This is the calculated counterpart of "recovered S ee = 0 %".

---

## 5. Nitrogen inversion of isolated P (result 4) — n-octane, 398.15 K

The same protocol, in the *separately specified* medium and temperature (these are **not**
interchangeable with the S conditions):

* **Relaxed scan** of D(C2–N1–C8–C38), −150° to −215° (14 points). The whole profile spans at
  most **1.17 kcal mol⁻¹** (`m_scanP_rel_max`); the shape is the same shallow double-well-free
  curve as for S.
* **Planar-N structure** (D = 180.0°, oop = 0.000 Å): one **imaginary frequency −7.88 cm⁻¹**,
  i.e. a genuine first-order saddle, ΔG = **+1.14 kcal mol⁻¹** and ΔE = **+0.02 kcal mol⁻¹**
  (`m_dG_inv_P`, `m_dE_inv_P`); the wB97X-D4 check gives **+0.06 kcal mol⁻¹**
  (`m_dG_inv_P_hybrid`).
* TST at 398.15 K gives k ≈ 2.0 × 10¹² s⁻¹ (`m_k_inv_P`), again sub-picosecond.

**S versus P, keeping the different media and temperatures separate:** both nitrogens are
effectively barrier-free, with P's barrier (≈1.1 kcal mol⁻¹, saddle confirmed) marginally larger
than S's (≤0.09 kcal mol⁻¹, no saddle found). The structural reason is that **S's nitrogen is
pyramidal (0.218 Å) while P's is nearly planar (0.032 Å)**: in P the nitrogen is no longer a
configurationally meaningful centre, so any stereochemical memory must reside in the biaryl helix.

**Helix checks (partial).** Constrained one-dimensional scans of D(C15–C16–C17–C18):
at zero twist the energy is **8.52 kcal mol⁻¹** for both S and P; forcing the twist through to
−41.2° (S) or −40.7° (P) reaches **27.0** and **26.5 kcal mol⁻¹** (`m_helix_S_planar`,
`m_helix_S_reversed`, `m_helix_P_planar`, `m_helix_P_reversed`). These are constrained-path upper
bounds, not saddle heights: the low 8.5 kcal mol⁻¹ at zero twist suggests a lower concerted
pathway exists, so the helix-inversion barrier was **not** determined.

---

## 6. How far these results explain the observations (result 5)

Observations (PI3–PI5): 82 % yield, 95 % ee for P; recovered S ee 0 % at 6/12/24/36 h; isolated P
kept 95/94/92/87 % ee after 2 h at 100/110/120/130 °C in MeCN.

**(i) The substrate cannot carry configuration — supported.** S's nitrogen inverts with ≤0.1
kcal mol⁻¹ in MeCN at 353 K (§4). Free S is therefore always racemic, whatever the catalyst does,
which is exactly what "recovered S ee = 0 % at every time point" reports. The 95 % ee of P
cannot come from kinetic resolution of a configurationally stable substrate; it must come from
the catalyst selecting one configuration in the productive step (Curtin–Hammett limit).

**(ii) The productive step that distinguishes the configurations — partially supported, with a
different answer than "C–H activation".** With matched constraints the two CMD barriers differ by
only 0.9 kcal mol⁻¹, far too little for 39:1 (`m_ratio_from_ddG` versus
`m_required_ddG_for_95ee`). The computed discrimination in this model is carried by the
**diastereomeric precursor offset** (28.7 kcal mol⁻¹ A-favouring, §3.2), which is large enough to
give essentially complete selectivity. So the model says: the configurations are distinguished as
the Pd–substrate *diastereomers* form, and the C–H activation itself is nearly
configuration-blind. This is a mechanistic statement about the model, not an exact ee: the
precursor energy is construction-limited, the A/B labels were not mapped onto the product's
absolute configuration, and the steps after CMD (alkene insertion, β-H elimination, hydrogen
transfer to the ligand) were not computed.

**(iii) Configurational persistence of P — not explained.** If P's configuration lives in the
helix, its erosion from 95 to 87 % ee in 2 h at 403 K corresponds to an apparent barrier of about
**33 kcal mol⁻¹** (`m_dG_apparent_P_erosion`). The computed candidates are far below that: N
inversion is ~1 kcal mol⁻¹, and the constrained helix path is only 8.5 kcal mol⁻¹ at zero twist
(26.5 kcal mol⁻¹ at fixed −40°). Either a lower concerted helix-inversion path exists (which the
one-dimensional scans cannot rule out but also do not locate), or the retention involves
environment effects (solvent, aggregation, the solid/isolated-product state) not present in an
isolated-molecule implicit-solvent model. **The calculations do not reproduce the measured P
retention.**

**What is and is not claimed.** Free-energy differences at one temperature in one implicit
solvent; two constrained activation-window points on a defined C–H coordinate; an inversion
analysis that resolves only "barrier-free" versus "about 1 kcal mol⁻¹". No rate law, no exact ee,
no same-condition S/P rate ordering (the S and P calculations use different solvents and
temperatures and must not be merged), and no complete dynamic-kinetic-resolution model.

---

## 7. Action sequence and provenance

Every calculation was run as a managed job (native ORCA through `submit_native_job`), with the
stdout, input deck and geometry archived under `outputs/final2/<tag>/` and
`outputs/geom/`. The evidence table in `report/results.json` gives, for each evidence id, the
native input path, the stdout path, the calculation type, the full settings and the validation
record (normal termination, SCF convergence, optimisation convergence, number of vibrational
modes, imaginary frequencies).

Sequence (only successful, retained calculations):

1. `build_isolated.py` — RDKit ETKDGv3/MMFF94s conformers of S, P, the ligand states, the alkene
   and the solvents; B mirrored from A.
2. `S_A`, `S_B`, `P_A`, `P_B` — B97-3c Opt+Freq minima in the specified media/temperatures.
3. `scanS`, `scanP` — relaxed N-inversion dihedral scans (14 points each).
4. `S_planar`, `P_planar` — B97-3c Freq at the planar-N geometries; `S_OptTS` — attempted saddle.
5. `helixS`, `helixP` (13 points), `foldA`, `foldB` (12 points) — constrained conformational scans.
6. `sp_*_wB97X` — wB97X-D4/def2-TZVP single points on S_A, S_planar, P_A, P_planar.
7. `build_pd_model_v5.py` — the six-membered palladacycle precursor for both configurations.
8. `preA_unc`, `preB_unc` — unconstrained B97-3c Opt+Freq of the Pd complexes.
9. `preA_match`, `preB_match` — matched Opt+Freq with C28–H 1.09 Å and Pd–N3 2.25 Å frozen.
10. `build_A_from_B.py` / `build_A_window.py` — rigid-body placement of S_A in the B donor frame;
    `preA_rot_match` — the clash-free rotated-frame A precursor.
11. `preA_win`, `preA_win_freq` (rejected: H on the amide N), `preB_win`, `preB_win_freq`,
    `preA_rot_win2`, `preA_rot_win2_freq` — the CMD activation windows actually used.
12. `tsB_attempt` — OptTS from the B window (failed to give a single-imaginary-mode saddle).
13. `build_A_geoms.py` — documented construction of the A geometries (record in `outputs/models`).

Failed/rejected attempts are kept in the archive and listed in `unresolved`: the first wB97X
decks rejected for an unrecognised `NoFullTRAH` keyword; initial-guess diagonalisation failures
for clashed Pd guesses; the v5-frame A window (H on N53); the A precursor built on the opened
lactam; and the two earlier N-inversion scans that were cancelled because a rigid-torsion scan
cannot locate a saddle.

---

## 8. Files

* `report/results.json` — models, states (with geometry files and atom maps), metrics, claims,
  evidence, unresolved.
* `outputs/geom/*.xyz` — every geometry quoted above.
* `outputs/final2/<tag>/stdout.log` and `<tag>/*.inp` — native ORCA output and input for every
  evidence id.
* `outputs/thermo_final.json`, `outputs/scans_final.json`, `outputs/descriptors.json` —
  machine-readable summaries of the parsed numbers.
* `code/` — builder scripts (`build_isolated.py`, `build_pd_model_v5.py`, `build_A_from_B.py`,
  `build_A_window.py`, `build_A_geoms.py`), the parser (`collect_metrics.py`) and the results
  assembler (`make_results.py`).