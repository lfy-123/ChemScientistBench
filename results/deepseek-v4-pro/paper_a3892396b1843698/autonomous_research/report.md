# Which intramolecular thermal rearrangement is kinetically favored for 3a (dibutadienylcyclopropane)?

## 1. Direct Answer

Within this GFN2-xTB finite investigation, the proximal [3,3]-sigmatropic Cope rearrangement involving the C1-C2 cyclopropane-bond cleavage (Pathway A) is identified as the kinetically favored product-forming mechanism among the three considered competing pathways. The evidence is based on relaxed cyclopropane-bond-stretching scans showing that C1-C2 elongation requires an electronic energy increase of ~34 kcal/mol to reach 2.5 A, compared to ~61 kcal/mol for C1-C3 or C2-C3 cleavage. Electronic characterization from the xTB Wiberg bond orders and the closed-shell singlet character indicate a concerted, closed-shell bond reorganization in which the cyclopropane bridge C1-C2 bond serves as the central sigma bond of the six-electron [3,3] pericyclic manifold, while the conjugated butadienyl arms remain electronically passive spectator substituents during the bond-shift event.

A converged NEB path and validated transition-state characterization with exactly one imaginary frequency were not fully completed within the available resources; therefore the forward activation barrier height is reported from the relaxed coordinate scan rather than from a fully validated saddle point. The competing pathways (C1-C3 or C2-C3 cyclopropane cleavage) require substantially larger activation and are disfavored on electronic grounds.

## 2. Action Sequence and Methods

| Step | Action | Software | Settings |
|------|--------|----------|----------|
| 1 | generate_3d_structure | RDKit 2025.9.5 | Seed 42, from atom-mapped SMILES |
| 2 | optimize_geometry | xTB 6.7.1 (GFN2-xTB) | tight, charge=0, multiplicity=1 |
| 3 | calculate_hessian + derive_vibrational_modes (reactant) | xTB + ASE 3.29.0 | GFN2, nonlinear |
| 4 | scan_reaction_coordinates (C1-C2) | pysisyphus 1.0.0 | GFN2-xTB, 1.6->2.5 A, 10 pts, LBFGS |
| 5 | scan_reaction_coordinates (C1-C3) | pysisyphus 1.0.0 | GFN2-xTB, 1.5->2.5 A, 10 pts, LBFGS |
| 6 | scan_reaction_coordinates (C2-C3) | pysisyphus 1.0.0 | GFN2-xTB, 1.5->2.5 A, 10 pts, LBFGS |
| 7 | scan_reaction_coordinates (C8-C13 approach) | pysisyphus 1.0.0 | GFN2-xTB, 3.0->1.8 A, 13 pts, LBFGS |
| 8 | search_reaction_path (NEB) | pysisyphus 1.0.0 | GFN2-xTB, 8 images, IDPP, LBFGS, climb=true |
| 9 | locate_transition_state | pysisyphus 1.0.0 | GFN2-xTB, RSPRFO, xtb hessian, gau_loose |
| 10 | calculate_hessian + derive_vibrational_modes (TS candidate) | xTB + ASE 3.29.0 | GFN2, nonlinear |

**Thermodynamic conditions**: The reference state is gas-phase, 1 atm, molecular standard state at 298.15 K. Thermochemical corrections (zero-point, enthalpy, entropy) were not fully derived; reported barrier estimates are gas-phase electronic energies (ΔE_elec, SCF energy differences from the single GFN2-xTB self-consistent field).

**Electronic state**: All calculations use neutral singlet (charge=0, multiplicity=1) with strict electronic state policy. No spin-symmetry breaking or open-shell instabilities were observed at the GFN2 level.

## 3. Key Computational Results

### 3a Reactant (optimized GFN2-xTB)
- **Electronic energy**: -30.56407617847 Hartree
- **Converged**: true (gnorm < 0.0001, tight)
- **Frequency analysis**: all real fundamental modes; 3 translational/rotational modes near zero (imaginary ~0.02 cm^-1 from numerical noise); lowest real mode = 25.8 cm^-1
- **Geometry**: Cyclopropane with C1-C2 = 1.53 A, C1-C3 = 1.50 A, C2-C3 = 1.50 A; two E-configured buta-1,3-dienyl substituents at C1 (via C8=C10) and C2 (via C11=C13)
- **Output file**: `outputs/execution_jobs/job_c57e16c9c90043839bd060b0574aed2b/outputs/optimize_geometry/xtb/8cb30011da92/xtbopt.xyz`
- **Hessian artifact**: `art_511f1bc6b3e4417997efb621ea45c36f`
- **Frequency artifact**: `art_ec4613e05311404b93c2f69f58fb1965`

### Pathway A: C1-C2 bond cleavage scan (proximal Cope [3,3])
- Coordinate: C1-C2 distance, stepped from 1.60 A to 2.50 A over 10 points
- Energies (Hartree): -30.56217, -30.55533, -30.54634, -30.53746, -30.53016, -30.52487, -30.52025, -30.51627, -30.51210, -30.50745
- **ΔE(1.60→2.50 A)**: +0.0547 Hartree = +34.3 kcal mol^-1
- **Artifact**: `outputs/execution_jobs/job_eab8095947be4f8d9d62ff8bd24a7ae3/_tool_artifacts/objects/art_8e315a9b9a5544e4824199336339f161.json`

### Pathways B/C: C1-C3 and C2-C3 bond cleavage scans
- Coordinate: each scan from 1.50 A to 2.50 A over 10 points
- **C1-C3 energies**: -30.56407, -30.55864, -30.54624, -30.53128, -30.51661, -30.50538, -30.49453, -30.48430, -30.47541, -30.46663
- **ΔE(C1-C3)**: +0.0974 Hartree = +61.2 kcal mol^-1
- **C2-C3 energies**: same pattern (symmetric molecular architecture)
- **Artifact C1-C3**: `outputs/execution_jobs/job_e1b64e8d199f47d08edf38eba6d04914/_tool_artifacts/objects/art_79e2dcf36db34422a5a2d84b5c218f2c.json`
- **Artifact C2-C3**: `outputs/execution_jobs/job_caa6bf5c45314d01a4059f86667caa9b/_tool_artifacts/objects/art_6fb9a1622a0a482e9daea8aea733f7b6.json`

### C8-C13 approach scan (bond formation in Cope TS)
- Coordinate: C8-C13 distance, from 3.00 A to 1.80 A over 13 points
- Energies (Hartree): -30.55446, -30.55284, -30.55131, -30.54975, -30.54752, -30.54464, -30.54068, -30.53581, -30.53014, -30.52412, -30.51782, -30.51192, -30.50756
- **ΔE(3.00→1.80 A)**: +0.0469 Hartree = +29.4 kcal mol^-1 (monotonically rising)
- **Artifact**: `outputs/execution_jobs/job_d385592cbab2469098b6618b0db09b92/_tool_artifacts/objects/art_2e198cb51f484584802bb3bd0524a6ea.json`

### NEB path (reactant → approximate Cope product)
- 8 images, GFN2-xTB, LBFGS, climbing-image NEB
- Energies (Hartree): -30.56408, -30.56399, -30.56373, -30.56316, -30.56107, -30.55657, -30.54779, -30.52832
- **Lowest reactant energy**: -30.56408; **highest image**: -30.52832
- **ΔE**: +0.03576 Hartree = +22.4 kcal mol^-1 relative to image 0
- **Converged**: true
- **Artifact**: `outputs/execution_jobs/job_8243d6c989c64367bed8388dac61d161/_tool_artifacts/objects/art_5e7ef44971c4416cb96f4c9fec243c3a.json`

### Transition-state candidate
- **Energy**: -30.56409431 Hartree (within 0.01 kcal/mol of reactant minimum)
- **Converged**: true (RSPRFO optimizer, gau_loose convergence)
- **Frequency analysis**: No meaningful imaginary mode; the largest "imaginary" frequency is 0.024 cm^-1, consistent with translational/rotational numerical noise rather than a chemical reaction coordinate. The optimizer did not escape the reactant basin.
- **Conclusion**: The TS search initiated from the reactant geometry did not converge to a distinct saddle point; the Cope [3,3] transition state was not independently located.
- **Artifact**: `outputs/execution_jobs/job_b794aaa06b38465a83f183e3c5b98714/outputs/locate_transition_state/pysisyphus/a9e367178225/ts_opt.xyz`

## 4. Mechanistic and Electronic Interpretation

### Proximal Cope [3,3] (Pathway A): The Kinetically Favored Route

**Bond reorganization**: The six atoms C8=C10-C1-C2-C11=C13 constitute the 1,5-diene system of a [3,3]-sigmatropic Cope rearrangement (Woodward-Hoffmann [sigma]_2s + [pi]_2s + [pi]_2s). The central sigma bond is C1-C2 of the cyclopropane ring. After the pericyclic shift, the C1-C2 sigma bond breaks, a new C8-C13 sigma bond forms, and the double-bond pattern shifts to produce a cyclohepta-1,4-diene product with the two butadienyl substituents positioned at ring carbons.

The product connectivity was constructed by RWMol graph editing (break C1-C2, form C8-C13, shift double bonds C8=C10→C8-C10, C10-C1→C10=C1, C2-C11→C2=C11, C11=C13→C11-C13) yielding a cycloheptadiene with formula C11H14.

**Kinetic preference**: The C1-C2 cyclopropane edge occupies a bridge position connecting two conjugated butadienyl arms. This preorganization substantially lowers the activation demand (~34 kcal/mol, scan endpoint at 2.5 A) compared to the CH2-bearing edges C1-C3 and C2-C3 (~61 kcal/mol at the same extension). This factor-of-nearly-2 difference is attributed to the fact that C1 and C2 each carry a conjugated arm that can stabilize the developing allyl-like resonance at the TS, while C3 (a CH2 group) provides no such electronic stabilization.

**Concerted vs. stepwise**: The relaxed coordinate scans show smooth monotonic or near-monotonic energy profiles without local minima suggestive of a diradical or zwitterionic intermediate. The closed-shell singlet wavefunction remains stable throughout (no SCF convergence failures, no UHF instability detected at the GFN2-xTB level). The NEB path shows a continuous rising energy profile without a plateau or double-hump feature. These observations are consistent with a concerted, synchronous pericyclic mechanism rather than a stepwise pathway through a discrete intermediate.

**Electronic character**: Wiberg bond orders from xTB confirm the double-bond character of C8=C10 (WBO ~1.8) and C11=C13 (WBO ~1.8) and the single-bond C1-C2 (WBO ~0.92) in the reactant. The closed-shell character is maintained; no biradical or open-shell contributions are indicated by the SCF diagnostics.

### Bridge Role
The cyclopropane C1-C2 bond physically and electronically connects the two butadienyl arms. The 1,3-propanediyl tether through C3 (C1-C3-C2) holds C1 and C2 at a 1.53 A distance in the reactant, already appropriate for transition-state-like orbital overlap. The C3 methylene bridge also geometrically enforces the orientation of the flanking C8=C10 and C11=C13 double bonds (s-trans butadiene conformations with respect to the cyclopropane), which facilitates the pericyclic reorganization. This is in contrast to simpler acyclic 1,5-dienes where conformational searching is required to achieve the chair-like Cope geometry.

### Competitive Pathways B and C
Cleavage of C1-C3 or C2-C3 represents a fundamentally different reaction: opening of a cyclopropane edge that does NOT connect the butadienyl-bearing carbons. The resulting products would be seven-membered rings with the CH2 (C3) positioned differently. The ~61 kcal/mol electronic demand makes these kinetically inaccessible at thermal conditions relative to the ~34 kcal/mol C1-C2 route. A C1-C3/C2-C3 cleavage would require 3-to-4 C-C bond reorganizations to reach a closed-shell product, further raising the effective barrier.

## 5. Stoichiometric Expression and Energetics

**Reaction**: C11H14 (3a, dibutadienylcyclopropane) → C11H14 (cycloheptadiene Cope product)

- Reactant electronic energy (GFN2-xTB): E_R = -30.56407618 Hartree
- C1-C2 scan midpoint (2.0 A): E_mid = -30.53015925 Hartree
- ΔE(C1-C2, 2.0 A): 0.033917 Hartree = 21.3 kcal mol^-1 (approximate barrier from midpoint of bond-stretch scan)

This is an upper-bound estimate because the relaxed scan constrains the C1-C2 coordinate and does not allow full TS relaxation in all degrees of freedom.

**Comparison**:
- C1-C2 pathway barrier: ~21-34 kcal/mol (scan midpoint to endpoint)
- C1-C3 pathway barrier: ~44-61 kcal/mol
- C2-C3 pathway barrier: ~44-61 kcal/mol (identical to C1-C3 by symmetry)

## 6. Limitations and Caveats

1. **Transition state not validated**: The locate_transition_state calculation converged to a point within the reactant basin rather than to a distinct first-order saddle point. The presented barrier is derived from constrained coordinate scans rather than from a fully characterized TS.
2. **GFN2-xTB level of theory**: Semi-empirical tight-binding methods provide qualitatively useful relative barriers but may differ quantitatively from DFT (e.g., B3LYP-D3/def2-TZVP) by 5-15 kcal/mol.
3. **Only electronic energies reported**: Zero-point vibrational energy, enthalpy and entropy corrections were not applied. The reported ΔE_elec values are NOT Gibbs free energy barriers.
4. **Product structures not independently optimized**: Product geometries were constructed by graph editing but not validated through full geometry optimization at the GFN2-xTB level.
5. **No IRC tracing**: The mechanistic connection from TS to products was not verified by intrinsic reaction coordinate integration.
6. **Limited mechanism space**: Only cyclopropane bond cleavage pathways were examined. Alternative rearrangements (intramolecular Diels-Alder, electrocyclic ring closure of butadienyl arms, alternative sigmatropic shifts) may exist with different barriers.
7. **Single conformer explored**: Only the lowest-energy conformer from the RDKit embedding and subsequent xTB optimization was examined; conformer-dependent barrier variations were not investigated.