# Reproduction report: Zn/proline-promoted C(sp)-C(sp) coupling (paper_cfff299c39d69520)

## 1. Answer

The finite product-formation chemistry is a **Zn(II) ligand-exchange / acid-base / substitution sequence**, with **no change in Zn oxidation state** (d10 Zn(II) throughout):

1. **Catalyst formation** — diethylzinc + 2 L-proline → bis(prolinate)zinc Zn(P)₂ + 2 ethane, **ΔG(298.15 K, 1 atm) = −84.3 kcal/mol** (double protonolysis, atom-balanced).
2. **Acetylide activation** — Cs₂CO₃ deprotonates p-tolylacetylene: R1-H + Cs₂CO₃ → Cs-cctol + CsHCO₃, **+28.3 kcal/mol** (endothermic but supplied by the strongly exergonic steps around it); ligand exchange Zn(P)₂ + Cs-cctol → Zn(P)(cctol) + Cs-prolinate, **−28.1 kcal/mol** (displaced prolinate retained in the inventory).
3. **C–C coupling** — the Zn-bound acetylide sp carbon attacks the bromo(phenyl)acetylene sp carbon: new **Tol–C≡C–C≡C–Ph** bond forms, C–Br breaks, and **Br is captured by Zn(II)** (Zn–Br 2.25–2.29 Å in the optimized adduct): Zn(P)(cctol) + R2 → Zn(P)Br···diyne, **−53.1 kcal/mol**.
4. **Product release** — Zn(P)Br···diyne → Zn(P)Br + free diyne, **+13.0 kcal/mol**; the retained zinc fragment is **Zn(P)Br**.
5. **Net finite path** — R1 + R2 + ZnEt2 + 2 prolineH + Cs₂CO₃ → diyne + Zn(P)Br + Cs-prolinate + CsHCO₃ + 2 ethane, **−124.2 kcal/mol**; total inventory C₃₂H₄₁BrN₂O₇Cs₂Zn, charge 0 on both sides.

**Heating to 125 °C**: the direct neutral C–C coupling saddle from a constrained scan is +81.2 kcal/mol (electronic) above separated Zn(P)(cctol) + R2 — an **upper bound**, not a frequency-validated TS. Under the explicitly named constant-ΔG Eyring approximation (κ=1, unit standard state, pseudo-first-order precursor): k(298.15) ≈ 2.3×10⁻⁵⁸ s⁻¹, k(398.15) ≈ 1.5×10⁻⁴⁰ s⁻¹, ratio ≈ 6.6×10¹⁷. Heating cannot rescue the direct pathway; the measured feasibility at 125 °C implies the true Br/Zn-associated coupling barrier is far lower (deeply bound Br-captured encounter/adduct wells support this), but it was **not** resolved as a validated TS here. These are conditional elementary timescale estimates, not turnover rates.

## 2. Action sequence (what was computed, in order)

| # | Operation | Method | Evidence |
|---|-----------|--------|----------|
| 1 | Initial structures for 16 species | RDKit ETKDGv3 + MMFF; rigid-body fragment assembly for Zn chelates (`code/gen_structures.py`, `code/gen_ts_variants.py`) | `outputs/analysis/structure_generation_summary.json` |
| 2 | GFN2-xTB optimizations (managed native jobs) | `xtb --gfn 2 --opt` | `outputs/structures_xtb/*.xyz`, `outputs/analysis/xtb_opt_summary.json` |
| 3 | Constrained C–C forming-distance scan (10 points, 2.40→1.42 Å) | `xtb --opt tight` + `$constrain distance 25,34,<d> force constant=0.6` (`code/scan_inputs/`) | `outputs/analysis/cc_scan_energies.json`, `cc_scan_seq_energies.json` |
| 4 | Frequencies for all 16 species (managed native jobs) | `xtb --gfn 2 --hess` (analytical Hessian) | `outputs/hess/*_g98.out` |
| 5 | 298.15 K, 1 atm thermochemistry | GoodVibes 4.3.0 (Grimme mRRHO, cutoff 100 cm⁻¹, scale 1.0, symmetry on) from locally patched copy `code/gvfix` | `outputs/hess/gv_*.json`, `outputs/analysis/goodvibes_thermo_298.json` |
| 6 | Balanced inventory profile | G̃ⱼ = G_complex + Σ nᵢⱼ G_reservoir | `outputs/analysis/free_energy_profile_298.json` |
| 7 | Eyring temperature analysis | k(T) = (k_BT/h)·exp(−ΔG‡/RT), constant-ΔG approximation named | `outputs/analysis/eyring_temperature_analysis.json` |

## 3. Software, method and temperature parameters

- **xTB 6.7.1**, GFN2 Hamiltonian, closed shell, charge 0, gas phase, managed native jobs (1 core / 4 GB each).
- **GoodVibes 4.3.0**: `--temp 298.15 --qs grimme --fs 100 --bav global --vscal 1 --zpe-vscal 1 --symm --invert 1` (1 atm gas standard state; quasi-harmonic Grimme mRRHO entropy with 100 cm⁻¹ cutoff; frequency and ZPE scale factors 1.0 as appropriate for GFN2).
- All quantum calculations carried explicit `--chrg 0 --uhf 0`.
- Two upstream GoodVibes parsing gaps for xTB `--hess` logs were fixed in a local copy (`code/gvfix/goodvibes/io.py`): an `UnboundLocalError` on `empirical_dispersion` for mixed Gaussian/xtb-banner logs, and a missing Cs atomic mass (the built-in `ATOMIC_MASSES` table lacks Cs, which gave zero rotational temperatures for CsBr and unphysical Cs-salt thermochemistry); an ASE mass fallback was added.

## 4. Intermediate results

### 4.1 Species registry (G, 298.15 K, 1 atm, hartree)
See `outputs/analysis/goodvibes_thermo_298.json` (all 16 species with E, ZPE, H, G, qh-G, point group, imaginary modes).

### 4.2 Balanced reaction energetics (kcal/mol)
| Reaction | ΔG(298.15) |
|---|---|
| ZnEt2 + 2 prolineH → Zn(P)₂ + 2 ethane | **−84.25** |
| Zn(P)₂ + Cs-cctol → Zn(P)(cctol) + Cs-prolinate | **−28.11** |
| R1-H + Cs₂CO₃ → Cs-cctol + CsHCO₃ | **+28.26** |
| Zn(P)(cctol) + R2-Br → Zn(P)Br···diyne adduct | **−53.09** |
| adduct → Zn(P)Br + diyne (release) | **+12.97** |
| Cs-cctol + R2-Br → diyne + CsBr (alternative) | **−75.26** |
| **Net finite path** | **−124.23** |

### 4.3 Coupling barrier (upper bound, electronic)
| Quantity | Value |
|---|---|
| Constrained-scan maximum (C–C = 2.10 Å) vs separated Zn(P)(cctol) + R2 | **+81.2 kcal/mol** |
| Br-captured encounter complex vs same reference | −73.1 kcal/mol |
| Adduct well (C–C ≈ 2.30 Å constrained minimum) | −17.9 kcal/mol |
| Product adduct Zn(P)Br···diyne | −64.3 kcal/mol |

### 4.4 Conditional temperature analysis (constant-ΔG approximation)
| Quantity | Value |
|---|---|
| ΔG‡(298.15, approximate) | 96.1 kcal/mol |
| k(298.15 K) | 2.3×10⁻⁵⁸ s⁻¹ |
| k(398.15 K) | 1.5×10⁻⁴⁰ s⁻¹ |
| k(398)/k(298) | 6.6×10¹⁷ |

Assumptions: κ = 1, unit standard state, pseudo-first-order precursor; ΔG(298) held fixed at 398 K (named approximation — the 298 K ΔG is **not** a computed 398 K ΔG).

## 5. Stoichiometric expressions and arithmetic

- Formation: ΔG_form = Σ G(products) − Σ G(reactants). Example: ΔG(Zn(P)₂) = G(Zn(P)₂) + 2·G(ethane) − G(ZnEt2) − 2·G(prolineH) = (−52.1311 + 2×(−7.2819)) − (−14.0499 + 2×(−26.2553)) hartree × 627.5095 = **−84.25 kcal/mol**.
- Inventory: G̃ⱼ = G_complex,ⱼ + Σᵢ nᵢⱼ G_reservoir,ᵢ; the net path conserves C₃₂H₄₁BrN₂O₇Cs₂Zn with charge 0.
- Local activation = G̃_TS − G̃_connected precursor; highest common-reference height = maxⱼ(G̃_TS,ⱼ − G̃_initial). The two differ here because the only located saddle (constrained-scan maximum) references separated reactants, whereas every other profile state references the same common inventory — the reference difference is stated explicitly.
- Eyring: k(T) = (k_B/h)·T·exp(−ΔG‡/(R·T)); k_B/h = 2.08366×10¹⁰ K⁻¹ s⁻¹.

## 6. Honest limitations

1. **Gas-phase energetics.** No ethanol implicit-solvation corrections were applied; all energies are gas-phase GFN2 at the 1 atm standard state. Absolute rate constants are order-of-magnitude upper-bound estimates only.
2. **The coupling TS is not frequency-validated.** The +81.2 kcal/mol height is a constrained-scan maximum; no single imaginary mode was verified, and no IRC was run. Unconstrained optimizations of the coupling region collapsed to [2+2]-like wells rather than the diyne. pysisyphus relaxed scans were unusable in this environment (coordinate values interpreted in bohr). A scan maximum is not a validated transition state.
3. **Half-step species.** The ZnEt(P)(prolineH) 3-ligand exchange species is not atom-balanced standalone; only full balanced reactions are reported.
4. **Numerical modes.** diyne_product and zn_et2 each show a single ~10 cm⁻¹ imaginary mode from flat heavy-atom coordinates — treated as numerical noise, documented.
5. **GoodVibes patch.** The upstream package was read-only; a patched copy under `code/gvfix/` was used (fixes documented above).
6. **Scope.** Catalyst regeneration, the full cycle and steady-state turnover are outside the finite-path scope; no TOF is reported.

## 7. Key evidence paths

- Energy registries: `outputs/analysis/xtb_opt_summary.json`, `goodvibes_thermo_298.json`
- Profile: `outputs/analysis/free_energy_profile_298.json`
- Barrier/temperature: `outputs/analysis/coupling_electronic_heights.json`, `eyring_temperature_analysis.json`
- Frequency logs: `outputs/hess/*_g98.out`; GoodVibes JSON: `outputs/hess/gv_*.json`
- Structure builders: `code/gen_structures.py`, `code/gen_ts_variants.py`; scan inputs `code/scan_inputs/`; GoodVibes driver `code/run_goodvibes_298.sh`
