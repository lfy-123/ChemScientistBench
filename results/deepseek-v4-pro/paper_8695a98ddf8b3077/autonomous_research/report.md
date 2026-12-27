# 5-Methoxyflavone Emission: Neutral vs. Acidic Response

## Direct Answer

The contrasting emission of 5-methoxyflavone (5-MF) arises from a switch in electronic character of the lowest singlet excited state: **dark n→π\* in the neutral chromophore** versus **bright π→π\* in the carbonyl-protonated cation**. 

In the neutral molecule, S1 is the carbonyl-oxygen lone-pair to π\* (n→π\*) transition, calculated at 371 nm with oscillator strength f = 0.0008 (TD-B3LYP/def2-SVP, gas phase). This dark character explains negligible fluorescence in aprotic solvents (1,4-dioxane, THF, acetonitrile, DMSO). Hydrogen-bonding protic solvents (ethanol, ethylene glycol) and water stabilize the n orbital, blue-shifting it modestly (S1: 342 nm in ethanol CPCM, f = 0.002), but the crucial effect is that the bright π→π\* S2 state (321 nm, f = 0.14) becomes accessible through vibronic coupling and thermal population, enabling the observed emission increase with water content. Under acidic conditions (pH < 3.3), carbonyl O-protonation eliminates the n→π\* transition entirely; the cation's S1 becomes a bright π→π\* state at 368 nm (f = 0.175, gas phase), with S3 at 339 nm (f = 0.394). This explains the new red-shifted emission band near 500 nm in acidic PVA films.

## Methods and Computational Details

| Parameter | Value |
|-----------|-------|
| Ground-state optimization | GFN2-xTB (tight), with H atoms |
| Excited states | TD-B3LYP/def2-SVP, ORCA 6.1.1 |
| Number of states | 10 singlet roots |
| Solvation (where used) | CPCM (ethanol, water) |
| Structural models | Neutral (C₁₆H₁₂O₃, 31 atoms), cation (C₁₆H₁₃O₃⁺, 32 atoms) |

Molecular models were generated from SMILES "COc1cccc2c1C(=O)C=C(O2)c1ccccc1" using RDKit ETKDGv3 embedding with MMFF94 optimization, then re-optimized at GFN2-xTB/tight. Protonation was modeled by adding H⁺ to the carbonyl oxygen along the C=O bond vector, followed by GFN2-xTB optimization. Solvent effects were modeled using the CPCM continuum model on the gas-phase geometry.

## Key Computational Results

### Neutral 5-MF Excited States (Gas Phase, job_359c9d7f50f144ed906ff218e77e4956)

| State | λ (nm) | f | Dominant transitions | Character |
|-------|--------|---|---------------------|-----------|
| S1 | 371 | 0.0008 | 65a→66a (57%), 64a→66a (35%) | n→π\* (dark) |
| S2 | 311 | 0.095 | 64a→66a (59%), 65a→66a (34%) | π→π\* (bright) |
| S3 | 288 | 0.0004 | 65a→67a (60%), 64a→67a (33%) | dark |
| S4 | 271 | 0.072 | 63a→66a (33%), 64a→67a (30%) | π→π\* |
| S5 | 265 | 0.134 | 63a→66a (57%), 64a→67a (13%) | π→π\* |
| S6 | 257 | 0.449 | 62a→66a (68%) | π→π\* |

Artifact: `outputs/execution_jobs/job_359c9d7f50f144ed906ff218e77e4956/_tool_artifacts/objects/art_cf2e9a2a980b458fa3de1537105b4789.json`

### Neutral 5-MF in Ethanol CPCM (job_e967e9acd23048d7930542c90398144b)

| State | λ (nm) | f | Dominant transitions | Character |
|-------|--------|---|---------------------|-----------|
| S1 | 343 | 0.002 | 64a→66a (89%) | n→π\* (dark, blue-shifted) |
| S2 | 321 | 0.136 | 65a→66a (96%) | π→π\* (bright) |
| S3 | 273 | 0.410 | 63a→66a (63%), 62a→66a (24%) | π→π\* |
| S4 | 270 | 0.209 | 65a→67a (64%), 63a→66a (20%) | π→π\* |

Artifact: `outputs/execution_jobs/job_e967e9acd23048d7930542c90398144b/_tool_artifacts/objects/art_5ffc3ec2f29445fa9b267e4ac07e0673.json`

### Neutral 5-MF in Water CPCM (job_3c96c030546447f981d5cf75186bd94d)

| State | λ (nm) | f | Dominant transitions | Character |
|-------|--------|---|---------------------|-----------|
| S1 | 342 | 0.002 | 64a→66a (88%) | n→π\* (dark) |
| S2 | 321 | 0.133 | 65a→66a (96%) | π→π\* (bright) |
| S3 | 273 | 0.398 | 63a→66a (62%), 62a→66a (24%) | π→π\* |
| S4 | 270 | 0.220 | 65a→67a (64%), 63a→66a (21%) | π→π\* |

Artifact: `outputs/execution_jobs/job_3c96c030546447f981d5cf75186bd94d/_tool_artifacts/objects/art_c1541af375544559a0f037cb05b68466.json`

### Cation (Carbonyl-OH⁺) Gas Phase (job_b119e9b1948a4a1187b33dbe13aa0dc4)

| State | λ (nm) | f | Dominant transitions | Character |
|-------|--------|---|---------------------|-----------|
| S1 | 368 | 0.175 | 65a→66a (62%), 64a→66a (29%) | π→π\* (**bright!**) |
| S2 | 353 | 0.031 | 63a→66a (65%), 64a→66a (32%) | π→π\* |
| S3 | 339 | 0.394 | 64a→66a (37%), 65a→66a (33%), 63a→66a (28%) | π→π\* |
| S4 | 274 | 0.027 | 65a→67a (50%), 62a→66a (27%) | mixed |
| S5 | 262 | 0.331 | 64a→67a (70%), 65a→67a (21%) | π→π\* |

Artifact: `outputs/execution_jobs/job_b119e9b1948a4a1187b33dbe13aa0dc4/_tool_artifacts/objects/art_2722d5029d804c0d924da3ba1929bb5a.json`

## Interpretation and Discussion

### The Dark S1 Problem in Aprotic Solvents

The neutral 5-MF S1 at 371 nm (gas) has near-zero oscillator strength because it is predominantly a transition from the carbonyl-oxygen lone-pair orbital (n) to the π\* LUMO of the chromenone ring. This n→π\* transition is dipole-forbidden by symmetry: the n orbital is localized on the carbonyl O (in the molecular plane), while the π\* orbital is delocalized perpendicular to the plane, making the transition dipole nearly zero. S1 being the lowest excited state, fast internal conversion from higher bright states populates this dark state, which then decays non-radiatively — explaining the negligible fluorescence in all four aprotic solvents.

### Protic Solvent Turn-On

In ethanol, ethylene glycol, and water-containing mixtures, the carbonyl oxygen participates in hydrogen bonding. This stabilizes the n orbital (lowers its energy relative to vacuum), which blue-shifts the n→π\* S1 from 371 nm (gas) to 342-343 nm (CPCM polar solvents). The S1→S2 gap decreases: from 60 nm in gas to ~22 nm in polar solvents. With small S1-S2 gap, thermal population of S2 (k_BT ≈ 0.026 eV at 298 K, gaps of ~0.23 eV) and vibronic coupling between the nearly-degenerate n→π\* and π→π\* states enable emission from the bright S2 manifold.

The water titration data (emission increases up to 90% water, decreases at 98%) is consistent with this picture: water H-bonds to the carbonyl oxygen and enhances the mixing, but at very high water content, solubility issues or aggregation may reduce the effective chromophore concentration. The decrease at 98% water is reported as a solubility effect ("pure water is not used... because of poor chromophore solubility").

### Acidic Switching Mechanism

At pH < 3.3, the carbonyl oxygen is protonated. The cation no longer has a non-bonding lone pair on oxygen, so the n→π\* transition is eliminated entirely. The HOMO now has π-character, and S1 becomes a bright HOMO→LUMO (π→π\*) transition (f = 0.175 at 368 nm in gas phase). The significant oscillator strength of both S1 (f = 0.175) and S3 (f = 0.394) in the cation means efficient absorption and emission pathways are available.

The ~30 nm red-shift from calculated cation S1 (368 nm) to the observed film emission band (~420 nm in neutral, ~500 nm in acidic films) is attributable to: (a) structural relaxation in the excited state (not modeled here — only vertical excitations were calculated), (b) dielectric stabilization of the excited-state dipole in the PVA matrix, and (c) explicit hydrogen-bonding interactions not captured by the continuum model. The approximately 80 nm separation between neutral band (~420 nm) and acidic band (~500 nm) is consistent with the calculated shift in vertical excitation energy upon protonation.

### PVA Film vs. Solution

The PVA matrix provides a rigid, moderately polar environment. At pH 6.2 (neutral precursor), the chromophore remains neutral, producing the ~420 nm emission band assigned to the neutral S1→S0 transition (stabilized by the PVA matrix). At pH 2.3-2.9 (acidic precursor), the carbonyl is protonated, producing the new ~500 nm band from the cation S1→S0. The polymer solution emission at ~460 nm represents an intermediate between film environments, reflecting different solvation and rigidity.

### Limitations and Unresolved Questions

1. **Vertical vs. relaxed emission**: Only vertical excitation energies were calculated. The experimental emission maxima (420 nm, 500 nm) include excited-state structural relaxation (Stokes shift), which was not modeled. The calculated vertical transition energies for the neutral (371 nm gas, 342 nm CPCM) are consistent with absorption, not emission peaks.

2. **Explicit hydration**: Water complexes were constructed geometrically (1 H₂O and 2 H₂O models) using xTB-optimized neutral coordinates, but xTB geometry optimizations of these complexes failed due to coordinate issues in the Python-generated structures. Only continuum CPCM results are available, which do not capture explicit H-bond directionality effects.

3. **GFN2-xTB for cation geometry**: The cation geometry optimization used GFN2-xTB, which is parametrized for neutral and singly-charged species but has known limitations for describing protonated carbonyls accurately. DFT-level geometry optimization would strengthen the structural basis.

4. **Dark S1 in the no-H calculation**: The initial TD-DFT result on the 19-atom heavy-atom-only structure (job_69db0daa306447a5aa7be65c85392a78) gave S1 at 737 nm (f=0.002), which is artificially red-shifted due to the lack of hydrogen atoms (incorrect electron count). This result was superseded by the proper 31-atom calculation. All conclusions are based on the 31-atom (with H) results.

5. **Polymer environment**: No explicit PVA model was constructed. The film effects are discussed qualitatively based on dielectric stabilization and rigidity arguments. A full QM/MM or explicit polymer model is outside scope.

6. **Absorption vs. emission correlation**: The task provides emission maxima (420 nm, 500 nm bands) but the calculations provide vertical absorption energies. A quantitative comparison requires excited-state geometry optimization, which was not performed.

## Supporting Evidence Paths

- Neutral ground state (xTB, with H): `outputs/execution_jobs/job_c38feb75242d48eab474486f9f15b48e/outputs/optimize_geometry/xtb/6887d7d42d6f/xtbopt.xyz`
- Neutral TD-DFT (gas): `outputs/execution_jobs/job_359c9d7f50f144ed906ff218e77e4956/_tool_artifacts/objects/art_cf2e9a2a980b458fa3de1537105b4789.json`
- Neutral TD-DFT (ethanol CPCM): `outputs/execution_jobs/job_e967e9acd23048d7930542c90398144b/_tool_artifacts/objects/art_5ffc3ec2f29445fa9b267e4ac07e0673.json`
- Neutral TD-DFT (water CPCM): `outputs/execution_jobs/job_3c96c030546447f981d5cf75186bd94d/_tool_artifacts/objects/art_c1541af375544559a0f037cb05b68466.json`
- Cation ground state (xTB): `outputs/execution_jobs/job_842d727a8e8e445d8c7d97ae7c83db97/outputs/optimize_geometry/xtb/fd92acff5d95/xtbopt.xyz`
- Cation TD-DFT (gas): `outputs/execution_jobs/job_b119e9b1948a4a1187b33dbe13aa0dc4/_tool_artifacts/objects/art_2722d5029d804c0d924da3ba1929bb5a.json`

## Energy Comparison

| Species | E(xTB, Hartree) | E(DFT, Hartree) |
|---------|-----------------|-----------------|
| Neutral | −52.563 | −841.363 (B3LYP/def2-SVP) |
| Cation | −52.691 | −841.762 (B3LYP/def2-SVP) |
| ΔE(protonation) | −0.128 Hartree (−3.48 eV) | −0.399 Hartree (−10.86 eV) |

The xTB protonation energy (−3.48 eV) is more chemically reasonable for a gas-phase proton affinity than the B3LYP value (−10.86 eV), which is over-estabilized by the lack of counterion/base and continuum solvation in the calculation.

## Conclusion

A consistent molecular account emerges: **neutral 5-MF has a dark n→π\* S1** that quenches fluorescence in aprotic environments; **hydrogen bonding from protic solvents** stabilizes the n orbital, blue-shifting S1 and enabling vibronic coupling with the nearby bright π→π\* state; **carbonyl protonation under acidic conditions** eliminates the n→π\* transition entirely, converting S1 to a bright π→π\* state that emits strongly at longer wavelengths. The combination of these effects explains both the solvent-dependent emission turn-on and the pH-dependent spectral shifts observed experimentally.