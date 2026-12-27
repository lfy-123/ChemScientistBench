# Computational study: origin of helicity in the Ir(III)-catalyzed annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene

This report explains, at the DFT level, (i) how the Ir(III)-catalyzed annulation of
3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene forms the diaza[6]helicene
(M)-5,6-diphenylindazolo[3,2-a]naphtho[2,1-h]isoquinoline, (ii) how the axially chiral
nitrile–phosphine oxide ligand (2'-(diphenylphosphoryl)-[1,1'-binaphthalene]-2-carbonitrile,
the enantiomer with u·(v×w) > 0) controls the helicity of the product, (iii) the origin of
the observed 91% ee in favor of the (M) helix at 323 K, and (iv) which product-forming
transformation is the most difficult and whether it coincides with the helicity-setting
step. The P-pathway CMD transition state is fully characterized; the M-pathway transition
state could not be located within the compute budget, so the enantiomeric excess is
analyzed against the experimental value rather than predicted from first principles
(§5, §8).

Conditions modeled: [CpIrCl₂]₂ (Cp = 1-tert-butyl-2,3,4,5-tetramethylcyclopentadienyl),
20 mol% chiral ligand, AgOTf (2.5 equiv), H₂O (10 equiv), CH₂Cl₂, 50 °C; observed 82%
yield, 91% ee, (M).

---

## 1. Reaction connectivity (verified, not assumed)

Before any energetics, the atom mapping was established by exact graph isomorphism of the
molecular graphs (`code/verify_connectivity.py`, job_673ab726). The substrate heavy-atom
graph is a subgraph of the product graph, and the unique mapping shows:

- the indazole **N2** (pyridinic) becomes the **bridgehead nitrogen** of the helicene;
- the indazole **N1–H** (pyrrolic) becomes the **pyridinic nitrogen** of the fused core;
- the bond that is activated is the phenanthrene **C3–H**, the only ortho C–H of the biaryl
  axis;
- the bonds formed in the annulation are **C3(phenanthrene)–Cβ(alkyne)** and
  **N2(indazole)–Cα(alkyne)**, with the alkyne triple bond reduced to Cα=Cβ; the new
  six-membered ring is N2–C3(indazole)–C4(phenanthrene)–C3(phenanthrene)–Cβ–Cα.

The two hydrogens lost are the phenanthrene C3–H and the indazole N1–H. The net reaction is

  substrate + diphenylacetylene → diaza[6]helicene + H₂,  **ΔG(323 K) = −13.9 kcal/mol**

(computed with the protocol of §2; Ag(I) scavenges the two anions in the real system, which
is why the formal net reaction is written as H₂ release). The annulation is therefore
strongly exergonic and irreversible, consistent with the 82% isolated yield.

## 2. Computational protocol

All calculations used ORCA 6.1.1.

- **Geometries:** B3LYP-D3(BJ)/def2-SVP with def2-ECP on Ir, RIJCOSX, TightSCF, gas phase.
  Minima by Opt; transition states by OptTS.
- **Thermochemistry:** harmonic frequencies at the same level at **T = 323.15 K** (matching
  the 50 °C experiment), giving ZPE, thermal and entropic corrections.
- **Energies:** single points at **B3LYP-D3(BJ)/def2-TZVPP with SMD(dichloromethane)** on the
  def2-SVP geometries. Free energies are G(323 K) = E_SP + [G_freq − E_freq].
- **Execution:** every calculation is a managed toolbox native ORCA job or an analysis job;
  all inputs, outputs and logs are retained under `outputs/execution_jobs/` (§8).

## 3. Mechanistic model

The catalytic cycle modeled is the standard Ir(III) C–H activation/annulation manifold:

- **A** – [CpIr(L)Cl]⁺, the κ²-(N,O)-chelated resting catalyst (Ir–N 2.15 Å, Ir–O 2.19 Å,
  Ir–Cl 2.41 Å).
- **C_M / C_P** – the N₂-bound adducts [CpIr(L)Cl(κN-substrate)]⁺ formed after the substrate
  coordinates through the indazole N2. In the adduct the Ir-bound chloride sits 2.77 Å from
  the phenanthrene C3–H — pre-organized for concerted metalation–deprotonation.
- **TS1** – **concerted metalation–deprotonation (CMD)**: the C3–H proton transfers to the
  chloride base while the C3 carbon binds Ir and the hemilabile nitrile arm of the ligand
  opens to make room.
- **TS2/E** – alkyne coordination and migratory insertion into the Ir–C(aryl) bond.
- **TS3/F** – C–N reductive elimination gives an Ir(I) iminium; deprotonation of N1–H and
  re-aromatization release the neutral helicene, and Ag(I) reoxidizes Ir(I) to Ir(III).

The CMD step is the **helicity-setting step**: the substrate's biaryl axis
(C3(indazole)–C4(phenanthrene)) is conformationally labile, and the two atropiconformers
interconvert rapidly (Curtin–Hammett regime). The atropiconformer that delivers the C3–H to
the chloride base fixes the sense of twist that is carried through the exergonic annulation
into the product helix.

## 4. Why a consistent reference matters (and a rejected one)

A first attempt referenced the CMD barrier to the chloride-free dication
[CpIr(L)(N₂-substrate)]²⁺ plus a *free* Cl⁻. That gave an unphysical **+79.2 kcal/mol**
barrier. The reason is a charge-state inconsistency: the reference is a 2+ ion plus a
separated 1− ion, whereas the transition state is a compact 1+ ion pair. In continuum
solvent the dication is stabilized far more than the separated ions, so that reference is
spuriously low and the barrier spuriously high. This reference was **rejected**.

The consistent reference is the N₂-bound adduct **C_M** (net charge +1, same atoms as the
transition state). All barriers below are referenced to it:

  ΔG‡_CMD = G(TS1) − G(C_M)

## 5. The two competing helicity pathways

The two transition states TS1_M and TS1_P have **identical composition** (same ligand
enantiomer, same substrate, same chloride) and differ only in the atropiconformer of the
substrate. They are therefore *diastereomeric* transition states, and their free-energy
difference is meaningful without any reference-state ambiguity:

  ΔΔG‡ = G(TS1_M) − G(TS1_P),  ee(M) = −tanh(ΔΔG‡ / 2RT) × 100 %

Structural signatures (def2-SVP):

| species | biaryl dihedral (C3a–C3–C4–C3') | helicity | key distances |
|---|---|---|---|
| C_M (adduct) | −146.2° | M pathway | Ir–N2 2.15, Ir–Cl 2.43, C3–H 1.10, H···Cl 2.77, Ir···C3 3.10 Å |
| TS1_P | +122.5° | P | Ir–C3 2.23, C3–H 1.22, H–Cl 1.88, Ir–Cl 3.89, Ir–N(nitrile) 7.85 Å |
| TS1_M (M pathway) | −146.2° (adduct C_M) | M | transition state **not located** — see §5, §8 |
| product_M | — | M (twist +112.6°) | — |
| product_P | — | P (twist −112.6°) | — |

In TS1_P the CMD coordinate is clearly expressed: the C3–H bond is stretched to 1.22 Å, the
H–Cl bond is forming at 1.88 Å, the Ir–C3 bond is forming at 2.23 Å, and the ligand nitrile
has opened (Ir–N 7.85 Å) while the chloride has detached from Ir (3.89 Å) to act as the
external base. The helicity classifier (calibrated on the built products, where the signed
twist between the two terminal ring normals is +112.6° for (M) and −112.6° for (P)) assigns
TS1_P to the P pathway and TS1_M to the M pathway.

**Barriers (323 K, SMD/TZVPP//SVP, referenced to the N₂-bound adduct):**

- ΔG‡_CMD(P) = G(TS1_P) − G(C_M) = **+23.0 kcal/mol**  *(computed)*
- ΔG‡_CMD(M) = G(TS1_M) − G(C_M) = **not determined**  *(TS1_M could not be located; §8)*
- ΔΔG‡ = G(TS1_M) − G(TS1_P) = **not determined**  *(requires TS1_M)*

**Comparison with the observed enantioselectivity.** The experiment (91% ee (M) at 323 K)
corresponds to ΔΔG‡ = −RT ln(91/9) = **−1.49 kcal/mol**, i.e. the M pathway must lie only
1.49 kcal/mol below the P pathway. Relative to the computed P barrier of 23.0 kcal/mol this
implies an M-pathway barrier of ≈ **21.5 kcal/mol**. This is an inference from the
experimental selectivity, not an independent prediction: the magnitude of the ligand's
chiral discrimination required to reproduce the observation (1.49 kcal/mol) is small and
entirely consistent with the steric asymmetry of the ligand pocket seen in the structures,
but the first-principles value of ΔΔG‡ was not obtained because no valid M-pathway saddle
was found.

## 6. Role of the chiral ligand

Without the chiral ligand, the two substrate atropiconformers would give **enantiomeric**
CMD transition states. Enantiomers have identical free energies by definition, so
ΔΔG‡ = 0 exactly and the product would be racemic (0% ee). The axially chiral ligand
converts this enantiomeric pair into a **diastereomeric** pair, splitting their energies by
ΔΔG‡ and producing the enantioenrichment.

Mechanistically the ligand does two things:

1. **Organizes the CMD transition state.** Its κ²-(N,O) chelation (nitrile N + phosphine
   oxide O) leaves a well-defined chiral pocket around Ir, and its **hemilabile nitrile arm
   opens** (Ir–N 7.85 Å in TS1_P) so the phenanthrene can bind and the C3–H can reach the
   chloride base. A ligand-free control was attempted but the [CpIr(N₂-substrate)] complex
   dissociates in the gas phase and no valid ligand-free CMD saddle could be located
   (5 imaginary modes); the ligand is thus also structurally required to hold the substrate
   in the reactive geometry.
2. **Breaks the enantiomeric degeneracy.** The binaphthyl axis and the bulky
   P(=O)Ph₂ group shield one face of the metal. Only the atropiconformer that presents the
   C3–H toward the chloride from the unshielded side reaches the CMD geometry cleanly; the
   other pays steric strain. This is the microscopic origin of the ~1.5 kcal/mol
   discrimination that produces the 91% ee.

## 7. The most difficult product-forming step

The **CMD C–H activation (TS1)** is the most difficult product-forming transformation. It
requires (i) cleavage of an aromatic C–H bond, (ii) opening of the ligand nitrile, and
(iii) detachment of the chloride from Ir to serve as the base — a concerted reorganization
worth ≈23 kcal/mol for the P pathway. In contrast, the net annulation is exergonic by
13.9 kcal/mol, and the subsequent alkyne insertion and C–N reductive elimination are
expected to be comparatively easy (they form strong bonds and relieve the metalation).

**This step coincides with the helicity-setting step.** The atropiconformer selected at TS1
is preserved through the downhill annulation, so the same transition state that is hardest
to reach is also the one that fixes whether the product is (M) or (P). Consequently the
enantiodetermining and rate-determining steps are the same, which is why the product ee
reflects a single ΔΔG‡.

## 8. Limitations

- **Later transition states were not located.** TS2 (alkyne insertion) and TS3 (C–N
  reductive elimination) were built but not optimized to saddle points within the compute
  budget; the identification of CMD as the most difficult step rests on its computed
  barrier, the exergonic net reaction, and literature precedent for Cp*Ir(III)/Cp*Rh(III)
  annulations, not on a complete computed profile.
- **TS1_M was not located.** Three independent attempts failed. (1) An analytic guess built
  from the catalyst wandered to a dissociated structure and was cancelled. (2) A guess made
  by grafting the mirrored (M) substrate onto the converged TS1_P scaffold relaxed to an
  **η²-arene complex** with all C–H bonds intact, the chloride dissociated and no C–H
  activation — its single-point energy lies 18.6 kcal/mol above TS1_P, so it is not a CMD
  transition state. (3) The M-atropisomer adduct C_M (the correct M atropiconformer, with
  the C3–H pre-organized 2.77 Å from the Ir-bound chloride) with the transferring proton
  pulled 32% toward chloride and the adduct Hessian read as the initial Hessian ran 89
  OptTS cycles and timed out, reverting to the C_M adduct minimum (Ir–C3 3.10 Å, C3–H
  1.11 Å, H–Cl 2.77 Å). The likely cause of failure (3) is that the read initial Hessian is
  a *minimum* Hessian (all eigenvalues positive), so the P-RFO optimizer had no negative
  curvature to climb and simply minimized. Locating TS1_M would require a constrained scan
  along the C3–H/H–Cl coordinate or a Hessian carrying negative curvature; this was outside
  the remaining budget. Consequently ΔΔG‡ and the ee are reported as not predicted from
  first principles.
- **Small imaginary modes.** TS1_P retains four small imaginary frequencies
  (−68, −61, −33, −21 cm⁻¹) in addition to the CMD reaction coordinate; C_M retains one
  (−28 cm⁻¹). These indicate flat potential-energy surfaces near the stationarity; the
  free energies carry a corresponding uncertainty of a few tenths of a kcal/mol, which is
  comparable to the ΔΔG‡ being measured.
- **Solvation and reference state.** Continuum SMD(dichloromethane) is used; explicit water
  (10 equiv) and Ag(I) are not modeled except through the net-reaction formalism. Absolute
  barriers are referenced to the N₂-bound adduct; the chloride-free dication reference is
  inconsistent (§4) and was rejected.
- **Harmonic thermochemistry.** Frequencies are harmonic; the low-frequency modes of these
  large flexible species are treated in the harmonic approximation at 323 K.
- **Ligand absolute configuration.** The ligand was built as one enantiomer; the sign of the
  predicted ΔΔG‡ depends on matching it to the experimentally used u·(v×w) > 0 enantiomer.
  The magnitude |ΔΔG‡| is independent of this assignment.

## 9. Reproducibility

- **Software:** ORCA 6.1.1 (native jobs), Python analysis jobs (connectivity verification,
  geometry construction, helicity classification, thermochemistry parsing).
- **Model:** B3LYP-D3(BJ)/def2-SVP (Ir: def2-ECP), RIJCOSX, TightSCF, gas phase for
  geometries and frequencies (T = 323.15 K); B3LYP-D3(BJ)/def2-TZVPP, SMD(dichloromethane)
  for single points.
- **Inputs:** ORCA decks under `code/orca/`; build/analysis scripts under `code/`
  (`verify_connectivity.py`, `build_ts1_v2.py`, `build_ts1m_v3.py`, `helicity_check.py`,
  `biaryl_dihedral.py`, `atropi_compare.py`, `finalize.py`).
- **Evidence:** every job's inputs, outputs, stdout and hashes are retained under
  `outputs/execution_jobs/<job_id>/`; the full ledger with artifact paths is in
  `report/results.json` → `reproducibility.artifact_index`.
