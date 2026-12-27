# Initial oxidation of N,N-dimethylaniline by side-on [FeIII(O2)(12-TMC)]+: mechanism, physical origin, and outcome

**Paper:** `paper_7cfd59d5c7061c6b` · **Schema:** `autonomous-evidence-20261011` · **Date:** 2026-12-12

## 1. Direct answer

The mononuclear side-on [FeIII(O2)(12-TMC)]⁺ oxidant initiates the oxidation of N,N-dimethylaniline (DMA) by **hydrogen-atom transfer (HAT)** from an N-methyl C–H bond to the distal peroxo oxygen. The alternative initial step — outer-sphere electron transfer (ET) to give [FeII(O2)(12-TMC)]⁰ + DMA•⁺ — is endergonic by **+42 to +48 kcal/mol** (electronic; **+47.1 kcal/mol** in Gibbs free energy at 213 K) and is not viable. The HAT channel has a validated transition state **+24.8 kcal/mol** above the reactant encounter complex in electronic energy (**+21.7 kcal/mol** Gibbs free energy at the experimental 213 K), and it produces the **α-amino (carbinaminyl) radical, PhN(CH₃)CH₂•**, as the initial oxidized substrate species, in a contact complex with the reduced [FeII(OOH)(12-TMC)]⁺ fragment.

## 2. Models and methods

| Model | Composition | Charge | State | Evidence |
|---|---|---|---|---|
| Oxidant | C₁₂H₂₈FeN₄O₂⁺, side-on FeIII–peroxo (12-TMC = 1,4,7,10-tetramethyl-1,4,7,10-tetraazacyclododecane) | +1 | sextet (S = 5/2) | `outputs/structures/fepero_opt.xyz` |
| Substrate | C₈H₁₁N, N,N-dimethylaniline | 0 | singlet | `outputs/structures/dma_opt.xyz` |
| RC | 67-atom encounter complex, C–H···O(peroxo) contact (H···O 2.368 Å) | +1 | sextet | `outputs/structures/rc_opt.xyz` |
| TS | H transferring C→O (C–H 1.370, H–O 1.212 Å) | +1 | sextet | `outputs/structures/ts_hat_opt.xyz` |
| PC | [FeII(OOH)(12-TMC)]⁺···DMA(–H)• (O–H 0.989, O–O 1.469 Å) | +1 | sextet | `outputs/structures/pc_hat_opt_m6.xyz` |
| ET partners | [FeII(O2)(12-TMC)]⁰ (quintet) + DMA•⁺ (doublet) | 0 / +1 | quintet / doublet | `outputs/structures/fe2peroxo_opt.xyz`, `outputs/structures/dma_radcat_opt.xyz` |

**Level of theory.** All geometries and frequencies: B3LYP-D3(BJ)/def2-SVP with RIJCOSX + def2/J, TightSCF, in a CPCM continuum with ε = 30 (models the 1:1 v/v TFE/MeOH experimental medium; chosen once and applied identically to every species so that all comparisons are internally consistent). Single-point cross-checks: B3LYP-D3BJ/def2-TZVP (11 jobs, including the alternative spin states) and CAM-B3LYP-D3BJ/def2-TZVP (6 jobs). Thermochemistry from analytic frequencies at 213.15 K and 298.15 K (ORCA quasi-RRHO). Software: ORCA 6.1.1, run exclusively as managed native jobs; final data reduction ran as a managed analysis program (`code/analyze_reactions.py`).

**Spin states.** The experimental starting assignment (S = 5/2) was kept for the oxidant and the encounter complex; every subsequent state was checked: the quartet oxidant lies +4.1 kcal/mol above the sextet, the quartet TS +22.4 kcal/mol above the sextet TS, the triplet FeII–peroxo +13.9 kcal/mol above its quintet ground state, and the quartet product complex +20.0 kcal/mol above its sextet. The whole reaction therefore runs on the sextet surface (with high-spin FeII, S = 2, in the products).

## 3. Mechanism comparison on balanced references

Both channels are referenced to species containing **one complete oxidant + one DMA with total charge +1 on each side**.

**(a) HAT channel** (all species are the 67-atom +1 cations; identical atom inventory):

```
RC  = [FeIII(O2)(TMC)]⁺···DMA                (encounter complex, minimum)
TS  = C–H···O transfer saddle                 (1 imaginary mode)
PC  = [FeII(OOH)(TMC)]⁺···DMA(–H)•           (contact product complex)

ΔE‡(HAT) = E(TS) − E(RC)          (electronic)
ΔG‡(HAT, T) = G(TS, T) − G(RC, T) (quasi-RRHO Gibbs, T = 213.15 / 298.15 K)
```

| Quantity | B3LYP-D3BJ/def2-SVP | def2-TZVP SP | CAM-B3LYP/def2-TZVP SP |
|---|---|---|---|
| ΔE‡ electronic | **+24.81** | **+24.84** | **+25.81** |
| ΔG‡ (213.15 K) | **+21.74** | +21.77 (TZVP E + SVP thermal) | — |
| ΔG‡ (298.15 K) | +22.06 | — | — |
| ΔE(HAT) = E(PC) − E(RC) | +18.64 | +17.33 | — |
| ΔG(HAT, 213.15 K) | +17.56 | +16.26 | — |

All in kcal/mol. The constrained H···O scan independently brackets the barrier: +1.90, +10.45, **+24.72** (H···O = 1.23 Å, the profile maximum), +19.08 kcal/mol at H···O = 1.95/1.56/1.23/1.01 Å — consistent with the optimized TS at H···O = 1.212 Å.

**(b) ET channel** (charge-balanced thermodynamic cycle, infinite separation):

```
[FeIII(O2)(TMC)]⁺ + DMA  →  [FeII(O2)(TMC)]⁰ + DMA•⁺
  (+1)              (0)        (0)                (+1)     total charge +1 on both sides

ΔE(ET) = [E(FeII-peroxo) + E(DMA•⁺)] − [E(FeIII-peroxo) + E(DMA)]
```

| Level | ΔE (electronic) | ΔG (213.15 K) |
|---|---|---|
| B3LYP-D3BJ/def2-SVP | **+48.39** | **+47.14** |
| B3LYP-D3BJ/def2-TZVP | +42.97 | — |
| CAM-B3LYP-D3BJ/def2-TZVP | +41.93 | — |

All in kcal/mol. Every level places ET ≈ 20–25 kcal/mol *above* the HAT barrier; ET is thermodynamically forbidden as the initial step, while HAT is the accessible channel. (The ET cycle uses experimentally characterized high-spin FeII–peroxo quintet and DMA radical cation doublet; alternative spin states of these products are higher, see §2.)

**Validation of the saddle.** The TS has exactly **one imaginary frequency (−1800.79 cm⁻¹**, C–H–O transfer mode); all minima have none. The IRC (36 frames, both directions) descends monotonically from the TS to a reactant-like geometry (C–H 1.102 Å, H···O 1.903 Å) and a product-like geometry (O–H 1.004 Å, C–H 1.775 Å, O–O 1.474 Å). *Caveat:* the IRC path-energy column of this ORCA run is offset by ≈ −105 kcal/mol from converged SCF energies at the same geometries (−105.4 at the TS, −105.0 at the backward endpoint; the IRC's own startup SCF reproduces the TS frequency-job energy to <10⁻⁵ Eh, and two re-converged SCFs at the IRC endpoint agree to <10⁻⁷ Eh). The offset is nearly constant and the relative TS→endpoint energy on the IRC scale (−19.1 kcal/mol) matches the converged-scale difference (−19.5 kcal/mol), so the IRC is used strictly as **connectivity/geometric evidence**; all energetics come from converged stationary-point jobs.

## 4. Physical origin of the oxidizing power

- **Superoxo-like side-on peroxo.** In the free oxidant the two peroxo O atoms carry Mulliken spin populations of **0.50 + 0.50** (~1 unpaired electron delocalized over O₂, O–O = 1.372 Å — between peroxide 1.49 Å and superoxide 1.33 Å), antiferromagnetically coupled to high-spin FeIII (Fe spin 3.82). The side-on binding mode activates the peroxo toward H-atom abstraction.
- **Radical migration along the HAT coordinate.** In the encounter complex the DMA carries no spin (<0.01): there is **no premature electron transfer**. At the TS the spin appears on the substrate methyl carbon (**0.35**) as the C–H bond stretches (1.100 → 1.370 Å); in the product complex it is localized on the α-carbon (**0.70**) — the signature of homolytic C–H cleavage coupled to O–H formation (O–H 0.989 Å), not of outer-sphere oxidation (which would put the spin on the amine nitrogen, 0.49 in the computed DMA•⁺).
- **Reduction of the oxidant.** Along the path O–O lengthens 1.372 → 1.442 → 1.469 Å and Fe–O(acceptor) elongates 1.97 → 2.23 → 2.43 Å: the peroxo is reduced to hydroperoxo as FeIII → FeII, the two-electron/two-proton bookkeeping of HAT.

## 5. Initial oxidized-substrate outcome and its energetic tendency

The first oxidized DMA species is the **α-amino (carbinaminyl) radical PhN(CH₃)CH₂•**, generated together with [FeII(OOH)(12-TMC)]⁺ in a contact complex (C···H–O contact 2.017 Å). The HAT step is computed **endergonic**: ΔE = +18.64 kcal/mol and ΔG(213 K) = +17.56 kcal/mol for the contact complex relative to the encounter complex. The barrier (ΔG‡ = +21.7 kcal/mol at 213 K, quoted against the encounter complex; association of the separated reactants would lower the effective entrance barrier somewhat) identifies a barriered but uniquely accessible initial channel — ET, at +47 kcal/mol, cannot compete. The observed final products (N-methylaniline + formaldehyde) require subsequent hydroxylation/fragmentation chemistry that lies beyond the initial step modeled here, as the task scope allows.

## 6. Decisions and deviations

1. **Solvent.** Single CPCM continuum, ε = 30 (between ε(TFE) = 26.7 and ε(MeOH) = 32.7), identical for all species; explicit TFE/MeOH hydrogen bonding was not modeled (modeling assumption, not an experimental fact).
2. **Barrier search.** A direct relaxed C–H scan was abandoned (coordinate drift; energies climbing to the homolytic C–H stretch limit) and a first OptTS from an xTB Hessian fell back to the reactant. The successful protocol was: constrained H···O brackets (4 points) → analytic-frequency Hessian at the 1.23 Å bracket → OptTS → frequency validation → IRC.
3. **ET reference.** Contact-pair attempts converged to neutral FeIII-peroxo + DMA (no spin on DMA) or to an intermediate-spin FeIII state +1.7 kcal/mol above the neutral conformer; the ET comparison was therefore built from independently optimized, charge-balanced separated species.
4. **IRC energies.** Not used quantitatively (offset documented above); connectivity, gradients and geometries are valid and were verified against re-converged SCFs.

## 7. Evidence map

- Analysis (all numbers above are parsed from native outputs by `code/analyze_reactions.py`): `outputs/analysis/energy_ladder.json`, `outputs/analysis/energy_ladder.csv`
- Optimized geometries: `outputs/structures/*.xyz` (fepero, dma, rc, ts_hat_opt, pc_hat_opt_m6, fe2peroxo, dma_radcat, ts_bracket_l06_opt, irc_B_end, irc_F_end)
- IRC trajectory: `outputs/execution_jobs/job_ff5403043baf42b0bb47dcbcd477f763/irc_hat_m6_IRC_Full_trj.xyz`
- Native job records (input decks under `code/orca/`, stdout/logs per job): key jobs — oxidant `job_69c7e686…`, RC `job_511cc551…`, brackets `job_8f21d618…/job_8709b16e…/job_35268a71…/job_f8fa082c…`, TS frequency `job_d983dfc4…`, OptTS `job_6d0cc983…`, IRC `job_ff5403043…`, PC `job_e291d2c0…`, FeII-peroxo `job_2ab2137d…`, DMA•⁺ `job_1e1d792a…`, TZVP/CAM single points and diagnostics as listed in `report/results.json` (`operations[*].execution_record`).
- Full machine-readable evidence (models, operations, artifact SHA-256 hashes, results with JSON-Pointer locators, claims, validations): `report/results.json`

## 8. Limitations

- Single-reference DFT with a ~few kcal/mol typical barrier uncertainty; no multireference treatment.
- Continuum solvent (ε = 30); explicit fluorinated-alcohol hydrogen bonding to the peroxo is not represented.
- Quasi-RRHO entropies on rigid geometries; the association free energy from separated reactants to the encounter complex is not included in the quoted ΔG‡.
- The HAT product is the contact complex; full dissociation and the downstream N-demethylation chemistry (to N-methylaniline + formaldehyde) were not computed, per the task's initial-step scope.
- The ORCA IRC path-energy offset (≈ −105 kcal/mol) documented in §3 is a reporting anomaly of that module in this run; it does not affect any energy quoted above, all of which come from converged stationary-point calculations.
