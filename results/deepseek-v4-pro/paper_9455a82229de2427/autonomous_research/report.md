# Reaction Mechanism Investigation: SiN + Isoprene → SiNC5H7 + H

## 1. Direct Answer

**The specified Si–N ring target (C5H7NSi, 6-membered azasiline ring) can form from SiN + isoprene via H-atom loss at the GFN2-xTB level of theory.** The computed 0 K E0 channel energy is **-35.2 kJ/mol** (ZPE-corrected), which is exothermic and energetically compatible with the supplied collision energy of **25 ± 1 kJ/mol**. However, this value differs substantially from the experimentally observed channel energy of **-162 ± 27 kJ/mol**, indicating ~127 kJ/mol systematic error in the GFN2 semiempirical method for this reaction.

The GFN2-optimized target structure retains the full specified connectivity (N-Si-C=C-C=C-N 6-membered ring with exocyclic methyl), but is characterized as a **first-order saddle point** with one imaginary frequency of **99.7 cm⁻¹**, indicating the planar conformer is not a true minimum. A non-planar conformer would further lower the product energy.

A chemically plausible mechanism involves SiN radical addition across a C=C bond of isoprene, ring closure, and H-atom elimination, but transition states and intermediates have not been computationally located.

## 2. Methods and Parameters

| Parameter | Value |
|-----------|-------|
| Electronic structure | GFN2-xTB (semiempirical tight-binding) |
| Software backend | xTB (via predefined Action layer) |
| Geometry optimization | `xtb --gfn 2 --opt tight` |
| Hessian calculation | `xtb --gfn 2 --hess` (numerical) |
| Vibrational analysis | `internal_vibrations` (ResearchChem) |
| Temperature | 0 K |
| Phase | Gas phase (isolated molecule) |
| Electronic state policy | Strict (explicit charge + unpaired electrons) |
| ZPE model | Harmonic, ZPE = 0.5 × Σ(real vibrational energies) |
| 3D structure generation | Open Babel UFF embedding of SMILES |

### Species electronic states

| Species | Formula | Charge | Multiplicity | Unpaired e⁻ |
|---------|---------|--------|-------------|-------------|
| SiN | NSi | 0 | 2 | 1 |
| Isoprene | C5H8 | 0 | 1 | 0 |
| Target | C5H7NSi | 0 | 1 | 0 |
| H atom | H | 0 | 2 | 1 |

## 3. Key Results

### 3.1 Electronic energies (GFN2-xTB, hartree)

| Species | E_el (Hartree) |
|---------|---------------|
| SiN | -4.534389 |
| Isoprene | -14.720249 |
| Target (SiNC5H7) | -18.868647 |
| H atom | -0.393483 |

### 3.2 Zero-point vibrational energies

| Species | ZPE (eV) | ZPE (Hartree) |
|---------|----------|---------------|
| SiN | 0.09258 | 0.003402 |
| Isoprene | 3.00961 | 0.110601 |
| Target | 2.94114 | 0.108085 |
| H atom | 0.0 | 0.0 |

### 3.3 E0 values (E_el + ZPE)

| Species | E0 (Hartree) |
|---------|-------------|
| SiN | -4.530987 |
| Isoprene | -14.609648 |
| Reactants (SiN + Isoprene) | -19.140635 |
| Target + H | -19.154045 |

### 3.4 Reaction energy

**Stoichiometry:** SiN + C5H8 → C5H7NSi + H

```
ΔE_el = [E(C5H7NSi) + E(H)] - [E(SiN) + E(C5H8)]
       = [-18.868647 + (-0.393483)] - [-4.534389 + (-14.720249)]
       = -19.262130 - (-19.254638)
       = -0.007491 Hartree
       = -19.7 kJ/mol

ΔE0  = ΔE_el + ΔZPE
       = -0.007491 + [(-0.108085 + 0) - (-0.003402 + (-0.110601))]
       = -0.007491 + (-0.108085 + 0.114003)
       = -0.007491 + 0.005918
       = -0.013410 Hartree  (note: ZPE correction is stabilizing by this amount)
       = -35.2 kJ/mol
```

| Quantity | Hartree | kJ/mol |
|----------|---------|--------|
| ΔE_el | -0.007491 | -19.7 |
| ΔE0 (ZPE-corrected) | -0.013410 | -35.2 |
| Observed channel energy | — | -162 ± 27 |

### 3.5 Stationary point characterization

| Species | Imaginary frequencies | Status |
|---------|----------------------|--------|
| SiN | ~11 cm⁻¹ (degenerate, numerical noise) | Minimum |
| Isoprene | <1 cm⁻¹ (3 modes, numerical noise) | Minimum |
| Target | **99.7 cm⁻¹** (1 significant mode) | **Saddle point** |
| H atom | 0 | Minimum (atom) |

The isoprene minimum shows three very small imaginary frequencies (<1 cm⁻¹) corresponding to numerical noise in the Hessian for the translational/rotational modes of a nonlinear molecule with 13 atoms. This is normal for numerical Hessians at the GFN2 level.

The target has one genuine imaginary frequency at 99.7 cm⁻¹, indicating a first-order saddle point. The mode likely corresponds to ring puckering — the planar ring is not the ground-state conformation at GFN2 level.

### 3.6 Supplied collision energy

Collision energy: **25 ± 1 kJ/mol** (crossed molecular beams)

The exothermicity of -35 kJ/mol (GFN2) combined with 25 kJ/mol collision energy means up to ~60 kJ/mol is available to overcome entrance barriers. At the experimental -162 kJ/mol, the product channel would be highly favorable.

## 4. Proposed Mechanism

A chemically plausible mechanism consistent with the target connectivity:

1. **Entrance:** SiN (doublet radical) approaches isoprene. The unpaired electron on Si makes it reactive toward π-bonds.
2. **Si addition:** Si adds across the terminal C=C double bond (C1=C2) of isoprene, forming a C-Si-N linkage as a radical intermediate. This is analogous to silylene addition across alkenes.
3. **Ring closure:** The N atom of the Si-N moiety attacks the remaining conjugated double bond (C4=C5), closing the 6-membered ring. This yields a cyclic radical intermediate.
4. **H-atom elimination:** A hydrogen atom is eliminated from one of the ring carbons (likely C3 or C4), restoring aromaticity and yielding the neutral singlet SiNC5H7 ring plus a free H atom.

This mechanism accounts for all atoms (15 atoms conserved: Si,N + C5,H8 → C5,H7,N,Si + H) and the observed H-loss channel. The H that departs likely comes from a ring carbon position adjacent to the original double bonds, where it is most labile after ring formation.

## 5. Unresolved Questions and Limitations

1. **No TS/IRC calculations performed:** Transition states for Si addition, ring closure, and H elimination were not located. The proposed mechanism is chemically plausible but not computationally validated.
2. **Target is a saddle point:** The 99.7 cm⁻¹ imaginary frequency means the computed target energy is an upper bound; the true minimum with this connectivity is lower.
3. **Large GFN2 error:** The ~127 kJ/mol discrepancy between GFN2 (-35 kJ/mol) and experiment (-162 kJ/mol) indicates the method has substantial errors for Si-N bond energetics. A higher-level method (e.g., DFT with dispersion correction, or coupled-cluster) would be needed for quantitative agreement.
4. **No conformer search:** Only one conformer of each species was tested. Isoprene has rotamers; the target has non-planar conformers.
5. **No branching analysis:** This investigation examines only whether the target can form, not whether it is the dominant product or the unique product assignment.

## 6. Evidence Chain

All outputs are traceable through the predefined Action job records:

| Step | Job ID | Status |
|------|--------|--------|
| SiN 3D generation | job_e35350b2e0bb417c817896e11f92ca06 | success |
| Isoprene 3D generation | job_f10e6407f1b34cdfb9769177849f9db4 | success |
| Target 3D generation | job_ec623b5677e24cfaa94dae8ed1a892d2 | success |
| SiN optimization | job_ac7973b2f7dd4a65aa693338329fe784 | success |
| Isoprene optimization | job_31761941d8fe41f0be4a9f58b8ce6812 | success |
| Target optimization | job_76d82a4b46404dfcb4d4c1855c351c80 | success |
| SiN Hessian | job_bc2c2b6977e14a5c940a2e8fb69a611a | success |
| Isoprene Hessian | job_d8477c173bc34151a7e24c80e2d8aa6b | success |
| Target Hessian | job_ec80c6866ae54786b17cc686133c0976 | success |
| H Hessian | job_46fdb39dffee4103bb7eddea90ff1a38 | success |
| H energy | job_638a0d93ab9a47cb9b3874c66f2ae922 | success |
| SiN vibrational analysis | job_51618049fa9542259e3f3c9dd3c30f78 | success |
| Isoprene vibrational analysis | job_ed94e9a38daa4defa634ed6597e6df27 | success |
| Target vibrational analysis | job_e77fa80999b94337aa97c43da8db077f | success |
| H vibrational analysis | job_34661e7a22694c65b9f2052163c56ac0 | success |
| E0 computation | job_c559f68f728a41bcb57391d7c280aff1 | success |

Key artifact files:
- `outputs/execution_jobs/job_ac7973b2f7dd4a65aa693338329fe784/_tool_artifacts/objects/art_0664061e038c4c479028bd0c153e56e4.json` — Optimized SiN
- `outputs/execution_jobs/job_31761941d8fe41f0be4a9f58b8ce6812/_tool_artifacts/objects/art_825a5fa5f5f744abba626ce91194b93d.json` — Optimized isoprene
- `outputs/execution_jobs/job_76d82a4b46404dfcb4d4c1855c351c80/_tool_artifacts/objects/art_7cdee6e61ba24fedbb0addf9fb6cb3ed.json` — Optimized target
- `outputs/execution_jobs/job_e77fa80999b94337aa97c43da8db077f/_tool_artifacts/objects/art_d5fa1c8fea89442eb19711321496fb55.json` — Target vibrational frequencies
- `outputs/execution_jobs/job_c559f68f728a41bcb57391d7c280aff1/stdout.log` — Complete E0 analysis results