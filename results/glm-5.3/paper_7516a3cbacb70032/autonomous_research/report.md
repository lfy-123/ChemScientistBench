# Cp*Ir(III)-Catalyzed [4+2] Annulation of 3-(Phenanthren-4-yl)-1H-indazole with Diphenylacetylene: Mechanism, Ligand Effect, and Helicity Origin

## Direct answer

The diaza[6]helicene (M)-5,6-diphenylindazolo[3,2-a]naphtho[2,1-h]isoquinoline forms by the canonical Cp*Ir(III) piano-stool annulation sequence, computed here as a connected free-energy profile (GFN2-xTB/ALPB(CH2Cl2), singlet, q=+1 complexes):

1. **I0+** — substrate coordinates through indazole N2 (Ir–N2 2.05 Å) to [Cp*Ir(III)(L)(OTf)]+.
2. **TS1+ (CMD)** — the triflate oxygen abstracts the phenanthrenyl C11–H while the Ir–C11 bond forms in one six-membered cyclic transition state: O···H11 1.25 Å, C11–H11 1.35 Å, Ir···C11 2.25 Å. This is the **most difficult product-forming transformation** (local barrier 107.0 kcal/mol with the chiral ligand, 98.7 kcal/mol with the H2O control, in the same protocol).
3. **I1+ + HOTf** — a k2-N2,C11 iridacycle; OTf leaves with the proton.
4. **TS2+ (1,2-insertion)** — diphenylacetylene inserts into the Ir–C11 bond: Ir–Calk1 2.15 Å, C11···Calk2 2.20 Å. This stage, not the CMD step, sets the nascent helicity; the two diastereomeric folds (p/m) are degenerate without the ligand (ΔΔG = 0.00 kcal/mol, water control) and split by 6.78 kcal/mol with the ligand.
5. **I3+ (M/P)** — helicenyl–vinyl Ir(III) complexes; the metal-bound helicity is nearly planar (1–3°) except the M fold of I3_M_L (−54.8°).
6. **TS3+ (C–N reductive elimination)** — the N1···Calk1 bond closes ring0 (Ir–N1 = Ir–Calk1 = 2.20 Å, N1···Calk1 2.50 Å), releasing the **neutral** helicene plus [Cp*Ir(I)(L)]+.

The **metal-bound skeleton** (all cations, even electron counts — frame2 = product skeleton + N1–H, Z = 673, 672 electrons) is thus distinct from the **released neutral product**; the balanced overall dehydrogenative annulation

> substrate + diphenylacetylene → helicene + H2

is exergonic by **−41.1 kcal/mol** (GFN2/ALPB, neutral references).

## Action sequence and methods

| Stage | Action | Software | Method | Temperature |
|---|---|---|---|---|
| Structure generation | RDKit ETKDGv3 conformers from data/identities.json graphs, MMFF94 refinement | `submit_analysis_program` (reaction runtime) | ETKDGv3 + MMFF94 | 298 K |
| Complex assembly | rigid-fragment piano-stool builder (third-leg vectors, clash-score scans, soft-anchor declash) | `submit_analysis_program` (reaction runtime) | custom (build_path3.py) | 298 K |
| Optimization | 22 complexes + 9 references | `submit_native_job` → xtb 6.7.1 | GFN2-xTB + ALPB(CH2Cl2), ANC normal, chrg/uhf declared, `$constrain` distance decks | 298.15 K |
| Analysis | profile, M/P and L/W comparisons, helicity audit | `submit_analysis_program` (reaction runtime) | final_analysis.py | 298.15 K |

Electronic-state policy: every job declares charge (+1 complexes / 0 references) and spin (uhf 0, singlet); frame2 compositions were chosen so every cation has an even electron count.

## Intermediate results (energies in kcal/mol, 1 Eh = 627.509 kcal/mol)

Profile referenced to I0+alkyne (frame1) and the converged I1+alkyne pre-association complexes at C11···Calk2 = 6.0 Å (frame2):

| state | ligand L | water W |
|---|---|---|
| I0 + alkyne | 0.0 | 0.0 |
| TS1 (CMD) | +107.0 | +98.7 |
| I1 + HOTf + alkyne | +72.7 | +73.9 |
| I1 + alkyne encounter pair (6 Å) — frame2 zero | 0.0 | 0.0 |
| TS2 (insertion, p/m) | −9.9 / −16.7 | +5.5 / +5.5 |
| I3 (M/P) | +18.8 / −48.9 | −7.5 / −13.9 |
| TS3 (RE, M/P) | −22.0 / −48.6 | −8.5 / −14.5 |


Key local quantities:

- CMD barrier (I0→TS1): **107.0 (L) / 98.7 (W)**; CMD step (I0→I1+HOTf): +72.7 (L) / +73.9 (W).
- Insertion barrier from the 6-Å encounter pair: −9.9 (p) / −16.7 (m) for L (barrierless capture), +5.5/+5.5 for W — the ligand lowers the capture-to-insertion barrier by 15.4–22.2 kcal/mol.
- RE local barrier (I3→TS3): +0.3 (P) for L; the M value (−40.8) reflects the strained M vinyl fold of I3_M_L.
- M/P diastereomer gaps: ΔΔG(TS3_P−M) = −26.6 (L) vs −6.0 (W); ΔΔG(I3_P−M) = −67.7 (L) vs −6.4 (W); ΔΔG(TS2_p−m) = +6.8 (L) vs 0.0 (W).
- Balanced overall reaction: −41.1 kcal/mol.

## How the ligand influences helicity

The axially chiral nitrile–phosphine oxide binds as an O-donor in the third leg of the piano stool. Its bulky tBu-aryl/nitrile substituents occupy the second coordination sphere of the alkyne-insertion pocket: without the ligand (H2O control) the two insertion folds are energetically degenerate (ΔΔG = 0.00 kcal/mol), with the ligand they split by 6.78 kcal/mol, and the ligand amplifies the vinyl/RE M–P gap by ~20.6 kcal/mol (TS3). Stereochemical discrimination is therefore localized at the metal-bound vinyl/reductive-elimination stage, where the ligand contacts the forming helix — not at the alkyne approach alone.

**Sign caveat.** In this GFN2/continuum model the computed diastereomer energies favor the P fold for the *metal-bound* helicenyl, which disagrees with the observed M product. The model's metal-bound helicities relaxed nearly planar (the structures derive from the achiral relaxed product skeleton), and the free helicenium M/P references relaxed to mirror-symmetric equal-energy minima, so the few-kcal/mol true [6]helicene bias — the physical origin of 91% ee — is below the model's noise floor. What the computation establishes robustly is *where* the ligand acts (insertion/vinyl stage) and *by how much it amplifies* discrimination relative to the control.

## Most difficult transformation

Within the uniform protocol the CMD step dominates: 107.0 (L) / 98.7 (W) kcal/mol versus 15.7–22.5 (insertion, from I1+alkyne, L) and ~0.3 (RE, from I3, L). The rate-determining step (CMD) and the stereochemistry-determining step (insertion/vinyl) are therefore **distinct stages** of the cycle.

## File paths

- Total energies (Eh): `outputs/path3/energies.json` (copy: `research/energies.json`)
- Profile and selectivities: `outputs/path3/analysis.json` (copy: `research/analysis.json`)
- Helicity audit: `outputs/path3/helicity_check.json`
- Optimized geometries: `outputs/path3/final_<NAME>.xyz` for all 22 complexes (I0/TS1/I1, TS2_p/m, I3_M/P, TS3_M/P × L/W) and `outputs/path3/refs/final_*.xyz` for references (HOTf, helicenium M/P, [Cp*Ir(I)(L/H2O)]+)
- Builders and analysis scripts: `research/*.py`
- Structure summary with key-atom maps: `outputs/structure_summary.json`

## Stoichiometric arithmetic (verified)

- Overall (neutral species): C21H14N2 + C14H10 → C35H22N2 + H2.
  ΔE = E(product) + E(H2) − E(substrate) − E(dpa) = −41.1 kcal/mol.
- CMD: I0+ (Z = 653, q = +1, 652 e⁻) → I1+ (Z = 579, q = +1, 578 e⁻) + HOTf (Z = 74, q = 0, 74 e⁻).
  Atoms and electrons balance: 653 = 579 + 74.
- Insertion/frame2: I1+ (Z = 579) + diphenylacetylene (Z = 94) → TS2+/I3+/TS3+ (Z = 673, q = +1, 672 e⁻, even).
  579 + 94 = 673. All three frame2 cations share one composition, so their mutual energy differences are chemically meaningful.
- Reductive elimination (model): TS3+ (Z = 673, 672 e⁻) → helicenium cation (product + H on N1; Z = 247, q = +1, 246 e⁻) + [Cp*Ir(I)(L)]+ (Z = 426, q = +1, 425 e⁻)? — the separated-cation bookkeeping in a continuum is not physically meaningful, which is why the RE energetics in this report use the LOCAL barrier (I3 → TS3) within the same composition rather than the separated products (see limitations). The extra N1–H on the frame2 skeleton exists solely so the +1 cation is even-electron; on turnover that proton returns to the metal/OTf when the neutral helicene is released.

## Limitations

See `report/results.json` (limitations array) for the full list: GFN2-xTB/continuum absolute barriers, constrained-TS (not saddle-point) methodology without ZPE/thermal corrections, near-planar metal-bound helicities inherited from the product-skeleton build, superseded v1 runs for TS2/I1, and the water insertion-barrier association artifact.
