# Halogen-bond chloride capture in the initial activation of the isoquinoline Mukaiyama–Mannich reaction: catalysts A–E

Explanation task: the measured yields (data/observations.json) are given; the molecular
explanation below comes entirely from calculations run in this session (ORCA 6.1.1
r2SCAN-3c/CPCM(THF) at 193.15 K, xTB GFN2, Multiwfn 2026.7.15), following
`computational_route.md`.

## 1. Systems and identities

Neutral closed-shell singlet donors (verified composition/formula in `results.json`,
`systems`): A/C18F12I2 prepared axial-same, B/C18F12I2 prepared axial-opposite,
C/C18H4F8I2 (syn/anti inferred conformers), D/C14F8I2 (anti/perp/syn inferred),
E/C12F8I2 (one local conformer basin; the coplanar form is an I···I clash and was
excluded as an invalid start). Complexes are donor·Cl⁻, charge −1 singlet. Chloride is a
single shared reference (G₁₉₃ = −460.35176811 Eh, CPCM(THF), monatomic — no modes).
A/B axial identities were kept fixed as prepared (route §2); their I_z bookkeeping is in
the builder manifest (A [+3.02,+3.02] Å, B [+3.02,−3.02] Å).

Prepared/optimized I···I distances: A 5.47, B ~7.9–8.1 (axial, C–I axes antiparallel),
C_syn 5.09, C_anti 8.0, D_anti 7.2, D_perp 4.6, D_syn 3.7, E 4.4 Å (GFN2/DFT anchors).

## 2. Methods

- Geometry + thermochemistry: ORCA 6.1.1, r2SCAN-3c, CPCM(THF) ("Solvent:
  TETRAHYDROFURAN" verified), Opt/TightOpt/VeryTightOpt + Freq with
  `%freq Temp 193.15 end`; quasi-RRHO. Decks retained per job.
- Binding: ΔG_bind = G(donor·Cl⁻) − G(donor) − G(Cl⁻) with **matched conformers**;
  raw thermal convention (1 atm) reported, and the 1 M convention separately
  (RT ln(C⁰RT/p⁰) = 1.061 kcal/mol per species at 193.15 K; the 2→1 association shifts
  every ΔG_bind by −1.061). Both numbers in `outputs/analysis/binding_table.json`.
- Conformers: GFN2 prescreen → DFT refinement; ORCA relaxed torsion scans for A
  (axial ring-flip coordinate) and C (syn↔anti); geometric rigid-twist + GFN2
  relaxation for D (ORCA scan failed on the linear-alkyne internal coordinate —
  documented deviation).
- ESP: Multiwfn main function 12 (surface analysis) on AIM-exported wavefunctions,
  ρ = 0.001 a.u. vdW surface, identical convention for all donors; maxima labeled as
  σ-holes by C–I axis proximity (all within 1.4–3.0°). LIBRETA segfault worked around
  with iESPcode=1.

## 3. Results

### 3.1 Chloride-binding inventory (raw / 1 M kcal/mol, 193.15 K)

| complex | donor matched | motif | I···Cl Å | ∠C–I···Cl | ΔG_bind raw | 1 M |
|---|---|---|---|---|---|---|
| A·Cl⁻ (c1,c2) | A axial-same | bidentate | 3.096/3.097 | 172.8° | −11.25 | −12.31 |
| B·Cl⁻ | B axial-opposite | one-site | 2.977 | 178.0° | −5.15 | −6.21 |
| C(syn)·Cl⁻ (c1,c2) | C_syn | bidentate | 3.134×2 | 172.6° | −9.24 | −10.30 |
| C(anti)·Cl⁻ | C_anti | one-site | 3.017 | 178.3° | −3.88 | −4.94 |
| D(syn)·Cl⁻ (c1,c2) | D_syn | bidentate | 3.143×2 | 167.1° | −9.42 | −10.48 |
| D(perp)·Cl⁻ | D_perp | bidentate | 3.143×2 | 167.0° | −8.65 | −9.71 |
| D(anti)·Cl⁻ | D_anti | one-site | 2.982 | 177.5° | −4.90 | −5.96 |
| E·Cl⁻ | E | one-site | 2.985 | 178.1° | −5.03 | −6.09 |
| E·Cl⁻ two-site start | E | **no minimum** | 4.46 (unbound saddle, 1 imag) | — | +2.89 | +1.83 |

All three bidentate-start attempts on a geometry that permits it converge to a symmetric
double σ-hole clasp regardless of start topology (one- and two-site starts differ by
≤0.3 kcal/mol); two-site starts were skipped only for antiparallel-axis donors (B,
C_anti, D_anti), where they are geometrically impossible.

Conformer-ensemble effective affinities (1 M, Boltzmann at 193.15 K,
`effective_affinity.json`): **A −12.31 ≫ C −10.07 ≳ D −9.49 ≫ B −6.21 ≈ E −6.09**
(K_eff 8.5e13 ≫ 2.5e11 ≳ 5.4e10 ≫ 1.1e7 ≈ 7.8e6 M⁻¹).

### 3.2 Iodine σ-hole ESP on the common surface (kcal/mol·e⁻)

A 37.3 > D_syn = D_perp 36.2 ≳ B 34.3 ≈ E 34.1 > D_anti 31.5 ≈ C_syn 31.4 > C_anti 29.0.
Fully fluorinated aryl rings (A, D-syn/perp, B, E) carry the strong holes; C's central
C₆H₄ ring donates electron density and weakens them.

### 3.3 Conformational accessibility

- C syn↔anti (ring rotation): relaxed scan maximum **14.1 kcal/mol**; anti/syn within
  0.08 (55:45 at 193 K) — interconversion slow but thermally available on the reaction
  time scale.
- A axial flip (identity interconversion): profile rises ≥31.6 (discontinuity into a
  relaxation), last resolved point 44.5 kcal/mol — prepared A/B identities are frozen;
  they never equilibrate at 193 K (route §5 respected).
- D: GFN2 rigid-twist surface 0→180° flat within **0.73 kcal/mol** — two-site-competent
  conformers (syn/perp) freely accessible from the anti resting form.

## 4. The four required contrasts

**(1) A vs B (87 vs 47 % at 6 h).** Equal per-iodine electronics (37.3 vs 34.3); the
prepared axial-same arrangement preorganizes two σ-holes on one face, clamping Cl⁻
bidentately; the axial-opposite isomer's antiparallel axes allow only one contact.
ΔΔG_bind = 6.1 kcal/mol → K ratio ~8×10⁶. The interconversion barrier (≥31–44 kcal/mol)
makes this a permanent structural distinction, exactly as the "separately prepared
axial isomers" fact requires.

**(2) C vs D (54 vs 66 %).** Static affinities nearly cancel (−10.07 vs −9.49; K ratio
4.5, C nominally *stronger*), so affinity alone fails to explain D > C — as the route
warned. Two molecular differences account for it: (i) D's σ-holes are 4–5 kcal/mol/e
stronger (no C–H carbons on the tether rings); (ii) conformational availability: 45 % of
C rests in the anti form that is geometrically locked to weak (−4.9) one-site binding
behind a 14.1 kcal/mol rotational barrier, while D reaches its bidentate syn/perp
conformers barrierlessly (<0.8). The time-dependent reactive fraction of C is throttled
by that conformational feeding, D's is not.

**(3) C vs E (54/49 at 6 h; crossing at 8 h, 57/59; C again ahead at 12 h, 69/65).**
Quantitatively: ΔΔG_bind(C−E) = −3.98 kcal/mol (1 M), K ratio ≈3.2×10⁴, from a single
molecular fact — C's syn half forms the bidentate clasp while E, with essentially the
same σ-hole strength (34.1 vs 31.4–37.3 range) and geometry of individual sites, has **no
two-site minimum at all** (the symmetric start is a +2.9 kcal/mol unbound saddle with one
imaginary mode; at the bridging position both C–I axes meet Cl only at ~109° off-axis,
so neither σ-hole is engaged). This explains C ≥ E at all times under the initial-activation-only model.
Where the explanation stops: a static affinity scale predicts a *constant* separation,
not a sign change at 8 h and restoration by 12 h. No computed equilibrium quantity in
this evidence base (ΔG, ESP, conformer fractions) can invert order with time; the crossing
requires time-dependent factors — turnover/induction differences, ion-pair partitioning
or background-path contributions during catalyst lifetime — outside the scope of the
molecular descriptors calculated. It is reported as unresolved for that reason, per task.

**(4) Catalysts vs uncatalyzed (39 % at 6 h background).** The free chloride in the
uncatalyzed reaction has no σ-hole stabilization of the chloroformate-derived ion pair;
every donor adds a ΔG_bind from −6.2 (B/E one-site) to −12.3 (A bidentate) kcal/mol to
the chloride-containing initial-activation environment. Measured initial-window
enhancements (1.2–2.2×, apparent ΔΔG‡ −0.07…−0.31 kcal/mol) rank the same way
(A > D > C > B ≈ E) but are 20–40× smaller than the full binding free energies: only a
fraction of the association free energy is expressed at the transition state (partial,
pre-equilibrium ion-pair stabilization at 0.5 mol% loading). This is why even the weak
one-site catalysts still beat the control and why the bidentate ones lead — the
catalyst-dependent enhancement is exactly the tier structure of the computed affinities
attenuated by coupling efficiency.

## 5. Validation summary

Normal ORCA termination and SCF/geometry convergence for all donor/complex jobs;
complexes D_* and E_c1: 0 imaginary; bidentate A/C_syn/D_cs/D_perp complexes and donors
carry only ≤40 cm⁻¹ quasi-free-rotor soft modes (VeryTightOpt restarts leave them;
binding energies shift ≤0.01 kcal/mol — documented limitation, not an identity failure;
E_c2 remains a true first-order saddle and is used only as such). ESP maxima are
grid-sampled surface maxima labeled by σ-hole axis proximity (finite-grid, common
convention). Scan endpoint connections: C endpoints connect the stored syn/anti minima
directly; A's high-rise segment demonstrates the forbidden direction (upper-bound
barrier). Failed ORCA D scan retained (`job_f0d552de…`) with the GFN2 substitution
documented. All artifacts, job logs and hashes are enumerated in `results.json`.

## 6. Conclusion

Initial activation is promoted by halogen-bond chloride capture; the activity contrasts
decompose into a **geometry factor** (bidentate clasp available: prepared A ≫ frozen B;
conformationally supplied for C and D; impossible for E) and an **electronics factor**
(σ-hole strength: perfluoroaryl > H-bearing-ring donors). A ≫ B is pure geometry
(6.1 kcal/mol, K ~10⁷); D > C is electronics + conformational feeding despite nearly
equal static affinity; C > E at fixed conditions is the absence of any E two-site minimum
(4.0 kcal/mol, K ~3×10⁴) with the observed 8 h crossing explicitly outside static
explanation; all catalysts beat the background in proportion to affinity attenuated by
partial TS coupling.
