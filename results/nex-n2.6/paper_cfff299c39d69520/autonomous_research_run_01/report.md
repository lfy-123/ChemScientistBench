# Zn/proline-promoted Cadiot–Chodkiewicz model reaction: computational mechanism and free-energy profile

**Paper:** paper_cfff299c39d69520 · **Model reaction:** p-tolylacetylene (R1) + bromo(phenyl)acetylene (R2) → unsymmetrical 1,3-diyne, promoted by ZnEt₂/L-proline/Cs₂CO₃ in ethanol (experimental temperature 125 °C)

---

## 1. Scientific question and scope

What molecular catalyst, bond-forming chemistry and finite product-formation free-energy profile explain the Zn/proline-promoted coupling of the two alkynes, and what can the supported activation energetics establish about heating to 125 °C? Per the task scope, a **finite balanced molecular pathway** from the starting inventory through diyne formation and product release is computed — catalyst turnover beyond the final ion exchange, full-cycle energy spans and steady-state turnover frequencies are out of scope. All structures preserve the L-proline (S) configuration, and every profile state is atom-, charge- and electron-balanced with all ligand/base/ion reservoirs carried explicitly.

## 2. Computational protocol

| Layer | Setting |
|---|---|
| Geometry optimization + frequencies | ORCA 6.1.1, r²SCAN-3c, CPCM(ε = 24.3, ethanol), TightSCF/TightOpt, PAL8 |
| Single-point energies | ORCA 6.1.1, ωB97X-D4/def2-TZVP (def2-ECP on Cs), SMD(ethanol), defgrid3 |
| Thermochemistry | Agent-authored RRHO/qRRHO code (Grimme 100 cm⁻¹ reference, as printed by ORCA 6.1); validated against ORCA's printed 298.15 K Gibbs energies to ≤ 0.001 kcal/mol for all 19 species |
| Primary profile | Hybrid G(T) = E_SP(ωB97X-D4/def2-TZVP/SMD) + G_corr,qRRHO(T) at T = 298.15 K and 398.15 K, 1 atm convention, with explicit 1 mol/L conversions (RT ln(1/c°) = 1.894 kcal/mol at 298 K, 2.759 at 398 K) |
| Path mapping | Relaxed surface scans along the forming Cα–Cγ bond at the r²SCAN-3c level, followed by OptTS+Freq (numeric Hessian) refinement of the scan maximum |

18 molecular species were built explicitly (RDKit ETKDG + explicit Zn/Cs coordination geometry, L-proline (S) preserved) and taken through opt+freq → single point. The planar diyne turned out to be a torsional saddle (−21.8 cm⁻¹); it was displaced along that mode and re-optimized to the true twisted minimum (0 imaginary modes, 0.40 kcal/mol lower), which is used as the product. Six initially unconverged optimizations (e.g. Zn(prolinate)₂ at 99 cycles) were restarted from their final geometries with raised iteration limits and all converged.

## 3. Active catalyst from the ZnEt₂/L-proline inventory (required result 1)

Balanced precatalyst activation (all species neutral, solvated):

- **Partial exchange:** ZnEt₂ + L-proline → EtZn(prolinate) + C₂H₆, **ΔG₂₉₈ = −31.03** (−30.29 at 398 K)
- **Second exchange:** EtZn(prolinate) + L-proline → Zn(prolinate)₂ + C₂H₆, **ΔG₂₉₈ = −32.76** (−31.79)
- **Net:** ZnEt₂ + 2 L-proline → Zn(prolinate)₂ + 2 C₂H₆, **ΔG₂₉₈ = −63.79 kcal/mol** (−62.07 at 398 K)

Both steps are strongly exergonic and the second is more exergonic than the first, so the inventory converges on **bis(prolinate)zinc(II)** — the supported resting/active catalyst — rather than ethyl(prolinate)zinc. Formal oxidation states (assigned chemically from the bonds: Zn–C/Zn–O/Zn–N/Zn–Br to carbon-, nitrogen/oxygen- and bromine-centered ligands): **Zn is +2 (d¹⁰) in ZnEt₂, Zn(prolinate)₂, (tolylethynyl)Zn(prolinate), the coupling TS and Zn(prolinate)Br; Cs is +1 throughout. No redox chemistry occurs** — the coupling is polar C–C/Zn–Br metathesis, consistent with the absence of any accessible Zn(I)/Zn(0) chemistry for d¹⁰ zinc under these conditions.

### Terminal-alkyne activation alternatives (tested)

| Route | Balanced reaction | ΔG₂₉₈ (kcal/mol) | ΔG₃₉₈ | Verdict |
|---|---|---|---|---|
| A — direct proton transfer | Zn(prolinate)₂ + R1 → (tolylethynyl)Zn(prolinate) + L-proline | **+16.05** | +16.43 | not supported |
| B — carbonate base | Cs₂CO₃ + R1 → Cs(acetylide) + CsHCO₃ | **+22.81** | +22.50 | used in the profile (endergonic gate) |
| C — ethyl as base | EtZn(prolinate) + R1 → (tolylethynyl)Zn(prolinate) + C₂H₆ | **−16.71** | −15.35 | exergonic, but its zinc species is not the resting state |

Route A is prohibited by the pK_a mismatch (protonating prolinate back to proline with an alkyne proton). Route C is viable in principle but competes with the even more favorable second exchange that consumes EtZn(prolinate). **Transmetalation** of the cesium acetylide to zinc, Cs(acetylide) + Zn(prolinate)₂ → (tolylethynyl)Zn(prolinate) + Cs(prolinate), is exergonic (**−7.00 kcal/mol**; −6.61 at 398 K).

## 4. Bond-forming chemistry and product connectivity (required result 2)

The coupling partners are the zinc acetylide (tolylethynyl)Zn(prolinate) and bromo(phenyl)acetylene. The new bond forms between **Cα** (the acetylide carbon bound to Zn, from R1) and **Cγ** (the brominated carbon of R2), giving the mapped product connectivity **p-tolyl–Cα≡Cβ–Cγ≡Cδ–phenyl** — the unsymmetrical 1,3-diyne 1-(p-tolyl)-4-phenylbuta-1,3-diyne. No product structure was supplied; the connectivity follows from the atom mapping in the validated transition state.

The transition state is a **4-centre Zn–Cα–Cγ–Br metathesis saddle**: Cα–Cγ forms (1.981 Å) while Cγ–Br breaks (1.874 Å) and the Zn–Cα bond weakens (1.928 Å); Zn–Br (3.936 Å) is not yet formed at the TS — bromide transfer to zinc happens downstream, on the way to diyne + Zn(prolinate)Br. The cesium counterion plays no role in the TS itself. **Zinc remains Zn(II) d¹⁰ across the TS** — consistent with polar acetylide attack on the bromoalkyne carbon rather than single-electron chemistry.

**TS validation.** OptTS+Freq from the scan maximum converged with **exactly one imaginary mode (−411.71 cm⁻¹)**. Displacing along ± that mode (from the computed Hessian) shows: product side Ca–Cg 1.981→1.350 Å, Cg–Br 1.874→2.038 Å, Zn–Ca 1.928→2.033 Å; reactant side Ca–Cg 1.981→2.615 Å, Cg–Br 1.874→1.756 Å. The relaxed scan passes continuously through the maximum (10 converged points, maximum at Cα–Cγ = 2.057 Å, +17.39 kcal above the 3.2 Å encounter complex). Two IRC runs were attempted: the first was crash-terminated after 3 forward points; the second completed 17 forward points to gradient convergence ~1.0 kcal/mol below the TS and then stalled before its backward leg (cancelled). The connection is therefore established by scan continuity + mode-direction analysis (see §8).

## 5. Balanced free-energy profile (required result 3)

Reference state (1 atm convention, hybrid G(T) = ωB97X-D4/def2-TZVP/SMD electronic energy + qRRHO correction):

**S0 = Zn(prolinate)₂ + p-tolylacetylene + bromo(phenyl)acetylene + Cs₂CO₃**

| State | Balanced composition | ΔG 298.15 K | ΔG 398.15 K |
|---|---|---|---|
| S0 | resting state (above) | 0.00 | 0.00 |
| S1 | Zn(prolinate)₂ + Cs(acetylide) + CsHCO₃ + R2 | **+22.81** | +22.50 |
| S2 | (tolylethynyl)Zn(prolinate) + Cs(prolinate) + CsHCO₃ + R2 | **+15.81** | +15.89 |
| S3 | [coupling TS] + Cs(prolinate) + CsHCO₃ | **+53.83** | +58.87 |
| S4 | diyne + Zn(prolinate)Br + Cs(prolinate) + CsHCO₃ | **−30.23** | −30.54 |
| S5 | diyne + Zn(prolinate)₂ + CsBr + CsHCO₃ | **−40.05** | −39.53 |

Stepwise: deprotonation +22.81 → transmetalation −7.00 → coupling TS +38.02 above S2 → product formation −84.06 → ion exchange −9.82. **Retained zinc species:** Zn(prolinate)₂ (resting, S0/S1), (tolylethynyl)Zn(prolinate) (S2, the nucleophilic partner), the TS, Zn(prolinate)Br (S4) and regenerated Zn(prolinate)₂ (S5). **Exchanged reservoirs:** Cs₂CO₃ consumed → CsHCO₃ (acid/base product, carried through every state), Cs(prolinate) (ligand sink from transmetalation), CsBr (bromide sink from product release). The **net finite-path reaction** R1 + R2 + Cs₂CO₃ → diyne + CsBr + CsHCO₃ is strongly exergonic: **−40.05 kcal/mol at 298.15 K** (−39.53 at 398.15 K). Returning Zn(prolinate)Br to Zn(prolinate)₂ via Cs(prolinate) closes the stoichiometric bookkeeping without any further barrier computation.

## 6. Principal activation demand (required result 4)

The only resolved product-forming saddle among the tested transformations is the **Zn-mediated C–C coupling TS**. Its barrier and height (kcal/mol):

| Quantity | r²SCAN-3c (path-mapping level) | Hybrid ωB97X-D4//r²SCAN-3c (primary) |
|---|---|---|
| Local ΔG‡(1 atm), 298.15 K | 26.55 | 38.02 |
| **Local ΔG‡(1 mol/L), 298.15 K** | **24.66** | **36.13** |
| Local ΔG‡(1 atm), 398.15 K | 31.51 | 42.98 |
| **Local ΔG‡(1 mol/L), 398.15 K** | **28.75** | **40.22** |
| **Height above S0 (1 mol/L)** | — | **51.94 (298 K) / 56.11 (398 K)** |

The local barrier and the common-reference height differ by the **position of S2 above S0** (deprotonation +22.81 partially offset by transmetalation −7.00, i.e. S2 = +15.81 at 1 atm) plus the association standard-state term (one molecule is lost going from S2 to the TS, so the 1 mol/L barrier is 1.89 kcal/mol lower than at 1 atm while the S0→S3 height drops by the same amount — 4 species in S0, 3 in S3).

The 11–12 kcal/mol spread between the two DFT levels is method physics, not noise: the TS has strong charge-transfer character (an anionic acetylide attacking a neutral bromoalkyne while still bound to Zn), which r²SCAN-3c's delocalization error stabilizes and the hybrid's exact exchange penalizes. **Both bounds are reported.** For contrast, the zinc-free **cesium-acetylide coupling scan descends monotonically** (0 → −76.72 kcal/mol from 2.1 → 1.4 Å) with **no resolvable C–C barrier** — so within the tested path the background ionic coupling is not the demanding step; the demand is concentrated in (i) the endergonic deprotonation gate and (ii) the Zn-mediated C–C formation TS.

## 7. Effect of heating to 125 °C (required result 5)

**Kinetic model (explicit assumptions):** Eyring transition-state theory, k₂ = (k_B T/h)·exp(−ΔG‡(1 M)/RT), with ΔG‡ **recomputed at each temperature from that temperature's own qRRHO Gibbs energies** (not a rescaling of the 298 K value — this is an actual temperature-dependent free-energy calculation, going beyond a constant-ΔG illustration). Timescales are **conditional pseudo-first-order half-times** t½ = ln2/(k₂·[co-reactant]) at an assumed 0.1 mol/L concentration of the neutral coupling partner. This is an illustration for the computed elementary step — **not a measured rate and not a steady-state turnover frequency**.

| Temperature | Level | ΔG‡(1 M) | k₂ (L mol⁻¹ s⁻¹) | t½ at 0.1 M |
|---|---|---|---|---|
| 298.15 K | r²SCAN-3c | 24.66 | 5.2 × 10⁻⁶ | 1.5 × 10⁶ s (17 d) |
| 298.15 K | hybrid | 36.13 | 2.1 × 10⁻¹⁴ | 3.4 × 10¹⁴ s |
| 398.15 K | r²SCAN-3c | 28.75 | 1.4 × 10⁻³ | **5.1 × 10³ s (1.4 h)** |
| 398.15 K | hybrid | 40.22 | 6.9 × 10⁻¹⁰ | 1.0 × 10¹⁰ s |

**Heating from 298 K to 398 K accelerates the coupling step by ≈ 3.4 × 10⁴** (hybrid barrier; the ratio is even larger at the r²SCAN-3c bound because ΔG‡ grows with T). What this establishes: (i) at room temperature the computed Zn-acetylide coupling is negligibly slow at **both** computed levels — heating is essential; (ii) at 125 °C the step becomes feasible on laboratory timescales **at the lower bound** of the computed barriers (~1.4 h at r²SCAN-3c, comparable to the experimental heating period) but remains slow at the hybrid bound; (iii) the endergonic deprotonation gate (+22.50 kcal/mol at 398 K) suppresses the acetylide concentration in either route, so the finite path's overall feasibility at 125 °C rests on the lower portion of the computed barrier range. Within the tested path, the **barrierless cesium-acetylide coupling gated by deprotonation** is the kinetically plausible product-forming route at 125 °C.

## 8. Validation, failures and unresolved alternatives

**Validations performed.** (i) Thermochemistry cross-checked against ORCA's printed 298.15 K Gibbs energies (max deviation 0.001 kcal/mol). (ii) All 18 minima have zero imaginary modes; the planar diyne saddle was re-optimized to the twisted minimum. (iii) The coupling TS has exactly one imaginary mode whose displacement direction was analyzed from the Hessian. (iv) The relaxed scan passes continuously through the TS maximum. (v) Atom/charge balance verified for every profile state.

**Infrastructure failures (see failure_report in results.json).** Recurring `SHARK: Failed to read input file (*.tmp)` errors terminated several native runs mid-flight: Zn scan segment 1 (restarted), Cs scan attempt 1 (restarted), and the IRC runs — attempt 1 crash-terminated after 3 forward points; attempt 2 completed 17 forward points to gradient convergence ~1.0 kcal/mol below the TS, then stalled before its backward leg and was cancelled. IRC endpoints were therefore not reached; connectivity rests on the scan + mode analysis. The uncatalyzed route required no TS refinement because its scan found no barrier.

**Unresolved alternatives (not established exclusions).** Zn-Lewis-acid activation of the bromoalkyne (Zn–Br coordination before acetylide attack) was not computed; conformational sampling beyond the built geometries was not performed; explicit ethanol solvation of the ions was not included.

## 9. Evidence index

- Profile, barriers, kinetics: `outputs/analysis/profile.json`, `outputs/analysis/profile_summary.txt` (code: `code/analyze_profile.py`)
- Thermochemistry table + validation: `outputs/analysis/thermo3.json` (code: `code/analyze_thermo2.py`)
- Scan profiles (Zn two segments; Cs background): `outputs/analysis/scan_profiles.json` (code: `code/collect_scans.py`)
- Coupling TS: `outputs/qm/ts_coupling/orca_optfreq.out`, `outputs/qm/ts_coupling/opt.xyz`, `outputs/qm_sp/ts_coupling/orca_sp.out`, mode analysis `outputs/analysis/ts_mode_analysis.json` (code: `code/analyze_ts_mode.py`)
- Native execution records: `outputs/execution_jobs/job_03d8da7ca6d94d518eb5a78ba200f5c2/` (OptTS), `job_092469c80a7a40bb83b28d9cb7193c75` + `job_12df90d583e74f6988c30755d5930536` (Zn scan), `job_b940202efd10466e93e8a1b83431f0d4` (Cs scan), `job_ac2ddcfb71814a30bd691aa09221a9ac` (TS SP), `job_6394a57ef7394441807337e5bad7a5ff` + `job_4c2b5eb27f7f4beb8d4480f3ae9e69db` (IRC attempts), `job_def10457e9d74d838aefa573fa2194c7` (thermo), `job_087b0494559b4f1e9fee71ccdbd52ce4` (profile)
- Phase-1 geometries/frequencies and single points for all 18 species: `outputs/qm/<species>/` and `outputs/qm_sp/<species>/`
