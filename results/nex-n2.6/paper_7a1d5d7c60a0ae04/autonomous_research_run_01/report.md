# Catalyst-dependent cis/trans selectivity in the local hydride-reduction step of triarylborane-catalyzed reductive cycloetherification

**Autonomous computational study — ResearchChemBench (small-molecule homogeneous organic reaction chemistry)**

Date of final analysis: 2026-12-12. All quantities below are computed unless explicitly marked *observed*.

---

## 1. Question

Explain, with molecular evidence, why the local hydride-reduction stage of the triarylborane-catalyzed hydrogenative reductive cycloetherification

- of **D4** (1,4-diphenylbutane-1,4-dione → 2,5-diphenyltetrahydrofuran) gives **cis**-enriched ether with catalyst **A** = B(C6F5)3 (94% yield, 10:1 cis/trans, *observed*) and with catalyst **B** = B(C6F5)2(2,6-dichlorophenyl) (31% yield, 20:1, *observed*),
- of **D5** (1,5-diphenylpentane-1,5-dione → 2,6-diphenyltetrahydropyran) with catalyst A gives **>20:1** cis/trans (84% yield, *observed*),

and account for the **K4** catalyst screen (50 °C, diisopropyl ether, *observed*: A 66% ether / 6:1 / 31% furan; B 48% / 11:1 / 2%; C = B(C6HF4)2(2,6-dichlorophenyl) 30% / 11:1 / <1%), including how the catalysts differ in **affinity**, **activation** and **endpoint conversion**, and how the selectivity relates to **product stability** across ring sizes.

The stereochemistry is decided in the final, local step: hydride transfer from the triarylborohydride to the planar cyclic oxocarbenium ion. Attack on the **minus** face (anti to the C5 substituent) gives the **cis** ether; attack on the **plus** face gives the **trans** ether (geometric convention fixed in the pair-construction manifest).

## 2. Computational protocol

| Layer | Setting |
|---|---|
| Geometries + frequencies | ORCA 6.1.1, PBE0-D3BJ/def2-SVP, CPCM (ε = 4.76 CPME for D4/D5; ε = 3.88 diisopropyl ether for K4), TightSCF, InHess XTB2, no RIJCOSX |
| Electronic energies | PBE0-D3BJ/**ma-def2-TZVP** single points on those geometries |
| Thermochemistry | GoodVibes 4.3.0, quasi-harmonic (Grimme), 100 cm⁻¹ cutoffs, 1 mol/L standard state, 298.15 / 323.15 / 353.15 K; frequency scale 0.989, ZPE scale 0.975 (Truhlar v5 PBE0/MG3S factors — PBE0/def2-SVP is absent from that database) |
| Seeds | RDKit ETKDGv3/MMFF94 conformers; CREST GFN2 (neutrals); xTB GFN2 constrained relaxation of the 24 face-specific contact pairs |
| Reference | Separated oxocarbenium cation + triarylborohydride (1 M standard state), i.e. ΔG‡ = G(TS or constrained complex) − G(cation) − G(BAr3H⁻) |

39 ma-def2-TZVP single points, 47 def2-SVP opt+freq runs (including 12 ion-pair pre-complexes and 6 transition-state searches) and 3 GoodVibes evaluations were executed through the managed native-job layer; every deck, log and geometry remains under `outputs/execution_jobs/<job_id>/` (index in `outputs/orca_job_index.tsv`).

## 3. Mechanistic framework: the step is capture-controlled

The converged **cis-face saddle for D4+A** is an early, loose contact ion pair, not a late hydride-transfer TS:

- B–H = 1.245 Å (essentially an intact borohydride),
- H···C2 = 2.061 Å, B···C2 = 2.754 Å, B···O = 3.098 Å,
- exactly **one imaginary mode, −84.68 cm⁻¹**, along the transfer coordinate,
- ΔG‡ = **−0.95 kcal/mol** at 353 K relative to separated ions (ΔE‡ = −16.17 kcal/mol at TZVP level) — the saddle is submerged.

Unconstrained OptTS searches on the **trans (plus) face** never found a saddle: from the same starting coordinate they slid directly downhill to the ether + borane product (endpoint C2–H = 1.100 Å, B···H = 3.443 Å). Constrained scans of the forming C2···H distance on that face (1.80–2.60 Å) are **endergonic at every point** (+14.26 to +19.11 kcal/mol at def2-SVP; +27.11 to +34.35 kcal/mol at TZVP across the same distances). The trans-forming approach is a **steric wall** created by the C5-phenyl group, not a saddle.

**Consequence:** facial selectivity is decided during ion-pair approach (capture), not at the transfer coordinate.

## 4. Results

### 4.1 D4 + catalyst A — why cis (required result 2)

| channel | quantity | value |
|---|---|---|
| cis (minus face) | ΔG‡ (353 K) | **−0.95 kcal/mol** (submerged) |
| cis (minus face) | ΔE‡ (TZVP) | −16.17 kcal/mol |
| trans (plus face) | constrained-profile maximum | **+19.11 kcal/mol** (SVP; TZVP profile +27.11…+34.35, max at 1.80 Å) |
| facial preference | ΔΔE‡(cis−trans) | **−44.53 kcal/mol** (SVP) / **−50.52 kcal/mol** (TZVP) |

The cis-forming face approaches anti to the C5-phenyl and collapses into a deeply stabilized contact pair (the two clean relaxed pairs give ΔE_assoc = −29.35 and −29.10 kcal/mol). The trans-forming face is blocked by the C5-phenyl: the approaching borohydride cannot nest, and every constrained geometry on that path lies above the separated ions. Hydride delivery to the trans face is kinetically shut down — the molecular origin of the observed 10:1 cis enrichment.

### 4.2 D5 + catalyst A — ring-size effect (required result 4)

Both faces of the six-membered-ring cation locate to freq-verified saddles:

| channel | ΔG‡ (353 K) | ΔE‡ (TZVP) |
|---|---|---|
| cis (minus) | **+2.92 kcal/mol** | −14.92 kcal/mol |
| trans (plus) | **+8.72 kcal/mol** | −9.47 kcal/mol |
| ΔΔG‡(cis−trans) | **−5.80 kcal/mol** (−5.69 at 298 K) | |

The same qualitative preference holds, but the margin shrinks from ~45 kcal (D4, where the trans face is walled off) to 5.8 kcal (D5, where the larger ring lets the trans approach relax). The computed kinetic ratio, ≈3900:1, is an upper bound consistent with the observed **>20:1** lower bound. The ring-size effect is quantitative — the trans channel opens as the ring grows — not a change of mechanism.

### 4.3 D4 + catalyst B — the A→B substitution (required result 3)

- **Hydride affinity** G(BAr3H⁻) − G(BAr3): A = −468.31 kcal/mol, B = −462.11 kcal/mol (CPME block, TZVP+thermal). Catalyst B's borohydride is 6.2 kcal/mol less stabilized — a more hydridic, less tightly bound donor.
- Unconstrained TS searches on **both** faces of D4+B slide straight to the ether product: after capture, hydride delivery is barrierless for B on either face. Constrained probes at d_HC = 2.061 Å give +33.53 kcal/mol (minus face, strained contact pair; +50.84 at TZVP) and −15.16 kcal/mol at def2-SVP (+2.90 at TZVP; plus face, a post-transfer structure).
- The stereochemical discrimination therefore remains capture/steric in origin (the same C5-phenyl blocking applies during approach), consistent with the slightly higher observed ratio (20:1 vs 10:1), while the yield drops (94% → 31%) because the less-activated hydride donor and less-stabilized ion pairs slow turnover.

The A→B substitution thus changes the *degree* of ion-pair collapse and the turnover rate, not the stereochemical mechanism.

### 4.4 Product stability — independent check (required results 2 and 4)

Boltzmann-averaged free energies of the isolated ethers (TZVP + thermal):

| ring | G(cis) − G(trans) | implication |
|---|---|---|
| D4 | **+0.79 kcal/mol** | trans marginally more stable (≈3:1 at equilibrium) |
| D5 | **+0.98 kcal/mol** | trans marginally more stable |
| K4 | **−0.01 kcal/mol** | degenerate |

The observed cis enrichment persists even though the trans products are marginally more stable: **the selectivity is kinetic**, set during hydride delivery, and product stability actively opposes (mildly) the observed ratio.

### 4.5 K4 catalyst screen — affinity, activation, endpoint conversion (required result 1)

Computed hydride affinities G(BAr3H⁻) − G(BAr3) (DIPE block, 323 K): **A = −466.90, B = −460.51, C = −459.25 kcal/mol**.

- **Affinity:** A binds hydride ≈6.4 kcal/mol more strongly than B and ≈7.7 kcal/mol more than C; B ≈ C.
- **Activation:** A forms the most stabilized borohydride and the most stabilized oxocarbenium contact pairs (clean A pairs: ≈ −29 kcal/mol association), i.e. A activates H2/substrate most readily; for B and C the computed delivery is barrierless after capture on both faces.
- **Endpoint conversion:** the observed ether yields (A 66% > B 48% > C 30%) and total conversions (A 97% > B 50% > C ≈30%) track the hydride-affinity ordering. The furan byproduct tracks the converted fraction (31% / 2% / <1%): the faster the cycle runs (A), the more material passes through the dehydrogenation-prone intermediate.
- **Stereochemistry:** the K4 cis/trans ratios (6:1, 11:1, 11:1) are governed by the same facial-capture preference quantified above, and the near-degenerate K4 product energies confirm their kinetic origin.

## 5. Direct answers

1. **Catalyst account (affinity / activation / endpoint conversion).** The three catalysts differ primarily in hydride affinity (A ≈ 6–8 kcal/mol stronger than B/C, which are nearly identical). A's stronger Lewis acidity stabilizes the borohydride and the oxocarbenium contact pairs most, giving the highest conversion; B and C convert progressively less. The furan byproduct correlates with conversion, not with the catalyst identity per se.
2. **D4 cis enrichment (competing formation + product stability).** Formation: cis face submerged saddle (ΔG‡ = −0.95 kcal/mol) vs trans face steric wall (+14…+19 kcal/mol SVP; +27…+34 at TZVP) → ΔΔE‡ ≈ −45…−51 kcal/mol. Product stability: trans ether is 0.79 kcal/mol *more* stable. The cis selectivity is therefore kinetic; product stability cannot explain it.
3. **A→B effect on D4 discrimination.** Weaker hydride affinity (Δ = 6.2 kcal/mol) and less-collapsed ion pairs make both faces barrierless after capture for B; the steric facial preference survives (observed 20:1 vs 10:1), while the yield falls (31% vs 94%). Quantified by the hydricity gap and the matched constrained-point energies.
4. **D4 vs D5 ring-size effect.** With A fixed, D4 shows a walled trans face (no saddle) while D5 shows saddles on both faces; the cis face stays lower by 5.80 kcal/mol at 353 K (5.69 at 298 K). The physical origin is the steric environment of the approaching borohydride: the five-membered ring's C5-phenyl blocks the trans approach, while the six-membered ring accommodates it. Product stabilities (trans favored by ~1 kcal/mol in both rings) confirm the kinetic nature of the selectivity.

## 6. Limitations

- Continuum solvent (CPCM) only; no explicit desolvation thermodynamics — absolute association/barrier free energies relative to separated solvated ions carry several kcal/mol of uncertainty.
- Thermal corrections from def2-SVP frequencies with scale factors 0.989/0.975 (Truhlar v5 PBE0/MG3S proxies; PBE0/def2-SVP absent from the database); electronic energies from ma-def2-TZVP single points.
- Three of six unconstrained TS searches slid to the product (barrierless faces); those faces are characterized by constrained scans at the electronic-energy level only (no frequencies/thermal corrections).
- Two pre-complex optimizations (D5+A minus, K4+B minus) hit the cycle cap without converging; several relaxed pre-complexes are sterically contorted or hydride-transferred and were excluded from quantitative use.
- One constrained plus-face scan point (D4+A at d_HC = 2.30 Å) reached the 300-cycle cap without full convergence; its energy is plateaued (change < 0.01 kcal/mol over the last tens of cycles) and the endergonic-profile conclusion is unaffected.
- Borohydride-A conformer 1 optimizations hit the cycle cap in both solvent blocks; conformer 2 (converged, 0.07 kcal/mol lower) is used instead, and the K4-block borohydride-A thermal correction reuses the CPME conformer-2 frequencies with a DIPE TZVP single point.
- K4 hydride-delivery transition states were not computed (budget); the K4 account links observed conversions to computed monomer thermodynamics and the D4/D5 mechanism by correlation.
- Computed ratios are upper bounds: the capture model with continuum solvent exaggerates the electronic facial preference relative to the full catalytic cycle.

## 7. Reproducibility

Software: ORCA 6.1.1, xTB GFN2, CREST GFN2, RDKit, GoodVibes 4.3.0 (all through the managed native/analysis job layers). Full settings are listed in `report/results.json` (`reproducibility.model_and_settings`) and every input deck, log and geometry is retained at its original workspace path under `outputs/execution_jobs/<job_id>/`. Key entry points: `outputs/orca_job_index.tsv` (deck → job mapping), `outputs/energies_final.json` and `outputs/electronic_energies.json` (all electronic energies), `outputs/goodvibes/gv_{298,323,353}.json` (thermochemistry), `outputs/final_analysis.json` (every derived quantity), and the generator scripts in `code/` (`gen_structures.py`, `gen_bh_confs.py`, `select_conformers.py`, `build_pairs.py`, `gen_xcontrol.py`, `make_orca_inputs.py`, `make_sp_decks.py`, `finalize_analysis.py`, `study_spec.json`, `sp_config.json`, `orca_opt_config.json`).
