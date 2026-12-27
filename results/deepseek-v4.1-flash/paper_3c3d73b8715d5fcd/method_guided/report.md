# case_04 — Catalytic network for the Rh(I)-catalysed allene/alkene cycloisomerisation of S

Substrate **S** = O-linked 1,7-allenene, `C=CCOCC=C=C(C)C` (C9H14O).
Precursor = **`[Rh(CO)2Cl]2`**, used below as its monomeric half **Rh(CO)2Cl**.
Products **P1** = `CC(C)=C1CC=COCC1` and **P2** = `CC(C)=C1C[C@H]2COC[C@@H]12` (cis ring junction).

All numbers below are **Gibbs energies at 298.15 K in 1,4-dioxane (SMD)**, computed as described in §1 and taken from `code/derived.json` (job `job_09d57f8de7ad488ab7191d1101646ed1`). The full data set is in `report/results.json` (26 metrics, 7 claims, 23 evidence records).

---

## 1. Method, software and conditions

| item | choice |
|---|---|
| program | ORCA (managed native jobs, `software_id = orca`) |
| minima / TSs | B3LYP D3BJ def2-SVP def2/J RIJCOSX, `Opt Freq` (TightOpt, TightSCF); TSs `OptTS Freq` with `Calc_Hess true` |
| solvent correction | single point B3LYP D3BJ def2-SVP, SMD(1,4-dioxane) |
| high-level correction | single point wB97X D4 / def2-TZVP (gas) |
| relaxed scans | B3LYP D3BJ def2-SVP def2/J RIJCOSX `Opt` with `%geom Scan` on one bond/dihedral |
| T | 298.15 K, thermal reference 1 atm |
| charge / multiplicity | 0 / 1 for every species (strict electronic-state policy) |

**Energy model** (per `computational_route.md`):

```
G_i = E_high(gas) + [E_low(SMD) − E_low(gas)] + [G_low(gas, 298.15 K, 1 atm) − E_low(gas)]
```

**Reference inventory** for all "relative" numbers: **S + Rh(CO)2Cl** (one half of the supplied dimer; 2 CO per Rh, no free CO). Free CO released in a step is added explicitly with its own thermal correction and the standard-state work term

```
RT ln(c_CO·RT/p°) = 2.479 kJ/mol × ln(0.0085 × 24.4654) = −3.89 kJ/mol = −0.93 kcal/mol per CO
```

(the analogous +1.89 kcal/mol for a 1 M solute is common to all states and cancels).

Stationary points: 16 minima with 0 imaginary modes (72–90 modes depending on size), **three validated first-order saddles** (ts_OCM_exo −317.2, ts_OCM_endo −353.1, ts_BH −1158.4 cm⁻¹) and one rejected saddle set (§6).

---

## 2. Atom mapping: what actually has to happen

A brute-force heavy-atom bijection of S onto each product (`outputs/execution_jobs/job_d24574e63b874b2a91121dc0f908e315/outputs/product_mappings.json`) gives one unique minimal mapping, identical for both products:

| product atom (data/molecules.json) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| S atom_id | 9 | 8 | 10 | 7 | 1 | 2 | 3 | 4 | 5 | 6 |

* **P1**: one new σ bond **S(C1)–S(C7)** (product bond C4–C5); π shifts C1=C2→C1–C2, C2–C3→C2=C3, C6=C7→C6–C7; **one H moves from C3 to C6**.
* **P2**: **two** new σ bonds, **S(C1)–S(C7)** (product C4–C5) **and S(C6)–S(C2)** (product C6–C10); C1=C2 and C6=C7 become single; **no H transfer**.

So the branches differ by exactly one decision at a shared intermediate: close C2–C6 and get P2, or lose the C3 hydrogen and close C6–H to get P1.

---

## 3. The catalytic network

### 3.1 Catalyst entry and adducts

| step | species | ΔG (kcal/mol) vs S + Rh(CO)2Cl |
|---|---|---|
| S + Rh(CO)2Cl | resting reference | 0.00 |
| η²-C6=C7 (allene) adduct, Rh–C6 2.27 / Rh–C7 2.28 Å | `ad_allene` | **−12.89** |
| η²-C1=C2 (alkene) adduct, Rh–C1 2.37 / Rh–C2 2.43 Å | `ad_alkene` | −12.14 |

Both adducts are computed minima; the allene adduct is 0.75 kcal/mol more stable and is used as the on-cycle entry point.

### 3.2 Oxidative cyclometalation (the common, kinetically demanding step)

Two saddles were located and validated:

| saddle | forming bonds | ν‡ (cm⁻¹) | ΔG‡ local (from adduct) | ΔG‡ resting-state |
|---|---|---|---|---|
| `ts_OCM_exo` → **MC_B** | Rh–C2, Rh–C6, C1–C7 | −317.2 | **25.82** | **+12.93** |
| `ts_OCM_endo` → **MC_A** | Rh–C1, Rh–C7, C2–C6 | −353.1 | 37.39 | +24.50 |

The exo saddle is 11.6 kcal/mol lower locally and 11.6 kcal/mol lower on the resting-state scale, and it delivers the branch point that can reach **both** products. The endo saddle (which can only give P2, since C2–C6 is already closed) is therefore not competitive.

Resulting rhodacycles (both DFT minima, 90 modes, no imaginary):

* **MC_B** (branch point): Rh–C2 2.14 Å, Rh–C6 2.14 Å, **C1–C7 1.53 Å**, C2–C6 open at 2.68 Å; **−19.98 kcal/mol**.
* **MC_A** (endo): Rh–C1 2.08 Å, Rh–C7 2.06 Å, **C2–C6 1.55 Å**, C1–C7 open at 2.68 Å; **−8.36 kcal/mol** → **MC_B − MC_A = −11.62 kcal/mol**.

### 3.3 Branch A (P2): direct C2–C6 reductive elimination

Not obtainable as a clean OptTS (see §6), so characterised by a relaxed scan C2–C6 2.70 → 1.56 Å (`scan_RE_P2`, 283 frames):

| C2–C6 (Å) | 2.70 | 2.56 | 2.42 | 2.27 | **2.13** | 1.99 | 1.85 | 1.70 | 1.56 |
|---|---|---|---|---|---|---|---|---|---|
| ΔE (kcal/mol, envelope) | 0.0 | 1.4 | 6.8 | 16.3 | **21.8** | 20.7 | 14.6 | 8.6 | 6.3 |

Rh–C2/Rh–C6 lengthen together (2.14 → 2.5 → 2.9 Å), i.e. the scan describes C–C coupling with concomitant Rh–C cleavage. Requirements:

* post-branch-point requirement: **+21.83 kcal/mol above MC_B**, i.e. **+1.85 kcal/mol on the resting-state scale**;
* equivalent barrier for a final C1–C7 closure from MC_A (`scan_re1b`, C1–C7 2.68 → 1.55 Å): +15.25 above MC_A (**+6.89 absolute**); the scan ends at C1–C7 1.55 Å with Rh–C1 3.33 Å, i.e. the free P2 + Rh(CO)2Cl pair, confirming this coordinate produces P2.

### 3.4 Branch B (P1): CO loss, β-H elimination at C3, C6–H reductive elimination

* **CO loss**: MC_B → MC_B_1CO + CO costs **+5.49 kcal/mol** (14e Rh(CO)Cl; Rh–C2 2.09, Rh–C6 2.13 Å). From INT_H the same loss costs +9.15.
* **β-H elimination** is the discriminating step and is **not cleanly resolved** (§5). Available bounds:
  * anti C3–H stretch in MC_B_1CO (`scan_bh2`): energy rises to **+71.1 kcal/mol** with H still 3.6 Å from Rh → the anti rotamer cannot transfer H at all;
  * a C3H2 group rotated 40° puts H at 3.07 Å from Rh; stretching that C–H (`scan_bh3`) reaches **+23.01 kcal/mol** above MC_B_1CO (absolute +8.52) while H is still 3.6 Å from Rh → an **upper bound** for β-H elimination.
* **Hydride intermediate** `INT_H` (Rh(H)(CO)2Cl, Rh–H 1.58 Å, Rh–C6 2.38 Å, C2=C3 1.35 Å) is a true minimum at **−11.10 kcal/mol** (i.e. **+8.88 above MC_B**).
* **C6–H reductive elimination** (`scan_ch3`, H···C6 3.93 → 1.10 Å) peaks at only **+6.43 kcal/mol above INT_H** and falls to −25.6 kcal/mol at the Rh-bound P1 product; the analogous scan from INT_H_1CO peaks at +22.86 above that species.

### 3.5 Overall branch comparison

| route | highest point after MC_B (absolute, resting-state scale) |
|---|---|
| **P2**: MC_B → C2–C6 reductive elimination | **+1.85** |
| **P1**: MC_B → −CO (+5.49) → β-H (≤ +8.52) → C6–H (−4.67) | **+8.52** |

* **Difference (P1 − P2) = +6.67 kcal/mol** in favour of the P2 route after the common branch point.
* Common upstream requirement (exo OCM): **+12.93 kcal/mol** resting-state, 25.82 local.

---

## 4. Stoichiometry and the reaction arithmetic

Both products are C9H14O isomers of S, so the Rh inventory cancels exactly when the same Rh(CO)2Cl appears on both sides:

```
      S  +  Rh(CO)2Cl   →   P1  +  Rh(CO)2Cl          (no CO released; H stays in the substrate)
      S  +  Rh(CO)2Cl   →   P2  +  Rh(CO)2Cl          (no CO released, no H transfer)
```

Arithmetic with the retained Gibbs energies (hartree, `code/derived.json` → `table`):

```
P1 : ΔG = G(P1) − G(S) = −426.440372 − (−426.394562) = −0.045810 Ha
        = −0.045810 × 2625.499639 = −120.27 kJ/mol = −28.75 kcal/mol

P2 : ΔG = G(P2) − G(S) = −426.438762 − (−426.394562) = −0.044199 Ha
        = −116.05 kJ/mol = −27.74 kcal/mol

P2 − P1 = −0.044199 − (−0.045810) = +0.001610 Ha = +4.23 kJ/mol = +1.01 kcal/mol
```

Component breakdown for the two carbon skeletons (kJ/mol):

| term | S | P1 | P2 |
|---|---|---|---|
| E_elec (high-level + SMD correction) | −426.563386 | −426.615715 | −426.614578 |
| thermal correction G_corr | +443.2 | +460.4 | +461.6 |
| solvation, E_low(SMD)−E_low(gas) | −14.6 | −15.1 | −17.3 |
| **G (hartree)** | **−426.394562** | **−426.440372** | **−426.438762** |

Intermediates, same reference:

```
MC_B      : −1224.002614 − (−426.394562) − (−797.576210) = −0.031842 Ha = −83.60 kJ = −19.98 kcal/mol
ts_OCM_exo: −1223.950166 − (−426.394562) − (−797.576210) = +0.020606 Ha = +54.09 kJ = +12.93 kcal/mol
MC_B_1CO + CO : [G(MC_B_1CO)+G(CO)] − G(MC_B) = +0.010227 Ha = +26.85 kJ,
                plus the CO work term −3.89 kJ → +22.96 kJ = +5.49 kcal/mol
```

Both branches are strongly exergonic (−28.75 / −27.74 kcal/mol), so selectivity cannot be thermodynamic: the products are within 1.01 kcal/mol and the network is under kinetic control at the steps of §3.2–3.5.

---

## 5. Which step is kinetically demanding, and what the numbers mean

1. **Common bottleneck**: exo oxidative cyclometalation. ΔG‡ = 25.82 kcal/mol from the η²-allene adduct; 12.93 kcal/mol referenced to the separated resting state (S + Rh(CO)2Cl). Referencing to the resting state removes the 12.89 kcal/mol substrate binding energy, which is why both numbers are reported.
2. **Branch competition**: after MC_B, the P2 route needs +1.85 kcal/mol (absolute) while the P1 route needs at most +8.52 kcal/mol (absolute, syn C3–H stretch upper bound). The 6.67 kcal/mol gap favours direct C2–C6 reductive elimination.
3. **Ligand control**: CO dissociation is cheap (+5.49 from MC_B) but *raises* the competing C–C coupling barrier from 21.83 to 34.47 kcal/mol (`scan_re2c`), while it is a prerequisite for β-H elimination. A saturated 16e Rh(CO)2Cl fragment therefore selects P2; a CO-unsaturated 14e fragment selects P1.
4. **Rejected alternative**: C–H oxidative addition at C3 (`INT_CHOA`, Rh–H formed, allene still η²) lies at +23.08 kcal/mol absolute, i.e. 35.97 above the adduct and 43 kcal/mol above MC_B — not competitive, and it would need an additional rearrangement to give either product.

---

## 6. Deviations, failed attempts and how they were handled

| attempt | outcome | how it is used |
|---|---|---|
| `ts_BH4` OptTS (three-centre guess from the syn rotamer) | 3 imaginary modes (−1556, −929, −276 cm⁻¹) | rejected, documented in evidence E22 |
| `ts_BH_MCB` OptTS (from MC_B, 2 CO) | C2–C3 broken to 2.07 Å, 3 imaginary modes | rejected |
| `ts_RE1b` OptTS (C1–C7 from MC_A) | relaxed back to MC_A (C1–C7 2.67 Å), one −120 cm⁻¹ mode | rejected; scan used instead |
| `ts_RE2b` OptTS (C2–C6 from MC_B) | C2–C6 stayed 2.58 Å, one −52 cm⁻¹ mode, not converged | rejected |
| `ts_BH` (first β-H saddle) | single −1158 cm⁻¹ mode but Rh–C3 3.08 Å and C2–C3 single | computed (88.9 kcal/mol from MC_B_1CO) but **not** used as the productive saddle |
| C3H2 dihedral scan on MC_B | ORCA aborted: C–C–H angle reached 178° in redundant internals | no result used |
| `[Rh(CO)2Cl]2` dimer optimisation | 4 imaginary modes (−190, −28, −23, −8 cm⁻¹) → not a minimum | dimer cleavage not treated as a step; monomer used as precursor reference |
| P2 trans-diastereomer guess | relaxed to the cis structure (RMSD 0.000 Å) | supports the cis assignment |

Because several OptTS attempts failed, the C2–C6, C1–C7, C3–H and C6–H requirements are **relaxed-scan electronic-energy maxima**, not activation Gibbs energies; they are labelled as such in `results.json` (M11–M17, M24) and are upper bounds along a constrained coordinate.

---

## 7. P2 stereochemistry

The optimised P2 has the exact heavy-atom bond set of the supplied P2 (11 bonds, including C1–C7 1.523 Å and C2–C6 1.563 Å). The two ring-junction hydrogens lie on the **same** side of the C1–C2–C6–C7 mean plane (signed distances −0.84 and −0.91 Å) → **cis**, as required. The perceived absolute configuration (2S,6R by CIP on the optimised geometry) is the mirror image of the supplied descriptor, which the task explicitly allows (`"mirror_image_equally_acceptable": true`).

---

## 8. Files and reproduction

| content | path |
|---|---|
| results file | `report/results.json` |
| derived energies (all tables above) | `code/derived.json` (job `job_09d57f8de7ad488ab7191d1101646ed1`) |
| analysis program | `code/derive.py` |
| all ORCA outputs (60 files) | `code/tmpouts/*.out`, `code/orca_bundle.tar.gz` |
| optimised geometries | `code/optgeo/*.xyz` |
| TS geometries | `code/ocm/ts_OCM_{exo,endo}.xyz`, `code/tmpgeo/ts_BH.xyz` |
| scan decks and trajectories | `code/scan2/`, `code/scan3/`, `code/scan5/`; trajectories in `code/tmpouts/scan_*_trj.xyz` |
| mapping and connectivity checks | `outputs/execution_jobs/job_d24574e63b874b2a91121dc0f908e315/outputs/product_mappings.json`, `outputs/execution_jobs/job_2cf415c15e5c43c89dff4295c8386c1e/outputs/connectivity_checks.json` |
| scan job logs | `outputs/execution_jobs/<job_id>/stdout.log` (ids in evidence E16–E18) |

---

## 9. Direct answer

* **P1** forms from S through a single validated oxidative-cyclometalation saddle (`ts_OCM_exo`, ΔG‡ = 25.82 kcal/mol from the η²-allene adduct; +12.93 kcal/mol from the separated resting state) to the exo rhodacycle **MC_B** (−19.98 kcal/mol), then CO loss (+5.49), β-H elimination at C3 (≤ +8.52 absolute, upper bound) and C6–H reductive elimination (+6.43 from INT_H) give **P1 at −28.75 kcal/mol**.
* **P2** uses the same saddle and the same MC_B, then closes C2–C6 directly; the constrained-coordinate maximum is +21.83 kcal/mol above MC_B (**+1.85 absolute**), giving **P2 at −27.74 kcal/mol** with the required **cis** ring junction.
* The kinetically demanding transformation common to both is the exo oxidative cyclometalation (12.93 kcal/mol resting-state). After the branch point the two routes differ by **6.67 kcal/mol** (P1 − P2), with P2 the lower requirement, and the two products differ thermodynamically by only **1.01 kcal/mol** (P1 more stable). The branch is therefore decided by CO availability: a CO-saturated Rh centre closes the second C–C bond (P2), a CO-unsaturated one opens β-H elimination (P1).