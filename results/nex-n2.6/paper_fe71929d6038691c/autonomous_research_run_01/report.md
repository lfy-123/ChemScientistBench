# Ligand-handedness arrangements of [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ at 298 K

## 1. Direct answer

For the intact monoanionic complex **[{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻** (two unsubstituted BIPHEP ligands, total charge −1), the three possible ligand-handedness arrangements — homochiral **(R,R)**, its enantiomer **(S,S)**, and the meso **(R,S)** pair — are **not thermodynamically equivalent**.

At **298.15 K**, for the isolated anion:

| quantity | value |
|---|---|
| ΔE(electronic, PBE0-D3BJ/def2-TZVPP) meso − homochiral | **+16.14 kJ/mol** |
| ΔE(electronic, B3LYP-D3BJ/def2-TZVPP) meso − homochiral | **+14.80 kJ/mol** |
| thermal (G) correction difference, def2-SVP frequencies | +0.74 kJ/mol |
| **ΔG(298 K), meso − homochiral** | **+16.88 kJ/mol (+4.03 kcal/mol)** |
| Boltzmann population, homochiral arrangements ((R,R)+(S,S)) | **99.94 %** |
| Boltzmann population, meso (R,S) | **0.056 %** |
| homochiral : meso ratio | ≈ **1800 : 1** |

The **homochiral arrangement is strongly preferentially populated**; both of its enantiomeric forms are exactly isoenergetic in an achiral environment, so the material is expected to be a racemic mixture of (R,R) and (S,S) anions with a negligible (<0.1 %) meso fraction. This matches the supplied salt: its crystallographically observed anion sits on a 2-fold axis with **both BIPHEP ligands sharing the same axial sense** (homochiral; assigned (S,S) with the convention used here), inside a centrosymmetric (racemic) C 2/c crystal.

## 2. Models, software and action sequence

**Chemical model.** The target is the bare molecular anion C₇₂H₅₆Cl₅P₄Ru₂⁻ (charge −1, closed-shell singlet; low-spin d⁶ Ru(II)–Ru(II)), in the gas phase at 298.15 K, 1 bar standard state, with rigid-rotor/harmonic-oscillator (RRHO) thermochemistry. The diethylammonium counterion, crystal packing and the four unlocated crystallographic ether molecules are excluded from the thermodynamic comparison (their role is discussed qualitatively in §6). Composition and the face-sharing bioctahedral Ru₂(μ-Cl)₃ coordination framework are preserved in every candidate.

**Sequence of managed calculations** (all jobs are recorded under `outputs/execution_jobs/<job_id>/`; every numerical claim below traces to these logs/outputs):

1. **Crystal recovery** — `code/build_candidates.py` (managed analysis, runtime `core`): parsed `data/inputs/crystal_structures/structure_03.cif`, applied the 8 C 2/c symmetry operations, deduplicated 624 sites, separated 4 anions + 4 cations by periodic connectivity, unwrapped each molecule into contiguous coordinates, perceived the biphenyl units, assigned axial chirality, located the crystallographic C₂ axis, and detected N–H···Cl hydrogen bonds. → `crystal_analysis.json`, `anion_homo_crystal.xyz`, `anion_meso.xyz`, `anion_meso_flip.xyz`, `cation_crystal.xyz`.
2. **Meso construction & screening** — mirror/RuP₂-flip constructions of the meso arrangement; GFN2-xTB (xTB 6.7.1 via the `tblite` backend, managed `optimize_geometry` Actions, charge −1) pre-optimizations; a dedicated diagnosis job (`code/diagnose_build_meso.py`) that quantified the clashes and C–H rupture of the failed attempts and produced the final viable meso start (`anion_meso_flipH.xyz`).
3. **DFT geometry optimizations** — ORCA 6.1.1 native jobs: **PBE0-D3BJ/def2-SVP** (def2-ECP on Ru), RIJCOSX, TightSCF, charge −1, singlet, 24 cores.
4. **Harmonic frequencies** — ORCA 6.1.1: same level, **AnFreq** (analytic Hessian), 6 cores with 110 GB job memory (see §5 for the memory incident that forced the two-stage split).
5. **Refined single points** — ORCA 6.1.1: **PBE0-D3BJ/def2-TZVPP** and **B3LYP-D3BJ/def2-TZVPP**, RIJCOSX, TightSCF, 8 cores, on the def2-SVP geometries.
6. **Thermochemical comparison** — `code/final_analysis.py` (managed analysis): parses the six ORCA logs, builds ΔG(298 K) and the Boltzmann populations. → `final_thermo.json`.

**Key parameters.** PBE0 (and B3LYP) with Grimme D3(BJ) dispersion; def2-SVP for optimization/frequencies, def2-TZVPP for single points; def2-ECP for Ru; RIJCOSX; TightSCF (max 300 SCF cycles); geometry convergence to ORCA defaults (max 200 steps); 298.15 K.

## 3. What the crystal structure shows (experimental evidence)

* The asymmetric unit (79 sites) expands to 4 intact anions (Ru₂Cl₅P₄C₇₂H₅₆, 139 atoms each) + 4 diethylammonium cations; the 4 ether molecules in the chemical formula have **no resolved coordinates** and were not invented.
* Each anion sits on a crystallographic 2-fold axis through the axial bridging chloride Cl1 and the Ru···Ru midpoint. The 180°-rotation superposition rmsd is **0.000 Å** — the anion is exactly C₂-symmetric, so its two BIPHEP ligands have the **same axial sense** (homochiral; both assigned S with the convention of this work; biphenyl torsion +72.78°, inter-ring angle 67.5°).
* Bonding metrics (183 K): Ru–Ru 3.32 Å; Ru–P 2.270/2.276 Å; Ru–Cl bridging 2.406 Å (Cl1) and 2.470/2.534 Å (Cl4 pair); Ru–Cl terminal 2.414 Å; P–Ru–P bite 94.8°; Ru–Cl–Ru 87.2°/83.1°.
* The diethylammonium cation donates N–H···Cl hydrogen bonds to **terminal** chlorides (H···Cl 2.418 Å, 161.4°; a second, weaker contact 2.797 Å, 114.3°).
* Because C 2/c is centrosymmetric, the crystal contains equal numbers of the (S,S) anion and its inversion-generated (R,R) enantiomer → **racemic sample of homochiral anions**.

Artifacts: `outputs/execution_jobs/job_4fd36c823c2b469d85904adab8de22b2/outputs/results/crystal_analysis.json` and the extracted XYZ files in the same job's `outputs/structures/`.

## 4. DFT results: both arrangements are real minima, but the homochiral one is preferred

Optimized at PBE0-D3BJ/def2-SVP (both verified intact: 3 bridging + 2 terminal chlorides, Ru–P 2.25–2.29 Å, no C–H rupture):

| descriptor | homochiral (S,S)/(R,R) | meso (R,S) |
|---|---|---|
| E(PBE0-D3BJ/def2-SVP), Eh | −6626.743882 | −6626.737672 |
| imaginary frequencies (417 modes) | 0 | 0 |
| biphenyl torsions | +63.1° / +63.1° | +69.8° (S) / −67.7° (R) |
| shortest inter-ligand H···H | 2.336 Å | 2.179 Å |
| Ru···Ru | 3.271 Å | 3.318 Å |

Refined electronic energies (single points on the def2-SVP geometries):

* PBE0-D3BJ/def2-TZVPP: homo −6630.920488620592 Eh, meso −6630.914342923819 Eh → **ΔE = +16.14 kJ/mol**
* B3LYP-D3BJ/def2-TZVPP: homo −6633.478815498322 Eh, meso −6633.473179472913 Eh → **ΔE = +14.80 kJ/mol**
* D3 dispersion part of the difference: **−7.96 kJ/mol** (the more compressed meso gains extra dispersion), i.e. the dispersion-free difference is ≈ +24.1 kJ/mol — the preference is steric and only partially offset by dispersion.

**Gibbs energy at 298.15 K** (the “reaction” compared is the meso isomer relative to the homochiral isomer; arithmetic shown explicitly):

```
ΔG(298 K) = [E_TZVPP(meso) − E_TZVPP(homo)] + [G_corr,SVP(meso) − G_corr,SVP(homo)]
          = (−6630.914342923819 + 6630.920488620592) Eh × 2625.5 kJ/mol/Eh
          + (0.9843110650654125 − 0.9840291819464255) Eh × 2625.5 kJ/mol/Eh
          = 16.14 kJ/mol + 0.74 kJ/mol
          = +16.88 kJ/mol  (= +4.03 kcal/mol)
```

Boltzmann distribution over the three arrangements at 298.15 K (the homochiral arrangement comprises the two isoenergetic enantiomers (R,R) and (S,S) — statistical weight 2; the meso arrangement is a single achiral state — weight 1):

```
w(meso)/w(homo per enantiomer) = exp(−16.88 / (8.314462618e-3 × 298.15)) = 1.1 × 10⁻³
x(meso)      = 0.0011 / (2 + 0.0011) = 0.056 %
x((R,R)+(S,S)) = 99.94 %     (each enantiomer ≈ 49.97 %)
```

Full numbers: `outputs/execution_jobs/job_aeb09ca66ada45448f6925969a119ab6/outputs/results/final_thermo.json`.

## 5. Molecular-level explanation and the failed routes (kept for the record)

* **Why the homochiral pair wins:** with the same axial sense, the two BIPHEP ligands are related by the C₂ operation and interleave diagonally around the Ru₂(μ-Cl)₃ core; their closest inter-ligand contact in the optimized structure is a comfortable 2.34 Å H···H distance. With opposite axial senses, the second ligand is the mirror image of the first across the plane perpendicular to the Ru–Ru axis, and ligand atoms lying near that plane collide head-on with their own images. Constructed meso models show closest contacts of **0.17–0.61 Å** — physically impossible — and even after relaxation the meso keeps the shorter closest H···H contact (2.18 Å), a longer Ru···Ru distance and a more stretched bridging-chloride set. The strain is partially paid back by dispersion (−8.0 kJ/mol) but ~16–17 kJ/mol of net preference remains.
* **Failed attempts (preserved):** the first meso routes (σ-mirror of the crystal anion, and a flip built directly at the crystal geometry) were so strained that both xTB and DFT relaxation escaped the clash by **rupturing two C–H bonds and forming an H–H unit** (in the DFT structure, H39/H110 sit 3.66/2.95 Å from the nearest carbon). Such structures are not the intended intact anion and were discarded; a targeted diagnosis job (`meso_diagnosis.json`) documents the rupture. A valid meso minimum was finally obtained by rebuilding the second ligand from the *relaxed* homochiral structure (RuP₂-plane flip) and pre-relaxing with GFN2-xTB before DFT.
* **Operational note:** combining `Opt` + `AnFreq` in one 24-core ORCA job for this 139-atom/≈1480-function system converged the geometry but the Hessian stage exceeded the 80 GB process-group memory cap (ORCA's SHARK/CP-SCF Hessian buffers scale well beyond `%maxcore` per process). Frequencies were therefore computed in standalone 6-core/110 GB jobs (both completed normally, 417 modes, no imaginary frequencies). The failed job directories (`job_4359820b…`, `job_d1ad6940…`) and the cancelled duplicate (`job_578eeea1…`) are preserved.

## 6. Relation to the supplied salt structure

* **Intramolecular relative handedness:** each crystallographically observed anion carries two ligands of the *same* axial sense (C₂-symmetric, homochiral) — precisely the arrangement computed to be the thermodynamic minimum. The relaxed isolated anion reproduces the experimental structure closely (e.g. Ru–Ru 3.27 Å vs 3.32 Å observed; Ru–P 2.25–2.26 Å vs 2.27–2.28 Å; the biphenyl twist relaxes from 72.8° in the packed crystal to 63.1° in isolation, reflecting the absence of packing forces).
* **Enantiomeric composition of the sample:** the space group is centrosymmetric, so the crystal is a **racemic compound** — equal amounts of the (S,S) and (R,R) anions. Racemic composition and homochiral intramolecular handedness are independent statements; the computation adds that the *meso* diastereomer, the only other intramolecular possibility, is ~4 kcal/mol higher and essentially absent at 298 K.
* **Salt environment:** the diethylammonium cation binds the anion through N–H···Cl hydrogen bonds to terminal chlorides (2.418 Å, 161°) and the lattice contains four additional (unlocated) ether molecules. These interactions were deliberately excluded from the thermodynamic model; because the computed preference is an intramolecular steric effect of ~17 kJ/mol, the counterion and packing are unlikely to reverse it, but the exact population in the solid or in solution is not claimed.

## 7. Uncertainties and unresolved questions

* Estimated uncertainty on ΔG is a few kJ/mol: SVP→TZVPP moves the electronic difference by only 0.2 kJ/mol, the two functionals differ by 1.4 kJ/mol, and the thermal-correction difference is 0.74 kJ/mol. The qualitative conclusion (homochiral strongly preferred; meso < 0.1 % at 298 K) is robust.
* One relaxed conformer per arrangement was characterized (the crystal-derived homochiral conformer and the lowest meso conformer found). P-phenyl rotations and other torsional substates were not exhaustively searched; additional conformers would most likely narrow, not reverse, a 17 kJ/mol gap.
* Absolute R/S labels follow the CIP convention implemented here (clockwise near→far rotation of the P-bearing carbons = R), verified for internal consistency (mirror ↔ opposite descriptor, crystallographic C₂ ↔ identical descriptors); the homochiral/meso classification and all energetics are convention-independent.
* Interconversion barriers between the arrangements (ligand "flip" pathways) and catalytic consequences are outside the scope and were not computed.

## 8. Artifact index

All paths are workspace-relative; ORCA inputs/outputs/logs remain in their job directories.

* Inputs: `data/inputs/system.json`, `data/inputs/crystal_structures/structure_03.cif`, `data/inputs/crystal_structures/index.json`
* Scripts: `code/build_candidates.py`, `code/diagnose_build_meso.py`, `code/check_geometry.py`, `code/parse_and_analyze.py`, `code/final_analysis.py`, `code/orca_*.inp`
* Crystal analysis: `outputs/execution_jobs/job_4fd36c823c2b469d85904adab8de22b2/outputs/results/crystal_analysis.json` (+ extracted XYZ in `.../outputs/structures/`)
* Meso diagnosis: `outputs/execution_jobs/job_1d91e52daedc4822ae65abf46ab6b943/outputs/results/meso_diagnosis.json`
* xTB pre-optimizations: `outputs/execution_jobs/job_1d6d3838…`, `job_cb32d1f8…`, `job_f786fb7e…` (`outputs/optimize_geometry/xtb/*/xtbopt.xyz`)
* DFT optimizations: `outputs/execution_jobs/job_4359820b…` (homo), `job_d1ad6940…` (first meso route, failed), `job_813bbafa…` (meso, final)
* Frequencies: `outputs/execution_jobs/job_6c393a8f…` (homo), `job_e72bf32d…` (meso) — each with `stdout.log` and `input.hess`
* Single points: `outputs/execution_jobs/job_80750238…` (homo, TZVPP), `job_097fcb86…` (meso, TZVPP), `job_c1a4d2fc…` (homo, B3LYP), `job_57a97eeb…` (meso, B3LYP)
* Analyses: `outputs/execution_jobs/job_e991b93d…/outputs/results/dft_analysis.json`, `job_8523fde4…/outputs/results/check_dft_meso_flipH.json`, `job_bbb57b5c…/outputs/results/check_xtb_flipH.json`, `job_aeb09ca6…/outputs/results/final_thermo.json`
