# Zn/proline-promoted Cadiot–Chodkiewicz coupling of p-tolylacetylene with bromo(phenyl)acetylene: finite product-forming free-energy profile

## Direct answer

**Active catalyst.** The supported active catalyst is a prolinate-ligated alkynylzinc(II) complex, **Zn(prolinate)(C≡C-pTol)** (CatB), formally Zn(+2) with prolinate(−1) and p-tolylacetylide(−1) ligands. In its GFN2-xTB/ALPB(ethanol) optimized geometry the prolinate chelates Zn through one carboxylate O (1.88 Å) and the pyrrolidine N (2.10 Å), and the alkynyl carbon binds Zn at 1.89 Å. It is produced from the given inventory by two thermodynamically favorable ethyl/proton exchanges (both computed, balanced):

- Precursor formation: `ZnEt2 + H-Pro → Zn(Pro)(Et) + C2H6`, **ΔG(298.15 K) = −56.2 kcal/mol**.
- Terminal-alkyne activation: `Zn(Pro)(Et) + HC≡C-pTol → Zn(Pro)(C≡C-pTol) + C2H6`, **ΔG = −14.3 kcal/mol**.

**Coupling chemistry and product connectivity.** The bond-forming step is a Cadiot–Chodkiewicz-type **4-center Zn–Ca–Cb–Br coupling** (sigma-bond-metathesis-like): the Zn-bound acetylide carbon **Ca** (the terminal C of p-tolylacetylene after deprotonation) forms a new C–C bond with **Cb**, the Br-bearing sp carbon of bromo(phenyl)acetylene, while **Br transfers to Zn** and the Zn–Ca bond is broken. The mapped product connectivity is the unsymmetrical 1,3-diyne

> **pTol–C1≡C2–C3≡C4–Ph**  (1-(p-tolyl)-4-phenylbuta-1,3-diyne, C17H12)

with C1 from R1's terminal acetylide carbon and C3 from R2's Br-bearing carbon (evidence: in the coupled complex I2c the new C1–C3 bond is 1.35 Å — the sp–sp single bond of a 1,3-diyne — flanked by two 1.20 Å triple bonds). Zinc remains **formally Zn(II) throughout** (oxidation states assigned chemically from ligand charges; atomic charges are not used): CatB = Zn(+2)(prolinate(−1))(acetylide(−1)); I2c = Zn(+2)(prolinate(−1))(Br(−1))(neutral σ-bound diyne); final species Zn(+2)(prolinate(−1))(Br(−1)). The coupling is ligand redistribution, not a Zn redox process.

**Balanced finite-path free-energy profile at 298.15 K** (GFN2-xTB/ALPB-ethanol RRHO, kcal/mol):

| step | balanced expression | ΔG |
|---|---|---|
| precursor formation | ZnEt2 + H-Pro → Zn(Pro)(Et) + C2H6 | −56.2 |
| alkyne activation | Zn(Pro)(Et) + HC≡C-pTol → Zn(Pro)(C≡C-pTol) + C2H6 | −14.3 |
| encounter | Zn(Pro)(C≡C-pTol) + BrC≡C-Ph → C2 (Zn···Br adduct, Zn–Br 2.76 Å) | +4.0 |
| local activation barrier | C2 → TS1 (Ca–Cb 1.8 Å, Zn–Br forming) | **+19.4 (electronic)** |
| coupling | C2 → I2c [Zn(Pro)(Br)(diyne), C–C 1.35 Å, Zn–Br 2.27 Å] | −49.0 |
| product release | I2c → Zn(Pro)(Br) + diyne | +21.7 |
| net product-forming | Zn(Pro)(C≡C-pTol) + BrC≡C-Ph → Zn(Pro)(Br) + diyne | −23.3 |
| net overall | HC≡C-pTol + BrC≡C-Ph + ZnEt2 + H-Pro → diyne + Zn(Pro)(Br) + 2 C2H6 | −93.8 |

Retained zinc species: **Zn(prolinate)(Br)**. Exchanged reservoirs/byproducts: ethane (2 equiv, from the two ethyl/proton exchanges), L-proline (proton/ligand source), ZnEt2 (ethyl source and Zn reservoir). Cs2CO3 is a base reservoir in the experimental inventory but is not required on the minimal balanced computed path (Br is retained on Zn, so no CsBr sink is needed); this remains an untested alternative (hypothesis H1). Returning Zn(Pro)(Br) to CatB (catalyst regeneration) is outside the required scope and is not computed.

**Principal activation demand.** Among the tested product-forming transformations the C–C coupling/Zn–Br formation step is the only substantial barrier: **local barrier 19.4 kcal/mol** above the C2 encounter minimum, and **23.4 kcal/mol on the common balanced reference** of separated Zn(Pro)(C≡C-pTol) + BrC≡C-Ph. The difference (4.0 kcal/mol) is exactly the endergonic formation of the encounter complex from the separated species, which must be "climbed" before the TS is reached on the common reference. This finite-path comparison does **not** establish the energy span or rate-limiting step of a full catalytic cycle (which is uncomputed).

**Effect of heating to 125 °C.** With the kinetic model defined as Eyring TST for the *unimolecular local step* C2 → TS1, reactant activities at the 1 M standard state, and the **explicit assumption ΔG‡(398 K) = ΔG‡(298 K) = 19.4 kcal/mol** (no 398 K thermochemistry recomputed):

- k(298.15 K) = 3.7 × 10⁻² s⁻¹ (characteristic time ≈ 27 s)
- k(398.15 K) = 1.8 × 10² s⁻¹ (characteristic time ≈ 5.4 ms)
- ratio ≈ **5.0 × 10³**

This is a *conditional* illustration, **not** a steady-state turnover frequency and **not** a measured rate. What it supports: a ~19 kcal/mol barrier that is only marginal at room temperature (half-times of tens of seconds even at unit activity of the encounter complex, and slower still given the +4.0 kcal/mol pre-association penalty and finite substrate concentrations) becomes kinetically fast at 125 °C, which rationalizes the experimental need for heating. It does not claim a computed ΔG(398 K): temperature-dependent enthalpy/entropy terms, changed equilibrium constants, and solvent density effects are all excluded.

## Methods and software

- **Electronic structure:** xTB 6.7.1, GFN2-xTB, ALPB implicit solvation (ethanol; a parameterized GFN2 solvent), charge 0 (−1 for the acetylide anion reference), UHF 0 (singlets), run as managed native `xtb` jobs through `submit_native_job` with staged XYZ inputs. Resources: 4 cores/4 GB (8 cores for the two 47-atom Hessians) within the 48-core/200 GB budget.
- **Structure construction:** RDKit 2025.09.5 ETKDG embeddings from the SMILES in `data/system.json` (L-proline stereochemistry preserved via `[C@@H]`), followed by rigid-body assembly of Zn complexes in managed analysis programs (`code/assemble_complexes_v9.py` and superseded iterations), with in-script clash validation.
- **Thermochemistry:** `xtb --hess` RRHO at 298.15 K (TOTAL FREE ENERGY) for every minimum; consolidated in `outputs/thermo_summary.json`.
- **TS search:** constrained relaxed scan of the forming Ca–Cb distance (xtb 1-based atoms 17,35) from the optimized C2 template, 8 points from 3.0 to 1.7 Å; the scan maximum at 1.8 Å defines the barrier.
- **Profile assembly and kinetics:** managed analysis program `code/final_analysis.py` (submission `final_analysis_v3`), which recomputes every balanced step from the G set and evaluates the Eyring expression k = (kBT/h)·exp(−ΔG‡/RT).
- **Temperatures:** 298.15 K for all reported free energies (xTB RRHO ideal-gas 1-atm-like convention with ALPB solvation included); 398.15 K only in the conditional Eyring illustration.

## Key intermediate results

- CatB optimized coordination (Zn–O 1.88, Zn–C 1.89, Zn–N 2.10 Å) — `outputs/xtb_optimized/CatB_opt.xyz`.
- C2 encounter complex: Zn···Br 2.76 Å, Ca···Cb 3.85 Å, E = −72.950942 Eh — `outputs/xtb_optimized/C2_opt.xyz`.
- Corrected relaxed scan (Ca–Cb → E, Eh): 3.0 → −72.949484; 2.7 → −72.944531; 2.5 → −72.939170; 2.3 → −72.932183; 2.1 → −72.924850; 1.9 → −72.920281; **1.8 → −72.920015 (maximum)**; 1.7 → −72.921098. Barrier from C2 = 0.030927 Eh = 19.4 kcal/mol — `outputs/scan_logs/`.
- Coupled complex I2c: new C–C 1.35 Å, Zn–Br 2.27 Å, bidentate O,O′ prolinate, E = −73.030693 Eh, G = −72.739650 Eh — `outputs/xtb_optimized/I2c_opt.xyz`.
- Species G values (Eh): R1 −23.179639; R2 −23.626860; P −42.229991; CatA(v2) −33.124993; CatB −49.041004; ZnProBr −30.475051; ZnEt2 −14.057306; Cs2CO3 −14.895965; CsBr −4.402249; ethane −7.286358; EtOH −11.349233; Pro −26.264427 — `outputs/thermo_summary.json`.

## Stoichiometric expressions and arithmetic (reaction-energy tasks)

All step values use xTB `TOTAL FREE ENERGY` (Eh) with Eh→kcal/mol = 627.5095:

- ΔG_catA = [G(CatA) + G(C2H6)] − [G(ZnEt2) + G(Pro)] = (−33.124993 − 7.286358) − (−14.057306 − 26.264427) = −0.089618 Eh = **−56.2 kcal/mol**
- ΔG_act = [G(CatB) + G(C2H6)] − [G(CatA) + G(R1)] = (−49.041004 − 7.286358) − (−33.124993 − 23.179639) = −0.022730 Eh = **−14.3 kcal/mol**
- ΔG_assoc = G(C2) − [G(CatB) + G(R2)] = −72.661541 − (−49.041004 − 23.626860) = +0.006323 Eh = **+4.0 kcal/mol**
- ΔE‡ = E(scan@1.8) − E(C2) = −72.920015 − (−72.950942) = 0.030927 Eh = **19.4 kcal/mol** (electronic)
- ΔG_couple = G(I2c) − G(C2) = −72.739650 − (−72.661541) = −0.078108 Eh = **−49.0 kcal/mol**
- ΔG_release = [G(ZnProBr) + G(P)] − G(I2c) = (−30.475051 − 42.229991) − (−72.739650) = +0.034607 Eh = **+21.7 kcal/mol**
- ΔG_net = [G(ZnProBr) + G(P)] − [G(CatB) + G(R2)] = −0.037178 Eh = **−23.3 kcal/mol**
- ΔG_overall = [G(P) + G(ZnProBr) + 2G(C2H6)] − [G(R1) + G(R2) + G(ZnEt2) + G(Pro)] = −0.149526 Eh = **−93.8 kcal/mol**
- Common-reference TS height = [G(C2) + ΔE‡/627.5095] − [G(CatB) + G(R2)] = 0.037255 Eh = **23.4 kcal/mol**
- Eyring: k(T) = (k_B·T/h)·exp(−ΔG‡/(R·T)); k(298.15) = 0.0368 s⁻¹; k(398.15) = 183.9 s⁻¹; ratio = 5.0 × 10³.

## Evidence paths

- Free-energy profile: `outputs/profile.json`, `outputs/profile_table.csv`
- Consolidated thermochemistry: `outputs/thermo_summary.json`
- Optimized geometries: `outputs/xtb_optimized/` (CatA_v2, CatB, C2, I2c, ZnProBr, P, R1, R2, P1, ZnEt2, Cs2CO3, CsBr, Ethane, EtOH, Pro)
- Scan logs (TS search): `outputs/scan_logs/scan_cacb_*.log`
- Hessian/thermochemistry logs: `outputs/logs/*_hess.log`, `outputs/logs/*_opt.log`
- Product-release state: `outputs/I3_rebuilt/I3_release_v2.xyz`
- Programs: `code/assemble_complexes_v9.py`, `code/fix_CatA.py`, `code/fix_I3.py`, `code/final_analysis.py`
- Raw job records (inputs, outputs, logs, hashes): `outputs/execution_jobs/<job_id>/`

## Validation, assumptions and unresolved scope

- A construction bug was found and corrected: the first CatA build contained an extra H (a proline+ethane supermolecule rather than Zn(prolinate)(ethyl)); CatA was rebuilt (`code/fix_CatA.py`) and fully recomputed. All Zn species were verified against balanced formulas (e.g. CatB = C14H15NO2Zn, neutral, closed shell).
- A scan indexing bug was found and corrected: the first scan series constrained the wrong atom pair (xtb constraint indices are 1-based); the entire scan was rerun with indices 17,35 and constraint values verified in the final geometries.
- The 19.4 kcal/mol barrier is a **relaxed-scan maximum**, not a Hessian-verified transition state; no IRC was run. The G-level TS height adds the electronic barrier to G(C2), which neglects TS-specific entropy.
- Several minima show small imaginary frequencies typical of xTB floppy modes (C2: −19, −9; I2c: −65, −11, −5; Cs2CO3: −114; R1/Pro: −31; ZnEt2: −26; ZnProBr: −12 cm⁻¹).
- xTB RRHO free energies use the ideal-gas 1-atm-like standard state with ALPB solvation included; a 1 M solution standard-state conversion (≈ +1.9 kcal/mol per association) was not applied.
- The 398 K estimate holds ΔG‡ fixed; it is not a computed ΔG(398 K).
- Unresolved alternatives (recorded, not excluded): direct Cs2CO3 participation (CsBr sink); an η²-alkyne zinc intermediate found in the product-branch scan (E = −73.0180 Eh at Ca–Cb 2.78 Å) that was not connected to the C2 basin; DFT-level barrier differences. Catalyst regeneration and full-cycle turnover are outside the required scope and were not computed.

All numerical values above are traceable to `outputs/profile.json` (assembled by `code/final_analysis.py` from `outputs/thermo_summary.json`, which was extracted from the managed xTB job logs).
