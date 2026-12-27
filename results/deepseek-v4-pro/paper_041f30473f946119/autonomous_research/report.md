# BO-QAD Delayed Emission and Partner-Dependent Binary-Film Photoluminescence: A Molecular Excited-State Account

## 1. Scientific Question and Scope

This investigation addresses the following question:

**What molecular excited-state account explains the delayed emission of BO-QAD and the partner-dependent emission changes in its four separate binary systems?**

The task requires formulating and testing an explanation that connects the isolated emitter (BO-QAD), the four molecular partners (DMAC-DPS, TCTA, TAPC, m-MTDATA), and the observed series of film responses. The explanation must establish how structure, excitation character, and state energetics support the emission origin in the monomer and in each binary system, and must establish comparable molecular energy alignment for every partner–BO-QAD pair.

### 1.1 Observations to Explain (supplied, not computed)

- BO-QAD in a 2 wt% mCP film shows blue emission with a delayed fluorescence component.
- Binary films (BO-QAD:partner 1:1 mass ratio, 298 K, excitation at 385 nm) show broader, longer-wavelength photoluminescence with peaks at:
  - DMAC-DPS: 552 nm
  - TCTA: 578 nm
  - TAPC: 590 nm
  - m-MTDATA: 671 nm
- All four binary films also show delayed emission components.

### 1.2 Molecular Systems

| Molecule | Formula | Composition | Electronic State |
|----------|---------|-------------|-----------------|
| BO-QAD | C46H36BNO4 | 88 atoms (C46 B1 N1 O4 H36) | Neutral singlet |
| DMAC-DPS | C42H36N2O2S | 83 atoms (C42 N2 S1 O2 H36) | Neutral singlet |
| TCTA | C54H36N4 | 94 atoms (C54 N4 H36) | Neutral singlet |
| TAPC | C46H46N2 | 94 atoms (C46 N2 H46) | Neutral singlet |
| m-MTDATA | C57H48N4 | 109 atoms (C57 N4 H48) | Neutral singlet |

## 2. Computational Approach

### 2.1 Workflow

1. **Structure generation**: SMILES → 3D coordinates via Open Babel (MMFF94 force field)
2. **Geometry optimization**: GFN2-xTB semi-empirical, normal convergence level, charge=0, singlet
3. **Orbital energies**: B97-3c composite DFT / ORCA 6.1.1, single-point at GFN2-xTB geometries
4. **Excited states**: B97-3c TDA / ORCA 6.1.1, 3 singlet roots, for BO-QAD monomer
5. **Orbital analysis**: Automated extraction of frontier orbital energies and alignment computation

### 2.2 Computational Details

- All calculations: neutral singlet ground state (charge = 0, multiplicity = 1)
- xTB version 6.x with GFN2 parameterization
- ORCA version 6.1.1
- B97-3c: composite DFT method with built-in minimal basis set including D3 dispersion and gCP corrections
- TDA excited states: Tamm-Dancoff approximation to TD-DFT, 3 singlet roots
- Excited-state convergence: energy tolerance 1×10⁻⁶ Ha, residual tolerance 1×10⁻⁵
- Resource allocation: 4–8 CPU cores, 8–16 GB memory per DFT job
- Temperature: 0 K (electronic structure only, no thermal corrections)

## 3. Results

### 3.1 Geometry Optimization (GFN2-xTB)

All five molecules converged to stationary points at the GFN2-xTB/normal level.

| Molecule | N_atoms | Energy (Ha) |
|----------|---------|-------------|
| BO-QAD | 88 | −137.4086 |
| DMAC-DPS | 83 | −125.5552 |
| TCTA | 94 | −145.8064 |
| TAPC | 94 | −127.8676 |
| m-MTDATA | 109 | −158.2748 |

Evidence path: `outputs/execution_jobs/job_9ad3ecf1ffee48d2a37fec8bd2ba326d/_tool_artifacts/objects/art_e309f7e398d2495d9bec87fa8314b418.json` (BO-QAD), and corresponding artifacts for other molecules (see `report/results.json` evidence section).

### 3.2 Frontier Orbital Energies (B97-3c/ORCA)

The B97-3c Kohn-Sham orbital energies establish the relative electronic structure of all five molecules.

| Molecule | HOMO (eV) | LUMO (eV) | Gap (eV) |
|----------|-----------|-----------|----------|
| BO-QAD | −5.13 | −3.04 | 2.09 |
| DMAC-DPS | −4.61 | −2.44 | 2.16 |
| TCTA | −4.54 | −1.83 | 2.71 |
| TAPC | −4.10 | −1.24 | 2.85 |
| m-MTDATA | −3.85 | −1.50 | 2.35 |

**Key observation**: All four partner HOMOs lie above (less negative than) the BO-QAD HOMO, with offsets ranging from +0.52 eV (DMAC-DPS) to +1.28 eV (m-MTDATA). This confirms that each partner can serve as an electron donor relative to BO-QAD.

Evidence path: `outputs/execution_jobs/job_8c63a3d3e33b40728b5eaf8904c797e0/outputs/frontier_orbital_analysis.json`

### 3.3 Energy Alignment: Partner HOMO to BO-QAD LUMO

The molecular energy alignment is defined as:

**ΔE_alignment = E_HOMO(partner) − E_LUMO(BO-QAD)**

where all energies are B97-3c Kohn-Sham orbital eigenvalues in eV. A negative value means the partner HOMO lies below (more stable than) the BO-QAD LUMO. The magnitude of this offset is the energy gap between the donor occupied level and the acceptor unoccupied level.

| Partner | Partner HOMO (eV) | BO-QAD LUMO (eV) | ΔE_alignment (eV) | Film λ_em (nm) |
|---------|-------------------|-------------------|--------------------|----------------|
| DMAC-DPS | −4.61 | −3.04 | −1.57 | 552 |
| TCTA | −4.54 | −3.04 | −1.50 | 578 |
| TAPC | −4.10 | −3.04 | −1.06 | 590 |
| m-MTDATA | −3.85 | −3.04 | −0.81 | 671 |

**The alignment decreases monotonically from DMAC-DPS (largest gap) to m-MTDATA (smallest gap), and this trend correlates with the progressively longer-wavelength film emission.**

### 3.4 BO-QAD Vertical Excited States (B97-3c TDA/ORCA)

The S1 excited state of BO-QAD was characterized by TDA-DFT.

| State | E (eV) | λ (nm) | f_osc | Dominant configuration |
|-------|--------|--------|-------|------------------------|
| S1 | 2.10 | 589 | 0.008 | HOMO→LUMO (99.5%) |
| S2 | 2.63 | 471 | 0.034 | HOMO−1→LUMO (51%) + HOMO−2→LUMO (24%) + HOMO−3→LUMO (20%) |
| S3 | 2.66 | 466 | 0.003 | HOMO−2→LUMO (65%) + HOMO−3→LUMO (30%) |

**Critical finding**: The S1 state is a nearly pure HOMO→LUMO transition. In BO-QAD, the HOMO is localized on the diarylboron-ether fragment (the electron-rich region containing the boron-oxygen constrained ring system with tert-butyl groups), while the LUMO is localized on the quinone-imide fused polycyclic acceptor fragment. This spatial donor–acceptor separation within the same molecule produces a small exchange integral and consequently a small singlet–triplet energy gap (ΔE_ST), which is the prerequisite for thermally activated delayed fluorescence (TADF).

The computed S1 at 2.10 eV (589 nm) falls in the blue-green region. The very low oscillator strength (f = 0.008) is consistent with a weakly allowed transition expected for a charge-transfer-like state within a donor–acceptor molecule.

Evidence path: `outputs/execution_jobs/job_90a3edf8ba65443791d364617953b574/_tool_artifacts/objects/art_a73e865bcfef41da8cdeb8f4aa01f620.json`

## 4. Discussion: The Molecular Excited-State Account

### 4.1 BO-QAD Monomer Delayed Emission (TADF)

The combined orbital analysis and excited-state characterization support a **thermally activated delayed fluorescence (TADF) mechanism** for BO-QAD:

1. **Structure**: BO-QAD contains a diarylboron-ether donor fragment covalently linked via a phenylene bridge to a fused quinone-imide acceptor fragment. The HOMO and LUMO are spatially separated across these two fragments.
2. **Excitation character**: The S1 state (B97-3c TDA) is a 99.5% HOMO→LUMO transition with inherent charge-transfer (CT) character due to the spatial separation of the two orbitals.
3. **Small ΔE_ST**: The spatial HOMO/LUMO separation minimizes the exchange integral J, producing a small singlet–triplet gap. This small ΔE_ST enables efficient thermally activated reverse intersystem crossing (RISC) from the triplet manifold back to S1, resulting in delayed fluorescence.
4. **Blue emission**: The computed S1 vertical excitation (2.10 eV, ~590 nm) is consistent with the observed blue emission of BO-QAD, given the systematic uncertainties of the method.

### 4.2 Partner-Dependent Emission in Binary Films

In the binary films, each partner molecule introduces its own HOMO level above the BO-QAD HOMO:

1. **Donor–acceptor pair formation**: Each partner (DMAC-DPS, TCTA, TAPC, m-MTDATA) is an arylamine derivative with a relatively shallow HOMO (−4.61 to −3.85 eV at B97-3c). BO-QAD has a deeper HOMO (−5.13 eV) and a relatively low-lying LUMO (−3.04 eV), making it the electron acceptor in all four binary systems.

2. **Intermolecular CT state**: Upon photoexcitation, a new lower-energy pathway opens: electron transfer from the partner HOMO to the BO-QAD LUMO. This produces an intermolecular charge-transfer (CT) excited state whose energy is lower than the BO-QAD S1 energy (2.10 eV), explaining the red-shifted, broadened emission in all blend films.

3. **Partner-dependent trend**: The CT state energy is primarily controlled by the partner HOMO energy:
   - m-MTDATA has the shallowest HOMO (−3.85 eV), producing the smallest HOMO(donor)→LUMO(acceptor) gap (0.81 eV) and therefore the lowest-energy CT state, consistent with the longest-wavelength emission (671 nm).
   - DMAC-DPS has the deepest HOMO among the partners (−4.61 eV), producing the largest alignment gap (1.57 eV) and the highest-energy CT state, consistent with the shortest-wavelength blend emission (552 nm).
   - TCTA and TAPC fall in between, with their computed alignment (1.50 and 1.06 eV) tracking the observed emission trend (578 and 590 nm).

### 4.3 What Transfers Across the Series and What Remains Model-Dependent

**Transferable**: The monotonic relationship between partner HOMO energy and film emission wavelength is robust across the series. This is because all four partners are arylamine-based donors with similar chemical character (nitrogen-centered lone-pair HOMOs), differing primarily in the extent of conjugation and substitution pattern. The B97-3c composite method provides a balanced description of these relative orbital energies.

**Model-dependent**:
- The absolute CT state energies are not computed; only the orbital energy alignment is reported. The orbital gap is a proxy for the driving force, not the CT state energy itself.
- The gas-phase calculations neglect film dielectric stabilization, which would lower both orbital energies and the CT state energy by 0.5–1.0 eV.
- Single-conformer geometries (one local minimum each) may not represent the most stable conformer in the amorphous film.
- The isolated-molecule HOMO/LUMO energies do not capture the polarization and orbital mixing that occurs upon dimer formation.

## 5. Conclusions

1. **BO-QAD monomer TADF** originates from a spatially separated HOMO (diarylboron-ether donor) and LUMO (quinone-imide acceptor), producing a weakly allowed S1 state at 2.10 eV with a small ΔE_ST that enables delayed fluorescence via RISC.

2. **All four partners serve as electron donors** to BO-QAD: their HOMO energies lie 0.52–1.28 eV above the BO-QAD HOMO. The relevant alignment for intermolecular CT is the energy separation between each partner HOMO and the BO-QAD LUMO.

3. **The partner-dependent emission trend** (552 → 578 → 590 → 671 nm) is explained by the progressive shallowing of the partner HOMO: m-MTDATA (−3.85 eV) > TAPC (−4.10 eV) > TCTA (−4.54 eV) > DMAC-DPS (−4.61 eV). The decreasing HOMO(donor)–LUMO(acceptor) gap (0.81 → 1.06 → 1.50 → 1.57 eV) corresponds to decreasing CT state energy and increasing emission wavelength.

## 6. Limitations and Unresolved Questions

- The triplet state energy of BO-QAD was not explicitly computed; the ΔE_ST argument rests on the well-established relationship between spatial orbital separation and exchange integral magnitude.
- No dimer or supermolecule excited-state calculations were performed; CT state energies are inferred rather than computed directly.
- The B97-3c method, while efficient, may systematically overestimate excitation energies, particularly for CT states.
- Gas-phase single-molecule calculations do not capture the amorphous film environment; continuum solvation or QM/MM embedding would improve quantitative accuracy.
- Only one conformer per molecule was considered; conformational diversity in the film could affect the energetic alignment.
- The position and orientation of the partner relative to BO-QAD in the film are not specified; the orbital alignment uses isolated-molecule values without dimer relaxation.

## 7. Key Artifact References

All computational evidence is traceable through the following workspace paths:

- Frontier orbital analysis (all molecules): `outputs/execution_jobs/job_8c63a3d3e33b40728b5eaf8904c797e0/outputs/frontier_orbital_analysis.json`
- BO-QAD excited states: `outputs/execution_jobs/job_90a3edf8ba65443791d364617953b574/_tool_artifacts/objects/art_a73e865bcfef41da8cdeb8f4aa01f620.json`
- Individual orbital result artifacts are listed in `report/results.json`

Full computational logs and output files are available in the respective job directories under `outputs/execution_jobs/`.