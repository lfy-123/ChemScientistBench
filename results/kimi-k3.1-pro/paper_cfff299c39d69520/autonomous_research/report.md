# Zn/proline Cadiot–Chodkiewicz finite-path investigation

## Conclusion

Within the tested neutral monomeric model, Zn(NH-prolinate)(p-tolylacetylide) is a provisional active candidate with S-proline retention and a balanced modeled formation free energy of -59.122 kcal/mol from ZnEt2+L-proline+R1 releasing two ethane. Atom mapping gives pTol-C#C-C#C-Ph and formal Zn remains +II. The common balanced 298.15 K finite-path levels are 0, -11.588, -59.122, and -89.280 kcal/mol, but they are reaction thermodynamics rather than a barrier-bearing profile. No validated activation path or principal activation demand was established, so only assumed-barrier Eyring heating sensitivities—not a mechanism-specific rate enhancement—can be reported.

The evidence supports mapped connectivity and formal Zn(II) bookkeeping, and supports a **provisional** bonded active-candidate structure and reaction thermodynamics. It does **not** support a validated activation mechanism, a principal kinetic barrier, or a mechanism-specific rate enhancement. See `R_step_reaction_free_energies`, `R_common_balanced_profile`, `R_conditional_heating`, and claims `C_active`–`C_base` in `results.json`.

## Methods and conventions

- Electronic structure: ORCA 6.1.1, B97-3c composite DFT (def2-mTZVP), CPCM/SMD(ethanol), neutral closed-shell singlets.
- Thermal analysis: GoodVibes 4.3.0, RRHO enthalpy, Grimme quasiharmonic entropy with a 100 cm⁻¹ cutoff, symmetry correction, unscaled frequencies and ZPE, and imaginary frequencies retained.
- Primary free energies: 298.15 K, gas 1 atm convention, kcal/mol. No 1 M solution-standard correction was applied. SMD electronic energies are combined with these thermal terms; GoodVibes warns against overinterpreting the enthalpy/entropy separation in implicit solvent.
- Earlier xTB/GFN2 calculations were screening only and do not enter the reported free energies.
- The scope ends at free diyne and retained BrZn(NH-prolinate). Catalyst regeneration, full-cycle closure, energy span, and steady-state turnover are not calculated.

## 1. Active candidate and balanced accessibility

The supported candidate within the tested model is neutral monomeric **Zn(II)(NH-prolinate)(p-tolylacetylide)**, C14H15NO2Zn, singlet. The optimized structure (`A_active_xyz`, `A_active_log`) has:

| Contact/metric | Value |
|---|---:|
| Zn–O(carboxylate) | 1.947041 Å |
| Zn–N | 2.031569 Å |
| Zn–C(acetylide) | 1.886472 Å |
| C7–C8 | 1.221902 Å |
| Zn–C8–C7 | 179.571° |
| Residual imaginary mode | −7.62 cm⁻¹ |

RDKit independently perceives `O=C([O-])[C@@H]1CCCN1` with an S center in the optimized prolinate fragment (`A_chirality`), so L-proline stereochemistry is retained. These observations establish a chemically plausible N,O,C-bound candidate, not its uniqueness or a catalytic pathway.

Its balanced formation sequence is:

1. `ZnEt2 + L-proline -> EtZn(NH-prolinate) + ethane`
2. `EtZn(NH-prolinate) + pTol-C#CH -> Zn(NH-prolinate)(pTol-C#C) + ethane`

Summing gives `ZnEt2 + L-proline + R1 -> active + 2 ethane`, ΔG(298.15 K) = **-59.122 kcal/mol** (`R_active_accessibility`). R2 and unchanged Cs2CO3 can be included on both sides without changing this difference. This is a provisional conformer/speciation result: the residual imaginary mode, alternative aggregation/N-deprotonation, explicit ethanol, and Cs⁺/carbonate ion pairing remain untested.

## 2. Coupling connectivity and Zn oxidation state

The mapped product is **p-CH3-C6H4-C#C-C#C-C6H5**, C17H12, canonical SMILES `Cc1ccc(C#CC#Cc2ccccc2)cc1` (`A_mapping`, claim `C_mapping`).

- New σ bond: `R1:8--R2:1`.
- Broken bonds: terminal `R1:8--H` and `R2:1--Br` (R2:0 is Br).
- R1:7 and R2:2 remain the internal alkynyl carbons.
- Formal Zn remains **+II** in ZnEt2, EtZn(prolinate), Zn(prolinate)(acetylide), and BrZn(prolinate): each neutral complex has two anionic X-type ligands in the closed-shell Lewis model. No Zn redox change was demonstrated (`C_ZnII`).

Mapping and formal oxidation-state bookkeeping are reaction constraints, not proof of a connected TS.

## 3. Balanced numerical ethanol free-energy profile

### Component reaction free energies

| Transformation | Balanced equation | ΔG(298.15 K), kcal/mol |
|---|---|---:|
| Precatalyst formation | `ZnEt2 + L-proline -> EtZn(NH-prolinate) + ethane` | -11.588 |
| Terminal-alkyne activation reaction | `EtZn(NH-prolinate) + R1 -> active + ethane` | -47.534 |
| Coupling + product release reaction | `active + R2 -> diyne + BrZn(NH-prolinate)` | -30.158 |
| Full finite neutral path | `ZnEt2 + L-proline + R1 + R2 -> diyne + BrZn(NH-prolinate) + 2 ethane` | -89.280 |

### Common balanced reference

Every level below has the same atoms and total charge as S0. Spectator R2 is retained explicitly until coupling; both ethane products and the retained Zn species are included. These are **reaction free energies, not barriers**.

| Level | Complete composition | Relative G, kcal/mol |
|---|---|---:|
| S0 | `ZnEt2 + L-proline + R1 + R2` | 0.000 |
| S1 | `EtZn(NH-prolinate) + ethane + R1 + R2` | -11.588 |
| S2 | `Zn(NH-prolinate)(pTol-C#C) + 2 ethane + R2` | -59.122 |
| S3 | `pTol-C#C-C#C-Ph + BrZn(NH-prolinate) + 2 ethane` | -89.280 |

Cs2CO3 is not consumed in these neutral equations. Adding it with the same coefficient to both sides would cancel exactly. Consequently, this profile does not quantify a base-assisted charged pathway. The full path is exergonic by **-89.280 kcal/mol**, but several component structures retain imaginary modes—most importantly BrZn(prolinate) at −89.62 and −20.72 cm⁻¹—so the numerical profile is provisional (`C_profile`, `V_balance`).

A barrier-bearing free-energy profile could not be completed: no validated terminal-alkyne activation TS, coupling TS, or product-release activation state was obtained.

## 4. Principal activation demand

**Unresolved.** No principal activation demand can be identified among the product-forming transformations (`C_activation`).

The coupling TS attempt did not converge. Its initial hybrid Hessian had a -100.9895 cm⁻¹ negative mode, but the dominant displacement was R2 C2; relative projections onto C8–C1 formation and C1–Br cleavage were only 0.046834 and 0.032089 (`A_ts_validation`). It is therefore not a validated reaction mode or saddle. Other attempts failed in SCF/LEANSCF or were nonstationary. No scan maximum, normal program exit, or isolated imaginary mode is used as a barrier.

## 5. Conditional effect of heating to 125 °C

For an assumed activation free energy ΔG‡ held constant between the two temperatures, the ideal Eyring model gives

`k(T) = (kB T/h) exp[-ΔG‡/(RT)]`, and

`k398/k298 = (398.15/298.15) exp[(ΔG‡/R)(1/298.15 − 1/398.15)]`.

Unit activities and transmission coefficient 1 are assumed. These are sensitivity calculations only (`R_conditional_heating`), not measured rates, computed mechanism-specific rates, or steady-state TOFs.

| Assumed ΔG‡ (kcal/mol) | k(298.15), s⁻¹ | k(398.15), s⁻¹ | k398/k298 |
|---:|---:|---:|---:|
| 5 | 1.3435e+09 | 1.49404e+10 | 11.1205 |
| 10 | 290544 | 2.69061e+07 | 92.6061 |
| 15 | 62.8327 | 48455 | 771.175 |
| 20 | 0.0135882 | 87.2624 | 6421.95 |
| 25 | 2.93856e-06 | 0.15715 | 53478.7 |
| 30 | 6.35491e-10 | 0.000283011 | 445343 |
| 35 | 1.37431e-13 | 5.09674e-07 | 3.70858e+06 |
| 40 | 2.97207e-17 | 9.17868e-10 | 3.08832e+07 |

Because no defensible computed ΔG‡ exists, none of these ratios can be assigned to the actual mechanism, and no complete 398.15 K free-energy profile is claimed.

## Evidence limitations and failed operations

- `O_coupling_search` is partial: native TS optimization was cancelled after nonconvergence; `A_ts_validation` records only the initial nonstationary Hessian diagnostic.
- `O_product_search` failed in LEANSCF; it supplies no product-bound minimum or release barrier.
- Earlier defective assembled geometries and long nonconverged runs were rejected or cancelled and are not used for energetic claims.
- Component thermochemistry is linked through `A_thermo_*` records to native ORCA outputs; balanced arithmetic and conditional heating are in `A_thermo_updated`.
- Active-structure, chirality, mapping, and TS-failure validations are separately linked in `validations`. Format validation does not establish scientific validity.

## Final status by requested result

1. **Active catalyst/accessibility:** partial support for the provisional monomeric Zn(II) acetylide; balanced modeled accessibility -59.122 kcal/mol.
2. **Connectivity/oxidation state:** supported mapped diyne and formal Zn(II) throughout the proposed neutral sequence.
3. **Balanced free-energy profile:** provisional component and common-reference reaction energies supplied; activation states absent.
4. **Principal activation demand:** unresolved.
5. **Heating:** conditional assumed-barrier Eyring ratios supplied; mechanism-specific numerical enhancement unresolved.
