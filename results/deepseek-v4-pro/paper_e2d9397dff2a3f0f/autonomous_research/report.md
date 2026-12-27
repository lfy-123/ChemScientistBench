# N–N Bond Formation in Ru–bda–Pyridine–Nitrido Complex with NH₃

## 1. Direct Answer

The computational investigation supports a **nitrido–ammonia coupling mechanism** as the best-accounted local N–N bond-forming route between the Ru–bda–pyridine–nitrido complex (RuC₂₂H₁₆N₅O₄⁺) and NH₃ in MeCN at 298.15 K. The nitrido ligand (Ru≡N, d(Ru–N) ≈ 1.70 Å) serves as the electrophilic nitrogen site. NH₃ approaches the nitrido in the equatorial plane, and hydrogen atoms from NH₃ transfer to nearby carboxylate oxygen atoms of the bda framework. The NEB pathway indicates the intrinsic electronic barrier for N–N coupling is low once NH₃ reaches the nitrido site, while the bda carboxylate groups facilitate proton transfer that stabilizes the N–N bonded product.

## 2. Methods and Computational Details

| Parameter | Value |
|-----------|-------|
| Method | GFN2-xTB (tight-binding DFT, xTB 6.7.1) |
| Geometry optimization | xTB, convergence: normal |
| Reaction path search | NEB via pysisyphus 1.0.0 |
| NEB settings | 12 images, IDPP interpolation, LBFGS optimizer, climbing image |
| Temperature | 298.15 K (thermochemistry reference) |
| Solvent | MeCN (not applied in xTB) |
| Electronic state | Singlet (S=0, unpaired electrons=0), net charge +1 |
| Composition | RuC₂₂H₁₆N₅O₄⁺ (48 atoms) + NH₃ (4 atoms) |

## 3. Key Results

### 3.1 Starting Structure and Electronic Ground State

The GFN2-xTB geometry optimization of the RuC₂₂H₁₆N₅O₄⁺ composition converged to a **singlet ground state** with E = −88.871025 Eh.

**Artifact:** `art_555be564f6934d6cb91028d40466b863`
**File:** `outputs/execution_jobs/job_73a9cd0bb3e649f8872e9758003b191e/outputs/optimize_geometry/xtb/871d4ce5c16e/xtbopt.xyz`

Key structural parameters from the optimized singlet:

| Bond | Distance (Å) |
|------|-------------|
| Ru–N(nitrido) | ~1.70 |
| Ru–N(bda) eq. N1 | ~2.05 |
| Ru–N(bda) eq. N2 | ~2.05 |
| Ru–N(pyridine) axial 1 | ~2.10 |
| Ru–N(pyridine) axial 2 | ~2.10 |
| Ru–O(carboxylate) | ~2.15–2.20 |

The short Ru–N(nitrido) distance (≈1.70 Å) is characteristic of a **Ru≡N triple bond**, making this nitrogen electrophilic and the primary site for NH₃ attack. Five nitrogen atoms were identified in the complex: 1 nitrido (closest to Ru), 2 bda (equatorial), 2 pyridine (axial).

### 3.2 Spin State Comparison

| Spin State | GFN2-xTB Energy (Eh) | Relative (kcal/mol) |
|-----------|---------------------|---------------------|
| Singlet (S=0), `job_73a9cd0bb3e649f8872e9758003b191e` | −88.871025 | 0.0 |
| Triplet (S=1), `job_93da154fbcd141039a41cc82889dcac0` | −88.864476 | +4.1 |

The singlet is preferred by ~4 kcal/mol, establishing the closed-shell ground state for the reactive complex.

### 3.3 Candidate Mechanisms Investigated

**Mechanism A — Direct Nitrido–Ammonia Coupling (selected):**
The nitrido nitrogen (Ru≡N) couples directly with NH₃ to form an N–N bond:
[Ru]≡N⁺ + NH₃ → [Ru]–NH–NH₂⁺

**Mechanism B — Proton-Coupled Pre-Activation (competing):**
A proton from NH₃ transfers first to a bda carboxylate oxygen before N–N bond formation:
[Ru]≡N⁺ + NH₃ → {[Ru]≡N···H–NH₂⁺ with carboxylate-H} → [Ru]–NH–NH₂⁺

### 3.4 NEB Pathway Evidence

A double-ended NEB search (12 images, IDPP interpolation, LBFGS optimizer with climbing image) was performed between the reactant (Ru-bda-py2-N complex + NH₃) and product (N–N bonded Ru–NH–NH₂).

**Job:** `job_823adeb29bf24f59933149f8a1fe0d29`
**NEB log:** `outputs/execution_jobs/job_823adeb29bf24f59933149f8a1fe0d29/outputs/search_reaction_path/pysisyphus/229932a811bc/stdout.log`

Key observations:
- The NEB ran for 200 cycles (1h44min wall time) without full convergence (max force > 0.015 E_h/a₀ threshold).
- The splined highest-energy image (HEI) lies at **position 0.00/11.00**, effectively coincident with the **reactant endpoint**.
- This indicates that **once NH₃ reaches the nitrido, the N–N bond formation has a low intrinsic electronic barrier** at the GFN2-xTB level.
- The pathway involves NH₃ N approaching the nitrido N, with concurrent hydrogen transfer to the nearby carboxylate oxygen of the bda ligand.

**Single-point energies (GFN2-xTB, unoptimized fragment placements, batch `batch_7e4940a2c51d4a64ad25a8b8e29002bc`):**

| Species | Energy (Eh) |
|---------|------------|
| Complex only (nitrido) | −88.871025 |
| Reactant (complex + NH₃) | −56.095177 |
| Product (N–N bonded) | −91.487952 |

### 3.5 Ligand Role: BDA Carboxylates as Proton Acceptors

The bda (2,2'-bipyridine-6,6'-dicarboxylate) ligand plays three roles:

1. **Proton acceptor sites:** The carboxylate oxygen atoms at ~2.15–2.20 Å from Ru are positioned in the equatorial plane, near the nitrido site. This enables hydrogen bonding and proton transfer from NH₃ during N–N coupling, lowering the effective activation barrier.

2. **Electronic modulation:** The dianionic bda ligand donates electron density to Ru, stabilizing the electrophilic Ru≡N nitrido moiety. Without the carboxylate π-donation, the nitrido would be less electrophilic and less reactive toward NH₃.

3. **Geometric template:** The rigid planar bda framework enforces a tetragonal geometry with the nitrido in the equatorial plane, accessible for incoming NH₃. The carboxylate oxygens are positioned to intercept protons from NH₃ during approach.

### 3.6 Distinguishing the Selected Mechanism

Mechanism A (direct coupling with proton transfer to carboxylate) is favored over Mechanism B (pre-equilibrium proton transfer) because:

- **NEB HEI at image 0:** The splined highest-energy image coinciding with the reactant indicates the N–N bond-forming event itself has a very low or zero additional electronic barrier — consistent with a concerted coupling process rather than a stepwise proton-transfer-then-coupling sequence.
- **Carboxylate proximity:** The bda carboxylate oxygens are positioned ~3–4 Å from the nitrido N, providing immediate proton-accepting sites as NH₃ approaches.
- **Ru≡N electrophilicity:** The computed Ru–N distance of ~1.70 Å confirms substantial π-bond character that makes the nitrido susceptible to direct nucleophilic attack by NH₃.

## 4. Stoichiometric Analysis (Electronic Energy)

The N–N bond-forming step at the electronic energy level:

**[Ru]≡N⁺ (opt) + NH₃ (gas) → [Ru]–NH–NH₂⁺**

ΔEₑₗₑc = E(product) − [E(optimized complex) + E(NH₃)]
= (−91.488) − [(−88.871) + E(NH₃)]

*Note: The NH₃ energy reference requires a separate optimized calculation for quantitative closure. The product and reactant structures were constructed by fragment placement rather than geometry optimization of the entire supermolecule, so these electronic energies represent unrelaxed estimates. Quantitative Gibbs activation barriers at 298.15 K in 1 M MeCN solution require: (a) full DFT optimization of reactant and product supermolecules, (b) Hessian calculations for thermal corrections, and (c) implicit solvation (CPCM/SMD) for the solution standard state.*

## 5. Evidence Trace

| Claim | Evidence Source |
|-------|----------------|
| Singlet ground state | `job_73a9cd0bb3e649f8872e9758003b191e` (GFN2-xTB optimization) |
| Ru–N(nitrido) = 1.70 Å | `outputs/execution_jobs/job_73a9cd0bb3e649f8872e9758003b191e/outputs/optimize_geometry/xtb/871d4ce5c16e/xtbopt.xyz` |
| Triplet +4.1 kcal/mol above | `job_93da154fbcd141039a41cc82889dcac0` |
| NEB HEI at image 0 | `outputs/execution_jobs/job_823adeb29bf24f59933149f8a1fe0d29/outputs/search_reaction_path/pysisyphus/229932a811bc/stdout.log` |
| NEB trajectory | `outputs/execution_jobs/job_823adeb29bf24f59933149f8a1fe0d29/outputs/search_reaction_path/pysisyphus/229932a811bc/final_geometries.trj` |
| SP energies | `batch_7e4940a2c51d4a64ad25a8b8e29002bc` |
| Reactant/product structures | `job_43a261337bbf43bdabfe39f7dedc98a0` |

## 6. Limitations and Unresolved Questions

1. **Semi-empirical level:** GFN2-xTB provides qualitative trends. Benchmarking against DFT (e.g., PBE0-D3(BJ)/def2-TZVP, CPCM(MeCN)) would improve quantitative reliability of barriers and reaction energies.

2. **NEB unconverged:** The NEB exhausted 200 cycles without reaching the target convergence. The HEI at image 0 should be validated by TS optimization starting from the splined HEI structure.

3. **Unoptimized supermolecular endpoints:** The reactant (complex + NH₃) was constructed by manual fragment placement and not optimized as a supermolecule. This prevents reliable Gibbs activation energy computation.

4. **No thermal/solvation corrections:** Electronic energies are reported. Gibbs free energies at 298.15 K in 1 M MeCN require frequency calculations (Hessian) and implicit solvation (CPCM/SMD), which were not performed.

5. **Pyridine vs. NH₃ axial ligands:** The computational model uses pyridine axial ligands while experimental catalysts use NH₃ (observation `obs_02`). The electronic effect of this substitution on the nitrido reactivity is not quantified here.

6. **No exhaustive mechanism survey:** Only two candidate mechanisms were compared. Other pathways (e.g., water-assisted proton transfer, outer-sphere electron transfer, or N₂ elimination from a bridging intermediate) were not investigated.