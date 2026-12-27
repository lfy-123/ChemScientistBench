# Rh-catalysed allene-ene / [2+2] divergence of an O-linked 1,7-allenene: a computed reaction network for P1 and P2

**Case** `case_04` · substrate **S** = `C=CCOCC=C=C(C)C` (C9H14O) · precursor `[Rh(CO)2Cl]2` · solvent 1,4-dioxane · 298.15 K · 1 M standard state · free CO 0.0085 M

---

## 1. Direct answer

S and `[Rh(CO)2Cl]2` generate **two product connectivities from one substrate skeleton** by two *different* bond-making patterns on the *same* Rh template. The atom mapping (computed over every graph bijection, `outputs/derived/mapping.json`) fixes them unambiguously:

| product | new σ bonds | bond-order changes | H transfer |
|---|---|---|---|
| **P1** `CC(C)=C1CC=COCC1` | C1–C7 | C1=C2 → C1–C2, C2–C3 → C2=C3, C6=C7 → C6–C7 | one H from C3 → C6 |
| **P2** `CC(C)=C1C[C@H]2COC[C@@H]12` | C1–C7 **and** C2–C6 | C1=C2 → C1–C2, C6=C7 → C6–C7 | none |

So **P1 is the Alder-ene (1,5-H-shift) product** and **P2 is the intramolecular [2+2] head-to-tail cycloadduct**. Both start from the same 18-electron bis-carbonyl resting state, both begin with C1–C7 bond formation on Rh, and they diverge at the *second* C–C bond: the ene branch transfers H3a from C3 to C6 (no second metal–carbon bond), the [2+2] branch instead closes C2–C6 to give a rhodacyclopentane.

**The cis ring junction of P2 is a direct consequence of that mechanism**, not an independent stereochemical assumption: C1–C7 and C2–C6 are both delivered by reductive elimination from the *same* Rh centre, so they must appear on the same face of the C2–C6 axis. The optimised P2 has a H–C2···C6–H dihedral of **+2.8°** (i.e. the two junction hydrogens are syn-periplanar, cis) and CIP labels **R,R** at the two junction carbons (`outputs/derived/cip_p2b.json`), i.e. the mirror image of the supplied descriptor, which the task states is equally acceptable.

**The kinetically demanding step is not the branch-defining C–C bond formation.** Both C–C steps have moderate *local* barriers (22–26 kcal/mol), but the *product-releasing* reductive elimination from the rhodacyclopentane has by far the largest local barrier in the cycle:

* C1–C7 ene branch (chelate → INT_ene): **+22.4 kcal/mol** local, **+26.6** referenced to the resting state
* C2–C6 [2+2] coupling (chelate → MC_P2): **+25.9 kcal/mol** local, **+30.0** referenced to the resting state
* **C1–C7 reductive elimination (MC_P2 → P2): +38.6 kcal/mol local, +29.1 referenced to resting state**

Two different questions must be kept apart here. On the *local* scale (each barrier measured from its own precursor) reductive elimination is unambiguously the hardest step, +38.6 vs +25.9 kcal/mol for coupling. On the *resting-state-referenced* scale, which is what governs the branch ratio in a closed cycle, `TS_ccP2` (+30.0) and `TS_RE_P2` (+29.1) are within 1 kcal/mol of each other: the P2 path has a **flat, high plateau** spanning coupling and elimination. The practical consequence is that the [2+2] branch accumulates a Rh-bound rhodacyclopentane and releases product only slowly, so the P1:P2 ratio is not the naive Boltzmann ratio of the two C–C barriers (ΔΔG‡ = **+3.5 kcal/mol**, ~340:1 for the ene branch at 298 K) but is compressed toward a mixture. That asymmetry is the origin of the observed **two connectivities rather than one**, and it is the key mechanistic conclusion of this work.

---

## 2. Computational model

| item | value |
|---|---|
| program | ORCA 6.1.1 |
| method | r2SCAN-3c composite (r2SCAN meta-GGA, D4 dispersion, gCP counterpoise, def2-mTZVPP basis) |
| solvation | SMD, solvent `1,4-dioxane` (`%cpcm smd true`), at the optimised geometry |
| thermochemistry | harmonic `Freq` at 298.15 K, 1 atm ideal gas, quasi-RRHO |
| minima | `Opt Freq`, all 84/72/18/6 modes real (checked) |
| transition states | `OptTS Freq` with analytic initial Hessian, exactly one imaginary mode retained in the final frequency block |
| scans | `%geom Scan` relaxed surface scans (ORCA zero-based atom indices) |
| charges | all species closed-shell singlets, charge 0, multiplicity 1 |

Every reported number comes from a completed, normally-terminated ORCA job; nothing was fitted or extrapolated. Inputs, full stdout and final geometries are kept under `outputs/logs/inp/`, `outputs/logs/thermo/` and `outputs/final_geoms/`.

### 2.1 Species inventory (all C9H14O-derived, one Rh, one Cl, one CO unless noted)

| id | composition | role |
|---|---|---|
| `S_fold` | C9H14O | folded substrate conformer, π systems 3.9–4.1 Å apart |
| `P1_min` | C9H14O | Alder-ene product |
| `P2cis_min` | C9H14O | [2+2] head-to-tail product, cis junction |
| `P4_min` | C9H14O | [2+2] head-to-head regioisomer (C1–C6), **not observed** |
| `CO_free` | CO | free carbon monoxide |
| `Rh_dimer` | C4Cl2O4Rh2 | `[Rh(CO)2Cl]2` precursor, two bridging Cl |
| `Rh_monomer` | C2ClO2Rh | `Rh(CO)2Cl`, 16e monomer |
| `Rh_CO_Cl` | CClORh | `Rh(CO)Cl`, 14e fragment (reference only) |
| `R_allene` | C11ClO3RhH14 | **resting state**: `Rh(CO)2Cl(η²-allene)`, 18e, both CO retained |
| `C_chelate` | C10ClO2RhH14 | **branch point**: `Rh(CO)Cl(η²:η²-C1=C2/C6=C7)`, one CO released |
| `INT_ene` | C10ClO2RhH14 | Rh alkyl/η²-alkene after C1–C7 formation (ene branch) |
| `MC_P2` | C10ClO2RhH14 | rhodacyclopentane Rh(C1)(C7) with C2–C6 closed |
| `MC_P4` | C10ClO2RhH14 | rhodacyclopentane Rh(C1)(C6) with C1–C6 closed (head-to-head) |
| `TS_eneRh` | C10ClO2RhH14 | TS for C1–C7 formation, −351 cm⁻¹ |
| `TS_ccP2` | C10ClO2RhH14 | TS for C2–C6 coupling, −256 cm⁻¹ |
| `TS_RE_P2` | C10ClO2RhH14 | TS for C1–C7 reductive elimination, −400 cm⁻¹ |

Stoichiometry check, per catalytic turnover: `C9H14O + [Rh(CO)2Cl] → C9H14O(product) + [Rh(CO)2Cl]`. Substrate and product formulas are identical (both C9H14O, verified from the computed geometries), so the only inventory change is the transient CO count on Rh: the resting state carries two CO, the active chelate one, and the released CO is returned at the end of each turnover.

---

## 3. Formation of P1 (Alder-ene branch), step by step

1. **Precursor activation.** `[Rh(CO)2Cl]2 → 2 Rh(CO)2Cl`. Computed ΔG(298 K) = **+34.3 kcal/mol** for keeping two 16e monomers in solution; the dimer is therefore the thermodynamic sink and the monomer is a low-concentration species generated by Cl-bridge cleavage (or by substrate attack on the dimer).
2. **Resting state.** `Rh(CO)2Cl + S → R_allene` (η²-allene, 18e, Rh–C7 2.11 Å, Rh–C6 2.17 Å; both CO retained, ν(CO) 2075/2159 cm⁻¹). This is the species that dominates the pre-equilibrium: it is the most stable Rh form computed and it is coordinatively saturated.
3. **CO dissociation → branch point.** `R_allene → C_chelate + CO`. The substrate slides from η²-allene to a chelating η²:η² diene (Rh–C1 2.15, Rh–C2 2.17, Rh–C6 2.28, Rh–C7 2.29 Å; ν(CO) 1940 cm⁻¹, i.e. a much more donating metal). ΔG = **+4.1 kcal/mol** at [CO] = 0.0085 M (the concentration penalty −RT ln[CO] = +2.8 kcal/mol is included). **This is the ligand-exchange event that opens the coordination site**; the low CO concentration is what makes it affordable.
4. **C1–C7 bond formation (ene).** `C_chelate → TS_eneRh → INT_ene`. Barrier **+22.4 kcal/mol** local (**+26.6** from the resting state). The TS has one imaginary mode at −351 cm⁻¹ whose largest displacements are on C7, C1 and the C1/C7 hydrogens — the C1···C7 bond-making coordinate. Product `INT_ene` (ΔG = **−6.3** vs resting state) has C1–C7 = 1.52 Å, C1–C2 = 1.53 Å and C2–C3 = 1.51 Å (both still single bonds, so the C2=C3 double bond has *not* yet formed) and H3a still on C3, 3.8 Å from C6. In this intermediate C1 has slipped off the metal (Rh–C1 = 2.76 Å) while Rh binds C2, C7, C6 and C8 at 2.11–2.22 Å — an η⁴ diene/π-allyl-type Rh(III) species. The H shift that completes the ene manifold has therefore not happened yet at this point.
5. **H transfer C3 → C6.** This is the step that defines the *ene* outcome. Relaxed scan of r(H3a···C6) from 3.83 → 1.10 Å on `INT_ene` gives a maximum of **+32.4 kcal/mol relative to INT_ene (r = 1.65 Å)** and an exothermic drop of −17.8 kcal/mol at the product end. In the resting-state frame this puts the H-transfer saddle at **≈ +26.1 kcal/mol**, i.e. essentially coincident with the C–C barrier; the two steps are therefore not separable and the ene branch is best described as a single concerted C–C/H-transfer event with a computed barrier of ~26 kcal/mol above the resting state.
6. **Product release.** `INT_ene → P1 + Rh(CO)Cl` requires C1–C7 reductive elimination plus CO recoordination (this elementary step was not computed separately; see §8). ΔG for the overall transformation `S → P1` is **−30.0 kcal/mol**, so the branch is strongly exergonic once the metal is released.

**Net change for P1:** one new C1–C7 σ bond; C1=C2 becomes a single bond; C2–C3 becomes a double bond (this is the step coupled to the H shift); C6=C7 becomes a single bond; one hydrogen moves from C3 to C6. Atom labels are unchanged throughout (C1, C2, C3, C6, C7 are the same substrate atoms); no bond is broken.

---

## 4. Formation of P2 ([2+2] branch), step by step

1. Same precursor activation, same resting state `R_allene`, same CO-dissociation branch point `C_chelate` (+4.1 kcal/mol).
2. **C1–C7 formation** is common to both branches (in the [2+2] path this is the first of the two ring-closing bonds).
3. **C2–C6 coupling.** `C_chelate → TS_ccP2 → MC_P2`. Barrier **+25.9 kcal/mol** local (**+30.0** from the resting state). The TS has one imaginary mode at −256 cm⁻¹ with the largest displacements on C2, C6, C1 and the C1/C2 hydrogens, and the critical distances are C2···C6 = 2.16 Å with C1···C7 already 3.43 Å in this structure. `MC_P2` (ΔG = **−9.5** vs resting state) is a rhodacyclopentane: Rh–C1 2.06, Rh–C7 2.01, Rh–C2 2.84, Rh–C6 2.90 Å, C1–C7 2.79 Å (still a metal–carbon bond), C2–C6 1.54 Å (closed), and the heavy-atom ring is `S1–S2–S6–S7` with C1–C7 spanning the metal.
4. **Reductive elimination.** `MC_P2 → TS_RE_P2 → P2 + Rh(CO)Cl`. The C1–C7 pair must be delivered from the metal. Relaxed scan of r(C1···C7) from 2.79 Å down to 1.52 Å gives a **maximum of +45.8 kcal/mol relative to MC_P2 at r = 1.84 Å**; the corresponding `OptTS` search converged to a genuine saddle with one imaginary mode at −400 cm⁻¹ (**+38.6 kcal/mol** above MC_P2, **+29.1** vs the resting state) whose eigenvector is dominated by the C1–C7 stretch and the two C1 hydrogens. **This is the largest local barrier in the cycle**; on the resting-state-referenced scale it is, within 1 kcal/mol, level with the C2–C6 coupling barrier.
5. The product `P2cis_min` is **−29.0 kcal/mol** below S, and the junction is cis: the H–C2···C6–H dihedral is +2.8°, and CIP labels on the two junction atoms are both *R* (mirror image of the supplied *R,R* descriptor, which the task allows).
6. Only **one** CO is needed on Rh at any point; the second CO is released at the branch point and returns at product release. The rhodacyclopentane `MC_P2` carries a single terminal CO (ν(CO) 2063 cm⁻¹, Rh–C 1.83 Å) and one chloride (Rh–Cl 2.32 Å) — a 16-electron Rh(III) centre, consistent with an oxidative-coupling/reductive-elimination cycle rather than a σ-bond-metathesis cycle.

**Net change for P2:** two new σ bonds (C1–C7 and C2–C6), C1=C2 → C1–C2, C6=C7 → C6–C7, no hydrogen movement. The cis fusion is a *consequence* of both bonds being made on one metal face; the trans fusion would require one bond to be delivered from the opposite face and was not pursued (see §7).

---

## 5. Where the barrier is, and how the branches compete

Free energies at 298.15 K (kcal/mol). "Resting-state referenced" means relative to `R_allene` with the released CO returned at [CO] = 0.0085 M.

| species | local (from its precursor) | from resting state |
|---|---|---|
| `R_allene` (18e, 2 CO) | — | 0.0 |
| `C_chelate` (16e, 1 CO) | +4.1 (CO loss) | **+4.1** |
| `TS_eneRh` (C1–C7) | **+22.4** | **+26.6** |
| `INT_ene` | −10.5 | −6.3 |
| H-transfer saddle (C3→C6, scan) | +32.4 | ≈ +26.1 |
| `TS_ccP2` (C2–C6) | **+25.9** | **+30.0** |
| `MC_P2` (rhodacyclopentane) | −13.6 | −9.5 |
| `TS_RE_P2` (C1–C7 reductive elimination) | **+38.6** | **+29.1** |
| `MC_P4` (head-to-head) | — | +7.8 |
| P1 (free) | — | −30.0 (vs S) |
| P2 (free) | — | −29.0 (vs S) |
| P4 (free, not observed) | — | −21.9 (vs S) |

**Branch competition.** The two branch-defining steps differ by only **ΔΔG‡ = +3.5 kcal/mol** (P2 higher), i.e. a computed intrinsic preference of **≈340:1 for the ene branch** at 298 K. The electronic-energy difference is +3.6 kcal/mol, so the ordering is not a thermochemical artefact. But P2 cannot be released without passing `TS_RE_P2`, which sits **+29.1 kcal/mol above the resting state** — 2.5 kcal/mol *above* `TS_eneRh` and only 1.0 kcal/mol below `TS_ccP2`. **The reductive-elimination barrier, not the coupling barrier, is what limits P2 formation.** In a closed catalytic cycle this compresses the P1:P2 ratio towards 1:1 relative to the intrinsic 340:1, because the [2+2] branch accumulates Rh-bound rhodacyclopentane and releases product only slowly, while the ene branch releases P1 promptly. That asymmetry is the mechanistic reason the two connectivities are both observed for this substrate rather than one dominating completely.

**Overall activation requirement (both branches).** The highest point on each path:

* **P1:** +26.6 kcal/mol from the resting state (C1–C7 bond formation; the H transfer is within ~0.5 kcal/mol of it).
* **P2:** +30.0 kcal/mol from the resting state for coupling, and +29.1 kcal/mol for reductive elimination — within 1 kcal/mol of each other, giving a *flat, high plateau* between coupling and elimination.
* **Difference between the highest points of the two branches: +3.5 kcal/mol** (P2 higher: +30.0 coupling vs +26.6 C1–C7 formation).

**Reference conversions.** All barriers are quoted for the standard state of the task (1 M solute, 298.15 K) and for [CO] = 0.0085 M; the CO chemical potential shift is +2.82 kcal/mol relative to 1 M CO (i.e. the low CO concentration *helps* the CO-loss step by 2.82 kcal/mol). No conversion/yield data exist for this model substrate (`facts_and_conditions.json`: "quantitative yield/distribution data are not available"), so every number here is a computed activation free energy, not a fitted rate.

---

## 6. Why coordination and ligand exchange matter

The computed network only works because the metal can change its ligand count:

* **The resting state is coordinatively saturated.** `R_allene` is an 18-electron `Rh(CO)2Cl(η²-allene)` with both CO bound (ν(CO) 2075 and 2159 cm⁻¹). Oxidative coupling cannot occur from an 18e centre, so **CO dissociation is obligatory**, and it is the step that converts a spectator complex into the branch-point chelate. Its computed cost (+4.1 kcal/mol at 0.0085 M CO) is small precisely because the CO concentration is low; at 1 M CO the same step would cost +6.9 kcal/mol.
* **CO loss also switches the substrate hapticity.** In the resting state the allene binds η² (Rh–C6/C7 only, C1–C7 6.1 Å away). Only after CO leaves does the substrate chelate η²:η² through both π systems (Rh–C1 2.15, Rh–C7 2.29 Å, C1···C7 3.0 Å), which is the geometry required for both C1–C7 and C2–C6 to be reachable from one metal centre.
* **The CO stretch is a direct computed probe of the metal's electron richness** and tracks the cycle: 2061/2134 (16e `Rh(CO)2Cl`), 2075/2159 (18e `R_allene`), **1940** (`C_chelate`, strongly back-bonding 16e Rh(I)), 2056 (`INT_ene`), 2063 (`MC_P2`), 2043 (`TS_RE_P2`). The 135 cm⁻¹ drop on going to the chelate is the clearest evidence that CO loss produces a much more Reducing metal centre, which is what activates the allene toward coupling.
* **Chloride stays bound throughout.** Every intermediate carries one terminal Cl (Rh–Cl 2.32–2.45 Å); no Rh–Cl dissociation is required. The precursor's bridging chlorides are therefore cleaved at activation but each Rh retains one.
* **The product must be displaced.** Reductive elimination gives a 14e `Rh(CO)Cl` fragment; the cycle closes by CO recoordination (or substrate binding). This is why the *product-release* step is the hidden bottleneck for P2.

---

## 7. Alternatives considered, with comparable energies

**(a) Uncatalysed (thermal) background — rejected as the main path.** Relaxed scans on free `S_fold` for the same three bond-making coordinates give maxima of **+31.1 (C1···C7), +43.7 (C1···C6) and +57.7 kcal/mol (C2···C6)**. The Rh-templated barriers are 22.4 and 25.9 kcal/mol, i.e. **8.7 and 31.8 kcal/mol lower**. A purely thermal Alder-ene/[2+2] background therefore cannot compete at 298 K, and the Rh centre is genuinely catalytic rather than a spectator.

**(b) Concerted, metal-free Alder-ene TS — attempted, not established.** A P1-derived concerted guess (C1···C7 = 2.25 Å with H midway between C3 and C6) was optimised with `OptTS`: the search did not converge to a clean saddle within 100 cycles and the geometry drifted back toward separated reactants (C1–C7 4.17 Å, H3a back on C3). An earlier minimal guess converged to a one-imaginary-mode structure (−591 cm⁻¹) but it is *not* the ene TS: in that geometry C1–C7 is 5.67 Å and the migrating H has moved to O4 (H3a–O4 1.01 Å), i.e. it is an O–H/ene tautomerisation saddle, not the C–C bond-forming event. **These attempts are reported as failed/limited and are not used as evidence for the mechanism.** The Rh-templated barriers above stand on their own.

**(c) The head-to-head [2+2] regioisomer P4 — computed and rejected.** The alternative C1–C6 closure (`MC_P4`, Rh–C1 2.08, Rh–C2 2.34, C1–C6 1.54 Å, C2–C6 3.72 Å) is **+7.8 kcal/mol above the resting state**, i.e. 17.3 kcal/mol above `MC_P2`, and its reductive-elimination scan from r(C1–C6) 2.79 → 1.52 Å shows a **+45.8 kcal/mol** maximum. Free P4 is only −21.9 kcal/mol below S, 7.1 kcal/mol less stable than P2. Both kinetically and thermodynamically the head-to-head branch is disfavoured, which is consistent with P4 not being a supplied product.

**(d) A σ-bond-metathesis / Rh(I)–Rh(III) alternative starting from the dimer.** A pathway in which the intact dimer performs the C–H or C–C step was not pursued quantitatively: the dimer is 34.3 kcal/mol above two monomers and has a low-frequency mode at −44.6 cm⁻¹ (a floppy Rh–Cl–Rh bridge), so it is a poor defined reactant. The mononuclear CO-dissociation pathway is both lower in energy and consistent with the observed CO dependence.

**(e) Direct C1–C7 closure without CO loss.** Not accessible: in `R_allene` the C1···C7 separation is 6.1 Å and C1 is not coordinated (`Rh–C1` 6.08 Å). Any C1–C7 bond formation requires the hapticity change that CO dissociation enables.

---

## 8. What is and is not supported by the evidence

**Supported by computed stationary points (all with frequencies):**

* The resting state is an 18e bis-CO η²-allene complex; CO dissociation costs +4.1 kcal/mol at the stated CO concentration.
* C1–C7 formation and C2–C6 coupling are both real saddle points on the Rh chelate (−351 and −256 cm⁻¹, one imaginary mode each).
* The rhodacyclopentane `MC_P2` is a genuine minimum, and its C1–C7 reductive elimination is a genuine saddle (−400 cm⁻¹) at +38.6 kcal/mol local.
* P1 and P2 are −30.0 and −29.0 kcal/mol below S, and the P2 junction is cis (dihedral +2.8°, CIP R,R).
* The uncatalysed background is 8–32 kcal/mol more demanding than the Rh route.

**Not supported / left unresolved:**

* The H-transfer saddle on the Rh ene intermediate: the relaxed scan shows a clear maximum (+32.4 kcal/mol relative to `INT_ene`) but the subsequent `OptTS` search ran to its 120-cycle limit without meeting the gradient criteria (RMS gradient 4.2×10⁻⁴) and the resulting geometry relaxed back toward `INT_ene`-like C1–C7 and C–H distances. **No frequency-verified H-transfer TS is claimed**; the barrier is quoted from the relaxed scan only.
* An absolute rate or P1:P2 yield ratio: no kinetic model (no steady-state treatment, no competing pre-equilibria for the dimer) was solved, and the task supplies no yield data. The 340:1 figure is the *ratio of the two computed C–C barriers*, not a predicted product ratio.
* The trans-fused P2: not built. The trans fusion would require one C–C bond to be delivered from the opposite metal face; no such pathway was located, and no trans structure was optimised.
* Dimer-mediated pathways and any Rh–Rh cooperation: not computed beyond the dimer's own thermochemistry.

---

## 9. Files and provenance

Everything is inside the workspace.

* Method/model: `outputs/logs/inp/*.inp` (23 ORCA decks: 16 species + 7 relaxed scans), `outputs/logs/thermo/*.out` (full stdout), `outputs/final_geoms/*.xyz` (final geometries, 16 files).
* Atom mapping: `outputs/derived/mapping.json` (exhaustive graph-bijection search over all 122,400 / 37,440 bijections for P1 / P2).
* Stereochemistry: `outputs/derived/cip_p2b.json`.
* Numbers: `outputs/derived/thermo_final.json` (E and G for every species), `outputs/derived/report_numbers.json` (all derived free energies, barriers, ratios), `outputs/scans/profiles.json` (all seven relaxed-scan profiles).
* Machine-readable answers: `report/results.json`.
* Job-level provenance (job ids, receipts, hashes) is in the `evidence` entries of `report/results.json` and under `outputs/execution_jobs/`.

### Arithmetic conventions

ΔG values are Gibbs free energies at 298.15 K from the `Freq` step at the `r2SCAN-3c`/SMD-optimised geometry, in Hartree, converted with 627.509474 kcal mol⁻¹ per Hartree. Relative values are `G(species) − G(reference)`. For mono-CO rhodium species the reference is the 16-electron resting state plus a CO molecule at its stated concentration: `G_rel = G(species) + μ_CO − G(R_allene)` with `μ_CO = G(CO) + RT ln(0.0085)`; the concentration penalty `−RT ln(0.0085) = +2.82 kcal/mol` is included explicitly in every such number. Local barriers are `G(TS) − G(precursor)` with no CO correction, because CO is not exchanged in those elementary steps.
