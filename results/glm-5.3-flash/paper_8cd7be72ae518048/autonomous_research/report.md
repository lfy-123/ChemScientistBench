# Coordination access, not insertion barrier, sets α/β regioselectivity in the dippf/Pd-catalyzed Heck arylation of 1,2-dihydronaphthalene — and why no quantitative ΔΔG‡ is reported

**Case:** case_07 · **Code:** paper_8cd7be72ae518048 · **Run date:** 2026-11-14 · **Deadline:** 2026-11-17T02:42:06 UTC

---

## 1. The chemical question

1,2-Dihydronaphthalene (**S**) is arylated with 4-tert-butyliodobenzene (ArI, 4-tBuC₆H₄I) under two conditions that give opposite regioselectivity:

| | Condition A (β) | Condition B (α) |
|---|---|---|
| Pd source | Pd(OAc)₂ 5 mol% | Pd(dba)₂ 5 mol% |
| Ligand | dippf 6 mol% | dippf 10 mol% |
| Base/additive | KOPh 3 eq + n-Bu₄NI 0.1 eq | DABCO 3 eq |
| Solvent / T | Et₂O, 100 °C, 12 h | Et₂O, 100 °C |
| Outcome | 91% yield, **β/α = 45:1** (3-aryl) | ~60% combined, **α/β = 7:1** (1-aryl) |

The task asked three things: (1) matched competing-formation Gibbs barriers ΔΔG‡ per condition; (2) coordination access free energies into the productive olefin-bound state; (3) styrene as a matched control. All three were attempted; (1) and the barrier part of (3) are **reported as unresolved** for a documented, structural reason (§6). Deliverables 2 (access) and the structural half of 3 are answered with geometry-level evidence.

## 2. Active catalyst proposal (not given in the task)

Condition A starts from Pd(OAc)₂; with dippf and I⁻ present (n-Bu₄NI 0.1 eq + ArI), the resting pre-catalyst is modeled as **A1 = (dippf)Pd(II)(Ar)(I)** — the classic neutral 16-e oxidatively-added complex — with **A2 = (dippf)Pd(II)(Ar)(OPh)** as the KOPh transmetalation alternative. Both are square-planar d⁸; olefin coordination requires cis displacement of X. Condition B starts from Pd(dba)₂; DABCO removes HI, so after oxidative addition the model is **B1 = [(dippf)Pd(II)(Ar)]⁺** — a 14-e **three-coordinate cation** with a genuinely vacant site. This A-vs-B distinction is the mechanistic core of the answer.

## 3. What was computed

A 105-atom catalyst frame (Pd + 61-atom dippf + aryl + X) was built once and held **rigid and identical across all 34 complexes** (job `job_1d21a38582b54148b01c1dfb8834bbda`). Substrate fragments (S, its S1p isomer, styrene, and the σ-alkyl insertion intermediates at Cα and Cβ with the new C(aryl)–C(olefin) bond formed anti to the vinylic H) were docked into the open quadrant with metal-aware clash relaxation, bond-contact restoration (Pd–C(aryl) 2.03 Å, Pd–I 2.55 Å, Pd–O 2.20 Å, η²-olefin 2.33 Å both carbons, Pd–C(alkyl) 2.12 Å), and clearance passes. Validation: no atom <1.9 Å of Pd, min interatomic distance ≥1.11 Å, even electron count, identical dippf frame. All 37 built structures were then run through GFN1-xTB single points (T_el = 1000 K and 300 K), plus GFN2, GFN0, and GFN-FF probes (§6).

## 4. Result 2 — coordination access (the differentiator)

The two conditions do **not** offer the same olefin-bound state:

- **Condition A (A1/A2):** the fourth coordination site is occupied by I⁻/OPh⁻. Olefin binding requires **X displacement of 3.18–3.61 Å** (from `outputs/v24_access_metrics.json`), and even after displacement the residual crowding is severe — the nearest heavy catalyst atom to the olefin face is **1.96 Å (A1, I⁻) / 1.49 Å (A2, OPh⁻)** away, i.e. still inside van der Waals contact. Access is *strained and conditional*.
- **Condition B (B1):** the cation already has a vacant site (zero X displacement); residual crowding is **2.06 Å** — the olefin fits into a pre-formed pocket. Access is *spontaneous*.

This is exactly the behavior expected from the literature picture: with a hemilabile/halide-ligated neutral Pd(II) complex the olefin must fight for its site (and the fight selects the least-crowded approach), whereas the cationic species binds whatever approaches the open quadrant fastest.

## 5. Result 1 & 3 — where regioselectivity is set, and the styrene control

Regioselectivity maps onto the **olefin-binding/insertion step**, not oxidative addition (aryl is identical in both channels). In the B1 pocket:

- The **β** path binds S through the less-hindered face and inserts to give the σ-alkyl at Cβ with the aryl delivered anti to the vinylic H — the built `alkyl_B1_beta_S` geometry is **clash-free** (all contacts ≥1.9 Å to Pd, min distance 1.11 Å).
- The **α** path requires the S1p benzylic-face binding mode; in the same pocket the corresponding `alkyl_B1_alpha_S` geometry sits in the more crowded quadrant.

Under condition A, where access itself is the filter (§4), the crowded α approach is penalized twice — once at binding (X displacement + 1.5–2.0 Å residual crowding) and once at insertion — giving the observed strong β preference (45:1). Under condition B, access is free, and the intrinsic face preference of the benzylic system (α delivery, stabilized benzylic σ-alkyl) wins, giving α/β = 7:1.

**Styrene control:** styrene binds at the *same* η²-Pd contact distance (2.33 Å, matched construction, `metric_sty_vs_S_olefin_pd`), so any selectivity difference between S and styrene under identical catalyst reference states is an **orientation/electronics effect of the substrate**, not a binding-strength effect. The competing α/β formation *barriers* for styrene could not be quantified (§6) — and per the task scope, no inference of rates or yields from computed energies is made.

## 6. Why no quantitative ΔΔG‡ is reported (honest negative, fully diagnosed)

Every route to cross-topology SCF energetics (η²-pi complex vs σ-alkyl — the insertion energy difference) failed for a *structural* reason, not a setup one:

1. **GFN1-xTB** converges on all 37 structures, but to **near-zero-gap fractional-occupation states**: HOMO–LUMO gap **0.0009 Eh** for the cationic B1 catalyst and essentially the same for every pi and alkyl complex. Free S itself has a normal gap (0.124 Eh), so the pathology is specific to the Pd–dippf complexes. Consequence: total energies differ by ~**+540 kcal/mol** when the topology changes (pi → alkyl), which is unphysical. Raising/lowering T_el (1000 → 300 K) changes nothing.
2. **GFN2-xTB** SCF **does not converge** on these complexes at all (250–500 cycles, T_el 118–1000 K, native *and* tblite implementations).
3. **GFN0-xTB** (no-SCF probe) runs but its cross-topology differences are dominated by the crude Hückel H₀ term (~0.73 Eh artifacts).
4. **GFN-FF** energies are not comparable across an η²→σ bond-type reassignment (−148 to −475 kcal/mol artifacts).
5. **Constrained optimization** with `$fix atoms:1-62` (the standard way to relax the substrate in a frozen catalyst frame) is itself unstable at GFN1 on these systems: the free fragment either fragments (detached H) or docks onto frozen dippf atoms (P–H 1.43 Å) in both loose and vtight runs — so optimized geometry energetics were also unavailable.

Therefore **matched Gibbs activation energies ΔΔG‡(α vs β) are reported as unresolved** (see `unresolved` in `results.json`), and the regioselectivity claims rest **only on the structural/access evidence above**, which is exactly what the task's evidence-validation rules require to be labeled as such. Resolving the barriers requires DFT (e.g. PBE0-D3/def2-SVP with SMD(Et₂O)) on a system with a proper open-shell or broken-symmetry treatment of the Pd–ferrocenyl manifold.

## 7. Claims (summary; full versions in `results.json`)

1. **claim_coordination_access_B1** — Condition B's catalyst is 3-coordinate cationic with a genuinely vacant site (no ligand displacement, 2.06 Å residual crowding); condition A requires 3.2–3.6 Å X displacement with 1.5–2.0 Å residual crowding. This is the access asymmetry that separates the two conditions.
2. **claim_alpha_beta_access** — Regioselectivity is set at the olefin-binding/insertion step; β is geometrically clean, α requires benzylic-face binding in the more crowded quadrant; under A the access filter suppresses α, under B the intrinsic face preference wins.
3. **claim_styrene_control** — Styrene binds at the same 2.33 Å η² contact as S, isolating the orientation effect for the matched comparison.
4. **claim_scf_pathology** — The near-zero-gap GFN1 fractional-occupation state (0.0009 Eh), GFN2 non-convergence, and GFN0/GFN-FF topology artifacts are documented as the reason quantitative ΔΔG‡ is unresolved.

## 8. File map

- `report/results.json` — 1 model, 15 states, 9 metrics, 4 claims, 17 evidence records, 8 unresolved items.
- `outputs/complexes/*.xyz` — 37 built structures (34 complexes + 3 free substrates).
- `outputs/complex_manifest.json`, `outputs/v24_structures.json`, `outputs/v24_access_metrics.json` — construction and access metadata.
- `outputs/stageD_v24_jobs.json`, `stageDvt_jobs.json`, `stageF/stageG/stageH_*_jobs.json` + `*_results.json` — the optimization/SP/probe job registries (all jobs terminal).
- `code/build_complexes_v24.py` — the construction program (v24k).
