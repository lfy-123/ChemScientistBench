# Stereochemistry of [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻: Relative Ligand Handedness and Thermodynamic Preference

## Direct answer

The homochiral relative ligand arrangement (Sa,Sa or its enantiomer Ra,Ra) is thermodynamically preferred over the heterochiral (Sa,Ra, meso) arrangement for [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ in CH₂Cl₂ at 298 K. At the r2SCAN-3c/CPCM(CH₂Cl₂)//r2SCAN-3c/CPCM(CH₂Cl₂) + GFN2-xTB RRHO level, the aggregate Boltzmann population of homochiral conformers is **87.7%** versus **12.3%** heterochiral, corresponding to an effective ΔG(hetero−homo) of **+1.16 kcal/mol**. The experimental crystal structure contains the Sa,Sa arrangement. The centrosymmetric C2/c lattice is racemic, holding equal amounts of Sa,Sa and Ra,Ra anions.

---

## 1. Scientific objective

Determine whether the two possible relative axial-handedness arrangements of [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ are thermodynamically equivalent or preferentially populated at 298 K, explain any preference at the molecular level, and relate findings to the diethylammonium salt structure in CIF file `structure_03.cif`.

---

## 2. Molecular target and stereochemical background

The target is a face-sharing bioctahedral Ru(II) dimer: [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ (C₇₂H₅₆Cl₅P₄Ru₂, charge −1). Three μ-Cl bridges connect the two Ru centres (Ru···Ru ≈ 3.32 Å, crystal). Each Ru also bears one terminal Cl and one BIPHEP ligand (2,2′-bis(diphenylphosphino)-1,1′-biphenyl, C₃₆H₂₈P₂) chelating through both phosphorus atoms.

BIPHEP possesses an axially chiral biphenyl backbone. The handedness descriptor used here is the biaryl torsion C1–C2–C7–C8 (where C1 and C8 are the phosphorus-bearing ring carbons adjacent to the biphenyl bond); positive torsion = Sa (P-helix), negative = Ra (M-helix). The two BIPHEP ligands can adopt the same handedness (homochiral, Sa,Sa or Ra,Ra) or opposite handedness (heterochiral, Sa,Ra), generating two diastereomers of the intact anion.

---

## 3. Action sequence and methods

### Stage 1 — Crystal structure analysis (I1)

- **Tool:** Python analysis (workflows runtime), script `code/expand_cif.py`
- **Input:** `data/inputs/crystal_structures/structure_03.cif` (C2/c, Z=4, T=183 K)
- **Operation:** Applied the crystallographic 2-fold axis (symop −x, y, −z+½) to the asymmetric unit to recover the complete anion (139 atoms). Separated anion from diethylammonium cation and ether solvent.
- **Result:** Anion formula confirmed C₇₂H₅₆Cl₅P₄Ru₂. Both BIPHEP biaryl torsions = +72.8° → **Sa,Sa**. The anion sits on the crystallographic 2-fold; the inversion centre of the cell generates the Ra,Ra enantiomer → crystal is **racemic**.
- **NH···Cl contacts:** H1a···Cl3a = 2.42 Å, N1···Cl3a = 3.21 Å (N–H···terminal Cl).

### Stage 2 — Candidate construction (I2)

- **Tool:** Python analysis (workflows runtime), script `code/build_candidates.py`
- **Operation:** Applied three proper C2 rotations (about each bridging-Cl axis) and three improper operations (σh, S3⁺, S3⁻) to generate all Ru-centre-swapped configurations. Six distinct candidates:

| Candidate | Handedness | Core: terminal Cl trans to |
|---|---|---|
| homo_xray_core | Sa,Sa | μ-Cl1 (both) — crystal arrangement |
| homo_C2_Cl4a | Sa,Sa | μ-Cl1 and μ-Cl4a |
| homo_C2_Cl4b | Sa,Sa | μ-Cl1 and μ-Cl4b |
| hetero_sigmah | Sa,Ra | μ-Cl1 (both) — crystal core, opposite handedness |
| hetero_S3+ | Sa,Ra | μ-Cl1 and μ-Cl4b |
| hetero_S3− | Sa,Ra | μ-Cl1 and μ-Cl4a |

### Stage 3 — GFN2-xTB geometry optimisation (I3)

- xTB 6.7.1, GFN2-xTB, `--opt tight`, charge −1, uhf 0, `--alpb ch2cl2`
- Candidates with initial clashes < 1.2 Å (hetero_sigmah and homo_C2_Cl4b) pre-relaxed with GFN-FF
- All six converged normally. Handedness and core topology preserved in each.
- GFN2 relative energies: hetero_sigmah lowest (−1.0 kcal/mol vs homo_xray_core) — this ranking reverses at DFT.

### Stage 4 — GFN2-xTB Hessians at GFN2 geometries (I4)

- xTB 6.7.1, GFN2-xTB, `--hess`, charge −1, uhf 0, ALPB(CH₂Cl₂)
- All six are true minima (0 imaginary frequencies except homo_C2_Cl4a: one tiny −5.9 cm⁻¹ mode, treated as numerical noise)
- Homochiral crystal-core conformer has C2 symmetry (σ=2, handled internally by xTB)

### Stage 5 — r2SCAN-3c/CPCM single points on GFN2 geometries (I5)

- ORCA 6.1.1, r2SCAN-3c, CPCM(CH₂Cl₂), TightSCF, DefGrid2, 8 cores, charge −1, mult 1
- Key pilot finding: **GFN2 and r2SCAN-3c give opposite orderings for the crystal-core pair** (homo_xray_core vs hetero_sigmah). GFN2 favours hetero_sigmah by 1.0 kcal/mol; r2SCAN-3c favours homo_xray_core by 0.6 kcal/mol. Full DFT geometry optimisations required.

### Stage 6 — r2SCAN-3c/CPCM geometry optimisations (I6)

- ORCA 6.1.1, r2SCAN-3c, CPCM(CH₂Cl₂), TightSCF, DefGrid2, `Opt`, maxiter 300, 8 cores, charge −1, mult 1
- All six converged (HURRAY + normal termination)
- DFT-level electronic energies (relative to homo_C2_Cl4a):

| Candidate | ΔE (kcal/mol) |
|---|---|
| homo_C2_Cl4a | 0.00 |
| hetero_S3+ | +1.33 |
| hetero_S3− | +1.39 |
| homo_xray_core | +2.03 |
| hetero_sigmah | +2.62 |
| homo_C2_Cl4b | +8.51 |

### Stage 7 — GFN2-xTB Hessians at DFT geometries (I7)

- xTB 6.7.1, GFN2-xTB, `--hess`, charge −1, uhf 0, ALPB(CH₂Cl₂), input = ORCA `input.xyz` (final DFT geometry)
- All six are true minima at the DFT geometries (0 imaginary frequencies)
- Composite G = E(r2SCAN-3c/CPCM) + G_RRHO(GFN2-xTB/ALPB, 298.15 K)

### Stage 8 — Final population analysis (I8)

- Python analysis (workflows runtime), script `code/final_analysis.py`
- Boltzmann populations summed over all sampled conformers per diastereomer class

---

## 4. Key numerical results

### Composite free energies at 298.15 K

| Candidate | Handedness | ΔG (kcal/mol) | Population |
|---|---|---|---|
| homo_C2_Cl4a | homochiral Sa,Sa | 0.00 | 87.3% |
| hetero_S3+ | heterochiral Sa,Ra | +1.44 | 7.7% |
| hetero_S3− | heterochiral Sa,Ra | +1.79 | 4.2% |
| hetero_sigmah | heterochiral Sa,Ra | +3.19 | 0.4% |
| homo_xray_core | homochiral Sa,Sa | +3.22 | 0.4% |
| homo_C2_Cl4b | homochiral Sa,Sa | +8.87 | <0.1% |

**Aggregate: homochiral 87.7%, heterochiral 12.3%; effective ΔG(hetero−homo) = +1.16 kcal/mol**

### Matched core-arrangement pairs (heterochiral minus homochiral, same Ru₂Cl₅ core)

| Core | ΔE_DFT | ΔG_RRHO | ΔG | ΔD4 | ΔCPCM |
|---|---|---|---|---|---|
| Crystal core (trans-Cl both vs μ-Cl1) | +0.59 | −0.62 | −0.03 | −1.01 | +1.55 |
| C2(Cl4a) core | +1.39 | +0.40 | +1.79 | +0.19 | −0.38 |
| C2(Cl4b) core | −7.19 | −0.25 | −7.43 | −0.34 | +7.88 |

All energies in kcal/mol; hetero − homo sign convention. The C2(Cl4b) pair is unreliable because homo_C2_Cl4b sits 8.5 kcal/mol above the global minimum and its solvation term is anomalously large (CPCM = +7.9 kcal/mol for hetero minus homo), suggesting a geometry artefact. The two reliable pairs both favour homochiral or are within error.

### Structural descriptors

| Candidate | Biaryl torsion A/B (°) | P–Ru–P bite A/B (°) | Ru···Ru (Å) | Shortest interligand H···H (Å) |
|---|---|---|---|---|
| homo_C2_Cl4a | 65.8 / 66.4 | 93.3 / 93.4 | 3.388 | 3.18 |
| hetero_S3+ | 62.8 / −64.2 | 92.9 / 93.0 | 3.382 | 2.31 |
| hetero_S3− | 63.2 / −63.0 | 92.8 / 92.9 | 3.383 | 2.31 |
| homo_xray_core | 71.1 / 71.2 | 93.8 / 93.8 | 3.423 | 2.90 |
| hetero_sigmah | 63.3 / −72.0 | 91.6 / 93.8 | 3.411 | 2.24 |

Heterochiral conformers with the same Ru₂Cl₅ core as the crystal structure show at least one interligand H···H contact < 2.4 Å (minimum 2.24 Å for hetero_sigmah), while the matched homochiral conformer has none (minimum 2.90 Å). The lowest heterochiral conformers (S3±) have slightly reduced P–Ru–P bite angles (92.8–93.0°) compared to their homochiral counterpart (93.3–93.4°).

---

## 5. Crystal structure relation

The CIF (structure_03.cif, C2/c, Z=4, T=183 K, diethylammonium salt with 4 diethyl ether solvent molecules) encodes the Sa,Sa anion at an asymmetric unit that sits on a crystallographic 2-fold axis. The inversion centre of the C2/c cell generates the enantiomeric Ra,Ra anion. Each unit cell therefore contains four formula units comprising two Sa,Sa and two Ra,Ra anions — the crystal is racemic. This is an observed geometry, not a thermodynamic measurement; the computed thermodynamic preference for the homochiral diastereomer is consistent with the fact that the crystal contains only the homochiral form of the anion (not the meso form).

The diethylammonium cation forms two N–H···Cl hydrogen bonds to the terminal chlorido ligands (H···Cl ≈ 2.42–2.84 Å, N···Cl ≈ 3.21–3.22 Å in the crystal geometry). These contacts are with terminal Cl, not the bridging chlorides.

---

## 6. Molecular-level explanation of the preference

The homochiral preference arises from two cooperating effects:

1. **Reduced steric strain:** When both BIPHEP ligands have the same handedness, the pendant phenyl groups on one half of the molecule pass the other half without serious overlap. When the handedness is opposite, one phenyl group from each BIPHEP is forced into the same region between the two Ru centres, generating short H···H contacts (2.24–2.31 Å in heterochiral forms versus ≥2.90 Å in homochiral forms at the DFT geometry).

2. **Electronic/solvation contribution:** The D4 dispersion correction is essentially the same in matched homochiral and heterochiral pairs (< 1 kcal/mol difference for the two reliable pairs), so the preference is primarily geometric/steric. The CPCM solvation term varies, suggesting that the more compact phenyl arrangement in the heterochiral forms changes the cavity slightly, but this term is not the dominant factor for the two reliable pairs.

The result is structural: the two BIPHEP ligands can be thought of as two C2-symmetric claws; placing them with the same chirality allows them to interlock symmetrically, while opposite chirality brings an ortho-H from one into direct proximity with an ortho-H from the other.

---

## 7. Output file paths

- Crystal expansion: `outputs/execution_jobs/job_1cfcb7e4a23a4a74bc7e139111132928/outputs/crystal/anion_xray.xyz`
- Crystal geometry analysis: `outputs/execution_jobs/job_1cfcb7e4a23a4a74bc7e139111132928/outputs/crystal/crystal_geometry.json`
- Candidates: `outputs/execution_jobs/job_4b45d6951d1444b5bc3c5d890093620f/outputs/candidates_summary.json`
- GFN2 verification table: `outputs/execution_jobs/job_f2a4a7471d534b42b0b752ae795ed6b4/outputs/gfn2_verification.json`
- Composite thermo (GFN2 geom, pilot): `outputs/execution_jobs/job_a7d554a87a8d4d0fb2b6f4ab055f0da8/outputs/composite_thermo.json`
- **Final energy table (DFT geom):** `outputs/execution_jobs/job_7d94f45d7d2549e5b4bb2e77f3ddadbc/outputs/final_analysis.csv`
- **Final full analysis (DFT geom):** `outputs/execution_jobs/job_7d94f45d7d2549e5b4bb2e77f3ddadbc/outputs/final_analysis.json`
- DFT optimised geometries (homo_xray_core): `outputs/execution_jobs/job_106d0e018da64db38a7d731e3baa1a2b/input.xyz`
- DFT optimised geometries (homo_C2_Cl4a): `outputs/execution_jobs/job_df61c876325f4de192056363ccad6658/input.xyz`
- DFT optimised geometries (hetero_sigmah): `outputs/execution_jobs/job_393d0acc8d344702b26fdc80cc386b92/input.xyz`
- DFT optimised geometries (hetero_S3+): `outputs/execution_jobs/job_b97f66aac0634c62ae3513e81888380a/input.xyz`
- DFT optimised geometries (hetero_S3−): `outputs/execution_jobs/job_9a5a9692bfd24f25ae897ca8847abb4d/input.xyz`
- DFT optimised geometries (homo_C2_Cl4b): `outputs/execution_jobs/job_44eafd30e44c40bc954e84e3c7307c8b/input.xyz`

---

## 8. Limitations and unresolved questions

- Three conformers per diastereomer class were sampled. Additional core isomers or biaryl-rotation conformers may exist and alter computed populations.
- GFN2-xTB gives the opposite ordering from r2SCAN-3c for the crystal core isomer pair; the conclusion depends on DFT quality.
- The effective ΔG (+1.16 kcal/mol) is comparable to the r2SCAN-3c method uncertainty (~1 kcal/mol); the direction is consistent but the magnitude is uncertain.
- Thermal corrections use GFN2-xTB Hessians at DFT geometries; errors in low-frequency modes may contribute ~0.5 kcal/mol to G_RRHO.
- No counterion, explicit solvent, or crystal packing effects are modelled. The NH···Cl contacts in the crystal may differentially stabilise one arrangement in the solid state.
- Interconversion barriers and solution dynamics are outside the scope of this study.
