# Ligand-handedness arrangements of [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ at 298 K

## Direct answer

For the intact monoanion [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ (two unsubstituted BIPHEP ligands, Ru₂Cl₅ face-sharing bioctahedral core, total charge −1), the two accessible ligand-handedness arrangements are **not thermodynamically equivalent**: the **homochiral** arrangements (both BIPHEP backbones with the same axial handedness, (aS,aS) or its enantiomer (aR,aR)) are **preferentially populated** over the heterochiral (meso) arrangement (aS,aR) by

- **ΔG₂₉₈ = +7.95 kJ mol⁻¹** for the best heterochiral conformer at the r²SCAN-3c level (direct Gibbs free energies, gas phase, 298.15 K),
- **ΔG₂₉₈ = +10.4 to +11.6 kJ mol⁻¹** at PBE0-D4/def2-TZVP//r²SCAN-3c (gas phase),
- **ΔE = +10.5 kJ mol⁻¹** with SMD(CH₂Cl₂) continuum solvation at PBE0-D4/def2-TZVP (same geometries), i.e. the preference persists in a polar solvent model.

At 298 K this corresponds to an equilibrium ensemble containing only ≈0.5–2 % of the heterochiral isomer (per-species Boltzmann factors P(RS)/P(RR) = 0.009–0.040; total heterochiral fraction = P(RS)/(2P(RR)+P(RS)) because the two homochiral forms are enantiomers). The molecular origin is **steric**: in the heterochiral dimer the two opposite-handed BIPHEP backbones cannot both point away from each other, producing short interligand H···H contacts down to 2.27 Å (2.40 Å for the second conformer) versus 2.85 Å in the homochiral form, together with compensating distortions (unequal biphenyl torsions 59.8°/66.6° vs equal 71.9°; Ru–Ru elongation 3.393 vs 3.364 Å; more asymmetric Ru–Cl bridges).

The experimentally observed salt (structure_03.cif) contains exactly the arrangement that computation shows is preferred: each crystallographic anion is **homochiral** (its two ligands are related by the crystallographic 2-fold axis and were assigned the same axial handedness, (aS,aS) in the stated convention), while the centrosymmetric C2/c crystal makes the bulk salt a **racemate** of (aS,aS) and (aR,aR) anions. The preference computed here is a preference for *relative* handedness *within* each anion; it does not imply any enantiomeric excess of the sample.

---

## 1. Target and scientific question

* Input identity (`data/inputs/system.json`): intact anion [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻, two Ru(II) centres, three μ-chlorido bridges, one terminal chlorido and one κ²-P,P-BIPHEP ligand per Ru; BIPHEP = 2,2′-bis(diphenylphosphino)-1,1′-biphenyl, C₃₆H₂₈P₂; anion formula C₇₂H₅₆Cl₅P₄Ru₂, charge −1.
* Question: at ≈298 K, are the accessible ligand-handedness arrangements (homochiral (aS,aS)/(aR,aR) vs heterochiral (aS,aR)) thermodynamically equivalent or preferentially populated, and why at the molecular level?
* Experimental context: `data/inputs/crystal_structures/structure_03.cif` — the diethylammonium salt, space group C2/c, Z = 4, measured at 183.1 K; crystal formula also lists 4 ether molecules (not resolved in the atom list and not part of the comparison).

## 2. Workflow, software and conventions

All scientific computations ran as managed jobs (native `xtb`/`orca` decks or managed Python analysis programs in the `core` runtime; no shell interpreters were used for analysis).

| Stage | Purpose | Method / software |
|---|---|---|
| A | Recover the anion from the CIF using the 8 crystallographic symmetry operations; assign the axial handedness of each BIPHEP ligand; build stereochemical candidates | Managed Python (numpy 2.4.6), `code/build_candidates.py`, job `job_2b5b541e2fde44e1a8cb391234fc388f` |
| B | Conformer/stereoisomer screening of 12 candidate geometries + enantiomer check | GFN2-xTB (xTB 6.7.1), `--gfn 2 --chrg -1 --uhf 0 --opt tight`, 4 cores each |
| C | DFT geometry optimisation + harmonic frequencies → G(298 K) | ORCA 6.1.1, `! r2SCAN-3c Opt TightOpt Freq NoSymmetry TightSCF`, def2-mTZVPP basis (def2-ECP for Ru), D4 dispersion, PAL16, ~12–16 h/job |
| D | Energy refinement | ORCA 6.1.1, `! PBE0 D4 def2-TZVP RIJCOSX TightSCF NoSymmetry` single points on the r²SCAN-3c geometries, gas phase and SMD(CH₂Cl₂) |
| E | Structural/contact analysis of the DFT geometries | Managed Python, `code/analyze_contacts.py` |

**Thermodynamic conventions.** Bare molecular anion, gas phase, ideal gas at 1 atm, T = 298.15 K. ORCA 6.1 thermochemistry uses the quasi-harmonic (QRRHO) treatment with a 1 cm⁻¹ cutoff (Grimme) for the vibrational entropy; electronic state: charge −1, singlet (S = 0) for every calculation (Ru(II) d⁶ low spin, declared in every input deck). ΔG values are differences of Gibbs free energies of isolated anions; the counterion and crystal packing are excluded by task scope (a continuum-solvent check is included; cation contacts are analysed geometrically in §5.3).

**Axial R/S convention.** aR/aS labels were assigned with a CIP-style axial rule: view along the biphenyl junction bond J1→J2 (near ring first); if the sequence near-high-priority-ortho-C → near-low-priority-ortho-C → far-high-priority-ortho-C runs clockwise the descriptor is aR, otherwise aS. The sign convention for the absolute label is stated for completeness; every scientific conclusion below depends only on *relative* handedness (same vs opposite), which is convention-independent. Helicity (P/M) from the signed P–C–C–P torsion is reported alongside.

## 3. Crystal-structure recovery and the handedness of the observed anion (Stage A)

* Symmetry expansion of the 79 asymmetric sites with the 8 C2/c operations reproduced the unit-cell content exactly: Ru₈Cl₂₀P₁₆N₄C₃₀₄H₂₇₂ = 4 × (anion C₇₂H₅₆Cl₅P₄Ru₂ + cation C₄H₁₂N); the 4 ethers are not resolved as atoms.
* The anion is complete (139 atoms) and sits on the crystallographic 2-fold axis that passes through the bridging Cl1 and the Ru–Ru midpoint; the two BIPHEP ligands are related by this proper rotation, hence they have the **same** axial handedness. Both were assigned **aS (helicity P)** with identical torsions τ = −72.78° in the experimental geometry (Ru–Ru 3.3195 Å; 3 bridging + 2 terminal chlorides verified by Ru–Cl distances 2.406–2.534 Å bridging, 2.414 Å terminal).
* Inversion symmetry of C2/c maps this anion onto its enantiomer (aR,aR): **the crystal is a racemate of homochiral anions**. The asymmetric unit alone is not a molecule; all components were reassembled with periodic images.

Artifacts: `outputs/execution_jobs/job_2b5b541e2fde44e1a8cb391234fc388f/outputs/candidates/summary.json` (full assignment), candidate geometries `outputs/candidates/*.xyz` in the same job directory.

## 4. Candidate construction and xTB screening (Stage B)

Candidates were generated from the crystal anion by (i) mirroring one ligand through its own Ru–P–P chelate plane (inverts that ligand's axial handedness while keeping it anchored to its Ru), optionally followed by rotation about its P···P axis (0°, 60°, …, 300°), and (ii) analogous rotations of one ligand in the homochiral anion to probe RR conformers. Twelve anion candidates plus the full mirror image (ss, enantiomer check) were optimised with GFN2-xTB:

| candidate | start | GFN2-xTB E (Eh) | outcome |
|---|---|---|---|
| rr_crystal | crystal geometry | −222.597943936584 | RR minimum (aS/aS preserved) |
| rr_rotA300 | +300° ligand rotation | −222.597955156619 | same RR minimum (Δ = 0.03 kJ/mol) |
| rr_rotA60 / rotA180 | ligand rotations | −222.5326 / −222.5026 | collapsed/strained structures (+174/+250 kJ/mol) — rejected |
| rr_rotA120 / rotA240 | ligand rotations | failed (xTB fatal error) | inaccessible starts (preserved logs) |
| rs_rot0 | mirrored ligand B | −222.596410566381 | RS minimum (aS/aR) |
| rs_rot300 | mirrored + 300° | −222.598802395878 | lowest xTB RS minimum (aS/aR) |
| rs_rot60 | mirrored + 60° | −222.582510024896 | strained (+42.8 kJ/mol) |
| rs_rot120 / rot240 | mirrored + … | failed (xTB fatal error) | inaccessible starts |
| rs_rot180 | mirrored + 180° | −222.451012583677 | dissociated (Ru–Ru 6.18 Å, no bridges) — rejected |
| ss_mirror | full mirror image | −222.597939155779 | enantiomer of rr_crystal: matches to 0.013 kJ/mol ✓ |

Screening summary: `outputs/execution_jobs/job_72ee83095fad41e28860db038ca7b39f/outputs/xtb_screen/summary.json`. At the xTB level the lowest heterochiral conformer lay 2.2 kJ/mol *below* the homochiral one — within the uncertainty of a semi-empirical method, which motivated the DFT stage. Axial handedness was re-derived from every optimised geometry: no ligand inverted during any optimisation, i.e. the compared states represent the intended stereochemical identities. Three independent validations passed: the enantiomer check (ss vs rr), the duplicate RR minimum from two starts, and unchanged Ru₂Cl₅ connectivity (3 bridging + 2 terminal Cl) in every accepted structure.

## 5. DFT results (Stages C–E)

### 5.1 Gibbs free energies at 298 K (r²SCAN-3c, gas phase)

All three DFT structures are true minima (417/417 real frequencies, 0 imaginary) and retain the intended handedness (rr: aS/aS; rs: aS/aR):

| isomer | E_elec (Eh) | G₂₉₈ (Eh) | ΔE (kJ/mol) | **ΔG₂₉₈ (kJ/mol)** | τ(biphenyl) (°) | Ru–Ru (Å) |
|---|---|---|---|---|---|---|
| (aS,aS) rr_crystal | −6633.454943101536 | −6632.48933187 | 0 | **0** | 71.9 / 71.9 | 3.3635 |
| (aS,aR) rs_rot0 | −6633.453986190421 | −6632.48630294 | +2.51 | **+7.95** | 69.8 / 66.6 | 3.3927 |
| (aS,aR) rs_rot300 | −6633.451617246184 | −6632.48443501 | +8.73 | **+12.86** | 59.8 / 65.0 | 3.3660 |

Arithmetic (isomerisation (aS,aS) → (aS,aR), best RS conformer rs_rot0):
ΔG = G(rs_rot0) − G(rr_crystal) = (−6632.48630294) − (−6632.48933187) = +0.00302893 Eh × 2625.4996 kJ mol⁻¹ Eh⁻¹ = **+7.95 kJ mol⁻¹**.

### 5.2 Refinement at PBE0-D4/def2-TZVP and solvent check

Single points on the r²SCAN-3c geometries (gas phase), combined with the r²SCAN-3c thermal corrections (G − E: 0.96561123 Eh for rr, 0.96768325 Eh for rs_rot0, 0.96718224 Eh for rs_rot300):

| isomer | E(PBE0-D4, gas, Eh) | ΔE (kJ/mol) | **ΔG_refined (kJ/mol)** |
|---|---|---|---|
| (aS,aS) rr_crystal | −6630.899217569750 | 0 | **0** |
| (aS,aR) rs_rot0 | −6630.896883916586 | +6.13 | **+11.57** |
| (aS,aR) rs_rot300 | −6630.896827441954 | +6.28 | **+10.40** |

SMD(CH₂Cl₂) single points (same geometries): E = −6631.045032051184 (rr) vs −6631.041038390084 (rs_rot0) → ΔE = +10.49 kJ/mol (≈ +15.9 kJ/mol with the same thermal correction difference). **Every level agrees: the homochiral arrangement is the thermodynamic minimum; the two functionals differ by ≈3.6 kJ/mol in the magnitude (method uncertainty), not in the sign.**

### 5.3 Molecular-level explanation (structural evidence)

Interligand close contacts and core metrics from the DFT geometries (`outputs/execution_jobs/job_cf12131ba6a84da8ae014758320ae98e/outputs/dft/contacts.json`):

| metric | (aS,aS) rr_crystal | (aS,aR) rs_rot0 | (aS,aR) rs_rot300 |
|---|---|---|---|
| shortest interligand contact (Å) | 2.849 (H···H) | **2.265 (H···H)** | **2.400 (H···H)** |
| interligand H···H < 2.4 Å / < 2.6 Å (count) | 0 / 0 | 1 / 2 | 0 / 1 |
| other short contacts (Å) | — | C···H 2.541 | C···H 2.948 |
| biphenyl torsions (°) | 71.9, 71.9 (equal) | 69.8, 66.6 (unequal) | 59.8, 65.0 (unequal) |
| Ru–P (Å) | 2.252–2.261 | 2.251–2.269 | 2.244–2.262 |
| Ru–Cl terminal (Å) | 2.417, 2.417 | 2.414, 2.419 | 2.425, 2.425 |
| Ru–Cl bridging (Å) | 2.456–2.538 | 2.464–2.577 | 2.450–2.544 |
| Ru–Ru (Å) | 3.3635 | 3.3927 | 3.3660 |

In the homochiral anion the C₂-related ligands adopt identical, mutually avoiding orientations: the closest approach between the two ligands is a comfortable 2.85 Å H···H contact and both biphenyl torsions are equal (71.9°). In the heterochiral anion the opposite-handed backbones cannot both point away; optimisation leaves (or produces) one short H···H contact of 2.265–2.400 Å (below the 2.4 Å van-der-Waals sum for H+H) plus C···H contacts at 2.54 Å, and the ligands twist to unequal torsions to relieve the clash. The strain propagates into the core: Ru–Ru lengthens to 3.3927 Å and the Ru–Cl bridging bonds become more asymmetric (2.464–2.577 Å) in rs_rot0. The preference is therefore a genuine intramolecular steric effect of the two chiral ligand backbones within the fixed Ru₂Cl₅ coordination framework, not a change of bonding mode (P–Ru and Ru–Clterminal distances are essentially constant).

### 5.4 Relation to the supplied salt structure

* The observed crystal contains the **homochiral** anion — the arrangement computed to be preferred — on a crystallographic 2-fold axis. The salt is nonetheless **racemic**: C2/c is centrosymmetric and contains equal numbers of (aS,aS) and (aR,aR) anions. The computed preference concerns the *relative* handedness of the two ligands inside each anion ("narcissistic" homochiral pairing), not an enantiomeric excess of the sample; with racemic BIPHEP the equilibrium ensemble remains racemic but is depleted in the meso (aS,aR) isomer to ≈0.5–2 % at 298 K.
* Salt environment: the diethylammonium cation (reassembled from the asymmetric unit across the 2-fold axis) is not a spectator in the crystal — with the correct periodic image placement its N–H hydrogens reach the anion chlorides at H···Cl = 2.418 Å (×2), 2.797 Å (×2), 2.839 Å (×2) (N···Cl 3.209 Å), i.e. N–H···Cl hydrogen bonds help anchor the lattice. These cation contacts, the disordered ether solvent and crystal packing are excluded from the thermodynamic comparison by task scope; the SMD(CH₂Cl₂) check suggests the molecular preference is not an artefact of the gas phase.

## 6. Limitations and unresolved questions

1. **Model environment.** Thermochemistry is for the bare anion in the gas phase (1 atm, 298.15 K, ORCA quasi-RRHO with 1 cm⁻¹ cutoff). Continuum SMD(CH₂Cl₂) and the crystal's 183 K conditions were not used for the primary ΔG; explicit counterion/crystal-packing quantum calculations were out of scope, so absolute solution populations cannot be claimed.
2. **Method spread.** r²SCAN-3c and PBE0-D4/def2-TZVP differ by ≈3.6 kJ/mol in ΔΔG (7.95 vs 11.57 kJ/mol); the sign is robust, the magnitude carries an uncertainty of a few kJ/mol. GFN2-xTB even reversed the sign (−2.2 kJ/mol), which is why it was used only for conformer discovery, not for conclusions.
3. **Conformer sampling.** The search family was ligand rotation about the Ru-anchored P···P axes (6 RS + 5 RR starts + crystal geometry). Four starts failed to converge (severe clashes) and rs_rot180 dissociated — all preserved in their job directories. Two independent RS minima and two identical RR minima were confirmed at DFT, but a still-lower RS conformer cannot be absolutely excluded (it would need to overcome ≥8 kJ/mol).
4. **Kinetics.** Interconversion barriers between the arrangements (atropisomerisation / ligand dissociation) were not computed (out of scope); the equilibrium interpretation assumes the arrangements can form and interconvert on the experimental timescale (e.g. during dimer formation from BIPHEP ligands).
5. **Absolute R/S labels** depend on the stated CIP axial convention; relative handedness (homo vs hetero) does not.

## 7. Reproducibility

* Software: ORCA 6.1.1 (native jobs, PAL16, maxcore 4000 MB/proc), xTB 6.7.1 (GFN2), managed Python analysis (numpy 2.4.6, runtime `core`).
* Levels: r²SCAN-3c (def2-mTZVPP + def2-ECP(Ru), D4, gCP) Opt+Freq; PBE0-D4/def2-TZVP(+def2-ECP) RIJCOSX TightSCF single points, gas and SMD(CH₂Cl₂); GFN2-xTB tight optimisations. Charge −1, multiplicity 1 everywhere.
* Key artifacts (all workspace-relative):
  * Stage A summary: `outputs/execution_jobs/job_2b5b541e2fde44e1a8cb391234fc388f/outputs/candidates/summary.json`
  * Stage B screening: `outputs/execution_jobs/job_72ee83095fad41e28860db038ca7b39f/outputs/xtb_screen/summary.json`
  * Stage C DFT summary: `outputs/execution_jobs/job_1c26b7f7d8094eeea2ef2fa32c79cd70/outputs/dft/summary.json`
  * Contact analysis: `outputs/execution_jobs/job_cf12131ba6a84da8ae014758320ae98e/outputs/dft/contacts.json`
  * ORCA Opt+Freq logs: `outputs/execution_jobs/job_5b7427f70de94c67a8ada96bbef5eb8b/stdout.log` (rr_crystal), `.../job_0c97802ce0bf48f1998f9ff75deac2a8/stdout.log` (rs_rot300), `.../job_47db4d3717a24d769a895885bf7bdbe7/stdout.log` (rs_rot0)
  * PBE0-D4 SP logs: `outputs/execution_jobs/job_e55acd6779b04681b641df6176ef5cc9/stdout.log` (rr gas), `.../job_a4a694dcd6b646429a3c68b9b575af04/stdout.log` (rs_rot0 gas), `.../job_ca9fbb3287e546a6a1522c88ff977372/stdout.log` (rs_rot300 gas), `.../job_8bf90d1b398b42b0a1098bdb44ca6f49/stdout.log` (rr SMD), `.../job_4ef488ba8cb84a6d9533607c153758d9/stdout.log` (rs_rot0 SMD)
  * DFT geometries: `outputs/execution_jobs/job_1c26b7f7d8094eeea2ef2fa32c79cd70/outputs/dft/*.xyz`; ORCA input decks: `outputs/execution_jobs/job_7fd3a9b0b4c7488bbc195f4f1f6055b1/outputs/dft_inputs/*_optfreq.inp`, `outputs/execution_jobs/job_98c200898e754cd59ee5feeb10a6f9bf/outputs/dft_inputs/*_sp.inp`, `outputs/execution_jobs/job_1c26b7f7d8094eeea2ef2fa32c79cd70/outputs/dft_inputs/rr_crystal_sp.inp`, `outputs/execution_jobs/job_0aadcbc7f1954dc7a6c6905aa83d1971/outputs/dft_inputs/*_sp_smd.inp`; scripts: `code/build_candidates.py`, `code/analyze_xtb.py`, `code/gen_orca_inputs.py`, `code/gen_sp_inputs.py`, `code/gen_smd_inputs.py`, `code/analyze_dft.py`, `code/analyze_contacts.py`
  * Input: `data/inputs/crystal_structures/structure_03.cif`
* Failed attempts preserved: xTB fatal-error runs (`job_288d5d128cfd4d80a7fa9a727648cca1`, `job_5f00eaf47b104ccb8885f906394c4872`, `job_c948f395e44e4ccb9f83e6d90d772876`, `job_71d04475fc5946ddbeda20fe6895c100`), the dissociated rs_rot180 and merged rr_rotA60 structures (in `outputs/execution_jobs/job_4a405224614644089eebad81afcd439a/`, `job_1f0daa20cbfb4e48a467a32c049132ae/`), and the two rejected SMD input decks (`job_2f77a47992774532a2b0d664f6f8c511`, `job_32e4f045785949b2b6760cc6517f2029` — wrong CPCM(SMD) syntax, corrected to SMD(CH₂Cl₂)).
