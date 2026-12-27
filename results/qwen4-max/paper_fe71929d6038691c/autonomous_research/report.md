# Ligand-handedness thermodynamics of the [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ dimer anion at 298 K

## Direct answer

The accessible ligand-handedness arrangements of the intact ruthenium dimer anion are **not thermodynamically equivalent**. The **homochiral (same-handedness, R,R / S,S) diastereomer is preferentially populated** over the heterochiral (opposite-handedness, R,S / S,R) diastereomer.

- Electronic energy difference (hetero − homo), gas phase, 298 K conventions:
  - BP86-D4/def2-SVP (optimized geometries): **ΔE = +12.0 kJ mol⁻¹**
  - BP86-D4/def2-TZVP single points: **+12.0 kJ mol⁻¹**
  - B3LYP-D4/def2-TZVP single points: **+16.9 kJ mol⁻¹**
  - r2SCAN-3c (optimized geometries): **+14.9 kJ mol⁻¹**
  - BP86-D4/def2-SVP + SMD(1,4-dioxane): **+12.2 kJ mol⁻¹**
- Gibbs free-energy difference at 298.15 K (quasi-RRHO thermal corrections):
  - BP86-D4/def2-SVP: **ΔG = +15.3 kJ mol⁻¹** → hetero/homo Boltzmann ratio 0.0021, homo fraction ≈ 99.8 %.
  - r2SCAN-3c: **ΔG = +6.5 kJ mol⁻¹** → ratio 0.072, homo fraction ≈ 93.3 %.
  (Population counting: homo is an enantiomeric pair of C2-symmetric molecules, σ=2 each; hetero R,S is a single meso-like species — its mirror S,R is superimposable via the scaffold C2 — with σ=1. With ORCA's σ=1 free energies the class weights reduce to q_RR vs q_RS, so homo fraction = 1/(1+r); see §4.)
- The two enantiomers of the homochiral form (R,R and S,S) are **degenerate** (ΔE = 0.05 kJ mol⁻¹ at BP86/SVP, 0.58 kJ mol⁻¹ at r2SCAN-3c — numerical noise from independent optimizations). The preference is therefore a **diastereomeric (relative-handedness) preference, not an enantiomeric one**: an achiral environment cannot bias R,R vs S,S.

The molecular origin is **inter-ligand steric (Pauli) repulsion** between the P-phenyl groups of the two BIPHEP ligands. In the homochiral form the phenyls mesh in a relaxed edge-to-face arrangement (closest inter-ligand C···C ≈ 3.50 Å, H···H ≈ 2.23 Å). In the heterochiral form the same phenyls are forced into a crowded face-to-face contact (closest C···C ≈ 3.32 Å, H···H ≈ 2.07 Å, phenyl centroid distance 4.58 Å vs 5.13 Å). A dispersion/non-dispersion partition shows the D4 dispersion term actually *favours* the hetero form (ΔE_D4 = −17.9 kJ mol⁻¹ at BP86/SVP); the net homochiral preference comes entirely from the non-dispersion DFT energy (ΔE_non-disp = +29.9 kJ mol⁻¹), consistent with steric repulsion dominating over dispersion.

The experimental C2/c salt structure contains the **homochiral** anion (both biphenyl torsions +72.8°, related by the crystallographic C2 axis), consistent with the computed preference. The centrosymmetric space group requires a **racemic** crystal (equal R,R and S,S); this is a statement about the *enantiomeric composition of the sample*, distinct from the *intramolecular relative handedness* (homochiral) that is thermodynamically preferred. The diethylammonium cation sits on the C2 axis and donates bifurcated N–H···Cl hydrogen bonds to the two terminal chlorido ligands (H···Cl 2.42 Å, angle at H 161°); this salt environment is not part of the molecular stability comparison.

## 1. System, inputs and scope

- Target: [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻, C₇₂H₅₆Cl₅P₄Ru₂, charge −1, two Ru(II) (d⁶, low-spin), face-sharing bioctahedral Ru₂Cl₅ core, two unsubstituted BIPHEP (2,2′-bis(diphenylphosphino)-1,1′-biphenyl, C₃₆H₂₈P₂) ligands. 139 atoms.
- Salt: one [(CH₃CH₂)₂NH₂]⁺ per anion; crystal formula also reports 4 C₄H₁₀O solvent (not modelled).
- Experimental structure: `data/inputs/crystal_structures/structure_03.cif`, C2/c (No. 15), a=20.0511, b=18.2582, c=21.2160 Å, β=103.976°, Z=4, measured at 183.1 K.
- Comparison temperature: 298.15 K. Model environment: isolated gas-phase anion (primary), with SMD(1,4-dioxane) single points as a low-polarity solvent check. Thermodynamic convention: ideal-gas quasi-RRHO (ORCA), 1 atm, electronic degeneracy 1.
- Out of scope (per task): quantitative crystal packing, absolute solution populations, ligand exchange, interconversion rates, catalytic performance, exhaustive conformational search, counterion quantum calculations.

## 2. Action sequence, software and parameters

All scientific calculations were executed as managed Chemistry-MCP jobs (native ORCA 6.1.1 or authored Python analysis in the `workflows` runtime). Key steps:

1. **Crystal recovery** (`code/extract_crystal_components.py`, job_8cfd82cc…): pymatgen CifParser + all 8 C2/c symmetry ops → 624 expanded sites; covalent-graph connected components → 4 anions (139 atoms) + 4 cations (17 atoms). Canonical atom ordering (RuA, RuB, 3 bridging Cl, 2 terminal Cl, 4 P, biphenyl backbones, phenyls, H). Biphenyl axial torsion defined as C2–C1–C1′–C2′.
2. **Candidate construction**: homochiral (experimental) geometry; heterochiral candidates. *Initial global-mirror constructions were found to be chemically invalid* (see §5). The correct heterochiral candidate was built by **local atropisomer inversion**: reflecting only ligand B's backbone+phenyl atoms through the plane containing RuB, P_B1, P_B2 (P2 plane), keeping the P donors fixed in their coordination sites (`code/construct_hetero_correct.py`, job_1ac1807d…).
3. **Geometry optimizations** (ORCA 6.1.1, RKS, charge −1, multiplicity 1, TightSCF, SlowConv, PAL12, %maxcore 3000):
   - BP86-D4/def2-SVP/def2/J/RI (homo, hetero-P2, and the two enantiomers).
   - r2SCAN-3c (composite: r2SCAN/def2-mTZVPP + D4 + gCP; homo, hetero-P2, S,S).
4. **Numerical frequencies** (NumFreq, CentralDiff) at BP86/SVP and r2SCAN-3c for homo and hetero-P2 → quasi-RRHO G−E(el) at 298.15 K.
5. **Cross-method single points** on BP86/SVP geometries: BP86-D4/def2-TZVP, B3LYP-D4/def2-TZVP (RIJCOSX), BP86-D4/def2-SVP+SMD(1,4-dioxane).
6. **Analysis** (authored Python, `workflows` runtime): inter-ligand bond validity, contact/steric analysis, imaginary-mode character, dispersion partition, Boltzmann consolidation, cation H-bond environment.

Electronic state: every molecular calculation declared charge −1 and multiplicity 1 (closed-shell singlet, two low-spin d⁶ Ru(II)); SCF converged in all reported jobs.

## 3. Important intermediate results

### 3.1 Crystal structure and relative handedness
- Asymmetric unit: 79 sites; the anion is completed by the C2 axis (Cl1 and N1 sit on special positions x=½, z=¼). Both BIPHEP biphenyl torsions = **+72.78°** (homochiral). Ru–Ru 3.320 Å; Ru–Cl(bridge) 2.406–2.534 Å; Ru–P 2.270–2.276 Å; P–Ru–P 94.8°.
- The C2 operation maps ligand A onto ligand B preserving torsion sign → the observed molecule is the homochiral (R,R or S,S) diastereomer. Inversion (present in C2/c) generates the opposite enantiomer → racemic crystal.

### 3.2 Optimized stereoisomers (intact, separate ligands verified)
| structure | method | torsion A / B (°) | Ru–Ru (Å) | min inter-ligand C···C (Å) | inter-ligand bonds |
|---|---|---|---|---|---|
| homo (R,R) | BP86/SVP | +63.34 / +63.34 | 3.285 | 3.501 | 0 |
| hetero (R,S) P2 | BP86/SVP | +70.61 / −68.56 | 3.320 | 3.325 | 0 |
| homo (R,R) | r2SCAN-3c | +63.12 / +63.13 | 3.346 | 3.666 | 0 |
| hetero (R,S) P2 | r2SCAN-3c | +69.85 / −67.41 | 3.392 | 3.480 | 0 |
| S,S (enantiomer) | BP86/SVP | −63.00 / −63.02 | 3.287 | 3.504 | 0 |

Validity check (`code/check_interligand_bonds.py`): all four retained states have **zero inter-ligand covalent bonds** and intact Ru₂Cl₅P₄ cores → they represent the intended chemical identity.

### 3.3 Relative energies and 298 K populations
From `outputs/execution_jobs/job_6f255a8ab62d4729a7e756a027080828/outputs/final_thermo_v2.json`:

| level | ΔE (kJ/mol) | ΔG₂₉₈ (kJ/mol) | hetero/homo ratio | homo fraction (symmetry-corrected) |
|---|---|---|---|---|
| BP86-D4/def2-SVP | +12.03 | +15.29 | 0.0021 | 0.998 |
| r2SCAN-3c | +14.93 | +6.52 | 0.072 | 0.933 |
| BP86-D4/def2-TZVP SP | +11.98 | — | 0.0080 (elec.) | — |
| B3LYP-D4/def2-TZVP SP | +16.88 | — | 0.0011 (elec.) | — |
| BP86-D4/SVP SMD(dioxane) SP | +12.19 | — | 0.0073 (elec.) | — |

Enantiomer degeneracy: ΔE(R,R→S,S) = 0.053 (BP86/SVP), 0.583 (r2SCAN-3c) kJ/mol — within optimization noise, confirming exact degeneracy in an achiral environment.

The ΔG spread between methods (6.5–15.3 kJ/mol) is dominated by the **thermal correction**, which is sensitive to the soft phenyl-libration modes (see limitations). The *electronic* preference is robust: +12 to +17 kJ/mol across four functionals/bases and with solvation. All methods agree the homochiral form is preferred and the hetero form is a minor component (≤ ~7 % even in the most conservative r2SCAN-3c estimate).

### 3.4 Molecular origin: steric repulsion, not dispersion
Contact analysis (`outputs/execution_jobs/job_2301e450ed6b4914a6fff1c36509af41/outputs/contacts_homo_vs_true_hetero.json`):
- homo: closest inter-ligand C···C 3.50 Å, H···H 2.23 Å; phenyl centroid pairs 5.13 Å at 72° plane angle (edge-to-face).
- hetero-P2: closest C···C 3.32 Å, H···H 2.07 Å; a phenyl pair at 4.58 Å centroid distance and 26.7° plane angle (near face-to-face) → crowded.

Dispersion partition (`outputs/execution_jobs/job_c1b75a8dc8434f9196164ad5e908a836/outputs/dispersion_partition.json`):
- BP86/SVP: ΔE_total +12.0 = ΔE_non-disp **+29.9** + ΔE_D4 **−17.9** kJ/mol.
- r2SCAN-3c: ΔE_total +14.9 = ΔE_non-disp **+20.0** + ΔE_D4 −3.0 + ΔE_gCP −2.1 kJ/mol.

The D4 dispersion contribution is *more stabilizing* for the hetero form (its phenyls are closer), so dispersion cannot explain the homochiral preference. The preference resides in the non-dispersion DFT energy (Pauli repulsion + electrostatics + orbital terms), consistent with the steric clash seen in the contacts. This is a **structure-and-thermodynamics-supported interpretation**; the D4 term is a separately quantified additive contribution, not a rigorous SAPT-style decomposition of the repulsion.

### 3.5 Salt environment (context, not part of the stability comparison)
Cation environment (`outputs/execution_jobs/job_79d84d385f674ba29ce657a5517fb82b/outputs/cation_environment_v2.json`): the diethylammonium N lies 3.72 Å from the Ru–Ru midpoint, on the C2 axis. Its two N–H protons each form a bifurcated contact to the two terminal Cl (Cl_tA, Cl_tB): H···Cl 2.418 Å, N···Cl 3.209 Å, angle at H 161.4° (near-linear N–H···Cl). Weaker contacts to bridging Cl (H···Cl 2.80 Å, angle 114°). The cation thus caps the terminal-chlorido face; this electrostatic/H-bond environment is identical for both enantiomers (related by inversion) and does not lift the R,R/S,S degeneracy.

## 4. Stoichiometric / arithmetic expressions

Relative diastereomer energy (same composition, so no stoichiometric balancing needed):
ΔE = E(hetero) − E(homo), converted Eh → kJ/mol with 1 Eh = 2625.4996 kJ/mol.
Example (BP86/SVP): (−6632.0608988) − (−6632.0654804) = 0.0045816 Eh × 2625.4996 = **+12.03 kJ/mol**.

Gibbs difference: ΔG₂₉₈ = ΔE + [G−E(el)]_hetero − [G−E(el)]_homo.
BP86/SVP: 12.03 + (0.94703276 − 0.94578929)×2625.4996 = 12.03 + 3.26 = **+15.29 kJ/mol**.

Boltzmann ratio (per molecule): r = exp(−ΔG/(RT)), R=8.314462618 J/mol/K, T=298.15 K.
Species/symmetry counting (verified against the C2-symmetric optimized homo geometry and the crystallographic C2 axis): homo = enantiomeric pair (R,R)+(S,S), each with rotational symmetry number σ=2; hetero = one meso-like species (R,S ≡ S,R via the scaffold C2), σ=1. ORCA's quasi-RRHO G uses σ=1, so class weights W_homo = 2·q_RR/2 = q_RR and W_hetero = q_RS, giving **homo fraction = 1/(1+r)**: 0.9979 (BP86/SVP) and 0.9328 (r2SCAN-3c) (`outputs/execution_jobs/job_8a5000bfb83a4afb9111fb2beffceaff/outputs/population_conventions.json`). An earlier 1/(1+2r) formula (0.9958/0.8741) treated hetero as two distinct species and homo as one — inconsistent with the C2 scaffold — and is superseded; ignoring the homo σ=2 instead gives 2/(2+r) = 0.9990/0.9653, which overweights homo. The conclusion (homo strongly preferred) is unchanged under any counting.

Dispersion partition: E_non-disp = E_total − E_D4 − E_gCP; ΔE_non-disp(hetero−homo) = +29.9 kJ/mol (BP86/SVP).

## 5. Failed attempts, invalid candidates and limitations (honest record)

- **Crystal-extraction jobs v1–v3 failed** (backbone 1,1′ bond detection, H-count, ligand-size assertions); fixed in v4 (job_8cfd82cc), which succeeded. Failed logs preserved under `outputs/execution_jobs/`.
- **Initial heterochiral constructions were chemically invalid.** Reflecting an entire ligand through a plane containing the C2 axis (hetero_RS/SR) or through the P–P–backbone-midpoint plane (P1) displaced the P donors / drove phenyls to overlap; upon optimization the two ligands **fused via inter-ligand C–C bonds (~1.57 Å)** (jobs job_d926e692, job_d721e438, job_6bda4ff4). These are *not* the intact dimer anion and were excluded from the thermodynamic comparison (validity check: 4 inter-ligand bonds). Their energies (≈ +257 kJ/mol vs homo) reflect a different chemical species. The correct heterochiral candidate required the **local P2-plane inversion** keeping P donors fixed.
- **VeryTight keyword error**: ORCA simple-input `VeryTight` is unrecognized (job_ceae20a8, exit 4); corrected to `TightOpt`.
- **TightOpt + Recalc_Hess memory failure** (job_4a902a49): the CP-SCF Hessian for 417 perturbations exceeded the 40 GB job limit. The preceding optimization had already converged to the same geometry/energy as the Normal-opt minimum (ΔE < 1e-7 Eh), so the shallow-mode issue was not resolved by this route; it is reported as a limitation instead.
- **Shallow imaginary modes**: all optimized structures show 3–4 small imaginary frequencies (8–68 cm⁻¹) localized on phenyl/backbone librations (mode analysis: >65–97 % phenyl character, <1.3 % core). These are artifacts of the flat torsional potential and the optimizer converging to a shallow saddle rather than the exact minimum; they do not change the relative-handedness identity. They make the quasi-RRHO thermal correction (and hence ΔG) method-sensitive. The *electronic* energy ordering is unaffected. A full relaxed scan of the phenyl librations to remove these modes was not completed within budget.
- **r2SCAN-3c vs BP86 ΔG discrepancy** (6.5 vs 15.3 kJ/mol) arises from the thermal correction (ΔG_corr = −8.4 vs +3.3 kJ/mol), reflecting the different soft-mode spectra; the electronic ΔE agrees in sign and magnitude (12–15 kJ/mol). We report both and treat the homochiral preference as robust, the exact population as method-dependent.
- **S,S enantiomer r2SCAN-3c energy** differs from R,R by 0.58 kJ/mol — independent-optimization numerical noise, not a physical enantiomer splitting (achiral Hamiltonian).
- **Population-counting correction**: an intermediate consolidation used 1/(1+2r) for the homo fraction; a symmetry audit (job_8a5000bf) showed the correct class counting is homo = enantiomeric pair with σ=2 each, hetero = single meso-like species with σ=1, giving 1/(1+r) with ORCA σ=1 free energies. Corrected fractions: 99.8 % (BP86) / 93.3 % (r2SCAN-3c). The qualitative conclusion is unaffected.
- Solvent model is a continuum (SMD dioxane) single point, not explicit solvent/counterion; crystal packing and absolute solution populations are out of scope.

## 6. Conclusions and scope

1. The intact [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ anion shows a **robust homochiral (same axial handedness) diastereomeric preference** at 298 K: ΔE ≈ +12–17 kJ/mol (hetero higher) across BP86-D4/def2-SVP, BP86-D4/def2-TZVP, B3LYP-D4/def2-TZVP, r2SCAN-3c, and SMD(dioxane). ΔG₂₉₈ = +6.5 to +15.3 kJ/mol depending on method; homochiral fraction ≈ 93–99.8 %.
2. The preference is **steric**: heterochiral packing forces P-phenyls into close face-to-face contact; the non-dispersion DFT energy penalizes hetero by +20 to +30 kJ/mol while D4 dispersion actually favours hetero. Supported by contact geometry and the dispersion partition; not a rigorous interaction-energy decomposition.
3. **Enantiomers are degenerate** (R,R ≡ S,S); the preference is intramolecular relative handedness, not enantiomeric enrichment. The centrosymmetric C2/c crystal is racemic, consistent with this.
4. The experimental salt contains the **homochiral** anion (torsions +72.8°/+72.8°), matching the computed preferred diastereomer; the diethylammonium cation H-bonds to the terminal chlorido face and does not affect the relative-handedness conclusion.

Uncertainties: exact ΔG/population is method-sensitive due to soft phenyl-libration modes (small imaginary frequencies); the steric interpretation is supported by structure + thermodynamics + dispersion partition but not by a separate SAPT/EDA interaction energy; solvent/counterion/packing effects on absolute populations are not quantified.

## 7. Evidence paths (workspace-relative)

- Crystal recovery & roles: `outputs/execution_jobs/job_8cfd82ccf64c405daf15ebf145405cb6/outputs/crystal_analysis.json`, `.../outputs/xyz/homo_exp.xyz`
- Correct hetero construction: `outputs/execution_jobs/job_1ac1807dd994435bb1a94bae86289e6f/outputs/hetero_construction.json`, `.../outputs/xyz/hetero_P2_RuPP.xyz`
- Optimizations (stdout + xyz): homo BP86 `job_ff6dc5d096404c82aa6a63530bda36f0`; hetero-P2 BP86 `job_1c292244dc974520b0c47de00dc2dcbf`; homo r2SCAN-3c `job_465d30e86ec441a99d03b4f01934c218`; hetero-P2 r2SCAN-3c `job_71d4580c04cd44c2880f6562d109ac8d`; S,S BP86 `job_72a20e26b23446a2835deb19364e273c`; S,S r2SCAN-3c `job_ef9b6512c6544bdfb14cc94ba994ebcd` (all under `outputs/execution_jobs/`).
- Frequencies: homo BP86 `job_3ef161b901074371b355bc684eaeac1f`; hetero-P2 BP86 `job_79b012e3576c406897d6978469d44426`; homo r2SCAN-3c `job_cfb5413779334d1c960982f9757860a9`; hetero-P2 r2SCAN-3c `job_02bb7aae8515432790136dbdeaf3ae09`.
- Cross-method SP: BP86/TZVP homo `job_3ca75fa663f74773a8e681f4ab37f1a8`, hetero `job_fd48076c10ae420ab5afa42a109cf65e`; B3LYP/TZVP homo `job_a19ff20007654e948028f417ddecd9a2`, hetero `job_c4af779992d24a88899cca8da4dc585f`; SMD homo `job_1600168589354112b69011e8689ef428`, hetero `job_e24c3dd03b784f82b4c282b10e8ea39c`.
All analysis JSONs below live under `outputs/execution_jobs/<job_id>/outputs/` (the declared workspace-root names were not materialized there; these are the real files).

- Validity: `outputs/execution_jobs/job_14668dce0b9d47acb5fdbc7f8a8c6880/outputs/interligand_bond_validity.json`, `outputs/execution_jobs/job_723a3ab5a8ab467d822f98dab5bb2752/outputs/interligand_bond_validity_P2.json`, `outputs/execution_jobs/job_7d73e02b8a61470daabc8d49d35259b1/outputs/interligand_bond_validity_P2_r2scan.json`.
- Contacts/steric: `outputs/execution_jobs/job_2301e450ed6b4914a6fff1c36509af41/outputs/contacts_homo_vs_true_hetero.json`, `outputs/execution_jobs/job_16bf35bf1f704aa5bc00de5d8163976e/outputs/steric_clash_hetero.json`.
- Imaginary-mode character: `outputs/execution_jobs/job_64d4330200874ae58803950d32da2abc/outputs/imag_modes_homo_bp86svp.json`, `outputs/execution_jobs/job_a48c5a97eac444cf9164c9aa06c1c99c/outputs/imag_modes_homo_r2scan3c.json`.
- Thermodynamic consolidation: `outputs/execution_jobs/job_6f255a8ab62d4729a7e756a027080828/outputs/final_thermo_v2.json`, `outputs/execution_jobs/job_ea157129fd4245ebae5a2fbba3613208/outputs/thermo_consolidated.json`.
- Symmetry-corrected populations: `outputs/execution_jobs/job_8a5000bfb83a4afb9111fb2beffceaff/outputs/population_conventions.json` (`code/population_conventions.py`).
- Dispersion partition: `outputs/execution_jobs/job_c1b75a8dc8434f9196164ad5e908a836/outputs/dispersion_partition.json`.
- Cation environment: `outputs/execution_jobs/job_79d84d385f674ba29ce657a5517fb82b/outputs/cation_environment_v2.json`.
- Optimization parse summaries: `outputs/execution_jobs/job_2dd55d78d3dd4cb2b3014182148d6bf8/outputs/opt_homo_exp_bp86svp_summary.json`, `outputs/execution_jobs/job_83ddcfd3621247b297d34ea5a10553ab/outputs/opt_hetero_P2_bp86svp_summary.json`, `outputs/execution_jobs/job_225a345f05d947b48b68b5a42c6ab5fa/outputs/opt_homo_exp_r2scan3c_summary.json`, `outputs/execution_jobs/job_9472c4be98b74d8cb8421cc76f2f70d5/outputs/opt_hetero_P2_r2scan3c_summary.json` (each with an `xyz/` subdirectory holding the optimized geometry).
- Analysis scripts: `code/extract_crystal_components.py`, `code/construct_hetero_correct.py`, `code/check_interligand_bonds.py`, `code/contact_analysis.py`, `code/quantify_steric_clash.py`, `code/analyze_imag_modes.py`, `code/final_thermo_v2.py`, `code/dispersion_partition.py`, `code/cation_environment.py`, `code/parse_single_opt.py`.

## 8. Reproducibility

Software: ORCA 6.1.1 (native, OpenMPI 4.1.8, PAL12, %maxcore 3000 MB); Python analysis in the `workflows` runtime (numpy 2.4.6, networkx 3.6.1, pymatgen 2026.5.4). Methods: BP86-D4/def2-SVP/def2/J/RI; r2SCAN-3c (def2-mTZVPP+D4+gCP); BP86-D4/def2-TZVP and B3LYP-D4/def2-TZVP/RIJCOSX single points; SMD(1,4-dioxane). Charge −1, multiplicity 1, RKS, TightSCF. NumFreq CentralDiff for Hessians; quasi-RRHO thermochemistry at 298.15 K, 1 atm. All jobs are recoverable via their submission keys and `outputs/execution_jobs/<job_id>/` manifests.