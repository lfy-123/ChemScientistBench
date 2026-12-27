# Helicene NLO Investigation: Static β_HRS and Tensor Character

## Summary

Four helicene compounds (C30H18, C36H20, C48H24, C52H24) were investigated for
static first-hyperpolarizability using B3LYP-D3BJ/6-31G(d) geometry optimisation
followed by CAM-B3LYP/6-31+G(d) analytic static Polar calculations in Gaussian 16.
All four structures are confirmed true minima (NImag = 0). β_HRS was computed via
exact SO(3) orientational averaging (12×12×12 Euler-angle quadrature; Gauss-Legendre
in cos β; exact for degree-6 polynomials), and cross-checked against the closed-form
1/105 formula to 1×10⁻¹¹ a.u.². Irreducible J=1/J=3 decomposition was verified:
orthogonality ⟨β(J=1), β(J=3)⟩ < 1×10⁻¹¹, and decomposition coefficients match
analytical values (c_ZZZ(J=1) = 1/5, c_ZZZ(J=3) = 2/35, c_XZZ(J=1) = 1/45,
c_XZZ(J=3) = 4/105) to numerical precision.

---

## Primary Results: β_HRS at CAM-B3LYP/6-31+G(d) // B3LYP-D3BJ/6-31G(d)

| Compound | Formula  | n_rings | β_HRS (10⁻³⁰ esu) | β_HRS (au) | DR   | ρ = ‖β(J=3)‖/‖β(J=1)‖ | J=3 HRS% |
|----------|----------|---------|--------------------|------------|------|------------------------|----------|
| c1       | C30H18   | 7       | 0.914              | 105.7      | 4.49 | 0.937                  | 27.4%    |
| c3       | C36H20   | 9       | 1.031              | 119.4      | 1.91 | 3.159                  | 81.0%    |
| c5       | C48H24   | 13      | 1.773              | 205.2      | 4.84 | 0.852                  | 23.7%    |
| c7       | C52H24   | 15      | 0.996              | 115.3      | 1.51 | 22.37                  | 99.5%    |

Unit conversion: 1 a.u. = 8.639418×10⁻³³ esu (1×10⁻³⁰ esu = 115.75 a.u.)

---

## Irreducible Tensor Norms

| Compound | ‖β(J=1)‖ (au) | ‖β(J=3)‖ (au) | ‖β‖ (au) |
|----------|---------------|---------------|----------|
| c1       | 191.17        | 179.21        | 262.0    |
| c3       | 110.26        | 348.27        | 365.3    |
| c5       | 380.17        | 324.05        | 499.5    |
| c7       | 16.66         | 372.63        | 373.0    |

Compound 1 and 5 are J=1-dominated (dipole-octupole balance ρ < 1); compound 3 is
mixed (ρ = 3.16); compound 7 is essentially pure J=3 (ρ = 22.4, J=3 carries 99.5%
of HRS intensity).

---

## Structural Descriptors (B3LYP-D3BJ/6-31G(d) DFT geometry)

| Compound | n_rings | n_shared_bonds | n_int_ge3 | total_twist (°) | max_twist (°) | R_gyr_C (Å) | aspect |
|----------|---------|---------------|-----------|-----------------|---------------|-------------|--------|
| c1       | 7       | 6             | 0         | +26.95          | 13.77         | 3.20        | 1.82   |
| c3       | 9       | 10            | 4         | −24.49          | 15.53         | 3.63        | 2.43   |
| c5       | 13      | 18            | 5         | −23.11          | 10.47         | 4.04        | 2.74   |
| c7       | 15      | 24            | 11        | +16.89          | 5.93          | 4.27        | 3.10   |

Compound 7 has 11 rings with ≥3 fusion bonds (fusion classes 3–5), indicating a
highly congested pericondensed topology that suppresses the per-ring twist and
produces near-cancellation of β_vec (21.5 au despite ‖β‖ = 373 au), leaving
pure J=3 octupole character.

---

## Structure–NLO Relationship

**β_HRS magnitude** does not scale simply with ring count. Compound 5 (13 rings)
shows the highest β_HRS (1.77×10⁻³⁰ esu), roughly 1.9× that of compound 1 (7
rings). Compound 7 (15 rings, largest system) has a β_HRS (1.00×10⁻³⁰ esu)
comparable to compound 1, because cancellation across its near-symmetric
pericondensed framework almost zeroes β_vec.

**DR and tensor character** vary strongly. High DR (≈4.5–4.8, compounds 1 and 5)
corresponds to J=1-dominant response, typical of elongated helical systems where a
net dipole vector organises the tensor. Low DR (≈1.5–1.9, compounds 3 and 7)
corresponds to J=3-dominant or mixed response; for compound 7 this is extreme:
the J=3 fraction exceeds 99%, making it a rare essentially pure octupolar NLO
chromophore despite being an all-carbon PAH.

**Ring fusion topology** is the structural control variable. The transition from
linear-pericondensed (compound 1, all fusion-class-1/2) to fully pericondensed
(compound 7, fusion classes up to 5) progressively suppresses twist angles and
rotates tensor character from J=1 toward J=3.

---

## Sensitivity Analysis

Two cross-checks per molecule:
- **wB97XD/6-31+G(d)** single-point at the B3LYP-D3BJ/6-31G(d) geometry
- **CAM-B3LYP/6-31+G(d)** single-point at GFN2-xTB geometry

| Compound | Reference β_HRS | wB97XD Δ%  | CAM/xTB Δ%  |
|----------|----------------|-----------|-------------|
| c1       | 0.914          | −11.1%    | −11.9%      |
| c3       | 1.031          | −1.5%     | +12.1%      |
| c5       | 1.773          | −8.5%     | +6.3%       |
| c7       | 0.996          | −3.9%     | +19.8%      |

β_HRS values are stable to within ~12% for three of the four compounds across both
variants. Compound 7 at the xTB geometry shows the largest deviation (+19.8%);
this compound's near-zero β_vec is highly sensitive to small geometry changes
because the tensor character is dominated by cancellation. The tensor ratio ρ is
more sensitive than β_HRS magnitude: ρ for compound 7 ranges from 4.9 (wB97XD) to
14.6 (CAM/xTB geometry) vs. 22.4 at the reference DFT geometry, confirming that the
pure-J=3 character is real but its quantitative value is geometry-dependent.

---

## Computational Details

**Geometry and frequencies:** B3LYP/6-31G(d) with EmpiricalDispersion=GD3BJ,
Opt=Tight, Freq, Int=UltraFine, SCF=Tight; GFN2-xTB pre-optimised geometries as
starting points (xTB tight convergence).

**Static Polar:** Link1 CAM-B3LYP/6-31+G(d), Polar, Geom=Check, Guess=Read,
Int=UltraFine, SCF=(Tight,XQC); analytic coupled-perturbed DFT, ω = 0.

**HRS formula:** β_HRS = √(⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩), isotropic SO(3) average,
90° scattering geometry, vertically polarised incident light.

**Decomposition:** J=1 part β¹_ijk = (1/5)(δ_ij v_k + δ_ik v_j + δ_jk v_i)
where v_i = Σ_j β_ijj; J=3 = β − β(J=1). Orthogonality of parts verified
numerically to < 10⁻¹¹.

**Job IDs (all managed, traceable):**
- Gaussian opt+freq: c1=job_5cf20d630f6e422ab2978a5942e26ced,
  c3=job_490594cb547849c88f6759249dcecc66,
  c5=job_73e6da96d5444b3292a1f56436a77c07,
  c7=job_f0cb6f29575c4d2d93b5ff9b8fc35eeb
- HRS tensor analysis: job_e75b40bf7ab44f6996cabf8325b742d0
- Structural descriptors: job_a4f848f47a6b4e69b682d6524cb0ca42
- Sensitivity analysis: job_de0b02227c4c4676867ac8d9dc4c28de
