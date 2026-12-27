# Kinetically Favored Intramolecular Rearrangement of cis-1,2-Di(buta-1,3-dien-1-yl)cyclopropane (3a)

**Paper:** `paper_a3892396b1843698` · **Schema:** `batch4.open_research.v2`
**System:** atom-mapped C11H14, neutral singlet, cis-(1R,2S) with two *E*-butadienyl arms (from `data/systems.json`)

---

## 1. Answer in brief

**The Cope rearrangement — ring expansion to the divinylcycloheptadiene `P_cope` — is the kinetically favored product-forming pathway.**

| Channel | Lowest located saddle | ΔE‡ vs R0 (r²SCAN-3c) | ΔE‡ vs R0 (B3LYP-D4) | ΔG‡ vs R0 |
|---|---|---|---|---|
| **Cope** (`TS_cope`) | synchronous C1–C2 break / C10–C13 form | **15.26 kcal/mol** | **14.53 kcal/mol** | 16.99 kcal/mol |
| **VCP-b** (`TS_vcpb`) | C10–C2 ring closure onto a ring-opened framework | **18.91 kcal/mol** | **19.10 kcal/mol** | 20.22 kcal/mol |

The Cope saddle sits **3.6 kcal/mol lower** at r²SCAN-3c and **4.6 kcal/mol lower** at B3LYP-D4. The VCP value is a *lower bound on the full path*: the ring-closure saddle is mandatory once the ring-opened intermediate is formed, and no lower alternative route to the vinylcyclopentene was found in the scans. The ring-opening step itself was bracketed at +17 to +39 kcal/mol (see §6), so the full VCP barrier lies between 18.9 and 38.8 kcal/mol — above the Cope saddle at both levels of theory under every outcome.

The two pathways differ in **mechanism**, not just in height:

* **Cope — concerted.** One saddle, one imaginary mode (−293.91 cm⁻¹). The C1–C2 σ bond breaks (1.546 → 2.240 Å) *while* the C10–C13 σ bond forms (→ 2.193 Å), with the arm π bonds shifting in step. IRC runs descend toward the **closed reactant** on one side and the **C10–C13-bonded cycloheptadiene** on the other, without detouring through any intermediate.
* **VCP — stepwise.** The `TS_vcpb` saddle does **not** connect back to the closed cyclopropane. Its reverse IRC keeps C1–C2 broken (~2.51 Å) while the C10···C2 contact breaks (2.47 → 2.64 Å), landing on a genuine **ring-opened intermediate** `I_ringopen` (C1–C2 = 2.511 Å, C1–C3/C2–C3 intact — a C1···C2 pair bridged by C3). Forward IRC forms C10–C2 (→1.62 Å) to give `P_vcpb`.

Both are **closed-shell**: broken-symmetry solutions never drop below the restricted singlet at any stationary point (ΔE ≤ 1.3×10⁻⁶ kcal/mol, ⟨S²⟩ ≈ 10⁻⁹), and singlet–triplet gaps stay large (2.49–3.51 eV). Even the ring-opened intermediate is closed-shell. The classic open-shell diradical picture for vinylcyclopropane rearrangements is **not** supported here; the supplied singlet label is confirmed, and the operative distinction is **concerted vs stepwise**.

---

## 2. What was computed

| Task | Method | Software |
|---|---|---|
| Conformer enumeration | CREST iMTD-GC / GFN2-xTB | CREST 3.0.2 |
| Geometries, frequencies, scans, TS, IRC | r²SCAN-3c (TightSCF) | ORCA 6.1.1 |
| Functional cross-check | B3LYP-D4/def2-TZVP single points | ORCA 6.1.1 |
| Open-shell diagnostics (RKS/UKS/BS/triplet) | B3LYP/def2-TZVP | PySCF 2.13.1 |
| Energetics assembly | log parsing → unified barrier table | managed Python |

Conditions: gas phase, 298.15 K, 1 atm ideal-gas standard state, harmonic RRHO (unscaled frequencies). Electronic (ΔE), enthalpy (ΔH) and Gibbs (ΔG) quantities are kept separate throughout, and **every forward barrier is referenced to the same lowest reactant conformer R0**, so conformational preparation is included.

---

## 3. Reactant arrangements

The CREST/iMTD-GC search returned 21 conformers, **all retaining the supplied cis-(1R,2S) and *E,E* side-chain stereochemistry** — so stereochemistry does not discriminate between channels. The three lowest were re-optimized at r²SCAN-3c:

| Conformer | ΔE (kcal/mol) | C1–C2 (Å) | C10···C13 (Å) | C10···C2 (Å) | Role |
|---|---|---|---|---|---|
| **R0** | 0.00 | 1.546 | 5.299 | 3.790 | extended; **global reference** |
| **R4** | +1.92 | 1.525 | 4.126 | 3.216 | folded; VCP-competent (C10 near C2) |
| **R5** | +2.47 | 1.568 | 3.407 | 3.438 | folded; **Cope-competent** (termini close) |

R0 is extended: the two diene termini are 5.30 Å apart, far too distant for C–C bond formation. Rearrangement therefore requires **conformational folding**, and this costs little (+1.9 to +2.5 kcal/mol).

---

## 4. Competing bond changes and connected products

Three product minima were built by atom-mapped bond edits and verified as true minima (zero imaginary modes):

| Product | Bond change vs 3a | ΔE vs R0 | ΔG vs R0 |
|---|---|---|---|
| `P_cope` | break C1–C2, **form C10–C13**; arm π bonds shift → 7-membered ring | −6.23 | −3.64 |
| `P_vcpa` | break C1–C3, **form C10–C3** | −13.56 | −11.80 |
| `P_vcpb` | break C1–C2, **form C10–C2** | −14.23 | −12.68 |

Note the **thermodynamic/kinetic inversion**: the vinylcyclopentenes are ~8 kcal/mol more stable than the Cope product, yet the Cope is the *faster* reaction. This is a genuinely kinetic selection, not a thermodynamic one.

---

## 5. Transition states and the barrier comparison

| | `TS_cope` | `TS_vcpb` |
|---|---|---|
| Imaginary frequency | −293.91 cm⁻¹ (only one) | −350.87 cm⁻¹ (only one) |
| C1–C2 (Å) | 2.240 (breaking) | 2.492 (essentially broken) |
| Forming bond (Å) | C10–C13 = 2.193 | C10–C2 = 2.359 |
| C1–C8 / C2–C11 (Å) | 1.355 / 1.355 (symmetric) | 1.334 / 1.373 |
| C8–C10 / C11–C13 (Å) | 1.435 / 1.435 | 1.476 / 1.404 |
| ΔE‡ vs R0 | **15.26** | **18.91** |
| ΔH‡ / ΔG‡ vs R0 | 14.47 / 16.99 | 17.69 / 20.22 |
| vs reactive conformer | 12.79 (vs R5) | 16.99 (vs R4) |
| B3LYP-D4 ΔE‡ vs R0 | **14.53** | **19.10** |

**Why the conclusion is robust.** To reach `P_vcpb` the molecule must open the cyclopropane (giving `I_ringopen`) and then exchange the C13–C16 bond for the C10–C2 bond over `TS_vcpb` (+18.91 kcal/mol, independently confirmed by the C13–C16 reclosure scan at +18.90). The only remaining unknown is the ring-opening saddle `TS1`, which four independent approaches bracket at +17 to +39 kcal/mol. Hence the VCP barrier, max(`TS1`, `TS_vcpb`), lies between 18.9 and 38.8 kcal/mol — above the Cope saddle (+15.26) under every outcome. The Cope preference does not rest on any single uncertain number.

The `P_vcpa` regioisomer was verified as a connected product, but its ring-closure saddle could not be converged (the OptTS slid into the product basin); only a constrained-scan upper bound was obtained. This does not affect the conclusion, which rests on the lower (VCP-b) channel.

---

## 6. Concerted vs stepwise — the path evidence

**Cope (concerted).** IRC from `TS_cope`:
* reactant side → C1–C2 shortens 2.24 → 2.07 Å, C10–C13 lengthens 2.40 → 2.69 Å;
* product side → C10–C13 shortens 2.24 → 1.67 Å, C1–C2 lengthens → 2.35 Å, with C1=C8 / C2=C11 emerging (1.334 Å).

One saddle, both bonds reorganizing together, straight through to the cycloheptadiene. No intermediate.

**VCP-b (stepwise).** IRC from `TS_vcpb`:
* forward → C10–C2 forms (2.25 → 1.62 Å) while C1–C2 stays broken → `P_vcpb`;
* reverse → C10–C2 *breaks* (2.47 → 2.64 Å) while C1–C2 stays broken (~2.51 Å) → **not** the closed reactant.

That reverse endpoint was re-optimized (unrestricted r²SCAN-3c) to a **true minimum** `I_ringopen` (+5.42 kcal/mol; ΔG +8.68; zero imaginary modes; lowest real modes 67.5, 76.2, 164.3 cm⁻¹). Structurally it is a **ring-expanded cyclononadiene**, not a bare diradical: as C1–C2 breaks, the arms couple through a **new C13–C16 σ bond (1.614 Å)** and the π bonds shift (C1=C8 1.346 Å, C10=C14 1.337 Å). The VCP is therefore a two-step process: **ring opening → `I_ringopen` → ring closure**, where the ring-closure saddle `TS_vcpb` exchanges the C13–C16 bond for the C10–C2 bond.

Two supplementary checks reinforce this picture. (i) An independent relaxed scan of the C13–C16 distance from `I_ringopen` passes through a maximum of **+18.90 kcal/mol at 2.245 Å whose geometry matches `TS_vcpb`** (C1–C2 = 2.497 vs 2.492 Å; C10–C2 = 2.403 vs 2.359 Å) — the same saddle recovered from a completely different coordinate — and then descends into the `P_vcpb` basin. (ii) The scans also uncovered an off-path **tricyclic [2+2] cycloadduct** (new C13–C16 and C11–C14 bonds on a cyclobutane ring, cyclopropane intact; −9.8 kcal/mol): it is separated from `I_ringopen` by a genuine first-order saddle at **+30.3 kcal/mol** (one imaginary mode, −528.4 cm⁻¹; IRC verified in both directions) and is kinetically inaccessible thermally.

**The ring-opening saddle (`TS1`, R0 → `I_ringopen`) was bracketed but not precisely converged.** Four independent approaches were tried: OptTS from either scan branch at the C1–C2 crossing, an 8-image NEB-TS between R0 and `I_ringopen`, and three relaxed scans (C1–C2 in both directions, C13–C16 arm-folding from R0, and C13–C16 reclosure from `I_ringopen`). The reactant branch rises monotonically to +25.2 kcal/mol at C1–C2 = 2.50 Å (arms still 7.3 Å apart); arm folding at closed ring reaches +57 kcal/mol; the ring-opened branch terminates at +32.7 kcal/mol by collapsing to the [2+2] adduct; NEB-TS peaked at +38.8 and refined to the +31.4 exchange saddle; OptTS attempts landed on that same saddle or on higher-order/shallow alternatives. **`TS1` is therefore bounded at roughly +17 to +39 kcal/mol** — comparable to or above `TS_vcpb` (+18.91). Either way the VCP barrier, max(`TS1`, `TS_vcpb`), lies between 18.9 and 38.8 kcal/mol and stays above the Cope saddle: the conclusion is unchanged whether ring opening or ring closure is rate-determining.

---

## 7. Closed-shell vs open-shell — tested, not assumed

A ring-opened C–C bond and the textbook VCP diradical narrative both suggest open-shell character. The calculations say otherwise. At B3LYP/def2-TZVP, for each of R0, `TS_cope`, `TS_vcpb` and `I_ringopen`:

| Diagnostic | R0 | `TS_cope` | `TS_vcpb` | `I_ringopen` |
|---|---|---|---|---|
| ΔE(UKS − RKS), kcal/mol | ~0 | ~0 | ~0 | ~0 |
| ΔE(BS − RKS), kcal/mol | 3×10⁻⁷ | 1×10⁻⁷ | 5×10⁻⁸ | 1.3×10⁻⁶ |
| ⟨S²⟩ (BS) | ~10⁻¹⁰ | ~10⁻¹⁰ | ~10⁻⁹ | ~10⁻⁹ |
| Singlet–triplet gap (eV) | 3.51 | 2.49 | 2.61 | 3.46 |

A true diradical would show a near-degenerate triplet and a broken-symmetry solution below the restricted one. None is found — including for the ring-opened intermediate. The cleaved-bond electrons delocalize into the π arms and remain paired. **Both mechanisms are closed-shell; the supplied singlet label is correct.**

*(The spin-summed natural-orbital occupation metric was numerically unstable for this basis — it failed to conserve the 80-electron count even after canonical orthogonalization — and was therefore excluded from the evidence rather than reported.)*

---

## 8. How the cyclopropane bridge organizes the bond reorganization

1. **Facial preorganization.** The cis ring junction holds both *E*-butadienyl arms on the same face. Folding to R5 costs only +2.47 kcal/mol yet brings C10 and C13 from 5.30 Å to **3.41 Å** — within bonding range for a suprafacial–suprafacial Cope. The alternative fold R4 (+1.92 kcal/mol) places C10 near C2 (3.22 Å), priming the VCP channel. Because all barriers are quoted from R0, this conformational preparation is already paid for in the reported numbers.

2. **Synchronous geometry in the Cope saddle.** In `TS_cope` the two changing bonds are nearly equal (C1–C2 = 2.240 Å, C10–C13 = 2.193 Å) and the two arms are geometrically equivalent (C1–C8 = C2–C11 = 1.355 Å; C8–C10 = C11–C13 = 1.435 Å). This symmetry is the structural signature of a concerted, aromatic 6-electron transition state — and it is only reachable because the bridge holds the arms cis and close.

3. **Strain release enables the stepwise alternative.** Breaking C1–C2 releases cyclopropane strain, which is why the ring-opened intermediate sits as low as +5.42 kcal/mol. The allylic bond-length alternation in `I_ringopen` (C1–C8 = 1.346 Å short / C8–C10 = 1.470 Å long; C2–C11 = 1.333 Å / C11–C13 = 1.504 Å) shows the cleaved-bond electrons delocalizing into the arms. This stabilization makes the stepwise VCP channel *accessible* — but the subsequent ring closure still costs more than the concerted Cope.

**Net result:** the bridge preorganizes the arms so efficiently for the pericyclic pathway that the concerted Cope wins, even though the stepwise radical-type products are thermodynamically deeper.

---

## 9. Evidence validity

| Check | Result |
|---|---|
| `TS_cope` is a first-order saddle | ✅ exactly one imaginary mode (−293.91 cm⁻¹) |
| `TS_vcpb` is a first-order saddle | ✅ exactly one imaginary mode (−350.87 cm⁻¹) |
| IRC connectivity | ✅ Cope → reactant/product; VCP-b → product/ring-opened |
| `I_ringopen` is a real intermediate | ✅ converged opt + zero imaginary modes |
| `TS_vcpb` independent-coordinate check | ✅ C13–C16 reclosure scan re-locates it at +18.90 kcal/mol, geometry <0.05 Å |
| Exchange saddle to the [2+2] adduct | ✅ +30.3 kcal/mol, one imaginary mode (−528.4 cm⁻¹), IRC both directions |
| Functional independence | ✅ B3LYP-D4 reproduces the ordering (gap 4.57 vs 3.65 kcal/mol) |
| Common reference / bookkeeping | ✅ all barriers vs the same R0; ΔE/ΔH/ΔG kept distinct; no barrier measured above a product |
| Open-shell probes | ✅ UKS, broken-symmetry and triplet all agree: closed-shell |

All calculations were run through the managed execution layer (ORCA/CREST native jobs; PySCF and parsing as managed analysis programs). Complete per-species numbers are in `outputs/execution_jobs/job_a53e64ef6b844dd6a3bfd0e137005173/outputs/final_energetics.json` and the machine-readable claims are in `report/results.json`.

---

## 10. Uncertainty and limitations

* **Ring-opening saddle bracketed, not converged.** `TS1` (R0 → `I_ringopen`) was bounded at +17 to +39 kcal/mol relative to R0 by four independent approaches (two OptTS starts, an 8-image NEB-TS, three relaxed scans) but not precisely located, so the VCP barrier is reported as max(`TS1`, `TS_vcpb`) = 18.9–38.8 kcal/mol; `TS_vcpb` itself is frequency-verified and independently confirmed. The conclusion (Cope favored) holds throughout.
* **`P_vcpa` saddle not converged.** The OptTS slid into the product basin; only a constrained-scan bound was obtained for that regioisomer.
* **Method uncertainty.** Two single-reference density functionals; no ab initio benchmark or multi-reference treatment. Absolute barriers carry ~1–2 kcal/mol uncertainty; harmonic entropic (Gibbs) contributions for a flexible C11 polyene carry up to ~1 kcal/mol additional uncertainty.
* **Gas-phase harmonic RRHO**, unscaled frequencies, 298.15 K, 1 atm, isolated molecule. No solvent, concentration, or rate-constant conversion.
* **IRC endpoints are iteration-limited** (MaxIter 20–30) and approach, but do not fully relax onto, the connected minima; connectivity was confirmed by trends plus separately optimized endpoint minima.
* **NOON metric excluded.** Natural-orbital occupations were numerically unstable for def2-TZVP (electron count not conserved) and were not used; the closed-shell conclusion rests on the energy, ⟨S²⟩ and singlet–triplet-gap diagnostics, which are mutually consistent.

**Bottom line.** Within this finite local investigation, the **concerted, closed-shell Cope rearrangement** to the divinylcycloheptadiene is the kinetically favored pathway (ΔE‡ ≈ 15.3 kcal/mol; ΔG‡ ≈ 17.0 kcal/mol), because the cis/E,E cyclopropane bridge preorganizes the two diene arms for a synchronous, aromatic bond reorganization. The competing vinylcyclopropane route to the vinylcyclopentenes, though thermodynamically more exergonic, is **stepwise** — proceeding through a genuine ring-expanded (cyclononadiene) intermediate — and its rate-determining barrier (the ring-opening and ring-closure saddles, bracketed at 18.9–38.8 kcal/mol) lies **above** the Cope saddle under every outcome.
