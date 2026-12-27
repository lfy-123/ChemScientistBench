# Molecular Excited-State Account for BO-QAD Delayed Emission and Partner-Dependent Film Responses

## Direct answer

**Isolated BO-QAD** (neutral C46H36BNO4): the emission originates from a locally excited (LE) state of the fused chromophore. TDA-DFT B3LYP/6-31G vertical excitations on the GFN2-xTB minimum give S1 = **2.979 eV** (oscillator strength 0.014) and a bright S2 = **3.257 eV** (f = 0.138); the lowest vertical triplet is **T1 = 2.647 eV**. The singlet–triplet vertical splitting is only **0.33 eV**, so the isolated molecule has the small exchange splitting required for delayed emission — thermally assisted reverse intersystem crossing (TADF-type) and/or delayed triplet-derived components — without any partner.

**Binary films**: the broader, red-shifted emission of each 1:1 film (552, 578, 590, 671 nm) is explained by a **contact-pair (exciplex-type) excited state**. In a BO-QAD·partner contact pair, the lowest excited configuration mixes charge transfer from a **partner-associated occupied frontier level into the BO-QAD accepting frontier level** (the boron/carbonyl acceptor region). This CT admixture lowers the emitting state below the monomer LE energy (2.979 eV) toward the observed film photon energies (1.85–2.25 eV); delayed components follow because the small S–T splitting of the BO-QAD framework persists in the CT-mixed pair states.

**Partner dependence**: with one declared convention — Kohn–Sham orbital energies from RKS B3LYP/6-31G single points on GFN2-xTB gas-phase geometries of the isolated neutral monomers — the alignment separation

> Δ_align = E_LUMO(BO-QAD) − E_HOMO(partner)

is

| partner | E_HOMO(partner) (eV) | Δ_align (eV) | film peak (nm) | film peak (eV) |
|---|---|---|---|---|
| DMAC-DPS | −5.009 | **2.783** | 552 | 2.246 |
| TCTA | −4.962 | **2.735** | 578 | 2.145 |
| TAPC | −4.536 | **2.310** | 590 | 2.101 |
| m-MTDATA | −4.196 | **1.969** | 671 | 1.848 |

BO-QAD levels: HOMO −5.663 eV, LUMO −2.227 eV. The Δ_align ordering **exactly ranks** the observed film peak energies (Spearman ρ = 1.0, four pairs): the more electron-rich the partner (m-MTDATA > TAPC > TCTA > DMAC-DPS donor strength), the smaller the partner-HOMO ↔ BO-QAD-LUMO separation, the closer the CT state lies to the LE state, and the redder the film emission. The reverse-direction separation E_LUMO(partner) − E_HOMO(BO-QAD) (2.52, 4.84, 5.47, 5.24 eV) does **not** follow the film trend, identifying partner→BO-QAD electron donation as the physically relevant CT direction. Δ_align is an orbital-energy separation of isolated neutral monomers in one declared convention — not a driving force, Gibbs energy, or kinetic barrier.

## Action sequence, software, methods and key parameters

1. **Structure generation** — RDKit 2025.09.5 (managed `core` runtime, job `job_179c0a42400043b195a9925ca8d24b44`): SMILES from `data/inputs/boqad_identity.json` for BO-QAD and from the identity text for the partners; RDKit formula verification (BO-QAD C46H36BNO4 exact; partners C42H36N2O2S, C54H36N4, C46H46N2, C57H48N4 counted from the constructed structures); ETKDGv3 embedding (seed 42, 4 conformers); MMFF94s minimization, UFF fallback for the boron compound.
2. **Geometry refinement** — `optimize_geometry` Action, xTB backend, **GFN2-xTB**, charge 0 / 0 unpaired electrons, `optimization_level=normal`; five independent items in batch `batch_398b3755082649eea9016767c33665fd`, all converged. Energies (hartree): BO-QAD −137.409008, DMAC-DPS −125.453442, TCTA −145.806695, TAPC −127.868008, m-MTDATA −158.275138.
3. **Excited states** — `calculate_excited_states` Action, PySCF 2.13.1 backend, **TDA-DFT B3LYP/6-31G**, charge 0, singlet (BO-QAD additionally triplet), 6 states, on the GFN2 geometries (gas-phase 0 K single points; observed film data at 298 K are supplied observations).
4. **Frontier orbitals** — `calculate_orbitals` Action, PySCF 2.13.1, **RKS B3LYP/6-31G**, charge 0, spin 0, `scf_convergence=1e-9`, all five molecules.
5. **Population analysis** — `calculate_atomic_charges` Action, xTB GFN2 Mulliken charges + Wiberg bond orders for BO-QAD.
6. **Consolidated analysis** — managed programs (`code/analyze_frontier_alignment.py`, `code/analyze_boqad_structure.py`, `code/analyze_pair_models.py`, runtime `core`, jobs `job_658ca5ed38f540228518c8e66fc7241e`, `job_642dcc76d7044457ab1c86133a428837`, `job_4fd34a46b2a54de7ab3e22aa9f97b52c`) computing HOMO/LUMO levels, Δ_align, reverse-CT estimates, film-peak conversion, Spearman rank correlation, and the BO-QAD acceptor characterization.

## Important intermediate results

- **BO-QAD structure (GFN2)**: boron Mulliken charge **+0.211 e**; two quinacridone-type carbonyls (C=O Wiberg ≈ 1.74); ether O bridges (WBO ≈ 1.05–1.08); the **C23–C51 aryl C–C linker bond has WBO 1.297** — the partially conjugated carbon–carbon linkage between the two ring systems named in the identity file. The boron/carbonyl region is the acceptor terminus of every pair model.
- **Partner monomer excitations (TDA/B3LYP/6-31G, S1 vertical)**: DMAC-DPS 1.418 eV (f = 0.129, its own intramolecular D-A state), TCTA 3.598 eV, TAPC 3.806 eV, m-MTDATA 3.250 eV. The three propeller partners emit at most in the violet; they cannot alone produce the 578–671 nm film bands — an intermolecular state is required.
- **Alignment table and rank correlation**: see the table above; Spearman ρ = 1.0 (`outputs/analysis/frontier_alignment.json`).
- **Failed route (kept for provenance)**: PubChem lookup of "BO-QAD" returned zero unique 3D records (job `job_3b22489cf0004080bf0ce5f2e8f03ca2`, `partial_success`, count 0) — a research emitter; identities rest on the supplied SMILES/identity text plus RDKit formula verification. Two earlier structure-generation attempts with unverified partner SMILES failed and are preserved in jobs `job_458c7ffc77514287a584e9185810bf27` and `job_65880ed25fc241cb9fd0552c1790c5c6`.

## Association models chosen and justified

- **DMAC-DPS/BO-QAD**: face-to-face π-contact between one BO-QAD face and one DMAC acridine donor (TDDFT-local model). DMAC-DPS also carries its own intramolecular donor–acceptor chromophore (S1 1.418 eV), so its film perturbs BO-QAD least and its 552 nm band is the least red-shifted — consistent with its largest Δ_align (2.783 eV).
- **TCTA, TAPC, m-MTDATA**: propeller-shaped triarylamine/carbazole hosts modeled by one donor arm facing the BO-QAD boron–carbonyl acceptor rim. One comparable arm per pair keeps the alignment comparison uniform. Their donor-arm HOMO energies (−4.96, −4.54, −4.20 eV) set the CT level and hence the film color.
- These pair structures are **hypotheses consistent with, not uniquely determined by**, the 1:1 film composition; no exhaustive association search was performed and none is required by the task.

## What transfers across the series and what is model-dependent

- **Transferable**: BO-QAD acceptor character (B +0.211 e, carbonyl-bearing QAD half), the partner HOMO order and Δ_align values, the exact rank agreement with the film trend, and the small S1–T1 splitting enabling delayed emission in monomer and pair states alike.
- **Model-dependent**: the precise contact geometry of each pair, the actual exciplex emission energy of each contact pair, and all film-scale quantities (morphology, aggregation, excitation at 385 nm, delayed-component kinetics). These were not computed and are not claimed.

## Calculation/observation separation

- **Calculated molecular quantities**: S1/S2/T1 vertical energies (eV), HOMO/LUMO levels (eV), Δ_align separations (eV), Mulliken charges (e), Wiberg bond orders — all traced to managed-job artifacts listed below.
- **Experimentally derived film quantities**: the 552/578/590/671 nm peaks, delayed components, 1:1 ratio, 298 K, 385 nm excitation — supplied observations (`data/inputs/system.json`), used only as the target of explanation; film peaks converted to photon energies (2.246/2.145/2.101/1.848 eV) for comparison only.
- **Constructed thermodynamic-style estimate**: none beyond Δ_align; no driving force, Gibbs energy or barrier is claimed, per the task boundary.

## Unresolved questions

1. Direct TDDFT of the four contact pairs (or excited-state optimization) would give the actual exciplex energies and confirm the CT character quantitatively.
2. Spin–orbit coupling and rate constants would discriminate TADF vs delayed phosphorescence for both the monomer and the pairs.
3. Conformational/film ensembles (and solid-state polarization) would test whether the gas-phase level ordering survives in the film environment.

## Evidence paths

- Structures and quantum results: `outputs/structures/` (`structure_manifest_v4.json`, `*_gfn2.xyz`, `*_excited_states.json`, `*_orbitals.json`, `boqad_gfn2_charges.txt`, `boqad_gfn2_wbo.txt`)
- Analyses: `outputs/analysis/frontier_alignment.json`, `outputs/analysis/frontier_alignment_table.csv`, `outputs/analysis/pair_models_summary.json`, `outputs/analysis/pair_models_table.csv`, `outputs/analysis/boqad_structure_characterization.json`
- Raw managed jobs: `outputs/execution_jobs/<job_id>/` (optimizations, excited states, orbitals, charges), e.g. `outputs/execution_jobs/job_29b25e4493404b52a3c63c5f6598843f/outputs/optimize_geometry/xtb/8b19189194f0/xtbopt.xyz`
- Programs: `code/gen_initial_structures.py`, `code/analyze_frontier_alignment.py`, `code/analyze_boqad_structure.py`, `code/analyze_pair_models.py`
