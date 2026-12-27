# Case 13 — Local N/O bond-formation competition in the quinoxalin-2(1H)-one / diazo ester / blue-light system

**Case ID:** `case_13`
**Structured results:** `report/results.json` (metrics `m_*`, states `st_*`, evidence `ev_*`, claims `c_*`)

---

## 1. Question and direct answer

**Question.** For the supplied quinoxalin-2(1H)-one (A), diazo ester (B) and blue-light/DCM reaction system, which of the supplied N-connected (P_N) and O-connected (P_O) candidate products is favoured by the *local bond-formation competition*?

**Direct answer.** On the common local precursor defined below, the **O-connected channel has the marginally lower Gibbs barrier**, but the two channels are **essentially degenerate**:

| quantity | N-channel (→ P_N) | O-channel (→ P_O) | difference |
|---|---|---|---|
| ΔG‡ (B3LYP-D3BJ/def2-SVP, Gibbs) | **+5.44** | **+4.48** | ΔΔG‡(N−O) = **+0.96** |
| ΔG‡ (DLPNO-CCSD(T)/def2-TZVP//DFT, Gibbs) | +15.79 | +15.77 | ΔΔG‡(N−O) = **+0.01** |
| ΔE‡ (B3LYP-D3BJ/def2-SVP, electronic) | −5.27 | −10.32 | ΔΔE‡(N−O) = **+5.06** |
| ΔE‡ (DLPNO-CCSD(T)//DFT, electronic) | — | — | ΔΔE‡(N−O) = **+4.11** |
| ΔE‡ (wB97X-D3/def2-TZVP, electronic) | −11.39 | −15.54 | ΔΔE‡(N−O) = **+4.15** |

**Subtraction order (fixed throughout):** ΔΔ‡(N−O) = ‡(N-channel) − ‡(O-channel). A **positive** value means the N-channel barrier is higher, i.e. the **O-connected product P_O is favoured**.

**Prediction:** the local bond-formation competition marginally favours the **O-connected product P_O** (C5–O12 bond formation). However, the preference is only ≈1 kcal/mol in Gibbs terms (and ≈0.01 kcal/mol at the CCSD(T) level), so the honest conclusion is that **the local competition is near-degenerate and does not strongly discriminate between the two sites**.

Separately, **P_N is the thermodynamic product**: G(P_N) − G(P_O) = **−8.61 kcal/mol** (metric `m_dPN_PO`). The kinetic and thermodynamic preferences therefore point to different sites.

---

## 2. Common local precursor, composition, proton position and electronic states

**Common local precursor (the reference for every number in this report):**

> separated, individually optimized **quinoxalin-2(1H)-one in its lactam tautomer** (st_A_lactam) **+ singlet carbene :C(Ph)(CO2Me) in its lowest conformer** (st_C_singlet), both in CPCM dichloromethane.

This is the chemically justified common precursor for *both* channels: it contains the same two reactants, in the same tautomeric and spin state, and the only difference between the two channels is *which atom of A attacks the carbene carbon*. Using the same reference for both makes the N/O difference a true local site-selectivity comparison.

**Proton position.** The N–H proton sits on the ring nitrogen **N1** (lactam tautomer, N1–H, C2=O12). The alternative lactim tautomer (O12–H) is higher by **+7.15 kcal/mol** in Gibbs energy (metric `m_lactim`, evidence `ev_A_lactim`), so the lactam is the reactive tautomer and the transferring proton is the N1–H proton.

**Composition and electronic states (declared per the strict state policy):**

| state | identity | charge | multiplicity |
|---|---|---|---|
| st_A_lactam | quinoxalin-2(1H)-one, lactam | 0 | 1 |
| st_A_lactim | quinoxalin-2(1H)-one, lactim | 0 | 1 |
| st_B_diazo | diazo ester precursor | 0 | 1 |
| st_C_singlet | singlet carbene :C(Ph)(CO2Me), lowest conformer | 0 | 1 |
| st_C_triplet | triplet carbene :C(Ph)(CO2Me) | 0 | 3 |
| st_TS_N1 / st_TS_O | N- / O-channel transition states | 0 | 1 |
| st_ylide_O | O-ylide (post-O-attack) | 0 | 1 |
| st_P_N / st_P_O | N- / O-connected products | 0 | 1 |

All species are neutral closed-shell singlets except the triplet carbene reference.

---

## 3. Active-species and reaction models proposed and tested

Four independent model questions were posed and answered computationally.

1. **Which tautomer of A is reactive?** The lactim tautomer is +7.15 kcal/mol above the lactam in G (`m_lactim`). → **Lactam (N1–H) is the reactive form.**
2. **Which carbene spin state reacts?** Both bond-forming channels were computed on the **singlet** carbene surface. The singlet–triplet gap is **small and method-dependent**: the triplet is 0.72 kcal/mol *below* the singlet at B3LYP-D3BJ, but 5.24 kcal/mol *above* it at DLPNO-CCSD(T)//DFT (`m_stgap`). The CCSD(T) estimate (singlet ground state) is the more reliable and supports a singlet-insertion mechanism. Crucially, **both N and O channels start from the same singlet carbene**, so the N/O site comparison is independent of this gap.
3. **Is blue light the right trigger?** TD-DFT on the diazo ester gives S1 = **2.679 eV = 462.8 nm** (`m_tddft_eV`, `m_tddft_nm`), matching the 467 nm LED (2.654 eV). → Photochemical S1 excitation of B, followed by N2 extrusion, generates the singlet carbene.
4. **What happens after the first bond forms?** The O-ylide (post-O-attack zwitterion) **is not a minimum** — it relaxes directly to P_O (`ev_ylide_O`). So proton transfer after O-attack is **barrierless**. The N-channel, by contrast, passes through a genuine H-transfer transition state (TS_N1).

---

## 4. Stationary points and their validation

All geometries are B3LYP-D3BJ/def2-SVP with CPCM(ε = 8.93). Every reported minimum has **zero imaginary frequencies** and every transition state has **exactly one**, with the imaginary mode verified to have the correct chemical character (Hessian and mode decomposition in `ev_TS_N1` / `ev_TS_O`).

### 4.0 Reference re-optimization (important)

The first-pass optimization of the isolated singlet carbene converged to a **first-order saddle** (one imaginary frequency, −176.33 cm⁻¹) lying **11.4 kcal/mol above** the true minimum. Displacing along that imaginary mode in **both** directions and re-optimizing converged to the same true minimum (all 57 frequencies real; lowest torsions 47/54 cm⁻¹; identical connectivity — still :C(Ph)(CO2Me)). **All barriers below use this re-optimized true minimum as the reference.** Because the same reference is used for both channels, the N/O difference is unaffected; only the absolute heights depend on it.

### 4.1 N-channel transition state TS_N1 — N1–H insertion

- One imaginary frequency: **−1390.06 cm⁻¹** (`m_TS_N1_imag`).
- **Imaginary-mode character:** dominated (99.6 %, displacement 0.9964 au) by the transferring **H atom** (atom 16); next largest contributions are tiny (≤0.023 au). The mode is the H shuttling between N1 and C5.
- Geometry: r(N1–H) = 1.32 Å (breaking), r(H–C5) = 1.386 Å (forming), r(N1–C5) = 2.694 Å (forming, still long).
- **Chemical assignment:** this is the **N1–H insertion** transition state — the H is in flight from N1 to the carbene carbon while the N1–C5 bond forms.
- Reached by relaxed scan of r(N1–H) from 1.02 → 1.90 Å (`ev_scan_N1`).

### 4.2 O-channel transition state TS_O — O12 attack on C5

- One imaginary frequency: **−116.36 cm⁻¹** (`m_TS_O_imag`).
- **Imaginary-mode character:** dominated by **O12** (0.2958 au) and **C5** (0.2865 au) — i.e. the O12···C5 stretch; the H on N1 is essentially a spectator.
- Geometry: r(O12–C5) = 2.295 Å (forming), r(N1–H) = 1.041 Å (**still intact**).
- **Chemical assignment:** this is the **O12–C5 bond-formation** (nucleophilic O-attack) transition state.
- Reached by relaxed scan of r(O12–C5) from 4.20 → 1.45 Å (`ev_scan_O1`).

### 4.3 Products (connectivity verified from the optimized geometries)

| product | new bond | length | C5–H | assignment |
|---|---|---|---|---|
| P_N | C5–N1 | 1.462 Å | 1.104 Å | N-connected (N-alkylated quinoxalin-2-one) |
| P_O | C5–O12 | 1.427 Å | 1.099 Å | O-connected (O-alkylated enol ether) |

In **both** products the transferring H has moved from N1 onto the carbene carbon C5 (nearest H to N1 is >2.5 Å in both), and C5 carries the new H. The two products differ only in whether C5 is bonded to N1 or to O12.

### 4.4 Pathway (connectivity) evidence

Relaxed scans connect each transition state to a reactant-side encounter complex and descend to the product side:

- **N-channel:** scan_N1 (r(N1–H) 1.02 → 1.90 Å) starts at the N-H···carbene encounter complex (ΔE = −10.41 kcal/mol, `m_Nprec_dE`), rises to TS_N1, then descends monotonically to the product. Barrier from this precursor: **+5.15 kcal/mol** (`m_Nprec_bar`).
- **O-channel:** scan_O1 (r(O12–C5) 4.20 → 1.45 Å) starts in a nearly **flat** approach region (ΔE ≈ −13 to −14.7 kcal/mol, `m_Oprec_dE`), crosses a very shallow shoulder at TS_O, then descends steeply into P_O. Barrier from the shallow approach minimum: **+4.39 kcal/mol** (`m_Oprec_bar`).

---

## 5. Barriers on the common reference — explicit arithmetic

All values at 298.15 K, 1 atm standard state, CPCM dichloromethane (ε = 8.93), harmonic thermochemistry (ORCA standard; no low-frequency scaling). Energies in Hartree, converted with 1 Eh = 627.509474 kcal/mol.

**Reference (common precursor):**

```
G(ref)  = G(A_lactam) + G(C_singlet)
        = -492.52028185 + -497.39563554 = -989.91591739 Eh

E(ref)  = E(A_lactam) + E(C_singlet)
        = -492.616923208066 + -497.506351169805 = -990.123274377871 Eh
```

**Gibbs barriers (B3LYP-D3BJ/def2-SVP):**

```
ΔG‡(N) = G(TS_N1) - G(ref) = -989.90725030 - (-989.91591739) = +0.00866709 Eh
       = +0.00866709 × 627.509474 = +5.44 kcal/mol

ΔG‡(O) = G(TS_O) - G(ref) = -989.90877701 - (-989.91591739) = +0.00714038 Eh
       = +0.00714038 × 627.509474 = +4.48 kcal/mol

ΔΔG‡(N-O) = ΔG‡(N) - ΔG‡(O) = +5.44 - (+4.48) = +0.96 kcal/mol   → O favoured
```

**Electronic barriers (B3LYP-D3BJ/def2-SVP):**

```
ΔE‡(N) = E(TS_N1) - E(ref) = -990.131668493170 - (-990.123274377871) = -0.008394115 Eh
       = -5.27 kcal/mol

ΔE‡(O) = E(TS_O) - E(ref) = -990.139725555546 - (-990.123274377871) = -0.016451178 Eh
       = -10.32 kcal/mol

ΔΔE‡(N-O) = -5.27 - (-10.32) = +5.06 kcal/mol   → O favoured
```

**CCSD(T)//DFT correction.** For each species X, G_CC(X) = E_CC(X) + [G_DFT(X) − E_DFT(X)]:

```
G_CC(A_lactam)  = -492.362007308726 + (-492.52028185  + 492.616923208066) = -492.265365951 Eh
G_CC(C_singlet) = -497.258241648354 + (-497.39563554  + 497.506351169805) = -497.147526019 Eh
G_CC(ref)       = -492.265365951 + -497.147526019 = -989.412891970 Eh

G_CC(TS_N1) = -989.612151959513 + (-989.90725030 + 990.131668493170) = -989.387733767 Eh
G_CC(TS_O)  = -989.618704002702 + (-989.90877701 + 990.139725555546) = -989.387755457 Eh

ΔG‡_CC(N) = -989.387733767 - (-989.412891970) = +0.025158203 Eh = +15.79 kcal/mol
ΔG‡_CC(O) = -989.387755457 - (-989.412891970) = +0.025136513 Eh = +15.77 kcal/mol
ΔΔG‡_CC(N-O) = +15.79 - (+15.77) = +0.01 kcal/mol   → degenerate

ΔΔE‡_CC(N-O) = E_CC(TS_N1) - E_CC(TS_O)
             = -989.612151959513 - (-989.618704002702) = +0.006552043 Eh = +4.11 kcal/mol
```

**Functional check (wB97X-D3/def2-TZVP single points on the DFT geometries):**

```
E_wb(ref) = -493.256924440103 + -498.143878735056 = -991.400803175159 Eh
ΔE‡_wb(N) = -991.418959703667 - (-991.400803175159) = -0.018156529 Eh = -11.39 kcal/mol
ΔE‡_wb(O) = -991.425566871345 - (-991.400803175159) = -0.024763696 Eh = -15.54 kcal/mol
ΔΔE‡_wb(N-O) = -11.39 - (-15.54) = +4.15 kcal/mol   → O favoured
```

**Thermodynamic product difference:**

```
G(P_N) - G(P_O) = -990.00808305 - (-989.99435994) = -0.01372311 Eh = -8.61 kcal/mol
```

**Tautomer and spin references:**

```
G(A_lactim) - G(A_lactam)   = -492.50888009 - (-492.52028185) = +0.01140176 Eh = +7.15 kcal/mol

B3LYP:  G(C_triplet) - G(C_singlet) = -497.39677628 - (-497.39563554) = -0.00114074 Eh = -0.72 kcal/mol
CCSD(T): E_CC(C_triplet) - E_CC(C_singlet) = -497.249896610424 - (-497.258241648354)
                                         = +0.008345038 Eh = +5.24 kcal/mol  (singlet lower)
```

**Encounter-complex (precursor) energies and barriers from them (electronic):**

```
E(N-precursor) = -990.139867184263 (scan_N1 step 1, r(N1-H)=1.02 Å)
ΔE(N-precursor) = -990.139867184263 - (-990.123274377871) = -0.016592806 Eh = -10.41 kcal/mol
E(O-precursor) = -990.146714736130 (scan_O1 step 3, r(O12-C5)=3.91 Å)
ΔE(O-precursor) = -990.146714736130 - (-990.123274377871) = -0.023440358 Eh = -14.71 kcal/mol

barrier from N-precursor: E(TS_N1) - E(N-precursor) = +0.008198691 Eh = +5.15 kcal/mol
barrier from O-precursor: E(TS_O) - E(O-precursor) = +0.006989181 Eh = +4.39 kcal/mol
```

The same qualitative ordering is obtained whether the barrier is measured from the separated precursor (ΔΔG‡ = +0.96) or from each channel's own encounter complex (electronic: +5.15 vs +4.39, i.e. O lower by 0.76 kcal/mol).

---

## 6. Why the electronic and Gibbs preferences differ: ZPE compensation

The electronic preference for the O-channel (+5.06 kcal/mol at DFT; +4.11 at CCSD(T); +4.15 at wB97X-D3) is **much larger** than the Gibbs preference (+0.96 / +0.01). The reason is thermochemistry, and it is physical rather than an artefact:

```
ZPE(TS_N1) = 0.27125937 Eh = 170.22 kcal/mol
ZPE(TS_O)  = 0.27646796 Eh = 173.49 kcal/mol
ZPE(TS_O) - ZPE(TS_N1) = +0.00520859 Eh = +3.27 kcal/mol   (metric m_zpe_penalty)
```

In **TS_N1** the transferring H is already shared between N1 and C5 (both bonds weakened), so its zero-point energy is low. In **TS_O** the N1–H bond is still fully intact (1.041 Å), so the full N–H zero-point energy is retained. This +3.27 kcal/mol ZPE penalty — plus a smaller entropic/enthalpic term — almost exactly cancels the 4–5 kcal/mol electronic advantage of the O-channel, leaving the Gibbs barriers nearly degenerate.

---

## 7. Method sensitivity

- **The N/O difference is robust in sign and small in magnitude at every level tested:** +0.96 kcal/mol (B3LYP-D3BJ Gibbs), +0.01 kcal/mol (DLPNO-CCSD(T)//DFT Gibbs), +4.15 kcal/mol (wB97X-D3 electronic). All agree the O-channel is lower, and all agree the competition is close.
- **The absolute barrier heights are *not* robust.** At B3LYP-D3BJ/def2-SVP the Gibbs barriers are +5.44/+4.48 kcal/mol; at DLPNO-CCSD(T)//DFT they are +15.79/+15.77 kcal/mol. The electronic barriers are negative at both levels (ΔE‡ = −5.27/−10.32 at DFT). This large spread reflects how differently the two methods treat the separated carbene reference and the dispersion-bound encounter geometry. **Only the difference, not the absolute height, should be used.**
- Because the electronic barriers are negative and the Gibbs barriers small, the reaction is in a **barrierless-to-weakly-activated, capture-influenced regime**, where the "barrier" is not the sole determinant of rate.

---

## 8. Kinetic versus thermodynamic site preference

- **Kinetically (local bond formation):** O-channel marginally favoured (ΔΔG‡(N−O) = +0.96 kcal/mol; essentially degenerate at CCSD(T)).
- **Thermodynamically:** P_N favoured by 8.61 kcal/mol.

Therefore, if product formation is irreversible and capture-controlled, **both products should form competitively**, with at most a slight lean toward P_O. If the products can equilibrate, or if the effective conditions are reversible, **P_N is the expected thermodynamic sink**.

---

## 9. What this local comparison establishes — and what it does not

**Established (supported by the computations above):**

1. From a single, clearly defined common local precursor (lactam A + singlet carbene in its lowest conformer), the O-connected bond-formation transition state lies marginally lower in Gibbs energy than the N-connected one (ΔΔG‡(N−O) = +0.96 kcal/mol; +0.01 at CCSD(T)).
2. Both transition states are genuine first-order saddles with chemically correct imaginary modes (H-transfer for N; O–C stretch for O), and each is connected to its reactant and product by relaxed scans.
3. The near-degeneracy has a specific physical origin: the +3.27 kcal/mol ZPE penalty of the intact N1–H bond in TS_O cancels the ~4–5 kcal/mol electronic preference for O-attack.
4. P_N is the thermodynamic product by 8.61 kcal/mol.
5. The singlet carbene is the reactive spin state (CCSD(T) places it 5.24 kcal/mol below the triplet), and the lactam is the reactive tautomer.

**Not established by this local comparison (explicitly out of scope):**

- **Upstream generation:** the photochemical yield of the singlet carbene from B (only the absorption wavelength was verified, not the quantum yield).
- **Complete spin network:** how fast intersystem crossing competes with insertion (the gap is small and method-dependent).
- **Whole-reaction selectivity, product populations and yield:** these require encounter-complex populations, diffusion/capture rates, competing trapping by solvent or B itself, and downstream irreversible steps. The local barrier difference alone does **not** predict the experimental P_N:P_O ratio.

---

## 10. File inventory (retained native inputs, outputs and geometries)

All ORCA decks were authored under `code/orca/` and executed through the managed native layer; each job directory under `outputs/execution_jobs/job_<id>/` retains the staged `*.inp`, the full `stdout.log`, and the geometry/Hessian files.

| evidence | label | job directory | files |
|---|---|---|---|
| `ev_A_lactam` | lactam A opt+freq | `job_a962f59cbcea4088b89d267c1f8c96b6` | `A_lactam_optfreq.{inp,xyz}`, `stdout.log` |
| `ev_A_lactim` | lactim A opt+freq | `job_de59403bd9bc4d4cb10bf3c44cd25e17` | `A_lactim_optfreq.{inp,xyz}`, `stdout.log` |
| `ev_B_diazo` | diazo B opt+freq | `job_8a880ae8993d495998ee4b8345cbd050` | `B_diazo_optfreq.{inp,xyz}`, `stdout.log` |
| `ev_C_singlet` | singlet carbene opt+freq (true minimum) | `job_51a2bd75e50b486f956d8cd33d3c42c6` | `C_singlet_optfreq.{inp,xyz,hess}`, `stdout.log` |
| `ev_C_triplet` | triplet carbene opt+freq | `job_3227473236fe44c982a2e8c18061107a` | `C_triplet_optfreq.{inp,xyz}`, `stdout.log` |
| `ev_TS_N1` | N-channel TS opt+freq | `job_27c977fd9f37489d884034ceabb773d5` | `TS_N1_optts.{inp,xyz,hess}`, `stdout.log` |
| `ev_TS_O` | O-channel TS opt+freq | `job_e2244391694f4f989ffdc6666df479a3` | `TS_O_optts.{inp,xyz,hess}`, `stdout.log` |
| `ev_ylide_O` | O-ylide opt+freq | `job_9414aad37d884e8486f269bab78238f6` | `ylide_O_optfreq.{inp,xyz}`, `stdout.log` |
| `ev_P_N` | N-product opt+freq | `job_4888d93f37a749a7941c6cfd14371748` | `P_N_optfreq.{inp,xyz}`, `stdout.log` |
| `ev_P_O` | O-product opt+freq | `job_ac723bd77e514982a646c2477c8ba224` | `P_O_optfreq.{inp,xyz}`, `stdout.log` |
| `ev_scan_N1` | N-channel relaxed scan | `job_cfb5dfd64b3d4f298b32125832a27299` | `scan_N1.inp`, trajectory XYZ, `stdout.log` |
| `ev_scan_O1` | O-channel relaxed scan | `job_ef5ac2b0035a4cae8d98bb0a68c7af5c` | `scan_O1.inp`, trajectory XYZ, `stdout.log` |
| `ev_C_singlet_cc` | singlet carbene CCSD(T) | `job_457367bd61f949e1a87b02ec63851860` | `C_singlet_dlpno.inp`, `stdout.log` |
| `ev_C_triplet_cc` | triplet carbene CCSD(T) | `job_20de168e25a84e4a96024b66e6b74d39` | `C_triplet_dlpno_normal.inp`, `stdout.log` |
| `ev_*_cc` | other DLPNO-CCSD(T) single points | `job_e4f6b853…`, `job_a03c7880…`, `job_a6bfa42f…`, `job_d2318d2c…`, `job_07d40a82…`, `job_6656b820…`, `job_a28d5623…` | `<label>_dlpno*.inp`, `stdout.log` |
| `ev_*_wb` | wB97X-D3 single points | `job_6e05dcb7…`, `job_1dd6c411…`, `job_caa4f749…`, `job_57843c3b…` | `<label>_wb97x.inp`, `stdout.log` |
| `ev_B_diazo_td` | TD-DFT excitations | `job_b322d3ad2a7343ca9e4e611c5278e210` | `B_diazo_tddft.inp`, `stdout.log` |

Consolidated parsed log: `outputs/consolidated_logs.txt` (all ORCA stdout logs, section-delimited).
Consolidated parsed metrics: `outputs/execution_jobs/job_77198c4aacc842c9987640b0362aa336/outputs/reaction_analysis.json`.
Analysis/generation scripts: `code/gen_structures.py`, `code/build_complexes.py`, `code/select_complexes.py`, `code/make_ylide_o.py`, `code/analyze_reaction.py`, `code/gen_report.py`.

---

## 11. Unresolved items and caveats

1. **Reference quality.** The isolated singlet carbene has a shallow first-order saddle (−176.33 cm⁻¹) 11.4 kcal/mol above the lowest conformer. This report uses the **re-optimized true minimum** as the reference. The N/O difference is unaffected (same reference for both channels); only the absolute barrier heights depend on this choice.
2. **The singlet–triplet gap is small and method-dependent**: triplet 0.72 kcal/mol below the singlet at B3LYP-D3BJ, but 5.24 kcal/mol *above* at DLPNO-CCSD(T)//DFT. The CCSD(T) value (singlet ground state) is the more reliable and supports the singlet-insertion mechanism, but the exact gap is not pinned down. Both N/O channels were computed on the singlet surface, so the site comparison is unaffected.
3. **Absolute barrier heights are strongly method-sensitive** (B3LYP-D3BJ Gibbs: +5.44/+4.48 kcal/mol; DLPNO-CCSD(T) Gibbs: +15.79/+15.77 kcal/mol; electronic barriers negative at both). The overall rate is therefore likely influenced by association/capture and by the reactant-reference accuracy, not by a single well-defined TS height. The local barrier comparison does not by itself determine the product ratio, which also depends on encounter-complex populations, intersystem crossing, and downstream irreversible steps — precisely the distinction between the local bond-formation competition established here and whole-reaction selectivity.
4. **Only the N/O difference is robust** across levels of theory; absolute heights are not.
5. **Continuum solvation only** (CPCM, ε = 8.93); no explicit solvent or specific solute–solvent effects.
6. **The direct O-approach scan (`scan_O2`) failed to complete** (ORCA SHARK input error), so the O-channel profile relies on the O12–C5 scan (`scan_O1`) plus the independently validated TS_O. `scan_O1` was stopped before ORCA's normal-termination banner (all 19 scan steps were computed and parsed cleanly); recorded in `ev_scan_O1.validation`.
