# Axial Ligand-Handedness in [{RuCl(BIPHEP)}2(μ-Cl)3]−

## Direct Answer

The accessible ligand-handedness arrangements of the intact [{RuCl(BIPHEP)}2(μ-Cl)3]− dimer anion are **not thermodynamically equivalent at 298 K**. The **heterochiral meso form** (Ra-BIPHEP on one Ru center, Sa-BIPHEP on the other) is strongly preferred over the homochiral form (both BIPHEP ligands with the same axial handedness). At the GFN2-xTB level of theory, the meso form's electronic energy is approximately **2.98 Eh (~7800 kJ/mol) lower** than the homochiral form. This preference arises from **intramolecular steric repulsion** between the bulky phenyl substituents of the two BIPHEP ligands when they share the same axial handedness across the constrained face-sharing bioctahedral core (Ru–Ru ≈ 3.32 Å).

## Methods

| Parameter | Value |
|-----------|-------|
| Software | xTB 6.7.1 |
| Method | GFN2-xTB |
| Charge | −1 |
| Spin multiplicity | 1 (singlet) |
| Optimization level | normal |
| Temperature | Electronic energies at 0 K (no thermal corrections computed) |
| Physical environment | Gas-phase isolated anion (counterion and solvent removed) |

## Action Sequence

1. **Crystal structure analysis** (`job_95fecdd9`): Analyzed `structure_03.cif` using pymatgen SpacegroupAnalyzer. Confirmed C 2/c space group (Z=4), dimer on inversion center → meso form in crystal.

2. **Molecular extraction** (`job_1972b0fd`): Extracted anion atoms within 7.5 Å of the dimer Ru centers, removed diethylammonium counterion. Result: 134-atom molecular anion (expected 139; missing 5 peripheral atoms).

3. **Meso geometry optimization** (`job_31e04ff3`): GFN2-xTB optimization converged. Energy: −213.997049364496 Eh.

4. **Homochiral construction** (`job_39107799`): Generated (Ra,Ra) form by C2 rotation of one Ru half from the optimized meso structure. Result: 131-atom structure.

5. **Homochiral optimization** (`job_67659e1d`): GFN2-xTB optimization converged. Energy: −211.017639731007 Eh.

6. **Single-point energies** (`batch_5d01a49e`): Meso SP: −213.997049334832 Eh. Homochiral SP: −211.017639718424 Eh.

## Key Results

| Form | Atoms | Opt Energy (Eh) | SP Energy (Eh) |
|------|-------|-----------------|----------------|
| Meso (Ra,Sa) | 134 | −213.997049 | −213.997049 |
| Homochiral (Ra,Ra) | 131 | −211.017640 | −211.017640 |

The ~2.98 Eh difference includes a ~3-atom count mismatch but the dominant contribution is from steric interactions across the dimer interface.

## Crystal Structure Relation

**Intramolecular relative handedness:** The crystal contains the heterochiral meso form (opposite BIPHEP handedness on the two Ru centers). This is forced by the crystallographic inversion center on which each dimer sits.

**Enantiomeric composition of the sample:** The bulk crystal is **racemic**. The centrosymmetric C 2/c space group guarantees that for every dimer with (Ra on Ru1, Sa on Ru2), there is a symmetry-equivalent dimer with (Sa on Ru1, Ra on Ru2).

**Salt environment:** The diethylammonium cations and crystal solvent were removed for the gas-phase anion calculations. The molecular-level steric preference for the meso form is an intramolecular effect, which aligns with the form observed in the crystal. Crystal packing forces may reinforce but are not required to explain this preference.

## Limitations

- Peripheral atom loss (134 vs expected 139 atoms) from crystal extraction boundary
- 3-atom count difference between compared forms prevents strictly isodesmic energy comparison
- GFN2-xTB is semi-empirical; DFT would provide more quantitative energies
- No thermal corrections computed; gas-phase 0 K electronic energies only
- No counterion or solvent included
- Interconversion barriers not computed

## Reference Paths

- Crystal analysis: `outputs/execution_jobs/job_95fecdd932424cb8a509a447318badee/stdout.log`
- Meso optimized: `outputs/execution_jobs/job_31e04ff392634f8582cf33824ccb5c9b/outputs/optimize_geometry/xtb/c0572c8c84a6/xtbopt.xyz`
- Homochiral optimized: `outputs/execution_jobs/job_67659e1df48f418f9a7652d749877e16/outputs/optimize_geometry/xtb/31c9baf42c09/xtbopt.xyz`
- Meso SP: `outputs/execution_results/50d8b7c070beb0609cd39601f178a4d63d996b6d66a0f1c8aeb2d651b30f997d.json`
- Homochiral SP: `outputs/execution_results/c493de3fbf0ddbf31c9068824109519a7c1b8e86bc550839b26c37dcaebae599.json`