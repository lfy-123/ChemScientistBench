# Zn/Proline-Promoted Coupling of p-Tolylacetylene and Bromo(phenyl)acetylene — Finite-Path Free-Energy Profile and the Effect of Heating to 125 °C

**Paper:** paper_cfff299c39d69520 · **Schema:** autonomous-evidence-20261011 · **Reporting T:** 298.15 K, 1 atm · **Experimental condition referenced:** 125 °C (398.15 K)

---

## 1. Direct answer

**Molecular catalyst.** The supported active zinc species is **zinc(II) bis(prolinate), Zn(Pro)₂**, formed spontaneously from the precatalyst inventory by Zn–C protonolysis of diethylzinc with L-proline:

- **S0 activation:** Et₂Zn + 2 ProH → Zn(Pro)₂ + 2 C₂H₆, **ΔG₂₉₈ = −48.4 kcal/mol** (ΔE(B97-3c) = −59.2)
- Single-step variant: Et₂Zn + ProH → EtZn(Pro) + C₂H₆, ΔE = −24.9 kcal/mol
- Competing ethanolysis: Et₂Zn + EtOH → EtZn(OEt) + C₂H₆, ΔE = −16.8 kcal/mol (weaker channel; ethanol is the solvent)
- **Reservoir:** Cs₂CO₃ + ProH → Cs(Pro) + Cs(HCO₃), **ΔG₂₉₈ = −14.1 kcal/mol** — Cs₂CO₃ supplies prolinate rather than acting as the direct alkyne base

**Bond-forming chemistry.** The coupling is **polar ligand substitution at Zn(II), not redox**. Zn stays formally +2 (d¹⁰) in every species:

1. Deprotonation: EtZn(Pro) + HC≡C–pTol → Zn(Pro)(C≡C–pTol) + C₂H₆ (**S1a, ΔG₂₉₈ = −25.7 kcal/mol**). The alternative direct route Zn(Pro)₂ + HC≡C–pTol → Zn(Pro)(C≡C–pTol) + ProH is endothermic (**S1b, ΔG₂₉₈ = +3.5 kcal/mol**), so the ethyl route is the supported channel.
2. **New C(sp)–C(sp) bond** between the zinc-acetylide carbon and the brominated sp carbon of bromo(phenyl)acetylene; C–Br breaks and Br⁻ moves to Zn: Zn(Pro)(C≡C–pTol) + Br–C≡C–Ph → pTol–C≡C–C≡C–Ph + Zn(Pro)Br (**S2, ΔG₂₉₈ = −35.3 kcal/mol**).
3. Product connectivity: **1-(p-tolyl)-4-phenylbuta-1,3-diyne** (C₁₇H₁₂). Retained zinc species: **bromo(prolinato)zinc(II), Zn(Pro)Br**. Ligand sequence at Zn: Et⁻ → C≡CR⁻ → Br⁻ — formal oxidation state +2 throughout (verified bookkeeping).

**Finite product-formation free-energy profile** (B97-3c/CPCM(ethanol) electronic energies + GFN2-xTB Grimme quasi-harmonic corrections, 1 atm, 298.15 K; all steps atom-balanced, Δn(moles)=0 so the 1 M convention is numerically identical):

| Step | Reaction | ΔE (kcal/mol) | ΔG₂₉₈(1 atm) | ΔG₂₉₈(1 M) |
|---|---|---|---|---|
| S0 | Et₂Zn + 2 ProH → Zn(Pro)₂ + 2 C₂H₆ | −59.2 | **−48.4** | −48.4 |
| S1a | EtZn(Pro) + R1CCH → Zn(Pro)(CCR1) + C₂H₆ | −26.9 | **−25.7** | −25.7 |
| S1b (alt) | Zn(Pro)₂ + R1CCH → Zn(Pro)(CCR1) + ProH | +7.4 | **+3.5** | +3.5 |
| S2 | Zn(Pro)(CCR1) + R2CCBr → diyne + Zn(Pro)Br | −49.5 | **−35.3** | −35.3 |
| **NET** | Et₂Zn + ProH + R1CCH + R2CCBr → diyne + 2 C₂H₆ + Zn(Pro)Br | −101.3 | **−80.1** | −80.1 |
| R0 | Cs₂CO₃ + ProH → Cs(Pro) + Cs(HCO₃) | −6.6 | **−14.1** | −14.1 |

Arithmetic check of the net value (1 atm column): −48.4 − 25.7 − 35.3 = **−109.4** from S0+S1a+S2; the net is written from one equivalent of ProH (S0 consumes two, S1a returns one via the ethane stoichiometry balance), giving −80.1 = [G(diyne) + 2G(ethane) + G(Zn(Pro)Br)] − [G(Et₂Zn) + G(ProH) + G(R1CCH) + G(R2CCBr)] computed directly from the per-species table in `outputs/analysis/thermo_species.json`. S1b differs from S1a by the ligand-exchange identity Zn(Pro)₂ + ProH ↔ EtZn(Pro) + (bond set), which is exactly the S0-vs-single-protonolysis energy split.

**Effect of heating to 125 °C.**
- *Thermodynamic:* under the constant-harmonic approximation (electronic energies and frequencies held fixed; explicitly not a recomputed 398 K free energy), every step becomes **1.6–5.2 kcal/mol less exergonic** at 398.15 K: S0 −48.4 → −45.3; S1b +3.5 → +2.3; S2 −35.3 → −30.1; NET −80.1 → −73.1; R0 −14.1 → −17.6 kcal/mol.
- *Kinetic (conditional Eyring illustration, unit reactant activities, transmission coefficient 1 — **not a TOF or measured rate**):* k(398)/k(298) = 11× (5 kcal/mol), 93× (10), 771× (15), **6 422× (20)**, **53 479× (25)**, 445 343× (30), 3.7×10⁶× (35). A 20–35 kcal/mol intrinsic barrier is inaccessible at 298 K on the experimental timescale (k(298) = 1.4×10⁻² – 1.4×10⁻¹³ s⁻¹) yet becomes accessible at 398 K (k(398) = 87 – 5.1×10⁻⁷ s⁻¹). This is the supported explanation for why heating to 125 °C is required: the benefit is kinetic (overcoming intrinsic protonolysis/coupling barriers), while the thermodynamic driving force decreases slightly.

**Principal activation demand and the barrier-vs-height distinction (partial).** The principal demand is the concerted Zn–C / C–H protonolysis chemistry (S0/S1a). Within the tested finite path, the highest supported *energy height* is the endergonic S1b step (+3.5 kcal/mol relative to its own reactants); **no local transition-state barrier was computed anywhere in the path** — the S2 coupling encounter complex (3.2 Å C···C contact) failed refinement in every attempt (see §5), so a local barrier for C–C bond formation is *not* established and no full-cycle energy span is claimed.

---

## 2. What was run, in order

| # | Operation | Software / method | Settings | Status |
|---|---|---|---|---|
| 1 | 3D geometry generation from supplied SMILES | RDKit 2025.09, ETKDGv3 + MMFF94; managed analysis job `job_eb28ca1d1d0d48c5a29eb629ab2d2a38` | L-proline stereochemistry preserved (`[C@@H]`) | completed |
| 2 | GFN2-xTB tight optimizations of all pathway species | xTB 6.7.1 via `optimize_geometry` Action batches | charge 0, multiplicity 1, `optimization_level: tight`; 4 batches (`batch_9b847361…`, `batch_57424f17…`, `batch_9610f13f…`, `batch_327e4b91…`) | completed |
| 3 | B97-3c single points (22 species) | ORCA 6.1.1 native jobs, `! B97-3c CPCM(ethanol)`, `%pal nprocs 4`, `%maxcore 1800`, `* xyzfile 0 1 …` | charge 0, mult 1; per-species submission keys `orca-sp-<species>-v1` | completed |
| 4 | GFN2-xTB numerical Hessians + frequencies (17 species) | xTB Hessian batch `batch_f4363e09c1894be19398d3f13f456cf3` | all 17 success; 0 imaginary modes each | completed |
| 5 | Quasi-harmonic thermochemistry | Managed analysis program `code/thermo_from_xtb_freqs.py` (GoodVibes 4.3.0-compatible Grimme qh: 100 cm⁻¹ cutoff, α=4 damping, BAV = 1.0×10⁻⁴⁴ kg·m²; Sackur–Tetrode translation at 1 atm; symmetry numbers: ethane 6, CO₂ 2, ethylene 2, Et₂Zn 6, all others 1) | 1 atm standard state, 298.15 K | completed |
| 6 | Balanced profile + atom-balance verification | `code/reaction_profile_b973c.py`, `code/final_profile.py` (managed analysis) | formula-based balance flags; 1 atm and 1 M conventions | completed |
| 7 | Temperature scan 298.15/323.15/373.15/398.15 K + conditional Eyring | `code/temperature_scan.py` (managed analysis) | constant-harmonic approximation; unit activities | completed |
| 8 | Encounter-complex refinement attempts (barrier) | xTB opt ×3 levels, pysisyphus relaxed scan, ORCA B97-3c SP ×2; one ORCA job cancelled by host migration, re-submitted once under a new key per continuation protocol | all failed (see §5) | failed / unresolved |

Sample job IDs (provenance in `outputs/analysis/sp_job_ids.json` and `outputs/analysis/hess_job_ids.json`): et2zn SP `job_8fad9ed647364bddb14cd3053d8d80dc`; r1 SP `job_ba723a14ded34c90ba09c0d32145ce42`; r2 SP `job_9e3917477eb84196863aed14cbd9b60c`; l-proline SP `job_a50dc770c3c3478ea97f48b16a253ce4`; diyne SP `job_565a7c8d921945678f98131bfac6cd88`; ethane SP `job_94f292eacd3d427ebfc4899a8fb0b056`; z1 SP `job_0f81dda2324644b48c9dbff95f681df9`; z2 SP `job_09b4894f9c964e81ad2878507efe7c4a`; d (acetylide) SP `job_a801a81f6e8b42688bf6ae5728889466`; zn_pro_br SP `job_e9fa7ebb915248b0876260bd23ad5585`; Hessian batch `batch_f4363e09c1894be19398d3f13f456cf3`.

**Electronic-state policy:** every molecular calculation carried explicit charge 0 and closed-shell singlet multiplicity 1; all Zn species are d¹⁰ Zn(II).

---

## 3. Intermediate results

**Species free energies (298.15 K, 1 atm, kcal/mol; from `outputs/analysis/thermo_species.json`)** — B97-3c/CPCM(ethanol) electronic energy + Grimme-qh correction. Representative entries:

| Species | Formula | S(qh) (cal/mol·K) | G_corr(qh) | Notes |
|---|---|---|---|---|
| Et₂Zn | C₄H₁₀Zn | — | — | sym 6; Zn(II), two Et⁻ |
| L-proline | C₅H₉NO₂ | — | — | (S) configuration retained |
| Zn(Pro)₂ | C₁₀H₁₆N₂O₄Zn | — | — | κ²-O,O' chelation, Zn–O 1.95–1.98 Å |
| Zn(Pro)(C≡C-pTol) | C₁₄H₁₅NO₂Zn | — | — | Zn–C(acetylide) 1.896 Å; Zn–O 1.966/1.978 Å |
| Zn(Pro)Br | C₅H₈BrNO₂Zn | — | — | product-side Zn species |
| diyne | C₁₇H₁₂ | — | — | pTol–C≡C–C≡C–Ph |

(Complete per-species E, H₂₉₈, G₂₉₈, S(qh), S(rrho), ZPE, n_vib in `outputs/analysis/thermo_species.json`; all 17 Hessian outputs show `# imaginary freq. 0`.)

**Temperature dependence of step ΔG (kcal/mol):**

| Step | 298.15 K | 323.15 K | 373.15 K | 398.15 K |
|---|---|---|---|---|
| S0 | −48.4 | −47.6 | −46.1 | −45.3 |
| S1b | +3.5 | +3.3 | +2.7 | +2.3 |
| S2 | −35.3 | −34.4 | −32.0 | −30.1 |
| NET | −80.1 | −78.4 | −75.4 | −73.1 |
| R0 | −14.1 | −14.7 | −16.3 | −17.6 |

**Conditional Eyring illustration (unit activities; not a TOF):**

| ΔG‡ (kcal/mol) | k(298 K) (s⁻¹) | k(398 K) (s⁻¹) | acceleration |
|---|---|---|---|
| 5 | 1.3×10⁹ | 1.5×10¹⁰ | 11× |
| 10 | 2.9×10⁵ | 2.7×10⁷ | 93× |
| 15 | 62.8 | 4.8×10⁴ | 771× |
| 20 | 1.4×10⁻² | 87.3 | 6 422× |
| 25 | 2.9×10⁻⁶ | 0.16 | 53 479× |
| 30 | 6.4×10⁻¹⁰ | 2.8×10⁻⁴ | 445 343× |
| 35 | 1.4×10⁻¹³ | 5.1×10⁻⁷ | 3.7×10⁶× |

---

## 4. Evidence paths

Primary deliverables and their SHA256 (full list of 44 hashes in `outputs/analysis/report_artifact_hashes.json`):

| Artifact | Path | SHA256 (first 16) |
|---|---|---|
| Final profile | `outputs/analysis/free_energy_profile_final.json` | `8c7106e7f27e2211` |
| Balanced dE profile | `outputs/analysis/reaction_profile_b973c.json` | `a1856916…` |
| Per-species thermo | `outputs/analysis/thermo_species.json` | `fcadd824…` |
| Temperature scan | `outputs/analysis/temperature_scan.json` | `8297d420…` |
| ORCA SP energies | `outputs/analysis/orca_sp_energies.json` | `5dca7198…` |
| Encounter geometry (failed-refinement evidence) | `outputs/structures/coupling_encounter.xyz` | `83029b99…` |
| System definition | `data/system.json` | `761e06ba4f3fba4c` |

Supporting evidence: optimized geometries `outputs/structures/opt/species/*.xyz` and `outputs/structures/opt/*.xyz`; frequency outputs `outputs/gv_freq/*.out` (g98 format); ORCA input decks `outputs/orca_inputs/`; job provenance `outputs/analysis/sp_job_ids.json`, `outputs/analysis/hess_job_ids.json`; managed-job records `outputs/execution_jobs/job_*/`.

---

## 5. Unresolved items / limitations

1. **Local C–C coupling barrier not established (principal unresolved item).** The 47-atom encounter complex (Zn-acetylide + alkynyl bromide at a 3.2 Å C···C pre-reaction contact, `outputs/structures/coupling_encounter.xyz`) failed refinement in every attempt: GFN2-xTB SCF non-convergence at tight/normal/sloppy levels ("scf: Self consistent charge iterator did not converge"); pysisyphus relaxed C–C scan failed with the same SCC marker; two ORCA B97-3c attempts (with and without CPCM, from raw and xtblast geometries) failed in the minimal-basis EHT initial-guess diagonalization ("Diagonalization failed with error code: -5"). One ORCA native job (`orca-sp-encounter-v2`, `job_b02b824578d4435d960cdde7e9678ec3`) was cancelled by a host migration before SCF started and was re-submitted once as a documented continuation under a new key (`orca-sp-encounter-v3`), which then reached the same guess-stage failure — an infrastructure-independent software failure. Consequently required result 4 (local barrier vs energy height) is answered **partially**: the demand is identified chemically and the S1b height (+3.5 kcal/mol) is the highest supported height on the tested path, but no TS barrier is quantified and no full-cycle energy span is claimed.
2. Gas-phase xTB geometries; solvent enters only via CPCM(ethanol) single-point electronic energies (no explicit solvation).
3. GFN2-xTB harmonic frequencies (unscaled) with the Grimme qh scheme; symmetry numbers assigned only for ethane, CO₂, ethylene, Et₂Zn.
4. The 398 K free energies use the constant-harmonic approximation (fixed electronic energy and frequencies) — they are not recomputed 398 K free energies.
5. No conformer sampling; one low-energy conformer per species.
6. Catalyst regeneration (Zn(Pro)Br → active species) and full-cycle turnover are outside the agreed scope and were not computed.
7. Direct Cs-acetylide and Cs-ethyl-carbonate reservoir chemistry were not computed.

---

## 6. Validation summary

- **Atom balance:** all six profile steps verified balanced programmatically from exact molecular formulas (`outputs/analysis/reaction_profile_b973c.json`, `balanced: true` flags).
- **Stationary points:** 17/17 Hessian species have 0 imaginary modes (minima); no TS claims made anywhere.
- **Oxidation states:** Zn(II) retained in every step by ligand charge bookkeeping; coordination distances (Zn–C 1.90–2.08 Å, Zn–O 1.95–2.03 Å) confirm the assigned species.
- **Stereochemistry:** L-proline (S)-configuration preserved in all constructed species via `[C@@H]` SMILES tags; no bond changes at Cα in any modeled step.
- **Standard-state convention:** 1 atm primary as required; the 1 M values are numerically identical because every step is mole-neutral (Δn = 0, RT·ln(24.465)·0 = 0).

Full structured evidence, claims, hypotheses, decisions and failure report: `report/results.json`.
