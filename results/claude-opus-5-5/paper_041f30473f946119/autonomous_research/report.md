# Molecular Excited-State Account of BO-QAD Delayed Emission and Partner-Dependent Binary Film Emission

## Direct Answer

BO-QAD shows delayed fluorescence through **high-energy reverse intersystem crossing (hRISC)**: the conventional T1-based RISC channel is closed (ΔE_ST = 0.45 eV, thermally inaccessible at 298 K), but upper triplets T3 and T5 lie within 32–59 meV of S1 and carry 1.07 and 0.81 cm⁻¹ spin-orbit coupling to S1 respectively (computed quasi-degenerate DoSOC TDA-PBE0/def2-SVP). The different orbital parentage of T3 versus S1 (qadCore→qadCore vs oxaborin/arylLink→qadCore) satisfies the El-Sayed orbital-change criterion and explains the enhanced SOC.

In each of the four binary systems, BO-QAD and its partner form a face-to-face **intermolecular charge-transfer exciplex** (1CT/3CT nearly degenerate, ΔE ≤ 0.047 eV), and delayed emission arises from exciplex RISC. The partner-dependent emission red-shift (DMAC-DPS 552 nm < TCTA 578 nm < TAPC 590 nm < m-MTDATA 671 nm) is controlled by the **partner HOMO energy**: a shallower partner HOMO raises the CT state (blue-shift), a deeper partner HOMO lowers it (red-shift). The computed 1CT energies and the orbital alignment gap Δ_DA reproduce the film emission ordering with R = 0.969 and 0.941 respectively (slope ≈ 0.41; gas-phase vertical spread compressed ~2.4× relative to the condensed-phase film).

---

## 1. Scientific Question

What molecular excited-state account explains the delayed emission of BO-QAD and the partner-dependent emission changes in its four binary systems (DMAC-DPS, TCTA, TAPC, m-MTDATA)?

---

## 2. Calculation Pipeline

### 2.1 Molecular identity and conformers
- **Code:** `code/build_monomers.py`; **Job:** `job_b6b03b3f77bb497798d2d7d7ed49aeb1`
- RDKit ETKDGv3 (seed 20261213, 60 confs) + MMFF94 / UFF (B-containing BO-QAD uses UFF)
- All five formulas and formal charges matched the supplied identities
- BO-QAD: 2 distinct conformers retained; partners: 1–2 conformers each
- Conformer geometries: `outputs/structures/`

### 2.2 PBE0-D3(BJ)/def2-SVP S0 geometry optimizations
- **Software:** ORCA 6.1.1
- **Keywords:** `! PBE0 D3BJ def2-SVP def2/J RIJCOSX TightSCF Opt`, `%geom maxiter 300`, charge 0, multiplicity 1
- **Jobs:** `job_ed8b484615c04ae18a953850ff8bc875` (BO-QAD conf0), `job_9c013cf0221b4b2abbb7992abd63206c` (conf1), plus TCTA, TAPC, m-MTDATA, DMAC-DPS
- All six converged normally. BO-QAD conf1 is 0.10 kcal/mol lower than conf0 at PBE0 (reversal of GFN2 order); differences in excited-state properties are ≤ 0.005 eV — both conformers treated as degenerate

### 2.3 Monomer TDA excited states
- **Keywords:** `! PBE0 D3BJ def2-SVP def2/J RIJCOSX TightSCF`, `%tddft tda true nroots 10 triplets true maxdim 7`, `%output Print[P_MOs] 1`
- **Input decks:** `code/orca/BO_QAD_conf0_pbe0_tda_sp.inp`, etc.
- **Monomer jobs:** BO-QAD conf0 `job_4ccbb4af2cee40ccb3820fd14b9e7b4f`; conf1 `job_a852a67a130f4bde9ddc376ba2a5718d`; TCTA `job_b681760c59e04780848ecf1920729e9b`; TAPC `job_be0c85dcbf1c4e18bcac6245e58f3b24`; m-MTDATA `job_a8e2eff8e31d4924b5a9eda684eac834`; DMAC-DPS `job_9520ca84e53344909744eda16b973192`
- **Analysis:** `code/analysis/parse_all.py` → `outputs/analysis/exciplex_summary.json`

### 2.4 BO-QAD orbital fragment characterization
- **Code:** `code/analysis/boqad_orbital_fragments_v3.py`; **Job:** `job_590be09cef7c488aa5409a2c4ffbeb4b`
- Topological RDKit assignment: oxaborin (rings containing B + O bonded to B), qadCore (fused ring system containing N), carbonyl (C=O not in oxaborin), tBu, arylLink
- Squared MO coefficients from ORCA print block; overlap neglected
- Output: `outputs/execution_jobs/job_590be09cef7c488aa5409a2c4ffbeb4b/outputs/analysis/boqad_orbital_fragments_v3.json`

### 2.5 Spin-orbit couplings (BO-QAD)
- **Input deck:** `code/orca/BO_QAD_conf0_pbe0_tda_soc.inp`; **Job:** `job_d0574e2276454dd39d8625701d1298a7`
- Keywords: same as §2.3 plus `dosoc true printlevel 2` in `%tddft`; SOMF operator
- Same geometry and 10S/10T state space as plain TDA; nprocs 16

### 2.6 Pair geometry screening
- **Code:** `code/build_pairs.py` (SVD-plane face-to-face stacking, N-donor orientation, Bcore and QADcore sites, 3 rotations each = 24 starts)
- **GFN2-xTB opt:** xTB 6.7.1, `--opt normal`, charge 0, uhf 0; 24 jobs listed in `research/xtb_pair_jobs.tsv`
- **Ranking:** `code/analysis/xtb_pair_ranking_v4.py`; output `outputs/execution_jobs/job_d7d07420ebbf4425bcd5e46ee12ec623/outputs/analysis/xtb_pair_ranking.json`
- Bcore preferred for all 4 partners by 3.4–9.3 kcal/mol; one dissociated geometry (TCTA Bcore_rot2) excluded

### 2.7 Pair TDA excited states
- **Input decks:** `code/orca/BOQAD_*_pbe0_tda_sp.inp`; nprocs 10; nroots 10 singlets + 10 triplets; MO print
- BO-QAD atoms 0–87 in every pair file; partner atoms 88+
- **Jobs:** DMAC-DPS `job_f531a9b0151f493689d2eed3a667f54b`; TCTA `job_42fd9f4d02e94fe59785209da92d024d`; TAPC `job_8aa0d0562e1a4495b979df7e284be6ac`; m-MTDATA `job_f8bbe03e9ad8472796f7523d7553c1f3`
- **Alignment analysis:** `code/analysis/parse_all.py` → `outputs/analysis/exciplex_summary.json`

### 2.8 Stacking-site check
- Best QADcore geometry for DMAC-DPS (3.37 kcal/mol above Bcore at GFN2)
- **Input:** `code/orca/BOQAD_DMAC_DPS_QADcore_rot1_pbe0_tda_sp.inp`; **Job:** `job_685b76fbe46c457087d27d7f8f13a3b7`

---

## 3. Key Numerical Results

### 3.1 BO-QAD isolated monomer (TDA-PBE0/def2-SVP, vertical, gas phase)

| State | Energy (eV) | f | Main config (contribution) | Orbital parentage |
|-------|------------|---|---------------------------|-------------------|
| S1 | 3.130 | 0.0151 | 177→178 (97%) | oxaborin/arylLink → qadCore/carbonyl |
| S2 | 3.302 | 0.134 | 176→178 (91%) | — |
| T1 | 2.679 | 0 | 176→178 (92%) | qadCore/carbonyl → qadCore/carbonyl |
| T2 | 2.848 | 0 | 177→179 (83%) | — |
| T3 | 3.071 | 0 | 173→178 (67%) | qadCore/carbonyl → qadCore/carbonyl |
| T4 | 3.098 | 0 | 177→178 (72%) | oxaborin/arylLink → qadCore/carbonyl |
| T5 | 3.163 | 0 | 170→178 (47%) | qadCore → qadCore/carbonyl |

ΔE_ST(S1−T1) = 0.451 eV; ΔE(S1−T3) = 0.059 eV; ΔE(S1−T4) = 0.032 eV; ΔE(T5−S1) = +0.033 eV

Frontier orbital energies (KS PBE0/def2-SVP): HOMO(177) = −6.099 eV; LUMO(178) = −2.390 eV

### 3.2 Spin-orbit coupling matrix elements BO-QAD (DoSOC, SOMF)

| Pair | ΔE(T−S1) eV | |SOCME| cm⁻¹ |
|------|-------------|-------------|
| T1, S1 | −0.451 | 0.49 |
| T3, S1 | −0.059 | **1.07** |
| T4, S1 | −0.032 | 0.42 |
| T5, S1 | +0.033 | **0.81** |

T3 combines the smallest energy gap with the largest SOC; T5 is thermally accessible from above. Both are superior hRISC pathways compared to T1 (inaccessible by ~18 kT at 298 K).

### 3.3 BO-QAD frontier orbital fragment character

| Orbital | oxaborin | qadCore | carbonyl | arylLink | tBu |
|---------|----------|---------|---------|----------|-----|
| HOMO-1 (176) | 1.2% | **85.6%** | 11.3% | 1.5% | 0.1% |
| HOMO (177) | **42.6%** | 5.5% | 0.3% | **47.2%** | 3.4% |
| LUMO (178) | 1.4% | **63.7%** | **28.9%** | 5.3% | 0.0% |
| LUMO+1 (179) | **33.6%** | 22.5% | 2.3% | 37.3% | 2.8% |

T1 config (176→178): qadCore to qadCore/carbonyl. S1 config (177→178): oxaborin/arylLink to qadCore/carbonyl. The orbital change condition for SOC is met.

### 3.4 Partner isolated properties (TDA-PBE0/def2-SVP)

| Partner | HOMO (eV) | T1 (eV) | T1 > BO-QAD T1? |
|---------|-----------|---------|------------------|
| m-MTDATA | −4.756 | 2.833 | yes |
| TAPC | −5.068 | 3.209 | yes |
| TCTA | −5.544 | 3.103 | yes |
| DMAC-DPS | −5.593 | 2.868 | yes |

All partner T1 lie above BO-QAD T1 (2.679 eV): no downhill triplet energy transfer to partners.

### 3.5 Pair CT state energies (TDA-PBE0/def2-SVP, vertical, GFN2 Bcore geometries)

| Partner | 1CT S1 (eV) | f | ΔE(1CT−3CT) eV | ΔE(3LE−1CT) eV | Exp peak nm | Exp peak eV |
|---------|------------|---|----------------|----------------|-------------|-------------|
| DMAC-DPS | 2.695 | 1.54×10⁻³ | 0.047 | −0.001 | 552 | 2.246 |
| TCTA | 2.394 | 6.3×10⁻⁴ | 0.014 | +0.266 | 578 | 2.145 |
| TAPC | 2.142 | 5.5×10⁻⁴ | 0.002 | +0.523 | 590 | 2.101 |
| m-MTDATA | 1.753 | 1.1×10⁻³ | 0.007 | +0.911 | 671 | 1.848 |

3LE = BO-QAD local triplet; negative ΔE(3LE−1CT) for DMAC-DPS means 3LE lies slightly below 1CT.

### 3.6 Orbital alignment gap Δ_DA (declared convention)

Δ_DA = ε(lowest virtual MO with >50% BO-QAD weight) − ε(highest occupied MO with >50% partner weight) in each pair model; KS orbital energies, eV; not a Gibbs energy or driving force.

| Partner | Δ_DA pair (eV) | Δ_DA isolated (eV) | Δ_DA − E_1CT (eV) |
|---------|---------------|-------------------|--------------------|
| DMAC-DPS | 3.130 | 3.202 | 0.435 |
| TCTA | 2.940 | 3.154 | 0.546 |
| TAPC | 2.565 | 2.678 | 0.423 |
| m-MTDATA | 2.264 | 2.366 | 0.511 |

### 3.7 Correlations with experimental film emission

| Quantity | R | slope | intercept (eV) | max |resid| (eV) |
|----------|---|-------|----------------|---------------------|
| E_1CT vs exp | 0.969 | 0.412 | 1.161 | 0.059 |
| Δ_DA(pair) vs exp | 0.941 | 0.412 | 0.962 | 0.082 |
| Δ_DA(monomer) vs exp | 0.920 | 0.389 | 0.976 | 0.083 |
| E_1CT vs Δ_DA(pair) | 0.989 | 1.020 | −0.534 | 0.071 |

All energies in eV. Experimental film: BO-QAD:partner 1:1 mass ratio, 298 K, excitation 385 nm.

### 3.8 GFN2-xTB stacking-site ranking

Bcore preferred for all 4 partners (3.4–9.3 kcal/mol). Stacking-site sensitivity check for DMAC-DPS: QADcore 1CT S1 = 2.307 eV vs Bcore 2.695 eV (Δ = 388 meV), confirming site choice as a primary source of absolute uncertainty.

---

## 4. Conclusions

**C1 — BO-QAD isolated hRISC:** T1 at 2.68 eV (ΔE_ST 0.45 eV) is thermally inaccessible. Upper triplets T3 (59 meV below S1, |SOCME| 1.07 cm⁻¹) and T5 (33 meV above S1, 0.81 cm⁻¹) provide efficient hRISC. The orbital change T3: qadCore→qadCore vs S1: oxaborin/arylLink→qadCore satisfies El-Sayed's rule.

**C2 — Exciplex formation in binary systems:** All four pairs form weakly emissive 1CT exciplexes (f ≤ 0.002) with ³CT essentially degenerate (ΔE ≤ 0.047 eV), enabling exciplex RISC and delayed emission. The BO-QAD 3LE (~2.68 eV) is invariant to partner.

**C3 — Partner-dependent emission red-shift:** Partner HOMO controls 1CT energy and hence emission wavelength (R = 0.969 for 1CT vs film peak). The gas-phase trend is preserved in the solid state but compressed ~2.4× by dielectric stabilisation and geometric relaxation not modelled here.

**C4 — What transfers across the series vs what is model-dependent:** Invariant: partner HOMO → 1CT ordering; ΔE(1CT-3CT) small for all partners; BO-QAD 3LE fixed at ~2.68 eV. Model-dependent: absolute 1CT energies (site sensitivity ~400 meV); linear slope from gas-phase to film.

---

## 5. Corrections and Failures

- v1 fragment assignment mis-filed the second oxaborin ring oxygen as a carbonyl (first-neighbour heuristic); corrected in v2 (ring-based rule) and v3 (topological merge of ring systems). The HOMO fragment character changed from 22% oxaborin (v1) to 43% oxaborin (v3).
- xTB log energy parser used `split()[-1]` which returned `|` from the table delimiter; fixed to regex `TOTAL ENERGY\s+(-?\d+\.\d+)\s*Eh` in v4.
- ORCA pair input with `$new_job` block rejected (staged file absent); split into separate opt and TDA jobs.
- Two analysis jobs (xTB ranking v1/v2) returned `partial` compliance status due to dynamic input name construction; redesigned with explicit `ctx.input()` calls (v4: compliant).
- DoSOC pair jobs for DMAC-DPS and m-MTDATA were submitted; their outputs are not cited in this report (completion not verified before report writing).

---

## 6. Limitations

1. Pair geometries are GFN2-xTB, not DFT; CT energies may shift 0.1–0.4 eV on DFT relaxation.
2. Only the lowest-energy stacking motif per partner treated at DFT level; site sensitivity quantified for DMAC-DPS only (~400 meV).
3. Gas-phase vertical calculations; solid-state dielectric stabilisation and geometric relaxation compress the 1CT spread ~2.4× in experiment.
4. Fragment localization without overlap integrals is approximate.
5. TDA-PBE0 may underestimate ΔE(1CT-3CT) for CT states; SOMF SOC carries ~factor-2 uncertainty in absolute magnitudes.
6. The 2 wt% BO-QAD/mCP isolated-emitter context is not modelled explicitly.

---

## 7. Output Files

| Path | Contents |
|------|----------|
| `report/results.json` | Structured scientific evidence in schema research-submission/v1-20261014 |
| `outputs/analysis/exciplex_summary.json` | Complete monomer and pair energetics, alignment gaps, correlations |
| `outputs/execution_jobs/job_590be09cef7c488aa5409a2c4ffbeb4b/outputs/analysis/boqad_orbital_fragments_v3.json` | BO-QAD orbital fragment character |
| `outputs/execution_jobs/job_d7d07420ebbf4425bcd5e46ee12ec623/outputs/analysis/xtb_pair_ranking.json` | GFN2-xTB pair energy ranking |
| `outputs/structures/pairs/BOQAD_*_gfn2.xyz` | GFN2-optimized pair geometries used for DFT |
| `outputs/execution_jobs/job_*/stdout.log` | Native ORCA and xTB logs for all calculations |
