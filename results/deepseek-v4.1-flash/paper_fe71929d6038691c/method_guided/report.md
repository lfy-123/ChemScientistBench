# Axial handedness of the BIPHEP–ruthenium dimer anion [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻: are the ligand-handedness arrangements degenerate?

## 1. Direct answer

**No — the two accessible relative axial-handedness arrangements are not thermodynamically
equivalent.** At 298.15 K the *opposite*-handed arrangement (one biphenyl backbone of each
sense) lies **ΔG = +15.53 kJ mol⁻¹ (+3.71 kcal mol⁻¹)** above the *same*-handed (C₂-type)
arrangement, i.e. **+6.26 RT**. In the two-state model this corresponds to
**K = exp(−ΔG/RT) = 1.9 × 10⁻³** and an equilibrium population of **99.81 % same-handed**
versus **0.19 % opposite-handed**. The preference is **enthalpy-dominated**
(ΔH = +14.89 kJ mol⁻¹, −TΔS = +0.64 kJ mol⁻¹).

The molecular origin supported by the calculations is **inter-ligand steric crowding between
the two BIPHEP phenyl sets**: at the two r2SCAN-3c minima the opposite-handed state has a
shorter closest inter-ligand H···H contact (2.273 Å vs 2.369 Å), a roughly 180-fold larger
van-der-Waals overlap index (0.181 vs 0.001 Å²) and a smaller closest inter-ligand
phenyl···phenyl centroid separation (4.76 Å vs 5.25 Å). These are *geometric* descriptors of
crowding; no interaction-energy decomposition was computed, so the crowding explanation is an
interpretation supported by structure + total thermodynamics, not a separately quantified
energy term.

The experimental salt is a crystal of the **same-handed** anion, but because C 2/c is
centrosymmetric the crystal contains both enantiomers of that anion in equal amounts, so the
observed relative handedness (intramolecular) and the sample's enantiomeric composition must
be kept separate (Section 7).

## 2. What was actually computed

| Stage | Software / level | Result |
|---|---|---|
| CIF symmetry expansion | in-house Python (numpy), 8 C 2/c operations + lattice translations | one 139-atom anion C₇₂H₅₆Cl₅P₄Ru₂ (charge −1) + one 17-atom C₄H₁₂N⁺ cation; no O sites exist in the deposited coordinates |
| Candidate construction | fragment isometry / mirror + rigid-body P–P twist, vdW screening | 6 conformers: S0–S2 (same) and O0–O2 (opposite) |
| Pre-relaxation | GFN2-xTB 6.7.1, `--opt tight`, charge −1, 0 unpaired electrons | all 6 converged; S family window 1.7, O family window 10.0 kJ mol⁻¹ |
| DFT screening | r2SCAN-3c / ORCA 6.1.1, TightSCF, single points | ΔE(O_best − S_best) = +6.98 kJ mol⁻¹; S family spread 10.1, O family spread 3.7 kJ mol⁻¹ |
| Production relaxation | r2SCAN-3c, TightOpt, Opt (S1 and O0) | both converged (42 and 35 cycles) |
| Frequencies + thermochemistry | r2SCAN-3c analytic Hessian, 298.15 K, QRRHO entropy, ideal gas 1 atm | 417 frequencies each, **0 imaginary**, 411 real modes (= 3N−6) |
| Cross-checks | r2SCAN-3c SMD(CH₂Cl₂) single points; GFN2-xTB Hessians at the same DFT geometries | ΔE(SMD) = +15.12; ΔG(xTB) = +14.77 kJ mol⁻¹ |
| Salt environment | full C 2/c expansion, contact analysis | Z = 4 anion/cation pairs per cell; N–H···Cl(terminal) 2.418 Å, 161.4°; 4 proper / 4 improper operations |

## 3. Candidates and their identity

The triply chlorido-bridged face-sharing bioctahedral core is reproduced exactly in every
candidate: Ru–Ru 3.29–3.39 Å, three bridging Cl (Ru–Cl 2.39–2.54 Å), two terminal Cl
(2.39–2.42 Å), four Ru–P bonds (2.25–2.28 Å), C₇₂H₅₆Cl₅P₄Ru₂, charge −1, multiplicity 1.
The relative axial handedness is read from the two biphenyl
C(ortho)–C(ipso)–C(ipso)–C(ortho) torsions, which are **equal in sign** for "same" and
**opposite in sign** for "opposite" (verified for every structure before and after relaxation):

| Structure | torsion 1 (°) | torsion 2 (°) | relative handedness |
|---|---|---|---|
| CIF anion (observed) | +72.78 | +72.78 | same |
| S1 (r2SCAN-3c minimum) | +63.30 | +63.32 | same |
| O0 (r2SCAN-3c minimum) | +69.89 | −66.47 | opposite |
| O2 (xTB, independent) | +76.22 | −67.60 | opposite |

A permutation-aware symmetry test (swap the two crystallographic halves, fit with a
proper and with an improper rotation) shows that in the observed crystal and in S1 the
half-swap is achieved by a **proper C₂ rotation** (RMSD 0.00 and 0.03 Å; the best improper
fit is 4.8 Å), so both are chiral C₂ objects — the crystal anion is *not* meso. The
opposite-handed conformers are also chiral (proper swap RMSD 3.4–3.6 Å, improper 4.8 Å):
they are twisted (R,S)-diastereomers, whose mirror image is the opposite twist. Each family
therefore has a degenerate enantiomer, and the mirror-related pairs are exactly equal in
energy in an achiral environment. This is why the comparison below is a **diastereomeric**
comparison and is not biased by the sample's enantiomeric composition.

## 4. Thermodynamic comparison (the key result)

Stoichiometry of the comparison — no atoms or charge are added or removed:

```
ΔG(298 K) = G(opposite-handed [{RuCl(BIPHEP)}2(μ-Cl)3]−)
          − G(same-handed    [{RuCl(BIPHEP)}2(μ-Cl)3]−)
```

Absolute r2SCAN-3c values (Eh, 298.15 K, ideal gas 1 atm, QRRHO):

| quantity | same-handed (S1) | opposite-handed (O0) | difference |
|---|---|---|---|
| E(el) | −6633.45964197 | −6633.45393710 | +0.00570487 |
| ZPE | 1.06397939 | 1.06400319 | +0.00002380 |
| H(298) | −6632.31852159 | −6632.31285013 | +0.00567146 |
| −TS | −0.17369613 | −0.17345425 | +0.00024188 |
| **G(298)** | **−6632.49221772** | **−6632.48630437** | **+0.00591335** |

Arithmetic: 0.00591335 Eh × 2625.499639 kJ mol⁻¹ Eh⁻¹ = **15.525 kJ mol⁻¹** (15.53).
ΔH = 0.00567146 × 2625.499639 = **+14.89 kJ mol⁻¹**; −TΔS = +0.00024188 × 2625.499639 =
**+0.64 kJ mol⁻¹**; sum = 15.53 kJ mol⁻¹ ✓.
RT = 8.314462618 × 10⁻³ × 298.15 = 2.479 kJ mol⁻¹, ΔG/RT = 6.26,
K(O/S) = 1.91 × 10⁻³, x(opposite) = K/(1+K) = 0.0019.

Both structures are genuine minima: 417 frequencies, **zero imaginary**, 411 real modes
(3 × 139 − 6 = 411), lowest real modes 11.58 and 14.13 cm⁻¹ respectively, so the
low-frequency content is modest and does not signal a residual soft mode.

### Robustness (independent estimates of the same ΔG)

| estimate | ΔG or ΔE (kJ mol⁻¹) |
|---|---|
| r2SCAN-3c G(298 K), the production value | 15.53 |
| r2SCAN-3c electronic energy only, DFT-relaxed | 14.98 |
| r2SCAN-3c + ZPE, DFT-relaxed | 15.04 |
| r2SCAN-3c with SMD(CH₂Cl₂) single points at the gas-phase minima | 15.12 |
| GFN2-xTB Gibbs at the same DFT geometries | 14.77 |
| **range of the five relaxation-consistent estimates** | **14.77–15.53** |
| r2SCAN-3c single points on independently xTB-relaxed geometries | 6.98 (lower bound, see below) |

The five estimates that all use the same relaxed structures agree within
0.76 kJ mol⁻¹, so the sign and roughly the magnitude are method-robust. The single-point-only
estimate of 6.98 kJ mol⁻¹ is **not** a counter-example: the xTB geometries are less well
relaxed, and full r2SCAN-3c relaxation lowers the same-handed state by 69.3 kJ mol⁻¹ but the
opposite-handed state by only 61.3 kJ mol⁻¹, so the DFT-relaxed value is the meaningful one.
This is also why the family windows matter: from the single-point screen the same-handed
family spans 10.1 kJ mol⁻¹ and the opposite family 3.7 kJ mol⁻¹. With one conformer per
family the quoted ΔG is a **representative-state** value; a Boltzmann average over more
conformers could move it by a few kJ mol⁻¹ but is very unlikely to cancel a 6.3 RT gap.

## 5. Molecular explanation: inter-ligand crowding

Descriptors with one common definition applied to **both** r2SCAN-3c minima:

| descriptor (DFT minima) | same-handed | opposite-handed |
|---|---|---|
| closest inter-ligand atom pair | H···H 2.369 Å | H···H 2.273 Å |
| inter-ligand H···H pairs < 2.6 Å | 2 | 2 |
| van-der-Waals overlap index Σ max(0, rᵢ+rⱼ−d)² (Å²) | 0.001 | 0.181 |
| closest inter-ligand phenyl centroid distance (Å) | 5.246 | 4.761 |
| C–H···Cl contacts < 3.5 Å | 16 | 14 |
| Ru–Ru (Å) | 3.347 | 3.394 |

The opposite-handed arrangement brings the two BIPHEP phenyl sets about 0.5 Å closer and
produces a ~180× larger vdW overlap, which is the geometric signature of a repulsive
inter-ligand contact; the same-handed C₂ arrangement lets each ligand's phenyl groups splay
outward and seats them against the Ru₂Cl₅ core with more, shorter C–H···Cl contacts.
Consistently, the energy difference is essentially all enthalpy (ΔH = +14.89, −TΔS = +0.64
kJ mol⁻¹), i.e. the kind of signature expected for a dispersion/Pauli (packing) penalty
rather than for a change in solvation or in the metal-based electronic structure.

Two limits on this interpretation are stated explicitly:
* the descriptors are geometric, not an energy decomposition; the causal attribution of the
  15.5 kJ mol⁻¹ to phenyl–phenyl contact is an interpretation, not a computed component;
* C–H···Cl contacts to the terminal and bridging chlorides differ only weakly between the
  states (16 vs 14), so they are not by themselves a discriminating mechanism — they are
  compatible with, not proof of, the crowding picture.

## 6. Relation to the experimental salt, and the "meso" question

C 2/c (No. 15) contains **4 proper and 4 improper operations**, and the anion sits on a
crystallographic 2-fold axis (Cl1 on the special position), so the asymmetric unit holds one
[BIPHEP-RuCl] half plus one diethylammonium cation; the full cell contains Z = 4 anions and
4 cations (matched against `_cell_formula_units_Z 4`). The deposited structure was measured at
**183.1 K**, so the comparison at 298 K is a model extrapolation of the observed conformation,
not a measurement at the same temperature.

Because the space group is centrosymmetric, the improper operations generate the mirror image
of the chiral C₂ anion, so **the crystal is racemic** — the intramolecular relative handedness
observed (same-sense, "C₂") and the sample's enantiomeric composition (1 : 1) are different
statements. The calculation says nothing about which enantiomer a given crystal or a solution
contains; it says that within one dimer the same-handed arrangement is favoured over the
opposite-handed one.

I attempted to build an *exact* meso reference by reflecting one ligand through the local
mirror plane of the Ru₂Cl₅ core. The construction is not clean: the reflected ligand does not
land on the second Ru site (P···P residual ≈ 12 Å; the core itself deviates 0.14 Å under the
reflection), which shows that the two RuP₂ pockets are not related by a common mirror plane —
consistent with the observed anion being a chiral C₂ object rather than a meso one. The
opposite-handed states used in the comparison are therefore built by inverting one ligand's
axial handedness and then relaxing, which is the physically meaningful diastereomer.

The deposited geometry is an *observation*, not a ranking: a direct r2SCAN-3c single point on
the raw CIF anion gives −6632.2473 Eh, 3.2 × 10³ kJ mol⁻¹ above the minimum, because the CIF
uses riding-model hydrogens (C–H = 0.93 Å, 56 C–H pairs below 1.0 Å) and a conformation that
differs from the minimum by 0.598 Å RMSD (largest phenyl/H displacements 1.2–1.9 Å). It is
not a valid DFT energy reference. When that same deposited conformation is relaxed with
GFN2-xTB it keeps **same-sense** torsions (+77.05°, +77.06°) at −222.59794 Eh, 1.5 kJ mol⁻¹
above the best same-handed xTB conformer; the 0.01° difference between the two ligands after
relaxation is far inside numerical noise. Its energy alone does not prove the assignment —
the opposite-sense xTB family is broader (10.0 kJ mol⁻¹) and its window overlaps this energy —
so the assignment rests on the *conserved torsion signs*, i.e. relaxation of the observed
arrangement does not cross over to the other handedness.

## 7. Salt environment (separate structural context, not part of the anion comparison)

* **Hydrogen bonding:** the diethylammonium N–H1 proton forms a short, nearly linear
  hydrogen bond to a **terminal** chloride, H···Cl = 2.418 Å, N···Cl = 3.209 Å,
  N–H···Cl = 161.4°. Two weaker, strongly bent contacts to a **bridging** chloride follow
  (2.797/2.839 Å, 114.3°/110.8°). The closest cation···anion approach overall is 2.349 Å,
  identified as ethyl H38A···phenyl H33 — a close H···H contact, not a hydrogen bond.
* **Packing:** the shortest inter-anion contact between two distinct molecules is H···H at
  2.30 Å (H36···H4); X-ray H positions carry large uncertainty, so this is a qualitative
  indicator of tight packing only.
* **Scope:** only anion and cation coordinates are present in the deposited file; the four
  C₄H₁₀O solvent molecules of the reported crystal formula have no coordinates, so no solvent
  was modelled and none was invented. No counterion quantum calculation was performed, so the
  salt contacts are described geometrically and are not converted into an energy.

The molecular conclusion (same-handed preference) refers to the isolated anion in the ideal-gas
standard state plus an implicit-solvent check; transferring it to the salt assumes that the
lattice and the ammonium hydrogen bonds do not reverse a 6.3 RT intramolecular preference.
The calculations do not test that assumption quantitatively.

## 8. Failed attempts and unresolved questions

* Three early analysis jobs failed on scripting/identity issues and were redone
  (`job_887a87b8…`, `job_e978dbeff…`, `job_416147a3…` — a missing CIF key and a
  torsion-detection bug), and two more on output-naming / a ligand-mapping bug
  (`job_7afc0fdb…`, `job_9e7ca476…` fixed in the next submission). `job_cbde141b…` failed on
  an unguarded index error and was rerun with per-structure error capture. They are preserved.
* Both r2SCAN-3c `Opt Freq` jobs were killed by the 50 GB job memory limit **after** the
  geometry optimization had converged and during the analytic-Hessian step
  (`job_6dd0d3d0…`, `job_fbd98136…`, exit −9, "Process group exceeded the 50000 MB job memory
  limit"). They were not treated as failures of the science: the converged geometries were
  recovered from the job outputs and the frequencies were recomputed as separate `Freq`-only
  jobs with a 100 GB allocation (`job_9e864bde…`, `job_f3be0b37…`). The final Hessians belong
  to exactly those geometries (taken from the collected `optfreq_*.xyz`).
* Conformer coverage is deliberately not exhaustive (task scope). One conformer per family
  was carried to full thermochemistry; the single-point screen shows the opposite family's
  window is small (3.7 kJ mol⁻¹) but the same family's is 10.1 kJ mol⁻¹, so a lower same-handed
  minimum may exist and the quoted 15.5 kJ mol⁻¹ is best read as a representative-state value
  with an uncertainty of a few kJ mol⁻¹.
* Not computed: barriers/interconversion rates, absolute solution populations, ligand exchange,
  catalytic performance, crystal-packing energies — all outside the stated scope.

## 9. Resource use

All calculations ran as managed jobs (20 native ORCA/xTB jobs, 29 programmable analyses,
6 predefined xTB `optimize_geometry` actions), 55 jobs in total: about **26.6 h of summed job
wall time** and **≈438 core-hours** of CPU, at most 24 cores and 100 GB requested for a single
job — well inside the 48-core / 200 GB task budget. The dominant costs were the two killed
`OptFreq` runs (7.0 h and 5.2 h) and the two Freq-only replacements (4.8 h and 5.3 h); the
r2SCAN-3c single points took 0.55–0.65 ks each (0.8 ks with SMD), the six xTB optimizations
3.6 ks in total, and all programmable analyses together 1.5 ks.
One B97-3c pilot (3.8 ks) was paid for and then discarded (see Section 4).

## 10. Files

Evidence is kept where it was produced. Key paths (workspace-relative):

* CIF expansion: `outputs/cif/cif_anion_complete.xyz`, `outputs/cif/cif_expansion_analysis.json`,
  `outputs/analysis/geometry_validation.json`
* Candidates / screening: `outputs/candidates/candidate_metadata.json`,
  `outputs/relaxed_start/`, `outputs/xtb_opt/`, `outputs/analysis/xtb_screen_analysis.json`,
  `outputs/analysis/r2scan3c_single_point_energies.json`, `outputs/meso/`
* DFT minima: `outputs/relaxed_orca/S1_orca_opt.xyz`, `outputs/relaxed_orca/O0_xtbstart_orca_opt.xyz`
* Thermochemistry: `outputs/analysis/thermochemistry_298K.json`,
  `outputs/analysis/final_consolidated.json`, job logs
  `outputs/execution_jobs/job_9e864bdef34e4171b7d459e0e6f87dda/stdout.log` (S1) and
  `outputs/execution_jobs/job_f3be0b3797674536b45b16861230170f/stdout.log` (O0)
* Structure analysis: `outputs/analysis/crowding_analysis_dft.json`,
  `outputs/analysis/chirality_analysis.json`,
  `outputs/analysis/geometry_validation_dft_minima.json`,
  `outputs/analysis/geometry_comparison_CIF_vs_DFT.json`
* Salt: `outputs/analysis/salt_environment_final.json`,
  `outputs/analysis/closest_pair_identification.json`,
  `outputs/analysis/crystal_relaxed_handedness.json`
* Inputs authored: `code/orca/freq_S1.inp`, `code/orca/freq_O0.inp`,
  `code/orca/sp_smd_dcm_S1.inp`, `code/orca/sp_smd_dcm_O0.inp`,
  `code/orca/sp_crystal_geom.inp`; run notes in `code/orca_notes.md`