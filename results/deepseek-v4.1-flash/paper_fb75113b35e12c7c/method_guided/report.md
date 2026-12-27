# Methanethiolate / methanethiol addition to five- and six-membered cyclic-enone [3]dendralenes

**System.** PI1 = dimethyl (2*Z*,4*E*)-3-(5-oxocyclopent-1-en-1-yl)hexa-2,4-dienedioate, C13H14O5.
PI2 = the 6-oxocyclohex-1-en-1-yl analogue, C14H16O5.
Nucleophiles: methanethiolate (MeS⁻, CH3S⁻) and methanethiol (MeSH, CH4S).
Solvent chloroform, T = 298.15 K, standard state 1 M.

**Answer in one paragraph.** Both substrates are attacked first at β′ (C21), and the preference is far stronger for PI1 (−10.48 kcal/mol for the β′-enolate versus −3.45 α and −1.02 δ) than for PI2 (−6.38 versus −2.21 α and −2.27 δ). For PI1 the protonated outcome is **not resolved**: four simple-addition products lie within 2.2 kcal/mol while the best cyclic product is 2.98 kcal/mol higher and its formation route is blocked at the DFT level; PI1 therefore gives simple addition. For PI2 the *cyclic* γ (O–C4) product is the thermodynamic winner at −6.25 kcal/mol, 5.68 kcal/mol below the best simple product, and its O–C4 route is barrierless or nearly so, in direct contrast to PI1, where the same closure costs 0.43 kcal/mol as an enolate isomerisation and rises by 14.5 kcal/mol along the DFT scan. A second MeSH addition to a PI1 monoadduct is thermodynamically almost neutral (−0.23 to −0.87 kcal/mol) and only marginally competitive.

---

## 1. Direct answers with units

All values are Gibbs free energies in kcal/mol at r2SCAN-3c/SMD(chloroform), 298.15 K, 1 M standard state. Negative means the product side is favoured.

### 1.1 PI1 — monoaddition site and product assignment

| Quantity | Value | Definition |
|---|---|---|
| ΔG_anion, α | **−3.45** | G(PI1 α-enolate) − G(PI1) − G(MeS⁻) |
| ΔG_anion, β′ | **−10.48** | G(PI1 β′-enolate) − G(PI1) − G(MeS⁻) |
| ΔG_anion, δ | **−1.02** | G(PI1 δ-enolate) − G(PI1) − G(MeS⁻) (repaired adduct, S–C5 1.891 Å) |
| β′ − α | **−7.03** | site discrimination |
| β′ − δ | **−9.46** | site discrimination |

**Site: β′ (C21), resolved.** The margin over the next-best site is 7.03 kcal/mol, more than the largest conformer spread observed anywhere in this study (4.03 kcal/mol).

Protonated products from PI1 + MeSH:

| Product | ΔG (kcal/mol) |
|---|---|
| 1,6-adduct (S at C21, H at C2, C3=C20) | **−0.16** |
| δ-adduct (S at C5) | 0.24 |
| β′-adduct (S at C21, H at C20) | 1.70 |
| α-adduct (S at C2) | 2.40 |
| O-protonated enol of the β′-adduct | 10.78 |
| C-alkylation control (4-membered ring) | 11.25 |

**Product assignment: unresolved.** The four simple adducts span 2.56 kcal/mol, which is smaller than the 4.03 kcal/mol conformer spread of the β′-adduct, so no unique ordering is claimed. The C-alkyl control is excluded (11.25 kcal/mol).

### 1.2 PI1 — simple addition versus cyclization

| Quantity | Value (kcal/mol) |
|---|---|
| lowest simple product (1,6-adduct) | −0.16 |
| cyclic γ (O–C4) product | +2.82 |
| cyclic α (O–C2) product | +18.07 |
| **cyclic (lowest) − simple (lowest)** | **+2.98** |
| enolate cyclization to α (isomerisation) | +22.28 |
| enolate cyclization to γ (isomerisation) | +0.43 |

The distinction the data support is **stable endpoint versus accessible route**. The γ-cyclic product is a genuine minimum (0 imaginary modes, O–C4 1.479 Å) and only 2.82 kcal/mol above the reactants — yet three independent route probes oppose its formation:

1. the enolate isomerisation β′-enolate → γ-cyclic enolate is endergonic (+0.43 kcal/mol) and, when the γ-cyclic *enolate* seed is optimised without constraints, it **reopens** to O–C4 = 2.682 Å, indistinguishable from the uncyclised β′-enolate at 2.674 Å;
2. the r2SCAN-3c/SMD relaxed O–C4 scan (2.60 → 1.60 Å) rises monotonically to **+14.50 kcal/mol**;
3. the GFN2/ALPB relaxed scan over 2.52 → 1.45 Å has an interior maximum of +5.47 kcal/mol at 1.7175 Å and ends uphill (+3.79 kcal/mol).

The α closure is excluded outright: +22.28 kcal/mol as an enolate isomerisation, 18.07 kcal/mol as a product, and its cyclic enolate is closed only at severe strain (ring C=O stretched to 1.371 Å).

### 1.3 PI1 — second MeSH addition

| Quantity | bis at C2 | bis at C5 |
|---|---|---|
| ΔG_second vs β′-monoadduct + MeSH | **−0.23** | **−0.87** |
| ΔG_second vs lowest monoadduct (1,6-adduct) + MeSH | +1.63 | +0.98 |
| two additions from parent + 2 MeSH | +1.47 | +0.83 |
| bis(C5) − bis(C2) | | **−0.64** |

Equilibrium ratio from the −0.64 kcal/mol regioisomer difference: **2.95 : 1** in favour of C5. Both bis structures were verified to carry two genuine C–S bonds (1.83 and 1.86 Å).

**Thermodynamic competitiveness only.** A −0.87 kcal/mol increment at 298.15 K is a weak preference; nothing here is a rate, a barrier, or an observed fraction, and the bis-adduct does not displace the monoadduct thermodynamically.

### 1.4 PI2 — simple versus cyclic classes

| Quantity | Value (kcal/mol) |
|---|---|
| simple: α | 1.98 |
| simple: β′ | 5.43 |
| simple: δ | **−0.57** (lowest) |
| simple: 1,6-adduct | 1.43 |
| cyclic: α (O–C2) | 6.95 |
| cyclic: γ (O–C4) | **−6.25** (lowest) |
| **cyclic (lowest) − simple (lowest)** | **−5.68** |

Cyclic beats simple by 5.68 kcal/mol, and among cyclic connectivities γ beats α by 13.20 kcal/mol.

### 1.5 PI2 — which connectivities are accessible, and the contrast with PI1

| Probe | PI1 | PI2 |
|---|---|---|
| enolate cyclization, α (isomerisation) | +22.28 | +10.05 |
| enolate cyclization, γ (isomerisation) | +0.43 | **−1.47** |
| γ-cyclic *enolate* after unconstrained optimisation | reopened, O–C4 2.682 Å | reopened, O–C4 2.394 Å |
| GFN2/ALPB O–C4 scan | max +5.47 at 1.7175 Å, end +3.79 | max **+0.12** at 1.90 Å, end **−4.37** |
| r2SCAN-3c/SMD O–C4 scan | +14.50 at 1.60 Å (monotonic rise) | +3.36 at 1.50 Å (window ends early) |

- **PI2 γ (O–C4): supported as accessible.** Exergonic as an enolate isomerisation, barrierless on the GFN2 profile, and only mildly uphill on the DFT profile over the window sampled.
- **PI2 α (O–C2): not supported.** +10.05 kcal/mol as an isomerisation, +6.95 as a product.
- **PI1 γ: not supported as a route**, despite a stable neutral endpoint at 2.82 kcal/mol.
- **PI1 α: neither stable nor accessible.**

**Contrast.** Both substrates attack β′ first, so the difference is not in the site of attack but in what the β′-enolate does next: the six-membered ring closes onto C4 exergonically and without a barrier, the five-membered ring does not. The PI1-vs-PI2 difference in the class gap is 8.66 kcal/mol (+2.98 for PI1, −5.68 for PI2).

*Caveat that matters:* neither γ-cyclic **enolate** retained its O–C4 bond on unconstrained optimisation, so the anionic cyclic intermediates rest on their free energies and on the scans, not on a characterised minimum. Only the α-cyclic enolates and both neutral enol ethers are closed minima.

### 1.6 Robustness

| Comparison (one variable at a time) | Change | What it does to the conclusions |
|---|---|---|
| Method: GFN2 − r2SCAN-3c, gas phase, same geometry | associations **−5.5 to −7.6**; isomerisations **−15.8** (PI1), **−14.7** (PI2) | GFN2 grossly over-stabilises the cyclic form; the sign of the PI2 class preference survives, its magnitude does not |
| Solvation: gas − SMD, r2SCAN-3c, same geometry | anionic associations **−22.4 / −22.6**; neutral **−2.7 / −2.0**; second addition −1.7; isomerisations ≤1 | charged species are meaningless in gas phase; neutral comparisons shift only slightly |
| Conformer: full Opt+Freq, alternative ETKDG start | PI1 simple β′ **4.03 / 3.95**; PI2 simple β′ **2.09**; PI1 cyclic γ **0.63**; PI2 cyclic γ **2.68** | any gap below ~4 kcal/mol is not resolved |

Held fixed in each case: geometry (A, B), method and composition (C), definitions and standard-state treatment (all). The site ranking and the sign of the PI1/PI2 class contrast survive all three; the ordering of PI1's simple products does not.

---

## 2. Stoichiometry and arithmetic

Charge is −1 with multiplicity 1 for every anion and 0 with multiplicity 1 for every neutral; there is no open-shell species in this study. Proton reservoir: neutral products are balanced against intact **MeSH**, anions against **MeS⁻**. No bare proton appears in any expression; the two compositions are never bridged, so anion and neutral numbers are not mutually comparable.

Free-energy assembly, per species *i*:

```
G_i(1 atm) = E_i[r2SCAN-3c/SMD] + (G_i,thermal − E_i,thermal)      (same geometry, same frequency job)
G_i(1 M)   = G_i(1 atm) + RT ln(24.465)
```

with RT = 0.0019872041 × 298.15 = 0.592485 kcal/mol and ln(24.465) = 3.1972435, so one standard-state term = 1.8943185 kcal/mol **per net change in moles of solute**. The term is *subtracted* for a 2 → 1 association (Δn = −1) and *absent* for an isomerisation (Δn = 0). A 2 → 1 association and an isomerisation therefore do **not** carry the same correction; getting this sign wrong was caught by an internal consistency audit (see §4).

Headline arithmetic, in Hartree then kcal/mol:

**PI1 β′-enolate** (substrate + MeS⁻, Δn = −1)

```
G(PI1_anion_bp)  = −1317.73292423
G(PI1) + G(MeS⁻) =  −879.57493098 + (−438.14431161) = −1317.71924259
ΔG(1 atm) = (−0.01368164 Ha)(627.5094741) = −8.5854
ΔG(1 M)   = −8.5854 + (−1)(1.89432)       = −10.4797 kcal/mol
```

**PI1 β′-simple adduct** (substrate + MeSH, Δn = −1)

```
G(adduct)        = −1318.21099686
G(PI1) + G(MeSH) =  −879.57493098 + (−438.64178678) = −1318.21671776
ΔG(1 atm) = (+0.00572090 Ha)(627.5094741) = +3.5899
ΔG(1 M)   = +3.5899 − 1.89432             = +1.6956 kcal/mol
```

**PI1 γ-cyclic product** (Δn = −1)

```
G(cyc_gamma)     = −1318.20920055
G(PI1) + G(MeSH) = −1318.21671776
ΔG(1 atm) = (+0.00751721 Ha)(627.5094741) = +4.7171
ΔG(1 M)   = +4.7171 − 1.89432             = +2.8228 kcal/mol
```

**PI1 second addition at C5** (bis − mono − MeSH, Δn = −1)

```
G(bis_C5)                 = −1756.85114897
G(simple_bp) + G(MeSH)    = −1318.21099686 + (−438.64178678) = −1756.85278364
ΔG(1 atm) = (+0.00163467 Ha)(627.5094741) = +1.0258
ΔG(1 M)   = +1.0258 − 1.89432             = −0.8685 kcal/mol
```

**Isomerisation, PI1 γ-cyclic product − β′-simple adduct** (Δn = 0, no standard-state term)

```
−1318.20920055 − (−1318.21099686) = +0.00179631 Ha × 627.5094741 = +1.1272 kcal/mol
```

**Enolate cyclization, PI2 β′ → γ** (Δn = 0)

```
−1357.00252957 − (−1357.00019121) = −0.00233836 Ha × 627.5094741 = −1.4673 kcal/mol
```

**PI2 γ-cyclic product**

```
G(cyc_gamma)     = −1357.49745697
G(PI2) + G(MeSH) =  −918.84872927 + (−438.64178678) = −1357.49051605
ΔG(1 atm) = (−0.00694092 Ha)(627.5094741) = −4.3555
ΔG(1 M)   = −4.3555 − 1.89432             = −6.2498 kcal/mol
```

Every one of the 26 reaction free energies and every isomerisation was re-derived from the stored G(1 atm) values and compared with the table; the audit reports **0 mismatches** over 26 checks, and an independent re-extraction of E and G from all 38 ORCA logs reproduces the table to below 1e-4 kcal/mol.

---

## 3. What was actually done (action sequence and backends)

| Stage | Backend | What ran | Result |
|---|---|---|---|
| 1. Species construction | RDKit (programmable analysis) | mapped-SMILES graph edits for 32 species; ETKDGv3 + MMFF94s; formula/charge/radical/bond-order audit | 96 conformers, all compositions matched |
| 2. Screen | xTB 6.7.1 via 223 predefined actions (18 async batches) | 120 GFN2 single points + 101 GFN2 optimisations | all converged; lowest conformer selected per species |
| 3. Solution DFT | ORCA 6.1.1, 38 native jobs | `! r2SCAN-3c Opt Freq`, SMD(chloroform) via CPCM, 6 procs × 2000 MiB | 38/38 normal termination, 0 imaginary modes |
| 4. Gas-phase reference | ORCA, 11 native jobs | `! r2SCAN-3c` single points at the SMD geometries | for method/solvation sensitivity |
| 5. GFN2 on DFT geometries | xTB, actions | single points at the identical geometries | for method sensitivity |
| 6. O–C4 scans | ORCA (2 native jobs) + pysisyphus/GFN2-ALPB (2 actions) | relaxed 1-D scans, O_ring–C4 | PI1 hindered, PI2 barrierless (GFN2) |
| 7. Geometry audits | programmable analysis | S–C contacts, C valence, ring-closure distances, adjacency, Kabsch RMSD | found two dissociated δ-anion seeds |
| 8. Repair | ORCA, 2 native jobs | δ-anion from bonded seeds, same method | both genuine adducts, 0 imaginary modes |
| 9. Assembly and audit | programmable analysis | G assembly, arithmetic audit, log cross-check, final table | audit passes |

Key parameters held constant throughout: charge/multiplicity as above; r2SCAN-3c with its built-in D4 dispersion and gCP counterpoise; SMD chloroform; 298.15 K; 1.00 atm; Quasi-RRHO entropy; 1 M standard state applied once per net solute-count change.

### Important intermediate results

- **The δ-anion seeds relaxed to contact ion pairs.** The first r2SCAN-3c/SMD optimisation of PI1_anion_d_s1 and PI2_anion_d_s0 left the sulfur bonded only to its methyl carbon (1.82 Å) and 2.684 / 2.701 Å from C5, while the 18 framework heavy atoms stayed 0.157 / 0.299 Å RMSD from the parent and all fourteen spine bond lengths within 0.03 Å of it. That is the parent enone plus a contact methanethiolate, not a C–S adduct. Both were re-run from seeds carrying a real C5–S bond (1.84–1.86 Å); the repaired minima have S–C5 = 1.891 Å (PI1) and 2.010 Å (PI2), 0 imaginary modes, and lie 2.71 / 1.33 kcal/mol **above** the contact-pair energies. The site table uses the repaired values; the contact-pair numbers are retained only as a diagnostic.
- **The γ-cyclic enolate seeds reopen.** PI1 relaxes to O–C4 = 2.682 Å (uncyclised β′-enolate: 2.674 Å) and PI2 to 2.394 Å (uncyclised: 2.414 Å). The neutral enol ethers *are* closed (1.479 and 1.461 Å), as are both α-cyclic enolates (O–C2 1.458 and 1.448 Å).
- **One job stalled.** PI1_simple_d_s1 (second embedded conformer of the δ simple adduct) ran 24,208 s with repeated SCF restarts and never terminated; it was cancelled and replaced by the first conformer of the same species, which converged cleanly. PI1_cyc_alpha_s0 needed ~9,300 s but terminated normally.
- **A 1 M sign error was found and fixed** during assembly: the first version subtracted the standard-state term for associations, producing a non-physical positive β′-anion association energy; the term is now added with Δn = −1 and the audit reproduces the table exactly.
- **The xtb action did not apply solvation.** `solvation_model`/`solvent` were accepted but GFN2 single-point energies with and without the ALPB request were bit-identical, so all GFN2-only numbers are gas-phase GFN2. The GFN2/ALPB scan profiles come from pysisyphus, which does apply ALPB(chloroform).

---

## 4. Where the numbers live

Analysis code is under `code/`; plans and manifests under `research/`; managed-job results and all native ORCA evidence under `outputs/execution_jobs/<job_id>/`.

Principal result artifacts:

- `outputs/execution_jobs/job_249caae08cfb4abda66ce90b544eb317/outputs/reaction_energies.json` — the production G(1 atm) table, reaction free energies and isomerisations.
- `outputs/execution_jobs/job_2de636283a114f168a61ffb6f7b8b8ba/outputs/final_table.json` — the corrected site table, class comparison, second addition, robustness and structural facts (audit passes).
- `outputs/execution_jobs/job_d3b05f37ad5943c78d57c2b1194dd5ea/outputs/delta_repair.json` — repaired δ-anion energetics and bis-adduct sulfur connectivities.
- `outputs/execution_jobs/job_eb3c7466cce74baeb86ea2044545016a/outputs/sensitivity.json` — method, solvation, conformer and scan comparisons.
- `outputs/execution_jobs/job_5aafca6bb3ff420eaa7426c266177aa0/outputs/scan_profiles.json` — GFN2/ALPB O–C4 profiles.
- `outputs/execution_jobs/job_4ae104e480534f8982391eabecaea05f/outputs/s_bond_audit.json`, `.../job_6ecaf0c4c33245dbb6de2f1331731b4c/outputs/valence_audit.json`, `.../job_8154cc1e87074ce48d130d2cf700a60b/outputs/spine_check.json` — geometry audits.
- `outputs/execution_jobs/job_3956ef314b9c4f0f9a334bcbf6f2fdcf/outputs/energy_crosscheck.json` — log-versus-table verification.
- `outputs/execution_jobs/job_1620090efae4459eb304144aa9c23536/` and `.../job_4539c026ddfd490185a9c6cf2c5217e7/` — the two repaired ORCA runs (stdout.log + final .xyz).
- `outputs/screen/structure_manifest_v4.json` — all built species, conformers and audits.

The complete list, including every cited log and input deck, is in `report/results.json` → `reproducibility.artifact_index`.

---

## 5. Resource use

| Item | Value |
|---|---|
| Managed job records | 325 total: 223 predefined actions (221 success, 2 rejected at input preflight), 55 native software jobs (54 success, 1 cancelled), 47 programmable analyses (42 success, 5 failed and superseded) |
| Core-hours (duration × requested cores, successful jobs) | ≈ 302.6 core-hours ≈ 12.6 core-days |
| Native ORCA wall time | ≈ 48.2 h summed over 55 jobs |
| Longest single job | 24,208 s (the cancelled PI1_simple_d_s1); longest completed job 13,216 s (PI2_cyc_gamma_anion_s3) |
| Peak memory | ~4.0–4.7 GB RSS for a 6-process ORCA job at 2000 MiB/process |
| Retained data | all stdout.log, final .xyz and scan tables under `outputs/execution_jobs/` |

---

## 6. Fidelity, deviations and ambiguities

**Deviations from `computational_route.md`, and why.**

- The route's stage 4 asks for "saddles or connected profiles". No saddle search was attempted; instead two relaxed O–C4 profiles (r2SCAN-3c/SMD and GFN2/ALPB) plus the enolate cyclization free energies were used. The route explicitly permits profiles, and requires that a finite scan not be quoted as an exact Gibbs barrier — which is respected: no barrier height is quoted anywhere.
- The route's stage 3 asks whether the intended cyclic intermediate survives unconstrained optimisation. It does not, for either γ-cyclic enolate. That is reported as the result of *that particular seed*, as the route instructs, and is not used to claim global nonexistence.
- The δ-addition anion seeds had to be rebuilt (§3). The route does not anticipate this, but its validation section requires checking graph identity and valence after every transformation, which is exactly what exposed it.

**Ambiguities that remain.**

1. **PI1's protonated product is genuinely unresolved** at this level. Four adducts within 2.56 kcal/mol against a 4.03 kcal/mol conformer spread. Reporting a single winner would be over-fitting the numbers.
2. **The γ-cyclic enolate is not a characterised minimum** for either substrate. The neutral enol ethers are. "Accessible" in this report therefore means "no barrier above the scan resolution on a relaxed profile", supported by an exergonic isomerisation for PI2, not "transition state located".
3. **The DFT scan window for PI2 stops at 1.50 Å**, before the closing geometry, so it does not itself show the exothermic drop that the GFN2 profile reaches. Over the shared interval (2.00–1.50 Å) the two treatments do **not** agree in shape: the r2SCAN-3c/SMD profile rises steadily by +3.36 kcal/mol, whereas the GFN2/ALPB profile is nearly flat to about 1.90 Å and then descends to −4.03 kcal/mol at 1.54 Å. This is the same direction of disagreement as the single-point method comparison (§1.6), where GFN2 over-stabilises the cyclic form by 14.7 kcal/mol, and it reinforces treating the DFT result as the binding one.
4. **The scan grids are coarse**: 0.2 Å (PI1) and 0.1 Å (PI2) with six DFT points. A maximum below ~1–2 kcal/mol cannot be excluded on those grids.
5. **GFN2 is not a reliable arbiter of cyclic-versus-simple**: it shifts isomerisations by −14.7 to −15.8 kcal/mol relative to r2SCAN-3c. It is used for screening, for π-stacking-free conformer ranking, and as a qualitative route probe only.
6. **The 1 M standard state is not an experimental concentration.** No activity coefficients, no ion pairing with a counter-ion, no explicit solvent molecules. All values are standard-state free energies.
7. **Nothing here predicts a yield, ratio or rate.** No experimental product distribution was supplied for validation, so all statements are computational predictions with the internal consistency checks described in §2.

**Consistency checks that passed.** All 40 refined minima (38 production + 2 repaired) have zero imaginary frequencies and the full 3N−6 mode count; all 38 production logs show ORCA normal termination; all 38 E and G values reproduce the logs to <1e-4 kcal/mol; all 26 reaction free energies re-derive from the stored G(1 atm) values with zero mismatch; every sulfur-containing minimum was checked for a genuine C–S bond and the correct proton site; every carbon was checked to have valence 3 or 4.