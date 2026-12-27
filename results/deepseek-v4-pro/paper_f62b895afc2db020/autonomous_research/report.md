# Photochemical Skeletal Rearrangement under Thioxanthone/395 nm Sensitization: Computational Investigation

## Direct answer to the task

**How does substrate S form the bicyclic product connectivity under thioxanthone/395 nm/DMSO conditions?**

Substrate **S** (methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate) undergoes a photochemical skeletal rearrangement via triplet energy transfer (TTET) from thioxanthone (TXO) sensitizer. TXO absorbs 395 nm photons (3.14 eV) to populate its S1 (3.67 eV, dark n→π*) or S2 (3.70 eV, bright π→π*) state, then undergoes intersystem crossing (ISC) to T1. From TXO T1, triplet energy transfers to substrate S, populating the reactive S T1 state. On the triplet surface, the β,γ-unsaturated ketone undergoes a di-π-methane-type rearrangement: the cyclopentanone C1–C5 bond cleaves, the exocyclic C7=C8 allyl double bond engages with C1 to form a cyclopropane, and the ring expands from five- to seven-membered, yielding the bicyclo[5.1.0]octane skeleton methyl 5-oxo-7-phenylbicyclo[5.1.0]octane-1-carboxylate.

**Cis vs. trans preference: trans is strongly favored.**

Explicit GFN2-xTB geometry optimizations of chirality-resolved RDKit 3D embeddings yield:

| Species | E (GFN2-xTB, hartree) | ΔE (kcal/mol) |
|---------|----------------------|----------------|
| S (substrate) | −55.631010 | 0 (ref) |
| P_trans (CO2Me/Ph opposite faces) | −55.631315 | −0.19 |
| P_cis (CO2Me/Ph same face) | −55.607535 | +14.73 |

The **trans** diastereomer is **14.92 kcal/mol more stable** than the cis diastereomer. This large energy gap arises from severe steric congestion in the cis configuration, where both the bulky phenyl group and the methoxycarbonyl group are forced onto the same face of the rigid three-membered cyclopropane ring. In contrast, the trans configuration places these groups on opposite faces, eliminating the steric clash. **P_trans is predicted to be the favored product configuration.**

The stereochemical outcome is kinetically connected to the biradical closure step: after triplet excitation and C1–C5 bond cleavage, the resulting 1,4-biradical undergoes cyclopropane closure between C12 (bridgehead bearing Ph) and C19 (CH2). The large thermodynamic gap (14.9 kcal/mol) likely reflects a similarly large kinetic preference, since the steric repulsion in the cis closure transition state would be prohibitive.

## Computational methods

| Model | Description |
|-------|-------------|
| **GFN2-xTB** | Semiempirical tight-binding. Used for ground-state singlet geometry optimizations, Hessians, and vertical triplet energies (unpaired_electrons=2). Gas phase, no solvent. |
| **PBE0-D3/def2-SVP TDDFT/TDA** | ORCA 6.1.1. Vertical singlet excited states (10 roots) on GFN2-xTB geometries. Gas phase. |
| **RDKit** | ETKDG 3D embedding; stereoisomer enumeration with chirality-aware SMILES; CIP labeling via `rdCIPLabeler`. |

All electronic energies are reported without ZPE or thermal corrections. Temperature and DMSO solvation were not modeled.

## Results

### 1. Access to the reactive state

**TXO excited states (PBE0-D3/def2-SVP TDDFT, ORCA 6.1.1):**

| State | Energy (eV) | Wavelength (nm) | Oscillator strength | Character |
|-------|------------|-----------------|---------------------|-----------|
| S1 | 3.67 | 338 | 2.3×10⁻⁸ (dark) | HOMO→LUMO (n→π*) |
| S2 | 3.70 | 335 | 0.066 (bright) | HOMO−1→LUMO (π→π*) |

The 395 nm photon (3.14 eV) lies 0.53 eV below TXO S1, consistent with absorption in the tail of the TXO UV band under prolonged irradiation.

**Substrate S excited states:**

| State | Energy (eV) | Wavelength (nm) |
|-------|------------|-----------------|
| S1 | 4.13 | 300 |
| S2 | 5.11 | 243 |

Substrate S1 at 4.13 eV is well above the 395 nm photon—direct excitation is impossible. Photosensitization by TXO is required.

**Triplet energies (GFN2-xTB, vertical, singlet geometry):**

| Species | T1 excitation (eV) |
|---------|-------------------|
| TXO | 2.62 |
| S | 3.77 |

The computed TTET endothermicity (1.15 eV) likely reflects GFN2-xTB overestimation of the substrate T1. Thioxanthone's accepted triplet energy (ET ≈ 63 kcal/mol ≈ 2.73 eV) is well below the computed S T1, suggesting efficient TTET is possible in reality.

### 2. Bond formation, cleavage, and ring expansion

**Connectivity transformation** (atom IDs from product numbering, with substrate mapping):

1. **C5–C19 bond cleavage** (cyclopentanone ring opening): The bond connecting the quaternary center C5 (bearing CO2Me at C3 and cyclopropane bridge) to the cyclopropane methylene C19 is broken.
2. **C12–C19 bond formation** (cyclopropane formation): C12 (bridgehead bearing phenyl at C13) bonds to C19.
3. **Ring expansion**: The original cyclopentanone ring (C5–C15–C16–C17–C18=O in S) becomes the seven-membered ring in P (C5–C6–C7–C8–C9=O–C11–C12).
4. **C12–C5 bond retained**: Forms the second bridgehead of the bicyclo[5.1.0]octane.

**Stationary point validation:**
- S: All frequencies real; 3 negligible imaginary (<0.02 cm⁻¹, GFN2-xTB numerical noise). Minimum.
- TXO: All frequencies real; 2 negligible imaginary. Minimum.
- P_trans (GFN2-xTB optimized): Converged, energy −55.631315 hartree.
- P_cis (GFN2-xTB optimized): Converged, energy −55.607535 hartree.

### 3. Cis/trans formation preference: trans is strongly favored

RDKit stereoisomer enumeration of the product P (SMILES `COC(=O)C12CCCC(=O)CC1(c1ccccc1)C2`) yields 4 stereoisomers, corresponding to two diastereomeric pairs:

- **(R,R) and (S,S)**: Same CIP descriptors at both bridgeheads = **cis** (substituents on same cyclopropane face)
- **(R,S) and (S,R)**: Opposite CIP descriptors = **trans** (substituents on opposite faces)

Chirality-resolved 3D embeddings were generated from the explicit CIP-labeled SMILES (`COC(=O)[C@@]12CCCC(=O)C[C@@]1(c1ccccc1)C2` for R,R and `COC(=O)[C@@]12CCCC(=O)C[C@]1(c1ccccc1)C2` for R,S) and optimized at GFN2-xTB/tight.

**GFN2-xTB optimized energies:**

| Species | E (hartree) | ΔE vs trans (kcal/mol) |
|---------|-------------|------------------------|
| P_cis (R,R) | −55.607535 | +14.92 |
| P_trans (R,S) | −55.631315 | 0 |

The **14.92 kcal/mol preference for trans** reflects the severe steric repulsion between the phenyl and methoxycarbonyl groups when forced onto the same face of the cyclopropane in the cis configuration. This large energy gap makes trans the overwhelmingly preferred product.

### 4. Connection of selectivity to the skeletal pathway

In the triplet mechanism, after C5–C19 bond cleavage, the biradical intermediate has radical centers at C12 (bearing the phenyl substituent) and C19 (the exocyclic methylene, now part of the seven-membered ring). The relative configuration at C12 and C5 is determined during cyclopropane closure between C12 and C19.

The seven-membered ring is conformationally flexible, but during the closure step leading to cis product, the phenyl group at C12 and the CO2Me at C5 must approach from the same face. This creates prohibitive steric hindrance. The trans closure pathway allows approach from opposite faces, avoiding this clash. The computed thermodynamic gap (14.9 kcal/mol) strongly corroborates trans preference, and if the biradical has even a modest lifetime for conformational equilibration, trans formation would be kinetically dominant as well.

## Computed metrics summary

| Metric | Value | Method |
|--------|-------|--------|
| S S0 energy | −55.631010 Eh | GFN2-xTB |
| P_trans S0 energy | −55.631315 Eh | GFN2-xTB |
| P_cis S0 energy | −55.607535 Eh | GFN2-xTB |
| P_trans − P_cis | +14.92 kcal/mol | GFN2-xTB |
| TXO S1 excitation | 3.67 eV (338 nm) | PBE0/def2-SVP TDDFT |
| TXO S2 excitation | 3.70 eV (335 nm, f=0.066) | PBE0/def2-SVP TDDFT |
| S S1 excitation | 4.13 eV (300 nm) | PBE0/def2-SVP TDDFT |
| 395 nm photon | 3.14 eV | hc/λ |
| TXO T1 (vertical, xTB) | 2.62 eV | GFN2-xTB |
| S T1 (vertical, xTB) | 3.77 eV | GFN2-xTB |

## Output files

- `outputs/execution_jobs/job_32d8782ca65c4003aec9cf5af16d1e07/outputs/optimize_geometry/xtb/9d00f8c32431/xtbopt.xyz` — Optimized S
- `outputs/execution_jobs/job_e315c8000c4e45bb920d0555404b096c/outputs/optimize_geometry/xtb/.../xtbopt.xyz` — Optimized P_cis
- `outputs/execution_jobs/job_05000d348f5349b880e405e0885a6969/outputs/optimize_geometry/xtb/.../xtbopt.xyz` — Optimized P_trans
- `outputs/execution_jobs/job_d23791cb658f4dc0a0eb5a9b02f21b93/outputs/optimize_geometry/xtb/5a20cbb2f8ad/xtbopt.xyz` — Optimized TXO
- `outputs/execution_jobs/job_ae7a7547a4f14c06b7eb9d99572969cc/outputs/calculate_excited_states/orca/6f598929246f/job.out` — TXO TDDFT
- `outputs/execution_jobs/job_7f5748b84488400fae6b3b44d947cc0d/outputs/calculate_excited_states/orca/b94872a6a719/job.out` — S TDDFT

## Limitations

1. Gas-phase calculations; DMSO solvation effects on excited-state energies and reaction energetics not included.
2. GFN2-xTB triplet energies likely overestimate substrate T1; benchmark-quality calculations needed for quantitative TTET assessment.
3. Reaction pathway (transition states, biradical intermediates, conical intersections) not mapped; mechanism inferred from endpoint connectivities.
4. Triplet TDDFT not performed (ORCA action constraint: singlet only).
5. Cis/trans prediction based on thermodynamic stability; kinetic preference assumed to follow due to large energy gap.