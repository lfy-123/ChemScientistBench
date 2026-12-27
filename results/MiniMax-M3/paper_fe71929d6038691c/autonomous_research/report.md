# Ligand handedness in [{RuCl(BIPHEP)2(μ-Cl)3]⁻ — relative axial handedness, its thermodynamic preference, and the relation to the diethylammonium salt

**Target.** The intact ruthenium dimer monoanion [{RuCl(BIPHEP)₂(μ-Cl)₃]⁻ (C72H56Cl5P4Ru2, 139 atoms, charge −1, all Ru(II) → d⁶, multiplicity 1 throughout). Face-sharing bioctahedral Ru₂Cl₃ core: three chlorides each bridge both Ru atoms, each Ru carries one terminal chloride and one BIPHEP chelating through both P atoms. BIPHEP = 2,2′-bis(diphenylphosphino)-1,1′-biphenyl, whose biphenyl backbone has an axial (atropisomeric) handedness, R_a or S_a. The two backbones may have the same or opposite handedness; that relative handedness is the subject of this study.

**Conditions.** Comparison at 298.15 K. The physical environment is the **isolated molecular monoanion**, treated as an unsolvated species in an achiral environment, with the GoodVibes solution standard state of 1 mol/L applied to the thermodynamic quantities. The diethylammonium counterion and the crystal solvent are **not** part of the quantum-chemical model; they are discussed only through the experimental crystal structure.

---

## 1. Direct answer

**The two accessible relative-handedness arrangements are not thermodynamically equivalent at 298 K. The homochiral arrangement (R_a,R_a)/(S_a,S_a) is preferentially populated over the heterochiral one (R_a,S_a).**

All free-energy and energy differences below are quoted as **heterochiral (R_a,S_a) minus homochiral (R_a,R_a)**, so a **positive** value means the homochiral arrangement is preferred.

| Quantity | Value | Level and conditions |
|---|---|---|
| ΔG (RRHO) | **+1.074 kcal/mol** | GFN2 frequencies + GoodVibes 4.3.0 RRHO, 298.15 K, 1 mol/L |
| ΔG (quasi-harmonic) | **+0.541 kcal/mol** | same, Grimme quasi-harmonic entropy |
| ΔE electronic (GFN2) | **+1.021 kcal/mol** | xTB 6.7.1 GFN2, relaxed geometries |
| ΔE electronic (r2SCAN-3c, single point) | **+0.171 kcal/mol** | ORCA 6.1.1 r2SCAN-3c/def2-mSVP on the GFN2 geometries |
| ΔE electronic (r2SCAN-3c, DFT-relaxed) | **+0.564 kcal/mol** | vs the crystallographic-derived homochiral conformer (an **upper bound**) |
| ΔE electronic (r2SCAN-3c, DFT-relaxed) | **+3.386 kcal/mol** | vs the **lowest** homochiral minimum found |
| ΔE electronic (GFN2 re-optimised from the DFT minima) | **+0.971 kcal/mol** | independent cross-level check |
| ΔE electronic (GFN2 single point on the DFT minima) | **+1.447 / +1.814 kcal/mol** | vs the crystallographic-derived conformer / vs the lowest homochiral minimum |

The **sign is the same at every level of theory and for every homochiral reference conformer used**, which is what the directional conclusion rests on; the magnitude at the semiempirical level should be read as an upper estimate (see §7).

**Equilibrium implication.** The physically correct ensemble has **three** species — (R_a,R_a), (S_a,S_a) and the single heterochiral diastereomer (R_a,S_a). The mirror image (S_a,R_a) is *the same species* as (R_a,S_a), not a fourth state, and the two homochiral enantiomers are exactly degenerate in an achiral environment.

| Treatment | x(R_a,R_a) | x(S_a,S_a) | x(R_a,S_a) | homochiral total | homochiral per heterochiral |
|---|---|---|---|---|---|
| RRHO (ΔG = +1.074) | 0.46225 | 0.46225 | **0.07550** | 0.92450 | 12.2 : 1 |
| Quasi-harmonic (ΔG = +0.541) | 0.41646 | 0.41646 | **0.16709** | 0.83291 | 5.0 : 1 |
| r2SCAN-3c relaxed, electronic only | 0.41909 | 0.41909 | 0.16182 | 0.83818 | 5.2 : 1 |
| GFN2, electronic only | 0.45900 | 0.45900 | 0.08199 | 0.91801 | 11.2 : 1 |
| r2SCAN-3c relaxed vs **lowest** homochiral minimum | 0.49918 | 0.49918 | **0.00165** | 0.99835 | 606 : 1 |
| GFN2 single point on the DFT minima vs lowest homochiral minimum | 0.48857 | 0.48857 | 0.02286 | 0.97714 | 42.7 : 1 |
| GFN2 re-optimised from the DFT minima | 0.45572 | 0.45572 | 0.08856 | 0.91144 | 10.3 : 1 |

Over the seven defensible level-of-theory / geometry-set / reference-conformer combinations the heterochiral fraction lies in **0.16–16.7 %** — an indication of the size of the effect, *not* a measured solution population. The bracket mixes free-energy members with electronic-energy-only members and mixes two reference conformers, so it is deliberately a range and not a single number.

**Molecular reason.** The heterochiral arrangement forces the two BIPHEP ligands to rotate against each other across the narrow face-sharing Ru₂Cl₃ cleft. The ligands end up measurably closer together, with more and shorter inter-ligand contacts, and the resulting electronic strain is the term that sets the direction of the preference. The symmetry change works the *other* way and partly cancels it: the homochiral dimer is C₂ (σ = 2) and the heterochiral dimer C₁ (σ = 1), so the heterochiral species enjoys a larger rotational entropy worth −0.411 kcal/mol at 298.15 K.

**How firm is this, and where is the uncertainty?** The *direction* is firm: every calculation performed here puts the homochiral arrangement lower. The *magnitude* is the soft part. Relaxing the homochiral mirror image at DFT level reached a **second, lower homochiral minimum** on a different biaryl-torsion branch, 2.8217 kcal/mol below the crystallographic-derived conformer. That is a conformational difference within the homochiral class, not a symmetry violation, but it means the crystallographic geometry is not the lowest homochiral structure and the heterochiral penalty must be quoted against a named reference: **+0.564 kcal/mol** against the crystallographic-derived conformer (an upper bound) and **+3.386 kcal/mol** against the lowest homochiral minimum. The penalty is present at every level of theory and in every cross-level check; what varies is how much of the homochiral conformational space the reference happens to sample.

**Relation to the salt.** The crystallographic anion is **homochiral** because it sits on a 2-fold axis. The **crystal** is racemic — 2 (R_a,R_a) and 2 (S_a,S_a) anions per cell, **no heterochiral anion at all** — but that is a statement about the crystalline sample at 183.1 K, not about the 298 K solution ensemble.

---

## 2. What was built, and how it was checked

### 2.1 Recovering the intact anion from the asymmetric unit

`data/inputs/crystal_structures/structure_03.cif` is C 2/c (IT 15), cell measured at 183.1 K, `_chemical_formula_moiety 'C72 H56 Cl5 P4 Ru2,C4 H12 N,4[C4 H10 O]'`. The asymmetric unit alone is not the dimer: all **8 supplied symmetry operations** were applied with minimum-image matching (624 atoms expanded from 79 asymmetric sites) and the components separated by connectivity.

Recovered components: the intact anion (139 atoms, C72H56Cl5P4Ru2, exactly the expected formula), one diethylammonium cation (17 atoms, C4H12N), and — consistent with the note in the index — **no coordinates for the 4 diethyl ether molecules**, which were not invented.

Core geometry of the crystallographic anion: Ru–Ru **3.3195 Å**; Cl1 bridges both Ru at 2.4059/2.4059 Å with an 87.24° Ru–Cl–Ru angle; Cl4/Cl4′ bridge at 2.4700/2.5336 and 2.5336/2.4700 Å; the two terminal chlorides Cl3/Cl3′ at 2.4136 Å from one Ru each; P–Ru–P bite angles 94.764°/94.764° with P···P 3.3455 Å. Composition and coordination framework are preserved in every candidate.

### 2.2 Axial-handedness descriptor

Axial chirality was measured with an **end-symmetric pseudoscalar**

&nbsp;&nbsp;&nbsp;&nbsp;`t = ((b − a) × (x − a)) · (y − b)`

where *a*, *b* are the two biaryl ipso carbons and *x*, *y* the phosphorus-bearing ring carbons at the two ends of the axis. *t* is invariant under proper rotation and under exchange of the two axis ends, and changes sign under reflection, so R_a for *t* > 0 and S_a for *t* < 0. Crystallographic values: *t* = +1.9032 for both ligands (⇒ homochiral), axis length 1.4987 Å, biaryl torsion 107.219°.

### 2.3 The candidate set

Four geometries were built, all with the same composition and the same face-sharing core:

| Candidate | Construction | Axial descriptors |
|---|---|---|
| `anion_crystal_xtal` | intact anion from the CIF | (R_a, R_a) |
| `anion_homochiral_mirror` | exact mirror image of it | (S_a, S_a) |
| `anion_heterochiral_H1` | ligand B reflected in the plane through its Ru and its two P atoms | (R_a, S_a) |
| `anion_heterochiral_H1b` | ligand A reflected instead (equivalent construction) | (S_a, R_a) |

### 2.4 Identity checks — and one superseded conclusion

The 2-fold operation `−x, y, −z+1/2` is the **only** non-identity space-group operation that maps the anion onto itself (max residual **1.41 × 10⁻⁶ Å** on the parent geometry). The four improper operations (det = −1) all fail — as they must for a chiral anion. The 2-fold exchanges **138 of the 139 atoms**, moving **132 ligand atoms between the two ligands**, with only the axis chloride Cl1 fixed. Because the exchange is a **proper** rotation, the two ligands must carry the *same* axial handedness: **the crystallographic anion is homochiral**.

The ligand-exchange atom permutation used for superimposition was **derived crystallographically** — the Cartesian rotation matrix `R = F·M·F⁻¹` (with *F* the cell matrix), the axis taken from the +1 eigenvector, and the atom correspondence read off the parent geometry with element-resolved matching over the 27 lattice translations — rather than guessed from interatomic distances.

Under that correspondence the two heterochiral constructions superimpose at **RMSD 0.0005 Å** over all 139 atoms (versus 4.8292 Å under the identity correspondence): **H1 and H1b are the same molecular species**, not two conformers. An earlier, distance-based permutation had wrongly called them distinct; that result was discarded and superseded. All four optimised candidates are chiral (best RMSD to their own mirror images 3.3407–4.8562 Å).

After GFN2 relaxation, the crystallographic candidate still satisfies the crystallographic C₂ to within 0.0393 Å max / 0.0205 Å RMS, whereas the heterochiral candidates deviate by 9.6961 Å max — the two arrangements are genuinely different states of the same molecule, not the same state computed twice.

### 2.5 Frequency check

All four candidates have **zero imaginary frequencies** (411 modes each), so all are genuine minima of the intended species. Point groups from the frequency calculation (pymsym): homochiral **C₂** (σ = 2), heterochiral **C₁** (σ = 1).

---

## 3. Relative stability, and where the preference comes from

### 3.1 The decomposition (arithmetic shown)

`dG = dE_elec + dZPE + dH_thermal − T·(dS_rot + dS_vib)`, all differences heterochiral − homochiral, at 298.15 K.

The rotational entropy of a rigid rotor is `S_rot = R·ln(8π²IkT/σh²) − R·ln σ`, so it carries a **−R ln σ** term. With σ(homo) = 2 and σ(het) = 1:

&nbsp;&nbsp;&nbsp;&nbsp;`dS_rot = S_rot(het) − S_rot(homo) = +R·ln(σ_homo/σ_het) = +R ln 2 = +1.3774 cal/(mol K)`

The heterochiral C₁ species therefore has the **larger** rotational entropy, and the symmetry loss **favours** it by −T·dS_rot = −0.411 kcal/mol. (An earlier version of this decomposition had the sign reversed; it was corrected before the numbers below were produced.)

**RRHO, kcal/mol:**

| Term | Value |
|---|---|
| electronic strain (GFN2) | +1.0205 |
| zero-point energy | −0.3120 |
| thermal enthalpy | +0.0744 |
| rotational-symmetry entropy | **−0.4107** |
| vibrational entropy | +0.7013 |
| **reconstructed ΔG** | **+1.0736** |
| directly computed ΔG | +1.0735 |
| residual | −2.9 × 10⁻⁵ |

**Quasi-harmonic (Grimme), kcal/mol:** identical electronic/ZPE/enthalpy terms and the same −0.4107 rotational term, but the vibrational-entropy penalty shrinks from +0.7013 to **+0.1689**, giving a total of **+0.5411** kcal/mol.

The picture is therefore: the heterochiral arrangement pays a real **electronic strain** of about +1.0 kcal/mol (GFN2), which the **lower symmetry partially refunds** (−0.41 kcal/mol), and the crowded, softer heterochiral conformer loses some vibrational entropy back. The **electronic term sets the direction**; the entropy terms reduce the size of the preference.

### 3.2 Level-of-theory robustness

The GFN2 electronic gap (+1.021 kcal/mol) is strongly damped at DFT level: the r2SCAN-3c single-point gap on the *same* GFN2 geometries is only +0.171 kcal/mol. To check that this is not an artefact of the semiempirical minima, **all four** candidates were fully optimised at r2SCAN-3c/def2-mSVP (all four converged normally):

| Relaxed structure | axial descriptors | E (Eh) |
|---|---|---|
| homochiral from the crystal | (R_a, R_a) | −6633.454911965017 |
| homochiral mirror image | (S_a, S_a) | **−6633.459408672540** |
| heterochiral H1 | (R_a, S_a) | −6633.454013485716 |
| heterochiral H1b | (S_a, R_a) | −6633.454013423425 |

The two heterochiral relaxations agree to **3.9 × 10⁻⁵ kcal/mol** and reproduce each other's crowding descriptors, confirming at DFT level that H1 and H1b are one species.

**The 2.8217 kcal/mol homochiral–homochiral gap is not a symmetry violation.** The two homochiral structures are exact mirror images, so in an achiral environment they must be exactly degenerate — yet they differ by 2.8217 kcal/mol. Reading the ORCA optimisation trajectories frame by frame with a single biaryl-torsion convention settles it:

- the relaxation started from the crystallographic geometry **plateaued at +107.94°** after 20 frames;
- the relaxation of its mirror image **continued past −109° to −117.25°** over 46 frames.

The two are therefore **two different conformers (local minima) of the same homochiral diastereomer**, occupying different branches of the biaryl torsion, not the same state computed twice. The crystallographic-derived conformer is **not** the lowest homochiral minimum, so the heterochiral penalty computed against it (**+0.564 kcal/mol**) is an **upper bound**; against the lowest homochiral minimum it is **+3.386 kcal/mol**.

**The conformer spread is largely a level-of-theory artefact, the heterochiral penalty is not.** Re-evaluating and re-optimising the same structures with the semiempirical model shrinks the homochiral spread from 2.8217 to 0.3670 (GFN2 single point on the DFT geometries) and to 0.1447 kcal/mol (GFN2 re-optimisation from them), while the heterochiral penalty stays positive and of comparable size at every level:

| Level / geometry set | homochiral conformer spread | heterochiral penalty |
|---|---|---|
| r2SCAN-3c relaxed | 2.8217 | +3.386 (vs lowest homo) / +0.564 (vs crystallographic conformer) |
| GFN2 single point on the DFT geometries | 0.3670 | +1.814 (vs lowest homo) / +1.447 (vs crystallographic conformer) |
| GFN2 re-optimised from the DFT geometries | 0.1447 | +0.971 (vs crystallographic conformer) |
| GFN2 on the GFN2 minima | 0.0824 (noise) | +1.021 |

The GFN2 and r2SCAN-3c homochiral minima derived from the crystallographic geometry differ by only **0.1817 Å RMS** (max 0.455 Å) — the same chemical minimum relaxed at two levels of theory — and the GFN2 re-optimisations from the DFT minima lie within **0.026 Å** (crystallographic branch) and **0.080 Å** (heterochiral) of their GFN2 counterparts. So the semiclassical picture is not a GFN2 artefact; the DFT-relaxed heterochiral structure is *more* crowded than the DFT-relaxed homochiral one by the same margins as at GFN2 level (§4), so the crowding explanation also survives the level change.

**One convention for all twelve structures.** All biaryl torsions quoted anywhere in this report use a single definition, `b0 = p₀ − p₁`, `b1 = p₂ − p₁`, `b2 = p₃ − p₂`, applied identically to the GFN2 minima, the four DFT relaxations and the four GFN2 re-optimisations. An earlier cross-file comparison used two different conventions for the same quantity and was therefore not comparable; it was discarded and the whole set re-analysed under one convention.

### 3.3 Populations

Weights from the three-species ensemble with **exact enantiomer degeneracy** (the two homochiral enantiomers get equal weight; they are exactly degenerate in an achiral environment). RT = 0.592485 kcal/mol at 298.15 K. For example for the RRHO gap: w(hetero) = exp(−1.07353/0.592485) = 0.16334; total = 2.16334; x(hetero) = 0.07550, x(each homochiral enantiomer) = 0.46225.

A variant that uses the *raw* free energies of the two independently optimised homochiral structures gives 0.0673 instead of 0.0755; that 0.139 kcal/mol spread between the enantiomers is optimiser and thermochemistry **noise**, not a physical preference, so the exact-degeneracy variant is the one reported.

The full seven-member bracket is in §1. Its lower end (0.16 % heterochiral) comes from the DFT electronic gap against the *lowest* homochiral minimum; its upper end (16.7 %) from the quasi-harmonic GFN2 free energy. Every member has the same sign.

---

## 4. The molecular interactions that carry the explanation

These are **structural descriptors of the relaxed intramolecular geometry** — the evidence for the steric interpretation. They are deliberately kept separate from the quantified free-energy difference.

| Descriptor | GFN2 homochiral | GFN2 heterochiral | r2SCAN-3c homochiral (crystal conformer) | r2SCAN-3c homochiral (lowest minimum) | r2SCAN-3c heterochiral |
|---|---|---|---|---|---|
| inter-ligand heavy-atom contacts < 3.60 Å | 30 | **37** | 18 | 22 | **29** |
| inter-ligand H···H contacts < 2.40 Å | 0 | **1** | 0 | 2 | **1** |
| max van der Waals overlap (Å) | 0.1753 | **0.2631** | 0.0000 | 0.0000 | **0.3596** |
| summed van der Waals overlap (Å) | 0.5143 | **0.9614** | 0.0000 | 0.0000 | **0.6240** |
| closest inter-ligand distance (Å, C···H) | 3.0230 | **2.6369** | 3.2428 | 2.9296 | **2.5404** |
| ligand-centroid distance (Å) | 7.5542 | **7.4899** | 7.6935 | 7.8226 | **7.6756** |
| Ru–Ru distance (Å) | 3.2906 | 3.3112 | 3.3638 | 3.3489 | 3.3922 |
| P–Ru–P bite angles (°) | 95.471 / 95.455 | 94.158 / 95.117 | 95.005 / 95.005 | 93.208 / 93.211 | 93.445 / 93.845 |
| biaryl torsions (°, one convention) | +102.567 / +102.596 | +104.589 / −107.996 | +107.940 / +107.936 | −117.245 / −117.231 | +110.129 / −113.312 |

The mechanism is visible: with one biphenyl backbone of each handedness across the narrow cleft, the two ligand "wings" that point into the cleft have to pass each other, so the ligands sit closer together, the closest C···H contact shortens by ~0.4 Å, the H···H contact appears, the van der Waals overlap nearly doubles, and the Ru–Ru separation lengthens slightly. In the homochiral arrangement the two wings point the *same* way, so they clear one another.

Note that the two homochiral conformers are *not* equally clear of one another — the lowest one has two H···H contacts and a 2.93 Å closest contact where the crystallographic-derived one has none and 3.24 Å. This is exactly why the choice of homochiral reference matters for the magnitude of the penalty (§3.2), and it is also why the crowding picture alone cannot fix the number: within the homochiral class the crowding varies by as much as the heterochiral–homochiral difference between conformers.

**What is separately quantified:** the *energy* consequence of that crowding is the electronic difference, **+1.021 kcal/mol (GFN2)** and **+0.564 kcal/mol (r2SCAN-3c, relaxed, against the crystallographic-derived conformer)** or **+3.386 kcal/mol (against the lowest homochiral minimum)**. The contact counts and distances are *not* an interaction energy and were not used as one; a pairwise partition of the electronic difference into steric and non-steric contributions was not performed, so assigning the whole electronic penalty to steric congestion is a mechanistic inference supported by the descriptors rather than a proven decomposition.

---

## 5. The salt: three separate statements that must not be merged

**(i) Intramolecular relative handedness.** The crystallographic anion is **homochiral** (R_a,R_a), because it occupies a 2-fold axis and the two ligands are exchanged by a proper rotation. The thermodynamically preferred arrangement in the computed ensemble is also the homochiral one.

**(ii) Enantiomeric composition of the sample.** Applying all 8 C 2/c operations as rigid Cartesian motions and grouping images that share the axis-chloride position reduced modulo the lattice gives **4 anions per cell**, matching Z = 4: **2 (R_a,R_a) + 2 (S_a,S_a) + 0 heterochiral**, with no inconsistencies. The crystal is therefore **racemic** at the level of whole-anion chirality — yet **every anion in it is homochiral**. Racemic composition and heterochiral relative handedness are independent facts; this crystal exhibits the first and not the second.

**(iii) Salt environment.** One diethylammonium cation per anion, plus 4 diethyl ether molecules of crystal solvent that are not part of the target anion. The anion is held by **36 anion···cation contacts below 3.80 Å**, the shortest being a terminal chloride to ammonium hydrogen (Cl3···H1) at **2.4178 Å**. The crystal was measured at **183.1 K**.

**Limits of transfer.** The free-energy comparison concerns the isolated molecular anion in an achiral environment at 298.15 K; the crystal composition is an observation at 183.1 K. Crystal-packing contributions, absolute solution populations, ligand-exchange and interconversion kinetics were out of scope and were not computed. No counterion quantum calculation was performed.

---

## 6. Numerical reliability — the noise floor

| Check | Value | Meaning |
|---|---|---|
| two independently optimised homochiral enantiomers, GFN2 ΔE | 0.0824 kcal/mol | must be 0; numerical noise |
| same, GoodVibes ΔG | 0.1392 kcal/mol | must be 0; numerical noise |
| two constructions of the heterochiral diastereomer, ΔG | 0.0040 kcal/mol | must be 0; numerical noise |
| two constructions of the heterochiral diastereomer, r2SCAN-3c relaxed ΔE | 0.000039 kcal/mol | must be 0; numerical noise |
| exact mirror images at the same geometry, r2SCAN-3c ΔE | 0.0004 kcal/mol | reflection invariance check |
| H1 vs H1b, RMSD (ligand-exchanged) | 0.0005 Å | identity of the two constructions |

The residuals are one to two orders of magnitude smaller than the computed preference (+1.07 kcal/mol RRHO), so the preference is not a numerical artefact. They are, however, of the same size as the smaller level-of-theory differences, which is why the magnitude of the preference is quoted with an explicit model error.

**A second, larger noise-like quantity.** The 2.8217 kcal/mol spread between the two homochiral DFT relaxations is *not* noise in this sense — the two structures are mirror images and so are genuinely degenerate — but it is also not a preference. It was traced to a genuine conformational difference (§3.2) and it is strongly level-of-theory dependent (2.8217 at r2SCAN-3c, 0.3670 for a GFN2 single point on the same geometries, 0.1447 after GFN2 re-optimisation). It is reported as an explicit uncertainty on the magnitude of the preference rather than hidden inside it.

---

## 7. Limitations and unresolved questions

1. **No exhaustive conformational search.** Four candidate geometries were constructed and relaxed; other minima of the BIPHEP chelate (e.g. different biaryl torsion branches) were not systematically enumerated. The DFT relaxation of the homochiral mirror image did find such an additional minimum, so the conformational space is demonstrably richer than the set that was compared, and the free energies are relative values between the states actually compared.
2. **Free energies at the GFN2/GoodVibes level.** DFT was used for single points and for **four** full geometry optimisations (homochiral crystallographic-derived, homochiral mirror, heterochiral H1, heterochiral H1b), but **no DFT frequencies** and no quasi-harmonic DFT thermochemistry were computed, so the DFT numbers are electronic-energy differences, not free energies.
3. **Unsolvated electronic structure.** Counterion and solvent are excluded from the quantum-chemical model by design (the target is the molecular anion); their effect is described only through the crystallographic contact analysis.
4. **Absolute solution populations are out of scope.** The quoted populations are equilibrium expectations from the model, not measurements, and are not transferable to a particular solvent or salt concentration. The seven-member bracket deliberately mixes free-energy members with electronic-energy-only members and two reference conformers; it indicates the size of the effect rather than one population.
5. **Crystal packing not quantified.** The crystal is reported as an experimental observation; lattice contributions to relative stability were not computed.
6. **Kinetics out of scope:** interconversion rates, ligand exchange, catalytic performance.
7. **Superseded statements.** "H1 and H1b are distinct conformers" was wrong and is superseded (RMSD 0.0005 Å under the crystallographic ligand-exchange correspondence; DFT-relaxed energies agreeing to 3.9 × 10⁻⁵ kcal/mol). An earlier entropy decomposition had the sign of the rotational-symmetry term reversed; it was corrected before the reported numbers were produced. An earlier cross-file biaryl-torsion comparison used two different sign conventions for the same quantity and was not comparable; it was discarded and the whole set re-analysed under one convention.
8. **The crystallographic-derived conformer is not the lowest homochiral minimum.** The DFT relaxation of its mirror image found a lower minimum 2.8217 kcal/mol away, so the heterochiral penalty quoted against the crystallographic-derived conformer (+0.564 kcal/mol) is an **upper bound**; against the lowest homochiral minimum it is +3.386 kcal/mol. Which of the two homochiral minima is populated in solution was not determined.
9. **The size of the preference is the least certain part of the result.** The penalty ranges from +0.564 to +3.386 kcal/mol across the levels and reference conformers used, and the two homochiral conformers differ by 2.8217 kcal/mol at DFT level but only 0.1447 kcal/mol after GFN2 re-optimisation — so the DFT conformer splitting is largely a level-of-theory artefact, while the heterochiral penalty is present and positive at every level. A converged DFT frequency calculation and a systematic conformational search would be needed to settle the magnitude; the sign is stable in every calculation performed here.

---

## 8. Actions, backends and parameters actually used

| Step | Action / program | Backend | Key parameters |
|---|---|---|---|
| CIF expansion, candidate construction, contact analysis | agent program `code/analyze_crystal_and_build_candidates.py` | Python `core` runtime | supplied 8 C 2/c operations, minimum-image matching, pseudoscalar *t* |
| identity / chirality tests | agent program `code/chirality_identity_tests.py` | Python `core` runtime | crystallographic permutation, Kabsch RMSD over 139 atoms |
| geometry optimisation of 4 candidates | `optimize_geometry` | xtb 6.7.1 (GFN2) | charge −1, multiplicity 1, tight level |
| hessians of 4 candidates | `calculate_hessian` | xtb 6.7.1 (GFN2) | charge −1, multiplicity 1 |
| thermochemistry of 4 candidates | `derive_thermochemistry` | GoodVibes 4.3.0 | RRHO + Grimme quasi-harmonic, solution 1 mol/L, T = 298.15 K, symmetry correction on, scale factor `auto` |
| electronic-energy cross-check (6 geometries) | `calculate_energy` | xtb 6.7.1 and ORCA 6.1.1 | charge −1, multiplicity 1; r2SCAN-3c/def2-mSVP for ORCA |
| DFT geometry optimisations (all 4 candidates) | `optimize_geometry` | ORCA 6.1.1 | r2SCAN-3c/def2-mSVP, Normal convergence, max 150 steps, 12 cores |
| cross-level re-check: GFN2 on the DFT geometries | `calculate_energy` + `optimize_geometry` | xtb 6.7.1 (GFN2) | charge −1, multiplicity 1; 4 single points + 4 re-optimisations |
| free-energy decomposition, populations | agent program `code/decompose_preference.py` | Python `core` runtime | `dS_rot = +R ln(σ_homo/σ_het)`, three-species Boltzmann ensemble |
| DFT cross-check, descriptor extraction | agent programs `code/check_dft_relaxation.py`, `code/dft_crosscheck.py`, `code/dft_crosscheck_final.py` | Python `core` runtime | final energies parsed from the ORCA outputs; four-relaxation record |
| single-convention cross-level conformational analysis | agent program `code/cross_level_conformer_analysis.py` | Python `core` runtime | 12 structures, one torsion convention, ORCA `job_trj.xyz` paths read frame by frame |
| cell-level enantiomer census | agent program `code/census_crystal_enantiomers.py` | Python `core` runtime | all 8 operations as rigid motions, Cl1 marker reduced mod 1 |
| assembled numerical tables | agent program `code/final_report_tables.py` | Python `core` runtime | reads only produced artifacts |
| execution provenance census | agent program `code/job_census.py` | Python `core` runtime | reads every job and batch `status.json`; 105 jobs + 10 batches + 32 batch items |
| submission record | agent program `code/build_submission_results.py` | Python `core` runtime | reads only produced artifacts |

All numerical work was executed as **observable managed jobs** through the Chemistry toolbox (`optimize_geometry`, `calculate_energy`, `calculate_hessian`, `derive_thermochemistry` via `execute_action`/`submit_action_batch_async`, and the agent programs via `submit_analysis_program`). No scientific calculation or data analysis was run outside the managed-job layer.

---

## 9. Actual resource use

The execution provenance was **measured, not asserted**: a managed job (`code/job_census.py`) read the persisted `status.json` of every recorded job and every action batch and wrote the census archived as `outputs/analysis/job_census.json`. At the moment it ran it read **105 job records** and **10 action-batch records** covering **32 batch items**, all ten batches in state `success`. Composition: the entire action layer accounts for **36 successful and 5 rejected predefined-action jobs** (fixed — no further action jobs were submitted), and the programmable-analysis layer for **15 failed and 49 successful jobs**; the successful count keeps growing because every edit to the builder or the readable report was followed by a fresh build-and-verify cycle, and each such cycle is itself a managed job — the counts above are the census snapshot, and the build-and-verify jobs listed in the table below were recorded after it. Cumulative sampled wall time across the recorded jobs ≈**113 560 s**; cumulative sampled CPU time ≈**1 018 487 s**. The four longest jobs were the ORCA r2SCAN-3c optimisations, **57 313 s** (homochiral mirror), **17 342 s** (heterochiral H1), **15 646 s** (heterochiral H1b) and **13 137 s** (homochiral from the crystal), 12 cores each; the GFN2 hessians took 878–1205 s each; the xTB/ORCA single points 5–842 s. Peak resident memory never exceeded **2.4 GiB** in any job, well inside the requested per-job limits (12 cores / 32 GiB for the DFT jobs, 1–4 cores / 2–8 GiB elsewhere); no GPU was used, and the per-task envelope of 48 cores / 204 800 MiB was never exceeded.

The final deliverables were themselves produced and checked by managed jobs: `code/build_submission_results.py` wrote `report/results.json` from the analysis artifacts only, `code/verify_deliverables.py` re-read the finished `report/results.json` and `report/report.md` and ran 18 internal-consistency checks (root-key set, identifier resolution, artifact-path safety and existence, numerical agreement with the analysis documents, agreement of the cross-level numbers with the artifacts they came from, convergence of all four DFT relaxations, agreement of the execution-provenance numbers with the job census, presence of the headline numbers in the readable report) — all 18 pass — and the public `validate_output_contract` check reports `valid: true` with zero errors.

**Failed and superseded attempts, preserved:**

| Job | Failure |
|---|---|
| `job_49af34070a364874ab3fd75d14c38ba3`, `job_3e29ddfc717f4917b31570328e39a7f0`, `job_ac99d91a7320417c866b6d555462b7f3`, `job_eda163026d5748c59faf2f2001cc3b76`, `job_5f13d4ee7fdd415fa600734f10a674f4` | stage-1 candidate construction: symmetry-op parsing (`could not convert string to float: '1/2'`), missing operation matrix (`TypeError`), ligand-assignment index error, `NoneType` descriptor, axial-descriptor assignment failure. Superseded by `crystal-expand-candidates-v9` (`job_9b809ff6f6494f5c9a1284b0cc49859a`). |
| `job_0247fb3b72e847019c0ac47ca2d24295` | `chirality-symmetry-tests-v2`: `KeyError: 0` (ligand map lacked core atoms). |
| `job_484fa3eff175454b808d258e04f52821` | `chirality-crystal-tests-v4`: same `KeyError: 0`. |
| `job_5a79d11476744373b9a6fc46b2af3368` | `chirality-crystal-tests-v3`: `RuntimeError: cell parameters not found in CIF` (CIF key parsing). |
| `job_4837da57a33240958a2d340903d88427` | `final-candidate-energetics-summary-v1`: `KeyError: 'crystal_xtal'` (candidate-id mismatch). Superseded by v2. |
| `job_cd2cc3710f7743ab9e5c8b37eca70434` | `crystal-enantiomer-census-v1`: `IndexError` (component with < 2 ligands). Superseded by v2 and v3. |
| `job_73bc5e3e814f4d43b631f03f221269f2` | `crystal-enantiomer-census-v2`: ran but returned 6 anions instead of Z = 4 (marker not reduced modulo the lattice). Superseded by v3. |
| `job_886e91f9340e47cd87c47f0a68217da1` | `preference-decomposition-v1`: completed but carried the **sign error** in `dS_rot`; discarded and rewritten as v2, then re-run as v3 (`job_f2851f6eccd945f9a6bede4c5038f163`) after correcting the stale prose number. |
| `job_5ea29da31c5740baa8da7f0a1ca97c13` | `final-report-tables-v1`: `KeyError: 'anion_formula_check'` (wrong nesting); fixed and re-run as v2. |
| `job_1be241aeec48453fb5186a6b4ab88a50` | `verify-deliverables-v3`: `ValueError: too many values to unpack` while iterating the analysis-contract input records; fixed by reading `decl["name"]` explicitly and re-run as v4/v5/v6, which pass all 14 checks. |
| `job_0566b6c082594b63afdae7b48e8c03a9`, `job_1fff5b7e3e0a48a9bd1f4991c566274e`, `job_8ae526fc67834a46ae6ebe58cbbdf36a`, `job_bbfed62d9a6c4bf5b4e97ab87424fb30`, `job_e5d2710e85a04e9e91a9ce7a2b7f2392` | `derive_thermochemistry` submissions rejected by the backend: `zpe_scale_factor='same_as_frequency' requires a numeric frequency_scale_factor` and `frequency_scale_factor must be a positive number, 'auto', or 'same_as_frequency'`. Fixed by using `auto`; the four GoodVibes runs then succeeded. |
| `job_8e02fa49bc85436d8d458f479c12704f`, `job_c39ba5c3647e4bdda5bc8408c1b3f7d2` | `chirality-identity-tests` v1/v2: the first used a **distance-guessed** ligand-exchange permutation and wrongly reported H1 and H1b as distinct conformers; superseded by the crystallographic version (`chirality-crystal-tests-v5`). |
| `job_82d9f33e3e3f49f58e9b9d8b34ee6ae5` | `cross-level-conformer-analysis-v1`: `missing_mapping_key: 'homochiral_from_crystal'` — the DFT cross-check document names that conformer differently from the rest of the program. Fixed with an explicit key map and re-run as v2 (`job_0495715887e9405d9bab7496f3301cfe`). |
| `job_88cb873b57e3429ab887e23faf41b496` (predecessor submission key `final-report-tables-v2`) | rejected at submission: `submission_conflict — submission_key already belongs to a different request`; re-submitted under `final-report-tables-v3`. |
| `job_fb7be385e2d24f7dac56b300e56dcef7`, `job_4baf947f60444dd6b4f887202e830fb2`, `job_9afcfb3fd2324914b70d1cf37f5d0a28` | the final builds of `report/results.json`; all succeeded (each re-run followed an edit to the builder or to the readable report). |
| `job_0ef70b9ba0004ca78c55f615ba3d0e78` and the subsequent verification re-runs (`job_55a417a8899841af9c1ca441eb4fc98a`, `job_94f9f3cf1a3a49d7885007871ae2dc6f`, `job_3d5b09beaa50475db8958a6a4a156f2d`, `job_67b61362a09946c897da6fe621c51fd3`, `job_9f243ea17e6544f8b8c6ec43b076a32e`, `job_619235ba084f4448a06a80752ca2e825`) | the final verification runs; all succeeded. The later ones were needed because the artifact index grew from 57 to 91 entries, so every indexed artifact had to be re-staged to prove its path resolves. |
| `job_422989131f7f4e47b4a63087bac4f3e5` | `final DFT cross-check with all three relaxations`: the DFT record did not yet contain the fourth relaxation; superseded by the four-relaxation run. |
| `job_5eb2de2bffe9409799c55119616fbc69` | `job-census-v1`: `TypeError: 'int' object is not iterable` while totalling the programmable-layer states; fixed by summing the per-state counters explicitly and re-run as v2 and v3, which both succeed. |

Error logs for all of these remain under `outputs/execution_jobs/<job_id>/stderr.log`.

---

## 10. Where the artifacts are

- Assembled numerical tables: `outputs/analysis/final_report_tables.json`
- Crystallographic analysis, candidates, contacts: `outputs/analysis/crystal_analysis.json`, `outputs/analysis/candidate_manifest.json`
- Identity / chirality tests: `outputs/analysis/chirality_crystal_tests.json`
- Cell-level enantiomer census: `outputs/analysis/crystal_enantiomer_census.json`
- Energetics and thermochemistry: `outputs/analysis/final_energy_summary.json`, `outputs/analysis/preference_decomposition.json`, `outputs/thermo/thermo_*.json`, `outputs/energies/*.json`
- DFT cross-check and descriptors: `outputs/analysis/dft_crosscheck.json`, `outputs/analysis/dft_relaxation_check.json`, `outputs/analysis/dft_crosscheck_final.json` (all four relaxations)
- Cross-level conformational analysis: `outputs/analysis/cross_level_conformer_analysis.json` (twelve structures, one torsion convention, relaxation paths)
- Execution provenance census: `outputs/analysis/job_census.json` (every job and batch status record, with the failed and rejected attempts listed)
- Geometries: `outputs/structures/*.xyz` (as recovered), `outputs/structures_opt/opt_*.xyz` (GFN2), `outputs/structures_opt/orca_opt_*.xyz` (DFT), `outputs/structures_opt/dftmin_*.xyz` (DFT minima as used for the cross-level re-check), `outputs/structures_opt/gfn2reopt_*.xyz` (GFN2 re-optimisations from the DFT minima)
- Agent programs: `code/analyze_crystal_and_build_candidates.py`, `code/analyze_optimized_candidates.py`, `code/chirality_identity_tests.py`, `code/decompose_preference.py`, `code/census_crystal_enantiomers.py`, `code/check_dft_relaxation.py`, `code/dft_crosscheck.py`, `code/dft_crosscheck_final.py`, `code/cross_level_conformer_analysis.py`, `code/final_report_tables.py`, `code/summarize_candidate_energetics.py`, `code/build_submission_results.py`, `code/verify_deliverables.py`, `code/job_census.py`
- Native inputs, outputs and logs: `outputs/execution_jobs/<job_id>/` (unmodified), including the four ORCA `job.out` files and the four ORCA `job_trj.xyz` relaxation trajectories used in §3.2

The complete artifact index is in `report/results.json` under `reproducibility.artifact_index`.
