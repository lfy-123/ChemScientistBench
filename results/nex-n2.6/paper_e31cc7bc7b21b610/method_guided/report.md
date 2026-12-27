# Ir₂(Hap)₄ — what holds the short Ir–Ir contact together?

**Direct answer.** The complete neutral Hap model Ir₂(Hap)₄ (C₂₄H₂₀Ir₂N₄O₄, singlet) has a stable gas-phase structure in which two square-planar Ir(N,O)₂ units are rotated 90° about the Ir–Ir axis, giving an **Ir–Ir distance of 2.4881 Å** (PBE0-D3BJ/def2-TZVP, def2-ECP on Ir). The contact is a **net metal–metal single bond**: a dominant σ component (occupied MO 105, ≈90 % Ir 5d/6s character, overlap population +0.0584) plus π-type metal–ligand bonding combinations (+0.0389) and a negligible δ contribution (+0.0038) — a net occupied Ir–Ir overlap population of **+0.1011** and a **Mayer bond order of 0.9267** — while 22 weakly antibonding occupied orbitals (σ\*, π\*, δ\* mixtures with up to 74 % Ir d character) thin the bond out. The state is a **robust closed-shell singlet** (broken-symmetry check lies 0.055 kJ/mol *above* the restricted solution, ⟨S²⟩ = 0), consistent with the reported diamagnetism, and the dimer is bound by **164.7 kJ/mol** against two relaxed [Ir(Hap)₂] doublet fragments. A finite orientation test shows the account is **constrained by the relative arrangement of the coordination units**: forcing the aminophenolate rings into the eclipsed (0°) arrangement gives a second genuine minimum **34.2 kJ/mol higher** (35.0 kJ/mol in G at 298.15 K) with the Ir–Ir bond **lengthened by 0.170 Å to 2.6585 Å**, the Mayer bond order cut to 0.7318, the net overlap population cut by 29 %, and the HOMO switching from ligand-based to **Ir–Ir antibonding**. The experimental Egan distance **2.5584(4) Å** lies between the two idealized orientations.

---

## 1. Model and action sequence

**Model boundary.** `data/Hap_core_identity.json` defines the reduced model: two Ir centers, each chelated by two ortho-aminophenolate (Hap, C₆H₅NO) N,O donors (Ir1: O3/N4 + O15/N16; Ir2: O27/N28 + O39/N40; N–H hydrogens 51–54), 54 atoms, neutral, singlet. The experimental system (`data/dimer_identity.json`, `data/Egan_identity.json`) is a dimer of bis(iminoxolene) *macrocyclic* ligands; Hap keeps the Ir₂(N₂O₂)₂ core and the square-planar coordination but drops the straps and *t*-Bu groups. Formal oxidation states and bond orders are *not* imposed by the input.

**Steps actually executed** (all as managed jobs; ids in `report/results.json`):

1. **Build** (`code/build_hap_dimer.py`): constructed both orientation candidates from the supplied connectivity — square-planar IrN₂O₂ units (Ir–O = Ir–N = 2.0 Å, Ir–Ir = 2.6 Å) with the aminophenolate rings tilted 45° away from each other — differing only in the rotation about the Ir–Ir axis: **0° (C₂h, eclipsed)** and **90° (S₄, interleaved)**, dihedral O3–Ir1–Ir2–O27 = 0°/−90°. Validated against all 52 supplied bonds (1.02–1.472 Å) and all 8 Ir–donor distances (2.000 Å) → `outputs/build_summary.json`.
2. **Pre-optimize** (xTB 6.7.1, GFN2, dihedral-constrained): relaxed both candidates (C2h: Ir–Ir 2.6717 Å; S4: 2.5508 Å) → `outputs/xtb_preopt_analysis.json`.
3. **DFT refine + characterize** (ORCA 6.1.1): `! PBE0 def2-TZVP RIJCOSX D3BJ TightOpt Freq TightSCF` with `%geom constraints { D 2 0 1 26 ±90/0 C }` (def2-ECP on Ir; 24 cores × 3800 MB per job). Analytical Hessian frequencies evaluated in the **full 3N−6 space**.
4. **References**: relaxed [Ir(Hap)₂] doublet monomer (27 atoms) and a separated-fragment single point (fragments at dimer geometry, ±3 Å along z).
5. **Stability check**: unrestricted (broken-symmetry) singlet at the S4 minimum.
6. **Wavefunction export**: `orca_2json … -json` with MO coefficients, basis, S-matrix (`code/orca_mo_export.conf`).
7. **Bonding analysis** (`code/analyze_electronic.py`, managed): per-MO Ir₁–Ir₂ overlap populations M_i = Σ_{μ∈Ir1,ν∈Ir2} C_μi S_μν C_νi, decomposed into σ/π/δ channels about the Ir–Ir axis from the block structure of the Ir₁–Ir₂ overlap matrix — applied directly in the molecular frame for the S4 minimum (Ir–Ir axis = molecular z to within 0.005°; an orthogonal real-spherical-harmonic rotation into the axis frame, verified by invariance of the total, is used when the axis is tilted), frontier-orbital fragment compositions, Mayer bond orders, Mulliken charges.
8. **Geometry comparison** (`code/analyze_structures.py`): like-for-like structural table for both minima.

**Software/parameters.** ORCA 6.1.1 (PBE0 hybrid, D3(BJ) dispersion, def2-TZVP + def2-ECP(60e) on Ir, RIJCOSX, TightSCF/TightOpt, analytical Hessian); xTB 6.7.1 (GFN2, pre-optimization only); numpy-based analyses in the managed `core` runtime. Thermochemistry: **298.15 K, 1 atm ideal-gas standard state**, harmonic. Gas phase throughout.

## 2. Results

### 2.1 Stable structure (S4 orientation)

| quantity | value |
|---|---|
| Ir–Ir | **2.4881 Å** |
| Ir–O (×4) / Ir–N (×4) | 1.997 Å / 1.922 Å |
| O–Ir–N bite (×4) | 79.8° |
| trans O–Ir–O / N–Ir–N | 171.3° / 166.5° |
| lowest frequency | +10.09 cm⁻¹ (soft torsion); **0 imaginary modes** |
| E, H, G(298 K) | −1654.3376098, −1653.9014849, −1653.9854634 Eh |
| Mulliken charges | Ir +0.54 (×2), O −0.44, N −0.25 |
| HOMO–LUMO gap | 2.564 eV |

All four donors of each type are equivalent — the optimized structure retains the S4-type symmetry of the start. Because the full Hessian has **no imaginary modes**, this is a genuine local minimum (not merely a constrained stationary point); global-minimum status is not claimed.

### 2.2 Bonding account (occupied + unoccupied, metal + ligand)

Net occupied Ir–Ir overlap population **+0.1011**, split **σ +0.0584 / π +0.0389 / δ +0.0038** (two degenerate |m|=1 and |m|=2 component pairs each; classification verified against the def2-TZVP Ir basis composition — σ 14, π 8+8, δ 4+4, φ 1+1 functions per Ir — with max cross-channel overlap 0.0012):

- **Supports bonding:** MO 105 (E = −0.368 Eh, M = +0.0957, σ channel) — ~90 % metal (Ir1_d 32.5 % + Ir2_d 32.5 % + Ir s/p 24.2 %): the classic dz₂/s σ bond along Ir–Ir; degenerate MOs 117/118 (M = +0.0255 each, π channel, 36–46 % Ir d + ~54 % ring carbon): metal–ligand π combinations that also bond the metals.
- **Opposes bonding (occupied):** 22 orbitals with small negative M, largest MO 127 (σ-type, M = −0.0182), MO 120 (δ\*, 74 % Ir d, M = −0.0109), MOs 125/126 (π\*, M = −0.0088 each) — mostly ligand-centred combinations with metal d admixture.
- **Unoccupied:** LUMO/LUMO+1 (degenerate, M = −0.0384, Ir d + donor N + ring) and LUMO+2 = σ\*(Ir–Ir) (M = −0.0532, 51 % Ir) are the acceptors that would be filled on oxidation.
- **Cross-checks:** Mayer BO 0.9267 reproduced exactly by the independent analysis; Mulliken charges (Ir +0.54 vs formal +2) show strongly covalent Ir–ligand bonds (Ir–N BO 0.93, Ir–O 0.66).

A one-line “σ bond from dz₂” is therefore **not** the whole story: the π channel contributes ~2/3 as much as σ, ligand orbitals permeate every frontier orbital, and occupied antibonding combinations remove roughly a third of the gross bonding.

### 2.3 Orientation test (finite, two minima)

| | S4 (90°, interleaved) | C2h (0°, eclipsed) |
|---|---|---|
| dihedral O3–Ir1–Ir2–O27 | −90.0° | 0.0° |
| Ir–Ir | **2.4881 Å** | **2.6585 Å** |
| Mayer BO Ir–Ir | 0.9267 | 0.7318 |
| occupied Ir–Ir overlap pop. | +0.1011 | +0.0723 (−29 %) |
| ΔE_elec / ΔH / ΔG (298 K) | — | **+34.2 / +34.5 / +35.0 kJ/mol** |
| lowest frequency | +10.09 cm⁻¹ | +15.69 cm⁻¹ |
| imaginary modes | 0 | 0 |
| HOMO | ligand-based (69 % ring C, 17 % N), M = +0.0221 | **Ir–Ir antibonding** (55 % Ir d), M = −0.0349 |
| main σ-bond MO | MO 105, M = +0.0957, ~90 % metal | MO 114, M = +0.0675, 40 % Ir d + 14 % O + 21 % ring |

Both structures are **genuine minima** (full-space Hessians, zero imaginary modes) — the test compares two real conformers, not a constrained saddle. Eclipsing the aminophenolate rings costs ~35 kJ/mol and simultaneously lengthens *and* weakens the Ir–Ir bond; at 298 K the S4 form is favored by a Boltzmann factor of ~10⁻⁶·⁵ against C2h. The torsional barrier at intermediate angles was not computed (finite test, not a surface).

### 2.4 Bond energy arithmetic

Ir₂(Hap)₄ (singlet, E = −1654.3376098 Eh) → 2 [Ir(Hap)₂] (doublet, E = −827.1374306 Eh each):

D(E) = 2(−827.1374306) − (−1654.3376098) = **+0.062748 Eh = +164.7 kJ/mol** (endothermic separation). A vertical reference with the fragments pulled 6 Å apart at fixed internal geometry gives +0.131598 Eh = 345.6 kJ/mol (upper bound: the restricted singlet over-describes two distant doublets and the fragments are unrelaxed).

### 2.5 Relation to experiment

The experimental Egan dimer (2.5584(4) Å, diamagnetic) sits **between** the two computed orientations: the 90° interleaved Hap minimum is 0.070 Å *shorter* and the 0° eclipsed minimum 0.100 Å *longer* than experiment. The model therefore supports the qualitative inference that an **unsupported Ir–Ir single bond between two square-planar Ir(N,O)₂ units** — of the σ(dz₂/s)+π character described above, in a closed-shell singlet — can be as short as observed, while the real (strapped, tert-butylated) ligand environment plausibly holds the experimental distance between the idealized orientations. What does **not** transfer: a quantitative distance prediction (straps, packing, solvation and spin–orbit effects are absent), a unique bond-order assignment, and any statement about excited states.

## 3. Key output files

- Structures: `outputs/structures/hap_dimer_S4_optimized.xyz`, `outputs/structures/hap_dimer_C2h_optimized.xyz` (plus initial/xTB/monomer/separated geometries in the same directory)
- ORCA opt+freq outputs: `outputs/execution_jobs/job_08d51a558bbc4059bbc4d19e5ac8c70e/` (S4), `outputs/execution_jobs/job_74a0c62da3684297b45bed1e3e492689/` (C2h) — stdout logs, `.hess` Hessians, `.xyz` final geometries; inputs in `code/orca_*_optfreq.inp`
- Auxiliary ORCA jobs: monomer `job_2c8728047dbc4cb0af3b6959bb5a71f3`, separated fragments `job_e226729011c84d8ab91a392f5ca9d4ac`, broken-symmetry check `job_5067a044d90f4cc89573f553febfb0b8`
- Wavefunction exports: `outputs/execution_jobs/job_e7c90d3c52474eefa6e73eb88586681f/orca_s4_optfreq.json`, `outputs/execution_jobs/job_fc437f55b04a41b0b4771582506a13aa/orca_c2h_optfreq.json`
- Analyses: `outputs/bonding_analysis_S4.json`, `outputs/bonding_analysis_C2h.json`, `outputs/dft_geometry_analysis.json`, `outputs/xtb_preopt_analysis.json`, `outputs/build_summary.json`; programs in `code/` (`build_hap_dimer.py`, `analyze_electronic.py`, `analyze_structures.py`, `extract_monomer.py`)

Full provenance (ids, hashes, job records) is in `report/results.json`.

## 4. Limitations

- Hap omits the Egan straps and *t*-Bu groups: the experimental distance is **bracketed**, not reproduced; no full-Egan or periodic/packing calculation was made.
- Scalar relativity only (def2-ECP); spin–orbit coupling not computed. Single-determinant KS-DFT; no multi-reference treatment; only the singlet surface explored per scope.
- Harmonic, gas-phase thermochemistry; the softest modes (10–16 cm⁻¹) carry extra uncertainty in their entropic terms (the 35 kJ/mol gap is dominated by electronic energy).
- Mulliken overlap populations and Mayer indices are basis-dependent; they are used comparatively at identical basis and cross-checked against ORCA’s printed Mayer values. The σ/π/δ decomposition is reported for the S4 minimum; for C2h only the frame-independent total is quoted (the computed C2h frame has a tilted/offset Ir–Ir axis).
- The 45° torsional barrier between the two minima was not computed; the orientation test is finite by design.
- Superseded attempts (first build with misplaced H atoms; a sign-inconsistent xTB constraint; rejected/rerun analysis submissions; early analysis variants with a non-orthogonal rotation) are documented in `results.json` and are not used as evidence.
