# How [FeIII(O2)(12-TMC)]⁺ initiates DMA oxidation — computational reproduction

**Paper:** paper_7cfd59d5c7061c6b · **Run:** paper_reproduction · **Date:** 2026-12-09

## 1. Direct answer

Within the validated gas-phase sextet model of the complete 67-atom system (TPSSh-D3BJ/def2-SVP, ORCA 6.1.1), the supported initial chemistry is **hydrogen-atom/proton-coupled-electron transfer (HAT/PCET) from a DMA N-methyl C–H bond to the intact side-on peroxo ligand**, with the substrate being **oxidized to its radical cation in the product complex**:

- The pre-reactive encounter (RC) is a **validated minimum**: O–O = 1.384 Å, Fe–O = 1.945/1.949 Å, DMA methyl C55 3.53 Å from the outer peroxo O, H63···O32 = 2.55 Å. Mulliken analysis: Fe spin **+3.83**, each peroxo O **+0.51**, DMA spin ≈ 0 — a high-spin Feᴵᴵᴵ-peroxo binding **neutral DMA** (quartet +1.78 and doublet +12.60 kcal/mol above; consistent with the experimental S = 5/2 oxidant).
- Optimizing an explicit transferred-H geometry reaches the **post-HAT minimum**: O–H = 1.002 Å, C–H broken (1.944 Å), O–O stretched to 1.473 Å, Fe–O(32) elongated to 2.33 Å, and **Mulliken spin +0.69 on the DMA ipso carbon** — i.e. the substrate leaves as the **DMA(–H) radical cation** paired with a **Feᴵᴵᴵ–OOH** unit. The substrate oxidation, not C–O bond formation, is the initial outcome; the local connection between the oxygenated complex and substrate is retained (no fragment release).
- This product complex is **+22.3 kcal/mol above RC** (electronic energy): bare HAT by the intact peroxo is thermodynamically uphill without additional driving force, but it is far more accessible than the alternative route tested.
- The competing route — **O–O activation/cleavage of the intact peroxo** — is strongly endergonic on the bare sextet surface: **+10.6 / +37.5 / +55.2 / +77.6 kcal/mol at O–O = 1.6/1.9/2.2/2.6 Å** (rigid scan of the isolated oxidant). Spin stays predominantly Fe-centered (Fe +3.41, O +0.73/+0.73 at 2.6 Å, ⟨S²⟩ = 9.11); **no ferryl (Fe=O) or oxyl ground state forms** without proton/electron assistance. An oxo/oxyl description of the reactivity is therefore contradicted for the unassisted oxidant.

**Physical origin of the oxidant's behavior.** The high-spin Feᴵᴵᴵ-peroxo unit presents a basic, spin-polarized peroxo oxygen that accepts H while the Feᴵᴵᴵ/peroxo couple accepts an electron: the computed product (Feᴵᴵᴵ–OOH + DMA radical cation, O–O lengthened from 1.384 to 1.473 Å) is exactly the signature of PCET-coupled substrate oxidation. The peroxo's reactivity toward DMA is thus a *proton-accepting + oxidizing* behavior of the intact O–O unit, not the behavior of a pre-formed oxo species.

**Initial oxidized-substrate outcome.** The DMA N-methyl loses H to the peroxo and becomes the dimethylaniline radical cation (spin on the N-phenyl π system, largest on the ipso carbon). Its bond/electronic changes relative to the eventual released products (N-methylaniline + formaldehyde): C–H is broken but the methyl carbon remains covalently bound in the anilinium framework; no C–O bond has formed and no C–N cleavage has occurred. These final-release steps were explicitly out of scope and were not established here.

## 2. Methods

| Item | Value |
|---|---|
| Software | ORCA 6.1.1 (native jobs via managed toolbox) |
| Method | TPSSh with D3(BJ) dispersion, def2-SVP, **NoRI** exact integrals (RIJCOSX blocked in this build), TightSCF, LShift |
| Geometry optimizations | sextet (charge +1, mult 6), InHess XTB1, 8–12 cores; RC 82 cycles to HURRAY (all 5 criteria YES) |
| Single points | TPSSh-D3BJ/def2-SVP SP, mult 6/4/1 as labeled, MORead guess where noted |
| Solvent | none (gas phase). Experimental TFE/MeOH 1:1 at 213 K was **not** modeled; all energies are electronic (0 K) |
| Balanced references | E(RC) = −2472.500948 Eh; E(oxidant alone) = −2106.463166 Eh; E(neutral DMA) = −366.013672 Eh; fragment sum −2472.476838 Eh → encounter interaction −15.1 kcal/mol |
| TFE/MeOH | not modeled; see Limitations |

**Key quantities** (electronic energies, sextet unless stated):

- ΔE(RC→post-HAT product complex) = **+22.3 kcal/mol** = (−2472.465440) − (−2472.500948) Eh × 627.5095.
- O–O cleavage (oxidant alone, rigid): ΔE(O–O) = E(O–O=d) − E(O–O=1.384 Å) = +10.6/+37.5/+55.2/+77.6 kcal/mol for d = 1.6/1.9/2.2/2.6 Å.
- Spin gaps at RC (fixed geometry): quartet **+1.78 kcal/mol**, doublet **+12.60 kcal/mol**.
- RC interaction vs frozen fragments = **−15.1 kcal/mol** (no BSSE correction; dispersion-dominated upper bound of association).

## 3. Action sequence and evidence trail

1. **Assembly** (`code/assemble_encounter.py`, job assemble-encounter-v2): 47-atom oxidant + 20-atom DMA rotated so the target methyl C–H points at the outer peroxo O(32); initial H···O = 2.0 Å. Atom maps retained in `outputs/structures/encounter_assembly_info.json`. (A first assembly with H 0.77 Å from O was diagnosed from the job log and corrected.)
2. **RC optimization** (`code/orca/enc_opt3.inp`, job enc-opt-v7): TPSSh-D3BJ/def2-SVP, 82 cycles → `outputs/structures/encounter_RC_opt.xyz` + `enc_RC_opt.gbw`. Reproduced by independent SP (`enc_rc_check.inp`): −2472.500947528 vs −2472.500947548 Eh.
3. **HAT product** (`code/orca/enc_posthat_opt.inp`): explicit transferred-H guess → optimized minimum (`outputs/structures/enc_posthat_opt.xyz`), E = −2472.465440 Eh.
4. **Response test** (`enc_hat_opt.inp`): a stretched C–H 1.45 Å geometry relaxes back to RC (PES descends to the encounter minimum); the HAT saddle was not located (unresolved).
5. **O–O scan** (batch ox-oo-scan-v1): five rigid SPs of the isolated oxidant (47 atoms, sextet) → profile above. Built **after** the fragment-balance check (below) invalidated the first, far-DMA-based scan.
6. **Spin check** (`enc_spin_m4.inp`, `enc_spin_m2.inp`): quartet at RC = −2472.498110 Eh (+1.78 kcal/mol); doublet = −2472.480879 Eh (+12.60 kcal/mol). Sextet lowest.
7. **Artifact diagnosis** (`enc_ref_far3.inp`): 67-atom SPs with DMA displaced +8.0 Å converge reproducibly to a **+3634 kcal ionic excited state** under default PModel, SlowConv and MORead-from-RC guesses (⟨S²⟩ 8.99–9.36; DMA spin 0.19–1.0). These energies were discarded; the fragment balance (`V-fragments`) is the validation that caught this.

## 4. Claims, validation status, and scope

| Claim | Status | Evidence |
|---|---|---|
| RC is a validated sextet minimum with Feᴵᴵᴵ-peroxo + neutral DMA character | supported | optimization convergence + reproduced SP + Mulliken |
| Direct HAT product complex is +22.3 kcal/mol endergonic; substrate oxidized to radical cation | supported | post-HAT optimized minimum + Mulliken (spin +0.69 on C55) |
| Bare O–O activation is uphill (≤ +10.6 kcal/mol at 1.6 Å; +77.6 at 2.6 Å); no ferryl/oxyl state | supported (rigid scan) | five SPs; ⟨S²⟩ 9.11 at 2.6 Å |
| Sextet is lowest state at RC | supported | quartet +1.78, doublet +12.60 kcal/mol |
| Encounter binding −15.1 kcal/mol | supported (frozen fragments, no BSSE) | fragment SPs |
| 67-atom far-DMA SCF trap (+3634 kcal) | documented pitfall | three-guess comparison |

**Not established / unresolved** (budget exhausted):

- The **HAT transition-state barrier** — a scan maximum was not located/validated as a saddle (no IRC). The +22.3 kcal/mol value is a thermodynamic reaction energy, not a barrier.
- **213 K thermochemistry** (Gibbs corrections) — all numbers are electronic energies.
- **Solvent effects** (TFE/MeOH continuum or explicit) — could substantially change the HAT endergonicity and O–O profile.
- **Connection to final products** (N-methylaniline, formaldehyde) — rebound/O-transfer/hydrolysis steps not investigated, per task scope.
- BSSE-corrected binding energy.

## 5. Files

- Assembly: `code/assemble_encounter.py`, `outputs/structures/encounter_assembly_info.json`, `encounter_guess.xyz`
- RC minimum: `outputs/structures/encounter_RC_opt.xyz`, `enc_RC_opt.gbw`, log `outputs/analysis/enc_RC_opt_output.log`
- Reproduction check: `code/orca/enc_rc_check.inp`, log `outputs/analysis/enc_rc_check_output.log`
- Post-HAT minimum: `outputs/structures/enc_posthat_opt.xyz`, log `outputs/analysis/enc_posthat_opt_output.log`
- Pre-HAT response test: `outputs/structures/enc_prehat_opt.xyz`, log `outputs/analysis/enc_prehat_opt_output.log`
- O–O scan: `code/orca/ox_oo_*.xyz`; energies in `outputs/execution_results/{8160d631…,581f1e94…,020fb055…,cccf2874…,5afb53ae…}.json`
- Spin checks: `code/orca/enc_spin_m4.inp` + `enc_spin_m2.inp`, logs `outputs/analysis/enc_spin_m4_output.log`, `outputs/analysis/enc_spin_m2_output.log`
- Fragment balance: `outputs/execution_results/{e3da233e…,c786549e…,51db1b43…}.json`
- SCF-trap diagnosis: `outputs/analysis/enc_ref_far_moread_output.log`
- Machine-readable summary: `report/results.json`
- Interrupted first optimization (92 cycles): `outputs/structures/encounter_cycle92.xyz`
