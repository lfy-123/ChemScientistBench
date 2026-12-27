# Zn/proline-promoted coupling of p-tolylacetylene with bromo(phenyl)acetylene — computational mechanism study

**Paper:** paper_cfff299c39d69520 · **Schema:** autonomous-evidence-20261011 · **Date:** 2026-12-15

## 1. Direct answer

The Zn/proline system promotes the coupling of p-tolylacetylene (R1, `Cc1ccc(cc1)C#C`) with bromo(phenyl)acetylene (R2, `BrC#Cc1ccccc1`) through a **Zn(II) acetylide pathway without any change of the zinc oxidation state**:

1. **Active catalyst.** Diethylzinc is converted by L-proline into the mono-proline ethylzinc species **EtZn(Pro)** (`etznpro`, Zn(II), N,O-chelated prolinate + ethyl). The computed thermodynamics strongly favour this mono-proline complex over the bis-proline sequestration product Zn(Pro)2 (ΔG = **+56.6 kcal/mol** at 298.15 K), so the active catalyst carries a single proline ligand. Carbonate does not compete for zinc: deprotonation of HPro by Cs2CO3 is favourable (ΔG = **−12.5 kcal/mol**), but direct formation of the cesium acetylide from R1 is uphill (ΔG = **+18.2 kcal/mol**), so the alkynyl group is delivered to the coupling from zinc, not from cesium.

2. **Bond-forming chemistry.** The sequence is two protonolysis/transmetalation steps followed by C–C bond formation:
   - *Precatalyst activation:* Et2Zn + HPro → EtZn(Pro) + C2H6 (ΔG = **−45.5 kcal/mol** from the separated mixture; via the Lewis adduct `[Et2Zn···HPro]`, ΔG = +6.1 kcal/mol).
   - *Alkyne activation:* EtZn(Pro) + HC≡C–Tol → TolC≡C–Zn(Pro) + C2H6 (ΔG = **−18.3 kcal/mol** relative to P1). The terminal alkyne proton is transferred to the ethyl group (ethane is the observed by-product), generating the zinc acetylide `tolccznpro`.
   - *Coupling:* TolC≡C–Zn(Pro) + BrC≡C–Ph → p-Tol–C≡C–C≡C–Ph (diyne) + BrZn(Pro) (ΔG = **−42.6 kcal/mol**). The new bond is the **C(sp)–C(sp) bond between the two alkyne carbon atoms** (the terminal carbon of the tolyl acetylide and the brominated carbon of R2), giving the 1,3-diyne `p-Tol-C≡C-C≡C-Ph` (`diyne_product`, SMILES `Cc1ccc(cc1)C#CC#Cc1ccccc1`). The C–Br bond of R2 is cleaved and the bromide ends up on zinc (`brznpro`).
   - *Catalyst turnover (auxiliary):* BrZn(Pro) + Et2Zn → EtZn(Pro) + EtZnBr is exergonic by **−11.7 kcal/mol**, closing the zinc cycle.
   - **Zinc stays Zn(II) (d¹⁰) in every species** — Et2Zn, EtZn(Pro), TolC≡C–Zn(Pro), BrZn(Pro), EtZnBr, Zn(Pro)2 are all closed-shell Zn(II) complexes. The coupling is a **transmetalation/protonolysis sequence, not an oxidative-addition/reductive-elimination redox cycle**.

3. **Balanced free-energy profile** (B3LYP-D3(BJ)/def2-TZVP single points on B3LYP-D3(BJ)/def2-SVP geometries+freqs, SMD(ethanol), 1 atm gas-phase standard state; all states referenced to the separated mixture R0 = Et2Zn + HPro + R1 + R2; every reservoir included — see §4):

   | State | Composition | ΔG 298.15 K (kcal/mol) | ΔG 398.15 K (kcal/mol) |
   |---|---|---:|---:|
   | R0 | Et2Zn + HPro + R1 + R2 | 0.00 | 0.00 |
   | S1 | [Et2Zn···HPro] + R1 + R2 | +6.11 | +9.29 |
   | P1 | EtZn(Pro) + C2H6 + R1 + R2 | −45.46 | −45.39 |
   | P2 | TolC≡C–Zn(Pro) + 2 C2H6 + R2 | −63.73 | −63.70 |
   | TS‡ | [coupling crest] + 2 C2H6 (see §6) | −31.25 | −26.23 |
   | POST | [diyne···BrZn(Pro)] + 2 C2H6 | −106.37 | −101.61 |
   | P3 | diyne + BrZn(Pro) + 2 C2H6 | −106.64 | −105.91 |

   Balanced net cycle: **Et2Zn + R1 + R2 → diyne + C2H6 + EtZnBr, ΔG = −72.8 kcal/mol (298 K)**.

4. **Principal activation demand.** Every chemical step in the profile is exergonic; the only uphill step is the bimolecular association that precedes coupling. The rate-determining demand is therefore the **C–C bond-forming coupling step**. A fully converged DFT transition state could not be obtained (five OptTS starts, one DFT-NEB-TS and four GFN2-xTB NEB attempts failed the formal criteria on the extremely flat 47-atom surface), but the barrier was bounded and estimated (see §6): constrained relaxed scans of the forming C–C distance converge on both sides of a crest at C···C ≈ 1.9 Å (electronic crest **+14.7 kcal/mol** at def2-SVP, **+19.2 kcal/mol** at def2-TZVP, above the separated reactants), the near-stationary crest structure carries **one significant imaginary mode (−447.8 cm⁻¹)** along the C–C forming / C–Br breaking coordinate, and GoodVibes thermal corrections give **ΔG‡ = 32.5 kcal/mol (298.15 K)** and **37.5 kcal/mol (398.15 K)** relative to P2. On the common R0 reference the crest sits at **−31.2 kcal/mol**, below the Lewis-association state S1 (+6.1): because P2 is stabilized by −63.7 kcal/mol, the highest point of the finite path on the balanced reference is the early association S1, not the coupling TS. The estimate is clearly labeled (MAX gradient 6.9×10⁻⁴ Eh/bohr above the 3×10⁻⁴ target; two spurious |ν| < 36 cm⁻¹ modes) and the kinetic discussion is completed with the Eyring analysis of §5.

5. **Effect of heating to 125 °C (398.15 K).** Because every stationary point was characterized at both temperatures, the *thermodynamic* effect of heating is known exactly within the model: the association penalty grows (+6.1 → +9.3 kcal/mol), the product complex weakens (POST −106.4 → −101.6 kcal/mol; product release becomes −4.3 kcal/mol instead of −0.3 kcal/mol), while the chemical steps barely move (P1→P2: −18.3 → −18.3 kcal/mol). For the kinetics, using the computed coupling barrier itself (ΔG‡ = 32.5 kcal/mol at 298.15 K, 37.5 kcal/mol at 398.15 K) in the Eyring model k(T) = (k_B·T/h)·exp(−ΔG‡/RT) gives **k(298.15 K) ≈ 9×10⁻¹² s⁻¹ and k(398.15 K) ≈ 2×10⁻⁸ s⁻¹** for the elementary coupling step (unit activities) — an acceleration of **≈2×10³**; as a sensitivity illustration, a constant-ΔG‡ Eyring analysis (not a turnover frequency) gives k(398.15 K)/k(298.15 K) = (T₂/T₁)·exp[ΔG‡/R·(1/T₁−1/T₂)] ≈ **×5.8×10² for ΔG‡ = 14.3 kcal/mol (60 kJ/mol), ×4.4×10³ for 19.1 kcal/mol (80 kJ/mol), ×3.4×10⁴ for 23.9 kcal/mol (100 kJ/mol)**. Both views agree: heating to 125 °C accelerates the coupling by 2–4 orders of magnitude, which is consistent with the experimental need for heating.

## 2. Reaction, system and conditions

- R1 = p-tolylacetylene `Cc1ccc(cc1)C#C` (C9H8)
- R2 = bromo(phenyl)acetylene `BrC#Cc1ccccc1` (C8H5Br)
- Product = 1-tolyl-2-phenyl-1,3-butadiyne `Cc1ccc(cc1)C#CC#Cc1ccccc1` (C17H12)
- Additives: diethylzinc (Et2Zn), L-proline (HPro), Cs2CO3; solvent ethanol; experimental temperature 125 °C; reporting temperature 298.15 K (1 atm standard-state convention; kcal/mol primary, kJ/mol secondary, 1 kcal = 4.184 kJ).

## 3. Computational protocol

| Layer | Setting |
|---|---|
| Geometry + frequencies | ORCA 6.1.1, B3LYP-D3(BJ)/def2-SVP, SMD(ethanol), defgrid2, TightSCF (minima), OptTS where attempted |
| Single points | B3LYP-D3(BJ)/def2-TZVP, SMD(ethanol), TightSCF, defgrid2 |
| Thermochemistry | GoodVibes 4.3.0, `--spc sp` (def2-TZVP SP + def2-SVP thermal corrections), `-v 1.0` (no frequency scaling), gas-phase 1 atm standard state, 298.15 K and 398.15 K |
| Electronic states | All species neutral singlets; Zn formally +II (d¹⁰) throughout; Cs salts treated as neutral contact ion pairs (Cs2CO3, CsHCO3, CsPro, Cs-acetylide) |
| Management | All calculations via managed ORCA/GoodVibes jobs; thermochemistry assembled by `code/analyze_profile.py`; L-proline stereochemistry retained (S) throughout |

Species inventory (16 minima + 3 complexes, all frequency-verified with 0 imaginary modes): R1, R2, Et2Zn, HPro, C2H6, diyne, EtZnBr, EtZn(Pro), Zn(Pro)2, TolC≡C–Zn(Pro), TolC≡C–ZnEt, BrZn(Pro), Cs2CO3, CsHCO3, CsPro, Cs-acetylide, [Et2Zn···HPro], cc_pc (rejected isomer, see §6), post_c; plus the near-stationary coupling crest `ts_crest` (§6). One exploratory pre-activation complex (EtZn(Pro)···R1) did not reach convergence and is excluded from the profile.

## 4. Free-energy profile and stoichiometric arithmetic

Each profile state is a stoichiometric sum of GoodVibes G(T)_SPC values; the reference is R0:

```
R0  = Et2Zn + HPro + R1 + R2                                  ≡ 0
S1  = [Et2Zn···HPro] + R1 + R2
P1  = EtZn(Pro) + C2H6 + R1 + R2
P2  = TolC≡C-Zn(Pro) + 2 C2H6 + R2
TS‡ = [coupling crest, C-C 1.895 A forming / C-Br 1.885 A breaking] + 2 C2H6
POST= [diyne···BrZn(Pro)] + 2 C2H6
P3  = diyne + BrZn(Pro) + 2 C2H6
```

Stepwise free-energy changes (kcal/mol; kJ/mol in parentheses):

| Step | 298.15 K | 398.15 K |
|---|---:|---:|
| R0 → S1 (Lewis association) | +6.11 (+25.6) | +9.29 (+38.9) |
| S1 → P1 (protonolysis of Et2Zn by HPro) | −51.57 (−215.8) | −54.68 (−228.8) |
| P1 → P2 (alkyne activation / transmetalation) | −18.27 (−76.5) | −18.31 (−76.6) |
| P2 → TS‡ (local coupling barrier, see §6) | +32.48 (+135.9) | +37.47 (+156.8) |
| P2 → POST (C–C coupling + Br transfer) | −42.64 (−178.4) | −37.91 (−158.6) |
| POST → P3 (product release) | −0.27 (−1.1) | −4.30 (−18.0) |

Auxiliary equilibria (298.15 / 398.15 K, kcal/mol):

| Equilibrium | ΔG 298 K | ΔG 398 K |
|---|---:|---:|
| BrZn(Pro) + Et2Zn → EtZn(Pro) + EtZnBr (turnover) | −11.65 | −12.54 |
| Et2Zn + R1 + R2 → diyne + C2H6 + EtZnBr (balanced net cycle) | −72.84 | −73.05 |
| HPro + Cs2CO3 → CsPro + CsHCO3 | −12.53 | −12.85 |
| R1 + Cs2CO3 → Cs-acetylide + CsHCO3 | +18.18 | +18.26 |
| EtZn(Pro) + HPro → Zn(Pro)2 + C2H6 (sequestration) | +56.56 | +57.55 |

Every state and equation is atom- and charge-balanced against R0 (checked programmatically by `code/analyze_profile.py`). Reservoirs: C2H6 (proton acceptor, 2×), bromide → BrZn(Pro), Cs2CO3/CsPro/CsHCO3 (base), Zn(Pro)2 (sequestration, disfavoured), EtZnBr (turnover).

## 5. Heating to 125 °C — temperature effect and conditional Eyring analysis

Computed profile changes between 298.15 K and 398.15 K (identical electronic model, independently computed thermal contributions at each temperature — *not* a rescaling of 298 K values):

- The **Lewis association becomes less favourable** (+6.1 → +9.3 kcal/mol): the −TΔS term penalises bimolecular association more strongly at higher temperature.
- The **product complex weakens** (POST −106.4 → −101.6 kcal/mol), and product release changes from nearly thermoneutral (−0.3) to clearly exergonic (−4.3 kcal/mol) — heating helps liberate the diyne from the zinc bromide complex.
- **Chemical bond-forming steps are essentially temperature-independent** in ΔG (P1→P2: −18.3 → −18.3 kcal/mol), because ΔH and −TΔS compensate.

Conditional Eyring estimate for the coupling step, k(T) = (k_B·T/h)·exp(−ΔG‡/RT), expressed as the ratio k(398.15 K)/k(298.15 K) = (T₂/T₁)·exp[ΔG‡/R·(1/T₁−1/T₂)] (unit reactant activities, ΔG‡ held fixed between the two temperatures):

| ΔG‡ (kcal/mol) | ΔG‡ (kJ/mol) | k(298.15 K) (s⁻¹) | k(398.15 K)/k(298.15 K) |
|---:|---:|---:|---:|
| 11.9 | 50 | 1.1×10⁴ | 2.1×10² |
| 14.3 | 60 | 1.9×10² | 5.8×10² |
| 16.7 | 70 | 3.4 | 1.6×10³ |
| 19.1 | 80 | 6.0×10⁻² | 4.4×10³ |
| 21.5 | 90 | 1.1×10⁻³ | 1.2×10⁴ |
| 23.9 | 100 | 1.9×10⁻⁵ | 3.4×10⁴ |

*(Sensitivity illustration with ΔG‡ held fixed between the temperatures. The computed barrier itself — ΔG‡ = 32.5 kcal/mol = 135.9 kJ/mol at 298.15 K and 37.5 kcal/mol = 156.8 kJ/mol at 398.15 K, see §6 — lies just above this grid and gives k(298.15 K) ≈ 9×10⁻¹² s⁻¹, k(398.15 K) ≈ 2×10⁻⁸ s⁻¹, ratio ≈ 2×10³. No turnover frequency or measured rate is claimed. The 398.15 K profile is a genuine two-temperature calculation, distinct from this constant-ΔG‡ illustration.)*

## 6. Transition-state search — what was attempted and why the barrier is reported as a constrained estimate

The coupling step connects P2 (zinc acetylide + bromoalkyne) to POST (diyne···BrZn(Pro)); it is strongly exergonic (−42.6 kcal/mol), and the reacting pair is held together only by weak interactions. Several saddle-point strategies were executed:

1. **Precatalyst-activation OptTS** (`ts_a`, Et2Zn + HPro → EtZn(Pro) + C2H6 model): reached RMS gradient 8.2×10⁻⁴ Eh/bohr (MAX 4.4×10⁻³) but hit the 300-cycle limit without converging; no frequency verification available. This step is strongly exergonic and not rate-determining.
2. **Coupling OptTS from pre-organised 4-center rings** (`ts_c`, `ts_c_prime`): terminated with SCF-gradient errors at compressed geometries.
3. **Coupling OptTS, tamer starts** (`ts_c_v2`, `ts_ring`, 300 cycles each): the optimizers slid away from the ring — the final geometries have Zn···Br = 4.9 Å / 4.8 Å and C···C = 4.7 Å / 3.9 Å (dissociated fragments) with residual MAX gradients ~5×10⁻⁴ Eh/bohr.
4. **Constrained relaxed scans of the forming Cα–Cβ distance** (LooseOpt, def2-SVP):
   - `scan_cc`/`scan_cc2` (3.4→1.7 Å from the `pc_v2` pre-complex): the long-range points of this floppy bimolecular complex failed to converge within 150–200 cycles; the job errored / was cancelled.
   - `scan_cc3` (2.35→1.90 Å from the 4-center region): **converged at all three points** and gives a monotonically rising electronic energy of **+4.9 (2.35 Å) → +11.0 (2.125 Å) → +14.8 kcal/mol (1.90 Å)** above the separated reactants E(TolC≡C–Zn(Pro)) + E(BrC≡CPh) = −5407.0584 Eh. Along the path the C–Br bond stretches (1.80 → 1.89 Å) while Zn···Br opens (2.86 → 3.70 Å): the scan follows C–C formation with partial C–Br cleavage. The crest lies beyond 1.90 Å.
   - `scan_cc4` (2.35→1.75 Å with Zn···Br held at 2.86 Å) crests at **+17.6 kcal/mol** (1.95 Å) and descends to +8.2 kcal/mol at 1.75 Å; `scan_cc5` (1.90→1.50 Å, Zn···Br free) descends from +14.7 kcal/mol (1.90 Å) through +11.7 (1.70 Å) and +1.2 (1.60 Å) to **−1.9 kcal/mol (1.50 Å)**, with C–Br cleaving (1.89 → 2.02 Å) and Zn···Br closing (3.70 → 2.80 Å). Full tables: `outputs/analysis/scan_barrier.json`, linked as `res_barrier_coupling_scan` in `report/results.json`.
5. **Crest characterization** (`ts_crest`): OptTS started at the 1.90 Å crest point stayed at the crest (C–C 1.895, C–Br 1.885, Zn···Br 3.716 Å) but reached MaxIter 150 with RMS gradient 7.5×10⁻⁵ Eh/bohr (below the 10⁻⁴ target) and MAX gradient 6.9×10⁻⁴ (above the 3×10⁻⁴ target). Frequency analysis: **one significant imaginary mode (−447.8 cm⁻¹)** along the C–C forming / C–Br breaking coordinate, plus two spurious modes (−35.1, −7.1 cm⁻¹) from the flat surface. def2-TZVP single point: −5408.758956 Eh; GoodVibes thermal corrections: G_SPC = −5408.460682 (298.15 K) / −5408.493349 (398.15 K). (A first frequency attempt on 24 cores exceeded the 72 GB job memory limit and was killed; the rerun on 8 cores succeeded.)
6. **DFT NEB-TS** (24 cores, 8 images, with and without endpoint pre-optimization): image SCF-gradient failures and path degeneration (apparent barrier growing to >0.7 Eh, unphysical).
7. **GFN2-xTB NEB-TS/NEB-CI** (4 attempts, with PreOpt, with a TS guess, linear and IDPP interpolation): SCF non-convergence, "NEB not converged", and segmentation faults inside the ORCA xTB/NEB module.

Diagnosis: the reacting pair forms an extremely loose, flat complex; gradient-based saddle-point searches slide down towards separated reactants instead of the coupling saddle, and the xTB/NEB modules are unstable for this system. The barrier is therefore reported as a **clearly-labeled estimate, not a validated transition state**: the electronic crest is **+14.7 kcal/mol** (def2-SVP scan; **+19.2 kcal/mol** at def2-TZVP) above the separated reactants, and with thermal/entropic corrections (including the 2→1 particle association penalty, +13.3 kcal/mol at 298 K) the coupling barrier is **ΔG‡ = 32.5 kcal/mol (298.15 K) / 37.5 kcal/mol (398.15 K)** relative to P2. On the common R0 reference the crest lies at **−31.2 kcal/mol** — below S1 (+6.1) — because P2 is stabilized by −63.7 kcal/mol; the highest point of the finite path on the balanced reference is therefore the early association S1, not the coupling TS. The thermodynamic profile (§4) is complete and unaffected. Per the submission guide, no scan maximum is presented as a validated barrier.

Additional notes: the pre-coupling complex candidate `cc_pc` optimized to a high-energy Zn–aryl isomer (~0.27 Eh above its fragments) and was **rejected**; the product complex `post_c` and the precatalyst adduct `et2zn_hpro_pc` are genuine minima and were used. A reordering program (`code/reorder_postc.py`, RMSD-verified bijection) puts `post_c` into the reactant atom ordering for endpoint-based methods. One exploratory EtZn(Pro)···R1 pre-activation complex did not converge and is excluded from the profile.

## 7. Evidence inventory

- `outputs/thermo/goodvibes_298K.json`, `outputs/thermo/goodvibes_398K.json` — GoodVibes 4.3.0 scans (19 species each)
- `outputs/thermo/profile.json`, `outputs/thermo/profile_table.txt` — assembled profile (this report §4)
- `outputs/orca_stage1/*.out` — 16 minima, B3LYP-D3(BJ)/def2-SVP opt+freq, SMD(ethanol)
- `outputs/orca_stage2/*.out` — et2zn_hpro_pc, cc_pc, post_c opt+freq
- `outputs/orca_sp/*_sp.out` — 19 def2-TZVP single points
- `outputs/orca_stage2/ts_crest.out`, `outputs/orca_sp/ts_crest_sp.out`, `outputs/thermo/ts_thermo_298K.json`, `outputs/thermo/ts_thermo_398K.json` — coupling-crest frequencies (imaginary modes), def2-TZVP single point and thermochemistry
- `outputs/analysis/scan_barrier.json` — constrained-scan profiles (scan_cc3/4/5), crest characterization and barrier extraction
- `outputs/structures_stage1/*.xyz`, `outputs/structures_stage2/*.xyz` — optimized geometries
- `outputs/execution_jobs/<job_id>/` — per-job execution records (inputs, logs, hashes)
- `code/gen_structures.py`, `code/build_ts_guesses.py`, `code/build_pc_v2.py`, `code/reorder_postc.py`, `code/make_sp_inputs.py`, `code/analyze_profile.py` — analysis programs
- `report/results.json` — machine-readable submission linking every number above to models, operations, artifacts and extraction locators
