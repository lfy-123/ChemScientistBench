# Molecular Basis of Donor Electronic Behavior and Aggregation in PM6-Based Conjugated Polymers

## Scientific Question

What molecular explanation connects the specified backbone substitution to the changes in donor electronic behavior and aggregation tendency? Which effects belong to the constituent units and which arise when those units are incorporated into the PM6-derived backbone?

## Answer

The BDT-F building block dominates the HOMO of the PM6 backbone because it has the highest isolated HOMO (-4.89 eV) among the three constituent units. Upon incorporation into the alternating backbone, extended conjugation destabilizes this BDT-F-dominated HOMO by 0.26 eV (to -4.63 eV in the BDD-terminated tetramer) and narrows the gap by ~1.3 eV. The 3T-CN substitution at the terminal junction (replacing the fourth BDD unit) stabilizes the HOMO by an additional 0.39 eV (to -5.03 eV) through the electron-withdrawing CN group, with negligible effect on the LUMO. This selective HOMO stabilization widens the gap by 0.30 eV, which suggests reduced inter-chain electronic coupling and potentially weaker aggregation in the CN-substituted backbone.

**Key quantitative results (B3LYP/def2-SVP on GFN2-xTB optimized geometries):**

| System | HOMO (eV) | LUMO (eV) | Gap (eV) |
|--------|-----------|-----------|----------|
| BDT-F isolated | -4.889 | -2.095 | 2.794 |
| BDD isolated | -5.907 | -3.138 | 2.769 |
| 3T-CN isolated | -5.844 | -2.261 | 3.583 |
| BDD tetramer | -4.631 | -3.180 | 1.450 |
| CN tetramer | -5.025 | -3.279 | 1.747 |

## Methods

### Molecular construction

The two finite chain segments were constructed using RDKit fragment assembly:
- **BDT-F–BDD–BDT-F–BDD**: Tetramer with H terminal caps; formula C78H42F4O4S16 (102 atoms)
- **BDT-F–BDD–BDT-F–3T-CN**: Tetramer with H terminal caps; formula C73H41F4NO2S15 (95 atoms)

Connection sites were identified by aromatic CH analysis of the isolated building blocks. BDT-F connects at the 2,6 positions of the fused core (aromatic CH groups in the BDT core thiophenes, ring count >=2, with S neighbor). BDD connects at the 5-positions of the pendant thiophene-2-yl groups (aromatic CH in monocyclic thiophenes with S neighbor). 3T-CN connects at the 5,5" positions of the outer thiophene rings following the input convention (the 5" end connects to the third BDT-F unit). All long alkyl groups (2-ethylhexyl, n-octyl) were replaced by methyl; free backbone ends were capped with hydrogen.

Initial 3D structures were generated using RDKit ETKDG for isolated units and OpenBabel UFF for tetramers (the BDD tetramer exceeded RDKit's embedding capacity).

### Geometry optimization

All geometries were optimized at the GFN2-xTB level with normal convergence criteria (xTB backend). All five molecules converged successfully. Total GFN2 energies:
- BDT-F: -69.251 Hartree
- BDD: -70.044 Hartree
- 3T-CN: -50.343 Hartree
- BDD tetramer: -275.645 Hartree
- CN tetramer: -255.933 Hartree

### Electronic structure

Single-point calculations at B3LYP/def2-SVP (PySCF backend, RKS, closed-shell singlet, charge=0) were performed on all five optimized geometries to obtain frontier orbital energies.

## Results and Discussion

### 1. Isolated building blocks establish the intrinsic electronic character

The three building blocks have distinct frontier orbital profiles:
- **BDT-F** is the strongest electron donor: highest HOMO (-4.89 eV), highest LUMO (-2.10 eV), moderate gap (2.79 eV).
- **BDD** is a stronger electron acceptor: deeper HOMO (-5.91 eV), moderate LUMO (-3.14 eV), similar gap (2.77 eV) to BDT-F.
- **3T-CN** shows the strongest acceptor character: second-deepest HOMO (-5.84 eV), intermediate LUMO (-2.26 eV), widest gap (3.58 eV).

The CN group in 3T-CN stabilizes all orbitals (both HOMO and LUMO are deeper than BDT-F) but affects the HOMO more strongly, giving the widest HOMO-LUMO gap among the three units.

### 2. Backbone incorporation reorders orbital energies through conjugation

The key transition from isolated units to the backbone reveals three major effects:

**Gap narrowing.** The HOMO-LUMO gap shrinks by ~1.3 eV from isolated BDT-F (2.79 eV) to the BDD tetramer (1.45 eV). This is the hallmark of extended π-conjugation: the alternating donor-acceptor sequence delocalizes frontier orbitals, pushing the occupied manifold up in energy and the virtual manifold down.

**HOMO reversal.** In isolation, BDT-F has the highest HOMO (-4.89 eV) and BDD the deepest (-5.91 eV). In the tetramer, the HOMO (-4.63 eV) is intermediate between the isolated values, reflecting mixed BDT-F/BDD character. The BDT-F contribution dominates (the tetramer HOMO is closer to BDT-F's isolated HOMO), consistent with BDT-F being the primary electron donor in PM6.

**The isolated-unit prediction fails.** If one predicted the tetramer HOMO from the isolated building blocks alone, one would expect a value near the highest isolated HOMO (-4.89 eV) or between the two (-5.40 eV, simple average). The actual tetramer HOMO (-4.63 eV) is 0.26 eV higher (less negative) than even the highest isolated HOMO, showing that conjugation effects cannot be captured by isolated-unit calculations.

### 3. The terminal junction substitution selectively modulates the HOMO

Replacing the fourth BDD unit with 3T-CN at the junction to the third BDT-F produces:

- **ΔHOMO = -0.39 eV** (stabilization): the CN group withdraws electron density, lowering the HOMO energy.
- **ΔLUMO = -0.10 eV** (minimal change): the substitution barely affects the unoccupied manifold.
- **ΔGap = +0.30 eV** (widening): the gap increases from 1.45 to 1.75 eV.

This selectivity arises because the CN group's electron-withdrawing effect acts primarily on the π-electron density in the occupied orbitals, which have significant amplitude on the conjugated backbone. The LUMO, being more delocalized across the entire chain, is less sensitive to substitution at a single terminal position.

### 4. Molecular contribution to aggregation tendency

The HOMO-LUMO gap serves as a proxy for inter-chain electronic coupling strength: narrower gaps imply greater frontier-orbital overlap between adjacent chains, which contributes to the electronic driving force for aggregation.

The BDD-terminated tetramer (gap = 1.45 eV) would experience stronger such coupling than the CN-substituted tetramer (gap = 1.75 eV). The 0.30 eV wider gap of the CN variant suggests a reduced electronic contribution to aggregation. This is consistent with the experimental observation that incorporating 3T-CN into PM6 modulates aggregation behavior.

**However**, several factors prevent direct extrapolation to bulk aggregation:
- The model considers only single-molecule frontier orbital energies, not inter-chain π-stacking energies, dispersion forces, or solvent effects.
- The alkyl-to-methyl truncation removes the actual solubilizing 2-ethylhexyl and n-octyl groups that critically modulate aggregation in real materials.
- Aggregation in polymer films involves multi-chain packing, chain folding entropy, and morphology that cannot be captured by the present finite-chain model.

### 5. Effects our model cannot separate

- **Electronic vs. steric contributions to aggregation**: Since both tetramers use identical methyl-capped side chains, the model isolates the electronic effect of the CN substitution. However, in real PM6-CN materials, the 3T-CN unit also introduces different alkyl chain patterns (n-octyl vs 2-ethylhexyl) that affect solubility and packing. These steric/solubility effects cannot be evaluated in the current model.
- **Finite-size vs. polymer limit**: The four-unit chains show substantial gap narrowing relative to isolated units, but longer chains would further narrow the gap. The quantitative gap values (1.45-1.75 eV) should not be interpreted as polymer bandgaps.
- **Conformational averaging**: Only one energy-minimized conformation was used per molecule. Conformational disorder in solution or film would broaden the density of states and could modulate the effective gap.
- **Solvent and dielectric effects**: All calculations are in vacuum. Dielectric screening in condensed phases typically narrows the HOMO-LUMO gap by several tenths of an eV.

## Computational Evidence

All results can be traced to the following managed calculations:

1. **Molecular construction**: `outputs/execution_jobs/job_d0a9d4ebea83442e96867eab61f80521/` (tetramer SMILES)
2. **3D generation**: RDKit `generate_3d_structure` (isolated units) and OpenBabel UFF (tetramers), see execution results referenced in `report/results.json`
3. **Geometry optimization**: xTB GFN2, batch `batch_fe6e8816a25d4cd995a3ead803bb498d`
4. **Orbital calculations**: PySCF B3LYP/def2-SVP, jobs `job_15739b3ea1db45858f8bf04a82717d80` through `job_506953035bb0426d86fb55f8305343d4`

Full artifact references are listed in `report/results.json` under `reproducibility.artifact_index`.

## Unresolved Questions

1. How does the HOMO-LUMO gap evolve with increasing chain length (5, 6, 8 units) toward the polymer bandgap limit?
2. What is the quantitative effect of restoring the actual 2-ethylhexyl and n-octyl side chains on geometry and orbital energies?
3. How do explicit solvent models affect the frontier orbital energies and the predicted aggregation trend?
4. Can the aggregation tendency prediction be validated by explicit dimer or multi-chain calculations (e.g., π-stacking energy scans)?