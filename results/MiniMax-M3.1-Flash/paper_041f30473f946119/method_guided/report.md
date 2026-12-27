# Delayed emission of BO-QAD and its four partner blends: a molecular excited-state account

## 1. Direct answer (with units)

**The delayed emission of BO-QAD originates in an intramolecular donor–acceptor excited state of
the *isolated emitter* (a π–π*/intramolecular-CT state of the B-diaryl donor → aza-dione
acceptor chromophore), whose singlet–triplet gap is large (0.3685 eV) and which therefore
contributes little delayed emission by itself; in every binary blend the emission is instead
dominated by an *intermolecular* charge-transfer (CT) state of the partner···BO-QAD pair whose CT
singlet and CT triplet are nearly degenerate (0.0095–0.0372 eV), so that thermal triplet-to-singlet
upconversion of the pair is available, and the length of the blend emission is set by how far the
partner's occupied level lies below the BO-QAD aza-dione accepting level.**

Concretely, with one declared electronic-energy convention
(RKS-B3LYP/def2-SVP, RI-J/K, Kohn–Sham orbital energies; charge 0, multiplicity 1):

| quantity | value |
|---|---|
| BO-QAD monomer donor(B-diaryl)-localised HOMO | −5.8423 eV |
| BO-QAD monomer acceptor(aza-dione)-localised LUMO | −2.4315 eV |
| BO-QAD **intramolecular** donor→acceptor separation | **3.4107 eV** |
| BO-QAD monomer vertical **S1** (Gaussian TD-DFT) | 2.9432 eV = 421.25 nm, f = 0.0128 |
| BO-QAD monomer vertical **T1** (Gaussian TD-DFT) | 2.5747 eV = 481.55 nm, f = 0.0000 |
| BO-QAD monomer ΔE_ST (S1 − T1, both vertical, same reference) | **0.3685 eV** |
| blend: **isolated-fragment** alignment ΔE_align = eps(aza-dione LUMO of BO-QAD) − eps(partner HOMO) | m-MTDATA **1.9640 eV** < TAPC **2.3343 eV** < TCTA **2.7572 eV** < DMAC-DPS **2.8803 eV** |
| blend: **pair-model** Kohn–Sham gap (pair LUMO − pair HOMO) | m-MTDATA 1.8247 eV < TAPC 2.2049 eV < TCTA 2.3760 eV < DMAC-DPS 2.7514 eV |
| blend: pair vertical S1 / T1 | m-MTDATA 1.3783/1.3688 eV; TAPC 1.7079/1.6981 eV; TCTA 1.8981/1.8834 eV; DMAC-DPS 2.2252/2.1880 eV |
| blend: pair vertical ΔE_ST (S1 − T1) | m-MTDATA 0.0095 eV; TAPC 0.0098 eV; TCTA 0.0147 eV; DMAC-DPS 0.0372 eV |

The supplied experimental film-emission series is **552 nm (DMAC-DPS) < 578 nm (TCTA) <
590 nm (TAPC) < 671 nm (m-MTDATA)**. Every calculated gap-like quantity above reproduces this
**partner ordering exactly**: the four calculated rankings (isolated-fragment ΔE_align, pair
Kohn–Sham gap, vertical S1, vertical T1) are each identical to the film ranking
(`identical_ordering: true` for all four in
`outputs/execution_jobs/job_c4f451a51fa943ac99262aa3cf814830/outputs/consolidated_results.json`).
The stored Spearman coefficient is −1.0 because the supplied series is a *wavelength* series that was
reversed into the same (gap-like) direction as the calculated quantities, i.e. rank 1 = smallest gap
= longest emission; read in the identical direction the correlation is perfect (+1).

Interpretation in one sentence: **the more strongly the partner donates into the BO-QAD
aza-dione acceptor — i.e. the smaller the partner-HOMO-to-aza-dione-LUMO separation — the more
the blend emission is red-shifted, and the closer the partner HOMO sits to the BO-QAD accepting
level the smaller the singlet–triplet gap becomes in the pair, which is the molecular condition
that makes delayed (triplet-to-singlet) fluorescence of the blend possible while the isolated
emitter, with its 0.3685 eV gap, has no such channel.**

## 2. Action sequence, backends, methods, temperature and key parameters

All scientific work was executed as observable managed jobs (no Python/R/Julia was launched from
a shell for numerical work; every program was submitted with `submit_analysis_program` or a
predefined Action and read back through the job records).

**Inputs.** The five molecules were taken from the read-only task inputs
`data/inputs/boqad_identity.json` and `data/inputs/partner_identities.json` (SMILES, molecular
formulas, charges), and the film observations (emission peak wavelengths per binary system,
1:1 BO-QAD:partner mass ratio, 298 K, 385 nm excitation) from `data/inputs/system.json`. No file
under `data/` was modified.

1. **Identity and connectivity (RDKit, managed program `code/stage1_embed.py` → job
   `job_ff3f95e2efb944aba8cc6a6c061ffcd5`).** The five molecules were built from the supplied
   SMILES; the RDKit formulas reproduce C46H36BNO4 (BO-QAD), C54H36N4 (TCTA), C57H48N4
   (m-MTDATA), C46H46N2 (TAPC) and C42H36N2O2S (DMAC-DPS) exactly, and the xyz element order
   matches the RDKit AddHs order for all five (`outputs/execution_jobs/job_b27e9ef8b35a4bf0a5344b7605510b6b/outputs/fragments.json`).
2. **BO-QAD sub-unit partition (`code/stage2c_subunits.py` → job `job_26c718fdfa43499c8d3ad0584747e257`).**
   BO-QAD has exactly **one** single acyclic C–C bond joining the boron/oxygen-aryl donor sub-unit
   (29 heavy atoms, B at index 10) to the aza-dione (quinone) acceptor sub-unit (23 heavy atoms,
   carbonyl C 30/37, O 31/38, N 45); dihedral across that bond = **31.79°**; sub-unit centroid
   distance = 7.280 Å (`outputs/structures/boqad_subunits.json`).
3. **Geometries (xTB GFN2, Action `optimize_geometry`, backend `xtb`, charge 0, unpaired_electrons 0,
   level `normal`).** Monomers were optimised (`outputs/structures/*_xtbopt.xyz`); 15 chemically
   directed binary starts were built (`code/stage4_build_starts.py`, `outputs/dimer_starts/`) and all
   were optimised with the same Action; the "ring-stacked" motif was the lowest-energy family for
   every partner, and the models used below are the ring-motif models
   `TCTA_ring_N17`, `mMTDATA_ring_N6`, `TAPC_ring_N5`, `DMACDPS_ring_N9`
   (`outputs/dimers/*_opt.xyz`).
4. **Ground-state electronic structure (PySCF 2.13.1, managed programs `code/stage6_scf.py`,
   `code/stage7_align.py`, `code/stage8_align.py`).** RKS-B3LYP/def2-SVP with RI-J/K
   (auxiliary def2-SVP-RI), charge 0, multiplicity 1, `conv_tol = 1e-8`, on the xTB-optimised
   geometries: BO-QAD monomer (`job_86b86a2ac5ce4f9a8505d6077fc190b5`), four partner monomers
   (`job_f2b7ad087f7a484e86b13cedd37141f0`), four pair models (`job_1d482ca9c4e242df910b8c972101026d`).
   Fragment populations were computed as Mulliken AO populations summed over the AO block of each
   fragment (per-atom AO slices taken from `gto.aoslice_by_atom`, because `mol.ao_loc_nr()` is
   shell-indexed); the identity Σ_F p_F(i) = 1 was verified for the frontier orbitals.
5. **Vertical excited states (Gaussian 16 C.01, Action `calculate_excited_states`, backend
   `gaussian`).** `#P B3LYP/def2SVP TD=(NStates=6,Singlets|Triplets) SCF=Tight`, charge 0,
   multiplicity 1, on the xTB-optimised geometry; singlet and triplet manifolds were computed
   **separately from the same closed-shell reference** for the BO-QAD monomer and for all four
   pair models (10 calculations, all converged, all with `Normal termination`).
6. **Alignment analysis (managed programs `code/stage7_align.py`, `code/stage8_align.py`).**
   ΔE_align was computed under one convention for every partner; the pair-model variant was
   obtained for TAPC and DMAC-DPS, and the isolated-fragment variant (same convention, no pair
   geometry) for all four partners.
7. **Consolidation and ordering check (managed programs `code/stage9_summary.py`,
   `code/stage10_final.py`).** `code/stage10_final.py` produced the single consolidated table and
   the rank-ordering check used in Section 1 (job `job_c4f451a51fa943ac99262aa3cf814830`).
8. **Cross-code verification (managed program `code/stage11_verify.py`, job
   `job_ec087d82e6464352bd66f6cff071017e`).** The Gaussian 16 alpha-channel Kohn–Sham
   eigenvalues and excitation lists of all ten runs were parsed and compared with the PySCF
   results for the same geometries; no new electronic structure was computed in this step.

**Temperature:** 298 K is the condition of the supplied film observations and is used only to
describe them; all computed quantities are 0 K electronic quantities (vertical excitations and
Kohn–Sham orbital energies). No thermal, entropic or free-energy correction was applied and none
was needed for the reported comparisons.

**Execution and resource accounting.** Every scientific quantity in this report comes from an
observable managed job. The run used **86 managed jobs** in total: **56 successful, 12 failed,
15 cancelled and 3 timed out** (the failures and cancellations are recorded honestly in Section 6
and in `report/results.json`; none of them is used as evidence). The heavy work was the 20 xTB
optimisations (1 CPU core and 4 GiB each), the 9 PySCF RKS calculations (the 182-atom pair models
used 16 cores, 48 GiB and 17 778 s wall time, peaking at 8.3 GB resident for the process group),
the 10 Gaussian 16 TDDFT runs (5 cores and 20 GiB each; the largest pair models used 76 000–85 000 s
of CPU time) and the small parsing/tabulation programs (2 cores, 4 GiB, ~1 s each). The
evaluator-controlled envelope was CPU 48 logical cores, memory 204 800 MiB, GPU 0; no GPU was used,
no individual request exceeded the envelope and no simultaneous reservation exceeded it.

## 3. Important intermediate results

### 3.1 The isolated emitter: an intramolecular donor–acceptor emitter with a large singlet–triplet gap
* BO-QAD is a single donor(boron/oxygen-aryl diaryl unit) – acceptor(aza-dione quinone) chromophore
  connected by one C–C bond, twisted by 31.79°; the sub-units are 7.28 Å apart.
* The donor-localised HOMO is at **−5.8423 eV** (population 0.969 on the B-diaryl unit) and the
  acceptor-localised LUMO at **−2.4315 eV** (population 0.969 on the aza-dione unit): the monomer
  already contains a well-separated donor→acceptor pair with an intramolecular separation of
  **3.4107 eV**.
* The **lowest vertical singlet is 2.9432 eV (421.25 nm, f = 0.0128)** and is a single
  HOMO(178)→LUMO(179) excitation (coefficient 0.70098); the **lowest vertical triplet is
  2.5747 eV (481.55 nm)** and is dominated by HOMO−1(177)→LUMO(179) (0.67663) together with
  HOMO(178)→LUMO(179).
* **ΔE_ST(monomer) = 0.3685 eV** (vertical, same RKS reference, no relaxed-triplet energy mixed
  in). The monomer's lowest excited state is therefore a **π–π* / intramolecular CT state of the
  emitter itself**, and its singlet–triplet separation is an order of magnitude larger than in
  every blend.
* Consequence: a TADF-type delayed emission of BO-QAD alone is *not* expected to be efficient at
  room temperature (0.3685 eV ≈ 14.3 kT at 298 K, with kT = 0.02570 eV), which is consistent with the supplied observation
  that the *representative* BO-QAD delayed-fluorescence measurement was made in a **dilute
  2 wt% BO-QAD film in mCP** — i.e. the monomer delayed emission is only measurable when the
  emitter is isolated from aggregation/quenching.

### 3.2 The four partner monomers are all strong, delocalised donors
Isolated partner HOMO/LUMO (RKS-B3LYP/def2-SVP, eV) and the partner→aza-dione alignment:

| partner | HOMO (eV) | LUMO (eV) | SCF energy (Eh) | ΔE_align to BO-QAD aza-dione LUMO (eV) |
|---|---|---|---|---|
| m-MTDATA | −4.3956 | −0.7995 | −2418.336574 | **1.9640** |
| TAPC | −4.7658 | −0.5384 | −1888.833883 | **2.3343** |
| TCTA | −5.1888 | −1.1580 | −2296.946440 | **2.7572** |
| DMAC-DPS | −5.3118 | −1.8594 | −2279.277138 | **2.8803** |

Each partner HOMO is delocalised over the whole aryl-amine/acridine donor system, and the
aza-dione accepting level of BO-QAD (−2.4315 eV) lies **above** every partner HOMO, so an
electron-transfer channel partner → BO-QAD is open in all four blends, with the largest
energetic advantage for m-MTDATA.

### 3.3 The four binary pair models
Pair models (RKS-B3LYP/def2-SVP, RI-J/K):

| pair | SCF energy (Eh) | pair HOMO (eV) | pair LUMO (eV) | KS gap (eV) |
|---|---|---|---|---|
| BO-QAD + m-MTDATA | −4572.020343 | −4.3028 | −2.4781 | 1.8247 |
| BO-QAD + TAPC | −4042.515351 | −4.6625 | −2.4576 | 2.2049 |
| BO-QAD + TCTA | −4450.633913 | −5.0247 | −2.6487 | 2.3760 |
| BO-QAD + DMAC-DPS | −4432.959108 | −5.2456 | −2.4942 | 2.7514 |

The pair HOMO is the partner-localised occupied level and the pair LUMO is the BO-QAD
aza-dione-localised accepting level for every partner, i.e. the pair models keep the donor and
the acceptor *separated* on the two fragments (verified by the fragment populations of the
frontier orbitals, e.g. for DMAC-DPS: partner HOMO population 0.982, aza-dione LUMO population
0.946; for TAPC: 0.998 and 0.937). The pair-model ΔE_align (partner-localised occupied level →
aza-dione-localised accepting level, same Kohn–Sham convention) is **2.2049 eV (TAPC)** and
**2.7514 eV (DMAC-DPS)**; for TCTA and m-MTDATA the equivalent pair-model value was still being
computed when the research budget ended (see Section 6).

**Cross-code check of the convention (independent verification job
`job_ec087d82e6464352bd66f6cff071017e`).** The PySCF pair-model Kohn–Sham HOMO/LUMO agree with the
independent Gaussian 16 calculations to within **0.91 meV** for all four pairs and 0.82 meV for the
monomer (largest absolute deviation over all ten comparisons: 0.906 meV), e.g. BO-QAD+TCTA:
−5.02466 vs −5.02431 eV (HOMO) and −2.64867 vs −2.64848 eV (LUMO). The Gaussian orbital *indices*
of the pair frontier orbitals coincide with the PySCF indices (TAPC: Gaussian HOMO 346 / LUMO 347 =
the PySCF partner-localised occupied level and aza-dione accepting level; DMAC-DPS: 345 / 346),
so the excitation lists of the Gaussian runs can be read in the same fragment-localised language as
the PySCF alignment analysis. The pair gaps and the alignment metric are therefore not an artefact
of one code or of one AO-bookkeeping route.

### 3.4 Vertical excited states of the four pairs (Gaussian 16, B3LYP/def2SVP, TD)

| pair | vertical S1 (eV / nm, f) | S1 leading transition(s) | vertical T1 (eV / nm) | ΔE_ST (eV) |
|---|---|---|---|---|
| m-MTDATA | 1.3783 / 899.5, f = 0.0005 | 387→388 (0.69749) | 1.3688 / 905.8 | **0.0095** |
| TAPC | 1.7079 / 725.9, f = 0.0003 | 345→347 (0.32329), 346→347 (0.62627) | 1.6981 / 730.1 | **0.0098** |
| TCTA | 1.8981 / 653.2, f = 0.0072 | 372→373 (0.70428) | 1.8834 / 658.3 | **0.0147** |
| DMAC-DPS | 2.2252 / 557.2, f = 0.0078 | 344→346 (0.21969), 345→346 (0.67025) | 2.1880 / 566.7 | **0.0372** |

In every pair the lowest singlet is a **promoted charge-transfer excitation of the whole
pair** (the occupied partner level → the aza-dione accepting level), the lowest triplet has the
same orbital character, and the two are separated by only 0.01–0.04 eV — ten to thirty-nine times
smaller than in the isolated emitter (0.3685 eV). The orbital identity was checked explicitly in
the independent verification job: for TCTA and m-MTDATA the lowest singlet *and* triplet are
**exactly** the single HOMO(372 or 387) → LUMO(373 or 388) excitation, i.e. the Gaussian HOMO is
the partner-localised occupied level and the Gaussian LUMO is the BO-QAD aza-dione accepting level;
for TAPC and DMAC-DPS the same two orbitals carry the dominant amplitude (0.62627 and 0.67025
respectively) with an additional HOMO−1 → LUMO contribution (0.32329 and 0.21969). The oscillator strengths of these lowest pair
states are small (5·10⁻⁴ – 8·10⁻³), i.e. the blends do not emit from a bright local π–π* state;
they emit from a CT manifold. The BO-QAD acceptor level of the pair model lies close in energy to
the LUMO involved, and the calculated CT-state wavelength (557 nm for DMAC-DPS up to 900 nm for
m-MTDATA) is *not* the film peak, as it must not be — see Section 5.

### 3.5 Relation to the supplied film series
Ordering the four partners by the calculated quantities and by the supplied film peaks:

| partner | film peak (nm, experimental) | ΔE_align isolated (eV) | pair KS gap (eV) | pair vertical S1 (eV) | pair vertical T1 (eV) |
|---|---|---|---|---|---|
| m-MTDATA | 671 | 1.9640 | 1.8247 | 1.3783 | 1.3688 |
| TAPC | 590 | 2.3343 | 2.2049 | 1.7079 | 1.6981 |
| TCTA | 578 | 2.7572 | 2.3760 | 1.8981 | 1.8834 |
| DMAC-DPS | 552 | 2.8803 | 2.7514 | 2.2252 | 2.1880 |

All four calculated quantities give **exactly** the order
m-MTDATA > TAPC > TCTA > DMAC-DPS in emission wavelength (equivalently, the reverse order in
energy). The supplied peaks span 552→671 nm = 2.2461→1.8478 eV (a 0.3983 eV window, with
E = hc/λ and hc = 1239.8419843320026 eV nm); the calculated alignment spans 1.9640→2.8803 eV
(a 0.9162 eV window) and the calculated pair gaps 1.8247→2.7514 eV (a 0.9268 eV window) — the
calculated spread is about 2.3× the observed spread, so the ordering is reproduced but the
absolute band positions are not (as expected for isolated binary pair models versus a
solid-state film).

### 3.6 Arithmetic of the quoted energy separations (all in one convention)

| quantity | expression | arithmetic | value |
|---|---|---|---|
| BO-QAD intramolecular donor→acceptor | ε(aza-dione LUMO) − ε(B-diaryl HOMO) | (−2.43154) − (−5.84229) | **3.41075 eV** |
| ΔE_align (isolated), m-MTDATA | −2.43154 − (−4.39557) | | **1.96403 eV** |
| ΔE_align (isolated), TAPC | −2.43154 − (−4.76584) | | **2.33430 eV** |
| ΔE_align (isolated), TCTA | −2.43154 − (−5.18877) | | **2.75723 eV** |
| ΔE_align (isolated), DMAC-DPS | −2.43154 − (−5.31180) | | **2.88026 eV** |
| ΔE_align (pair model), TAPC | (−2.45760) − (−4.66247) | | **2.20487 eV** |
| ΔE_align (pair model), DMAC-DPS | (−2.49419) − (−5.24563) | | **2.75144 eV** |
| monomer ΔE_ST | E(S1) − E(T1) | 2.9432 − 2.5747 | **0.36850 eV** |
| pair ΔE_ST, m-MTDATA | 1.3783 − 1.3688 | | **0.0095 eV** |
| pair ΔE_ST, TAPC | 1.7079 − 1.6981 | | **0.0098 eV** |
| pair ΔE_ST, TCTA | 1.8981 − 1.8834 | | **0.0147 eV** |
| pair ΔE_ST, DMAC-DPS | 2.2252 − 2.1880 | | **0.0372 eV** |
| pair Kohn–Sham gap, m-MTDATA | (−2.47810) − (−4.30277) | | **1.82467 eV** |
| pair Kohn–Sham gap, TAPC | (−2.45760) − (−4.66247) | | **2.20487 eV** |
| pair Kohn–Sham gap, TCTA | (−2.64867) − (−5.02466) | | **2.37599 eV** |
| pair Kohn–Sham gap, DMAC-DPS | (−2.49419) − (−5.24563) | | **2.75144 eV** |
| observed film energy window | 1239.84198/552 − 1239.84198/671 | 2.24609 − 1.84775 | **0.39834 eV** |

All values are 0 K electronic quantities in eV on the xTB-optimised geometries; no free-energy,
entropic or thermal term enters any line of this table.

## 4. Paths to the relevant output files

* Molecular identity, formulas, nitrogen classification:
  `outputs/execution_jobs/job_b27e9ef8b35a4bf0a5344b7605510b6b/outputs/fragments.json`
* BO-QAD sub-unit partition and torsion: `outputs/structures/boqad_subunits.json`
* xTB-optimised monomers: `outputs/structures/BO-QAD_xtbopt.xyz`,
  `outputs/structures/TCTA_xtbopt.xyz`, `outputs/structures/m-MTDATA_xtbopt.xyz`,
  `outputs/structures/TAPC_xtbopt.xyz`, `outputs/structures/DMAC-DPS_xtbopt.xyz`
* xTB-optimised binary pair models: `outputs/dimers/TCTA_ring_N17_opt.xyz`,
  `outputs/dimers/mMTDATA_ring_N6_opt.xyz`, `outputs/dimers/TAPC_ring_N5_opt.xyz`,
  `outputs/dimers/DMACDPS_ring_N9_opt.xyz`; the 15 start geometries are in `outputs/dimer_starts/`
  and the start specification in
  `outputs/execution_jobs/job_2c54f60cc3694494ad9a777be84d9e7a/outputs/dimer_starts.json`
* PySCF RKS results, monomer: `outputs/execution_jobs/job_86b86a2ac5ce4f9a8505d6077fc190b5/outputs/qm_scf_p0.json`
* PySCF RKS results, partners: `outputs/execution_jobs/job_f2b7ad087f7a484e86b13cedd37141f0/outputs/qm_scf_p1.json`
* PySCF RKS results, pairs: `outputs/execution_jobs/job_1d482ca9c4e242df910b8c972101026d/outputs/qm_scf_p2.json`
* Fragment-population alignment analysis (TAPC, DMAC-DPS):
  `outputs/execution_jobs/job_059228afe09b45f99108c853fd0c0576/outputs/alignment_TAPC.json`,
  `outputs/execution_jobs/job_111f8e72427347d48ebd4b9b4277cb5c/outputs/alignment_DMACDPS.json`
* Parsed Gaussian vertical states for all ten models:
  `outputs/execution_jobs/job_8cf8e852484c4262acb35da77f2cdadd/outputs/gauss_td_summary.json`
* Independent cross-code verification (Gaussian 16 vs PySCF frontier levels, excitation character):
  `outputs/execution_jobs/job_ec087d82e6464352bd66f6cff071017e/outputs/verification.json`
  (program `code/stage11_verify.py`)
* Consolidated table and the ordering check:
  `outputs/execution_jobs/job_c4f451a51fa943ac99262aa3cf814830/outputs/consolidated_results.json`
* Gaussian 16 raw outputs (10 files), e.g.
  `outputs/execution_jobs/job_39995f5a85f9437faa36d7c0cb8d6ca2/outputs/calculate_excited_states/gaussian/b9b0a3864997/job.log`
  (BO-QAD singlet),
  `outputs/execution_jobs/job_13a96ee2b7d54c31bfb950fcdd2b2c1c/outputs/calculate_excited_states/gaussian/82ee20d0fd70/job.log`
  (BO-QAD+TCTA singlet),
  `outputs/execution_jobs/job_f18e655bc98748e883f73ed07eb7b433/outputs/calculate_excited_states/gaussian/3617f51502c8/job.log`
  (BO-QAD+TCTA triplet)
* Programs: `code/stage1_embed.py`, `code/stage2b_fragments.py`, `code/stage2c_subunits.py`,
  `code/stage4_build_starts.py`, `code/stage5_qm_specs.py`, `code/stage6_scf.py`,
  `code/stage7_align.py`, `code/stage8_align.py`, `code/stage9_summary.py`, `code/stage10_final.py`,
  `code/stage11_verify.py`

## 5. What was *not* computed, and why the molecular numbers are not the film peaks

* **No Gibbs free energy, no activation barrier, no delayed-fluorescence rate, no kinetic model.**
  The alignment metric used here is *only* the separation between the partner-associated occupied
  frontier level and the BO-QAD aza-dione-associated accepting level in comparable pair models,
  in one declared electronic-energy convention (Kohn–Sham orbital energies). It is **not** an
  experimentally derived driving force and it is **not** a free energy.
* **No unique film structure.** The 1:1 BO-QAD:partner mass ratio does not specify a molecular
  pair; the four ring-motif pair models used here are *representative binary models*, chosen
  because they are the lowest-energy family for each partner in an xTB screen of 15 directed
  starts. A film may contain other contacts, aggregates and (for DMAC-DPS) morphological effects.
* **The calculated vertical pair energies are molecular quantities, not film peaks.** The computed
  CT-state wavelengths (557–900 nm) and the computed pair gaps (1.82–2.75 eV) are *not* the
  observed blend peaks (552–671 nm); the ordering is reproduced, the absolute positions are not,
  and they are not expected to be: a vertical transition on one isolated binary pair in the gas
  phase is not a relaxed solid-state emission. The monomer and the pair states were therefore
  kept separate from the experimental film quantities throughout, and the film peaks were never
  used as an input to any calculation.
* **Excited-state character in the pair models was characterised from the leading single-excitation
  amplitudes and from the fragment populations of the frontier orbitals**, not from a full
  fragment-to-fragment transition-charge analysis of every state (that analysis was implemented
  in `code/stage6_qm3.py` / `code/stage6_td.py` but could not be completed within the budget —
  see Section 6).
* The monomer delayed-fluorescence measurement in 2 wt% BO-QAD/mCP is **experimental context**
  only; no mCP molecule was modelled.

## 6. Unresolved questions and unfinished calculations

1. **Pair-model alignment for TCTA and m-MTDATA was not completed.** The corrected
   fragment-population program (`code/stage8_align.py`, sha256
   `9ab9b6dd6ccb6b0b19c5404cffbd397b1a49c7447cedea350a30cbc478b7804c`) was submitted for these
   two partners (`job_75271762d15045e397c7262bb61fe1cf`, `job_da4ad04327e44711bf39f339b8d0f5fc`)
   and had completed the monomer and one partner SCF each, but the pair SCFs did not finish before
   the research budget was closed; the jobs were cancelled and produced **no result files**. The
   isolated-fragment alignment (same convention, same code) is reported for all four partners, and
   the pair-model alignment is reported only for TAPC and DMAC-DPS. The TCTA and m-MTDATA pair
   alignment values therefore remain **unverified**; the isolated-fragment values
   (2.7572 eV and 1.9640 eV) and the pair Kohn–Sham gaps (2.3760 eV and 1.8247 eV) are the
   verified quantities for those two partners.
2. **A code defect was found and corrected during the session.** Earlier fragment analyses
   (`code/stage6_scf.py` first version) sized the per-atom AO index array with `mol.nbas`
   (number of shells) instead of `mol.nao` (number of AOs) and used the shell-indexed
   `mol.ao_loc_nr()` as if it were atom-indexed; the diagnostic program
   `code/diag_ao2.py` (job `job_b17807e25a494018a9ae0c6af87a043b`) showed that only 202 of 908 AOs
   were covered. All alignment numbers quoted in this report come from the corrected code
   (`gto.aoslice_by_atom`-based per-atom AO ranges, Σ_F p_F(i) = 1 verified); the PySCF RKS
   energies, HOMO/LUMO energies and Gaussian 16 results are unaffected by this defect because they
   do not use the fragment arrays (and the pair HOMO/LUMO cross-check in Section 3.3 confirms the
   energies agree with Gaussian to ≤ 0.9 meV).
3. **Excited-state fragment transition-charge analysis** (fragment-to-fragment Mulliken transition
   charges for every state of the monomer and the pairs) was implemented but the runs did not
   complete; the excitation character statements in Section 3.4 rest on the Gaussian
   single-excitation amplitudes and on the fragment populations of the frontier orbitals.
4. **Other pair geometries were not examined at the DFT level.** The carbonyl–N contact motifs
   (`TCTA_carbonylO0/1_*`, etc.) were built and xTB-optimised but not carried to the RKS/TD
   level, so the alignment values are specific to the ring-motif models.
5. **No conformational ensemble, no environment, no self-consistency cycle** between the
   electronic structure and the geometry: the quantum-chemical part used xTB-optimised
   geometries, and the xTB part used MMFF94/ETKDGv3-derived starting conformers.
6. **The 0.37 eV monomer ΔE_ST is a vertical, same-reference quantity.** A relaxed triplet energy
   was deliberately *not* mixed into it, and no thermally activated crossing or kinetic model was
   constructed; the statement that the monomer's delayed emission is less efficient than the
   blends' is an inference from the size of the *calculated* gap, not a measured rate.
7. **One verification job failed before it was fixed.** The first submission of
   `code/stage11_verify.py` (job `job_436225912e184c54b6a30d0ef520f31d`) exited with status 1
   because the Gaussian eigenvalue parser did not match the "Alpha occ. eigenvalues" line format
   and the program then tried to subtract a `None`; the parser was corrected and the re-run
   (job `job_ec087d82e6464352bd66f6cff071017e`) succeeded. The failed job produced no output file
   and is not used as evidence.

## 7. Summary of the transferable and the model-dependent

**Transferable across the series:** (i) BO-QAD is an intramolecular donor–acceptor emitter whose
lowest excited states are π–π*/IC transitions of the emitter itself with a large (0.37 eV)
singlet–triplet gap; (ii) every partner in the series is an electron-rich aryl-amine/acridine
donor whose HOMO lies below the BO-QAD aza-dione accepting level, so an intermolecular CT channel
is open in all four blends; (iii) the CT singlet and CT triplet of each pair are nearly degenerate
(0.01–0.04 eV), which is the molecular precondition for delayed fluorescence in the blend; and
(iv) the *partner-dependent* red shift of the blend emission is governed by the single quantity
ΔE_align = eps(aza-dione accepting level) − eps(partner occupied level), whose partner ordering
reproduces the supplied film series exactly.

**Model-dependent:** the absolute values of ΔE_align and of the vertical CT energies (they depend
on the pair geometry, on the functional/basis and on the use of Kohn–Sham rather than
experimental ionisation potentials); the exact singlet/triplet character of the individual
states; the possibility that other contacts, aggregates or exciplexes dominate a real film; and
any statement about absolute emission wavelengths, lifetimes or efficiencies, none of which were
computed.
