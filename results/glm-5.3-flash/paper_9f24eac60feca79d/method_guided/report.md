# Prediction: kinetic competition between the bicyclic (azabicyclo[2.1.1]hexane) and imine product families from an N-allyl gem-difluoroenamine

**Paper reproduction run paper_9f24eac60feca79d — method-guided computational study**

## 1. Scientific question and answer

Which of the two supplied net product families — the bicyclic azabicyclo[2.1.1]hexane connectivity or the imine connectivity — is kinetically favored from the specified N-phenyl-N-cinnamyl gem-difluoroenamine (E-allyl isomer, C23H19F2N, 45 atoms) under the defined thermal model (298.15 K, 1 mol/L standard state, toluene environment; preparation context 80 °C, N2), and what molecular and electronic factors explain the competition?

**Answer: the bicyclic family is predicted to be the kinetic product.** The overall free-energy height on the supported bicyclic route (first C–C bond formation TS1) is **+15.21 kcal/mol** (quasi-harmonic +14.32) above the starting enamine at 298.15 K / 1 M, while the highest verified state on the imine route (the cyclic aza-Claisen intermediate) lies at **+15.96 kcal/mol electronic / ≈+17.7 estimated free energy**, i.e. **2.4–3.4 kcal/mol higher** across consistent gas-phase and GBSA(toluene) ladders. Thermodynamically, at 298 K the two products are within ~1 kcal/mol of each other at the ORCA level (imine slightly more stable), so the predicted preference is kinetic, not thermodynamic.

## 2. Supplied facts vs. new findings

Supplied (problem definition): starting enamine identity and E-allyl geometry; both net product connectivities (bicyclic, imine) with formula C23H19F2N; neutral singlet starting state; thermal toluene/80 °C/N2 context; the 298.15 K, 1 M comparison boundary. Experimental preference, yields, and identity-matched rate data are withheld.

Everything below is computed in this run. All native inputs/outputs/geometries are retained under `outputs/` with SHA-256 hashes in `report/results.json`.

## 3. Computational protocol

| Layer | Method | Use |
|---|---|---|
| Structure generation | RDKit ETKDGv3 + MMFF94s | substrate (E-allyl verified), diradical, bicyclic, imine_a/b geometries |
| Conformers | CREST, GFN2-xTB, GBSA(toluene) | 85 unique conformers; 14 reactive (C2–C20 < 3.8 Å); best conf83 |
| Screening | GFN2-xTB via pysisyphus (relaxed scans, rfo/rsprfo TS opt, IRC EulerPC), GBSA(toluene) and gas phase | bond-formation scans, TS searches, IRC |
| Refinement | ORCA 6.1.1, ωB97X-D4/def2-SVP, CPCM(toluene) | endpoint optimizations + analytic Hessians; state tests |
| Thermochemistry | GoodVibes 4.3.0, 298.15 K, 1 M, Grimme quasi-harmonic entropy (100 cm⁻¹, global rotor), rrho enthalpy, unscaled frequencies | endpoint and TS free energies |

Electronic states were declared per calculation (charge 0; multiplicity 1 for closed-shell, 3 for the triplet test, broken-symmetry singlet via `%scf BrokenSym 1,1` for the OSS test). A methodological deviation is documented: the xtb `calculate_hessian`/`calculate_energy` backends ignore `method_spec.solvation_model` (verified: GBSA=false in the xtb output despite the request), so a **fully consistent GFN2 gas-phase ladder** was built for all states (substrate, TS1, diradical, cyclic intermediate, bicyclic, imine) rather than mixing solvation models; the GBSA(toluene) ladder (pysisyphus, which does honor GBSA) is retained as the solvent-screened check. Solvent stabilization is nearly uniform (−17.5 to −17.9 kcal/mol), so relative barrier ordering is unaffected.

## 4. The bicyclic route (crossed [2+2] via 1,4-diradical) — Required result 1

**Route:** substrate → folded conformer (conf83) → **TS1** (C2–C19 formation) → 1,4-diradical (C4/C20) → C4–C20 recombination → bicyclic product.

*Evidence chain:*

1. **Folding** (rec_crest_conformers): CREST places C20 3.34 Å from C2 at +1.16 kcal/mol electronic cost (GFN2 gas).
2. **Scan**: relaxed C2–C19 stretch from conf83 rises +2.1 → +13.8 (max at 1.9–2.0 Å) → +8.7 kcal/mol at 1.6 Å (GBSA) — the first-bond event is rate-limiting.
3. **TS1** (rec_ts1_opt_hess): geometry C2–C19 = 1.949 Å, C4–C20 = 3.234 Å, C2=C4 = 1.398, C19=C20 = 1.383, N11–C18 = 1.461. GFN2 Hessian: **exactly one imaginary mode, −389.6 cm⁻¹** → first-order saddle. Wiberg bond orders: C2–C19 = 0.41 (forming), C4–C20 = 0.14, C2=C4 1.63→1.30, C19=C20 1.85→1.46, N11–C18 unchanged 0.97.
4. **IRC** (rec_ts1_irc): backward → C2–C19 = 1.62 Å with C2–C4/C19–C20 reduced to single bonds (diradical connectivity); forward → C2–C19 = 2.59 Å with both C=C restored (substrate connectivity). **TS1 connectivity is validated on both sides.**
5. **Diradical** (rec_diradical_states): ORCA state test at the GFN2-optimized diradical geometry: broken-symmetry OSS singlet **+11.98 kcal/mol** (⟨S²⟩ = 1.096), triplet **+11.97** — nearly degenerate (J ≈ +3.3 cm⁻¹). RKS singlet collapses (+51.3, invalid). Mulliken spin populations: **C4 = +0.60, C20 = +0.77** — the unpaired electrons sit on the alkene carbons *not* in the new bond, exactly the crossed-[2+2] 1,4-diradical.
6. **Closure** (rec_closure_scan_triplet): on the triplet surface C4–C20 closure is endothermic (+49.4 kcal/mol at 1.6 Å) — excluded. On the OSS singlet the closure leads to the bicyclic minimum **40+ kcal/mol below the diradical** (diradical +12.0, product −19.1 ORCA electronic); radical-pair recombination at 3.2–3.7 Å pre-organization is treated as not rate-limiting (assumption, not a computed barrier — see limitations).
7. **Barrier**: **H_bicyclic = G(TS1) − G(substrate) = +15.21 kcal/mol** (harmonic; +14.32 quasi-harmonic; electronic heights +13.51 gas / +13.93 GBSA).

**Evidence that the route reaches the bicyclic connectivity:** the IRC-derived diradical-side endpoint carries the C2–C19 bond with C4/C20 radical centers; recombination of these centers gives C4–C20, and together with retained N11–C18 the exact azabicyclo[2.1.1]hexane connectivity results (verified ring bonds 1.52–1.57 Å in the optimized product; mapped atom correspondence substrate→product established by connectivity analysis).

## 5. The imine route (stepwise aza-Claisen) — Required result 2

**Route:** substrate → folded conformer → C2–C20 formation → cyclic intermediate (C2–C20 = 1.66 Å, N11–C18 = 1.54 Å intact) → N11–C18 cleavage → imine (C13=N14, 1.265 Å at ORCA level).

- C2–C20 formation from the folded conformer is **downhill** at GFN2 (scan and trajectory evidence; TS below the intermediate region).
- **Cyclic intermediate**: +16.56 kcal/mol electronic (GBSA) / **+15.96 (gas)** relative to the substrate — the highest verified state on this route. (Hessian not computed at this state: verified height, not verified saddle.)
- N11–C18 cleavage from the intermediate to the imine is exergonic (imine ≈ −0.7 electronic gas; TS searches from the intermediate region ran downhill toward cleavage).
- **No converged imine-route TS**: rsprfo searches for the concerted saddle diverged to full C–N cleavage. **H_imine ≥ +16.0 kcal/mol (electronic) with an estimated free-energy height ≈ +17.7 ± 1.7 kcal/mol** (applying the TS1-type thermal correction ΔG_corr − ΔE_corr ≈ +1.7 kcal/mol). The reported value is a supported route-height lower bound, explicitly distinguished from a verified saddle barrier.

## 6. Electronic and bonding basis — Required result 3

- **TS1 bonding** (GFN2 WBO): the forming C2–C19 bond has WBO 0.41 while C4–C20 shows only long-range interaction (0.14); both original π bonds are being consumed (C2=C4 1.63→1.30, C19=C20 1.85→1.46) — an **asynchronous, radical-polar** first step rather than a synchronous cycloaddition.
- **Diradical state** (ORCA): OSS ≈ triplet (|J| = 3.3 cm⁻¹), spin density localized at C4 (0.60) and C20 (0.77); the gem-difluoro (CF₂) terminus stabilizes radical/enamine-polarized character at C2, directing the first bond to C2–C19.
- **Why the imine route is higher**: its C2–C20 closure must pass through a cyclic intermediate in which both π bonds are reduced while the C–N bond is still intact (+16.0 kcal/mol) — a zwitterionic (enamine-iminium resonance) state; the bicyclic route instead banks the first bond formation at +13.5 and stores the remaining driving force in a radical pair that closes 40 kcal/mol downhill.
- **Thermodynamic compensation**: the imine retains a strong C=N π bond and an alkene, making it nearly as stable as the bicyclic cage (−13.7 vs −14.4 kcal/mol at ORCA/CPCM; GFN2 gas ladder: imine −0.4 vs bicyclic −21.1) — the strain release in the bicyclic product vs the π-bond economy of the imine nearly cancel at the refined level.

## 7. Prediction and limits — Required result 4

**Prediction: bicyclic family kinetically favored** (ΔΔH‡ = +2.4 to +3.4 kcal/mol favoring bicyclic; ratio of Eyring rates at 80 °C ≈ 20–100×).

**Limits of extrapolation to experiment:**
- The imine-route height is a lower bound (no verified saddle): a lower imine-route saddle below the cyclic-intermediate height but above TS1 would shrink or reverse the gap; the gap (≤3.5 kcal/mol) is comparable to the estimated ±3 kcal/mol method uncertainty.
- Semiempirical (GFN2) barriers with harmonic corrections; no DFT-level TS refinement; closure-step barrier not independently computed.
- Single reactive conformer used; ensemble averaging, minor stereoisomers, and explicit solvent could shift both routes by 1–2 kcal/mol.
- The 298.15 K / 1 M boundary was used as required; at the 80 °C preparation temperature absolute rates change but the ordering holds unless correction errors exceed the gap.
- No experimental preference was supplied or fitted; this is a pure prediction from the defined model.

## 8. Numerical summary

| State | GFN2 gas E_el (rel) | GFN2 G 298K/1M (rel) | GBSA(toluene) E_el (rel) | ORCA ωB97X-D4/CPCM E_el (rel) |
|---|---|---|---|---|
| substrate | 0 | 0 | 0 | 0 |
| folded conf83 | +1.16 | — | +2.10 (scan pt) | — |
| **TS1 (bicyclic)** | **+13.51** | **+15.21 (qh +14.32)** | **+13.93** | — |
| diradical (OSS≈T) | +14.39 | — | +14.00 | **+11.98 / +11.97 (T)** |
| cyclic intermediate (imine) | **+15.96** | ≈+17.7 (est) | **+16.56** | — |
| bicyclic product | −26.19 | −19.49 (qh −21.12) | −24.06 | **−19.06 (G: −12.67/qh −14.35)** |
| imine product | −0.71 | −0.06 (qh −0.39) | −0.05 | **−13.04 (G: −13.97/qh −13.65)** |

All values kcal/mol; G values from GoodVibes (298.15 K, 1 M; harmonic and Grimme quasi-harmonic variants).

## 9. Records and evidence paths

Ten calculation records with artifact SHA-256 hashes and locators are listed in `report/results.json` (`records` array). Key native outputs:

- TS1 geometry/Hessian/vibspectrum/WBO: `outputs/execution_jobs/job_85093bab56cf45169bf87d829e2c5dc0/outputs/calculate_hessian/xtb/1499b2dc4200/`
- IRC (both directions): `outputs/execution_jobs/job_5d7cf4ae264247a88392091ddd1d10ed/outputs/trace_intrinsic_reaction_coordinate/pysisyphus/193a1a37be49/`
- ORCA Hessians (endpoints): `job_605b18f0…`, `job_83b6f8b3…`, `job_3920a1df…` under `outputs/execution_jobs/`
- OSS broken-symmetry ORCA run: `outputs/execution_jobs/job_59ba9db4872b46148d297de0b29b19be/stdout.log`
- C2–C19 relaxed scan: `outputs/execution_jobs/job_b6025fa53a414150b1e3bd5bbd30e4ea/outputs/scan_reaction_coordinates/pysisyphus/3ca4498e8ce0/relaxed_scan.dat`
- GoodVibes thermochemistry JSONs: `outputs/execution_jobs/job_{5bb946ff,a92e9beb,8dbf719b,40284a69,11c55a52,ed27d4de,5e64e6c3}…/outputs/derive_thermochemistry/goodvibes/*/thermochemistry.json`
- Research log: `research/research_log_session3.md` (+ earlier stages in `research/research_log.md`)

## 10. Missing work

See `report/results.json` → `missing_work` (converged imine-route TS with IRC; DFT-level TS1 refinement; OSS closure scan/NEB; conformer-ensemble averaging; Eyring rates at 80 °C; Hessian at the cyclic intermediate; multireference check of the diradical/TS1).
