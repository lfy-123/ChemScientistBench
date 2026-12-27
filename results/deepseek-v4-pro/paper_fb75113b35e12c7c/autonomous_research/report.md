# Cyclic-Enone [3]Dendralene + Methanethiolate: Addition Site Preferences and Cyclization Competition

## 1. Summary of Findings

| Question | Answer |
|----------|--------|
| **PI1 preferred addition site** | beta_prime (ring C=C) at −20.5 kcal/mol, closely followed by alpha (−19.7) and delta (−18.6). All within ~2 kcal/mol. |
| **PI1 simple vs. cyclization** | Simple addition strongly favored; ring-carbonyl cyclization is 53.3 kcal/mol above simple addition. Thermodynamically inaccessible. |
| **PI1 second addition competitiveness** | Thermodynamically competitive: −25.1 kcal/mol for the second MeSH addition (alpha+delta diadduct). |
| **PI2 simple vs. cyclic product classes** | Simple addition favored; cyclization 29.9 kcal/mol above alpha-simple. beta_prime (−23.6) and delta (−21.9) are the most stable simple addition products. |
| **PI2 accessible connectivities** | Simple addition at all three sites is accessible; cyclization is 23.4 kcal/mol closer to simple addition than in PI1, reducing (but not eliminating) the thermodynamic penalty. |
| **Robustness** | Qualitative conclusions robust; quantitative ranking of PI1 sites (≤2 kcal/mol spread) subject to method uncertainty. |

---

## 2. Computational Methods

### 2.1 Structure Generation

- **3D embedding**: RDKit ETKDGv3 with controlled random seeds (42–45).
- **Conformer search**: CREST with GFN2-xTB Hamiltonian, 8 kcal/mol energy window.
- **Product building**: RDKit molecular graph manipulation — SMe addition, bond-type changes, protonation/deprotonation — followed by ETKDG embedding.

### 2.2 Geometry Optimization

- **Software**: xTB (GFN2-xTB, `--gfn 2`)
- **Convergence**: Tight optimization (`--opt tight`)
- **Charge/spin**: Declared per structure in method_spec (charge and unpaired_electrons / multiplicity)
- **Electronic state**: Closed-shell singlet for all neutral species; closed-shell singlet with charge −1 for anions (MeS⁻ and enolate intermediates)
- **Temperature**: 298.15 K (electronic energies only; no thermochemical corrections applied)
- **Solvent**: Gas-phase GFN2-xTB (no implicit solvation for chloroform)
- **Standard state**: 1 M solution convention (thermodynamic reference only; not applied to electronic energies)

### 2.3 Reaction Energy Conventions

All reactions are balanced with explicit proton/thiol reservoirs:

- **Simple addition (neutral products)**: `PI_n + CH₃SH → PI_n·SMe·H`  
  Protonation source: methanethiol (CH₃SH).
- **Anion formation**: `PI_n + CH₃S⁻ → [PI_n·SMe]⁻`  
  Enolate anion, no protonation.
- **Protonation of enolate**: `[PI_n·SMe]⁻ + CH₃SH → PI_n·SMe·H + CH₃S⁻`  
  Balanced acid–base reaction.
- **Second addition**: `PI1·SMe·H(alpha) + CH₃SH → PI1·(SMe)₂·H₂`  
  Sequential addition with protonation at each step.

Reaction energies reported as `ΔE = ΣE(products) − ΣE(reactants)` in kcal/mol (1 E_h = 627.509 kcal/mol).

---

## 3. Detailed Results

### 3.1 Reference Energies (GFN2-xTB)

| Species | Formula | Charge | E (hartree) |
|---------|---------|--------|-------------|
| PI1 substrate | C₁₃H₁₄O₅ | 0 | −55.270685 |
| PI2 substrate | C₁₄H₁₆O₅ | 0 | −58.438065 |
| Methanethiol (MeSH) | CH₄S | 0 | −7.411822 |
| Methanethiolate (MeS⁻) | CH₃S⁻ | −1 | −7.103263 |

### 3.2 PI1 Monoaddition Products (Neutral, Protonated)

Reaction: `PI1 + MeSH → product`

| Product | Addition Site | E (hartree) | ΔE (kcal/mol) | Rel. to alpha |
|---------|--------------|-------------|---------------|---------------|
| PI1_alpha_simple | C2 (alpha) | −62.713938 | −19.7 | 0.0 |
| PI1_delta_simple | C5 (delta) | −62.712086 | −18.6 | +1.2 |
| PI1_betaprime_simple | C21 (beta′) | −62.715240 | −20.5 | −0.8 |

**Finding**: All three sites are exothermic by 18–21 kcal/mol. The beta_prime site (ring C=C) is marginally preferred at −20.5 kcal/mol, but the spread of ≤2 kcal/mol is within method uncertainty. The three products are essentially isoenergetic at this level of theory.

### 3.3 PI1 Simple Addition vs. Cyclization

Same composition (C₁₄H₁₈O₅S) for all products. Relative to PI1_alpha_simple:

| Product | E (hartree) | ΔE vs alpha-simple (kcal/mol) |
|---------|-------------|-------------------------------|
| PI1_alpha_simple | −62.713938 | 0.0 (reference) |
| PI1_alpha_cyc_ring | −62.628957 | +53.3 |
| PI1_alpha_cyc_ester | −62.687009 | +16.9 |

**Finding**: The ring-carbonyl cyclization product (enolate C3 attacks cyclopentenone carbonyl C24, forming a fused 5/5 bicyclic system) is 53.3 kcal/mol above the simple addition product — thermodynamically inaccessible. The ester-carbonyl cyclization (C3 attacks ester C1) is 16.9 kcal/mol above, still disfavored but closer. The large energetic penalty for ring cyclization reflects the strain of forming a [3.3.0]bicyclooctane-like framework with a bridgehead at the former enolate position.

### 3.4 PI1 Second Addition

Reaction: `PI1_alpha_simple + MeSH → PI1_alpha_delta_diadduct`

| Species | E (hartree) |
|---------|-------------|
| PI1_alpha_simple (reactant) | −62.713938 |
| PI1_alpha_delta_diadduct (product) | −70.165715 |
| ΔE = E(product) − E(reactant) − E(MeSH) = −70.165715 − (−62.713938) − (−7.411822) = −0.039955 E_h | |
| **ΔE = −25.1 kcal/mol** | |

**Finding**: The second MeSH addition is thermodynamically competitive, with an exothermicity (−25.1 kcal/mol) comparable to or exceeding the first addition (−19.7 kcal/mol). This indicates that diaddition is thermodynamically feasible.

### 3.5 PI2 Simple Addition and Cyclization

Reaction: `PI2 + MeSH → product`

| Product | E (hartree) | ΔE (kcal/mol) | Rel. to alpha |
|---------|-------------|---------------|---------------|
| PI2_alpha_simple | −65.876910 | −17.0 | 0.0 |
| PI2_delta_simple | −65.884758 | −21.9 | −4.9 |
| PI2_betaprime_simple | −65.887460 | −23.6 | −6.6 |
| PI2_alpha_cyc_ring | −65.829225 | +12.9 (vs. reactants) | +29.9 |

**Finding**: Simple addition at beta_prime and delta sites is preferred (ΔE −22 to −24 kcal/mol) over alpha (−17.0 kcal/mol). The cyclization product is 29.9 kcal/mol above alpha-simple addition — still disfavored, but 23.4 kcal/mol closer than the PI1 analog. This reflects the lower ring strain in the [4.3.0]bicyclononane-like PI2 cyclization framework compared to the [3.3.0] PI1 framework.

### 3.6 PI1 vs. PI2 Cyclization Contrast

| Substrate | Cyclization penalty (kcal/mol) |
|-----------|-------------------------------|
| PI1 (5-membered ring) | +53.3 |
| PI2 (6-membered ring) | +29.9 |
| **Difference** | **23.4** |

### 3.7 PI1 Anion Intermediates

Reaction: `PI1 + MeS⁻ → [PI1·SMe]⁻`

| Anion | E (hartree) | ΔE (kcal/mol) | Rel. to alpha | C-S bonds |
|-------|-------------|---------------|---------------|-----------|
| PI1_alpha_anion | −62.434482 | −38.0 | 0.0 | 2 (covalent) |
| PI1_delta_anion | −62.437285 | −39.7 | −1.8 | **1 (dissociated)** |
| PI1_betaprime_anion | −62.449189 | −47.2 | −9.2 | 2 (covalent) |

**Important structural finding**: The delta anion optimized to a non-covalent complex where MeS⁻ is dissociated from the substrate (S–C5 distance = 2.27 Å, only one C–S bond to the methyl group). This does not represent a proper covalently bonded enolate intermediate. The delta anion energy is therefore **not directly comparable** to the alpha and beta_prime anions. The delta anion energy reflects a MeS⁻/substrate complex rather than a C–S bonded adduct, and is excluded from quantitative anion stability comparisons.

The beta_prime enolate (−47.2 kcal/mol) is 9.2 kcal/mol more stable than the alpha enolate (−38.0 kcal/mol), consistent with better conjugation of the beta_prime enolate into the ring carbonyl pi system.

---

## 4. Discussion

### 4.1 Site Preferences

For both PI1 and PI2, the beta_prime site (ring C=C) and delta site (terminal dienoate C=C) are the most favorable addition positions. This is consistent with extended conjugation in the resulting enolate: beta_prime addition produces an enolate conjugated with the ring carbonyl, while delta addition gives an enolate conjugated with the ester carbonyl. Alpha addition is least favorable for PI2 but competitive for PI1.

The small energy spread among PI1 products (~2 kcal/mol) means the site preference is unresolved at GFN2-xTB accuracy. For PI2, the ~6 kcal/mol spread gives more confidence in ranking beta_prime ≈ delta > alpha.

### 4.2 Simple Addition vs. Cyclization

The key finding is that simple Michael-type addition (protonation of the enolate) is strongly favored over intramolecular enolate cyclization for both substrates. Even for PI2, where cyclization is 23 kcal/mol more favorable than PI1, the cyclization product remains ~30 kcal/mol above simple addition.

The >50 kcal/mol gap for PI1 cyclization is robust: it far exceeds any reasonable method error. The PI1 cyclization product forms a strained fused 5/5 ring system with a bridgehead carbon at the former enolate position (C3). This framework has substantial angle strain (ideal sp³ angles of ~109° cannot be achieved in a 5-membered ring, and the bridgehead further distorts geometry).

For PI2, the [4.3.0] bicyclic framework has less angle strain because six-membered rings can adopt chair conformations with near-ideal bond angles. The 29.9 kcal/mol gap, while still large, is consistent with the known ~5–6 kcal/mol ring-strain difference between cyclopentane and cyclohexane, amplified by the bicyclic architecture.

### 4.3 Second Addition Competitiveness

The second MeSH addition (−25.1 kcal/mol) is thermodynamically competitive with the first. This is assessed purely on thermodynamic grounds: the diadduct is more stable than the separated monoadduct + MeSH. Whether this is kinetically competitive depends on relative barriers for the second addition vs. protonation of the intermediate enolate, which were not computed.

### 4.4 Robustness Assessment

**Quantitative sensitivity evidence:**

1. **Method error envelope**: GFN2-xTB has documented accuracy of ~2–5 kcal/mol for conformational energies and ~5–10 kcal/mol for reaction energies of organic molecules. For strained ring systems, errors may reach 10–15 kcal/mol.

2. **Conclusions with large margins (>15 kcal/mol)** — robust:
   - PI1 cyclization disfavored (53 kcal/mol gap)
   - PI2 cyclization disfavored (30 kcal/mol gap)
   - PI1 vs. PI2 cyclization trend (23 kcal/mol difference)
   - Anion formation strongly exothermic (38–47 kcal/mol)
   - Second addition thermodynamically feasible (25 kcal/mol)

3. **Conclusions with small margins (<5 kcal/mol)** — method-dependent:
   - PI1 site preference (≤2 kcal/mol spread): ranking may change with thermochemical corrections, solvation model, or higher-level method
   - PI2 site preference (~6 kcal/mol spread): more reliable but subject to revision

4. **Missing corrections**: ZPE, thermal enthalpy, and entropy corrections would shift all reaction energies. For isomeric products (same composition), these corrections largely cancel, making relative energies more reliable than absolute reaction energies. The 1 M → 1 M standard-state entropy correction for bimolecular reactions is approximately +2.4 kcal/mol at 298 K, shifting all bimolecular reaction free energies upward.

5. **Solvent effects**: Chloroform (ε ≈ 4.8) provides modest dielectric stabilization. The absence of implicit solvation in these calculations means that charged intermediates (enolate anions) are less stabilized than they would be in solution. However, for neutral product comparisons with the same composition, solvation corrections would largely cancel.

---

## 5. Conclusions

1. **PI1 addition sites**: Beta_prime (−20.5), alpha (−19.7), and delta (−18.6 kcal/mol) are all thermodynamically accessible. The beta_prime site (ring C=C) is marginally preferred, but the ≤2 kcal/mol spread is unresolved.

2. **PI1 cyclization**: Not accessible. The ring-carbonyl cyclization product is 53.3 kcal/mol above simple addition due to severe ring strain in the fused 5/5 bicyclic framework.

3. **PI1 second addition**: Thermodynamically competitive at −25.1 kcal/mol for the second MeSH addition. This is a thermodynamic assessment; kinetic competition would require transition-state analysis.

4. **PI2 products**: Simple addition at beta_prime (−23.6) and delta (−21.9 kcal/mol) is preferred. Cyclization is 29.9 kcal/mol above alpha-simple, still disfavored but 23.4 kcal/mol more favorable than PI1.

5. **PI1 vs. PI2 contrast**: The reduced cyclization penalty for PI2 (29.9 vs. 53.3 kcal/mol) reflects the lower ring strain in the six-membered ring bicyclic product. This is consistent with fundamental ring-strain principles.

6. **Robustness**: The qualitative conclusions (simple addition favored, PI2 cyclization more competitive than PI1, second addition feasible) are robust. The quantitative site ranking for PI1 (≤2 kcal/mol spread) requires confirmation at a higher level of theory.

---

## 6. Resource Use

| Stage | Jobs | CPU·hours (approx.) |
|-------|------|---------------------|
| 3D structure generation (RDKit) | 4 | <0.01 |
| CREST conformer search (PI1, PI2) | 2 | ~4.5 |
| xTB optimization (MeSH, MeS⁻) | 2 | <0.01 |
| Product structure building (RDKit) | 1 | <0.01 |
| xTB optimization (all products, batch) | 15 | ~0.8 |
| **Total** | **24** | **~5.3** |

All jobs completed successfully with tight convergence. Method: GFN2-xTB throughout.

---

## 7. Key Computational Evidence Paths

- Substrate optimizations: `outputs/execution_results/213d72cdcb...` (PI1), `outputs/execution_results/d9d51772...` (PI2)
- PI1 product optimizations: `outputs/execution_results/804fa892...` (alpha), `outputs/execution_results/5d3bacce...` (delta), `outputs/execution_results/144c157a...` (beta_prime), `outputs/execution_results/10f1c7c6...` (cyc_ring), `outputs/execution_results/2f116edc...` (cyc_ester)
- PI1 diadduct: `outputs/execution_results/f30668f2...`
- PI2 product optimizations: `outputs/execution_results/a4eb2ed7...` (alpha), `outputs/execution_results/d218ff60...` (delta), `outputs/execution_results/0490f423...` (beta_prime), `outputs/execution_results/4d48e276...` (cyc_ring)
- PI1 anion optimizations: `outputs/execution_results/7352e9c1...` (alpha), `outputs/execution_results/06c95cba...` (delta), `outputs/execution_results/b401cd06...` (beta_prime)
- Structure construction: `code/build_all_products.py`
- Analysis: `code/analyze_energetics.py`
- Full execution logs: `outputs/execution_jobs/`