# Methanethiolate addition to cross-conjugated cyclic-enone [3]dendralenes PI1 and PI2

Computational study of MeS⁻ addition (MeSH as proton reservoir) in chloroform at 298.15 K.

- **PI1** = dimethyl (2Z,4E)-3-(5-oxocyclopent-1-en-1-yl)hexa-2,4-dienedioate (C₁₃H₁₄O₅, cyclopentenone ring)
- **PI2** = the 6-oxocyclohex-1-enyl analogue (C₁₄H₁₆O₅, cyclohexenone ring)

All energies below are Gibbs free energies at 298.15 K in the **1 M standard state**
(ΔG° = ΣG°(products) − ΣG°(reactants), each species corrected by +RT ln(24.466) = +1.895 kcal/mol
per molecule relative to the 1 atm reference). Two levels are reported throughout:
**r2SCAN-3c/SMD(CHCl₃)** (geometries + frequencies) and **wB97X-3c/SMD(CHCl₃)** single points on
those geometries (values in brackets). Stoichiometries are balanced: anion binding is
PI + MeS⁻ → A⁻; product formation is PI + MeSH → P; second addition is P + MeSH → B.

---

## 1. Direct answers

### (1) Preferred monoaddition site/product for PI1

Simple Michael addition — **not** cyclization. The two best simple adducts are statistically
degenerate:

| species | site of SMe | ΔG° (kcal/mol) | wB97X-3c |
|---|---|---|---|
| **P1d** | C5 (δ, enoate next to ring) | **−1.87** | −4.02 |
| **P1a** | C2 (α, left enoate) | **−1.85** | −6.04 |
| P1g | C4 (γ) | +1.24 | −1.59 |
| P1b | C21 (β′, ring enone) | +1.72 | +1.05 |
| P1c5 (γ + C5–C24 closure, bicyclo[3.3.0]) | C4 | +3.51 | +2.52 |
| P1cg (δ + C4–C24 closure, cyclobutane-fused) | C5 | +34.38 | +33.34 |
| P1ca (α + C2–C24 closure, cyclobutane-fused) | C2 | +35.06 | +32.68 |

The anion ladder (PI1 + MeS⁻ → A⁻) is: **A1b −12.96**, A1a −7.09, A1d +0.21, A1g +5.15 kcal/mol.
The β′ anion is the kinetic adduct, but its protonated product P1b is 3.6 kcal above P1d; with
barrierless attack and barrierless protonation the addition is reversible and funnels to the
simple δ/α adducts. (wB97X-3c shifts both P1d and P1a down and marginally prefers P1a; the two
sites are within the method error bar.)

### (2) Why simple addition rather than cyclization (accessibility **and** structure)

**Accessibility.** All four C=C attack routes are barrierless (loose encounter-complex saddles
lie *below* the separated ions; no bond-forming TS exists in any scan beyond 2.7 kcal), and
enolate protonation by MeSH is barrierless (≤ 0.63 kcal). By contrast, cyclization from the
productive δ-anion A1d onto the ring ketone has **ΔG‡ = 46.8 kcal/mol** (TS with C4–C24 = 1.894 Å,
one imaginary mode at −296.5 cm⁻¹). The only low-barrier cyclization (from the γ-anion, 6.9 kcal
at xTB) requires first forming an anion that is +5.15 kcal endothermic and leads to a product
still +3.51 kcal above the reactants.

**Structure/thermodynamics.** The stable endpoint is the simple adduct P1d (−1.87). The
cyclobutane-fused cyclic products (P1cg, P1ca) are +34–36 kcal because a 4-membered ring is fused
onto the cyclopentenone; even the least-strained cyclic connectivity (P1c5, 5,5-fused
bicyclo[3.3.0]) is +5.4 kcal above P1d. Stable endpoint and accessible route coincide on simple
addition.

### (3) Second MeSH addition to the PI1 monoadduct

Incremental free energies for P1d + MeSH → bis-adduct:
**B1dien (enoate C3) −2.17 kcal/mol**, **B1ring (ring enone C21) −0.14 kcal/mol**
(wB97X-3c: −3.28 / −1.07); the bis-adduct on the cyclized skeleton (B1cyc) is +35.22.
Effective barrier for the enoate addition ≈ 6 kcal (loose complex +5.94; xTB scan 5.60).
**Thermodynamically the second addition is competitive** (thermoneutral to mildly exergonic,
modest barrier). This is distinct from the observed fraction: at 1 M standard state the
equilibrium only mildly favors the bis-adduct, so observed monoaddition reflects
stoichiometry/kinetics (limited MeSH, reversible addition, workup), not a thermodynamic
prohibition.

### (4) PI2: stability of simple vs cyclic product classes

| species | connectivity | ΔG° (kcal/mol) | wB97X-3c |
|---|---|---|---|
| **P2c5** | γ attack + C5–C25 closure (6,5-fused bicyclo[4.3.0]) | **−5.41** | −7.08 |
| P2d | simple, C5 | −3.49 | −5.92 |
| P2g | simple, C4 | −2.51 | −4.52 |
| P2a | simple, C2 | −0.59 | −4.10 |
| P2b | simple, C21 | +1.20 | −0.50 |
| P2cg | δ + C4–C25 closure (cyclobutane-fused) | +19.68 | +18.48 |
| P2ca | α + C2–C25 closure (cyclobutane-fused) | +20.59 | +17.92 |

The **6,5-fused cyclic product P2c5 is the most stable PI2 monoadduct** at both levels — unlike
PI1, where the 5,5-fused analogue P1c5 is disfavored. The cyclobutane-fused connectivities
(P2cg/P2ca) are ~25 kcal above P2c5.

### (5) PI2 accessible connectivities and contrast with PI1

All attacks are barrierless, so the simple adducts (P2d, P2g, P2a, P2b) are kinetically
accessible, and protonation is barrierless. Cyclization from the productive δ-anion A2d is
blocked (**ΔG‡ = 35.95 kcal/mol**, TS C4–C25 = 1.991 Å, one imaginary mode at −259.2 cm⁻¹), so
P2cg/P2ca are inaccessible — as in PI1 (46.8 kcal). The γ route differs qualitatively: for PI1
the γ-anion A1g is a (shallow) bound minimum and cyclizes over a 6.9 kcal barrier; **for PI2 the
optimized γ-anion dissociates to MeS⁻···PI2 (S···C4 = 2.836 Å)** — no bound γ-adduct exists at
the DFT level — so the stepwise route to the thermodynamically favored P2c5 is not available and
a concerted addition–cyclization cascade would be required (TS not located from the available
guesses). Contrast: for PI1 both thermodynamics and kinetics block cyclization; for PI2
thermodynamics favors the cyclized P2c5 but the stepwise kinetic route through a discrete anion
is not supported.

### (6) Robustness (quantitative sensitivity)

r2SCAN-3c vs wB97X-3c//r2SCAN-3c differences for balanced reactions: P1d 2.15, P1cg 1.04,
P2c5 1.67, B1dien 1.11 kcal/mol — all headline conclusions are level-independent. The most
sensitive quantities are anion binding energies (A1d differs by 7.37 kcal/mol; the dissociated
A2g by ~21), so anion-level site preferences are qualitative only. The P1d/P1a ordering flips
between levels (degenerate at r2SCAN-3c, P1a lower by 2.02 at wB97X-3c).

---

## 2. Methods

1. **Structures** (`code/gen_structures.py`, managed job `gen-structures-v6`): mapped-SMILES
   editing in RDKit with enforced (2Z,4E) diene geometry (the supplied slash encoding was 2E;
   the metadata states 2Z — enforced and verified by the C1–C2–C3–C4 dihedral), stereoisomer
   enumeration, ETKDGv3 embedding (fixed seeds), MMFF pruning; 179 structures + 19
   attack/protonation precomplexes. This run also fixed the protonation precomplex defect of the
   earlier attempt (missing transferring H).
2. **Screening** (`code/screen_conformers.py`, `screen-conformers-v6`): GFN2-xTB/ALPB(CHCl₃)
   optimization of every conformer (tblite/ASE, LBFGS), lowest-per-class DFT candidates.
3. **DFT endpoints**: ORCA 6.1.1 **r2SCAN-3c Opt+Freq SMD(chloroform)** (%pal nprocs 12,
   %maxcore 3000) and **wB97X-3c TightSCF SMD(chloroform)** single points; 43 + 43 jobs, all
   normal termination, all endpoints verified as minima.
4. **Scans**: xtb 6.7.1 GFN2-xTB/ALPB relaxed scans (`$constrain/$scan`, force constant 0.5) for
   attack (S···C 2.9→1.70 Å), cyclization (C···C from r₀+0.2→1.55 Å), protonation (H···C
   1.9→1.05 Å), second addition; 19 scans.
5. **Transition states**: r2SCAN-3c OptTS+Freq from the scan maxima; accepted only with exactly
   one imaginary frequency (4 accepted: δ-attack PI1, cyclizations from A1d/A2d, second
   addition). Failed searches (γ-cyclizations, PI2 protonation, second addition to the cyclized
   product) are documented in `ts_notes.json` and their barriers quoted at xTB level. A
   supplementary frequency calculation on the non-converged PI2 γ-cyclization search geometry
   gave three small negative frequencies (−97.0, −37.7, −13.4 cm⁻¹), confirming it is not a
   proper saddle.
6. **Analysis** (`code/final_analysis.py`): log parsing, G(1 M) correction, balanced reaction
   energies, atom-mapped connectivity validation of every optimized geometry, barriers.

Electronic states: every input deck declares charge and multiplicity explicitly (anions
charge −1, multiplicity 1; neutral products charge 0, multiplicity 1); no open-shell species
were encountered.

Stoichiometric arithmetic (example, P1d):
ΔG° = G°(P1d) − G°(PI1) − G°(MeSH) = [−826 823.90] − [−21 761 543.2/…] — the per-species absolute
G values are in `thermo.json`/`summary.csv`; all quoted ΔG° values are simple differences of
those 1 M-corrected quantities, e.g. for the 2→1 reactions the 1 M value is 1.895 kcal/mol lower
than the 1 atm value.

---

## 3. Intermediate results and evidence paths

- Full free-energy table (51 species, both levels, imaginary-mode counts, connectivity checks):
  `outputs/execution_jobs/job_3bbd3855cdde468a811a27bb7c3ed832/outputs/final_analysis/summary.csv`
- Balanced reaction energies: `.../final_analysis/deltas.json`
- Barriers and TS-search notes: `.../final_analysis/barriers.json`, `.../final_analysis/ts_notes.json`
- All ORCA logs + extracted geometries: `outputs/execution_jobs/job_04272de3a9054769876d52b34a48fbec/outputs/final_archive/logs_all.tar.gz`
- xTB scan profiles: `outputs/execution_jobs/job_e09c64f71c154affa6e59c863ba0e7e7/outputs/scan_analysis2/profiles.json`
- Structure manifest: `outputs/execution_jobs/job_d6e9028b475a46f0817529eaebb8e44b/outputs/structures_v6/manifest.json`
- Raw job evidence retained under `outputs/execution_jobs/<job_id>/` (native logs at original paths).

## 4. Limitations

See `report/results.json` → `limitations`. Highlights: the 1 M state is a thermodynamic
normalization; SMD continuum without counterions; γ-cyclization and PI2-protonation TS searches
did not converge to saddles (xTB barriers quoted); the PI2 γ-anion is not bound at r2SCAN-3c
(method-dependent); one conformer per class at DFT; P1d/P1a ordering is within the method error
bar; wB97X-3c absolute energies are on a shifted scale (model core potentials) so only balanced
differences were used.
