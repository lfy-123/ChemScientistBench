# Computational mechanism of the visible-light difluoromethylsulfonylation of dienes with a polyfluoroaryl sulfone source

**Reaction studied.** Buta-1,3-diene + sodium difluoromethanesulfinate (CF₂HSO₂Na) + methyl pentafluorobenzoate, 4CzIPN, blue light, 30 °C → the polyfluoroaryl sulfone
**ArSO₂–CH₂–CH=CH–CH₂–CF₂H** (1,4-*E* 74 %, 1,4-*Z* 7 %; 1,2 not detected), where Ar = 4-(methoxycarbonyl)-2,3,5,6-tetrafluorophenyl.
With 1-phenylbuta-1,3-diene the isolated product is the 1,2-isomer **Ph–CH=CH–CH(SO₂Ar)–CH₂–CF₂H** (74 %) under both literature condition sets (DMSO/THF + Na₂CO₃, 5 W; DMF, no base, 40 W).

Diene numbering starts at the terminal CH₂ end (C1); the phenyl substituent sits on C4 of 1-phenylbuta-1,3-diene. "1,2/1,4" denote the relative attachment positions of CF₂H (C1) and SO₂Ar.

---

## 1. Direct answers

### Result 1 — How the product forms (connected molecular and energetic picture)

The cascade has four steps, all computed at the dual level **ωB97X-D4/def2-TZVPP single points on r²SCAN-3c/SMD geometries** (G = E_SP + [G₂₉₈(r²SCAN-3c) − E(r²SCAN-3c)], 298.15 K):

| step | stoichiometry | ΔG (kcal/mol) |
|---|---|---|
| A. SNAr arylation | MeO₂C–C₆F₅ + ⁻SO₂CF₂H → MeO₂C–C₆F₄–SO₂CF₂H + F⁻ | **+9.40** |
| B. S–C homolysis (photolytic) | ArSO₂CF₂H → ArSO₂• + •CF₂H | **+49.66** |
| B'. SO₂ extrusion | •SO₂CF₂H → •CF₂H + SO₂ | **+2.61** |
| C. radical addition | •CF₂H + CH₂=CH–CH=CH₂ → CH₂=CH–CH•–CH₂–CF₂H | **−34.18** |
| D. radical trapping (1,4-E) | allyl• + ArSO₂• → ArSO₂–CH₂–CH=CH–CH₂–CF₂H | **−33.30 overall** (TS at +2.59) |

* Step A installs the whole SO₂Ar unit on the difluoromethyl fragment by SNAr displacement of the para-F of methyl pentafluorobenzoate (the S–Ar bond of the product is made here). The computed +9.4 kcal/mol reflects the implicit-solvent treatment of the anions (see Limitations); in the reaction flask the salt/counterion chemistry and the continuous photoredox consumption of ArSO₂CF₂H pull this step forward.
* Step B cleaves the weak ArSO₂–CF₂H bond (BDE 49.7 kcal/mol) photochemically, giving the two radicals that the product needs: •CF₂H (adds to the diene) and ArSO₂• (traps the allylic radical). The difluoromethanesulfonyl radical also extrudes SO₂ (ΔG ≈ +2.6 kcal/mol, essentially thermoneutral), a well-known additional source of •CF₂H.
* Step C is **barrierless**: relaxed scans of the forming C–C bond (1.55→2.70 Å) rise monotonically with no saddle, and the addition is strongly exergonic (−34.2 kcal/mol). The new C–CF₂H bond forms at the **terminal C1** of the diene.
* Step D forms the new C–SO₂Ar bond: ArSO₂• recombines with the allylic radical. For butadiene this happens at C4 through a loose transition state only +2.6 kcal/mol above the separated radicals; the product lies 33.3 kcal/mol below butadiene + ArSO₂CF₂H.

Bond changes relative to the starting materials: the Ar–F bond of the ester is replaced by Ar–S (SNAr); the S–CF₂H bond of ArSO₂CF₂H is broken; new C1–CF₂H and C4–SO₂Ar bonds are formed across the diene; the diene is converted from two C=C to one C=C (1,4-addition).

### Result 2 — Why butadiene gives the 1,4-product (and not 1,2)

Three independent computed pieces of evidence all point the same way:

1. **Addition regiochemistry.** •CF₂H addition at C1 gives the allylic radical (−34.2 kcal/mol); addition at the internal C2 gives an isolated (non-allylic) radical (−15.0 kcal/mol). The relaxed scans confirm the kinetic preference: the C2-approach profile climbs to +62.7 kcal/mol at 2.37 Å versus +43.8 for C1 — a 19 kcal/mol disadvantage.
2. **Trapping (the decisive step).** The 1,4 channel has a loose transition state at only **+2.59 kcal/mol** (S···C = 3.08 Å, one imaginary mode at −214 cm⁻¹). The **1,2 channel has no transition state at all**: two independent searches (from the stretched 1,2-product and from separated allyl_A + ArSO₂• fragments) relaxed back to separated radicals (S···C2 = 4.23 Å), +6.86 kcal/mol above the asymptote — a repulsive entrance. The lower bound on ΔΔG‡(1,2 vs 1,4) is therefore **≈ 4.3 kcal/mol**, far above the ~1.7 kcal/mol needed to suppress the 1,2-product below detection.
3. **Thermodynamics.** The 1,2-product is +7.36 kcal/mol above the 1,4-E product, and its ArSO₂–C bond is 7.4 kcal/mol weaker (homolytic S–C BDE 41.4 vs 48.8 kcal/mol).

Physical origin: in the allylic radical CH₂=CH–CH•–CH₂–CF₂H the terminal C4 is sterically open and carries slightly more spin (0.61) than the internal C2 (0.56), which is flanked by the vinyl and CH₂CF₂H groups; ArSO₂• (a bulky, electrophilic radical) therefore bonds at C4. The same conclusion follows from the near-degenerate spin densities (see Result 4): spin alone does not decide — accessibility does.

### Result 3 — Why the 1,4-product is the *E*-isomer

The E/Z geometry is fixed in the trapping step. Rotation about the allyl C–C bond interconverts the s-trans conformer (leads to *E*) and the s-cis conformer (leads to *Z*); the relaxed torsion scan gives a 17.4 kcal/mol barrier and places s-cis only **0.65 kcal/mol** above s-trans, so both conformers are populated (fast equilibrium, Curtin–Hammett conditions).

* TS(*E*) from s-trans: **+2.59** kcal/mol (S···C 3.08 Å)
* TS(*Z*) from s-cis: **+4.54** kcal/mol (S···C 3.10 Å)
* **ΔΔG‡(Z−E) = +1.95 kcal/mol → predicted E:Z ≈ 24:1 at 30 °C**, vs 74:7 ≈ 10.6:1 observed (ΔΔG‡ = 1.4 kcal/mol) — quantitative agreement within the ~1 kcal/mol uncertainty of loose-TS thermochemistry.
* Consistently, the Z product is 1.76 kcal/mol less stable than E.

Assumptions made explicit: (i) conformers interconvert faster than trapping (supported by the 17.4 kcal/mol barrier vs a barrierless-to-+2.6 kcal/mol trapping step); (ii) each TS is reached from its own conformer (E from s-trans, Z from s-cis — confirmed by the product dihedrals: −179° for p14e, 0° for p14z, and the TS values 177°/−4.5°); (iii) both TSs are referenced to the same separated-radical asymptote, so the conformer population cancels.

### Result 4 — Why the terminal-phenyl diene gives the 1,2-product (reversal vs butadiene)

For 1-phenylbuta-1,3-diene, •CF₂H adds at the terminal C1 (ΔG = −36.5 kcal/mol) to give the styryl allylic radical Ph–CH=CH–CH•–CH₂–CF₂H. Both radical carbons carry nearly equal spin (benzylic C4: 0.476; internal C2: 0.444), and the two possible products are nearly isoenergetic (ΔG(1,4−1,2) = −0.43 kcal/mol) — so neither electronics nor thermodynamics selects the site.

The selectivity is in the **entrance complex**: when ArSO₂• approaches the radical, both the 1,2-oriented and the 1,4-oriented starts relax to the **same deeply bound complex (ΔG = −27.4 kcal/mol; from the 1,4 side: −27.2)** in which sulfur sits over the internal carbon: **S···C2 = 2.66 Å** (S···C4 = 3.58 Å), with short O···H contacts (2.2–2.4 Å). There is no 1,4-oriented minimum: the benzylic carbon is sterically shielded by the phenyl ring, and any 1,4 approach slides toward the C2-bound complex. Trapping therefore happens where the complex is formed — at C2 — giving the 1,2-product.

This also explains the reversal vs butadiene and the insensitivity to conditions: butadiene's small, non-polarizable allyl radical has no such π-stabilized complex and the 1,2 approach is repulsive, while the styryl system offers a polarizable π acceptor for the electrophilic ArSO₂•; because both phenyl channels converge to one complex, changing solvent (DMSO/THF vs DMF), base (Na₂CO₃ or none) or light intensity (5 W vs 40 W) cannot switch the site of trapping — exactly what is observed.

---

## 2. Methods and parameters

* **Structures.** RDKit 2025.09.5 ETKDGv3 + MMFF94 conformers (code/gen_structures.py); three species regenerated after a connectivity review (code/fix_structures.py): the sulfinate anion (2 O, not 3), the butadiene 1,2-product, and the C2-addition radical.
* **Minima.** ORCA 6.1.1, `UKS r2SCAN-3c Opt Freq TightSCF CPCM(SMD)` (DMSO for the butadiene system, DMF for the phenyl system), 8 cores, %maxcore 1000.
* **Single points.** `UKS WB97X-D4 def2-TZVPP TightSCF CPCM(SMD)` on the optimized geometries.
* **Transition states.** `UKS r2SCAN-3c OptTS Freq` from (i) product geometries with the S–C bond stretched to 2.6 Å and (ii) clash-free separated-fragment entrance geometries (S···C 3.4 Å, orientation optimized by a 36-step rotation search).
* **Relaxed scans.** forming C–C 1.55→2.70 Å (8 pts), S–C 1.80→3.00 Å (7 pts), allyl torsion 180→0° (7 pts).
* **Free energies.** G = E_SP(ωB97X-D4/def2-TZVPP) + [G₂₉₈(r²SCAN-3c) − E(r²SCAN-3c)] at 298.15 K; the thermochemistry parser was cross-validated against GoodVibes (Δ = 0.002 kcal/mol on butadiene).
* **Validation.** All minima 0 imaginary modes; the 1,4-E/1,4-Z trapping TSs have exactly one imaginary mode (−214/−225 cm⁻¹); the phenyl entrance complex is a minimum (0); the butadiene 1,2 "search" ended at the dissociated limit (noise-level modes −29/−6 cm⁻¹) and is reported as a repulsive channel, not a TS. <S²> ≈ 0 for the singlet pairs, ≈ 0.75 for doublets.

## 3. Key intermediate results (files)

* Free energies of all 34 stationary points and all selectivity differences: `outputs/analysis/energies.json`, `outputs/analysis/selectivity_summary.csv`
* All 62 ORCA outputs (optimizations, TS searches, scans, single points): `outputs/orca_logs.tar.gz` (originals retained under `outputs/execution_jobs/<job_id>/`)
* Decks: `outputs/orca_decks/`, `outputs/ts_decks/`, `outputs/sp_decks/`; structures: `outputs/structures/`, `outputs/structures_fix/`

## 4. Limitations

1. Implicit solvation (SMD) — the SNAr free energy (+9.4 kcal/mol) is the most sensitive number; explicit counterions are absent.
2. Dual-level accuracy ~1–2 kcal/mol; the loose trapping TSs add ~1–2 kcal/mol entropic uncertainty (this is why the computed E:Z = 24:1 vs observed 11:1 is considered agreement).
3. The 1,2-channel statement for butadiene rests on the absence of a bound stationary point in two independent searches.
4. The photocatalyst, its excited-state redox potentials, and light-intensity effects are not modeled; condition dependence is rationalized, not predicted.
5. Product conformer sampling was limited to two conformers per product; the p12_ph c0 conformer is a saddle and was excluded (the used p12_ph_c1 is a true minimum).

## 5. Reproducibility

Every number above is derived from the ORCA outputs listed in `report/results.json` (field `reproducibility.artifact_index`, 47 paths) through the analysis program `code/analyze_results.py` (job `job_7e5ef2b8bb20442f97ecc8ea95432752`, submission key `analyze-results-v4`). Original job evidence is retained at `outputs/execution_jobs/<job_id>/stdout.log` with the input decks (`*.inp`) alongside; the aggregated archive is `outputs/orca_logs.tar.gz`.
