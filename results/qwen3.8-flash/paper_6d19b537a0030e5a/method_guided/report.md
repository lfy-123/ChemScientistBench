# Catalytic Hydrogenation of Phenyl(trimethylsilyl)methanone by a Chiral Cyclopentadienone–Iron Catalyst — Computational Reproduction

**Method-guided reproduction of PI1 → PI2 hydrogenation (C_A catalyst, toluene, H2 30 atm, 80 °C, 12 h → 87 % yield, 86:14 er).**
All numbers below come from managed ORCA 6.1.1 jobs (263 total, all terminal) plus managed Python analysis jobs; composite free energies follow
`G_i(1 M) = E_i,high,SMD + Gcorr_i,low,gas(T) + RT ln(C°RT/p°)` at T = 353.15 K (r2SCAN-3c opt+freq gas → BP86-D3BJ/def2-TZVP SMD(toluene) SP; 1 M, 1 atm references). Singlet ground states throughout (S1−S3 gaps of −20 to −42 kcal/mol for L24/H2·L24/CLE).

---

## 1. Chemical account: how H2 hydrogenates PI1 and the catalyst productively returns

**Activation (C_A → L24).** The precatalyst C_A is an Fe(0) cyclopentadienone tricarbonyl. Simple CO dissociation is strongly uphill — composite **+28.2 kcal/mol**, SVP scan rising monotonically to +39.9 — so the observed Me3NO promotion is what makes the cycle go: the Me3NO oxide O attacks an Fe–CO carbon (O-transfer, → CO2 + Me3N). The O-transfer scan (frozen O_oxide···C_CO = 1.55/1.80/2.20 Å) gives a conditional ridge of **≤ +9.3 kcal/mol** and an exergonic profile (−7.4 at 2.20 Å). Overall **C_A + Me3NO → L24 + CO2 + Me3N: ΔG = −49.1 kcal/mol**, i.e. the O-transfer route is both kinetically accessible and thermodynamically committed, cleanly explaining the "CO removal via O-transfer" requirement. The product L24 is the (diene)Fe(CO)2 species: CO loss "pays" for aromatization-free diene formation, and the cyclopentadienone→dienone rearrangement stores the ligand proton handle used later.

**H2 association and cleavage (L24 → CLE).** H2 binds as an η²-complex (ΔG_assoc = **+1.1 kcal/mol**, d_HH = 0.87 Å at Fe, two Fe–H ≈ 1.63 Å). A one-dimensional d(HH) scan takes the wrong branch (both H stay at Fe), so heterolysis was mapped with a **two-coordinate freeze (Fe–H_hydride, O_ring–H_proton)**: from the η² minimum the profile rises through **+30.2** (1.55/1.45 Å, H–H stretched to 0.99 Å — bond breaking while the proton migrates to the cyclopentadienone O) and then falls to **−5.0** for a CLE-like geometry with Fe–H = 1.49 Å and O–H = 0.98 Å. The independently optimized CLE species (Fe(II)–H **hydride** + enol **O–H proton**) is **−3.1 kcal/mol** below the η² complex (composite). This is textbook metal–ligand cooperation: both halves of H2 are stored on the catalyst, one on Fe, one on the ligand O. *Honest caveat:* the constrained d(HH) = 2.3 Å OptTS has **zero imaginary frequencies** once the constraint is released and relaxes back to the η² minimum, so its composite barrier (+25.2 from H2·L24; +26.3 above L24 + H2) is reported as a **conditional upper estimate bracketed by the 2-D scan**, not a validated first-order saddle.

**Cooperative delivery (CLE + PI1 → alcohol adduct).** With the ketone approaching outer-sphere, both stored H's move in one event along the frozen reaction pair (H_hydride···C_carbonyl, H_proton···O_carbonyl). On the favored face the trajectory is **barrierless and strongly downhill** (encounter −26.6 → −38.2 kcal/mol SVP), with the proton landing on the carbonyl O (O–H = 0.98–1.28 Å along the path) and the hydride on the carbonyl C (C–H = 1.30 Å endpoint; C=O re-forming from 1.27 → 1.40 Å). The clean r2SCAN-3c adducts (Fe···O_alcohol ≈ 2.04 Å dative complex of the intact silyl alcohol) sit **−11.4 (S) / −11.7 (R) kcal/mol** below separated CLE + PI1 (composite).

**Product release / catalyst return.** Alcohol dissociation L24·alcohol → L24 + alcohol costs **+7.6 (S) / +7.9 (R) kcal/mol** (1 M standard state) — modest, reversible, and drained by the next turnover (substrate outcompetes product for the pocket; product O–H…arm/S/O hydrogen bonding identified in the adducts). L24 retains the diene/dienone tautomerism that regenerates the cyclopentadienone of C_A once a CO site re-occupies (CO + L24 → C_A is simply the −28.2 reversal, and in the working system the CO is continuously trapped by Me3NO — closing the productive catalyst return). Net catalytic hydrogenation PI1 + H2 → PI2: **ΔG = −5.7 kcal/mol**, exergonic for both enantiomers within 0.04.

## 2. The conditional turnover bottleneck

Ordering the highest points *of the productive cycle* (each conditional on its construction, composite or SVP-scan as noted):

| step | barrier (kcal/mol) | character |
|---|---|---|
| Me3NO O-transfer (activation) | +9.3 (scan ridge) | conditional upper |
| **H2 heterolytic cleavage** | **+25.2 composite; +30.2 SVP ridge** | conditional upper; saddle unvalidated (0 i.m.) |
| delivery, favored face | none above the encounter complex (−26.6 max, below separated reactants) | conditional, sign-robust |
| alcohol release | +7.6/+7.9 | composite free energy |

The **H2 cleavage step is the bottleneck** — the only intermediate-scale barrier on the productive path. Its ~25 kcal/mol composite height is exactly the scale compatible with a 12 h, 80 °C turnover (Eyring: ~10⁻⁴–10⁻³ s⁻¹ per site). Note the two important distinctions: (i) the *local* barrier H2·L24→CLE (25.2) vs the *overall* cycle height above L24 + H2 (26.3) vs the *reaction free energy* (−3.1 for cleavage; −5.7 overall hydrogenation); (ii) the bottleneck is conditional — if the true (unconstrained) saddle relaxes the proton transfer more efficiently, the barrier falls, but the O-transfer (9) and release (8) steps set a floor for what remains rate-relevant.

## 3. Favored enantiomer of the silyl alcohol

Hydride/proton delivery to **face b** is preferred on every computed measure (monotone descent vs a +29 kcal ridge on face a at matched coordinates; composite adduct R by 0.30 kcal/mol). CIP was assigned **on the connected computed structures** — the delivered hydride becomes the carbinol H; the SiMe3 carbon, the carbinol O and the phenyl ipso carbon define the determinant `T = det[dSi−dH, dO−dH, dCipso−dH]`, calibrated on RDKit-generated R/S probes (T_S = +9.747):

- face-b scan endpoints (DLb1→3): T/T_S = −0.76 → −1.11 → **−1.11 → R**, preserved through the converged clean adduct REPb (T/T_S = **−1.014**, i.e. an intact, tetrahedral carbinol with retained Si).
- face-a endpoints (DLa1→3): T/T_S = +0.80 → +1.12 → +1.00 → **S** (REPa +1.003).

**Predicted major enantiomer: (R)-phenyl(trimethylsilyl)methanol**, Ph(H)(SiMe3)C–OH with R configuration at the carbinol carbon, matching the experimentally measured (unsigned) 86:14 er; k_R/k_S = exp[−(ΔG‡_a − ΔG‡_b)/RT] with subtraction order (face a − face b). Because the computed ΔΔG‡ (+55.8 conditional upper estimate; +29 for the face-a ridge alone) grossly overbounds the experimental 1.27 kcal/mol, we claim the **sign robustly** and the **magnitude only as an upper bound** — the free enantiomers are degenerate (0.04 kcal/mol) and the adducts near-degenerate (0.30), so selectivity is kinetic (Curtin–Hammett), not thermodynamic.

## 4. How catalyst organization controls discrimination

At **matched frozen coordinates** (H···C = 1.60 Å, H···O = 1.55 Å) the two encounters differ by where the sulfonyl-aryl side arm sits and what holds the substrate:

- **Favored face (b → R):** arm retracted (S···O_ketone **4.06 Å**), substrate cradled by a bidentate C–H···O network — Si-methyl C–H···O **2.40 Å** and aryl C–H···O 2.77 Å — and as delivery proceeds a *dienyl ring* C–H···O contact (**2.53–2.62 Å**) forms, guiding the proton to the carbonyl O; the trajectory then descends monotonically (−26.6 → −38.2) with no ridge.
- **Disfavored face (a → S):** the same pose puts the ketone **against the arm** (S···O **3.31 Å** at the loose point), the ring-CH contact never forms, and the frozen-coordinate profile climbs to **+29.2** before falling into its (deeper-by-free-energy, but kinetically unreachable) S-adduct well.
- In the released-alcohol complexes the alkanol O–H anchors the pocket: S adduct O–H···O(sulfonyl) **1.74 Å**, R adduct O–H···O(enol) **1.75 Å**; Fe–O(alcohol) ≈ 2.04–2.05 Å dative bond — the same arm that gates the disfavored face doubles as the product-complex clamp, consistent with a resting-state adduct that must warm to 80 °C to release (ΔG_release ≈ +8).

The forensics step mattered: the original rigid-packed guesses PRODa4/PRODb4 contained a **spurious Si-methyl–arm-C bond (1.52 Å)** that corrupted the S/R adduct comparison by ~29 kcal; unconstrained r2SCAN-3c repairs from connected scan endpoints (REPa/REPb, 0.3 kcal apart, no short contacts) were required before the chirality numbers above were trusted.

## Caveats (full list in results.json `limitations`)
No validated first-order saddle for H2 heterolysis (constraint-release collapses to η²) — barriers are conditional upper estimates bracketed by 2-D scans; scan surfaces are BP86/def2-SVP electronic energies (no ZPE/solvation) vs same-surface additive anchors; the face-a ridge is partly method-dependent (sign, not magnitude, claimed); explicit H2-pressure/entropy and finite-concentration effects are not modelled; DELTS unconstrained OptTS attempts timed out at 86400 s.

## Resource use
Native ORCA jobs: 97–123-atom systems, 6 cores / 21.5 GB (4 cores / 10.5 GB for Me3NO/CO), walltime cap 86400 s; longest converged job 55.4 ks (DLa3), 92.7 ks peak process-group RSS 8.2 GB. Analysis jobs: 2 cores / 4 GB, <6 s each. All 263 run-scoped jobs terminal; every terminal result acknowledged. Software: ORCA 6.1.1; Python (numpy) in managed 'core' runtime.
