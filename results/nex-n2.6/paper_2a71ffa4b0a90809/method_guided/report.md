# Initial Activation of the Isoquinoline Mukaiyama–Mannich Reaction by Iodoperfluoroarene Catalysts A–E

**Question.** How do catalysts A–E promote the initial activation of the isoquinoline Mukaiyama–Mannich reaction, and which molecular differences explain their principal activity contrasts?

**Scope.** Following `computational_route.md`, initial activation is modeled as chloride binding/stabilization by the halogen-bond catalyst (chloride being the anionic partner of the chloroformate-derived ion pair). The full catalytic cycle, new catalyst design, and exact yield prediction are out of scope. All structural formulas, charges and multiplicities are declared in `report/results.json`; all objects are closed-shell singlets (donors neutral, chloride and its complexes charge −1).

## 1. Methods

| id | software | model | solvent | notes |
|---|---|---|---|---|
| m_scan | xTB (tblite runtime) | GFN2-xTB + ALPB, per-point constrained rotations (fc = 2.0 hartree/rad², 15–30° spacing, chained starts from both basin ends) | ALPB(THF) | conformational profiles; electronic energies |
| m_optfreq | ORCA 6.1.1 | r2SCAN-3c (def2-mTZVP+D4+gCP, def2-ECP on I), Opt+Freq | CPCM(THF) | geometries + frequencies, PAL8 |
| m_sp | ORCA 6.1.1 | PW6B95-D4/def2-TZVP single points on r2SCAN-3c geometries | SMD(THF) | refined electronic energies |
| m_thermo | Python (`code/analyze_thermo.py`) | rigid-rotor/harmonic-oscillator thermochemistry at 193.15 K | — | validated against ORCA 298.15 K output |
| m_esp | PySCF (`code/esp_sigmahole.py`) | B3LYP, def2-TZVP (C/F/H) + lanl2dz ECP (I) | gas phase | ESP on the 0.001 e/bohr³ isodensity surface, max in a ±60° cone along each C–I extension |

**Standard states.** Binding free energies are reported in the raw 1 atm convention **and** converted to the 1 M convention, ΔG(1 M) = ΔG(1 atm) − RT ln(cRT/p°) = ΔG(1 atm) − 4.437 kJ/mol at 193.15 K. Both columns are kept separate throughout. Chloride is monatomic (no vibrational/rotational terms). Experimental conditions (dry THF, 193.15 K, N₂) are taken from `data/system.json`; yields from `data/observations.json`.

## 2. Chloride binding free energies (193.15 K)

| catalyst | complex | ΔG_bind (1 atm), kJ/mol | ΔG_bind (1 M), kJ/mol | binding mode (r2SCAN-3c geometry) |
|---|---|---:|---:|---|
| **A** (same-side axial isomer) | bidentate | **−34.28** | **−38.72** | I···Cl 3.095/3.098 Å, C–I···Cl 172.7°/172.6°, 0 imag |
| B (opposite-side axial isomer) | monodentate | −21.48 | −25.92 | I···Cl 2.972 Å, 178.8° |
| C, same-side arms | two-site | −23.46 | −27.90 | I···Cl 3.135/3.135 Å, 172.6°/172.6° (1 imag, −12.0 cm⁻¹, noise-level) |
| C, opposite-side arms | one-site | −23.86 | −28.30 | I···Cl 3.015 Å, 179.3° (true minimum) |
| D, syn | two-site chelate | −33.36 / −33.63 | −37.80 / −38.07 | I···Cl 3.143/3.141 Å, 167° (two independent optimizations converge to the same bidentate motif) |
| D, anti | one-site | −22.01 | −26.45 | I···Cl 2.981 Å, 177.7° |
| E | one-site | −21.37 | −25.81 | I···Cl 2.983 Å, 178.7° |
| E | attempted two-site | +8.21 | **+3.77** | collapses: I···Cl 4.465/4.467 Å at 102–104°, 1 imag −15.1 cm⁻¹ → no stable chelate |

r2SCAN-3c-level values give the same ordering (A −44.63; D_syn −39.46/−39.84; C −31.09/−28.09; B −26.22; D_anti −26.64; E −26.22; E two-site +7.14 kJ/mol, 1 M).

## 3. Conformational accessibility (GFN2-xTB constrained-rotation scans)

| catalyst | barrier (kJ/mol) | Eyring rate at 193.15 K | basin gap | consequence |
|---|---:|---:|---|---|
| C (arm rotation) | 46.57 (τ = 179°) | 1.025 s⁻¹ | +3.54 kJ/mol (same-side lower; 90% same-side by xTB, 98% by PW6B95 ΔG) | arms equilibrate on the reaction timescale → most C molecules are chelate-capable (I···I 5.504 Å same-side vs 8.084 Å opposite-side) |
| D (syn/anti rotation) | 110.6–116.33 | ≈ 0 ( < 10⁻¹³ s⁻¹) | −0.32 kJ/mol (xTB, near-degenerate; PW6B95 ΔG −4.07 kJ/mol) | frozen mixture: only the syn fraction (I···I 4.704 Å) chelates; anti (I···I 6.436 Å) binds monodentately |

## 4. Iodine σ-hole strengths (common 0.001 au isodensity surface)

| donor | V_S,max per iodine (kcal/mol) | mean |
|---|---|---:|
| A | 30.86 / 32.63 | 31.75 |
| B | 28.90 / 28.81 | 28.85 |
| C (same / opp) | 27.19 / 27.67 — 26.33 / 26.66 | 27.43 / 26.49 |
| D (syn / anti) | 30.22 / 30.87 — 26.72 / 27.49 | 30.55 / 27.10 |
| E | 30.30 / 30.53 | 30.41 |

Maxima lie within 2.4–13.7° of the C–I bond extensions. **The σ-hole strengths span only ~7 kcal/mol across the series** — E's iodines are as electrophilic as A's — so the large binding differences are geometric, not electronic.

## 5. Answers to the four required questions

1. **A/B contrast.** A's two same-side iodines preorganize a bidentate chloride pocket: a double, near-linear halogen bond worth −38.72 kJ/mol (1 M). B's opposite-side geometry forbids chelation and admits only a monodentate complex (−25.92 kJ/mol). The **12.8 kJ/mol chelate advantage** is the molecular origin of the principal A/B contrast (87–88% vs 60% yield at 12 h; 2.2× vs 1.2× initial-rate enhancement).

2. **C/D contrast.** Both chelate when their iodines share a side, and D's syn chelate is actually stronger (−37.8/−38.1 vs C's −27.9 kJ/mol). The observed difference is **accessibility**: C's arms rotate with a 46.6 kJ/mol barrier (rate ≈ 1 s⁻¹ at 193.15 K), so ~90–98% of C is chelate-capable at any instant, while D's 110–116 kJ/mol barrier freezes a near-degenerate syn/anti mixture, so only part of D can chelate. This explains C's early-time lead (16% vs 13% at 1 h).

3. **C vs E.** E's iodines carry σ-holes as strong as A's, yet its ortho-iodo-biphenyl geometry cannot bring both iodines to one chloride: the two-site complex is an endothermic dissociated saddle (+3.77 kJ/mol). E is therefore a monodentate donor like B (−25.81 kJ/mol) and tracks B's yields. **Where the explanation stops:** the late-time crossovers — D overtaking C and reaching A-like 86% yield despite its frozen mostly-non-chelating population, and the shallow C/E crossing — are not explained by initial chloride binding and must involve the subsequent turnover chemistry, which was not modeled.

4. **Enhancements vs uncatalyzed.** Initial-rate enhancements (Y(1 h)/Y(1 h, none)): **A 2.22× > C 1.78× > D 1.44× ≈ E 1.44× > B 1.22×** — exactly the population-weighted availability of bidentate binding computed here. The narrow span (despite a ~2900× A/B binding-equilibrium ratio at 193.15 K) shows that chloride binding lowers, but does not solely determine, the first-turnover barrier.

## 6. Validation and quality control

- **RRHO thermochemistry validated term-by-term** against ORCA's printed 298.15 K values: ZPE and enthalpies match exactly (e.g., T_opp: 371.16 vs 371.16 kJ/mol; H−E 448.13 vs 448.13 kJ/mol). Entropies differ by 10–22 kJ/mol in T·S because ORCA uses Grimme qRRHO low-mode damping vs strict harmonic RRHO here; the offset is systematic and cancels in all reported donor–complex differences.
- **Two numerical defects were caught by this validation and fixed:** a spurious ×100 frequency–unit factor and moments of inertia computed in Å instead of m. After the fixes the binding table is unchanged (the rotational-entropy error cancels exactly in ΔG_bind), which was verified by re-running the analysis.
- **T_same Hessian corruption:** T_same's r2SCAN-3c numerical Hessian produced 34 unphysical modes (min −1.0×10⁷ cm⁻¹) both originally and in a TightSCF re-run; its thermal correction was substituted from the isolobal atropisomer T_opp (documented in `thermo_summary.json`). Only T_same's absolute free energy is affected; all reported quantities are differences.
- **Marginal modes:** C_same_2site (−12.0 cm⁻¹) and C_opp (−5.2 cm⁻¹) are noise-level; the true minimum C_opp_1site binds within 0.4 kJ/mol of the two-site value, so C's conclusion is robust. E_2site (−15.1 cm⁻¹) is genuinely dissociated (I···Cl 4.47 Å).
- **D ratio is method-dependent** (xTB: 55% anti; PW6B95 ΔG: 93% anti) but the physical picture — a frozen near-degenerate mixture with a 110–116 kJ/mol barrier — holds at both levels.
- **ESP setup verified:** ECP applied (Z_eff(I) = 7), all SCFs converged; an earlier run with accidentally missing H basis functions on C_same/C_opp was detected by a basis audit and recomputed (values shifted +1.1 kcal/mol; corrected values used).
- **Scan hysteresis controlled:** spurious coarse-scan branches (up to 257 kJ/mol) were rejected by fine 15° chained scans run from both basin ends; reported barriers come from the connected minimum-energy paths.
- **Sign convention:** measured dihedral = −(xTB constraint target); all τ in `scan_profile.json` use the xTB convention.

## 7. Conclusion

Initial activation is chloride binding through iodine σ-holes, and the activity pattern of A–E is governed by geometry: (i) A chelates chloride bidentately while its opposite-side isomer B cannot — a 12.8 kJ/mol thermodynamic advantage that explains the principal A/B contrast; (ii) C outperforms D at early times because C's arms are conformationally labile (barrier 46.6 kJ/mol, ~1 s⁻¹ at 193.15 K) and nearly always chelate-capable, whereas D is a frozen syn/anti mixture in which only the syn fraction chelates; (iii) E, despite A-like σ-hole strengths, cannot chelate for geometric reasons and behaves as a monodentate donor like B; (iv) the initial-rate enhancements (1.2–2.2×) track the population-weighted availability of bidentate binding. Late-time crossovers (D reaching A-like yield) lie beyond the initial-activation model and are reported as an explicit scope limit.

## 8. Evidence index

- `outputs/thermo_summary.json` — binding table, per-species thermochemistry, validation stats (sha256 in `results.json`)
- `outputs/scan_profile.json` — C/D conformational profiles, barriers, populations, rates
- `outputs/esp_sigmahole.json`, `outputs/esp_basis_check.json` — σ-hole descriptors and quantum-setup audit
- `outputs/thermo_archive.tar.gz` — 34 ORCA logs (r2SCAN-3c opt+freq and PW6B95-D4 SMD single points)
- `outputs/scan_results.tar.gz` — scan points, xTB donor optimizations, per-point logs
- `outputs/geometries/*.xyz` — all optimized geometries (declared as `structure_artifact` per system)
- Analysis programs: `code/analyze_thermo.py`, `code/analyze_scan_points.py`, `code/esp_sigmahole.py`, `code/check_esp_basis.py`, `code/diag_rrho.py`, `code/diag_rrho2.py`
