# case_09 — TfOH/HFIP adamantylative cyclization of (E)-hex-3-enoic acid vs the E-alkenyl tosylsulfonamide

**Submission:** `report/results.json` (case_09). All numbers below are newly computed in this run; supplied observations (product identities, E geometries, TfOH/HFIP conditions) come from `data/facts_and_conditions.json` (PI1–PI6) and `data/molecules.json`. Every energy is traceable to a managed job under `outputs/execution_jobs/`.

---

## 1. Question and answer summary

**Question.** Establish a computation-supported molecular pathway from (E)-hex-3-enoic acid to the observed *trans*-4-(adamantan-1-yl)-5-ethyloxolan-2-one in TfOH/HFIP, characterize the key local bond-forming event, compare with cyclization of N-[(3E)-hex-3-en-1-yl]-4-methylbenzenesulfonamide to its *trans* pyrrolidine, and compute the net Gibbs energies of both balanced reactions.

**Answer (headline numbers, 293.15 K, 1 M, CPCM-HFIP surrogate):**

| Quantity | Acid route | Sulfonamide route |
|---|---|---|
| Net ΔG (S + AdOH → P + H₂O) | **−14.80 kcal/mol** | **−13.25 kcal/mol** |
| Net ΔE / ΔH | −20.35 / −19.73 | −18.80 / −18.49 |
| Electrophilic addition (Ad⁺ + alkene) | barrierless (scan max −5.93 vs separated) | barrierless (scan max −7.25 vs separated) |
| Local capture barrier (bond-forming coordinate, electronic scan max) | **+0.09 kcal/mol** (O–C, essentially barrierless) | **+4.17 kcal/mol** (N–C approach) |
| Located first-order saddle near capture | COOH torsion, −25.42 cm⁻¹, **ΔG‡ +0.08** | 1,2-hydride shift, −176.07 cm⁻¹, **ΔG‡ +2.33** (competing event, *not* C–N formation) |
| Located-saddle Gibbs difference (amide − acid) | — | **+2.25 kcal/mol** |
| ωB97X-3c sensitivity (net ΔE) | −21.71 | −19.49 |

Both routes are exergonic and kinetically accessible at 293 K. The acid capture is barrierless once the COOH group is conformationally aligned; the sulfonamide pays a few kcal/mol along the N–C approach and faces a low-lying competing hydride-shift channel. Thermodynamic driving direction is method-robust; local kinetic accessibility differs between the two nucleophiles.

---

## 2. Models, conventions, and energy definitions

- **M1 (primary):** ORCA 6.1.1, `! r2SCAN-3c Opt/OptTS/AnFreq TightSCF DEFGRID3`, CPCM with **ε = 16.7, n = 1.277** as an HFIP dielectric surrogate (declared approximation: no explicit HFIP, no specific H-bonding). All species are **closed-shell singlets** with explicit charges (neutrals 0, cations +1, triflate −1). Frequency temperature 293.15 K.
- **M2 (thermochemistry):** GoodVibes 4.3.0, `--temp 293.15 --conc 1.0 --qs grimme --qh --fs 100 --fh 100`: **1 mol/L standard state**, Grimme quasi-harmonic entropy + Head-Gordon quasi-RRHO enthalpy, **100 cm⁻¹ low-frequency cutoff**.
- **M3 (sensitivity):** ωB97X-3c single points, same CPCM, on r2SCAN-3c geometries.
- **M4 (conformer generation only):** CREST/GFN2-xTB (`--gfn2 --imtdgc`), with xtb distance constraints where needed; never used for final energies.

**Energy types.** *E* = SCF electronic energy at the optimized geometry (M1 or M3). *H* = E + ZPE + thermal enthalpy correction (GoodVibes qh). *G* = H − T·S with quasi-RRHO entropy at 293.15 K and 1 M standard state. Conversion 1 Eh = 627.5094740631 kcal/mol. **Common reference:** all step and barrier values are differences between states computed with the identical M1+M2 protocol; the net reactions use the balanced inventory S + AdOH → P + H₂O in which the TfOH catalyst cancels (it is consumed in the first proton transfer and regenerated in the last deprotonation).

**Temperature note.** 293.15 K is the declared model convention; PI4 gives "room temperature" without a numerical value.

**Atom ordering (unified).** Acid route: substrate atoms S1–S8 = xyz indices 0–7 (chem C1–C6, O7, O8), adamantyl Ad2–Ad11 = indices 8–17, H appended (H27 on O8). Amide route: S1–S17 = indices 0–16 (N7 = idx6, C6′ = idx5), Ad = idx17–26. New bonds: **Ad2–C3** (electrophilic addition) and **O7/N7–C4** (5-exo capture). Chemical numbering follows the supplied mapped SMILES, not xyz order.

---

## 3. Connected acid pathway (claim C1)

Balanced catalytic cycle (TfOH regenerated):

1. **Proton transfer:** AdOH + TfOH → AdOH₂⁺ + TfO⁻. ΔG = **+6.79** kcal/mol (ΔE +5.65). A pre-equilibrium; the strong acid/high-dielectric medium and the subsequent exergonic steps pull it forward. Complex guess built with the transferring H pinned along the AdOH oxygen lone-pair direction (`code/build_corrected.py`).
2. **Ionization:** AdOH₂⁺ → Ad⁺ + H₂O. ΔG = **+2.77** (ΔE +15.74; the large entropic gain of fragmentation nearly cancels the electronic cost at 1 M). The C–O water-loss relaxed scan (3.6→6.0 Å extension, job_cc7f4976…) rises monotonically to the separated ions: **no reverse association barrier in CPCM**, so no separate ionization TS is reported.
3. **Electrophilic incorporation:** Ad⁺ + (E)-hex-3-enoic acid → C–C bond at chem-C3, cation at chem-C4. The Ad2–C3 relaxed scan (3.2→2.6 Å completed region) lies **entirely below separated reactants** (maximum −5.93 kcal/mol): **barrierless addition** (claim supported by computed profile, metric `add_acid_scan_max_vs_sep`). The scan job ended with an ORCA GUESS error at 2.5 Å after 7 converged steps; per-step energies were recovered from stdout (honestly recorded in evidence `ev_scan_add_acid`).
4. **Intramolecular capture (key local event, claim C2):** carbonyl O7 attacks C4, 5-exo, giving the protonated lactone **int2_acid** (O7–C4 1.53 Å). Combined addition+capture ΔG = **−17.21** kcal/mol.
5. **Deprotonation / catalyst regeneration:** int2_acid + TfO⁻ → *trans* lactone + TfOH. ΔG = **−7.16**; the O⋯H proton-transfer scan (1.75→0.98 Å) is monotonic downhill (−2.97 kcal/mol): **barrierless**.

**Product identity and stereochemistry.** The optimized product (job_69c9c4cf…, lowest of three DFT-relaxed CREST conformers) has the ring O–C(=O)–CH₂–CH(Ad)–CH(Et) with Ad–C3–C4–Et dihedral **141°** (trans) and ring H–C3–C4–H −105°, matching PI5. Sum of steps 1–5 reproduces the net ΔG = −14.80 kcal/mol.

### 3.1 The key local bond-forming event (acid)

- **No open carbenium minimum exists in the default COOH orientation.** The repaired open guess (`int1_acid_fix`) and every DFT-relaxed frame of a hydride-shift-blocked CREST re-search collapse to the cyclized int2 (O7–C4 1.52–1.54 Å). Evidence: `ev_int1_acid_collapse`, `ev_crest_fix`.
- **Matched open precursor:** rotating the COOH group 180° about C2–C1 and constraining O7–C4 = 3.94 Å gives a stationary open secondary carbenium (`int1_acid_coohrot_constr`, O8–C4 3.35 Å; one small imaginary mode −13.13 cm⁻¹ that is the constrained coordinate itself — a constraint artifact, explicitly flagged).
- **Profiles:** relaxed O7–C4 scan 3.94→1.5 Å has a shallow maximum **+0.09 kcal/mol** (electronic) at ≈3.79 Å; ultra-fine 2.4→1.8 Å scan is monotonic downhill. The bond formation itself is **essentially barrierless**.
- **Located TS:** OptTS from the scan-max region converged to a first-order saddle with **one imaginary frequency −25.42 cm⁻¹**, whose mass-unweighted components are dominated by H27/O7/O8 — a **COOH torsion** that gates the attack, not the C–O stretch (O7–C4 = 3.776 Å at the saddle).
- **Gibbs barrier (matched precursor, unified GoodVibes convention):** G(TS) − G(coohrot open) = **+0.08 kcal/mol** — below thermal energy; read as "no significant barrier". (The earlier assembly file `final_profile.json` lists +0.78 for this quantity because it used ORCA's own 1 atm/1 cm⁻¹-cutoff G for the constrained precursor; a dedicated GoodVibes run, job_517d4d01…, removed the convention mismatch. Both values are documented; the unified +0.08 is the reported one.)
- **Connectivity:** ± displacement along the imaginary mode followed by unconstrained optimization gives **plus → open COOH-rot conformer** (O7–C4 4.33 Å, E −774.860645) and **minus → int2_acid** (O7–C4 1.53 Å, E −774.903181). Reaction mode: conformational gate + barrierless 5-exo O-capture. Endpoint optimization substitutes for a full IRC (decks prepared, not executed; listed in unresolved).

**Interpretation:** the kinetic gate for acid cyclization is *conformational* (COOH rotation), not the C–O bond-forming step.

---

## 4. Connected sulfonamide pathway (claim C3)

1–2. Same catalyst activation/ionization steps (shared inventory).
3. **Electrophilic incorporation:** Ad2–C3 scan 3.2→1.5 Å entirely below separated Ad⁺ + sulfonamide (max **−7.25 kcal/mol**): barrierless. Unlike the acid, the amide gives a **genuine open secondary carbenium minimum** `int1_amide_fix` (N7–C4 4.401 Å, Ad2–C3 1.648 Å, zero imaginary frequencies; correct H placement verified). Addition step: ΔE **−7.11**, ΔG **+6.07** (positive only from bimolecular association entropy at 1 M).
4. **5-exo N-capture:** the relaxed N7–C4 approach from the open minimum rises to **+4.17 kcal/mol (electronic) at 3.75 Å**; below 3.65 Å the constrained scan switches to a hydride-shift branch (those points are excluded from the barrier region). Capture to **int2_amide** (pyrrolidinium, N7–C4 bonded) is deeply exergonic: ΔG **−33.10** (ΔE −40.12).
5. **Deprotonation:** int2_amide + TfO⁻ → *trans* pyrrolidine + TfOH is **uphill in the isolated complex** (ΔG **+4.22**; N–H⋯OTf scan rises +11.4 kcal/mol electronic). In bulk this proton must be carried by other bases (excess AdOH, HFIP network) — not modeled; recorded in unresolved. The net reaction remains −13.25 kcal/mol because the inventory is state-function based.

**Product identity/stereochemistry:** optimized *trans*-3-(adamantan-1-yl)-2-ethyl-1-tosylpyrrolidine (job_169bea83…), Ad–C3–C4–Et dihedral **−107°** (trans), matching PI6.

### 4.1 Local TS validation vs full-route account (amide)

- OptTS from the 3.75 Å scan maximum converged to a saddle with **one imaginary frequency −176.07 cm⁻¹**, but the mode is a **1,2-hydride shift**: H36 bridges C6′ (1.153 Å) and the cationic C4 (1.816 Å); N7–C4 is 3.758 Å (no C–N formation). **ΔG‡ = +2.33 kcal/mol** above the open minimum.
- **Endpoint connectivity:** minus → open `int1_amide` (N7–C4 4.28 Å, E −1499.803901); plus → a rearranged species with **N7=C6′ iminium (1.288 Å), N–S cleaved**, and CH₂ at C4 (E −1499.846816). This is a *competing* local event, not the productive capture.
- **Constrained searches for the C–N saddle failed:** one H-shift constraint converged to a second-H-shift TS (−18.33 cm⁻¹); two constraints were infrastructure-killed at cycle 21; the Hessian-restart continuation (job_de32a63a…) kept regenerating H-shift imaginary modes (−246.3, −107.8 cm⁻¹, dominated by H36/H37/H33) and was cancelled after diagnosis. **No isolable first-order C–N saddle was found.**
- Therefore: the **full connected route** to the trans pyrrolidine is established by the barrierless addition profile, the open minimum, the +4.17 kcal/mol approach maximum, the deep int2 minimum and the exergonic net reaction; the **validated local TS** characterizes the competing hydride shift. This distinction is exactly what claim C3 and `unresolved` record.

---

## 5. Acid vs sulfonamide kinetic contrast (claim C4)

Compatible precursor definition: both are the **open secondary carbenium after Ad⁺ addition** (acid = COOH-rotated constrained conformer; amide = true minimum), same M1+M2 convention.

| Comparison | Acid | Amide | Δ(amide−acid) |
|---|---|---|---|
| Located-saddle ΔG‡ | +0.08 (COOH torsion) | +2.33 (hydride shift) | **+2.25 kcal/mol** |
| Bond-forming coordinate, electronic scan max | +0.09 | +4.17 | **+4.07 kcal/mol** |
| ωB97X-3c located-saddle ΔE‡ | +0.10 | +5.66 | +5.56 kcal/mol |

**Supported kinetic conclusion:** at 293 K both routes proceed, but the acid capture has essentially no local barrier once aligned, while the sulfonamide (i) pays ~4 kcal/mol along the N–C approach and (ii) has a low-lying (+2.3 kcal/mol) hydride-shift channel that competes with capture. The acid route is kinetically smoother; this is consistent with the preparative observation of the lactone under mild conditions, while the sulfonamide comparison requires the higher approach cost. No Eyring rate constants were fitted; the contrast is energetic. Caveat: the two located saddles describe different modes, so the like-for-like bond-forming comparison uses the scan maxima.

---

## 6. Net thermodynamics, balanced inventories (claim C5)

**Acid:** C₆H₁₀O₂ + C₁₀H₁₆O → C₁₆H₂₄O₂ + H₂O (TfOH cancels).
ΔG = G(P_acid) + G(H₂O) − G(S_acid) − G(AdOH) = **−14.80 kcal/mol**; ΔE −20.35; ΔH −19.73.

**Amide:** C₁₃H₁₉NO₂S + C₁₀H₁₆O → C₂₃H₃₃NO₂S + H₂O.
ΔG = **−13.25 kcal/mol**; ΔE −18.80; ΔH −18.49.

Step bookkeeping (ΔG, kcal/mol): PT +6.79 → ionization +2.77 → addition (amide) +6.07 → capture (amide) −33.10 → deprotonation (acid −7.16 / amide +4.22). The sums reproduce the net values within rounding; the acid addition+capture is combined (−17.21) because no open acid minimum exists.

**Driving direction vs kinetic accessibility:** both net reactions are exergonic (product-driven), the acid by ~1.6 kcal/mol more. Yet the amide's local capture coordinate has a real approach cost and a competing rearrangement, while the acid's is barrierless — thermodynamic favorability does not imply equal local kinetic accessibility, and the computations separate the two.

**Method sensitivity (M3):** ωB97X-3c/CPCM single points on 15 states give net ΔE −21.71 (acid) / −19.49 (amide); ionization ΔE +18.35 (vs +15.74), amide capture ΔE −37.94 (vs −40.12), deprotonation −3.91/+5.65 (vs −6.15/+7.04). **All signs and orderings are preserved**; absolute ion/proton-transfer energies shift by a few kcal/mol as expected when changing functional, which is why implicit-solvent ion steps carry the largest method uncertainty while the net reactions and the barrier ordering are robust.

---

## 7. Validation summary

- **Minima:** all 12 stable-species optimizations converged with ORCA normal termination and **zero imaginary frequencies** (GoodVibes `im_frequency_wn` empty); identities checked from connectivity; product trans relationships verified by dihedrals. Ad rotamers of int2 (120°/240°) were optimized and lie within 0.1 kcal/mol — the reported conformers are the lowest found.
- **TSs:** exactly one imaginary frequency each; mode character assigned from mass-unweighted normal-mode components; **connectivity proven by ± imaginary-mode displacement + unconstrained optimization** (four endpoint jobs), not assumed.
- **Profiles:** relaxed scans with per-step convergence; branch switches detected by H-placement/connectivity analysis (`code/analyze_acid_branch.py`) and excluded from barrier regions; the failed acid-addition scan region is explicitly bounded.
- **Electronic state:** every deck carries explicit charge and multiplicity 1 (closed-shell singlets); no unrestricted or open-shell states were needed.

## 8. Failed attempts and data-integrity findings (retained, claim C6)

1. **1,2-hydride-shift corruption of the first-generation acid int1 lineage** (H moved chem-C3→C4, giving a CH₂/primary-cation isomer that cannot form the observed lactone). Diagnosed by per-carbon H counts; repaired by H-coordinate swap + constrained CREST. All corrected geometries re-verified. Original acid/amide TS jobs on the corrupted lineage were also infrastructure-killed and their partial outputs are used for **no** reported number.
2. **Infrastructure kills** (disk I/O error / return −9) on first-generation TS jobs, the acid deprotonation scan v1, and the two-constraint amide TS. Each was reconciled from saved job state and continued under **new** submission keys from collected artifacts; nothing was resubmitted unchanged.
3. **ORCA GUESS error** terminating the acid addition scan at 2.5 Å (7 steps converged; profile recovered from stdout).
4. **Amide C–N saddle not isolable** despite three constrained strategies (Section 4.1) — reported as an unresolved limitation, with the scan-maximum barrier used instead.
5. Two duplicate ωB97X TS single-point submissions (made before checking that the originals were running fine) were cancelled by the agent; the original jobs completed normally and supply the reported energies.

## 9. Unresolved items

See `unresolved` in `results.json`: missing amide C–N TS; constrained acid precursor artifact; truncated acid addition scan; bulk-assisted amide deprotonation; implicit-only HFIP; fate of the iminium hydride-shift endpoint; IRC not executed (endpoint proof used); single-conformer thermochemistry; infrastructure interruptions.

---

*All computations ran as managed MCP jobs (ORCA 6.1.1, GoodVibes 4.3.0, CREST/GFN2-xTB, programmable analyses in the `core` runtime). Evidence entries in `results.json` carry native input/output paths, settings and validation for every claim.*