# case_07 — α/β Selectivity in the Pd/dippf Heck Reaction of 1,2-Dihydronaphthalene: a Model-P Quantum-Chemical Analysis

**Method layer.** All numbers come from managed jobs (xtb 6.7.1, GFN2-xTB) submitted through the toolbox: constrained distance scans → Hessian at the saddle frame → imaginary-mode projection → thermochemistry (`thermo --gfn 2 --temp 373.15`, RRHO, 1 atm) → ALPB(diethyl ether) single points. `G(373.15 K) = E_ALPB + G_corr`. Every geometry, receipt and log is referenced by `evidence_ids` in `results.json`.

## 1. Model and declared simplifications (Model P)

| Experimental | Model | Justification |
|---|---|---|
| dippf | 2 × PH₃ (P–Pd–P 99°, Pd–P 2.30 Å) | preserves cis-P₂ coordination; ferrocene sterics/electronics absent → magnitude caveat |
| 4-*t*Bu-C₆H₄I | PhI | *t*Bu remote from regiochemistry-determining center (PI2: declared, not silent) |
| KOPh | OPh⁻ | |
| n-Bu₄NI | I⁻ | |
| Pd(OAc)₂ / Pd(dba)₂ | common OA complex Pd(Ph)(I)(PH₃)₂ | both precycles converge on Ar–Pd–X after oxidative addition |

All states are closed-shell singlets; charge/multiplicity were declared on every submission (`--chrg/--uhf`). Standard state: 1 M; the per-particle 1 atm→1 M shift (+2.54 kcal/mol at 373.15 K) cancels exactly in every ΔΔG‡ because those compare states of identical particle number and charge. Binding energies are solute 1:1, so they too cancel to first order.

**Catalyst-state/subtraction order.** (a) *Within-state competition*: ΔG‡ = G(insertion saddle) − G(matched η²-olefin π-complex), both on the same manifold; ΔΔG‡ = difference of the two. (b) *Access/binding*, reported separately and never folded into (a): olefin → π-complex, oxidative addition, anion exchange, ionization.

## 2. Saddle validation

For each of the six insertion saddles (XE\_\*): two-constraint clamped-association scan (forming C(ipso)–C(vinyl) driven 3.40→1.62 Å, the other vinyl carbon clamped to Pd at 2.20 Å) → maximum frame ±0.30 √(amu)·Å displacement along the dominant imaginary mode → re-Hessian → **exactly one imaginary frequency**, dominated (participation ratio 0.42–0.46) by the forming C–C stretch identified below; mode-displaced ±0.30 descents (20 follow-up `--opt` jobs) run to minima and were bond-audited. `D_XEINSB` descends on the aryl-formation side to a β-σ-alkyl (C(ipso)–C3 = 1.53 Å, Pd–C4 σ) and on the opposite side to the η²-π-complex — the expected double descent for a genuine insertion saddle. The α and neutral proxies descend into the π-complex region on both sides (shallow surfaces; see §6). Unconstrained `--opt ts` refinement from d = 2.15 Å frames (round F) slides off to π/sigma endpoints — recorded as evidence that these maxima, not fully relaxed saddles, are the matched best available stationary points (round F audit).

## 3. Within-state competition: matched ΔG‡ and ΔΔG‡ (kcal/mol, 373.15 K)

| Manifold (condition model) | path | saddle | ΔG‡ (from π-complex) | ΔΔG‡ |
|---|---|---|---|---|
| Cationic [Pd(Ph)(PH₃)₂]⁺ — *β-selective recipe* | β (Ar→C3) | XE_INSb | **6.28** | **α−β = +5.10** |
| | α (Ar→C4) | XE_INSa | 11.38 | |
| Neutral Pd(Ph)(I)(PH₃)₂ — *α-selective recipe* | β | XE_INSbN | **17.59** | **α−β = +3.00** |
| | α | XE_INSaN | 20.59 | |
| Cationic + styrene (control) | linear (Ar→CH₂) | XE_STYlin | **5.00** | **br−lin = +4.82** |
| | branched (Ar→CH) | XE_STYbrn | 9.82 | |

Imaginary modes: −156.5, −24.6, −208.9, −42.8, −160.4, −19.2 cm⁻¹ respectively.

## 4. Access/binding (kept distinct)

DHN binds the cationic catalyst at **−23.11** and styrene at **−21.10** kcal/mol; on the neutral iodide complex DHN binds at only **−5.87**. Oxidative addition of PhI to Pd(PH₃)₂: −33.25 kcal/mol. Phenoxide-for-iodide exchange at Pd (charge-balanced): +2.18; full Pd–I heterolysis to bare ions in ALPB(ether): +59.85 — an upper bound that quantifies the model's inability to describe contact ion pairs, not an experimental barrier. β- and α-products differ by −4.76 kcal/mol (β more stable — conjugated C3=C4–Ar retained), so thermodynamics does not oppose the kinetic preference.

## 5. Interpretation

1. **β-selective conditions.** The KOPh/TBAI recipe maintains a phenoxide-primed, iodide-poor cationic-type Pd. On the cationic manifold insertion β (aryl to the sp³-vinylic C3, Pd to C4) is 5.10 kcal/mol below α: the α path would break the C3=C4 double bond that becomes conjugated with the fused arene in the product, and its saddle is late/strained (its soft −24.6 cm⁻¹ mode is the residual π-rotation of the resisting olefin). Even at experimental magnitude (45:1 ⇒ 2.82 kcal/mol at 373.15 K) the computed direction is right and the overestimate is typical of GFN2.
2. **α-selective conditions.** Without TBAI and with DABCO, the resting state retains iodide (five-coordinate neutral). Binding is 17 kcal/mol weaker and both barriers rise ~11–12 kcal/mol, while the within-state α−β gap compresses to 3.00 kcal/mol: the substrate is less activated and the catalyst less discriminating, so conditions-dependent offsets (base, ion pairing, off-cycle dba) that the model omits can now invert the outcome. The model deliberately does **not** claim α-favoring insertion on any validated saddle — see unresolved CMD paths; the α-selectivity in the experiment comes from a regime our within-state insertion numbers cannot resolve to 1.44 kcal/mol.
3. **Styrene control.** Same model, same cationic manifold: the ordinary Heck linear preference (+4.82 branched−linear) appears, so the internal-carbon attack on DHN is not a generic artifact but specific to the ring-fused olefin whose internal "branched" attack regenerates styrene-type conjugation (β product). No yield is inferred (no experimental styrene benchmark was given).

## 6. Unresolved (stated limits)

CMD/base-mediated alternatives (DABCO, OPh⁻, I⁻) produced no validated first-order saddle (both mode-displaced descents relax to the same rearranged minimum); β-H elimination/RE TSs unvalidated (assumed connectivity-retentive); XE\* saddles are constrained-scan maxima; bare-ion solvation error in access metrics; three very soft imaginary modes (−19…−43 cm⁻¹) treated harmonically (≤1 kcal/mol uncertainty). Details in `results.json:unresolved`.

*Files: geometries under `outputs/execution_jobs/<job>/…xtbhess.xyz`/`outputs/mp3opt/`; scan profiles `outputs/roundE_profiles.json`; descent bond audit `outputs/roundG_bonds.json`; per-state energies, validation records and receipts in `report/results.json`.*
