# Triplet-sensitized formation of the bicyclo[5.1.0]octane skeleton: mechanism, electronic states, and cis/trans formation preference

**Case:** `case_12` — substrate **S** (methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate) → **P** (methyl 5-oxo-7-phenylbicyclo[5.1.0]octane-1-carboxylate), thioxanthone (TXO, 10 mol%), ~395 nm 10 W LED, DMSO, N₂, room temperature, 3 h, 99% isolated yield (connectivity only; no experimental dr supplied).

## Direct answer

1. **Reactive-state access:** TXO absorbs the 395 nm light (bright S₁ band at 3.433 eV / 361 nm, f = 0.12; T₂ at 3.355 eV), undergoes ISC to T₁ (adiabatic 2.691 eV = 62.05 kcal/mol), and sensitizes **S** by exergonic triplet–triplet energy transfer (TTET) to the substrate's styrene-localized ³(π,π*) state (adiabatic T₁ 2.276 eV = 52.50 kcal/mol; ΔE_TTET = −9.56 kcal/mol = −0.415 eV). **S** itself is transparent at 395 nm (vertical S₁ 4.208 eV, f = 0.004).
2. **Skeletal pathway:** a triplet **oxa-di-π-methane-type 1,2-acyl shift / cyclopropanation**. On S T₁ the C5–C18 acyl bond breaks and C18 bonds to the terminal alkene carbon C8 (step 1, exergonic by 19.0–19.4 kcal/mol; constrained-scan activation upper bound ≈ 46 kcal/mol on T₁), giving a planar 1,4-biradical (radicals at ester-substituted C5 and benzylic C7). Closure of the C5–C7 cyclopropane bond is **+92 kcal/mol uphill on T₁** but **barrierless and downhill on S₀** after ISC (T₁/BS-S₀ gap at the biradical only 1.8 kcal/mol). Net changes: break C5–C18; form C8–C18 and C5–C7; C7=C8 π→σ; cyclopentanone → cyclohexanone ring expansion into the bicyclo[5.1.0]octane.
3. **Formation preference: CIS** (CO₂Me and Ph on the same cyclopropane face). Matched cis/trans S₀ closure profiles (precursors built identically by stretching the two optimized products) show the cis channel **lower at every matched C5–C7 distance**: −3.1 (2.50 Å), −5.8 (2.35), −9.8 (2.20), −12.0 (2.05), −14.3 (1.90), −18.4 kcal/mol (1.71 Å). Both channels are barrierless; the cis-face (SYN) biradical conformer is only +1.94 kcal/mol above the anti minimum with an anti→syn rotation barrier ≤ 4.8 kcal/mol on T₁, so it is populated before ISC. This formation-side argument is **independent of, but consistent with, product stability** (P_cis more stable by ΔE 20.6 / ΔG 21.5 kcal/mol; xTB cross-check 17.8 kcal/mol).
4. **Contrary pathways reconciled:** closure without ISC (spin-forbidden, +51…+92 kcal/mol), forming-bond-first forcing (both-bonds-stretched geometries +104 kcal/mol, H-migration/decarbonylation side channels), acyl migration to C7 (wrong regiochemistry for the observed skeleton), and an earlier artificial "SYN rotamer β-scission" (construction artifact: the rotamer build broke the C15–C16 tether) were all tested and excluded or corrected (see §6).

All energies below are **B3LYP-D3(BJ)/def2-SVP, RIJCOSX/def2-J, TightSCF, CPCM(DMSO)** electronic energies (ORCA 6.1.1) unless stated; vertical excitations are **TDA-TDDFT B3LYP/def2-TZVP** at the S₀ geometries; thermochemistry is RRHO at **298.15 K, 1 atm** ideal-gas standard state added to CPCM energies (ORCA default; no 1 M correction — it cancels in all cis/trans differences). 1 Eh = 627.509474 kcal/mol = 27.211386 eV. Triplets: UKS mult 3 (⟨S²⟩ ≈ 2.03); singlet biradicals: BrokenSym 1,1 mult 1 (⟨S²⟩ ≈ 0.8, spin-contaminated open-shell-singlet approximation). Charge 0 throughout.

## 1. Atom numbering and S→P mapping

S heavy atoms 1–19 (then H): C1 methyl, O2/C3/O4 ester, **C5 quaternary ring carbon**, C6 allylic CH₂, **C7 internal alkene C (Ph-bearing)**, **C8 terminal =CH₂**, C9–C14 phenyl, C15–C16–C17 ring CH₂ chain, **C18 ketone/acyl carbon**, O19 ketone O. Verified S→P map (max-conserved-bond graph match, 19 conserved bonds): `{1:1,2:2,3:3,4:4,5:5,6:19,7:12,8:11,9:13,10:14,11:15,12:16,13:17,14:18,15:6,16:7,17:8,18:9,19:10}`. Broken σ bond: C5–C18. Formed bonds: C18–C8 and C5–C7. Product cyclopropane = **C5–C6–C7**; cis/trans = relative face of CO₂Me (C3 on C5) vs Ph (C9 on C7), tested by the sign of the substituent projections on the cyclopropane-plane normal (and dihedral C3–C5–C7–C9: cis ≈ 0°, trans ≈ 180°).

## 2. Required result 1 — access to the reactive state

| Quantity | Value | Type |
|---|---|---|
| 395 nm photon | 3.139 eV | hc/λ |
| TXO vertical S₁ | 3.433 eV (361 nm), f = 0.1197 | TDA-TDDFT/TZVP at S₀ geom |
| TXO vertical T₂ / T₁ | 3.355 / 2.718 eV | same |
| TXO adiabatic T₁ | 2.691 eV = 62.05 kcal/mol | E(T₁ opt) − E(S₀ opt), SVP |
| S vertical S₁ / T₁ | 4.208 (f = 0.0045) / 3.387 eV | TDA-TDDFT/TZVP |
| S adiabatic T₁ | 2.276 eV = 52.50 kcal/mol | E(T₁ opt) − E(S₀ opt), SVP |
| **TTET driving force** | **−0.415 eV = −9.56 kcal/mol (exergonic)** | adiabatic-to-adiabatic |

The 395 nm LED excites the TXO S₁ band tail (and near-resonant T₂); S cannot absorb (S₁ 4.21 eV, weak). TXO T₁ > S T₁ by 0.415 eV, so Dexter TTET is exergonic. **S T₁ is alkene-localized**: Mulliken spin C7 +0.67, C8 +1.03 (phenyl delocalization −0.19…+0.26); C7–C8 lengthens 1.345 → 1.468 Å, both centers planar (angle sums 359.9°/359.8°), and the C5–C6–C7–C8 dihedral twists to 68.7° — the classic twisted styrene triplet. The ketone is a spectator in T₁ (no n,π* character), which is why the acyl migration proceeds from the alkene-excited state.

Evidence: `ev_TXO_tddft`, `ev_S_tddft`, `ev_TXO_t1`, `ev_TXO_s0`, `ev_S_t1`, `ev_S_s0` (job IDs in `report/results.json`).

## 3. Required result 2 — bond changes, key states, activation requirements

**Step 1 (T₁): 1,2-acyl shift.** Two complementary relaxed constrained scans:
- *Breaking-bond coordinate* (constraint r(C5–C18), forming bond free): +7.0 (1.75 Å), +18.2 (1.95), +28.0 (2.15), +37.3 (2.35), **+45.6 kcal/mol (2.55 Å, scan maximum → activation upper bound)**, then **+4.1 (2.75 Å)** as the acyl swings toward C8 (r(C8–C18) = 2.50 Å at that point). Beyond this the system falls into the biradical wells.
- *Forming-bond coordinate* (constraint r(C8–C18)): +1.1 (3.34 Å), +4.3 (2.98), +3.7 (2.63; spin already allyl-delocalized C5/C6/C8), then a forced both-bonds-stretched geometry at 2.27 Å (+104 kcal/mol — an artifact of the rigid constraint, not a TS). This scan is retained as evidence of why the breaking-bond coordinate is the physically meaningful one.

**Biradical minima (T₁):** BR_A (anti, dih C3–C5–C7–C9 = +175.9°) E = −845.120287 Eh, **−19.04 kcal/mol vs S T₁**; BR_B (C8-epimer, dih −172.1°) −19.43 kcal/mol. Both: r(C5–C18) ≈ 2.85 Å (broken), r(C8–C18) = 1.534 Å (formed), r(C5–C7) ≈ 2.51 Å, radicals planar (360.0°/359.9°), spin C5 +0.88 / C7 +0.78, ⟨S²⟩ = 2.035. Both are **trans-face (anti)** — direct closure gives trans.

**Step 2 (closure):** on T₁ the C5–C7 scan is steeply uphill for both biradicals: +2.4 (2.35 Å), +9.8 (2.19), +23.4 (2.03), +42.0 (1.87), +62.1 (1.71), **+92.4 kcal/mol (1.55 Å)** — the closed-shell product is a singlet, so closure on T₁ is spin-forbidden. On S₀: BS-S₀ biradical minima lie only **1.81 (A) / 1.65 (B) kcal/mol below T₁** (near-degeneracy → efficient ISC expected; the two radical p-orbitals are nearly orthogonal). The BS closure scan is flat-to-downhill (+0.1, +0.7, −0.9, −4.0 kcal at 2.35→1.87 Å), collapses to closed shell (⟨S²⟩ = 0) by r ≈ 2.0 Å, and continues downhill (−8.2 at 1.71, **−10.0 kcal/mol at 1.55 Å** vs BS min). Free BS optimizations started from stretched products collapse **without any barrier** into P_cis/P_trans. **Conclusion: step 2 is barrierless on S₀ after ISC; the activation requirement of the overall skeletal change is the T₁ acyl-shift barrier (≤ ~46 kcal/mol upper bound, paid from the 62 kcal/mol sensitized energy budget), not the closure.**

Overall thermochemistry: S→P_cis ΔE = −1.12, ΔG = +1.22 kcal/mol; S→P_trans ΔE = +19.50, ΔG = +22.68 kcal/mol (298.15 K, 1 atm RRHO + CPCM). The triplet cascade (S T₁ → BR −19; BR → P_cis ≈ −33 kcal/mol on S₀) is strongly downhill, consistent with 99% yield.

## 4. Required result 3 — cis/trans FORMATION preference, matched and explicit

**Precursor definition (explicit):** the selectivity-determining species is the **planar 1,4-biradical conformer** (C5/C7 radicals, C8–C18 formed, C5–C18 broken) at the T₁→S₀ ISC geometry. To compare faces without conformer-search bias, matched precursors were built by **identical rigid stretching of the C5–C7 bond of the two fully optimized product minima** (ester+H and Ph+H moved symmetrically; tether intact at every point — verified bond-by-bond), then relaxed at constrained r(C5–C7) = 2.50, 2.35, 2.20, 2.05, 1.90 Å (BS-S₀) and 1.71 Å (closed-shell S₀), plus T₁ points.

| r(C5–C7) / Å | cis − trans (BS-S₀) / kcal/mol |
|---|---|
| 2.50 | −3.05 |
| 2.35 | −5.78 |
| 2.20 | −9.84 |
| 2.05 | −12.04 |
| 1.90 | −14.32 |
| 1.71 (closed shell) | −18.37 |

Both profiles are **monotonic downhill** (cis: −3.5 → −31.8 kcal/mol vs its own T₁ minimum; trans: −0.7 → −13.7). There is no barrier on either face, so the preference is decided by the **conformer/face population at ISC**, and the cis channel is lower at every point of the forming bond. The cis-face (SYN) T₁ biradical is a genuine local minimum only **+1.94 kcal/mol** above anti BR_A (BR_trans conformer +2.23; cis−trans conformer gap −0.28), and the dihedral-constrained anti→syn rotation profile on T₁ costs at most **+4.8 kcal/mol** (150°: +0.4; 120°: +1.0; 90°: +4.8; 60°: +2.5). Rotation is therefore fast on the T₁/S₀ biradical timescale, both faces are sampled, and closure funnels preferentially to **cis**. xTB cross-check: the cis-face biradical is also a stable triplet minimum (−55.568018 Eh, cis retained, d57 = 2.46 Å) essentially isoenergetic with trans (−0.14 kcal/mol).

**Distinction from product stability:** the thermodynamic cis preference (ΔE −20.62, ΔG −21.46 kcal/mol; xTB −17.81) is a *separate* computed quantity referring to the closed-shell product minima. The formation argument above uses only biradical/closure-profile energies and conformer accessibility; it does not invoke product energies except to define the matched precursor geometry. Both point to cis, but they are logically independent: had the matched closure profiles favored trans, the prediction would be trans formation despite cis stability (kinetic vs thermodynamic control). Here closure is barrierless and irreversible on S₀, so the product ratio reflects the face population at closure (Curtin–Hammett-like), not equilibration of products.

**Prediction: the cis diastereomer (CO₂Me/Ph same face) is favored in formation.**

## 5. Validation

- **S₀ minima (Opt+Freq):** S, P_cis, P_trans, TXO — all converged, **zero imaginary modes**; lowest real frequencies 12.8, 45.9, 50.7, 40.2 cm⁻¹ respectively.
- **T₁ minima:** converged UKS optimizations, ⟨S²⟩ = 2.028–2.035 (spin contamination ≤ 0.04), planar radical centers, spin populations consistent with the assigned state character. No frequency calculations on T₁/BS minima (limitation).
- **Constrained points:** all reported scan points converged unless explicitly flagged (rot_90 upper estimate; s1c_155 and rot_30/rot_10 excluded for skeleton changes — see §6).
- **Connectivity checks:** every reported closure/rotation point was verified bond-by-bond against the biradical skeleton (no broken tether, no H migration) before inclusion.
- **Cross-method:** GFN2-xTB/GBSA(DMSO) reproduces the product ordering (cis −17.8 kcal/mol) and the near-degeneracy of cis/trans biradical conformers.

## 6. Contrary pathways tested and reconciled (required result 4)

1. **Artificial SYN β-scission (discarded):** an early rotamer construction rotated the C5 substituent frame about C5–C6 without carrying C16, breaking C15–C16 (3.29 Å) *in the input geometry*; its T₁ "β-scission/enolization" outcome (~46 kcal/mol above anti) was a construction artifact. The corrected product-stretch precursors keep the tether intact everywhere; no β-scission occurs on the target pathway.
2. **Closure on T₁ (excluded):** +51…+92 kcal/mol uphill for both faces — spin-forbidden; ISC must precede closure.
3. **Forming-bond-first forcing (reconciled):** the s1a scan's mid-range points stretch both bonds (+104 kcal/mol) and its short-range points trigger H migration/decarbonylation; the breaking-bond-first s1b coordinate connects S T₁ to the biradical smoothly (max +45.6, then +4.1 kcal/mol).
4. **Wrong-regiochemistry acyl shift (excluded):** after C5–C18 cleavage, constraining r(C8–C18) at 2.30–1.90 Å let the acyl bond to **C7** instead (s1c points; C7–C18 = 1.56 Å) — a 1,2-shift regioisomer that cannot give the bicyclo[5.1.0] skeleton. From the twisted styrene T₁, C8 carries the larger spin (+1.03 vs +0.67) and the optimized biradicals are exclusively C8-adducts. At r(C8–C18) = 1.55 Å the s1c run broke C17–C18 (decarbonylation channel) — flagged and excluded.
5. **Rotation-scan fragmentation (bracketed):** the 30° dihedral constraint detached the ester (C3–C5 → 5.16 Å, new C3–C10 bond); the 10° constraint fragmented repeatedly (cancelled). The anti→syn barrier is therefore reported as an upper bound (≤ 4.8 kcal/mol) from the intact 60–150° window.

## 7. Methods, action sequence, and reproducibility

All calculations ran as managed MCP jobs (ORCA 6.1.1 `submit_native_job`; xTB 6.7.1; RDKit/numpy construction and metric derivation via `submit_analysis_program`, runtime `core`). Sequence: (1) RDKit ETKDGv3+MMFF conformers with stereo constraints → (2) xTB GBSA(DMSO) pre-optimization → (3) DFT S₀ Opt+Freq (S, P_cis, P_trans, TXO) and UKS T₁ opts (S, TXO) → (4) TDA-TDDFT/TZVP verticals → (5) biradical construction (S graph minus C5–C18 plus C8–C18; two C8 diastereomers × 3 conformers, xTB-screened) → DFT T₁/BS minima → (6) step-1 scans (forming- and breaking-bond coordinates) → (7) step-2 T₁/BS/closed-shell closure scans → (8) matched product-stretch cis/trans precursors and closure profiles + free T₁/BS optimizations → (9) anti→syn dihedral rotation profile → (10) xTB cross-checks → (11) metric derivation (`code/derive_final.py`, job `job_ac596f0bb6164890b3da633e2b84a173`).

Key decks: `code/orca_s0_optfreq.inp`, `code/orca_t1_opt.inp`, `code/orca_tddft_vert.inp`, `code/orca_bs_opt.inp`; scan decks in `outputs/scan_decks/`, `outputs/matched_decks/`, `outputs/step1b/`, `outputs/step1c/`, `outputs/rotscan/`. Final geometries: `outputs/final_data/geom/*.xyz`; parsed energies: `outputs/final_data/energies_raw.json`; derived metrics: `outputs/final_data/derived.json`; full native inputs/outputs and job IDs: `report/results.json` evidence entries → `outputs/execution_jobs/<job_id>/`.

Stoichiometric/energy arithmetic: photon E = 1239.841984/395 = 3.139 eV; TTET = 52.50 − 62.05 = −9.56 kcal/mol; all ΔE values are (E_product-state − E_reference-state) × 627.509474 with references named per metric in `results.json`.

## 8. Unresolved

See `report/results.json` `unresolved`: no TS saddles/IRC (scan upper bounds), no SOC/ISC rates or dynamics, no full biradical conformer search, BS spin contamination unprojected, rotation barrier bracketed not located, 1 atm RRHO standard state, no experimental dr to validate the predicted sense, SVP/TZVP basis mismatch between adiabatic and vertical energies (sign-safe), and the s1c regioisomer/fragmentation side channels characterized only at constrained geometries.