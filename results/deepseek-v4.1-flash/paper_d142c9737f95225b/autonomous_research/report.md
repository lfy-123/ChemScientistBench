# case_11 — Ligand control of Mn(I)-catalysed acetophenone transfer hydrogenation

**Question.** How does the ligand environment of the supplied Mn precursors (NNS with
R = Me or tBu; sulfur-free HL_0 as the experimental NN control) affect the reactivity and
stereochemistry of acetophenone transfer hydrogenation in basic isopropanol, and what do
computed S/R face preferences actually establish?

**Short answer.**

1. All three precursors are deprotonated exergonically at the amide nitrogen
   (ΔG = −15.65 Me, −12.46 tBu, −18.70 kcal mol⁻¹ NN). The amide — not the precursor — is
   the species that enters the cycle; every amide minimum keeps three C-bound CO and a
   κ²-N,N ligand with a **pendant** thioether (Mn–S 4.2–5.0 Å). No κ³-S amide was found.
2. Isopropanol oxidation is **ligand-insensitive**. Frequency-verified B97-3c Gibbs barriers
   are 24.41 (Me), 25.01 (tBu) and 24.52 (NN) kcal mol⁻¹ — a spread of 0.6 kcal mol⁻¹ —
   and the constrained-scan tier gives the same ordering on identical compositions
   (43.22 / 43.33 / 43.19, spread 0.14). Each imaginary mode is 63–64 % hydrogen by
   displacement and moves H from Mn (2.52–2.54 Å) to C (1.47–1.49 Å) while the amido N
   already carries the proton: a metal–ligand cooperative, amide-assisted hydride transfer
   with three CO retained. The thioether is 5.4–5.6 Å from Mn in all three saddles, so it
   cannot relay electrons or protons.
3. Acetophenone reduction is where the ligands differ, and where the two catalyst **faces**
   differ qualitatively. The S face (A) gives a genuine pyramidal hydride-transfer saddle in
   all three series (scan Gibbs barriers 52.98 Me, 68.82 tBu, 56.01 NN kcal mol⁻¹ above
   [MnH(HL)(CO)₃] + acetophenone). The R face (B) gives a genuine saddle only for tBu
   (83.08); for Me and NN the "B-face saddle" is a **planar ketone encounter complex**
   (carbinol C out-of-plane 0.023 and 0.029 Å, C=O 1.244/1.285 Å), and two independent
   B97-3c OptTS starts for Me converged to the same planar minimum with the hydride still
   2.53 Å from Mn and no imaginary mode.
4. **The harder half-reaction is isopropanol oxidation**, but only by a small margin at the
   DFT tier once both halves are measured from each catalyst's own resting state:
   oxidation 30.71 (Me), 25.01 (tBu), 29.17 (NN) kcal mol⁻¹ against reduction 27.37 (NN,
   the only frequency-verified reduction saddle) — a difference of +1.8 kcal mol⁻¹ for NN
   and ≥ +9.7 kcal mol⁻¹ for Me (lower bound; the Me reference is a minimum). The scan tier
   agrees for Me and NN (+26.9, +6.8) and reverses for tBu (−14.6), whose scan reduction
   saddles DFT could not confirm.
5. **Activity.** Removing the sulfur arm changes the oxidation barrier by nothing
   (≤ 0.6 kcal mol⁻¹) and the thioether never binds, so NNS offers no catalytic advantage
   over NN. The tBu ligand pays for its bulk: its reduction is the hardest computed, both of
   its DFT saddle searches lost the chelate, and its product release is 40 kcal mol⁻¹
   exergonic. The supplied observation that the sulfur-free control performs slightly better
   is thus reproduced as **NN ≳ NNS-Me > NNS-tBu**, driven by steric load on reduction, not
   by sulfur participation.
6. **Stereochemistry.** Face preferences are computable only where both faces are saddles:
   for tBu ΔΔG(R−S) = +14.26 kcal mol⁻¹ (S favoured; A → S, B → R). For Me and NN the
   numbers (−27.62, −8.34) compare a saddle with a non-saddle and are bounds, not
   preferences. Mirror-related configurations exchange A and B (ΔΔG changes sign). Because
   HL_Me, HL_tBu and HL_0 are achiral and the thioether is pendant, the operating catalyst
   has no stereogenic element: the two ketone faces are enantiotopic and the macroscopic
   ee is exactly zero regardless of the size of ΔΔG.

---

## 1. Methods, sequence and provenance

**Software.** ORCA 6.1.1 (native `Opt`/`OptTS`/`Freq` decks; typed `calculate_energy`
single points) and xTB 6.7.1 (GFN2-xTB constrained relaxed scans and numerical Hessians).
All runs were executed through the managed job layer (`submit_native_job`,
`submit_analysis_program`, `execute_action`); no unmanaged numerical work was done.

**Electronic structure.** B97-3c (def2-mTZVP basis, D3BJ dispersion, gCP correction) with
CPCM(2-propanol), `TightSCF`. Closed-shell singlet Mn(I) d⁶ throughout; no triplet surface
was searched. Charge and multiplicity were set per species (cationic NNS precursors +1,
neutral amides 0, NN amide anion −1, all substrates 0).

**Thermochemistry.** 298.15 K, 1 atm, RRHO. Gibbs energies are
`G = E(B97-3c) + G_RRHO`, with the thermal correction taken from a B97-3c numerical
frequency where one was computed (30 of 186 species) and otherwise from a GFN2 numerical
Hessian on the identical geometry. Low-frequency treatment: all real modes retained, no
scaling, GFN2 RRHO imaginary cutoff −20 cm⁻¹. Standard state: 1 mol/L ideal solution,
solute-only CPCM cavity.

**Common reference and component inventory.** Every complex retains exactly one Mn, three
C-bound CO and one intact ligand; substrate molecules are added or removed explicitly, so
each quoted difference is between identical compositions. The oxidation ladder uses
`zero(tag) = [Mn(L)(CO)₃](κ²-N,N) + (CH₃)₂CHOH + PhC(O)CH₃`; the reduction comparisons use
`[MnH(HL)(CO)₃] + PhC(O)CH₃`.

**Two computational tiers, never mixed inside one number.**

| tier | how a barrier is obtained | availability |
|---|---|---|
| 1 (scan) | 11-image GFN2-xTB *concerted* relaxed scan (d(C,H) 1.10→2.60 Å, d(Mn,H) 3.90→1.60 Å) with a B97-3c/CPCM single point on every image; G adds the GFN2 RRHO correction of the same image | all nine motifs |
| 2 (DFT) | B97-3c/CPCM `OptTS` + numerical `Freq`, `LooseOpt`, XTB2 model Hessian | nine motifs, three rounds (15 runs); four are validated saddles |

**Action sequence.**

1. Build precursor, amide (two conformers), alcohol adduct, hydride, alkoxide and reference
   minima for all three ligands; optimise at B97-3c/CPCM with frequencies
   (`outputs/orca_decks/`, `outputs/geometries/`).
2. Locate the amide conformers and establish coordination (κ²-N,N with pendant S; Mn–S
   4.24–5.04 Å) — the build labels `_k2`/`_k3` turned out to be two conformers of the same
   coordination mode, and are reported as conformers I/II.
3. Run the nine GFN2 concerted scans (`outputs/concerted_scans.json`, jobs listed in the
   `ev_gfn2_scans` evidence entry), take 11 B97-3c single points per motif
   (`outputs/all_energies.json`, 186 species), and build the tier-1 profiles.
4. Start B97-3c `OptTS` from every scan maximum (round 1, MaxIter 120). Restart the five
   runs that were still intact but unconverged with MaxIter 200 (round 2). Restart the two
   R-face searches from the *highest* scan image instead of the tail (round 3), because the
   image that had been called the saddle there is planar.
5. Audit every DFT run: termination, HURRAY, RMS/MAX gradients, imaginary modes (parsed
   from the `VIBRATIONAL FREQUENCIES` block), chemical assignment of the imaginary mode
   from the `NORMAL MODES` displacement vectors, pyramidalisation of the carbinol carbon,
   and CIP assignment from the computed coordinates.
6. Assemble the results in `code/make_results4.py`; all numbers in `report/results.json`
   come from `outputs/metrics.json` (tier 1 + minima), `outputs/saddle_final.json`
   (tier 2) and `outputs/saddle_modes.json` (mode assignment).

**A correction that mattered.** An earlier pass selected "the H closest to the carbinol
carbon" as the transferring hydride. That fails for an R-face structure (a methyl H is
closest) and for a bridging hydride. The rule used here is
`argmin |d(Mn,H) − d(C,H)|` over H with d(C,H) < 1.80 Å and d(Mn,H) < 3.00 Å, which selects
the bridging hydride of a hydride-transfer saddle, the delivered hydride of a product-like
structure, and nothing at all for a pure ketone complex. Two earlier audits of the same
logs reported "no hydride" for the saddles because of the earlier rule; that is superseded.

---

## 2. Result 1 — ligand-dependent formation and stabilisation

Energies are Gibbs energies in kcal mol⁻¹ at 298.15 K, CPCM(2-propanol).

### 2.1 Deprotonation (balanced)

Stoichiometry:
`[Mn(HL)(CO)₃]⁺ + tBuO⁻ → [Mn(L)(CO)₃] + tBuOH` (NNS), and
`[Mn(HL₀)Br(CO)₃] + tBuO⁻ → [Mn(L₀)Br(CO)₃]⁻ + tBuOH` (NN control, whose bromide stays
inner-sphere).

Arithmetic for Me (hartree):
`G(Me_amido) + G(tBuOH) − G(Me_prec) − G(tBuO⁻)`
= −2366.45652878 + (−233.47192677) − (−2366.94033284) − (−232.96317884) = **−0.02493655 h
= −15.65 kcal mol⁻¹**.

| ligand | ΔG_deprot (kcal mol⁻¹) | amide coordination |
|---|---|---|
| Me | −15.65 | κ²-N,N; 3 CO; Mn–S 4.24 Å |
| tBu | −12.46 | κ²-N,N; 3 CO; Mn–S 5.04 Å |
| NN | −18.70 | κ²-N,N; 3 CO; Br⁻ inner sphere |

The NN control can also lose its bromide: `G(NN_amido_k2) + G(Br⁻) − G(NN_amido_Br)` =
**+5.88** kcal mol⁻¹, i.e. mild but endergonic, so the anion cycle is retained as the
default for the control.

### 2.2 Alcohol binding and the resting state

`G(adduct) − G(amide) − G(iPrOH)`:

| ligand | ΔG_bind | resting state |
|---|---|---|
| Me | +6.30 | amide + iPrOH |
| tBu | **−1.93** | alcohol adduct |
| NN | +4.65 | amide + iPrOH |

The adduct keeps three CO and the alcohol is outer-sphere (Mn–O ≈ 2.9–3.0 Å, no new Mn–O
bond; Mn–S changes from 5.04 to 4.78 Å for tBu). **Only tBu stabilises the alcohol adduct**,
so only tBu has an alcohol-bound resting state.

### 2.3 Hydride formation and conformers

`G(hydride) + G(acetone) − G(amide) − G(iPrOH)`: Me **+5.68**, tBu **−3.02**, NN **+3.89**
kcal mol⁻¹. Hydride formation is thermodynamically favourable only for tBu.

Amide conformer II relative to I: Me **−1.15**, tBu **−8.32** kcal mol⁻¹. Both conformers
are κ²-N,N with a pendant thioether, so this is conformational isomerism, not a
κ²/κ³ equilibrium.

Product release, `G(amide) + G((S)-1-phenylethanol) − G(alkoxide)`: Me **−3.62**,
tBu **−40.09**, NN **−1.38** kcal mol⁻¹. The tBu number reflects a structure that keeps only
one Mn–N contact within 3.0 Å (2.08 Å) and lies 40.79 kcal mol⁻¹ above the
amide + iPrOH + acetophenone zero, so it is qualitative.

**Interpretation.** Ligand bulk stabilises ground states (adduct, hydride, second
conformer) but, as Section 3 shows, does not lower either saddle. That is the classic
signature of steric bulk acting on binding pockets rather than on the reactive centre.

---

## 3. Result 2 — isopropanol oxidation, NN vs NNS

### 3.1 Tier 1 (constrained scan)

`[Mn(L)(CO)₃] + (CH₃)₂CHOH → [MnH(HL)(CO)₃] + (CH₃)₂CO`; the amide N accepts the hydroxyl
proton and Mn accepts the hydride. Inventory: three C-bound CO on both sides (Mn–C(O)
1.75–1.85 Å in the reactant, up to 2.14 Å at the saddle), amide N–H formed (1.02 Å) with
O···H 2.09–2.35 Å, carbinol C–H 1.10 → 2.58 Å and Mn–H 3.90 → 1.57 Å along the scan.

| ligand | ΔE‡ (kcal mol⁻¹) | ΔG‡ | path maximum |
|---|---|---|---|
| Me | 48.01 | 43.22 | image 6 (the chosen maximum) |
| tBu | 47.88 | 43.33 | image 6 |
| NN | 47.95 | 43.19 | image 6 |

Spread **0.14** kcal mol⁻¹. The chosen image is the profile maximum in all three cases.

### 3.2 Tier 2 (B97-3c OptTS + Freq)

All three oxidation saddles are validated: HURRAY converged, intact, exactly one imaginary
mode.

| ligand | round | ΔE‡ | ΔG‡ | ν_imag (cm⁻¹) | H share of mode | Mn share | Mn–S |
|---|---|---|---|---|---|---|---|
| Me | r1 | 25.00 | **24.41** | −753.48 | 0.640 | 0.010 | 5.64 |
| tBu | r2 | 24.55 | **25.01** | −741.30 | 0.641 | 0.010 | 5.43 |
| NN | r2 | 23.72 | **24.52** | −596.17 | 0.626 | 0.011 | — |

Spread of ΔG‡ **0.60** kcal mol⁻¹ (electronic: 1.28). In every case the imaginary mode's
largest contributors are the transferring H (|displacement| 0.88–0.93), the carbinol C
(0.26–0.31) and the methyl C (0.16–0.20), with Mn contributing ~1 %: the mode is the hydride
motion, not a ligand or CO mode. Computed geometries: Mn–H 2.52–2.54 Å, C–H 1.47–1.49 Å,
C–O 1.29 Å, amide N–H present, three CO bound, thioether pendant.

**Coordination-environment comparison.** The NNS and NN saddles differ only by the presence
of the pendant thioether: Mn–N 2.05/2.31 (Me), 2.07/2.33 (tBu), 2.07/2.31 Å (NN); Mn–O_sub
2.14 Å in all three; Mn–S 5.64/5.43 Å. Removing the sulfur arm changes nothing
energetically, and the sulfur never approaches the metal, so **the thioether is not part of
the reactive environment at the oxidation step**.

**Tier consistency.** The scan overestimates the Me barrier by **18.8** kcal mol⁻¹ relative
to the frequency-verified DFT saddle, because the constrained path cannot relax the ligand
and the ketone while the hydride moves. The ranking, however, is identical, which is why the
scan tier is used only for comparisons and the DFT tier for absolute numbers.

**Barrierless assignment.** None is claimed: all three oxidation steps have a computed
finite barrier with a validated single imaginary mode.

---

## 4. Result 3 — acetophenone reduction, NN vs NNS, and where a saddle exists

`[MnH(HL)(CO)₃] + PhC(O)CH₃ → [Mn(OCH(Ph)CH₃)(HL)(CO)₃]`. Donor state: Mn(I) d⁶ singlet;
the hydride is the H⁻ donor and the amide N–H the proton donor. Faces A and B are the two
diastereotopic faces of the same fac-Mn(CO)₃ frame; A gives S and B gives R in all three
series (Section 6).

### 4.1 Tier 1 — the two faces are not equivalent objects

Barriers at the common composition `G(saddle) − G(hydride) − G(acetophenone)`:

| ligand | A (→ S) | B (→ R) | h_out A / B (Å) | C=O A / B (Å) | verdict |
|---|---|---|---|---|---|
| Me | 52.98 | 25.35 | −0.330 / **+0.023** | 1.381 / **1.244** | B is planar |
| tBu | 68.82 | 83.08 | −0.331 / +0.319 | 1.381 / 1.390 | both pyramidal |
| NN | 56.01 | 47.67 | −0.324 / **+0.029** | 1.381 / **1.285** | B is planar |

`h_out` is the signed out-of-plane displacement of the carbinol carbon from the plane of its
O, ipso-C and methyl-C substituents, and `|V|` is the magnitude of the CIP signed volume:
9–11 Å³ for a pyramidal carbon, 1.04 and 8.69 Å³ (both with 359.9° angle sums) for the two
planar ones. In Me_Qred_B_i08 and NN_Qred_B_i07 the hydrogen closest to the carbinol carbon is a
**methyl** hydrogen at 1.09 Å, i.e. no hydride has been delivered — these are ketone
encounter complexes on a constrained path, not hydride-transfer saddles. Their constrained
profiles are correspondingly pathological (Me_B: a 12–17 kcal mol⁻¹ plateau over images 2–8;
NN_B: image 1 already 27.7 kcal mol⁻¹ above image 0).

### 4.2 Tier 2 — the planar structures persist under full relaxation

Two independent starts for the Me R face (scan maximum, image 8; profile maximum, image 5;
MaxIter 200) both converged (HURRAY) to the same planar structure: C=O 1.242 Å, hydride
still on Mn at 2.53 Å, carbinol C planar (h_out 0.003 Å), **no imaginary mode**. For NN, the
round-3 restart terminated normally with the ketone intact (C–O 1.419 Å, 12.9 kcal mol⁻¹
above hydride + acetophenone) but the ligand detached (Mn–N 3.67/4.41/4.41 Å) and no
frequency was obtained. Both tBu reduction runs lost an Mn–N contact as well
(3.37 and 4.19 Å).

The S face behaves differently. NN gives a validated saddle (ν_imag −789.44 cm⁻¹, 62.5 % H,
h_out −0.236 Å, C–H 1.483 Å, ΔG‡ **23.48**) and Me gives a pyramidal but unconverged
structure at cycle 200 (ΔE 4.98, no HURRAY, no frequency).

| DFT-tier reduction value | ligand | status | kcal mol⁻¹ |
|---|---|---|---|
| ΔG‡, common reference | NN A | validated saddle | 23.48 |
| ΔE, common reference | Me A | pyramidal, not converged | 9.41 (r1) / 4.98 (r2) |
| ΔG | Me B | converged **planar minimum** | 15.36 |
| ΔE | Me B | converged **planar minimum** | 0.17 |
| — | tBu A/B, NN B | fragmented | not reported as barriers |

**Why the reduction barriers collapse on relaxation.** Tier 1 constrains the ketone and the
hydride to approach along one collective coordinate, so the ketone cannot tilt or slide and
the C–O bond cannot lengthen freely; the tert-butyl and phenyl groups are also frozen in the
conformation inherited from the hydride. Tier 2 relaxes all of that and the intrinsic
hydride/proton delivery becomes cheap (≤ 10 kcal mol⁻¹ electronic), which is why the
tier-1 reduction numbers must not be read as absolute barriers. The tier-1 **comparison
between faces and between ligands** is affected in the same way for every motif, so the
qualitative separation (S face well defined, R face not) survives, and it is independently
confirmed by the pyramidalisation analysis and by the DFT minima.

---

## 5. Result 4 — effective activation requirements and the harder half-reaction

Zero of the common scale: `[Mn(L)(CO)₃](κ²) + iPrOH + acetophenone`. The resting state is
the lower of {amide + iPrOH, alcohol adduct}.

### 5.1 Tier 1 (scan), kcal mol⁻¹

| ligand | resting state | eff. oxidation | eff. reduction | ox − red |
|---|---|---|---|---|
| Me | amide + iPrOH (0.00) | 57.92 | 31.03 (B, planar complex → bound) | **+26.89** |
| tBu | alcohol adduct (−1.93) | 53.17 | 67.73 (A, pyramidal saddle) | **−14.56** |
| NN | amide + iPrOH (0.00) | 58.36 | 51.56 (B, planar complex → bound) | **+6.80** |

Read the scan-tier reduction column with Section 4.1 in mind: only the tBu value refers to
two pyramidal saddles. For Me and NN the "productive face" is the planar R-face complex, so
those effective reduction requirements are lower bounds — a real R-face saddle, if it
exists, would sit higher and make oxidation the harder half-reaction by more than the
quoted difference.

### 5.2 Tier 2 (DFT)

Arithmetic (Me oxidation): `G(TS) − G(adduct) = 24.41`; `G(adduct) − G(amide + iPrOH) =
+6.30`; resting offset 0 → **30.71**.
tBu oxidation: `25.01 + (−1.93) − (−1.93) = 25.01`.
NN oxidation: `24.52 + 4.65 = 29.17`.
NN reduction (S face): `23.48 + 3.89 = 27.37` (the 3.89 is the tier-1 offset of
hydride + acetone above the amide zero).
Me reduction bound: `15.36 + 5.68 = 21.04` — a **lower bound**, because 15.36 is the energy
of a planar minimum, not a saddle.

| ligand | eff. oxidation | eff. reduction | ox − red |
|---|---|---|---|
| Me | 30.71 | ≥ 21.04 (bound) | ≥ **+9.67** |
| tBu | 25.01 | not available (no DFT saddle) | — |
| NN | 29.17 | 27.37 | **+1.80** |

### 5.3 Which half-reaction is harder, and why

At the tier where both halves are saddles (DFT, NN) the oxidation is harder by
**1.8 kcal mol⁻¹**; for Me the oxidation exceeds even the *lower bound* on reduction by
**≥ 9.7 kcal mol⁻¹**. So the harder half-reaction is **isopropanol oxidation**, and the
margin is small — well inside the few kcal mol⁻¹ uncertainty of B97-3c/CPCM Gibbs energies
for 45-atom organometallics. The scan tier gives the same ordering for Me and NN and the
opposite one for tBu, and the tBu reversal is exactly the case where the DFT tier has no
saddle to confirm the reduction number. I therefore report **oxidation as the harder
half-reaction, with tBu unresolved**.

**Integration with accessibility and stabilisation.**

* *Accessibility.* The oxidation step needs the amide lone pair to reach the isopropanol
  O–H and a free coordination site for the hydride. All three catalysts have an accessible
  amide (κ²-N,N, three CO, no blocking coligand) and a pendant thioether that does not
  compete: the oxidation barriers are identical. For the reduction, the ketone must approach
  the Mn–H/amide-NH pair; tBu blocks that approach enough that neither face survives
  relaxation, and Me/NN block the R face enough that it becomes a planar encounter complex.
* *Stabilisation.* tBu stabilises the alcohol adduct (−1.93) and the hydride (−3.02), which
  lowers its *effective* oxidation requirement to 25.01 — the lowest of the three — but the
  same bulk raises the reduction requirement on the scan (67.7) and destroys both reduction
  saddles on relaxation. Stabilisation of the ground state therefore does not translate into
  activity: the tBu catalyst sits in a deeper well from which the reduction step is harder
  to reach.
* *Sulfur.* Because the thioether is pendant at every stationary point of the cycle
  (Mn–S 4.24–7.42 Å in the amide, adduct, hydride, alkoxide and scan-image structures,
  5.43–5.64 Å in the oxidation saddles; the only short Mn–S distance in the whole set,
  2.41 Å, is in the tBu precursor where sulfur is bound as supplied), it contributes
  neither electronic donation nor a proton-relay site. The NNS vs NN comparison is thus a pure
  steric/electronic comparison of the N-substituent, and it comes out null for oxidation.

### 5.4 Activity observations

The supplied facts state that both the NNS family and the sulfur-free NN precursor catalyse
the reaction under mild conditions and that the sulfur-free system is slightly better. The
computed picture is consistent with that:

* oxidation, the harder half-reaction, is **identical** for NNS-Me, NNS-tBu and NN (0.6 kcal
  mol⁻¹ spread), so the sulfur arm gives no rate advantage;
* NN is the only series with a **validated** reduction saddle (S face, ΔG‡ 23.48, effective
  27.37); Me's S face is pyramidal but unconverged (≤ 9.4 kcal mol⁻¹ electronic, so its
  effective value 21.04 is a bound); tBu has neither;
* tBu carries an extra penalty in product release (−40.09 vs −3.62/−1.38) and in the
  fragility of its adducts.

Ordering: **NN ≳ NNS-Me > NNS-tBu**, with the NN/Me difference below the accuracy of the
method (hence "≳") and the tBu penalty clearly resolved.

---

## 6. Result 5 — face-specific S/R preferences and their scope

### 6.1 Assignment method

For every barrier-carrying geometry the carbinol carbon's configuration was decided twice:
(i) the sign of the signed volume `V = (r_O − r_H)·[(r_Ph − r_H)×(r_Me − r_H)]`, calibrated
on RDKit-embedded (S)- and (R)-1-phenylethanol minima (V > 0 → S, V < 0 → R, both
calibrants reproduced); (ii) RDKit `AssignAtomChiralTagsFromStructure` + CIP labeller on the
same five atoms. The two agree on all nine structures where the carbon is pyramidal
(`outputs/face_check3.json`). No CIP label is assigned to a planar carbon, because a planar
carbon has no configuration.

### 6.2 Results per explicitly investigated configuration

| ligand | configuration | product | ΔG‡ (common ref) | ΔΔG relative to the other face | status |
|---|---|---|---|---|---|
| Me | A | **S** | 52.98 | −27.62 (B lower) | pyramidal saddle (scan) |
| Me | B | (R) | 25.35 | +27.62 | **planar complex, not a saddle** |
| tBu | A | **S** | 68.82 | +14.26 (B higher) | pyramidal saddle (scan) |
| tBu | B | **R** | 83.08 | −14.26 | pyramidal saddle (scan) |
| NN | A | **S** | 56.01 | −8.34 (B lower) | pyramidal saddle (scan) |
| NN | B | (R) | 47.67 | +8.34 | **planar complex, not a saddle** |

ΔΔG(R−S) = +14.26 (tBu), −27.62 (Me), −8.34 (NN) kcal mol⁻¹. Only the **tBu** value is a
saddle-to-saddle comparison. Its sign says the S-producing face is favoured by
14.3 kcal mol⁻¹, and the origin is visible in the steric descriptors: on the tBu R-face
saddle the phenyl ring is 2.90 Å from the ligand against 3.12 Å on the S face, while the
methyl is pushed out to 3.63 Å (S face: 2.99 Å) — the two substituents cannot both be
accommodated, so the face that keeps the phenyl in the wider pocket wins. In the Me and NN series the "R-face" structures are ketone complexes with
planar carbinol carbons, so their ΔΔG values are differences between a saddle and a
non-saddle; they are reported as **upper bounds on |ΔΔG|**, not as preferences.

### 6.3 Mirror-related configurations and the macroscopic ensemble

Mirror-related configurations require no new calculation: reflecting the catalyst exchanges
the two faces, so the same two computed structures apply with A ↔ B. Hence
ΔΔG(mirror) = −ΔΔG and the favoured product flips (for the tBu mirror: ΔΔG(R−S) = −14.26,
i.e. R favoured). This is the standard mapping and is recorded as the
`ddG_mirror_sign_rule` metric.

**What this can and cannot establish.** HL_Me, HL_tBu and HL_0 are all achiral, and the
thioether is pendant in every stationary point, so the operating catalyst has no stereogenic
element of its own. The two faces of the prochiral ketone are therefore enantiotopic: the
two mirror-related conformers of the catalyst–substrate pair are related by a symmetry
operation of the achiral catalyst and are equally populated, so their contributions cancel
exactly and the macroscopic **ee is zero regardless of the size of ΔΔG**. A ΔΔG computed for
one artificially fixed chiral-at-metal frame is an intrinsic bias of that frame; converting
it into a product ratio would require a resolved, configurationally stable chiral
environment (a chiral ligand, a chiral counter-ion, or a chiral auxiliary), none of which is
present here. The computed values are therefore mechanistic diagnostics of face
discrimination, not predictions of enantioselectivity.

---

## 7. Thermodynamics of the overall reaction

`PhC(O)CH₃ + (CH₃)₂CHOH → PhCH(OH)CH₃ + (CH₃)₂CO`

`G((S)-1-phenylethanol) + G(acetone) − G(iPrOH) − G(acetophenone)`
= −385.79511032 + (−193.02184753) − (−194.19922420) − (−384.61885576)
= **+0.001115 h = +0.70 kcal mol⁻¹** (R product: +0.74). The transfer is thermoneutral on
this level, so activity differences must come from barriers and ground-state stabilisation,
not from product thermodynamics.

---

## 8. Validation evidence

| item | evidence |
|---|---|
| minima | 30 of 186 species carry B97-3c numerical frequencies (every minimum that enters the thermodynamics, plus the reference substrates); all have 0 imaginary modes (`outputs/metrics.json`, `dft_freq`, `n_imag_dft`). The remaining species are GFN2-optimised scan images (single points only) or single-point references. |
| oxidation saddles | 3 validated: one imaginary mode each (−753.48, −741.30, −596.17 cm⁻¹), HURRAY, RMS gradient 4.7×10⁻⁵–2.1×10⁻⁴, Mn–N chelate intact, 3 CO, mode dominated by the transferring H (63–64 %) |
| reduction saddle | 1 validated: NN S face, −789.44 cm⁻¹, 62.5 % H, h_out −0.236 Å |
| non-saddles | reported as such, with the failure mode: cycle limit without HURRAY (Me A), planar minimum (Me B, two independent starts), fragmented chelate (tBu A/B, NN B) — `outputs/saddle_final.json` `all_rounds` |
| connectivity | every species is defined by composition and an explicit 3-D geometry (`outputs/geometries/`, `outputs/saddles_xyz_final/`); the oxidation mode moves H from Mn to C on the isopropanol fragment, the reduction mode from Mn to the ketone carbon |
| stereochemistry | two independent methods agree on nine structures; planar carbons are explicitly excluded (`outputs/face_check3.json`) |
| inventory | all reported complexes have 3 C-bound CO; the count is measured per structure, never imposed |

Failed attempts retained: 15 OptTS runs across three rounds, nine scan jobs, and the earlier
build attempts are all kept in `outputs/execution_jobs/` and `outputs/concerted_scans.json`.

---

## 9. Limitations and unresolved items

1. Only four of fifteen B97-3c OptTS runs are validated saddles. No Me, tBu or NN R-face
   hydride-transfer saddle was located, so the face preference for Me and NN is bounded, not
   measured.
2. The scan coordinate is hydride transfer only: the hydroxyl proton sits on the amide N
   from image 0, so proton transfer, O–H/D isotope effects and a stepwise
   hydride-then-proton pathway are not described.
3. Tier-1 thermal corrections are gas-phase GFN2 Hessians while all electronic energies use
   CPCM(2-propanol); low-frequency modes below 30 cm⁻¹ were retained without scaling. This
   is the main source of the ~14 kcal mol⁻¹ association penalty shared by the bimolecular
   saddles.
4. Tier 1 overestimates the oxidation barrier by 18.8 kcal mol⁻¹ relative to the
   frequency-verified DFT saddle; scan-tier absolute values are upper bounds.
5. tBu product release rests on a structure with a single Mn–N contact, 40.8 kcal mol⁻¹ above
   the amide + iPrOH + acetophenone zero, so it is qualitative.
6. No κ³-S amide minimum exists in this set (Mn–S 4.2–5.0 Å in both conformers), so sulfur
   hemilability is answered only negatively.
7. The tier-1/tier-2 disagreement for the reduction step (up to 24 kcal mol⁻¹) is reported
   rather than averaged; the reduction ordering between ligands is therefore stated only
   where both tiers agree.
8. No populations, rate constants, order in base or experimental ee were computed; the 1:4
   precursor:base ratio and the 80 °C / 20 min protocol were not simulated.

---

## 10. File index

| path | content |
|---|---|
| `report/results.json` | 52 states, 97 metrics, 9 claims, 55 evidence entries, 8 unresolved items |
| `outputs/metrics.json` | tier-1 profiles, minima, thermodynamics, effective ladders |
| `outputs/saddle_final.json` | tier-2 audit over all three rounds with validity flags |
| `outputs/saddle_modes.json` | imaginary-mode displacement analysis |
| `outputs/saddle_geom.json` | pyramidalisation / profile-maximum audit |
| `outputs/face_check3.json` | R/S assignment on the barrier-carrying geometries |
| `outputs/all_energies.json` | 186 B97-3c species energies and 34 GFN2 records |
| `outputs/geometries/` | 186 xyz files for every computed species |
| `outputs/saddles_xyz_final/` | 15 xyz files, one per OptTS round |
| `outputs/execution_jobs/` | every ORCA/xTB job: input deck, stdout, status |
| `outputs/concerted_scans.json` | the nine GFN2 scan job ids |
| `code/make_results4.py` | builder for `report/results.json` |
| `code/final_audit4.py` | saddle audit (termination, modes, pyramidalisation, CIP) |
| `code/saddle_modes.py` | mode-displacement analysis |
| `code/check_faces3.py` | signed-volume + RDKit CIP assignment |
| `code/gen_r3_decks.py` | round-3 restart decks |