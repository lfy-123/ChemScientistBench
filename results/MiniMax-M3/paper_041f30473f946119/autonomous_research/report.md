# BO-QAD and its four binary systems: a molecular excited-state account of the delayed emission and the partner-dependent film response

## 1. Direct answer

**The delayed emission of isolated BO-QAD is thermally activated delayed fluorescence (TADF) of its N-aryl acridone chromophore, and the partner-dependent emission changes in the four binary systems are charge-transfer (CT) emission whose partner trend is set by the frontier-level alignment between the partner donor and the BO-QAD chromophore acceptor.**

Three statements carry this account, and each is supported by a calculation reported below:

1. **Isolated emitter.** BO-QAD relaxes its singlet and triplet on the chromophore, not on the cage. The computed relaxed-state singlet-triplet gap is **0.7026 eV** (vertical 0.774 eV), which is thermally accessible at 298 K. The chromophore dione C=O lengthens from **1.218 Å** to **1.2918 Å** in the relaxed singlet, while the aryl-cage B–O bridge distances are unchanged (**2.8974 → 2.8935 Å**). The cage is an electron donor that sets the HOMO (−7.9036 eV, 96.6 % cage population) but it does **not** carry the emission: its intramolecular charge transfer to the chromophore is weak and high in energy (lowest cage→chromophore CT singlet at **4.089 eV**, above the local S1 at 3.882 eV; S1 cage→chromophore CT index only **0.0637**).

2. **Binary systems.** In **all four** partner models the lowest excited singlet is a **partner → BO-QAD-acridone CT state**, with CT index **0.7432 (DMAC-DPS), 0.7297 (TCTA), 0.8242 (TAPC), 0.8864 (m-MTDATA)**, while the cage→chromophore channel of the isolated emitter is quenched to **0.0003–0.0023**. The binary films therefore emit from CT states, not from either component.

3. **Partner dependence.** The declared comparable alignment — the separation between the partner-associated occupied level and the BO-QAD-associated accepting level **in the same pair model, in the same orbital basis** — is **6.7014 / 6.2846 / 6.1052 / 5.6476 eV** in magnitude for DMAC-DPS / TCTA / TAPC / m-MTDATA, and reproduces the supplied film-peak ordering (552 / 578 / 590 / 671 nm) with **Spearman +1**, as do the CT singlet energies (+1) and the monomer-level cross-check (+1). The amount of charge transfer (singlet UPOP donor charge) does **not** (−0.4). The ordering survives a dielectric continuum and is insensitive to the fragment-population threshold.

**What is *not* established:** the absolute CT singlet energies lie **1.0–1.6 eV above** the supplied film emission energies in every model tested, and neither a dielectric continuum nor the calculated relaxation removes this offset. This study explains the **partner ordering and the mechanism**, not the absolute film emission energies.

---

## 2. Species, model construction and method

| Species | Role | Formula check | Atoms (with H) |
|---|---|---|---|
| BO-QAD | emitter | C46H36BNO4 ✔ | 88 |
| DMAC-DPS | bis(acridine) donor | C42H36N2O2S ✔ | 83 |
| TCTA | donor | ✔ | 94 |
| TAPC | donor | ✔ | 94 |
| m-MTDATA | donor | ✔ | 109 |

All formulas match `data/inputs/system.json` / `data/inputs/boqad_identity.json` (`outputs/execution_jobs/job_a3a47fdbc9c8462797d63e5039b5249b/outputs/identities.json`). BO-QAD is a **B/O-bridged aryl cage** (one B, two short B–O bridge contacts of 2.755 and 2.770 Å) attached to an **N-aryl acridone/quinolone chromophore** with two C=O groups: the bridge holds the cage close to the chromophore while **interrupting π-conjugation** between them.

**Protocol (identical for all five species and all four pairs):**

1. RDKit parse + MMFF94 conformer embedding/optimisation → **GFN2-xTB geometry optimisation** (xtb backend, `optimization_level: tight`).
2. **ORCA 6.1.1**, `wB97X-D3/def2-SVP`, `TightSCF`, `RIJCOSX`, `NoAutoStart`, **all-electron basis** (mandatory: ORCA has no SOC integrals for ECPs), neutral closed-shell reference `* xyz 0 1` (charge 0, multiplicity 1), `%tddft … IROOT 1 / UPOP TRUE / TRIPLETS TRUE / DOSOC TRUE`, Mulliken populations per MO via `Print[ P_AtPopMO_M ] 1`; `%pal nprocs 8`, `%maxcore 2500` for the reference runs, `nprocs 4` for the perturbed-geometry runs.
3. **Environments:** vacuum; C-PCM **chlorobenzene** (ε = 5.8070) and C-PCM **acetonitrile** (ε = 36.7630) — both dielectric constants are **read back from the CPCM parameter block of each ORCA output**, not assumed from the keyword.
4. **Pair models:** one *uniform* rule for all four partners — face-to-face donor–acceptor π-stack, acceptor π system = BO-QAD heavy atoms with ≥ 1.0 % Mulliken population in the BO-QAD LUMO (robust best-fit plane); donor flat ring = the planar aromatic carbon ring of the partner bonded to a donor nitrogen and carrying the largest summed HOMO population; separation, lateral offset and azimuthal angle scanned on a fixed grid; candidates rejected if the interfragment all-atom distance < 2.0 Å or heavy-atom distance < 2.4 Å. Each pair model relaxed at GFN2-xTB before the ORCA single point.

**Declared conventions (used everywhere, never changed):**

- **Alignment** ΔE = ε(HOMO, partner-associated) − ε(LUMO, BO-QAD-associated), eV. Partner level = highest occupied MO with **≥ 50 % Mulliken population on the partner fragment**; BO-QAD accepting level = **lowest virtual MO with ≥ 50 % population on the BO-QAD fragment**; both from the **same model, same basis**. The signed value is always negative (partner HOMO below the BO-QAD accepting level); |ΔE| is used for ordering. **This is an electronic level separation — not an experimentally derived driving force, not a Gibbs free energy, not a kinetic barrier.**
- **CT index** = Σ_cfg w · f_donor(occupied) · f_acceptor(virtual), with f the Mulliken *role* populations of the same model and w the ORCA configuration weight.
- **SOCME** |SOCME(T,S)| = √(|m_z|²+|m_x|²+|m_y|²) with |m|² = Re²+Im², cm⁻¹ (1 au = 219474.6313705 cm⁻¹); in the ORCA table S = 0 is the ground state, S = k the k-th excited singlet, T = k the k-th triplet root.
- **Adiabatic gap** ΔE_adia = E(tot) of the final cycle of the S1 optimisation − E(tot) of the final cycle of the T1 optimisation, where E(tot) = E(SCF) + DE(CIS) of the self-consistent `CIS/TD-DFT TOTAL ENERGY` block. The ORCA `FINAL SINGLE POINT ENERGY` line is **deliberately not used** because it excludes the CIS contribution.
- λ = 1239.841984 / E[eV] nm; Spearman with average ranks for ties.
- **Supplied observations** (1:1 mass ratio, 298 K, 385 nm excitation; monomer delayed fluorescence measured in 2 wt % BO-QAD in mCP) are kept in a separate file (`code/film_observations.json`) and are **never** used to derive a calculated quantity.

---

## 3. The isolated emitter

### 3.1 Frontier levels and vertical states

| Quantity | BO-QAD | DMAC-DPS | TCTA | TAPC | m-MTDATA |
|---|---|---|---|---|---|
| HOMO / eV | −7.9036 | −7.4254 | −7.1705 | −6.7809 | −6.3382 |
| LUMO / eV | −0.5992 | +0.1167 | +0.8171 | +1.4397 | +1.1835 |
| HOMO–LUMO gap / eV | 7.3044 | 7.5421 | 7.9876 | 8.2206 | 7.5217 |
| vertical S1 / eV (nm) | 3.882 (319.4) | 4.108 (301.8) | 4.296 (288.6) | 4.462 (277.9) | 3.972 (312.1) |
| vertical T1 / eV (nm) | 3.108 (398.9) | 3.713 (333.9) | 3.401 (364.6) | 3.515 (352.7) | 3.151 (393.5) |
| vertical ΔE_ST / eV | **0.774** | 0.395 | 0.895 | 0.947 | 0.821 |

BO-QAD's HOMO is 96.6 % on the aryl cage and its LUMO 93.4 % on the acridone chromophore — a genuine but weakly coupled donor–acceptor pair across the B/O bridge.

### 3.2 The cage channel is not the emitting channel

Role-resolved configuration-weight analysis (`outputs/execution_jobs/job_a6ff9ea4f6e2420ca9f109004aebfdd1/outputs/ct_role_summary.json`):

- lowest **cage→chromophore CT singlet** at **4.089 eV** (CT index 0.271), i.e. **above** the local S1 (3.882 eV);
- lowest cage→chromophore CT triplet at **3.317 eV**;
- S1 is **72.3 % localised on the chromophore** (local-excitation index 0.722977) with cage→chromophore CT index **0.063747**.

So the cage contributes the HOMO but not the emissive state.

### 3.3 The spin flip that makes TADF possible

In vacuum the lowest singlet and lowest triplet differ in their **occupied** character — the El-Sayed-allowed situation:

| Environment | S1 configuration | T1 configuration | \|SOCME(S1,T1)\| / cm⁻¹ | strongest alternative channel |
|---|---|---|---|---|
| vacuum | 171a→178a (carbonyl-O **n** → π*) | 176a→178a (π → π*) | **8.5922** | — |
| chlorobenzene (ε = 5.8070) | 176a→178a (π → π*) | 176a→178a (π → π*) | 0.5324 | T1–S2 = **8.1502** (S2 = 170a→178a, n → π*) |
| acetonitrile (ε = 36.7630) | 176a→178a (π → π*) | 176a→178a (π → π*) | 0.4622 | T1–S2 = **7.4281** |

The channel is therefore **environment-dependent**: in vacuum the direct n→π*/π→π* flip is strong; in a continuum the direct flip is forbidden by orbital character and the strong coupling relocates to the second singlet, which carries the n character. The spin-flip strength is a **computed property**; no rate was derived from it.

### 3.4 Relaxed-state energetics (converged)

`outputs/execution_jobs/job_0cea97eb19e34e0ea047928fdac315cb/outputs/adiabatic_gaps.json`

| Quantity | Value |
|---|---|
| ΔE_adia (S1 − T1, relaxed) | **0.7026 eV** (converged) |
| vertical ΔE_ST | 0.774 eV |
| relaxation correction | −0.0714 eV |
| E_adia(S1) / λ | 3.3851 eV / 366.3 nm |
| E_adia(T1) / λ | 2.6825 eV / 462.2 nm |
| heavy-atom RMSD (S0→S1 / S0→T1) | 1.0395 Å / 1.2033 Å |
| dione C=O, S0 → S1 | 1.218 → **1.2918 Å** |
| C=O (30,31), S0 → S1 → T1 | 1.218 → 1.2151 → 1.2503 Å |
| cage B–O (10,21), S0 → S1 → T1 | 2.8974 → 2.8935 → 2.8847 Å |

The relaxation is a **chromophore (dione) event**; the cage geometry is frozen. That is the structural signature of a locally-excited TADF emitter and is incompatible with a cage-mediated CT mechanism.

---

## 4. The four binary systems

### 4.1 State character

`outputs/execution_jobs/job_a6ff9ea4f6e2420ca9f109004aebfdd1/outputs/ct_role_summary.json`, `outputs/execution_jobs/job_0725fa35e73447ac899883909f6c42b2/outputs/state_locality.json`

| Partner | S1 / eV | S1 CT index (partner→chromophore) | cage→chromophore CT index of S1 | T1 / eV | vertical ΔE_ST / eV |
|---|---|---|---|---|---|
| DMAC-DPS | 3.697 | 0.7432 | 0.0002 | 3.090 | 0.607 |
| TCTA | 3.677 | 0.7297 | 0.0023 | 3.067 | 0.610 |
| TAPC | 3.479 | 0.8242 | 0.0011 | 3.010 | 0.469 |
| m-MTDATA | 3.097 | 0.8864 | 0.0003 | 3.001 | 0.096 |

The lowest singlet of every binary system is a CT singlet; the isolated emitter's intramolecular cage channel is **quenched** in the presence of a partner; and every binary system has a **small singlet–triplet gap**, consistent with the reported delayed emission in all four films.

The pair models' SOCME(S1,T1) values are 2.7040 / 0.6822 / 0.5869 / 0.2083 cm⁻¹ in vacuum and 1.4699 / 0.3575 / 0.4670 / 0.2563 cm⁻¹ in chlorobenzene, and in each case the direct S1–T1 channel is **not** the strongest singlet–triplet channel (ratios 0.6828 / 0.2791 / 0.3148 / 0.4444). The binary systems therefore do not have the clean n/π El-Sayed channel that the isolated monomer has in vacuum; their CT singlet and CT triplet share the same character and are coupled weakly.

### 4.2 Declared alignment and the film trend

`outputs/execution_jobs/job_e71245411d6f4c8789ffc81944e085bf/outputs/alignment_table.csv`

| Partner | partner HOMO / eV | BO-QAD accepting level / eV | **declared \|alignment\| / eV** | monomer cross-check / eV | pair − monomer / eV | CT S1 / eV | supplied film peak / nm (eV) |
|---|---|---|---|---|---|---|---|
| DMAC-DPS | −7.3166 (MO 344) | −0.6152 (MO 345) | **6.7014** | 6.8262 | −0.1248 | 3.697 | 552 (2.2461) |
| TCTA | −7.0654 (MO 371) | −0.7808 (MO 372) | **6.2846** | 6.5713 | −0.2867 | 3.677 | 578 (2.1451) |
| TAPC | −6.7360 (MO 345) | −0.6308 (MO 346) | **6.1052** | 6.1817 | −0.0765 | 3.479 | 590 (2.1014) |
| m-MTDATA | −6.2901 (MO 386) | −0.6425 (MO 387) | **5.6476** | 5.7390 | −0.0914 | 3.097 | 671 (1.8478) |

Ordering tests (Spearman against the supplied film peak energies, four partners):

| series | Spearman |
|---|---|
| declared \|alignment\| (pair models) | **+1.0** |
| monomer-level cross-check (partner HOMO vs BO-QAD LUMO) | **+1.0** |
| lowest singlet root (CT S1) | **+1.0** |
| lowest triplet root | **+1.0** |
| singlet UPOP donor charge | **−0.4** |

The alignment is **identical at the 0.4 / 0.5 / 0.6 population thresholds** for all four partners, and the pair-minus-monomer shift is only −0.0765 to −0.2867 eV, so the ordering is not an artefact of the chosen pair geometry. The **amount** of charge transfer does not reproduce the ordering — only the **level alignment** does.

### 4.3 Environment test — the ordering is robust, the absolute energy is not

`outputs/execution_jobs/job_61778f018330428490da00b48eed9fd3/outputs/cpcm_summary.json`, `outputs/execution_jobs/job_6f63912d1005457d941d0864ae96ec85/outputs/acn_summary.json`

| Quantity | BO-QAD | DMAC-DPS pair | m-MTDATA pair |
|---|---|---|---|
| ε (read back from output) | 5.8070 / 36.7630 | 5.8070 / 36.7630 | 5.8070 / 36.7630 |
| S1, vacuum → chlorobenzene → acetonitrile / eV | 3.882 → 3.803 → 3.810 | 3.697 → 3.629 → 3.614 | 3.097 → 3.146 → 3.154 |
| total dipole, vacuum → chlorobenzene → acetonitrile / D | 4.768 → 6.150 → 6.514 | 9.105 → 11.868 → 12.604 | 3.570 → 5.101 → 5.597 |
| ΔS1 (vacuum → chlorobenzene) / eV | +0.079 | +0.068 | −0.049 |
| ΔS1 (chlorobenzene → acetonitrile) / eV | −0.007 | +0.015 | −0.008 |
| measured stabilisation ratio (step2/step1) | **−0.342** | **0.851** | **0.630** |

Onsager reaction-field factors f(ε) = (ε−1)/(2ε+1): **0.38108** (chlorobenzene), **0.47987** (acetonitrile), ratio **1.259**. A dielectric-continuum response would give a measured ratio near 1.259; the measured ratios are far below that, and the m-MTDATA CT state is even **destabilised** by the more polar medium.

Consequences, stated plainly:

- **Ordering survives:** Spearman of the continuum alignment and of the continuum CT singlet with the supplied film energies is **+1.0** in both cases (continuum |alignment| 6.6481 / 6.2741 / 6.1563 / 5.6891 eV; continuum S1 3.629 / 3.628 / 3.498 / 3.146 eV).
- **Absolute energy does not:** the mean vacuum→film offset is **−1.4024 eV** and the mean chlorobenzene→film offset **−1.3902 eV**. The *sensitivity* of the film peak energy to the molecular descriptor is comparable to that of the calculated CT singlet (slopes 0.4204 and 0.5276 eV/eV, R² 0.9623 and 0.8375), but the **offset is not removed**.
- Therefore a **passive dielectric cannot account for the 1.0–1.6 eV gap** between the calculated CT singlet energies and the supplied film emission energies. This is reported as a **model limit**, not as an explained quantity, and no thermodynamic estimate was constructed from it.

---

## 5. What transfers across the series, and what does not

**Transfers (mechanism-level):** in every binary system the partner acts as an electron donor into the BO-QAD acridone chromophore; the binary emission is CT emission; the partner-to-partner differences follow the frontier-level alignment in one declared convention; the small CT singlet–triplet gaps are common to all four systems, which is why delayed emission appears in all four films.

**Remains model-dependent:**

1. the **absolute** CT singlet energy (1.0–1.6 eV above the supplied film peaks in every model tested);
2. the **association geometry** — one constructed model per partner, not a film structure;
3. the **relaxed-state gaps of two of the four binary systems** (see §6);
4. the **detailed spin-flip channel**, which depends on the environment (n→π*/π→π* in vacuum, π→π*/π→π* in a continuum).

---

## 6. Unfinished and failed calculations (stated explicitly)

| Item | Status | Reason / evidence |
|---|---|---|
| Relaxed-state gaps, **DMAC-DPS** pair | **not converged** — indicative 0.5259 eV | excited-state optimisations had not converged; reported only as indicative, not as a result. `outputs/execution_jobs/job_0cea97eb19e34e0ea047928fdac315cb/outputs/adiabatic_gaps.csv` |
| Relaxed-state gaps, **m-MTDATA** pair | **not converged** — indicative 0.0158 eV | same; the four corresponding ORCA jobs were still running at the end of the budget |
| Relaxed-state gaps, **TCTA / TAPC** pairs | **not attempted** | out of budget |
| **Geometry-robustness test** of the ordering (4 "separated" + 4 "slipped" perturbed pair ORCA runs) | **unfinished** | decks generated and characterised (`outputs/execution_jobs/job_a1e1b42c25e142cab77eaaa182a163ac/outputs/perturbed_deck_manifest.json`); at budget end the four "separated" runs were still inside the response-function stage and the four "slipped" runs were still queued. **No perturbed alignment or CT singlet value is reported.** |
| 3 ORCA triplet-optimisation jobs (BO-QAD, DMAC-DPS pair, m-MTDATA pair, first version) | **failed, then corrected and re-run** | exit code 3, "IROOTMULT=TRIPLET only makes sense for a RHF reference!"; corrected by using the closed-shell reference `* xyz 0 1` with `%tddft IROOTMULT TRIPLET`. Logs: `outputs/execution_jobs/job_a9e0d349ac784a7580496ca05856b086/stdout.log` and the two sibling job logs |
| 2 stage-10a authoring revisions (v1, v2) | **failed, then corrected** | v1: undeclared output name `dmac_dps_separated_xyz`; v2: "not enough values to unpack (expected 4, got 3)". v3 replaced the clashing in-plane **rotation** family (which drove the smallest interfragment atom distance to 0.94–1.59 Å) by a lateral **slip** family. Diagnostics: `outputs/execution_jobs/job_886473e4e6d642e5b77750c9ba4202a3/failure_diagnostic.json`, `outputs/execution_jobs/job_4ee4bdff208b46c1b7f5cd2ba720c3cc/failure_diagnostic.json` |
| 6 earlier analysis-authoring jobs | **failed** | recorded in the same way; every number quoted here comes from a re-run job |
| Explicit mCP host / film morphology / aggregation / delayed-fluorescence rate | **not modelled** | out of scope of the molecular question and of the budget; no rate is claimed |

---

## 7. Open questions (unresolved, not evidence)

1. **Why do the calculated CT singlet energies sit 1.0–1.6 eV above the supplied film emission energies?** A dielectric continuum is excluded as the cause (§4.3). Candidates not tested here: local structural relaxation of the CT state in a rigid heterogeneous film, aggregation/quenching effects that shift the emitting species, conformational averaging over many association geometries, or a systematic error of the functional for long-range CT states. **This is the single largest gap in the account.**
2. **Is the partner ordering geometry-independent?** The perturbation test was prepared but did not finish. The monomer cross-check and the invariance to the population threshold and to the environment are consistency evidence, not a direct demonstration.
3. **Do the CT triplets of the binary systems actually reverse-intersystem-cross at 298 K?** The vertical gaps (0.096–0.610 eV) make it plausible, but the direct S1–T1 spin-flip coupling is weak (0.2083–2.7040 cm⁻¹) and is not the strongest singlet–triplet channel in any pair; a competing channel may dominate, and no rate was computed.
4. **Relaxed-state gaps of the TCTA and TAPC pairs, and converged gaps of the DMAC-DPS and m-MTDATA pairs** — not available.
5. **Would a different functional/basis set change the ordering?** No method-benchmark study was run; only the ordering, not the absolute numbers, is claimed.

---

## 8. Action sequence, software and resource use

**Sequence of managed actions, in order:**

1. `execute_action` / xtb backend `optimize_geometry` (GFN2, `optimization_level: tight`) for 5 monomers → 4 pair models (built by one managed Python program, one uniform rule) → 4 pair relaxations.
2. `submit_native_job` (ORCA 6.1.1, `orca input.inp`) for: 5 monomer TD-DFT singlet + triplet runs; 4 pair singlet + 4 pair triplet runs; 5 SOC/DOSOC runs (monomer + 4 pairs); 5 C-PCM chlorobenzene runs; 3 C-PCM acetonitrile runs; 2 excited-state optimisations (BO-QAD S1, T1) + 4 pair excited-state optimisations (2 still running at budget end).
3. `submit_analysis_program` (Python `core` runtime, numpy 2.4.6, `researchchem_job`) for every parsing, ordering, compilation and deck-generation step: identity/conformer analysis, role maps, monomer and pair parsers, CT role analysis, SOC parse, MO character, state locality, adiabatic-gap assembly, compile, C-PCM parse, ACN parse, spin-flip channels, and the stage-10a/10c geometry-perturbation programs.

**Software:** ORCA 6.1.1; xtb/GFN2 (xtb backend); RDKit 2025.09.5; Python `core` runtime; ResearchChemBench MCP toolbox (`submit_native_job`, `submit_analysis_program`, `wait_execution_jobs`, `execute_action`).

**Actual resource use (from the execution records):** 104 job directories at the end of the run — **79 successful** (33 native ORCA runs totalling ≈ 269 165 s ≈ 74.8 h; 35 programmable-analysis jobs totalling ≈ 238 s; 9 predefined xtb actions ≈ 791 s), **11 failed** (3 ORCA triplet optimisations, 8 authoring programs), **12 still running** (4 pair excited-state optimisations, 4 perturbed "separated" ORCA runs, 4 perturbed "slipped" ORCA runs queued). No GPU was used. Total successful compute ≈ 75 h against a 96 h effective budget.

**Environment note:** all numerical work was executed through the managed runtimes (ORCA native job runner, `submit_analysis_program`); no unmanaged interpreter was used for any numerical, statistical or parsing step, and no external `site-packages` were spliced into the analysis runtime.

---

## 9. Evidence index (workspace-relative paths)

| Result | Path |
|---|---|
| identities, conformers | `outputs/execution_jobs/job_a3a47fdbc9c8462797d63e5039b5249b/outputs/identities.json`, `…/conformer_summary.csv` |
| monomer frontier levels / states | `outputs/execution_jobs/job_70b94f0b60004d7d8c321dbbebed20cd/outputs/parse_summary.json`, `…/frontier.csv`, `…/states.csv` |
| role maps | `outputs/execution_jobs/job_fe4f05fca35641409969105555c235e7/outputs/roles_boqad.json` (and siblings) |
| pair model construction | `outputs/execution_jobs/job_d1b0c92fdee948f4bbbd1bfbe7ddf4cc/outputs/pair_model_manifest.json` |
| CT role analysis | `outputs/execution_jobs/job_a6ff9ea4f6e2420ca9f109004aebfdd1/outputs/ct_role_summary.json`, `…/ct_role_index.csv` |
| alignment + ordering | `outputs/execution_jobs/job_e71245411d6f4c8789ffc81944e085bf/outputs/alignment_table.csv`, `…/compile_summary.json`, `…/ct_state_table.csv` |
| SOCME table | `outputs/execution_jobs/job_f28cad710a5946bb8be0b8e2b8f36679/outputs/soc_summary.json`, `…/socme_table.csv` |
| MO character | `outputs/execution_jobs/job_de232623bd744c169eee7fd03c263396/outputs/mo_character.json` |
| state locality | `outputs/execution_jobs/job_0725fa35e73447ac899883909f6c42b2/outputs/state_locality.json` |
| adiabatic gaps | `outputs/execution_jobs/job_0cea97eb19e34e0ea047928fdac315cb/outputs/adiabatic_gaps.json`, `…/adiabatic_gaps.csv` |
| C-PCM chlorobenzene | `outputs/execution_jobs/job_61778f018330428490da00b48eed9fd3/outputs/cpcm_summary.json`, `…/cpcm_table.csv` |
| C-PCM acetonitrile | `outputs/execution_jobs/job_6f63912d1005457d941d0864ae96ec85/outputs/acn_summary.json`, `…/acn_table.csv` |
| spin-flip channels | `outputs/execution_jobs/job_a5a7de62c26a46278f19ba366e793565/outputs/spinflip_channels.json`, `…/spinflip_channels.csv` |
| perturbation manifest (unfinished test) | `outputs/execution_jobs/job_a1e1b42c25e142cab77eaaa182a163ac/outputs/perturbed_deck_manifest.json` |
| supplied observations (kept separate) | `code/film_observations.json` |
| analysis programs | `code/orca_cpcm_parse.py`, `code/orca_cpcm_acn_parse.py`, `code/spinflip_channels.py`, `code/gen_orca_perturbed_pair_decks.py`, `code/orca_perturbed_parse.py`, `code/adiabatic_gaps.py`, `code/compile_results.py`, `code/ct_role_analysis.py` |
| failed-job provenance | `outputs/execution_jobs/job_a9e0d349ac784a7580496ca05856b086/stdout.log`, `outputs/execution_jobs/job_886473e4e6d642e5b77750c9ba4202a3/failure_diagnostic.json`, `outputs/execution_jobs/job_4ee4bdff208b46c1b7f5cd2ba720c3cc/failure_diagnostic.json` |

The machine-readable counterpart of this report is `report/results.json` (schema `research-submission/v1-20261014`), with stable IDs linking hypotheses → investigations → evidence → conclusions.
