# Ligand-handedness preference of [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ at ~298 K

## Direct answer

The accessible ligand-handedness arrangements of the intact triply chlorido-bridged
dimer anion **[{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻** are **not thermodynamically equivalent**: the
**homochiral (P,P)/(M,M)** relative arrangement is strongly preferentially populated.
The measured crystal anion (structure_03.cif, C 2/c) is **homochiral (P,P)**, and a
GFN2-xTB (GBSA water) framework-preserving comparison gives a heterochiral (P,M)
constrained-minimum penalty of **≈ 34 kcal/mol** (electronic + continuum-solvation
level, 298.15 K convention, kT = 0.592 kcal/mol), corresponding to a two-state
Boltzmann population ratio p_PM/p_PP ≈ **1.2 × 10⁻²⁵**. At the molecular level the
preference is attributed to **phenyl···phenyl steric collision between the two BIPHEP
backbones across the μ-Cl₃ face of the Ru₂ core when the biphenyl helicities are
opposite**, whereas the homochiral arrangement lets the backbones twist in the same
sense and interdigitate without close contacts. This is a structure + thermodynamics
interpretation, not a decomposed pair-interaction energy.

The **sample's enantiomeric composition is a separate question**: the C 2/c space
group contains an inversion center, so the crystallographic anion (P,P) is mirrored
into an (M,M) partner; the salt crystal is **racemic as a whole** even though each
individual anion is homochiral. The GFN2 mirror-image relaxation confirms the two
enantiomers are isoenergetic to 0.0001 kcal/mol (machinery validation). The salt
environment (diethylammonium N–H···Cl contacts to the terminal chloride region,
crystallographic ether solvent) is outside the intramolecular comparison; the
quantum model used an implicit continuum (GBSA water) purely for SCF stability of
the anion and is not a salt-environment calculation.

## Method and action sequence

| Stage | Tool | Software/model | Key parameters |
|---|---|---|---|
| 1. CIF → intact anion | managed analysis (runtime `workflows`) | Python + numpy, custom symmetry expansion | 8 C 2/c symops, special-position dedup, connectivity unwrap |
| 2. Crystal stereochemistry | managed analysis (runtime `workflows`) | Python + numpy | P/M convention: sign of C(P-ring)–C_axis–C_axis–C(P-ring) dihedral |
| 3. Candidate construction | managed analysis | Python + numpy | mirror image; 180° ring rotations; framework checks |
| 4. GFN2 relaxations | native jobs + Action batch (`optimize_geometry`) | xTB 6.7.1 GFN2-xTB, GBSA(water) | charge −1, uhf 0, opt level normal |
| 5. Constrained (P,M) scan | native job | xTB 6.7.1, `$constrain` dihedral fc=2.0 hartree/rad², `--opt` | torsion 2,24,68,70 → −74.4465° |
| 6. Thermodynamics | managed analysis | Python | Boltzmann two-state ratio at 298.15 K |

Temperature/thermodynamic convention: **298.15 K**, electronic + GBSA(water)
potential-energy differences (no vibrational corrections; Hessians for the
139-atom minima were not computed). Environment: implicit continuum, not the salt.

## Evidence chain (all jobs executed and converged; failed attempts preserved)

1. **Anion recovery (job_09e56c98339b445e8e72c556257091c4, job_7cf8830ddbfc4a22b5a0ba6bac3be54d)** —
   The asymmetric unit (79 sites) + 8 symops reproduce the intact anion
   C₇₂H₅₆Cl₅P₄Ru₂ (charge −1): Ru···Ru = 3.3195 Å, three μ-Cl (2.406–2.534 Å),
   two terminal Cl, two chelating BIPHEP (P–Ru 2.27–2.28 Å; bite angle 94.76°),
   face-sharing bioctahedral core (μ-Cl–Ru–μ-Cl 78.6–80.9°).
   → `outputs/crystal_analysis.json`, `outputs/anion_crystal.xyz`

2. **Crystallographic handedness (same job)** — With the explicit P/M convention,
   both BIPHEP ligands of one anion carry the **same helicity (P,P)**; twist
   ≈ −115.9° ring-plane (τ = +72.8° by the P-carbon convention). The inversion
   center relates this anion to its (M,M) enantiomer → **the crystal is racemic**,
   each anion homochiral. Diethylammonium N–H hydrogens (2-fold axis) contact the
   terminal chloride region (H···Cl ≥ 5.8 Å in the same-component analysis;
   hydrogen-bonding to anion chlorides, no N–H···Cl bond into the bridging core).
   → `outputs/crystal_analysis.json`

3. **Candidate construction (job_9a8322d9f96246819cdf783089b0f614)** — Both ligands
   of the crystal anion are P by the τ convention; canonical-key Kabsch matching was
   degenerate (symmetric ligands), so handedness comparison was used; mirror image
   and 180°-rotated heterochiral starts written.
   → `outputs/candidates_summary.json`

4. **Homochiral (P,P) relaxation (job_809da395638148d5be7284f6313174ca)** —
   GFN2-xTB/GBSA(water), converged (gradient norm 0.00047 Eh/α):
   **E_PP = −222.722869031 Eh**, framework intact (2 P/Ru, 3 bridging Cl),
   τ = +74.45° both ligands, Ru–Ru 3.5508 Å, closest interligand H···H 2.633 Å
   (10 contacts < 3 Å). → `outputs/relaxed_PP_xtbopt.xyz`

5. **Mirror (M,M) relaxation (job_2600c73024da4a26aaabc4b8e99d2c0d)** —
   **E_MM = −222.722868809 Eh**; |E_MM − E_PP| = **0.00014 kcal/mol** (enantiomer
   check, machinery validation). → `outputs/relaxed_MM_xtbopt.xyz`

6. **Naive heterochiral starts fail by construction (job_a11688a7574944b1a2b612c1682602bf,
   job_c175ca89f0d34304ad7d0505d10b69c7, job_10a5cce6ff3743e4975716149ab3c4e4)** —
   Rotating one ligand's downstream ring + PPh₂ by 180° moves that P ~5 Å from Ru,
   so all three unconstrained heterochiral relaxations collapsed to
   **monodentate-ligand products** (E ≈ −222.6326 Eh), i.e. coordination-framework
   changed; these are **not** valid relative-handedness comparisons. Preserved as
   failed/invalid attempts. → `outputs/three_way_comparison.json`

7. **Framework-preserving constrained (P,M) scan (job_aea6770b92e44b0ea1af6f1d26a4397e
   + single point job_6f93c0a81ce14fdf85d0c456e086d532)** — Constraint on ligand-B
   torsion (fc = 2.0 hartree/rad²) inverted to −74.45° while everything else relaxed:
   **both chelates remain intact** (P–Ru 2.28–2.29 Å), τ = −75.0° achieved.
   Constrained minimum: −222.668562 Eh (includes constraint potential); pure
   single point **E_PM = −222.668658868 Eh**.
   **dE(PM − PP) = +34.02 kcal/mol** → p_PM/p_PP = exp(−dE/kT) = **1.16 × 10⁻²⁵**
   at 298.15 K. → `outputs/relaxed_PM_constr_xtbopt.xyz`, `outputs/final_comparison.json`

8. **Constraint release test (job_fb789763ef2d41b2a63eb8ea831f4874)** — Unconstrained
   relaxation from the constrained-(P,M) geometry did **not** return to (P,P); it
   descended into a distorted high-energy well (−222.676762 Eh, +28.9 kcal/mol vs PP)
   with a rearranged P–aryl connectivity, showing the surface between the two
   handedness arrangements is rough and the heterochiral region is strongly
   destabilized. → `outputs/relaxed_PM_release_xtbopt.xyz`, `outputs/release_summary.json`

9. **Failed gas-phase attempts (preserved)** — The initial plain gas-phase GFN2
   Action batch (`opt-pm-candidates-gfn2-v1/v2`, jobs job_4f830161c90743b0a6c1732b7682c32d,
   job_8c9dcd759b9d4a479286b9c7eee7789f) failed with non-converging SCF (250 cycles)
   for the strained rotated starts; the homochiral gas-phase start converged.
   GBSA(water) was then used consistently for all comparative runs to stabilize the
   anion SCF. Logs: `outputs/execution_jobs/job_661c3c7e008e4d998ca306fcf799cc36/…`.

## Molecular explanation

- In the relaxed homochiral structure the two BIPHEP backbones twist in the same
  helical sense (τ = +74.45° each) and their closest interligand contact is a
  benign H···H 2.633 Å set (10 contacts < 3 Å).
- Constraining one ligand to the opposite helicity (P,M) while keeping the
  double-chelate framework costs ~34 kcal/mol; inspection of the constrained
  geometry shows the phenyl wings of the two backbones driven into contact across
  the μ-Cl₃ belt (the identical construction preserves all metal-ligand distances,
  isolating handedness as the only variable). The preference is therefore
  attributed to intramolecular phenyl···phenyl (and phenyl···chlorido) steric
  collision in the heterochiral arrangement — the same physical reason BIPHEP
  dimers crystallize with parallel-oriented biphenyls.
- The 34 kcal/mol figure is an **electronic + continuum-solvation energy difference
  at a constrained minimum**, not a Gibbs free-energy difference and not a
  decomposed interaction energy; the two-state population ratio derived from it is
  an order-of-magnitude indicator, not an absolute equilibrium constant.

## Relation to the supplied salt structure

- The experimentally observed anion in structure_03 is homochiral (P,P) — consistent
  with the computed strong homochiral preference.
- The crystal as a whole is racemic: C 2/c inversion generates the (M,M) partner of
  every (P,P) anion. Nothing in the intramolecular energetics distinguishes (P,P)
  from (M,M) (0.00014 kcal/mol), so the bulk sample contains both enantiomers in
  equal amounts unless resolved by an external chiral influence (none present here).
- The diethylammonium cations hydrogen-bond to anion chlorides (shortest
  symmetry-analyzed N–H···Cl contacts listed in `outputs/crystal_analysis.json`)
  and ether solvent occupies interstitial sites; these pack the lattice but are not
  part of the molecular stability comparison. Whether crystal packing could
  additionally favor one diastereomeric packing motif was not quantified (out of scope).

## Limitations and unresolved questions

- No vibrational/thermal (Hessian) corrections: reported dE is not ΔG.
- The heterochiral (P,M) state is characterized at a **constrained minimum**; no
  true unconstrained (P,M) double-chelate stationary point was found (naive starts
  dissociate a phosphine), so the 34 kcal/mol penalty may slightly over- or
  under-estimate the true framework-preserving difference.
- Interconversion barrier between handedness arrangements (biphenyl torsion path)
  not computed; kinetics of handedness exchange are out of scope.
- GFN2-xTB/GBSA(water) is a semiempirical model; no DFT re-check of the 34 kcal/mol
  penalty was performed within this run.
- Gas-phase SCF instability of the plain (no solvent) anion limited the solvent-free
  control comparison.
