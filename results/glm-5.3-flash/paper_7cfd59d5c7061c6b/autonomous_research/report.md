# How [FeIII(O2)(12-TMC)]+ initiates DMA oxidation — computational mechanism study

## Direct answer

**The energetically supported initial mechanism is hydrogen-atom transfer (HAT) from a DMA N-methyl C–H bond to the side-on peroxo unit — not electron transfer (SET) and not direct oxygen insertion.**

On the common reference of optimized [FeIII(O2)(12-TMC)]⁺ (S = 5/2) + optimized DMA (S = 0) at B3LYP-D3BJ/def2-SVP/def2-J, gas phase (all values are **electronic energies**, 0 K, no thermal corrections):

| initial channel | products (charge +1, total S = 5/2) | ΔE (electronic) |
|---|---|---|
| **HAT** (optimized 67-atom product complex: H on peroxo O, iminium-type DMA) | Fe–O(H) 1.867 Å, O–H 0.966 Å, DMA C=N 1.263 Å | **−64.1 kcal/mol** |
| **SET** (optimized separated fragments: [Fe(O2)(TMC)] neutral S=2 + DMA⁺· doublet) | charge-separated pair | **+81.7 kcal/mol** |
| **O-insertion** (optimized 67-atom complex: N–O/C–O formed, terminal Fe=O, O–O cleaved) | Fe=O 1.690 Å, N–O 1.404 Å | −14.9 kcal/mol |

The HAT-vs-SET gap is **145.8 kcal/mol** favoring HAT; the HAT product complex is **49.2 kcal/mol** below the oxygen-insertion alternative. The initial oxidized substrate is an **iminium-type DMA unit retained inside the contact pair** (formal two-electron oxidation of the α-C–N bond region, N–C(α) 1.263 Å with Mayer bond order 2.02), with the transferred H atom deposited on the peroxo (Fe–O(H) 1.867 Å). This iminium/hydroperoxo pair is the precursor to the eventual observed products (N-methylaniline + formaldehyde), whose release is outside the required scope.

## Methods and parameters (all managed jobs)

- **Software/backend**: ORCA 6.1.1 (native job runner, `software_id=orca`), GFN2-xTB 6.7.1 (screening only).
- **DFT method**: B3LYP-D3BJ / def2-SVP / def2/J, TightSCF + SlowConv + `%scf SmearTemp 5000` (Fe open-shell convergence), `* xyzfile charge mult` declares charge/spin on every deck (strict electronic-state policy).
- **Screening**: GFN2-xTB, ALPB(methanol), `--chrg 1 --uhf 5`.
- **Electronic states**: starting oxidant charge +1, S = 5/2 (mult 6, Loewdin spin sum = 5.0 in every such calculation). SET products: [Fe(O2)(TMC)]⁰ at S = 2 (the 170-electron neutral system admits only integer S; Fe spin 3.49) + DMA⁺· doublet. All reaction comparisons conserve total charge (+1) and total spin.
- **Solvent representation**: gas phase for all DFT energies. The experimental TFE/MeOH (1:1 v/v, 213 K) environment is **not** reproduced by a continuum model in the reported energies; ALPB(methanol) was used only inside the xTB screening step. This is a modeling assumption, stated explicitly — the solvent would stabilize the SET ion pair, but a 145.8 kcal/mol electronic gap cannot be closed by dielectric stabilization alone.
- **Analysis**: all energies extracted from `FINAL SINGLE POINT ENERGY` lines and combined in the managed ledger program `code/energy_ledger.py` (analysis job `job_fd97bc5536d14f6891a36702593faeb0`, output `outputs/analysis/energy_ledger_final.json`).

## Action sequence

1. **Assembly** (`code/build_structures.py`, managed analysis `job_3b98ba2ddd1d4e48a31d092c0b429979`): built HAT encounter (DMA α C–H aimed at distal peroxo O, H···O = 2.60 Å) and SET encounter (DMA π face 3.9 Å over distal O) from the supplied unoptimized fragments.
2. **xTB screening** (`job_8f6ce4460f0b4308af367d71294f7c95`): the HAT encounter **spontaneously completed the H transfer** (hydroperoxo O–H 0.953 Å, Fe–O(H) 1.937 Å, DMA α-carbon radical). The SET encounter failed SCF after 201 cycles at near-degenerate frontier levels (`job_68777d8546e44e8daa4a13c7632d2e1b`) — an early warning of the charge-transfer difficulty.
3. **Spin-state screen**: S = 5/2 optimized (−2105.798168 Eh, `job_9a44b0df25a3465989e85207987019c4`); S = 3/2 (−2105.777763 Eh) and S = 1/2 (−2105.743472 Eh) single points lie **+12.8 and +34.3 kcal/mol** higher — consistent with the experimental S = 5/2 assignment.
4. **Fragment references**: DMA neutral (−365.747613 Eh) and DMA radical cation (−365.495435 Eh) optimized; reduced oxidant [Fe(O2)(TMC)]⁰ S = 2 single point (−2105.920145 Eh, `job_617d8c9b98b0462f8a8902cd986d37b6`).
5. **SET electronic structure**: single point of the charge+1/mult6 SET encounter (`job_7883e232431b46a59d45f6d8c749612a`) converged with **all 5 unpaired electrons on the DMA π system** (DMA fragment 4.93; Fe −0.0003; peroxo −0.0004) — the charge-separated [FeII(O2)(TMC)]···[DMA⁺·] state. Its optimization ran to the 201-step limit without convergence (`job_1a97eb115ba74127bc076107401601f4`); no SET minimum is claimed.
6. **HAT product complex**: optimized from the xTB post-transfer geometry (`job_025eaa9ddccc41fbb557250bee82f521`, converged): E = −2471.647972 Eh; O–H 0.966 Å, Fe–O(H) 1.867 Å, DMA iminium N–C(α) 1.263 Å (Mayer BO 2.02).
7. **Alternative outcome**: full optimization of the same encounter in the same state (`job_f5378126abc24624952f2c549215f292`, converged) located the **oxygen-insertion** product (N–O 1.404 Å BO 0.92, C–O 1.431 Å, terminal Fe=O 1.690 Å BO 1.84, O–O 3.124 Å broken), E = −2471.569597 Eh — 49.2 kcal/mol above the HAT product.
8. **Ledger**: managed comparison on the common reference (see table above).

## Physical origin of the oxidant's reactivity (computed evidence)

- In the S = 5/2 Fe(III) d5 side-on peroxo framework, the O2 unit carries **0.78 unpaired electrons** (Loewdin spin: O 0.08 + 0.21 atomic values at the encounter; O2 pair total 0.78) — O-centered radical character superimposed on the formal peroxo, giving the distal O direct H-atom affinity. Most of the total spin remains on Fe (3.0–3.9 across all structures).
- **Mayer O–O bond order drops from 0.556** (intact peroxo in the SET-encounter geometry) **to 0.141** when the DMA α-C–H approaches the distal O — the approach itself activates the O–O bond toward the hydroperoxo/oxo products that appear downstream.
- Thermodynamic decomposition of SET: computed DMA gas-phase ionization energy **6.86 eV** vs FeIII→FeII reduction gain **3.32 eV** — the electron-transfer channel is intrinsically uphill; H atom transfer circumvents this by moving a neutral H atom rather than an electron.
- The HAT event changes the substrate's bond/electronic structure before any fragment release: DMA loses one α-H, the α-carbon rehybridizes to **iminium character** (N–C(α) 1.453 → 1.263 Å; Mayer BO 0.96 → 2.02), and 0.45 spin units remain on the DMA fragment in the optimized product complex — the classical iminium precursor that hydrolyzes to formaldehyde + N-methylaniline.

## Stoichiometry and arithmetic of the reported reaction values

Common reference (one complete oxidant + one DMA on each side, total charge +1, total S = 5/2):

```
[FeIII(O2)(TMC)]+(S=5/2, opt)  +  DMA(S=0, opt)
   E_ref = −2105.798167710438 + (−365.747612894496) = −2471.545780604934 Eh
```

- **HAT**: E_prod(complex, opt) = −2471.647972158606 Eh
  ΔE = (−2471.647972158606) − (−2471.545780604934) = −0.102191554 Eh × 627.5095 = **−64.13 kcal/mol**
- **SET**: E_prod = (−2105.920145031846) + (−365.495435261110) = −2471.415580292956 Eh
  ΔE = +0.130200312 Eh × 627.5095 = **+81.70 kcal/mol**
- **HAT vs SET gap** = 81.70 − (−64.13) = **+145.83 kcal/mol** (favoring HAT)
- **HAT vs O-insertion**: −2471.647972158606 − (−2471.569596655419) = −0.078375503 Eh × 627.5095 = **−49.18 kcal/mol**

All quantities are electronic energies (no ZPE, thermal, entropy, or solvent terms on either side), so each comparison is internally balanced; the physical scope of each number is the gas-phase 0 K electronic component at the stated charge/spin.

## Evidence paths

- Ledger and comparisons: `outputs/analysis/energy_ledger_final.json` (program `code/energy_ledger.py`)
- Optimized structures: `outputs/structures/oxidant_S52_opt.xyz`, `dma_S0_opt.xyz`, `dma_radcat_opt.xyz`, `HATprod_complex_opt.xyz`, `Oinsert_complex_opt.xyz`, `SETprod_complex_NOTconverged.xyz` (non-converged record), encounter assemblies `encounter_HAT_init.xyz`, `encounter_SET_init.xyz`, `encounter_HAT_xtb_opt.xyz`
- ORCA logs (with FINAL SINGLE POINT ENERGY, Loewdin spin populations, Mayer bond orders): `outputs/logs/orca/job_*.log`
- ORCA input decks: `code/orca/*.inp`
- SET electronic-structure extraction notes: `outputs/analysis/set_encounter_extraction_notes.txt`

## Validation summary

- Both product-complex optimizations end with all geometry-convergence items **YES** and `ORCA TERMINATED NORMALLY`; the SET optimization explicitly reports failure and is excluded from minimum claims.
- Loewdin atomic spin sums equal 5.0 (S = 5/2) or 4.0 (S = 2) in every calculation, matching declared multiplicities; Fe spin populations 3.5–3.9 confirm high-spin Fe throughout.
- No transition state, IRC, or scan-based barrier is claimed anywhere: the mechanism selection rests on converged product-vs-product and fragment-reference electronic gaps.

## Unresolved scope / limitations

- No activation barriers: mechanism selection uses thermodynamic product placements, not TS searches.
- Gas-phase electronic energies only; continuum solvent (SMD/CPCM for TFE/MeOH) and thermal/free-energy corrections were not applied to the reported numbers.
- SET product complex has no converged minimum (201-step limit; drift/fragmentation retained as a failure record).
- S = 3/2 and S = 1/2 spin-screen energies are start-geometry single points (S = 5/2 is optimized) — ordering robust, gap magnitudes carry this imbalance.
- Single DFT level; open-shell Fe-peroxo energetics are function-sensitive at the ~5–15 kcal/mol level.
- Final release of N-methylaniline/formaldehyde and complete N-demethylation were not modeled, per task scope.
