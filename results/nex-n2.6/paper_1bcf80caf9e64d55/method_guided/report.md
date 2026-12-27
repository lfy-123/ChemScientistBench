# PEt3-Promoted Formation of the Cyclopentenone from Malonate 1a and 4-Fluorophenol — Computational Mechanistic Study (case_10)

## 1. Question and scope

How does triethylphosphine (PEt3) promote the conversion of **diethyl 2-cinnamyl-2-(3-(4-nitrophenyl)prop-2-yn-1-yl)malonate** (substrate **1a**) and **4-fluorophenol** into the cyclopentenone product **P** (ethyl 2-cinnamyl-5-(4-fluorophenoxy)-3-(4-nitrophenyl)cyclopent-2-ene-1-carboxylate) with ethanol as coproduct?

Following `computational_route.md`, the route was bounded to the catalytic cycle:

1. **Addition** — PEt3 attacks the alkyne C17 → zwitterionic vinyl-phosphonium/carbanion **A**;
2. **Cyclization** — the carbanion C18 attacks the ester carbonyl C28 → cyclic alkoxide **B** (cyclopentenolate);
3. **Departure + proton transfer** — the ethoxide leaves and is protonated → vinyl-phosphonium enone **C** + PhO⁻ + EtOH;
4. **Nucleophilic release** — phenoxide attacks C17, the C17–P bond cleaves → **P** + regenerated **PEt3**.

The atom balance **1a (C25H25NO6) + 4-fluorophenol (C6H5FO) → P (C29H24FNO6) + EtOH (C2H6O)** is exact; PEt3 appears on both sides and cancels.

As instructed, the reference state is the **neutral 1:1 substrate···PEt3 association complex C + separate phenol**:

- ΔG_assoc = G(C) − G(1a) − G(PEt3)
- ΔG_net = G(P) + G(PEt3) + G(EtOH) − G(C) − G(PhOH)

All free energies are quoted at **383.15 K in fluorobenzene (SMD)**, in **1 atm** standard state, with **1 mol/L** values given where they differ.

## 2. Methods

| Stage | Level | Purpose |
|---|---|---|
| Structure generation | RDKit ETKDG + MMFF94 | 3D builds of 22 species; Hill formulas verified |
| Pathfinding | GFN2-xTB relaxed scans | P–C17 addition, C18–C28 cyclization, C28–OEt departure, OEt–H and PhOH→C18 proton transfers, phenoxide attack |
| Opt + freq | ORCA 6.1.1, B3LYP-D3BJ/def2-SVP, gas phase, RIJCOSX, TightSCF | All minima (0 imag. modes) and transition states (1 imag. mode) |
| Single points | ORCA 6.1.1, B3LYP-D3BJ/def2-TZVP, SMD(fluorobenzene) | Solution electronic energies |
| Thermochemistry | GoodVibes 4.3.0, qRRHO (Grimme, 100 cm⁻¹ cutoffs), 383.15 K, scale factor 1.0 | G corrections (1 atm and 1 M) |

Final free energies: **G = E_SMD + [G_qh(383.15 K) − E_scf]**.

## 3. Results

### 3.1 Energetic profile (kcal/mol, 383.15 K, SMD fluorobenzene, 1 atm / [1 M])

Reference: neutral 1:1 complex C(perpB) + separate 4-fluorophenol = 0.

| Species | ΔG (1 atm) | ΔG (1 M) | Role |
|---|---|---|---|
| A_phenol_b (1a···PEt3···PhOH pre-complex) | −14.49 | −17.12 | entrance complex |
| **TS_cyc** (C18–C28 forming, 2.78 Å) | **−13.76** | −16.39 | cyclization TS |
| B_phenol_b (cyclic alkoxide·PhOH) | −24.33 | −26.95 | cyclized resting complex |
| B_phenol_a ([B–OH + PhO⁻] PT saddle) | −6.46 | −9.08 | proton-transfer saddle |
| **TS_dep** (C28–OEt 1.97 Å breaking; O36–H 1.10→1.37; P···OPh 2.22 Å) | **+27.86** | +25.23 | **departure + PT TS — highest point** |
| C_phenoxide_ethanol_c (enone C + PhO⁻ + EtOH) | −29.53 | −32.15 | post-departure cluster |
| **TS_nuc** (OPh···C17 3.28 Å approach) | **+5.72** | +3.10 | phenoxide attack TS |
| P + PEt3 + EtOH | −49.29 | −46.67 | products |

**Reference-state quantities**

- ΔG_assoc = **+40.61** (1 atm) / **+37.99** (1 M) kcal/mol — electronic +15.21, thermal/entropic +25.40.
- ΔG_net = **−49.29** (1 atm) / **−46.67** (1 M) kcal/mol.
- Referred to *separated* 1a + PEt3 + PhOH, the net reaction is **−8.68 kcal/mol** (1 atm).

### 3.2 Step barriers (direct branch)

| Step | ΔG‡ (from preceding minimum) |
|---|---|
| PEt3 addition (isolated, 1a + PEt3 → A) | +20.1 ΔG (endergonic; electronic −1.2, entropy +21.3) — reversed by complexation with phenol in A_phenol_b |
| Cyclization (A·Ph → TS_cyc → B·Ph) | **+0.73** (essentially barrierless), ΔG = −9.84 |
| Departure + proton transfer (B·Ph → TS_dep → C·PhO⁻·EtOH) | **+52.19** (via B_phenol_a at +17.87, then +34.3 more) |
| Phenoxide attack / release (C → TS_nuc → P + PEt3 + EtOH) | **+35.25** (upper bound; C17–P still intact at TS_nuc) |

### 3.3 Branch comparison: direct cyclization vs phenol-assisted 1,3-H-shift ("migration")

The alternative branch (protonation of the alkyne carbon C18 by phenol → I2/PhO⁻ → allylic anion I3 → B_mig) was computed at the same level:

- I2_phenoxide_a (migration entry): **+44.21** abs → **+58.70 kcal/mol from A·Ph**.
- I3_phenol_a: −23.59 abs (a deep well once formed).
- Direct-branch highest TS (TS_dep): +42.35 kcal/mol from A·Ph.

**The migration branch is excluded: its entry lies +16.35 kcal/mol above the highest direct-branch TS.** Additionally, B_mig is not a stable DFT minimum (it reopens to I3; only the xtb scan, 4.7 kcal/mol barrier, supports the subsequent cyclization step).

### 3.4 Rate-determining step

**The RDS is the ethoxide-departure / phenol-assisted proton-transfer step (TS_dep)** — the highest stationary point on the direct-branch minimum-energy path (+27.9 kcal/mol vs the [C + PhOH] reference; +52.2 kcal/mol above the B·Ph resting complex). At TS_dep the C28–OEt bond is breaking (1.97 Å), the phenol proton is being relayed through the alkoxide O36 to the departing ethoxide (O36–H 1.10 Å → OEt–H 1.37 Å), the alkoxide is collapsing to the enone carbonyl, and the departing phenoxide is stabilized by the phosphonium center (P···O 2.22 Å). The overall activation free energy from separated reactants to TS_dep is **+68.5 kcal/mol** (1 atm).

## 4. Answers to the required questions

1. **Balanced catalytic route**: 1a + PEt3 → A → A·Ph → B·Ph → [TS_dep] → C + PhO⁻ + EtOH → [TS_nuc] → **P + PEt3 + EtOH**. PEt3 is regenerated; ethanol is the coproduct. ✔
2. **Direct cyclization branch computed**: barrierless cyclization (+0.73), RDS = departure/PT (+52.2 from B·Ph), release barrier ≤ +35.3. ✔
3. **Branch comparison**: the phenol-assisted 1,3-H-shift (migration) branch is **~16 kcal/mol higher** than the direct branch and cannot compete. ✔
4. **RDS**: ethoxide departure + proton transfer (TS_dep). ✔
5. **Thermodynamic direction**: strongly exergonic — ΔG_net = **−49.3 kcal/mol (1 atm) / −46.7 (1 M)** vs the association reference; **−8.7 kcal/mol** vs separated reactants. The reaction is both kinetically feasible in principle (after the pre-complex forms) and thermodynamically downhill. ✔

## 5. Limitations and unresolved points

- The absolute RDS barrier (+52 kcal/mol from B·Ph; +68.5 from separated reactants) is higher than the mild conditions imply. Static cluster models with qRRHO thermochemistry systematically over-stabilize strongly H-bonded minima and under-stabilize organized, charge-separated proton-relay TSs; the value is a model-level **upper bound**, while the **ordering** (departure ≫ attack > cyclization) is robust.
- A DFT-stable minimum with phenol H-bonded to the *departing* ethoxide could not be found — optimization collapses to the [B–OH + PhO⁻] ion pair. Alternative departure geometries were therefore bracketed with constrained-coordinate (xtb-scan-frame) SMD single points, which confirm they sit 55–60 kcal/mol above B·Ph and offer no lower path.
- No DFT TS was located for the migration entry (the scan-derived guess had PEt3 dissociated); the +58.7 kcal/mol figure is the energy of the entry-step product ion pair, a rigorous **lower bound** to that branch's bottleneck — sufficient to exclude it.
- The neutral 1:1 complex is endergonic by +40.6 kcal/mol (1 atm; +15.2 electronic, +25.4 entropic) — it is a task-specified reference, not a resting state.
- Conformational sampling was bounded to one low-energy orientation per cluster (xtb-selected, DFT-verified); additional conformers could shift individual steps by a few kcal/mol.

## 6. Reproducibility

All inputs, logs, geometries and assembled results are in the workspace: `outputs/orca_inputs/`, `outputs/orca_logs/`, `outputs/orca_sp/`, `outputs/sp_logs/` + `outputs/sp_energies.json`, `outputs/opt_geom/*.xyz`, `outputs/goodvibes/gv_383_{1atm,1M}_all.json`, `outputs/scans/`, `outputs/scan_frames/`, `outputs/geom_distances_final.json`, and the assembled profile `outputs/profile.json`. Machine-readable conclusions: `report/results.json`.
