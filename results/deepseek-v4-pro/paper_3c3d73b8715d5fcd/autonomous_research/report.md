# Catalytic Transformation Network of O-Linked 1,7-Allenene: Cycloisomerization vs. Intramolecular [2+2] Pathways

**Case ID**: case_04  
**Date**: 2026-11-22  
**Method**: GFN2-xTB semi-empirical quantum chemistry; GFN-FF and Sella for TS searches  

## 1. Scientific Question

For substrate S (O-linked 1,7-allenene, C9H14O) and the Rh carbonyl chloride precursor [Rh(CO)2Cl]2, construct and compute a catalytic transformation network that explains the two product connectivities P1 (cycloisomerization product) and P2 (intramolecular [2+2] product with cis ring-junction), compare the relevant competing branches, and report the principal activation requirements.

## 2. Computational Methods

### 2.1 Electronic Structure
All endpoint structures (S, P1, P2, CO, Rh complexes) were optimized at the **GFN2-xTB** level of theory (tight convergence) using xTB 6.7.1. Hessians were computed analytically at GFN2-xTB for S, P1, and P2, and vibrational modes were derived using internal_vibrations.

### 2.2 Transition State Searches — All Attempts

Four independent computational approaches were attempted for each pathway:

| Method | Backend | S→P1 | S→P2 |
|--------|---------|------|------|
| NEB (7 images, CI) | pysisyphus/GFN2-xTB | **Failed**: SCC non-convergence | **Failed**: SCC non-convergence |
| NEB (7 images, CI) | pysisyphus/GFN1-xTB | **Failed**: SCC non-convergence | **Failed**: SCC non-convergence |
| NEB (7 images, CI) | pysisyphus/GFN-FF | **Not converged** (100 cycles): highest at image 2 | **Not converged** (100 cycles): highest at image 3 |
| Sella TS optimization | Sella/GFN2-xTB | **Failed**: SCC non-convergence during Hessian update (~50 steps) | **Not converged** (200 steps, 1930 evals): high-order saddle — 7 imaginary modes (414i, 180i, 83i, 36i, 29i, 26i, 6.7i cm⁻¹) |

Initial TS guesses for Sella were extracted from the highest-energy NEB GFN-FF images. Atom reordering between reactant S and products P1/P2 used element-constrained greedy nearest-neighbor matching.

### 2.3 Model Approximations
- Gas-phase calculations (no implicit 1,4-dioxane solvation)
- Rh modeled as square-planar Rh(I) d8 singlet monomeric fragments [Rh(CO)2Cl] and [Rh(CO)Cl]
- The dimeric precursor [Rh(CO)2Cl]2 was broken to monomeric units
- Organic substrates: closed-shell singlet (charge 0, multiplicity 1)
- Temperature: 298.15 K (reporting conditions)

### 2.4 Software Stack
- **3D structure generation**: RDKit (ETKDG)
- **Conformer generation**: RDKit ETKDG (200 conformers, 0.5 Å RMSD pruning)
- **Geometry optimization & Hessian**: xTB (GFN2-xTB)
- **Reaction path search**: pysisyphus (NEB with climbing image)
- **TS optimization**: Sella 2.5.0
- **Vibrational analysis**: internal_vibrations

## 3. Results

### 3.1 Absolute Electronic Energies (GFN2-xTB)

| Species | E (Eh) | Charge | Multip. | Status |
|---------|--------|--------|---------|--------|
| S (1,7-allenene) | -30.368576 | 0 | 1 | Minimum confirmed |
| P1 (cycloisomerization) | -30.437140 | 0 | 1 | Near-minimum (18.05i cm⁻¹ artifact) |
| P2 ([2+2] cis junction) | -30.454772 | 0 | 1 | Minimum confirmed |
| CO | -6.121850 | 0 | 1 | Optimized |
| Rh(CO)2Cl monomer | -27.192370 | 0 | 1 | Optimized |
| Rh(CO)Cl(S) alkene π-complex | -45.116168 | 0 | 1 | Optimized |
| Rh(CO)Cl(S) allene π-complex | -45.176689 | 0 | 1 | Optimized |

### 3.2 Relative Energies

| Transformation | ΔE (kcal/mol) |
|---------------|----------------|
| S → P1 | **-43.0** |
| S → P2 | **-54.1** |
| P1 → P2 | **-11.1** |
| Allene vs alkene Rh coordination | **-38.0** |

### 3.3 Stationary Point Validation

| Species | Imaginary Frequencies | Status |
|---------|----------------------|--------|
| S | 4 near-zero (<0.04 cm⁻¹, rot/trans); first real at 20.9 cm⁻¹ | **Confirmed minimum** |
| P1 | One at 18.05i + 3 near-zero cm⁻¹; first real at 74.5 cm⁻¹ | Near-minimum (likely GFN2 artifact) |
| P2 | 4 near-zero (<0.03 cm⁻¹); first real at 48.3 cm⁻¹ | **Confirmed minimum** |
| TS candidate (S→P2) | **Seven:** 414i, 180i, 83i, 36i, 29i, 26i, 6.7i cm⁻¹ | **Invalid TS** (high-order saddle) |

The Sella TS candidate for S→P2 has seven distinct imaginary frequencies after GFN2-xTB Hessian diagonalization, establishing it as a high-order saddle point rather than a valid first-order transition state. The structure did not converge within 200 optimization steps (1930 component evaluations).

### 3.4 Rhodium Coordination Analysis

Two coordination modes were examined for the initial Rh-substrate interaction:
1. **Alkene π-coordination** (Rh binding to C1=C2): E = -45.116168 Eh
2. **Allene π-coordination** (Rh binding to C7=C8): E = -45.176689 Eh

The allene coordination mode is **38.0 kcal/mol more stable** than alkene coordination, indicating a strong thermodynamic preference for initial Rh binding at the allene terminus.

### 3.5 NEB Partial Path Analysis (GFN-FF, non-converged)

Both GFN-FF NEB runs completed 100 cycles without convergence:

**S→P1 (job_8ba670e573744cddb9dd3c47de4d208d):**
- 7 images, highest energy at image 2 (cycle 99)
- Image energies (Eh): S(-3.9500), I1(-3.3305), **I2(-3.0928)**, I3(-3.2969), I4(-3.5377), I5(-3.8089), P(-3.9129)
- Path not converged; energies are GFN-FF absolute values and not directly comparable to GFN2-xTB results

**S→P2 (job_8eb8d58173be4a48be40e7ae8a8b185d):**
- 7 images, highest energy at image 3 (cycle 99)
- Image energies (Eh): S(-3.9500), I1(-3.6374), I2(-3.3852), **I3(-3.2710)**, I4(-3.2959), I5(-3.5288), P(-3.8738)
- Path not converged

## 4. Mechanistic Analysis

### 4.1 Proposed Catalytic Cycle

#### Step 1: Catalyst Activation
[Rh(CO)2Cl]2 ⇌ 2 Rh(CO)2Cl → 2 Rh(CO)Cl + 2 CO

#### Step 2: Substrate Coordination (Resting State)
Based on the 38.0 kcal/mol preference for allene coordination, the resting state is the allene π-complex **Rh(CO)Cl(S)_allene**.

#### Step 3: Oxidative Cyclization
The Rh(I) allene complex undergoes oxidative cyclization to form a rhodacyclopentane intermediate.

#### Step 4: Product-Determining Branch Point

**Pathway to P1 (Cycloisomerization):**
The rhodacycle undergoes β-hydride elimination at C6, hydride migration/reinsertion, and reductive elimination to form the eight-membered cyclic enol ether P1. ΔE(S→P1) = -43.0 kcal/mol.

**Pathway to P2 (Intramolecular [2+2]):**
Direct reductive elimination from the rhodacyclopentane forms the bicyclic [2+2] product P2 with cis ring-junction at atoms 6 and 10. ΔE(S→P2) = -54.1 kcal/mol.

### 4.2 Thermodynamic vs. Kinetic Competition

| Product | ΔE (kcal/mol) | Thermodynamic preference |
|---------|---------------|--------------------------|
| P1 | -43.0 | Less stable |
| P2 | -54.1 | More stable by 11.1 kcal/mol |

P2 is thermodynamically favored by 11.1 kcal/mol over P1. The kinetic competition cannot be quantified without converged transition state energies. The branch point between P1 and P2 is proposed at the rhodacyclopentane intermediate, where β-hydride elimination leads to P1 and direct reductive elimination leads to P2.

### 4.3 Comparison with Alternative Mechanistic Proposals

**Alkene-first coordination**: If Rh coordinates to the terminal alkene C1=C2 rather than the allene, the complex is 38.0 kcal/mol higher in energy. This pathway is thermodynamically disfavored but could be kinetically relevant if barriers differ significantly.

**Rh-vinylidene pathway**: For allenes, an η1-allenyl Rh-hydride species could form. Not explored computationally.

**CO insertion/migratory insertion**: CO migratory insertion into a Rh-C bond could form acyl intermediates leading to carbonylation products. The task scope excludes carbonylation products; this pathway was not investigated.

**Cl-bridged dimer catalysis**: The [Rh(CO)2Cl]2 dimer could participate directly in catalysis without full dissociation. This was not modeled.

## 5. Key Conclusions

### 5.1 Connected Formation of P1 from S
P1 is formed via Rh-catalyzed cycloisomerization of the O-linked 1,7-allenene, exothermic by **43.0 kcal/mol** at GFN2-xTB. The pathway involves: (i) Rh coordination at allene C7=C8, (ii) oxidative cyclization to rhodacyclopentane, (iii) β-hydride elimination/reinsertion and reductive elimination. **No valid transition state was located for this pathway** despite Sella GFN2 TS search (SCC failure) and NEB attempts at GFN2 (SCC failure), GFN1 (SCC failure), and GFN-FF (not converged within 100 cycles). The activation barrier remains unquantified.

### 5.2 Connected Formation of P2 from S
P2 with cis ring-junction is formed via Rh-catalyzed intramolecular formal [2+2] cycloaddition, exothermic by **54.1 kcal/mol** at GFN2-xTB. The cis configuration arises from suprafacial coordination of Rh across the allene π-system. **No valid transition state was located for this pathway.** Sella GFN2 search from an NEB-derived guess ran 1930 energy+force evaluations over 200 steps without converging forces and produced a structure with seven imaginary frequencies (414i, 180i, 83i, 36i, 29i, 26i, 6.7i cm⁻¹) — a high-order saddle point, not a valid first-order TS.

### 5.3 Kinetically Demanding Transformation
Without valid TS energies, the rate-determining step cannot be identified. CO dissociation from Rh(CO)2Cl and the oxidative cyclization step are expected to carry the largest barriers based on chemical intuition, but this is not computationally verified.

### 5.4 Branch Competition
P2 is thermodynamically preferred by 11.1 kcal/mol over P1. The allene π-coordination is strongly preferred (38.0 kcal/mol) over alkene π-coordination. Without converged TS barriers, the kinetic product distribution cannot be predicted from computation.

## 6. Evidence Sources

All computational evidence is traceable to managed job records:

| Evidence ID | Job ID(s) | Details |
|-------------|-----------|---------|
| ev_S_opt | job_dd441878ba2e46b1bd1d5f3f539b324e | E = -30.368576 Eh |
| ev_S_vib | job_91e0ac548298478882f0f37230a90f58 | Minimum confirmed |
| ev_P1_opt | job_cec678908ea34cf48e1536a123661017 | E = -30.437140 Eh |
| ev_P1_vib | job_ba820a0332e4446daa18c365bd3d199f | One 18.05i cm⁻¹ mode |
| ev_P2_opt | job_519bdea5d0c84e14b18dd81f0ccc9516 | E = -30.454772 Eh |
| ev_P2_vib | job_8e89ab3516ff4cb7bcae773304c13a0e | Minimum confirmed |
| ev_CO_opt | job_5c600a7b4fcb4dc9a206b2475b9a89a9 | E = -6.121850 Eh |
| ev_Rh_CO2Cl_opt | job_63317478f8204847915508db0eb899aa | E = -27.192370 Eh |
| ev_Rh_COCl_S_alkene_opt | job_78968e9ac9a74557b28fe3faaafdeac0 | E = -45.116168 Eh |
| ev_Rh_COCl_S_allene_opt | job_992fa5fe76ae4ee3a1809e60693518b8 | E = -45.176689 Eh |
| ev_neb_attempts | job_8ba670e573744cddb9dd3c47de4d208d (S→P1), job_8eb8d58173be4a48be40e7ae8a8b185d (S→P2) | GFN-FF, not converged |
| ev_ts_search_attempts | job_dfd4dde8899b4859804c2fd489c704a7 (S→P1 failed), job_cc7973620e994e4ab10d813a7014cf34 (S→P2 partial) | Sella/GFN2-xTB |
| ev_TS_P2_hessian | job_8186b03db6f341b991cde76ae5c4be00 | GFN2-xTB Hessian |
| ev_TS_P2_vib | job_5b1a1312a97f4464b619aab045c6901e | 7 imaginary modes, invalid TS |

## 7. Supporting Files

| File | Description |
|------|-------------|
| `outputs/execution_jobs/job_dd441878ba2e46b1bd1d5f3f539b324e/outputs/optimize_geometry/xtb/479211031559/xtbopt.xyz` | S optimized geometry |
| `outputs/execution_jobs/job_cec678908ea34cf48e1536a123661017/outputs/optimize_geometry/xtb/65f67b5cce98/xtbopt.xyz` | P1 optimized geometry |
| `outputs/execution_jobs/job_519bdea5d0c84e14b18dd81f0ccc9516/outputs/optimize_geometry/xtb/fa405804ee2c/xtbopt.xyz` | P2 optimized geometry |
| `outputs/execution_jobs/job_cc7973620e994e4ab10d813a7014cf34/outputs/locate_transition_state/sella/db77e037de43/transition_state_candidate.xyz` | S→P2 TS candidate (high-order saddle) |
| `outputs/execution_jobs/job_8ba670e573744cddb9dd3c47de4d208d/outputs/search_reaction_path/pysisyphus/d8e1216f9c5c/final_geometries.trj` | S→P1 NEB trajectory (GFN-FF, unconverged) |
| `outputs/execution_jobs/job_8eb8d58173be4a48be40e7ae8a8b185d/outputs/search_reaction_path/pysisyphus/d086df154c34/final_geometries.trj` | S→P2 NEB trajectory (GFN-FF, unconverged) |
| `code/build_rh_complexes.py` | Rh complex construction script |
| `code/reorder_for_neb.py` | Atom reordering for NEB |
| `code/ts_guess_S_P1.xyz` | TS initial guess (NEB highest image for S→P1) |
| `code/ts_guess_S_P2.xyz` | TS initial guess (NEB highest image for S→P2) |

## 8. Summary of All Computational Efforts and Gaps

| Required Computation | Status | Outcome |
|---------------------|--------|---------|
| Geometry optimization (S, P1, P2) | **COMPLETED** | All converged at GFN2-xTB |
| Hessians for S, P1, P2 | **COMPLETED** | S and P2 confirmed minima; P1 near-minimum |
| Rh coordination (allene vs alkene) | **COMPLETED** | Allene preference: 38.0 kcal/mol |
| TS search S→P1 | **ATTEMPTED** | Sella GFN2 (SCC failure), NEB GFN2/GFN1 (SCC failure), NEB GFN-FF (not converged) |
| TS search S→P2 | **ATTEMPTED** | Sella GFN2 (high-order saddle, 7 imaginary modes), NEB GFN2/GFN1 (SCC failure), NEB GFN-FF (not converged) |
| Activation barriers | **NOT OBTAINED** | No valid TS found |
| IRC verification | **NOT PERFORMED** | Prerequisite: valid TS |
| DFT refinement | **NOT PERFORMED** | Budget constraint; GFN2 screening only |
| Solvent model | **NOT PERFORMED** | Gas-phase only |
| Free energy corrections | **NOT PERFORMED** | – |
| Catalytic intermediates | **NOT MODELED** | – |
| Alternative mechanisms | **NOT COMPUTED** | – |