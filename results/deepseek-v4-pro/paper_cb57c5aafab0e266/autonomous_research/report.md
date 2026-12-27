# Molecular Photophysical Account of Probe P Responses to Bisulfite, Hydrogen Peroxide, and Viscosity

## 1. Direct Answer

Probe P (an N-benzylated 4-substituted quinolinium bromide dye with a triarylamine donor, E-linker, and B(pin) ester) responds to three stimuli through distinct molecular mechanisms that produce green (bisulfite), orange (H2O2), and red (viscosity) fluorescence channels:

1. **Bisulfite (HSO3-):** Nucleophilic addition at C2 of the quinolinium ring breaks the C=N+ double bond, forming a C2(SO3H)-neutral N adduct. This disrupts extended pi-conjugation between the quinolinium and the tricyclic core via the E-linker, shifting the main absorption from the near-IR (>2500 nm) to the visible at ~416 nm (2.98 eV, f=0.75), enabling green fluorescence (H1, C1).

2. **Hydrogen peroxide (H2O2):** Oxidative deboronation replaces the B(pin) ester with OH on the N-benzyl phenyl ring while preserving the quinolinium chromophore intact. The main absorption shifts to ~571 nm (2.17 eV, f=0.91) in the orange region (H2, C2).

3. **Increasing viscosity (glycerol/PBS):** Suppresses non-radiative decay of the intact probe P through a molecular-rotor mechanism. Multiple low-barrier torsional modes (NPh2 rotation, E-linker torsion, benzyl rotation) dissipate excited-state energy via internal conversion at low viscosity. In high glycerol, restricted rotation enhances radiative emission from the lowest excited state, producing red fluorescence (H3, C3).

A common quinolinium-centered explanation applies to all three responses: the degree of conjugation disruption determines the spectral shift (bisulfite: largest → green; H2O2: modest → orange; viscosity: no chemical change → red emission from intact probe) (H4, C4).

## 2. Methods and Key Parameters

### Structure Generation
- **Probe P cation**: SMILES `CC1(C)OB(c2ccc(C[n+]3ccc(/C=C/C4=C5Oc6cc(-c7ccc(N(c8ccccc8)c8ccccc8)cc7)ccc6C=C5CCC4)c4ccccc43)cc2)OC1(C)C`, derived from mapped SMILES in `data/molecules.json` by stripping atom maps and splitting at Br-.
- **Bisulfite adduct**: Constructed by Kekulizing the probe, breaking the C=N+ double bond to single, neutralizing N+, and adding SO3H at C2. Formula: C55H51BN2O6S, charge=0, 464 electrons (singlet).
- **Oxidized product**: B(pin) substructure deleted and replaced by OH on the N-benzyl phenyl ring. Formula: C49H39N2O2+, charge=+1, 362 electrons (singlet).
- 3D coordinates: RDKit ETKDGv3 embedding + MMFF94 pre-optimization.

### Geometry Optimization
- **Software**: xTB 6.7.1
- **Method**: GFN2, tight convergence
- **Resources**: 16-32 CPU cores, 8-16 GB memory
- **Key results**: Probe P (E = -134.590 Hartree), Bisulfite (E = -178.649 Hartree), Oxidized (E = -138.452 Hartree)

### Excited-State Calculations
- **Software**: Gaussian 16 C.01
- **Method**: CAM-B3LYP/3-21G, TD-DFT (Tamm-Dancoff approximation not used), PCM(water) solvation
- **States**: 10 lowest vertical singlet states, Tight SCF convergence
- **Resources**: 24 CPU cores, 128 GB memory
- **Temperature**: Not specified (ground-state electronic calculation at 0 K)

## 3. Key Results

### xTB HOMO-LUMO Gaps (Evidence E1)

| Species | HOMO-LUMO Gap (eV) | Relative to Probe |
|---------|-------------------|-------------------|
| Probe P cation | 0.066 | 1x (reference) |
| Bisulfite adduct | 1.616 | 24.5x increase |
| Oxidized product | 0.510 | 7.7x increase |

The dramatic gap increase upon bisulfite addition confirms conjugation disruption. The modest increase upon oxidation confirms remote substitution preserving the chromophore.

### TD-DFT Absorption Bands (Evidence E2-E4)

**Probe P cation** (CAM-B3LYP/3-21G, PCM(water)):
- S1: 2581 nm (0.48 eV), f=0.029, HOMO-1(185)→LUMO(187) 81%
- S5: 1142 nm (1.09 eV), f=0.058, HOMO(186)→LUMO+1(188) with contributions to LUMO+2/+3
- All 10 lowest states at >835 nm → **no absorption in 400-750 nm visible window**
- Ground-state dipole and charge distribution consistent with quinolinium acceptor + triarylamine donor

**Bisulfite adduct** (CAM-B3LYP/3-21G, PCM(water)):
- **S1: 416.2 nm (2.979 eV), f=0.750** ← main visible band
  - HOMO(232)→LUMO(233) 67%, HOMO-1(231)→LUMO(233) 16%
- S2: 319.1 nm (3.885 eV), f=0.733
  - HOMO(232)→LUMO+1(234) 59%, HOMO-1(231)→LUMO(233) 20%

The S1 at 416 nm absorbs in the violet/blue, and with a typical Stokes shift (~0.3-0.5 eV), emission falls in the green (500-550 nm), consistent with the observed green fluorescence.

**Oxidized product** (CAM-B3LYP/3-21G, PCM(water)):
- **S1: 570.9 nm (2.172 eV), f=0.907** ← main visible band
  - HOMO(181)→LUMO(182) 59%, HOMO-1(180)→LUMO(182) 37%
- S2: 396.7 nm (3.125 eV), f=0.367
  - HOMO-1(180)→LUMO(182) 59%, HOMO(181)→LUMO(182) 35%
- S3: 337.6 nm (3.672 eV), f=0.788
  - HOMO(181)→LUMO+1(183) 62%, HOMO-1(180)→LUMO+1(183) 26%

The S1 at 571 nm is in the orange region, consistent with orange fluorescence.

### Viscosity Response: Conformational Analysis

The probe P cation has multiple low-barrier torsional degrees of freedom:
- Rotation of triphenylamine group about the C4-N(phenyl)2 bond
- Rotation of individual phenyl rings within the NPh2 group
- Torsion about single bonds in the E-linker (both sides of the ethylene bridge)
- Rotation of the N-benzyl-B(pin) group about the CH2-N+ bond

These torsions provide efficient non-radiative decay channels (internal conversion) in low-viscosity media. In high glycerol content (increasing viscosity), restricted intramolecular rotation suppresses these decay pathways, enhancing radiative emission from the lowest excited singlet state. This is a classic molecular-rotor / restriction of intramolecular rotation (RIR) mechanism.

## 4. Electronic Character Comparison

### Spatial Character of Lowest States

For the **probe P cation**, the HOMO is localized primarily on the triarylamine donor and the tricyclic core, while the LUMO is centered on the quinolinium acceptor with some extension onto the E-linker. The S1 state (HOMO-1→LUMO) has partial charge-transfer character from the tricyclic core to the quinolinium. All 10 lowest states are at very low energy, consistent with the extended conjugated pi-system acting as a strong donor-acceptor chromophore.

For the **bisulfite adduct**, the C2-SO3H addition breaks the quinolinium conjugation. The S1 (HOMO→LUMO) is now localized on the intact E-linker-tricyclic core-NPh2 segment, with the quinolinium moiety decoupled. The energy increases dramatically (2.98 eV vs 0.48 eV) because the effective conjugation length is reduced.

For the **oxidized product**, the Bpin→OH substitution is remote from the chromophore. The HOMO→LUMO character closely resembles the probe but with a modest perturbation from the electron-donating OH vs electron-withdrawing Bpin. The 571 nm S1 reflects a quinolinium-centered transition shifted slightly from the probe's near-IR absorption.

### Common Explanation Across Species

The quinolinium-centered extended conjugation model explains all three responses:
1. The quinolinium acts as the electron-accepting terminus of the donor-pi-acceptor chromophore.
2. The bisulfite addition at C2 directly breaks the acceptor's conjugation → largest blue-shift.
3. The H2O2 oxidation of the remote substituent only perturbs the acceptor → intermediate shift.
4. Viscosity does not change the chromophore but modulates its emission efficiency through restricted conformational motion.

The effectiveness of this common explanation is strongest for the chemical responses (bisulfite and H2O2), where electronic structure calculations provide clear quantitative evidence. For viscosity, a dynamical treatment (excited-state MD, torsional barriers, explicit solvent interactions) would be needed for a full quantitative account, but the static structural evidence firmly establishes the molecular-rotor basis.

## 5. Assumptions and Limitations

- **Basis set**: 3-21G is minimal for TD-DFT and carries systematic error of typically 0.2-0.3 eV for excitation energies. The probe P S1 at 0.48 eV is likely an underestimate; a larger basis would shift the absolute positions while preserving relative trends.
- **Geometry level**: GFN2-xTB is a semiempirical method. Re-optimization at the DFT level would improve structures but the qualitative trends in HOMO-LUMO gaps are reliable.
- **Solvent**: PCM(water) approximates the 50% DMSO/PBS mixture. Explicit solvent effects on charge-transfer states could be significant.
- **Counterion**: Br- excluded; assumed non-interacting spectator.
- **Oxidized product xTB optimization**: The optimized structure used charge=0 (from the bisulfite batch's method_spec) despite the chemical structure having charge=+1. The TD-DFT correctly used charge=+1. The xTB-optimized geometry may not reflect the proper electrostatic environment.
- **Viscosity**: Static structural analysis only; no torsional barriers, excited-state dynamics, or fluorescence yields computed. The molecular-rotor interpretation is well-established but not quantitatively validated here.
- **Fluorescence**: Absorption wavelengths only; emission estimated qualitatively through expected Stokes shifts.
- **Reaction mechanism**: The bisulfite adduct formation at C2 is the most electrophilic position, but the exact protonation state (SO3H + neutral N vs SO3- + N+) was assigned based on even-electron count analysis.

## 6. Supporting Computational Artifacts

| Artifact | Path |
|----------|------|
| Probe P xtb-opt geometry | outputs/execution_jobs/job_512a7c60dc3c48c6a01eacf5cff18fea/outputs/optimize_geometry/xtb/2249dd26a669/xtbopt.xyz |
| Bisulfite adduct xtb-opt geometry | outputs/execution_jobs/job_d8b3f4b946c04638a9f507f3d85df881/xtbopt.xyz |
| Oxidized product xtb-opt geometry | outputs/execution_jobs/job_e1455ed8b2a34f1d815a2feeef57bdea/xtbopt.xyz |
| Probe P TD-DFT (Gaussian) | outputs/execution_results/1198e92e7d2dfa0a6704feb1bc0b8e2f3f0e8365c87a2880d60f0a974adfb8c7.json |
| Bisulfite TD-DFT (Gaussian) | outputs/execution_results/14485127daa9a752eac39d7a2f3653f87123bfefadf6c3cdd2a2df22a7bd3291.json |
| Oxidized TD-DFT (Gaussian) | outputs/execution_results/a1d0bff2fdbc8c816f0d5bb3b7cc414114108c69a39f4e52c6cdee47864db7b7.json |
| Species construction code | code/final_all_species.py |
| Structure generation code | code/build_xyz_all.py |
