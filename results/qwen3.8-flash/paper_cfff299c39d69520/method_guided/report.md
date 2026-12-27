# Zn/Proline-Catalyzed Unsymmetrical Diyne Coupling — Computational Reproduction (method-guided)

**Paper:** `paper_cfff299c39d69520` · **Level:** wB97X-D3/def2-SVP, SMD(ethanol), Opt+Freq, 298.15 K / 1 atm (ORCA 6.1.1, managed native jobs) · **Basis of comparison:** S0 = Et2Zn + HPro + R1H + R2Br

All numbers are electronic + thermal (298.15 K) Gibbs free energies G̃, element-balanced with explicit reservoirs (every node conserves C/H/N/O/Zn/Br exactly; audit `balanced=True` for all 17 inventories, see `report/results.json` / validations). Machine-readable evidence: `report/results.json`; complete parsed tables: `outputs/profile_summary.json`, `outputs/orca_parsed.json`; every cited stdout/geometry: `outputs/orca_harvest.tgz`.

---

## 1. Active catalyst and accessibility from the precatalysts

**Species B — κ²-N,O-L-prolinate zinc ethyl, (prolinate)ZnEt — is the supported active catalyst.**

| Inventory (all +R1H+R2Br unless noted) | ΔG vs S0 (kcal/mol) |
|---|---|
| S0: Et2Zn + HPro + R1H + R2Br | 0.00 |
| **I: B + C2H6** — Zn–Et retained, prolinate N,O-chelated | **−45.49** |
| I′: B_imide + C2H6 (N-deprotonated prolidinate isomer) | −18.00 (+27.5 above B) |
| II: A = Zn(prolinate)₂ + 2 C2H6 (vs Et2Zn + 2 HPro) | −92.28 (no Zn–C bond → off-cycle) |
| ZnHPro2 = Zn(HPro)₂ + C2H6 + C2H4 (vs Et2Zn + 2 HPro) | +10.59 |
| Nadduct: Et2Zn(N-HPro)₂ (vs Et2Zn + 2 HPro) | −6.67 (no Zn–C) |

Et2Zn + L-proline → B + ethane is strongly exergonic (−45.5): the carboxylic-acid proton quantitatively protonolyzes one Zn–Et, and the carboxylate/N chelate locks Zn(II). Deprotonation of a second proline (A, ZnHPro2) is thermodynamically available but leaves **no Zn–carbon bond**; only B (and its acetylide derivative, §2) can form C–C. The imide tautomer B_imide is 27.5 kcal/mol above B. Accessibility from the precatalysts is therefore direct and essentially irreversible — consistent with the paper's observation that the Et2Zn/proline mixture (with Cs2CO3) is the working catalyst system. (Cs2CO3 is not modeled explicitly; see Limitations.)

## 2. Bond-forming chemistry, product connectivity, zinc oxidation state

**Coupling step:** the zinc acetylide **P3 = (prolinate)Zn–C≡C–Tol** (from protonolysis of B by R1H, node III = −64.77) meets R2Br as encounter complex **PC3** (−56.93; the bare P3+R2Br complex is +7.8 relative to separated P3+R2 — the encounter is loose) and undergoes **concerted C(sp)–C(sp) coupling with halogen transfer Br→Zn**, giving the diyne π-complex **PC4** (−110.18) that releases the product with ≤1 kcal/mol to **P4 = (prolinate)ZnBr** + diyne.

Assembled valley chain (G̃ − G̃(PC3), kcal/mol, three frozen distances Ca–Cb / Zn–Br / Br–Cb):

```
PC3 → csD3(+5.3) → csJ(+14.9) → csI(+32.8) → csC(+22.4) → csK(−4.3) → csA(−27.8) → PC4
      2.40/2.32/2.50  2.20/2.30/2.40  2.05/2.30/2.30  1.80/2.35/2.30  1.70/2.28/2.60  1.60/2.30/2.90
```

- **C–C bond changes:** new bond between the R1-derived acetylide carbon and the Br-bearing carbon of R2; C–Br broken (1.88→2.90 Å along the chain), Zn–C(acetylide) broken, Zn–Br(−C) formed. Product verified from the optimized geometry: p-Tol–C≡C–C≡C–Ph with C≡C = 1.218/1.217 Å and the central conjugated single bond shortened to 1.380 Å — the unsymmetrical 1,3-diyne.
- **Zn oxidation state:** formally and computationally **Zn(II) throughout** (no redox step). Zn Mulliken charges: Et2Zn +0.57, B +0.70, P3 +0.75, PC3 +0.69, PC4 +0.70, P4 +0.76, A +0.81; transferred Br is anionic (−0.41…−0.43 in P4/PC4) while it is near-neutral (+0.08) in free R2Br. Reaction evidence for the non-redox assignment: the balanced net reaction closes with all-Zn(II) species (§3), and every reduced-Zn probe fails (§below).
- **Reduced-Zn(0)/oxidative-addition alternative — rejected on evidence:** Zn(0) reservoir Et2Zn → Zn0 + C2H4 + C2H6 costs **+5.7** kcal/mol; the only converged OptTS for Zn0 + R2Br (TS_OA) has **two imaginary modes** (−22.4, −12.2 cm⁻¹) → not a first-order saddle; its relaxed product OAprod shows Zn–N coordination with the **C–Br bond intact** (Zn charge −0.14) and sits **+15.4** above its balanced reference; Zn(diyne) (P5b2) and R2ZnBr (P5) sinks are 58–80 kcal/mol above the operating floor. No valid OA pathway exists at this level.

## 3. Balanced numerical free-energy profile (G̃, kcal/mol)

| Node | Inventory (balanced) | ΔG vs S0 |
|---|---|---|
| S0 | Et2Zn + HPro + R1H + R2Br | 0.00 |
| I | **B** + C2H6 + R1H + R2Br | −45.49 |
| III | **P3** (Zn–C≡C–Tol) + 2 C2H6 + R2Br | −64.77 |
| IV | **PC3** (P3···R2Br) + 2 C2H6 | −56.93 |
| — | coupling transition region: csI upper bound / csJ–csC brackets | **−24.14 (upper) / −42.0…−34.5 (brackets)** vs S0 |
| VI | **PC4** ((prolinate)ZnBr···diyne) + 2 C2H6 | −110.18 |
| V | **P4 + diyne + 2 C2H6** (products of one turnover) | **−110.74** |

Elementary steps (all balanced; products − reactants on the same reservoir):

| Step | Inventory | ΔG‡ local (upper bound) | ΔG_rxn |
|---|---|---|---|
| Precatalyst activation | Et2Zn + HPro → B + C2H6 | ≤ TS_ET2 plateau (E_el −4.4 vs reactants; unconverged) | −45.49 |
| Alkyne activation (protonolysis) | B + R1H → P3 + C2H6 | **prB +33.70** (prA +13.61; prC unconverged plateau) | −19.28 |
| C–C coupling + Br→Zn | PC3 → PC4 (via csD3→csJ→csI) | **csI +32.79** upper; brackets csJ +14.9 / csC +22.4; TS3f E_el plateau +25.3 | −53.25 (PC3→PC4) |
| Product release | PC4 → P4 + diyne | **rlA +0.97** (essentially barrierless; TSrel plateau below reference) | −0.56 |

Zn(0) single point uses the analytic monatomic Sackur–Tetrode translation term (−9.98 kcal/mol at 298.15 K/1 atm, m = 65.38 amu).

## 4. Principal activation demand: local barrier vs highest common-reference height

- **Largest local step barrier (upper bound):** protonolysis **33.70 kcal/mol** (prB vs B+R1H); coupling is comparable (**32.79** csI upper bound; the valley maximum sits between csJ +14.9 and csI +32.8; TS3f E_el plateau +25.3).
- **Highest activation height referenced to the common S0:** protonolysis transition region at **−11.79 kcal/mol** (S0 basis); coupling at −24.1 (upper bound). **Every computed transition region lies below S0.**
- **The difference (33.70 − (−11.79) = 45.49) is exactly the depth of the B + ethane pre-equilibrium well:** catalyst formation from the precatalysts is so exergonic that it buries each intermediate; the intrinsic step barriers remain large, but referenced to the starting mixture nothing climbs above zero. The profile floor (P4 + diyne, −110.7) makes the coupling thermodynamically driving; the kinetic demand is entirely the ~33 kcal/mol *local* barriers reached from the buried wells.
- Caveat applied throughout: constrained-surface maxima are **upper bounds**, not validated saddles (no converged first-order saddle was obtained at this level; failure documented in results.json `failure_report`).

## 5. Conditional Eyring comparison, 298.15 K vs 398.15 K (what the 125 °C experiment demands)

Assumptions (explicit): κ = 1; unit activities; the same 1 atm standard state at both temperatures; constant ΔG‡ vs ΔT, plus the constant-ΔH‡/ΔS‡ variant using ORCA enthalpies (ΔS‡ = (H‡−G‡ − Σ(H−G)refs)/298.15). These are conditional elementary-step timescales — **not TOFs, not measured rates**.

| Bound barrier | k(298.15 K) | t½(298 K) | k(398.15 K) | t½(398 K) | k ratio |
|---|---|---|---|---|---|
| Coupling ≤ 32.79 (csI) | 5.7×10⁻¹² s⁻¹ | 1.4×10⁶ d | 8.3×10⁻⁶ s⁻¹ | **23 h** (dH/dS: 3.4 d) | 1.46×10⁶ |
| Protonolysis ≤ 33.70 (prB) | 1.2×10⁻¹² s⁻¹ | 6.5×10⁶ d | 2.6×10⁻⁶ s⁻¹ | **3.0 d** (dH/dS: 796 d) | 2.13×10⁶ |
| Coupling ≥ 14.90 (csJ, if the true saddle is low) | 7.5×10¹ s⁻¹ | 9.3 ms | 5.5×10⁴ s⁻¹ | 12.6 µs | 7.4×10² |
| Release ≤ 0.97 (rlA) | 1.2×10¹² s⁻¹ | < 1 µs | 2.4×10¹² s⁻¹ | < 1 µs | 2.0 |

**What this supports about heating to 125 °C:** at room temperature the two bound steps are computationally frozen (half-lives ~10⁶–10⁷ days); raising 25→125 °C multiplies each by 1.5–2.1 million and moves the rate-determining region from geological to **laboratory timescales (hours–days at the bounds)**. Since the experiment actually runs on an hours–days scale at 125 °C, the computed profile is consistent with true barriers in the upper half of the bracket window (≈20–33 kcal/mol above the buried intermediates); if the real saddles sat near the csJ bracket the reaction would already be fast at 25 °C, which the paper's thermal requirement argues against. The Eyring analysis therefore quantifies *why heating is needed*: the catalytic wells are deep (−45 to −65 kcal/mol), and accessing their transition regions costs the full ~33 kcal/mol intrinsic step height.

## 6. Conclusions

1. **Active catalyst:** κ²-N,O-(prolinate)ZnEt (B), accessed from Et2Zn + L-proline with ΔG = −45.5 kcal/mol (ethane loss); bis-proline/imide/N-adduct variants carry no Zn–C bond or sit 10–28 kcal/mol above on balanced references → off-cycle.
2. **Chemistry:** Zn(II) acetylide (P3) + R2Br → C–C coupling with concerted Br→Zn transfer → (prolinate)ZnBr (P4) + p-Tol-C≡C-C≡C-Ph. Zinc is Zn(II) in every catalytic species (formal bookkeeping + Mulliken +0.57…+0.81); the Zn(0)/oxidative-addition alternative is contradicted (no valid saddle; unstable intermediates; Zn0 reservoir +5.7).
3. **Balanced profile:** 0 → −45.5 (B) → −64.8 (P3) → −56.9 (PC3) → −110.2 (PC4) → −110.7 (P4+diyne) kcal/mol; net one-turnover ΔG = **−110.7**.
4. **Activation demand:** largest local upper-bound barrier 33.7 (protonolysis) / 32.8 (coupling, bracketed ≥14.9), while all S0-referenced heights are ≤ −11.8; the 45.5 kcal/mol offset is precisely the catalyst-formation well.
5. **125 °C:** conditional Eyring shows the bound steps require the thermal regime (10⁶-day → hours/days half-lives; ×10⁶ rate gain); release is barrierless. Consistent with a true rate-determining barrier in the upper bracket window; no claim of a converged transition state is made.

**Evidence & provenance:** 183 managed jobs (see `outputs/job_inventory.json`), all scientific computation via managed ORCA native jobs and managed analysis programs; receipts acknowledged per job. Key artifacts: `outputs/orca_harvest.tgz` (all stdout + geometries, sha in results.json), `outputs/profile_summary.json`, `outputs/orca_parsed.json`, deck generators under `code/`.

**Limitations:** constrained-surface bounds replace saddles; soft imaginary modes (<60 cm⁻¹) persist on floppy minima (ΔG ≤ 0.43 impact, TightOpt-audited); Cs2CO3/ethanol aggregation not explicit; formal solute standard state; single-level DFT; Eyring figures conditional.
