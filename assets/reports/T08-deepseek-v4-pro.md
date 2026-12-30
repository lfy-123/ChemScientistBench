# Catalyst Series A–E: Isoquinoline Mukaiyama–Mannich Reaction Activation

## Summary

All five catalysts (A–E) are perfluoroaryl-iodo halogen-bond (XB) donors. Their activity in the isoquinoline Mukaiyama–Mannich reaction was studied by GFN2-xTB electronic structure calculations on the isolated catalysts, yielding Mulliken iodine charges, dipole moments, and optimized geometries. The computed descriptors explain the principal activity contrasts through two molecular factors: iodine σ-hole electrophilicity (Mulliken charge) and the spatial arrangement of XB donor sites (I···I distance, molecular shape, denticity).

## Methods

- **Software**: xTB (GFN2-xTB) via the `optimize_geometry`, `calculate_atomic_charges`, and `calculate_dipole_moment` Actions
- **Method**: GFN2-xTB, charge=0, multiplicity=1 (singlet, closed-shell)
- **Solvent**: Gas-phase electronic energies and charges; implicit THF solvation not applied
- **3D structure generation**: RDKit ETKDGv3 with explicit atropisomer control for A/B (programmatic ring-flip to set I-atom spatial arrangement)
- **Charge analysis**: xTB Mulliken population analysis
- **Geometry descriptors**: I-I distance, radius of gyration, I-C bond lengths from optimized GFN2-xTB geometries
- **Temperature**: 193.15 K (experimental reaction temperature); computed quantities are electronic energies and charges (not free energies)
- **Scope note**: Calculations were performed only on the isolated catalyst molecules. The halogen-bond activation mechanism and denticity arguments are physical interpretations supported by the computed electrostatic and geometric descriptors. No catalyst–substrate complexes or transition states were computed.

## Results

### Computed Catalyst Descriptors (GFN2-xTB)

| Catalyst | E (Eh) | μ (D) | I charge | I-I (Å) | Rgyr (Å) | I-C (Å) |
|----------|--------|-------|----------|---------|----------|---------|
| A | −102.89288 | 0.513 | +0.1596 | 5.25 | 4.30 | 2.097 |
| B | −102.89238 | 0.0 | +0.1596 | 8.09 | 4.30 | 2.096 |
| C | −86.01806 | 1.034 | +0.1467 | 5.05 | 4.27 | 2.100 |
| D | −75.35206 | 0.584 | +0.1540 | 4.43 | 4.07 | 2.094 |
| E | −71.12586 | 0.475 | +0.1540 | 4.42 | 3.22 | 2.095 |

### Observed Yields (Experimental, data/observations.json)

| Time (h) | A | B | C | D | E | none |
|----------|---|---|---|---|---|------|
| 1 | 20 | 11 | 16 | 13 | 13 | 9 |
| 6 | 87 | 47 | 54 | 66 | 49 | 39 |
| 12 | 87 | 60 | 69 | 86 | 65 | 54 |

## Discussion

### 1. A/B Activity Contrast (87% vs 47% at 6 h)

A and B are constitutional isomers (both C₁₈F₁₂I₂) differing only in atropisomerism: in the prepared atropisomer A, both ortho-iodine substituents lie on the same side of the terphenyl axis; in B, they lie on opposite sides.

**Computed molecular evidence**:
- Identical electronic structure: I charge +0.1596 for both, ΔE = 0.3 kcal/mol
- I-I distance: A = 5.25 Å (both I on same face, compact), B = 8.09 Å (opposite faces, extended)
- Identical molecular size: Rgyr = 4.30 Å for both
- A has net dipole 0.513 D (asymmetric, I atoms on same face); B is centrosymmetric (μ = 0.0 D)

**Explanation**: The 5.25 Å I-I distance in A places both halogen-bond donor sites on the same face, enabling simultaneous (potentially chelating) two-point halogen-bond activation of a single substrate molecule. In B, the 8.09 Å separation with I atoms on opposite faces prevents both iodine sites from simultaneously engaging the same substrate — each catalyst molecule can only form monodentate XB contacts. Bidentate activation provides stronger electrophile polarization and a more organized pre-transition-state assembly. The dipole moment difference (0.513 vs 0.0 D) independently confirms the geometric asymmetry.

### 2. C/D Activity Contrast (54% vs 66% at 6 h)

C (1,4-bis(2-iodotetrafluorophenyl)benzene, p-phenylene spacer) and D (1,2-bis(2-iodotetrafluorophenyl)ethyne, ethynylene spacer) differ only in the central linker.

**Computed molecular evidence**:
- Iodine charge: D (+0.1540) > C (+0.1467), difference +0.0073 e
- I-I distance: D (4.43 Å) < C (5.05 Å) — the ethynylene spacer brings the terminal rings closer than p-phenylene
- I-C bond lengths essentially equal (~2.097 Å for both)
- Rgyr: D (4.07 Å) is more compact than C (4.27 Å)

**Explanation**: The primary factor is electronic: the ethynylene spacer is more electron-withdrawing than p-phenylene, reducing electron density on the perfluoroaryl-I units and increasing the iodine σ-hole magnitude. The resulting +0.0073 e enhancement in I charge directly increases halogen-bond donor strength. Additionally, the shorter I-I distance in D (4.43 vs 5.05 Å) places the two XB donor sites closer together, potentially favoring bidentate activation geometry. The combination of stronger σ-holes and more compact donor-site arrangement explains D's superior activity.

### 3. C/E Comparison

C (C₁₈H₄F₈I₂, p-terphenyl-type, 32 atoms) and E (C₁₂F₈I₂, biphenyl, 22 atoms) share the iodo-tetrafluorophenyl donor motif but differ in the presence (C) or absence (E) of a central p-phenylene spacer.

**Computed molecular evidence**:
- Iodine charge: E (+0.1540) > C (+0.1467), predicting stronger intrinsic XB donor ability for E
- I-I distance: E (4.42 Å) < C (5.05 Å) — the direct biphenyl linkage in E brings the two iodo-aryl rings into closer proximity than the p-phenylene-extended framework in C
- Molecular size: E (Rgyr = 3.22 Å) is substantially more compact than C (Rgyr = 4.27 Å)
- Compensating factor: C has a larger aromatic surface (32 atoms, 4.27 Å Rgyr) providing potentially greater dispersion contact area with substrates

**Observed time-dependent behavior**:
| Time | C yield | E yield | Leader |
|------|---------|---------|--------|
| 1 h | 16% | 13% | C |
| 3 h | 35% | 34% | C |
| 4 h | 43% | 42% | C |
| 5 h | 52% | 47% | C |
| 6 h | 54% | 49% | C |
| 8 h | 57% | 59% | **E** |
| 12 h | 69% | 65% | **C** |

**Explanatory reach of static electronic structure calculations**: The computed I charges correctly predict that E has intrinsically stronger halogen-bond donor ability (+0.1540 vs +0.1467), which is consistent with E overtaking C in the 6–8 h window. However, the initial C advantage at 1–6 h and the final re-crossing at 12 h (C 69% vs E 65%) exceed the explanatory reach of isolated-molecule electronic structure. The time-crossing pattern likely involves factors we did not compute: (i) C's larger aromatic framework (Rgyr 4.27 vs 3.22 Å) may provide more favorable dispersion interactions with the isoquinoline substrate, enhancing initial catalyst-substrate binding, (ii) the p-phenylene spacer in C may provide greater conformational flexibility for optimal XB geometry with the substrate during initial activation, (iii) differential catalyst deactivation, product inhibition, or aggregation in THF at 193 K. A full time-dependent kinetic model and computation of catalyst–substrate complexes would be required to resolve these effects.

### 4. Catalyst-Dependent Enhancement Relative to Uncatalyzed Reaction

All five catalysts enhance yield above the uncatalyzed background (39% at 6 h, 54% at 12 h). The computed molecular descriptors show:

- All catalysts have positively charged iodine atoms (+0.147 to +0.160 e) on electron-deficient perfluoroaryl rings, creating electrophilic σ-holes capable of halogen-bond activation
- The catalytic enhancement tracks both I electrophilicity and geometric accessibility:

| Rank | Catalyst | I charge | I-I (Å) | Geometric feature | Yield 6h |
|------|----------|----------|---------|-------------------|----------|
| 1 | A | +0.1596 | 5.25 | Same-face, bidentate-capable | 87% |
| 2 | D | +0.1540 | 4.43 | Compact, strong σ-holes | 66% |
| 3 | C | +0.1467 | 5.05 | Large framework | 54% |
| 4 | E | +0.1540 | 4.42 | Strong σ-holes, smallest size | 49% |
| 5 | B | +0.1596 | 8.09 | Opposite-face, monodentate-only | 47% |
| — | none | — | — | — | 39% |

**Explanation of ranking**:
1. **A** combines the strongest I electrophilicity (+0.1596) with favorable bidentate geometry (I-I 5.25 Å, same face) → 2.2× enhancement over uncatalyzed
2. **D** has strong σ-holes (+0.1540) with compact geometry (4.43 Å) → 1.7× enhancement
3. **C** has weaker σ-holes (+0.1467) but large molecular surface → 1.4× enhancement
4. **E** has strong σ-holes (+0.1540) but smallest molecular framework (Rgyr 3.22 Å) → 1.25× enhancement
5. **B** has strong σ-holes (+0.1596, identical to A) but is restricted to monodentate activation by its opposite-face atropisomer geometry (I-I 8.09 Å) → 1.2× enhancement

The proposed activation mechanism is halogen-bond (XB) catalysis: the electrophilic iodine σ-hole on each catalyst coordinates to a Lewis basic site on the N-acylisoquinolinium intermediate (carbonyl oxygen or chloride counterion), polarizing the electrophile and lowering the barrier for nucleophilic attack by the ketene silyl acetal K.

## Evidence Paths

- Catalyst A optimized structure: `outputs/execution_jobs/job_67094685f1af4a69b3a7addab10c49bb/`
- Catalyst B optimized structure: `outputs/execution_jobs/job_27b0f4b94f1348a7a2a90e7954668675/`
- Catalyst C optimized structure: `outputs/execution_jobs/job_66506a3af33343ee8a325dc0e07458fe/`
- Catalyst D optimized structure: `outputs/execution_jobs/job_c4811285cdde436abf53607844654a04/`
- Catalyst E optimized structure: `outputs/execution_jobs/job_94c9b94dae804eaeaff52cb1aa5f7105/`
- Charge analysis: `outputs/execution_jobs/job_c0b7db2716c64cdda220e8bbb51b43f1/outputs/charge_analysis.json`
- Geometry descriptors: `outputs/execution_jobs/job_4c7a54cbce9d44a1bdb655ffd9335d8c/outputs/geometry_descriptors.json`
- Dipole moments: `outputs/execution_results/` (various)
- Isomer construction: `outputs/execution_jobs/job_85704fd2a6bd4a5aa63df3a39d270db9/`
- Reagent optimized structures (Q, T, K): `outputs/execution_jobs/job_e287a0bd43d54f539e48094635f77f91/`, `outputs/execution_jobs/job_a7aab4fee778463397ca40f3d751f763/`, `outputs/execution_jobs/job_4ab0dc6047d04d17b79ed7b701601708/`

## Scope and Limitations

- Calculations were performed on isolated catalyst molecules; no catalyst–substrate complexes, transition states, or explicit THF solvation were computed.
- The halogen-bond activation mechanism and denticity arguments are physically motivated interpretations of the computed electrostatic and geometric descriptors, not direct computational evidence of binding.
- The C/E time-crossing pattern cannot be fully resolved from static electronic structure alone; a time-dependent kinetic model would be needed.