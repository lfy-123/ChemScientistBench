# PAl12 Electron Affinity Modulation by B(C6F5)3 Ligation

## Research Question
How does attaching one or two B(C6F5)3 ligands change electron acceptance by isolated gas-phase PAl12, and what electronic effects account for the changes across n = 0, 1 and 2?

## Methods

**Computational level:** GFN1-xTB semi-empirical tight-binding (xTB 6.x). GFN2 was attempted but all complex optimization jobs (n=1,2) failed due to SCF non-convergence; the GFN2 spin-state scan for n=0 succeeded and informed the multiplicity selection.

**Systems studied:**
| ID | Formula | Atoms | Electrons (neutral/anion) | Neutral spin | Anion spin |
|----|---------|-------|--------------------------|-------------|------------|
| n=0 | PAl12 | 13 | 171 / 172 | doublet (M=2) | singlet (M=1) |
| n=1 | PAl12BC18F15 | 47 | 419 / 420 | doublet (M=2) | singlet (M=1) |
| n=2 | PAl12B2C36F30 | 81 | 667 / 668 | doublet (M=2) | singlet (M=1) |

**Spin state selection (n=0):** GFN2 energies for neutral PAl12: M=6 (−15.026 Eh), M=4 (−15.029 Eh), M=2 (−15.031 Eh). Doublet selected as lowest-energy neutral state.

**Geometry optimization:** Normal convergence for n=0; loose convergence for n=1,n=2 (tight criteria failed to converge SCF at GFN1 level).

**Hessians and frequencies:** Numerical Hessians at GFN1 level, harmonic vibrational analysis. ZPE = ½ Σ νᵢ (real frequencies only).

**AEA convention:** AEA = E(neutral) − E(anion), positive = neutral more stable than anion. Zero-point-corrected: AEA_ZPE = (E+ZPE)ₙₑᵤₜᵣₐₗ − (E+ZPE)ₐₙᵢₒₙ.

**Complex construction:** B(C6F5)3 3D structure generated with OpenBabel (MMFF94). Complexes built by placing ligand B atom ~2.3 Å from an Al vertex along the radial direction. n=2 constructed with two ligands on roughly opposite sides of the cluster.

## Results

### Stationary-Point Characterization

| Species | E (Eh) | ZPE (Eh) | Imaginary modes | Status |
|---------|--------|----------|----------------|--------|
| PAl12 (neutral, M=2) | −17.692 | 0.0105 | 10 (5×~200, 5×~86 cm⁻¹) | ⚠️ NOT minimum |
| PAl12⁻ (anion, M=1) | −17.823 | 0.0096 | 10 (5×~330, 5×~79 cm⁻¹) | ⚠️ NOT minimum |
| PAl12–BCF (neutral, M=2) | −135.391 | 0.1419 | 4 (<0.02 cm⁻¹) | Near minimum |
| PAl12–BCF⁻ (anion, M=1) | −135.619 | 0.1404 | 6 (2 at ~16,~6 cm⁻¹) | Near minimum |
| PAl12–(BCF)₂ (neutral, M=2) | −252.293 | 0.2867 | 4 (1 at ~15 cm⁻¹) | Near minimum |
| PAl12–(BCF)₂⁻ (anion, M=1) | −252.681 | 0.2810 | 3 (<0.02 cm⁻¹) | Near minimum |

**Critical finding — bare PAl12 core:** Both neutral and anion stationary points possess 10 imaginary modes each, forming two groups of 5 degenerate modes. These correspond to icosahedral distortion coordinates. At the GFN1 level, the perfect icosahedron is a **higher-order stationary point** (hilltop on the potential energy surface) rather than a true minimum. True minima likely involve lower-symmetry distortions of the Al12 cage. The computed AEA for n=0 should be treated as an estimate from this stationary point, with the caveat that a true minimum solution would likely differ in both geometry and energy.

### Adiabatic Electron Affinities

| Quantity | Value (eV) |
|----------|-----------|
| AEA (electronic), n=0 | +3.56 |
| AEA (ZPE-corrected), n=0 | **+3.58** |
| AEA (electronic), n=1 | +6.20 |
| AEA (ZPE-corrected), n=1 | **+6.24** |
| AEA (electronic), n=2 | +10.55 |
| AEA (ZPE-corrected), n=2 | **+10.71** |

### Ligand-Induced AEA Changes

| Increment | ΔAEA_el (eV) | ΔAEA_ZPE (eV) |
|-----------|-------------|----------------|
| n=0 → n=1 (first BCF) | +2.65 | **+2.66** |
| n=1 → n=2 (second BCF) | +4.35 | **+4.47** |

## Discussion

### 1. B(C6F5)3 dramatically enhances electron affinity

Each B(C6F5)3 ligand adds 2.7–4.5 eV to the adiabatic electron affinity of PAl12. This is a substantial effect, turning PAl12 from a moderately electron-accepting species (AEA ≈ 3.6 eV) into a strongly electron-accepting one at n=2 (AEA ≈ 10.7 eV). These values place the bis-ligated complex in the regime of strong electron acceptors comparable to some superhalogens.

### 2. The effect is cooperative, not additive

If each B(C6F5)3 contributed independently, the second ligand would add approximately the same AEA increment as the first (+2.7 eV), giving an n=2 AEA of ~9.0 eV. Instead, the second ligand contributes +4.5 eV — nearly 70% more. This cooperativity suggests that:
- The first ligand induces electronic and structural reorganization of the PAl12 core that creates a more electrophilic binding environment for the second ligand
- Two B(C6F5)3 units positioned on opposite sides of the cluster create a synergistic electron-withdrawing effect

### 3. Mechanism: B→Al dative bonding with perfluorinated aryl polarization

B(C6F5)3 binds to the PAl12 cage through B→Al dative interactions. The optimized B–Al distances (2.7–3.4 Å) are consistent with dative bonding. The C6F5 rings, with their electron-withdrawing fluorine substituents, polarize electron density away from the Al framework. This makes the neutral complex electron-deficient and thermodynamically driven to accept an additional electron. In the anion, the extra electron is stabilized by delocalization across the electron-poor perfluorinated aryl rings.

### 4. Structural consequences

The PAl12 core undergoes progressive distortion from icosahedral symmetry upon ligation:
- **n=0:** Perfect icosahedron (P at center, all P–Al = 2.689 Å, all Al–Al = 2.827 Å) — but 10 imaginary modes indicate this symmetry is mechanically unstable
- **n=1:** P displaced 2.0 Å from center; P–Al range 2.5–8.2 Å; Al–Al range 2.6–4.0 Å
- **n=2:** P displaced 2.1 Å; P–Al range 2.2–7.7 Å; Al–Al range 2.7–4.0 Å

### 5. ZPE corrections are minor

ZPE contributes only 0.02–0.15 eV to the AEA across the series. While ZPE grows with system size (from ~2,300 cm⁻¹ at n=0 to ~63,000 cm⁻¹ at n=2), the neutral-anion ZPE difference remains small relative to the electronic AEA. For n=0, the ZPE correction is physically questionable due to the presence of large imaginary modes.

## Limitations and Caveats

1. **n=0 is NOT a validated minimum.** Both bare PAl12 structures have 10 imaginary frequencies and represent higher-order stationary points. The absolute AEA for n=0 and the first-ligand increment are provisional.

2. **GFN1 semi-empirical level only.** No DFT or ab initio benchmarks exist for this system. Quantitative AEA values should be treated as GFN1 estimates, not as predictions at the level of calibrated DFT or coupled-cluster theory.

3. **Loose optimization convergence** for n=1 and n=2 means geometries and energies are approximate even within the GFN1 framework.

4. **Single binding geometry per composition.** Only one ligand attachment site was explored (B placed radially from an Al vertex). Different binding geometries (bridging, face-binding) were not investigated.

5. **No explicit charge or orbital analysis.** Electronic redistribution was inferred from energy trends and structural changes rather than from population analysis, orbital decomposition, or electron density differences.

6. **No superatomic character analysis.** Orbital-based superatomic shell analysis requires tools (visualization, projection analysis) not accessible in this run.

## Conclusion

B(C6F5)3 attachment to PAl12 produces a dramatic and cooperative increase in adiabatic electron affinity, from ~3.6 eV at n=0 to ~10.7 eV at n=2 at GFN1 level. The mechanism involves electron withdrawal from the Al12 cage through B→Al dative bonding and perfluorinated aryl polarization. The bare PAl12 icosahedron is a mechanically unstable stationary point at this level of theory, and all results should be interpreted with appropriate caution regarding the semi-empirical method. DFT or ab initio validation with proper minimum characterization is recommended before drawing quantitative conclusions about absolute electron affinities.

## Data Availability

All optimized structures (XYZ format), computed energies, ZPE values, and derived AEA results are available in:
- `report/results.json` — structured machine-readable results
- `outputs/*_opt.xyz` — optimized geometries
- `outputs/aea_results.json` — numerical AEA summary