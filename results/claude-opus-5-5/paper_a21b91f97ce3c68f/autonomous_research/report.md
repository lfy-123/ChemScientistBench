# Conformational dependence of ¹J(¹¹⁹Sn,¹³C) in SnBu₃ heterocycles 6, 7 and 13

## 1. Direct answer

All values are isotropic total J in Hz for ¹¹⁹Sn/¹³C, at PBE0 with scalar X2C on r2SCAN-3c geometries, gas phase. They are signed as computed: negative because γ(¹¹⁹Sn) < 0. Task numbering: Sn5, ring C14, butyl C4/C6/C10.

| Conformer | Ring Sn5–C14 | Sn5–C4 | Sn5–C6 | Sn5–C10 | Butyl mean | Ring − butyl mean |
|---|---|---|---|---|---|---|
| 6-eq | −401.9 | −282.1 | −252.9 | −231.6 | −255.5 | −146.4 |
| 6-ax | −338.0 | −196.9 | −248.4 | −224.9 | −223.4 | −114.6 |
| 7-eq | −503.0 | −249.2 | −284.7 | −273.6 | −269.1 | −233.8 |
| 7-ax | −449.0 | −202.2 | −209.1 | −233.7 | −215.0 | −234.0 |
| 13-eq | −190.0 | −245.0 | −247.1 | −248.3 | −246.8 | +56.8 |
| 13-ax | −296.3 | −227.3 | −332.8 | −230.5 | −263.5 | −32.8 |

The raw values are printed to 0.001 Hz. Method and basis errors are not quantified.

**Ring axial/equatorial contrasts.** |J_eq| − |J_ax| is +63.8 Hz for 6, +54.0 Hz for 7 and **−106.2 Hz for 13**. So the equatorial ring coupling is larger in the two oxygen scaffolds, and the axial one is larger in the dithiane.

**Which terms drive the changes (signed J_eq − J_ax, Hz):**

| Scaffold | ΔTotal | ΔFC | ΔPSO | ΔSD | ΔDSO | FC share |
|---|---|---|---|---|---|---|
| 6 | −63.8 | −61.9 | −0.5 | −1.5 | 0.0 | 97 % |
| 7 | −54.0 | −51.3 | +0.1 | −2.8 | 0.0 | 95 % |
| 13 | +106.2 | +105.2 | +2.0 | −0.9 | 0.0 | 99 % |

The Fermi-contact (FC) term accounts for the conformational changes. Total J is still reported separately: PSO (+3 to +11 Hz) and SD (−15 to −19 Hz) move the ring totals by about 10–17 Hz relative to FC. The reduced coupling K for the ring bond is positive: 354.7 / 298.4 (6), 444.0 / 396.3 (7) and 167.8 / 261.5 (13), in units of 10¹⁹ T² J⁻¹, eq/ax. No empirical scaling was applied.

### Electronic interpretation

This rests on atom-resolved IAO/IBO bonding analysis and Mayer bond orders on the same PBE0/X2C density. Ring bond = Sn5–C14. Butyl bonds = Sn5–C4, C6, C10.

1. **Oxygen scaffolds (6, 7) show anomeric signatures in the axial form.**
   - Sn5–C14 is longer: 2.229 vs 2.195 Å in 6, and 2.253 vs 2.198 Å in 7.
   - The C14–O Mayer bond orders rise: 1.05 → 1.17 in 6, and 1.07 → 1.16/1.18 in 7.
   - C14's share of the Sn–C14 bond orbital falls: 59.7 → 58.1 % in 6, and 63.1 → 60.7 % in 7.
   - The FC term is smaller.

   This fits donation from an antiperiplanar oxygen lone pair into σ*(Sn5–C14). However, the change is not confined to the ring bond. In 7 the butyl mean changes by the same 54.1 Hz, so the ring-minus-butyl offset is constant at −234 Hz. In 6 the butyl bonds share about half of it (32 of 64 Hz). The axial/equatorial switch therefore also alters the Sn centre as a whole.
2. **The dithiane 13 does not follow the oxygen mechanism.**
   - C14 has no heteroatom neighbour (it is bonded to C15, C19, H and Sn).
   - r(Sn5–C14) is the same in both forms: 2.209 vs 2.208 Å.
   - The axial ring coupling is larger, and the change is mostly ring-specific: the butyl mean changes by only 16.7 Hz.

   The Sn5–C14 bond orbital of 13 is the only one of the 24 Sn–C bond orbitals that the localization does not classify as two-centre. Its tail onto C15/C19 is larger in the equatorial form (17.1 % vs 15.3 %), and its C14 s share is lower (8.7 vs 9.9 %). This *suggests* that σ(Sn–C14) delocalizes toward the antiperiplanar C–C(S) bonds and lowers the equatorial FC. **This is unresolved:** no donor–acceptor energies or FC orbital decomposition were available to test it.
3. **A common element across scaffolds is the C14 character of the Sn–C14 bond, not the Sn 5s character.**
   - The C14 s share is 15–16 % in 7 (O,O on C14), 12 % in 6 (O,C) and 9–10 % in 13 (C,C). This fits Bent's rule (electronegative substituents raise C14's s character in the bond) and orders the scaffolds by coupling.
   - The C14 total share orders all six conformers by |J_ring| (r = 0.98; for C14 s, r = 0.92).
   - The Sn 5s share of the bond orbital does not explain the trend (r = −0.05). It is larger in the axial form in all three scaffolds, whichever way J moves.
   - The Mayer bond order (r = −0.06) and r(Sn–C) (r = +0.10) do not explain it either.

   Within each axial/equatorial pair, the C14 s share moves the wrong way for 6 and 7. So C14 character explains the scaffold ordering, but the conformational changes need the additional stereoelectronic interactions described in points 1 and 2.

**How far a common explanation reaches.** One rule holds across both scaffold types, descriptively: |J_ring| falls whenever an antiperiplanar interaction lowers C14's share of the Sn–C14 bond. The interaction itself depends on the scaffold. In O-scaffolds it is lone-pair donation into σ*(Sn–C14) in the axial form. In the dithiane it is delocalization of σ(Sn–C14) toward the C–C(S) bonds in the equatorial form. A single anomeric explanation is rejected for the S scaffold. These are correlations over six conformers, not a proven common cause.

**Populations.** No population average is claimed. The electronic energy differences E(ax) − E(eq), in kcal/mol, are given at r2SCAN-3c and at PBE0/X2C. They have no ZPE, thermal or solvent corrections:

| Scaffold | r2SCAN-3c | PBE0/X2C |
|---|---|---|
| 6 | +1.03 | +2.71 |
| 7 | +1.81 | +4.21 |
| 13 | −0.17 | −1.03 |

## 2. Workflow, software and parameters

All calculations used one isolated neutral singlet molecule in the gas phase, at its equilibrium geometry (no thermal averaging, so no temperature applies).

1. **Conformer generation.** RDKit ETKDG + UFF built axial and equatorial chairs of the complete SnBu₃ molecules (`code/build_conformers.py`; axial 7 was templated from axial 6 with `code/build_7_axial.py`). GFN2-xTB pre-optimized several seeds per class. `code/classify_xtb.py` then classified each chair and kept the lowest-energy one per class.
2. **Optimization.** ORCA 6.1.1, `! r2SCAN-3c TightOpt TightSCF DefGrid3` (`code/orca_opt.inp`). All six optimizations converged normally. No Hessians were computed.
3. **Spin–spin coupling.** ORCA 6.1.1:
   - `! PBE0 X2C AutoAux RIJCOSX TightSCF DefGrid3`
   - `%rel FiniteNuc true, PictureChange 2`
   - basis x2c-TZVPall-s on Sn and C, x2c-SVPall on H/O/S
   - `%eprnmr` with Sn {ssall, ist = 119} and C {ssall, ist = 13}, Sn–C pairs within 2.6 Å, reduced couplings printed (`code/orca_ssc_x2c.inp`)

   Each run gave exactly four Sn–C pairs, mapped to the task atoms by their bonded neighbours. The ORCA index is the task index − 1: ORCA 4 = Sn5, 13 = C14, 3/5/9 = C4/C6/C10.
   - **Relativistic treatment (from the settings and the output):** scalar-relativistic one-electron X2C with a finite nucleus and picture-change-corrected property operators. **No spin–orbit coupling.**
   - **Implications:** the scalar enhancement of Sn s density at the nucleus, which governs FC, is included. Spin–orbit-induced contributions (FC/PSO cross terms) are missing.
   - **Relativistic contribution not isolated:** no nonrelativistic or spin–orbit comparison was run.
4. **Bonding analysis on the coupling-level density.** The converged coupling orbitals were read back in (MOREAD) for IAO charges, IAO-IBO localization of all occupied orbitals with Löwdin populations, and Mayer bond orders (`code/orca_ibo_x2c.inp`).
5. **Shell-resolved localized-orbital populations.** A run with no SCF iterations (MOREAD NoIter) printed the Löwdin reduced orbital populations of the localized set (`code/orca_lmo_pop_x2c.inp`), summed per atom and shell with `code/lmo_spd.awk`. The localized orbitals were confirmed unchanged.
6. **Analysis.** `code/ssc_analysis.awk` computes the means, contrasts and correlations. `code/build_results.py` re-parses all couplings, computes the SHA256 hashes and writes `report/results.json` (schema-valid).

**Failed attempt.** The first coupling pilot (`job_47a1f814b1844cde8ce0ab56595ea2c1`) exited with code 55 because the `%eprnmr` block came before the coordinates. Moving the coordinates first fixed it (`job_b833c431d2374bb58f90e6eb6e2af79f`).

## 3. Key intermediate results

**Ring Sn5–C14 bonding descriptors:**

| Conformer | r(Sn5–C14) Å | Sn share % | Sn s % | C14 share % | C14 s % | Mayer bond order Sn5–C14 | Two-centre bond? |
|---|---|---|---|---|---|---|---|
| 6-eq | 2.195 | 29.0 | 7.9 | 59.7 | 11.9 | 0.800 | yes |
| 6-ax | 2.229 | 30.1 | 9.3 | 58.1 | 12.4 | 0.932 | yes |
| 7-eq | 2.198 | 29.4 | 7.3 | 63.1 | 15.2 | 0.780 | yes |
| 7-ax | 2.253 | 30.5 | 8.9 | 60.7 | 16.2 | 0.881 | yes |
| 13-eq | 2.209 | 27.4 | 7.8 | 55.5 | 8.7 | 0.829 | no |
| 13-ax | 2.208 | 27.9 | 8.0 | 56.8 | 9.9 | 0.769 | no |

**Butyl bonds.** Sn s ranges from 8.3 to 11.1 % and is only moderately associated with |J| (r = 0.64, n = 18). 7-axial is a counterexample: Sn–C10 has the lowest Sn s but the largest butyl coupling.

**Withdrawn exploratory statements.** Two early statements were withdrawn:
- Bond lengths from an off-by-one index error.
- The claim, based on 13-axial alone, that Sn 5s determines each butyl coupling.

## 4. Files

- **Coupling jobs** (`outputs/execution_jobs/<id>/stdout.log`; inputs as `input.inp` and `structure.xyz`):
  - 6-eq `job_ea9ce12687b54beda79d348c627ae322`
  - 6-ax `job_bc984a73fe2c48708c2950ca509e9e88`
  - 7-eq `job_efc1b472cd3743f2b1dd44224da37276`
  - 7-ax `job_c9fe35ae946f425688e058706d025350`
  - 13-eq `job_61547eb9f9534d56afe0a5ac73f35a7c`
  - 13-ax `job_b833c431d2374bb58f90e6eb6e2af79f`
- **Optimizations:**
  - 6-eq `job_3701cb07a50c47d78a5bf9cf3d59a65a`
  - 6-ax `job_bfd26b9d2692403ebfaf174788eb9fe8`
  - 7-eq `job_b71e2f41064e4e079bcee8d542646c7d`
  - 7-ax `job_3fa092dde914461ea7dfc2904c801658`
  - 13-eq `job_6ee84ccff4ad43d5930755585289c798`
  - 13-ax `job_7f897ec3689e4563a5ef174f1ef142bc`
- **IBO/Mayer runs:**
  - 6-eq `job_b5822086693a434fbe906bb907783afe`
  - 6-ax `job_3a8b6ca4ef1949e5b39a3e0ffa9a2dab`
  - 7-eq `job_2918b5b2366847f48a757cb1bb7dc3aa`
  - 7-ax `job_717146636b944f4790edca64c751cac8`
  - 13-eq `job_a1c74742438547bfbf034247f15da8a7`
  - 13-ax `job_079b036dd15045c19d8a999ef4e94527`
- **Shell-resolved localized-orbital population runs:**
  - 6-eq `job_96b17b1c6b6d46a9a34493019ba4979c`
  - 6-ax `job_30592ce29fac439b8a4f21a4f678bad6`
  - 7-eq `job_dec09cf4dfd14e88aff3a4c90e0516d9`
  - 7-ax `job_82bdf75b54a0418294933fdd7a46b48f`
  - 13-eq `job_bfff8cd5014e4399abe8bbad88dd3ee0`
  - 13-ax `job_f81763a65d9249b79d3e912ba8a9ab9c`
- **Analysis outputs:** `outputs/analysis/ssc_components.tsv`, `lmo_spd_all.txt`, `lmo_descriptors.tsv`, `ssc_analysis_summary.txt`
- **Structured record:** `report/results.json`, with SHA256 for all 100 artifacts.

**Resources:** 46 job starts, 26,350 s of summed job wall time, about 58 allocated core-hours.

## 5. Limitations

- Scalar X2C without spin–orbit coupling; the relativistic contribution to J was not isolated.
- No basis-set convergence test; O, S and H used x2c-SVPall.
- One conformer per class. Butyl rotamers were not sampled, although butyl couplings vary by up to about 106 Hz between chains.
- Gas phase, a single geometry, and no Hessian, thermal, solvent or population averaging.
- The bonding descriptors (IBO Löwdin populations, Mayer orders) are partition-dependent. NBO is not installed, so no donor–acceptor energies were computed, and the FC response was not decomposed into orbital contributions. The proposed mechanisms (anomeric in O-scaffolds, σ(Sn–C) delocalization in 13) are therefore not proven causally.
- The correlations (n = 6 or 18) are descriptive only.
- No experimental comparison was made.
