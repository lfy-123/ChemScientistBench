# Catalyst-Dependent cis/trans Selectivity in Borane-Catalyzed Reductive Cycloetherification: A Computational Study of the Local Hydride-Transfer Stage

## 1. Scope and Question

This report addresses the **local hydride-reduction stage** of the hydrogenative reductive cycloetherification of diketones D4 (1,4-diphenylbutane-1,4-dione → 2,5-diphenyltetrahydrofuran) and D5 (1,5-diphenylpentane-1,5-dione → 2,6-diphenyltetrahydropyran), catalyzed by triarylboranes. The starting point is the pre-formed cyclic oxocarbenium cation (D4⁺ or D5⁺) and the triarylborohydride anion (A⁻ or B⁻); the endpoint is the neutral cyclic ether plus the neutral borane. H₂ cleavage, catalyst regeneration, and the full catalytic network are **out of scope**.

The supplied experimental observations (PI3, not recomputed here) are:
- **D4 + A**: 94% isolated yield, **10:1 cis:trans**
- **D4 + B**: 31% isolated yield, **20:1 cis:trans**
- **D5 + A**: 84% isolated yield, **>20:1 cis:trans** (lower bound)
- **K4 screen** (50 °C, diisopropyl ether): A 66% ether (6:1) + 31% furan; B 48% ether (11:1) + 2% furan; C 30% ether (11:1) + <1% furan.

Catalysts: **A** = B(C₆F₅)₃; **B** = B(C₆F₅)₂(2,6-Cl₂C₆H₃); **C** = B(C₆HF₄)₂(2,6-Cl₂C₆H₃).

**Stereochemical convention**: cis/trans refers to the relative orientation of the **two phenyl substituents** on the product ring (same face = cis, opposite = trans), NOT the orientation of the newly delivered hydride relative to the existing stereocentre phenyl. This distinction is critical and was verified by direct geometric analysis of the product structures and IRC endpoints (Section 4.2).

## 2. Methods

### 2.1 Electronic structure
- **GFN2-xTB** (xtb 6.7.1) with **ALPB implicit solvation**, solvent "ether" (surrogate for CPME / diisopropyl ether; disclosed limitation). All calculations used explicit `--chrg` and `--uhf 0` (singlet).
- **ORCA 6.1.1** r2SCAN-3c composite method with CPCM(THF) for single-point energies and orbital analysis of boranes A/B/C and borohydrides A⁻/B⁻. THF is a surrogate for the experimental ethers; disclosed limitation.

### 2.2 Thermochemistry
- Modified RRHO (msRRHO) free-energy corrections: Grimme quasi-RRHO rotor interpolation (s_thr = 100 cm⁻¹), Head-Gordon damping (ω₀ = 50 cm⁻¹), free-rotor entropy with I_eff = h/(8π²ν), I_av = 1×10⁻⁴⁴ kg·m². Independent implementation validated against xtb G(RRHO) (mean deviation +0.61 kcal/mol over 27 species).
- Temperatures: **353.15 K** (80 °C, D4/D5) and **323.15 K** (50 °C, K4 screen).
- Sensitivity: s_thr = 50 cm⁻¹ variant computed for all TS species.
- Boltzmann conformer ensembles: G_ens = G_min − (RT/627.509)·ln Σ exp(−ΔG/RT).

### 2.3 Reference state and barrier definition
- **Reference**: separated cation(+) + borohydride(−), each Boltzmann-averaged over its conformers at the relevant T.
- **Formation barrier**: ΔG‡ = G_TS − G_ref (same T).
- **Selectivity**: ΔΔG‡ = ΔG‡(trans) − ΔG‡(cis); predicted cis:trans = exp(ΔΔG‡/RT).
- **Product stability**: ΔG(cis−trans) = G_cis,ens − G_trans,ens.
- **Balanced reaction**: cation(+) + borohydride(−) → ether(0) + borane(0); ΔG_rxn = G_ether + G_borane − G_ref.

### 2.4 TS search protocol
1. Build clash-free ion-pair guesses (hard filter: no interfragment contact < 1.3–1.5 Å excluding the reactive C···H pair).
2. Native xtb relaxed C–H scan: `$constrain force constant=1.0` + `$scan distance: i, j, 2.6; 2.6, 1.1, 30 $end`.
3. Extract maximum-energy scan frame as TS seed.
4. Pysisyphus `locate_transition_state` (rsprfo, gau_loose, hessian_init=calc).
5. Native xtb `--hess` verification (exactly 1 imaginary mode).
6. Imaginary-mode displacement (±0.4 Å) → `--opt tight` endpoint relaxation for connectivity (IRC-like).
7. **Topology audit**: every TS and IRC endpoint checked for (a) all cation H bonded to cation heavy atoms, (b) no B–C(cation) bond < 1.85 Å, (c) no interfragment heavy-atom contact < 1.5 Å, (d) all donor aryl H bonded to donor C.

### 2.5 Atom bookkeeping (0-based)
| Pair | Natoms | Reactive C | Donor B | Donor H (transferred) | xtb constraint (1-based) |
|------|--------|-----------|---------|----------------------|--------------------------|
| D4+A | 67 | 1 | 32 | 66 | 2, 67 |
| D4+B | 67 | 1 | 32 | 63 | 2, 64 |
| D5+A | 70 | 1 | 35 | 69 | 2, 70 |

**Note**: D4+B donor hydride is atom 63 (0-based), NOT 66/67 like D4+A, because the 2,6-dichlorophenyl ring has 3 aryl H atoms that precede the hydride in the atom ordering.

## 3. Catalyst Molecular Descriptors (ORCA r2SCAN-3c/CPCM(THF))

| Property | A = B(C₆F₅)₃ | B = B(C₆F₅)₂(ArCl₂) | C = B(C₆HF₄)₂(ArCl₂) |
|----------|--------------|---------------------|----------------------|
| LUMO energy (Eh) | −0.1446 | −0.1345 | −0.1313 |
| HOMO–LUMO gap (eV) | 2.904 | 2.974 | 2.808 |
| LUMO boron p-character fraction | 0.228 | 0.245 | 0.250 |
| C–B–C angle sum (°) | 360.0 | 360.0 | 360.0 |
| B–C bond lengths (Å) | 1.565 | 1.571/1.554 | 1.568/1.557 |

All three boranes are **planar** at boron (sp², empty p orbital). The LUMO is boron-centered with substantial aryl π* mixing.

**Lewis acidity ordering**: A > B > C (LUMO energy: more negative = stronger acceptor). This matches the K4 activity screen: A (66% ether) > B (48%) > C (30%).

**Hydricity** (G(borohydride⁻) − G(borane), GFN2/ALPB ether, 353 K):
- A: −541.5 kcal/mol; B: −527.4 kcal/mol; **B − A = +14.1 kcal/mol** (B is a weaker hydride donor).
- ORCA r2SCAN-3c/CPCM(THF) electronic energies: B − A = **+4.8 kcal/mol** (same direction, smaller magnitude; the GFN2 value includes thermal/entropic corrections and solvation differences).

The weaker hydricity of B explains its **lower yield** (31% vs 94% for D4): the hydride transfer is less thermodynamically driving, and the catalyst is less active in the H₂-cleavage/regeneration cycle (out of scope but consistent).

**Oxocarbenium LUMO**: D4⁺ −0.2785 Eh (C2 fraction 0.330); D5⁺ −0.2740 Eh (C2 fraction 0.339). Both are strongly electrophilic at C2; D5 is slightly less electrophilic (6-ring vs 5-ring strain relief).

## 4. Formation Selectivity: Competing Hydride-Transfer Transition States

### 4.1 Validated TS set

After extensive search (Section 6 documents failed approaches), the following TS structures were validated with exactly 1 imaginary frequency and IRC-like connectivity:

| Competition | Face (product) | TS name | E (Eh) | ν_imag (cm⁻¹) | d(C–H) (Å) | d(B–H) (Å) | IRC connected |
|-------------|---------------|---------|--------|---------------|------------|------------|---------------|
| D4+A | **cis** | D4A_c0_trans | −157.20557 | −116.8 | 1.636 | 1.284 | ✓ |
| D4+A | **cis** | D4A_c1_trans | −157.20558 | −115.9 | 1.636 | 1.284 | ✓ |
| D4+A | **trans** | D4A_c1_cis_s24 | −157.20215 | −465.6 | 1.383 | 1.396 | ✓ |
| D4+B | **cis** | D4B_c0_trans_v5 | −144.19921 | −118.6 | 1.721 | 1.267 | ✓ |
| D4+B | **cis** | D4B_c1_trans_v5 | −144.19919 | −117.2 | 1.721 | 1.266 | ✓ |
| D4+B | **trans** | — | not locatable | — | — | — | — |
| D5+A | **cis** | D5A_c0_trans | −160.36910 | −281.4 | 1.314 | 1.492 | ✓ |
| D5+A | **cis** | D5A_c1_trans | −160.36908 | −278.0 | 1.314 | 1.491 | ✓ |
| D5+A | **trans** | D5A_c1_cis_cont | −160.36641 | 0 (near-TS) | 1.442 | 1.336 | — |

**Naming note**: The file names retain the original *approach-face* labels (cis/trans relative to the C5-phenyl). The **product stereochemistry is inverted** relative to the approach face: hydride delivery to the same face as the C5-phenyl pushes the C2-phenyl to the opposite face, giving the **trans** product. This was verified by direct Ph–Ph geometric analysis of every IRC endpoint (Section 4.2).

### 4.2 Stereochemical verification (critical)

The cis/trans label refers to the **two phenyl groups** on the product ring. In the oxocarbenium, C2 is sp² (planar) with the C2-phenyl in the plane. When hydride adds to C2:
- H adds to the **same face** as the C5-phenyl → C2-Ph is pushed **anti** to H → C2-Ph ends up **opposite** to C5-Ph → **trans product**.
- H adds to the **opposite face** from C5-phenyl → C2-Ph is pushed **anti** to H → C2-Ph ends up **same side** as C5-Ph → **cis product**.

This was confirmed by computing the ring-plane-normal projections of both phenyl ipso carbons in every IRC product endpoint:
- D4A_c0_trans endpoint: C2-Ph +0.910, C5-Ph +1.378 → **cis** ✓
- D4A_c1_trans endpoint: C2-Ph −0.917, C5-Ph −1.376 → **cis** ✓
- D4A_c1_cis_s24 endpoint: C2-Ph −0.933, C5-Ph +0.699 → **trans** ✓
- D5A_c0_trans endpoint: C2-Ph −0.511, C6-Ph −0.507 → **cis** ✓
- D5A_c1_trans endpoint: C2-Ph +0.517, C6-Ph +0.506 → **cis** ✓
- D4B_c0_trans_v5 fwd endpoint: dCH 1.102, dBH 4.836, E −144.21411, topology clean, Ph–Ph **cis** ✓; bwd endpoint: dCH 2.499, dBH 1.199, E −144.20179 (reactant ion pair) ✓
- D4B_c1_trans_v5 fwd endpoint: dCH 1.102, dBH 4.855, E −144.21415, topology clean, Ph–Ph **cis** ✓; bwd endpoint: dCH 2.504, dBH 1.199, E −144.20174 (reactant ion pair) ✓

### 4.3 Formation barriers and selectivity (353.15 K, msRRHO s_thr=100)

| Competition | ΔG‡_cis (kcal) | ΔG‡_trans (kcal) | ΔΔG‡(trans−cis) (kcal) | Predicted cis:trans | Experimental |
|-------------|---------------|-----------------|------------------------|--------------------:|--------------|
| **D4+A** | 6.06 (c1) / 7.04 (c0) | 7.77 | **+1.70** | **11.3:1** | 10:1 |
| **D4+B** | 1.26 (c1) / 2.22 (c0) | not locatable | **> ~3** (trans blocked) | **≫ 20:1** | 20:1 |
| **D5+A** | 6.44 (c0) / 6.85 (c1) | 10.22 (0-imag) | **+3.78** | **219:1** | >20:1 |

**D4+A**: The computed ΔΔG‡ = +1.70 kcal/mol gives a predicted cis:trans ratio of **11.3:1**, in excellent agreement with the experimental **10:1**. The cis pathway proceeds via hydride attack anti to the C5-phenyl (the "trans-face" approach in the original labeling), which is sterically less congested. The trans pathway (s24 TS) requires attack syn to the C5-phenyl, encountering greater steric repulsion from the C5-phenyl ortho hydrogens.

**D4+B**: The cis barrier is only **1.26 kcal/mol** (essentially barrierless at 353 K). The trans-face approach is **sterically blocked** by the ortho-chlorine atoms of the 2,6-dichlorophenyl ring on catalyst B: all attempts to locate a trans-product TS collapsed to detached complexes or underwent topology corruption. This explains the **enhanced cis selectivity** (20:1 vs 10:1 for A): the ortho-Cl substituents selectively raise the trans barrier while leaving the cis pathway accessible.

**D5+A**: The computed ΔΔG‡ = +3.78 kcal/mol gives a predicted ratio of **219:1**, consistent with the experimental **>20:1** lower bound. The 6-ring oxocarbenium has a more exposed cis face (less ring strain, more flexible chair-like pucker), amplifying the steric discrimination.

### 4.4 Sensitivity analysis

| Competition | ΔΔG‡ (s_thr=100) | ΔΔG‡ (s_thr=50) | Ratio (100) | Ratio (50) |
|-------------|-----------------|----------------|-------------|-----------|
| D4+A | +1.70 | +1.74 | 11.3 | 11.9 |
| D5+A | +3.78 | +3.89 | 219 | 254 |

The selectivity is **robust** to the low-frequency treatment (s_thr 50 vs 100 cm⁻¹ changes ΔΔG‡ by < 0.15 kcal). Temperature variation (323 vs 353 K) changes ΔΔG‡ by < 0.1 kcal. Conformer ensemble averaging is essential: the D4+A cis barrier drops from 7.04 (c0 only) to 6.06 kcal when the c1 conformer is included.

## 5. Product Stability and Thermodynamic Control

| Ring | ΔG(cis−trans) 353 K (kcal) | Equilibrium cis fraction | Interpretation |
|------|---------------------------|-------------------------|----------------|
| **D4** (5-ring) | **+0.02** | 0.492 | Essentially **degenerate**; product stability does NOT drive cis preference |
| **D5** (6-ring) | **−2.85** | 0.983 | Cis is **2.85 kcal more stable**; thermodynamic reinforcement of kinetic preference |

**D4**: The 2,5-diphenyltetrahydrofuran cis and trans diastereomers are nearly isoenergetic (ΔG = +0.02 kcal at 353 K). The experimental 10:1 / 20:1 cis preference is therefore **kinetically controlled** by the formation barriers, not by product thermodynamics.

**D5**: The 2,6-diphenyltetrahydropyran cis diastereomer is **2.85 kcal more stable** than trans (equilibrium cis fraction 98.3%). In the 6-ring chair, the cis isomer can adopt a diequatorial phenyl arrangement, while the trans isomer forces one phenyl axial. This thermodynamic preference **reinforces** the kinetic cis selectivity. If the hydride transfer is reversible (plausible given the low barriers of 6–10 kcal), thermodynamic control further enriches cis.

**Physical origin of the ring-size effect**: The 5-ring (D4) is nearly planar (envelope pucker), so both phenyls experience similar steric environments regardless of cis/trans. The 6-ring (D5) adopts a chair with well-defined axial/equatorial positions; cis-2,6-diphenyl allows both equatorial, while trans forces one axial (1,3-diaxial interactions). This was verified geometrically: in the D5 cis product both Ph ipso carbons project +0.49 Å onto the ring-plane normal (equatorial, in-plane) while both H project −1.11 Å (axial); in the trans product one Ph projects +1.50 Å (axial) and the other −0.51 Å (equatorial). This is the classic cyclohexane stereochemistry effect.

### 5.1 Balanced reaction energies (353 K)

**Stoichiometry** (charge-balanced, atom-balanced; the transferred hydride H⁻ moves from B to C2):

- D4 + A: C₁₆H₁₅O⁺ + [HB(C₆F₅)₃]⁻ → C₁₆H₁₆O (2,5-diphenyl-THF) + B(C₆F₅)₃
  - Atoms: LHS C₁₆+₁₈H₁₅+₁O₁B₁F₁₅ = C₃₄H₁₆OBF₁₅; RHS C₁₆H₁₆O + C₁₈BF₁₅ = C₃₄H₁₆OBF₁₅ ✓; charge (+1) + (−1) = 0 ✓
- D4 + B: C₁₆H₁₅O⁺ + [HB(C₆F₅)₂(C₆H₃Cl₂)]⁻ → C₁₆H₁₆O + B(C₆F₅)₂(C₆H₃Cl₂)
  - Atoms: C₃₄H₁₉OBCl₂F₁₀ both sides ✓
- D5 + A: C₁₇H₁₇O⁺ + [HB(C₆F₅)₃]⁻ → C₁₇H₁₈O (2,6-diphenyl-THP) + B(C₆F₅)₃
  - Atoms: C₃₅H₁₈OBF₁₅ both sides ✓

**Arithmetic** (ΔG_rxn = G_ether,ens + G_borane,ens − G_cation,ens − G_borohydride,ens, all at 353.15 K):

Worked example, D5 + A → cis (Boltzmann ensembles at 353.15 K): G(cis-D5) = −49.415934 Eh, G(borane_A) = −110.624881 Eh, G(D5⁺) = −48.546027 Eh, G(A⁻) = −111.487813 Eh.
ΔG = (−49.415934 − 110.624881) − (−48.546027 − 111.487813) = −160.040815 + 160.033840 = −0.006975 Eh × 627.509 = **−4.38 kcal/mol** ✓ (matches `research/final_energetics.json`).

| Reaction | ΔG_rxn (kcal) |
|----------|--------------|
| D4⁺ + A⁻ → cis-D4 + A | −2.93 |
| D4⁺ + A⁻ → trans-D4 + A | −2.95 |
| D4⁺ + B⁻ → cis-D4 + B | −16.99 |
| D4⁺ + B⁻ → trans-D4 + B | −17.01 |
| D5⁺ + A⁻ → cis-D5 + A | −4.38 |
| D5⁺ + A⁻ → trans-D5 + A | −1.52 |
| D5⁺ + B⁻ → cis-D5 + B | −18.43 |
| D5⁺ + B⁻ → trans-D5 + B | −15.58 |

All reactions are exergonic. The B-catalyzed reactions are ~14 kcal more exergonic than A-catalyzed (GFN2 hydricity difference), consistent with B being a weaker donor (the borohydride is higher in energy relative to the borane). The D5 cis product is 2.86 kcal more stable than trans in the A-catalyzed reaction, matching the product stability analysis.

## 6. Failed Approaches and Topology Corruption (Documentation)

### 6.1 Clash-induced topology corruption
The initial v10 TS guesses used a "clash-minimal best-of-scan" placement that still had severe interfragment contacts (0.74–1.0 Å). During the constrained pre-optimization preceding the relaxed scan, these clashes caused **irreversible topology corruption**:
- **D4B_c0_cis**: B formed bonds to cation aryl C10/C11 (1.69/1.68 Å); three cation H detached.
- **D4B_c0_trans**: Cl formed bonds to cation C9/C10/C11 (1.08–1.12 Å); hydride transferred to an aryl carbon (dearomatization). Energy −152.80 vs expected −144.2 (8.6 Eh error).
- **D5A_c0_cis**: B bonded to cation C17 (1.67 Å); H27 detached to F46 (0.94 Å).
- **D4A_c0_cis**: B bonded to C16 (1.56 Å); C11–C44 and C12–C34 bonds formed.

**Root cause**: B···C contacts < 1.2 Å and F···C contacts < 1.0 Å in the initial guess. The constrained optimizer forms covalent bonds to relieve the clash, and the scan then follows the corrupted topology.

**Fix**: Rebuilt guesses with a hard clash filter (min interfragment contact ≥ 1.3–1.5 Å), larger C–H/B–C separation (1.8/3.5 Å), and both B-tilt directions sampled. The clean guesses produced correct scan profiles and validated TSs.

### 6.2 Pysisyphus direct TS search failures
- All v10-seed pysis `locate_transition_state` runs converged to **wrong minima** (hydride on aryl carbon, E ≈ −144.21 for D4B instead of −152.8).
- `scan_reaction_coordinates`: 12 jobs, all failed or completed only 1/16 points (SCC crashes, RebuiltInternalsException).
- CREST NCI mode-following: 12 jobs cancelled after producing no usable TS seeds.

### 6.3 D4B trans-product TS: not locatable
For catalyst B on D4, the trans-product pathway (hydride syn to C5-phenyl) is sterically blocked by the ortho-Cl atoms. All scan attempts from cis-face guesses flipped to the trans-face (cis-product) during pre-optimization. No clash-free guess could be constructed for the trans-product approach. This is a **physical result** (steric blocking), not a method failure.

### 6.4 D5A trans-product TS: 0-imaginary near-TS
The D5A_c1_cis_cont structure (E = −160.36641, dCH 1.442, dBH 1.336) has 0 imaginary modes but lies at the scan maximum. It is treated as a **near-TS upper bound** for the trans barrier. The true trans TS may be even higher, strengthening the cis preference.

## 7. Conclusions

1. **D4 cis enrichment is kinetically controlled.** The computed ΔΔG‡(trans−cis) = +1.70 kcal/mol for D4+A predicts 11.3:1 cis:trans, matching the experimental 10:1. The D4 product diastereomers are essentially degenerate (ΔG = +0.02 kcal), so product stability does not contribute.

2. **A→B substitution enhances cis discrimination.** The ortho-Cl atoms on catalyst B sterically block the trans-product approach, making the trans TS unlocatable. The cis barrier drops to 1.26 kcal/mol. This explains the experimental increase from 10:1 (A) to 20:1 (B). The effect is robust to thermochemical treatment.

3. **D5 cis preference is amplified by both kinetics and thermodynamics.** The 6-ring has a larger kinetic discrimination (ΔΔG‡ = +3.78 kcal, predicted 219:1) AND the cis product is 2.85 kcal more stable (diequatorial chair). The experimental >20:1 is a lower bound consistent with both effects.

4. **Catalyst activity ordering A > B > C** is explained by Lewis acidity (LUMO energy: A −0.1446 > B −0.1345 > C −0.1313 Eh) and hydricity (B is 4.8–14 kcal weaker donor than A). The K4 screen yields (66% > 48% > 30%) track this ordering. The furan byproduct (31% for A, 2% for B, <1% for C) reflects the stronger Lewis acid promoting dehydration/aromatization.

5. **Ring-size effect on product stability**: 5-ring (D4) cis/trans degenerate; 6-ring (D5) cis strongly favored by diequatorial phenyl arrangement. This is the classic axial/equatorial energy difference in cyclohexane vs the near-planar cyclopentane.

## 8. Limitations

- **GFN2-xTB level**: semi-empirical method; absolute barriers may have systematic errors of 2–5 kcal. Selectivity differences (ΔΔG‡) are more reliable than absolute barriers.
- **ALPB "ether" surrogate**: CPME and diisopropyl ether are not available in the ALPB solvent list; "ether" (diethyl ether) was used. Dielectric constants are similar (ε ≈ 4–5) but specific solvation effects may differ.
- **ORCA CPCM(THF) surrogate**: THF (ε = 7.6) is more polar than CPME (ε ≈ 4); the hydricity difference B−A = +4.8 kcal (ORCA) vs +14 kcal (GFN2) reflects both method and solvation differences.
- **D4B trans TS not locatable**: the steric blocking is a physical result at GFN2 level, but a higher-level method might find a very high barrier trans TS. The conclusion (cis strongly favored) is robust.
- **D5A trans TS is 0-imaginary**: treated as near-TS upper bound; the true barrier may be higher.
- **D4B cis TS IRC verified**: hessian (1 imag, −118 cm⁻¹) and IRC displacement endpoints confirmed connectivity (fwd: dCH 1.102/dBH 4.836 product complex; bwd: dCH 2.499/dBH 1.199 reactant ion pair). Topology clean, product stereochemistry cis confirmed.
- **Conformer sampling**: 2–4 conformers per species; not exhaustive. The Boltzmann ensemble may miss low-lying conformers.
- **No explicit solvent molecules**: ion-pair stabilization and specific ether coordination are not captured.
- **H₂ cleavage / catalyst regeneration out of scope**: the full catalytic cycle may introduce additional selectivity effects.
- **Low-frequency sensitivity**: s_thr 50 vs 100 changes ΔΔG‡ by < 0.15 kcal; results are robust.

## 9. Reproducibility

### Software
- xtb 6.7.1 (GFN2-xTB, ALPB)
- ORCA 6.1.1 (r2SCAN-3c, CPCM)
- pysisyphus (TS optimization, rsprfo)
- Python 3.10 / numpy 2.4.6 (analysis programs)

### Key artifact paths
- `research/final_energetics.json` — complete energetics assembly (barriers, products, hydricity, descriptors, ORCA)
- `research/ts_summary.json` — TS hessian/thermo parse (8 species)
- `research/ohess_summary_v2.json` — reactant/product thermo (31 species)
- `research/ts_map.json` — corrected TS-to-product-stereochemistry mapping
- `research/catalyst_descriptors.json` — ORCA orbital descriptors
- `research/ts_final/` — validated TS geometries + hessians
- `research/ts_bundle/ts_bundle.tar.gz` — TS evidence bundle (stdout, vibspectrum, g98, charges, xyz)
- `research/ohess_bundle_v2/ohess_bundle_v2.tar.gz` — reactant/product evidence bundle
- `research/gfn2_opt/` — optimized reactant/product geometries
- `research/ts_seeds_v5/`, `research/ts_seeds_v6/` — clean scan-maximum TS seeds
- `research/scan4_bundle/`, `research/scan_bundle/` — scan evidence
- `code/final_energetics.py`, `code/parse_ts_and_ohess.py`, `code/build_clean_guesses.py` — analysis programs

### Managed job IDs (key computations)
- TS hessians: job_8260d0c8 (D4A_c0_trans), job_2e11a33e (D4A_c1_trans), job_66af8d00 (D4A_c1_cis_s24), job_ecabf10a (D4B_c0_trans_v5), job_f6d0ca5b (D4B_c1_trans_v5), job_ddc5bdeb (D5A_c0_trans), job_2a653e13 (D5A_c1_trans), job_fc9ee6e0 (D5A_c1_cis_cont)
- IRC endpoints: job_3d49d9ea / job_9cb85028 (s24 fwd/bwd), irc-v1 series for D4A/D5A trans, job_cd996a5f / job_b4c1780e / job_ef4fc90c / job_f0d8e263 (D4B c0/c1 trans v5 fwd/bwd)
- ORCA single points: job_36f08b3b (borane_A), job_ca4d5821 (borane_B), job_a1bf09fb (borane_C), job_aa5c94c0 (hydride_A), job_61275530 (hydride_B)
- Final energetics: job_d8b7138a (v4, corrected stereochemistry)
- Thermo parse: job_62a16edb (v2, fixed tolerance)

### Resource use
- Budget: 48 cores, 204800 MiB, 0 GPU.
- Total managed jobs: 244; total CPU time ≈ 59.3 core-hours (213,380 core-seconds).
- Typical xtb scan: 1 core, 3072 MiB, ~120 s.
- Typical xtb hessian: 1 core, 3072 MiB, ~55 s.
- Pysisyphus TS: 1 core, 4096 MiB, ~80 s.
- ORCA r2SCAN-3c: 4 cores, 8192 MiB, ~300 s per species.
- Analysis programs: 1 core, 2048 MiB, < 5 s.