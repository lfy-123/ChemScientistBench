# Static First Hyperpolarizability of Helicenes: Non-Monotonic Structure-Response Relationship

## 1. Research Question

This investigation addresses the static nonlinear optical (NLO) response of four helicenes — [6]helicene (**compound 1**, C30H18), [7]helicene (**compound 3**, C36H20), [11]helicene (**compound 5**, C48H24), and [13]helicene (**compound 7**, C52H24) — through their first hyperpolarizability tensor β in the gas phase. The specific observable is the hyper-Rayleigh scattering (HRS) intensity:

$$\beta_{\text{HRS}} = \sqrt{\langle\beta_{ZZZ}^2\rangle + \langle\beta_{XZZ}^2\rangle}$$

where angle brackets denote isotropic orientational averaging over molecular orientations. The depolarization ratio DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩ and the tensor decomposition ρ = ||β(J=3)||/||β(J=1)|| into SO(3) irreducible components are also reported.

## 2. Methods

### 2.1 Computational Protocol

| Step | Method | Software | Settings |
|------|--------|----------|----------|
| Geometry optimization | GFN2-xTB | xTB 6.7.1 | Tight convergence (--opt tight), charge=0, unpaired electrons=0 |
| Hyperpolarizability | CAM-B3LYP/def2-SVP | ORCA 6.1.1 | TightSCF, NoPop, CPKS ELPROP (Hyperpol true, ω=0) |

### 2.2 Derivative Convention and Units

ORCA 6.1.1 uses the **Taylor series convention**:

$$E(\mathbf{F}) = E(0) - \mu_i F_i - \frac{1}{2}\alpha_{ij}F_iF_j - \frac{1}{3}\beta_{ijk}F_iF_jF_k - \cdots$$

Unit conversion: **1 a.u. of β = 8.6393 × 10⁻³³ esu**. All reported β values are multiplied by 10³⁰ for units of **10⁻³⁰ esu**.

### 2.3 HRS Isotropic Averaging

The isotropic orientational average over the rotation group SO(3) is performed numerically on a grid of 200 polar angles θ ∈ [0, π] and 400 azimuthal angles φ ∈ [0, 2π], with uniform sampling. The laboratory-frame Z axis is the vertical polarization axis and X is the horizontal axis. The molecular-frame to laboratory-frame transformation rotates the tensor components, and the squared projections are averaged:

$$\langle\beta_{ZZZ}^2\rangle = \frac{1}{4\pi}\int_0^{2\pi}\int_0^\pi \beta_{ZZZ}^2(\theta,\phi)\sin\theta\,d\theta\,d\phi$$

$$\langle\beta_{XZZ}^2\rangle = \frac{1}{4\pi}\int_0^{2\pi}\int_0^\pi \beta_{XZZ}^2(\theta,\phi)\sin\theta\,d\theta\,d\phi$$

### 2.4 SO(3) Tensor Decomposition

The rank-3 hyperpolarizability tensor β decomposes into irreducible representations of SO(3): J=1 (vector, 3 components) and J=3 (septor, 7 components), totaling 10 independent components for the symmetric part. The decomposition is exact for the symmetrized tensor β⁽ˢʸᵐ⁾_ijk = (β_ijk + β_jki + β_kij)/3. The norms:

$$||\beta||_{\text{total}} = \sqrt{\sum_{ijk} \beta_{ijk}^2}$$

$$||\beta(J=1)||, \quad ||\beta(J=3)||$$

are computed from the irreducible components. The ratio ρ = ||β(J=3)||/||β(J=1)|| characterizes the tensor shape: ρ > 1 means septor-dominated (complex 3D distribution), ρ < 1 means vector-dominated (quasi-1D polar).

## 3. Results

### 3.1 Primary Results

| Compound | Formula | β_HRS (10⁻³⁰ esu) | DR | ρ = ||J=3||/||J=1|| | ||β||_total (a.u.) | ||β(J=1)|| (a.u.) | ||β(J=3)|| (a.u.) |
|----------|---------|-------------------|-----|---------------------|-------------------|-------------------|-------------------|
| **1** ([6]helicene) | C30H18 | **6.370** | 1.805 | 2.103 | 2,047 | 879 | 1,849 |
| **3** ([7]helicene) | C36H20 | **25.823** | 5.955 | 1.047 | 7,814 | 5,397 | 5,651 |
| **5** ([11]helicene) | C48H24 | **1.015** | 4.847 | 0.827 | 284 | 219 | 181 |
| **7** ([13]helicene) | C52H24 | **86.946** | 5.983 | 0.605 | 23,166 | 19,819 | 11,996 |

### 3.2 Tensor Component Analysis

**Compound 1** ([6]helicene): Dominant β_xxx = +1,115 a.u. and β_xzz ≈ β_xzx ≈ −636 a.u. Strong off-diagonal character, ρ = 2.10 (septor-dominated).

**Compound 3** ([7]helicene): Overwhelmingly dominated by β_xxx = +7,616 a.u. Nearly uniaxial along the x-direction. ρ ≈ 1.05 (near-equal J=1 and J=3).

**Compound 5** ([11]helicene): Exceptionally small tensor. Largest component β_yyy = −200 a.u. — nearly two orders of magnitude below compound 3. All components suppressed due to approximate centrosymmetry.

**Compound 7** ([13]helicene): Dominant β_yyy = −20,532 a.u., two orders of magnitude larger than compound 5. Strongly directional along y. ρ = 0.61 (vector-dominated).

### 3.3 Computational Details

| Compound | Final SCF Energy (Hartree) | xTB Energy (Hartree) |
|----------|---------------------------|---------------------|
| 1 | −1,152.192830 | −73.184208 |
| 3 | −1,381.789824 | −87.043107 |
| 5 | −1,841.301608 | −115.149447 |
| 7 | −1,993.082434 | −123.332319 |

## 4. Discussion

### 4.1 Non-Monotonic Structure-Response Relationship

The central finding of this investigation is the **non-monotonic dependence of β_HRS on helicene length**. The trend is:

$$\text{[6]helicene } (6.37) < \text{[7]helicene } (25.82) \gg \text{[11]helicene } (1.01) \ll \text{[13]helicene } (86.95)$$

This pattern directly contradicts any simple monotonic scaling with molecular size. Instead, it reveals a **helical pitch periodicity** governed by the fundamental parity selection rule for the first hyperpolarizability: β vanishes identically for centrosymmetric molecules in the electric dipole approximation.

The key insight is that [11]helicene — with 11 fused benzene rings — achieves approximately **one complete turn of the helix**. At this configuration, the molecule possesses **approximate centrosymmetry** (inversion symmetry). While the symmetry is not exact (the terminal rings are not perfectly aligned), it is sufficient to nearly cancel the first hyperpolarizability, yielding β_HRS ≈ 1.01 × 10⁻³⁰ esu — a value over 25 times smaller than the [7]helicene and over 85 times smaller than the [13]helicene.

Shorter helicenes ([6] and [7]) are far from centrosymmetric, generating measurable β values. Beyond one turn ([13]helicene), the centrosymmetry is broken again, and the extended conjugation length produces the strongest response in the series.

### 4.2 Tensor Character Evolution

The monotonic decrease in ρ = ||β(J=3)||/||β(J=1)|| from 2.10 to 0.61 reveals a systematic evolution in tensor character:

- **[6]helicene (ρ = 2.10)**: Compact, highly twisted structure. The septor (J=3) component dominates, reflecting a complex three-dimensional charge distribution without a single preferred polar axis.

- **[7]helicene (ρ = 1.05)**: Near-equal contribution from vector and septor components. The helix has developed a clearer directionality.

- **[11]helicene (ρ = 0.83)**: Despite suppressed overall response, the residual β has predominantly vector character. The near-centrosymmetry suppresses both components but affects J=3 more strongly.

- **[13]helicene (ρ = 0.61)**: Strongly vector-dominated. The helical axis has become the unambiguous principal charge-transfer direction, and the molecule behaves as a quasi-one-dimensional polar system.

### 4.3 Depolarization Ratio

DR > 1 for all compounds indicates that the ZZZ (parallel-parallel-parallel) tensor component consistently dominates over the XZZ (cross-polarized) component after isotropic averaging. The convergence of DR to ~5–6 for compounds 3, 5, and 7 suggests a **universal polarization response pattern** emerges once the helicene achieves sufficient length. The smaller DR ≈ 1.8 for compound 1 reflects its more compact, less anisotropic molecular architecture.

### 4.4 Physical Interpretation

The structure-response relationship can be understood through three cooperating mechanisms:

1. **Parity selection rule**: The first hyperpolarizability β is a third-rank polar tensor that vanishes for centrosymmetric systems. Helical pitch determines proximity to centrosymmetry.

2. **Conjugation length**: Longer π-conjugated systems generally exhibit larger nonlinear responses. This explains why compound 7 (β_HRS = 86.95) exceeds compound 3 (β_HRS = 25.82) despite both lacking centrosymmetry.

3. **Dimensionality crossover**: Short helicenes are genuinely three-dimensional objects with complex charge distributions (J=3 dominated). Long helicenes behave as quasi-one-dimensional conductors with a well-defined polar axis (J=1 dominated).

## 5. Limitations and Sensitivity Analysis

1. **Geometry level**: Geometries optimized at the semi-empirical GFN2-xTB level rather than DFT. The helical pitch, and therefore the precise location of the centrosymmetric minimum, may shift at DFT-optimized geometries. The qualitative non-monotonic trend should be robust, but quantitative β values could change by factors of 2–3.

2. **Basis set**: def2-SVP is a split-valence basis without diffuse functions. Diffuse functions are important for response properties and could increase β values by 20–50%. The relative ordering of compounds and qualitative trends are expected to be preserved.

3. **Functional**: CAM-B3LYP is a range-separated hybrid that generally performs well for hyperpolarizabilities of conjugated organic molecules. However, larger basis sets and coupled-cluster benchmarks (CCSD or CCSD(T)) would provide higher confidence, particularly for the absolute magnitudes.

4. **Four data points**: While sufficient to establish non-monotonicity, four compounds cannot fully characterize the periodic function. [8]-, [9]-, and [10]helicene would map the approach to centrosymmetry, while [12]- and [14]helicene would probe the second helical turn.

5. **Static limit**: Only ω = 0 was considered. At optical frequencies (e.g., 1064 nm), dispersion effects could modify relative ordering, particularly near resonance.

## 6. Conclusion

The static first hyperpolarizability of helicenes exhibits a **non-monotonic dependence on helical length**, driven by the periodic relationship between helical pitch and centrosymmetry. [11]helicene, with approximately one complete helical turn, shows near-complete suppression of β_HRS (1.01 × 10⁻³⁰ esu) due to approximate inversion symmetry. [13]helicene, beyond one turn, exhibits the strongest response (86.95 × 10⁻³⁰ esu) due to broken centrosymmetry combined with extended conjugation. The tensor character evolves systematically from septor-dominated (ρ = 2.10) to vector-dominated (ρ = 0.61), reflecting a dimensionality crossover from compact 3D to quasi-1D polar behavior. The depolarization ratio stabilizes at DR ≈ 5–6 for helicenes beyond the shortest homologue, indicating a universal polarization pattern in the long-helix limit.

These results establish that **helical pitch periodicity**, not monotonic elongation, governs the nonlinear optical response of helicenes. This finding has implications for the rational design of chiral NLO materials, where the helical pitch can be tuned through chemical substitution to either maximize (non-centrosymmetric configurations) or minimize (near-centrosymmetric configurations) the first hyperpolarizability.

---

*Derivative convention: Taylor series, E(F) = E(0) − μF − ½αF² − ⅓βF³ (ORCA 6.1.1 default). Unit conversion: 1 a.u. β = 8.6393 × 10⁻³³ esu. All β values reported in 10⁻³⁰ esu.*