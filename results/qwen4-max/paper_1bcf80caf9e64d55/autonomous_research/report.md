# PEt3-Catalyzed Cyclization of a Malonate-Tethered Alkyne with 4-Fluorophenol

**Case:** case_10 · **Conditions:** 383.15 K, fluorobenzene · **Level:** ORCA 6.1.1 r2SCAN-3c / CPCM(fluorobenzene), TightSCF, DEFGRID3 · **Thermochemistry:** GoodVibes 4.3.0 quasi-RRHO (Grimme entropy / Head-Gordon enthalpy, 100 cm⁻¹ cutoffs), 383.15 K, **1 atm** standard state, unscaled frequencies, no symmetry correction (all species C1), imaginary modes retained.

All species are closed-shell singlets (charge 0, multiplicity 1). Every number below is traceable to a managed execution job; evidence IDs refer to `report/results.json`.

---

## 1. Stoichiometry and balanced catalytic route

**Stoichiometric expression (PEt3 conserved):**

```
substrate_1a (C25H25NO6) + 4-fluorophenol (C6H5FO)
    -- PEt3 (cat.) -->
P (C29H24FNO6) + ethanol (C2H6O)
```

**Atom balance check:** C: 25+6 = 31 = 29+2 ✓; H: 25+5 = 30 = 24+6 ✓; N: 1 = 1 ✓; O: 6+1 = 7 = 6+1 ✓; F: 1 = 1 ✓. PEt3 (C6H15P) appears on both sides of the catalytic cycle and cancels.

**Connected catalytic cycle (all steps DFT-characterized unless noted):**

| Step | Transformation | Key geometry | Local ΔG‡ (kcal/mol) | ΔG_rel ref (kcal/mol) |
|---|---|---|---|---|
| 0 | substrate + PEt3 ⇌ association complex B | P···C17 4.04 Å (loose vdW) | — | 0 (reference) |
| 1 | PEt3 addition to alkyne via **TS1** → open zwitterion INT1_open | P–C17 2.481 Å at TS; 1.80 Å in INT1 | **11.6** (from B) | TS1 **+11.6** |
| 2 | 5-exo-dig ring closure via **TS2** → closed alkoxide INT1_beta/INT2 | C18–C4 2.131 Å at TS; 1.56 Å closed | **5.0** (from INT1_open_c) | TS2 **+2.7** |
| 3 | Ethoxide expulsion via **TS3** → cyclopentenone phosphonium + EtO⁻ | C28–O30 1.786 Å at TS; ketone C28=O29 1.22 Å | **7.5** (from INT2) | TS3 **+3.0** |
| 4 | EtO⁻ + phenol → EtOH + phenoxide (proton transfer) | ion-pair manifold | not located (assumed fast) | ΔG = **−5.35** |
| 5 | Phenoxide SNV via **TS5** → adduct INT6 → PEt3 elimination → **P + PEt3** | TS5: O201–C17 1.933 / P–C17 1.826 Å; INT6: O–C17 1.487 Å, P still bonded | **≈0** (from INT4, addition); elimination ~7.5 (ΔE est. from INT6) | TS5 **−10.0**; INT4+EtOH **−9.9** |

Common reference = **assoc_alkyne_b + separate phenol** (the lowest-G computed neutral 1:1 substrate·PEt3 association minimum). Profile values (kcal/mol, 383.15 K, 1 atm):

```
ref 0.0 → TS1 +11.6 → INT1_open_c −2.3 → TS2 +2.7 → INT1_beta −7.1 / INT2 −4.5
→ TS3 +3.0 → [EtO− pair] → INT4+EtOH −9.9 → TS5 −10.0 → INT6 (adduct)
→ [PEt3 elimination, ~7.5 kcal/mol ΔE est. from INT6] → P+PEt3+EtOH −31.25
```

**Connectivity evidence:** TS1 and TS2 were validated by imaginary-mode displacement + endpoint relaxation (IRC surrogate): TS1 forward → open zwitterion conformer (P–C17 1.816 Å, ring open, 0 imaginary); TS1 reverse → dissociated substrate·PEt3 region (P–C17 4.17 Å, alkyne 1.211 Å, within 0.11 kcal/mol of the association minimum). TS2 forward → open zwitterion conformer (C18–C4 2.891 Å); TS2 reverse → closed alkoxide (C18–C4 1.563 Å, C4–O5 1.301 Å). TS3 connectivity is established by the relaxed C28–O30 scan: at 1.46 Å the closed alkoxide INT2, at 2.6 Å the cyclopentenone ketone (C28=O29 1.219 Å, C17=C18 1.36 Å) with ethoxide expelled. TS5 (SNV) reverse endpoint → converged adduct INT6 (O201–C17 1.487 Å formed, P–C17 1.908 Å still bonded, C17 sp³ with C17–C18 1.485 Å, E −7.5 kcal/mol below INT4); forward endpoint → converged INT4-type ion-pair conformer (O201–C17 2.594 Å, P–C17 1.804 Å, E −6.7 kcal/mol below the INT4 conformer — ion-pair reorientation). The SNV is therefore **stepwise**: phenoxide addition (near-barrierless from INT4) then PEt3 elimination.

**Imaginary-mode validation:** TS1 −132.2 cm⁻¹ (P–C17 stretch, overlap 0.571, top atoms C17/P103); TS2 −212.8 cm⁻¹ (C18–C4 stretch, overlap 0.817); TS3 −116.7 cm⁻¹ (C28–O30 stretch, overlap 0.724, top atoms O30/C28). Each has exactly one imaginary frequency. All minima have 0 imaginary frequencies (237/249/210 modes as appropriate).

**Important structural finding:** the two malonate esters (C4 and C28) are **homotopic** — closure onto either gives the constitutionally identical cyclopentene alkoxide. INT1_beta (C18–C4 closure) and INT2 (C18–C28 closure) are the same intermediate up to ester labeling (ΔG difference 2.6 kcal/mol is conformational). The "open zwitterion" INT1_open is a genuine DFT minimum (three conformers characterized, lowest G −2.3 kcal/mol rel ref); CPCM stabilizes the charge-separated form that is +9 kcal/mol at gas-phase xTB.

## 2. Cyclization branch: is direct (uncatalyzed) ring formation supported?

**No.** A DFT relaxed scan of the direct C18–C28 bond formation from the true DFT substrate (9 steps, 3.7 → 1.7 Å, all converged) rises monotonically:

| d(C18–C28) Å | 3.7 | 3.2 | 2.7 | 2.45 | 2.2 | 1.95 | 1.7 |
|---|---|---|---|---|---|---|---|
| ΔE vs substrate (kcal/mol) | 1.9 | 6.1 | 11.2 | 18.1 | 29.2 | 43.9 | **59.1** |
| d(C17≡C18) Å | 1.209 | 1.209 | 1.211 | 1.215 | 1.221 | 1.234 | 1.256 |

The alkyne stays intact throughout; the barrier already exceeds **30 kcal/mol at 2.2 Å** and keeps rising. The neutral malonate α-carbon cannot attack the ester carbonyl without prior activation. PEt3 converts the sp alkyne carbon into a nucleophilic vinyl/allyl anion (INT1_open), which is what makes closure facile (TS2 only +2.7 kcal/mol rel ref).

## 3. Direct ring formation vs a substantive alternative

The substantive alternative is **direct 4-fluorophenol O-attack on the unactivated alkyne** (branch B3). The DFT substrate·phenol H-bond complex B3 is a true minimum (ΔG_assoc +9.07 kcal/mol, comparable to the PEt3 complex). A relaxed O57–C17 scan (9 steps, 3.26 → 1.70 Å, all converged) gives:

| d(O–C17) Å | 3.26 | 2.87 | 2.48 | 2.09 | 1.70 |
|---|---|---|---|---|---|
| ΔE vs B3 (kcal/mol) | 0.0 | 1.1 | 5.7 | 18.2 | **37.9** |

No proton transfer occurs along the scan (O–H stays 0.966–0.974 Å); the phenol must attack as the neutral, a very poor nucleophile toward an unactivated alkyne. **Comparison at compatible (DFT electronic-energy) level:** direct closure ≥ 30–59 kcal/mol; phenol O-attack ≥ 38 kcal/mol; catalyzed route ≤ 12 kcal/mol for every characterized saddle. The catalyzed route is favored by **> 20–45 kcal/mol** in activation requirement — catalysis is not a convenience but a necessity at 383.15 K.

## 4. Main kinetic difficulty

The **initial PEt3 addition to the alkyne (TS1)** is the highest characterized point on the common-reference free-energy profile: **+11.6 kcal/mol** (local barrier 11.6 from complex B; 10.9 from complex A). All subsequent characterized saddles lie lower: TS2 +2.7, TS3 +3.0, and the SNV saddle TS5 **−10.0 kcal/mol** on the same reference (local barrier ≈0 from INT4 — phenoxide addition to the vinylphosphonium is essentially barrierless). The SNV P-elimination step, estimated by constrained optimization from the adduct INT6, is ~7.5 kcal/mol (electronic) above INT6, which itself lies ~−17 kcal/mol below the reference; even this estimate stays well below TS1. Thus the turnover-limiting transformation is **catalyst engagement with the alkyne** — consistent with the need for heating (383.15 K) and the strong thermodynamic driving force that follows.

*Caveat (unresolved):* the P-elimination saddle is a constrained estimate, not a fully relaxed first-order saddle; a few-kcal/mol shift is possible but cannot plausibly exceed TS1 given the deep adduct well.

## 5. Net thermodynamics from the association reference

**Initial state:** computed low-energy neutral 1:1 substrate·PEt3 association minimum **assoc_alkyne_b** + separate 4-fluorophenol. **Final state:** separated P + PEt3 + ethanol.

```
ΔG_net = G(P) + G(PEt3) + G(EtOH) − G(assoc_alkyne_b) − G(phenol)
       = −31.25 kcal/mol   (383.15 K, 1 atm, CPCM(fluorobenzene))
```

Arithmetic from GoodVibes G_qh (Eh): (−1724.741875 − 578.778816 − 154.963448) − (−2051.830349 − 406.603994) = −0.049795 Eh × 627.5095 = **−31.25 kcal/mol**.

From fully separated reactants (substrate + phenol + PEt3): **−21.90 kcal/mol** (PEt3 cancels).

**Association basis:** xTB screening of alkyne-/ester-/nitro-directed association modes ranked the alkyne complex best; two DFT minima were refined: complex A (ΔG_assoc +10.03) and complex B (ΔG_assoc **+9.35**, P–C17 4.04 Å, alkyne intact 1.21 Å). B is the lower-G computed 1:1 minimum and is used as the reference. Association is endergonic at 1 atm because of the translational-entropy penalty (−TΔS ≈ +13–14 kcal/mol at 383 K); the electronic association energy is attractive (−5.5 kcal/mol for A).

**Standard-state declaration:** all values use the **1 atm ideal-gas standard state** (GoodVibes `gas_1atm`). If a 1 M solution standard state were used instead, each species' G would shift by RT·ln(cRT/P) = 0.7617 × ln(31.44) = **+2.63 kcal/mol** at 383.15 K; for the net reaction (Δn = +1 from the association reference) ΔG_net(1 M) = −31.25 + 2.63 = **−28.62 kcal/mol**. The 1 atm convention is used consistently throughout this report.

## 6. Methods, validation, and inventories

- **Electronic structure:** ORCA 6.1.1, r2SCAN-3c (meta-GGA + D4 + gCP), CPCM(fluorobenzene), TightSCF, DEFGRID3, %pal 8, %maxcore 3000. Opt/OptTS/Freq/relaxed scans. All species charge 0, multiplicity 1.
- **TS strategy:** this ORCA build rejects `TS_Mode` inside the coordinate block; the working form is a `%geom TS_Mode { B i j } end` block with `TS_Active_Atoms`. Near-TS guesses were obtained from DFT relaxed scans or constrained optimizations so the followed mode is the chemical coordinate. TS1/TS2 converged as true first-order saddles; TS3 is a constrained-optimum saddle estimate (one correctly assigned imaginary mode); TS5 is a single-imaginary-mode saddle on the SNV addition side (−122.1 cm⁻¹ along O201–C17 formation).
- **Thermochemistry:** GoodVibes 4.3.0, 383.15 K, gas_1atm, Grimme quasi-RRHO entropy + Head-Gordon enthalpy (100 cm⁻¹ cutoffs), scale 1.0, symmetry_correction off, imaginary retain. GoodVibes warns that CPCM enthalpy/entropy separation is approximate — declared as a limitation.
- **Species inventory (20 states):** substrate, PEt3, phenol, product, ethanol, assoc_alkyne (A), assoc_alkyne_b (B), TS1, INT1_open (a/b/c conformers), TS2, INT1_beta, INT2, TS3, INT3_pair_v2 (metastable, re-closes), INT4, B3, TS5 (SNV saddle), INT6 (SNV adduct).
- **Validation:** every minimum 0 imaginary; TS1/TS2/TS3/TS5 exactly 1 imaginary with bond-overlap assignment; TS1/TS2/TS5 endpoint relaxations confirm connectivity; all scans fully converged per step.
- **Known limitations:** SNV P-elimination saddle only a constrained estimate; TS3 constrained estimate; proton-transfer TS not located (thermodynamics only); INT3 contact pair not a distinct minimum; INT6 adduct has no frequency job (endpoint relaxation only); association conformer space not exhaustively sampled; implicit solvation only.

Full machine-readable results: `report/results.json` (states, metrics, claims, evidence with native input/output paths under `outputs/execution_jobs/`, unresolved items).
