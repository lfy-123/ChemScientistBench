# Molecular excited-state origin of BO-QAD delayed emission and partner-dependent binary-film emission

## 1. Direct answer

**Isolated BO-QAD.** BO-QAD (C46H36BNO4, neutral singlet) is a covalently linked donor–acceptor emitter: a B,O-bridged triarylamine-like donor core and an anthraquinone (AQ)-fused acceptor joined by a twisted C–C bond (≈54° in the force-field conformer; the GFN2-xTB relaxed structure retains the twist). At the PBE0/def2-SVP TDA level (gas phase, xtb-relaxed geometry):

- HOMO = −6.09 eV, 93.5% on the B,O-donor fragment; LUMO = −2.36 eV, 96.3% on the AQ acceptor (Mulliken fragment populations of the KS orbitals).
- **S1 = 3.143 eV (394.5 nm), f = 0.017**, 97% HOMO→LUMO: a weakly allowed *intramolecular* donor→AQ charge-transfer (CT) state. Bright locally excited (LE) states sit just above (S2 = 3.317 eV AQ-local f = 0.130; S4 = 3.510 eV donor-local f = 0.146).
- **T1 = 2.691 eV is AQ-local** (³LE), T2 = 2.865 eV donor-local, T3 = 3.059 eV AQ-local, **T4 = 3.104 eV is the ³CT partner of S1** (53% same HOMO→LUMO configuration). The vertical ¹CT–³CT exchange gap is only 0.039 eV, while S1–T1(³LE) is 0.452 eV.
- Spin–orbit coupling (RI-SOMF(1X), TDA): ⟨S1|H_SO|T4(³CT)⟩ RMS = 0.37 cm⁻¹ (small, same-configuration El-Sayed-forbidden), but ⟨S1|H_SO|T3(³LE,AQ)⟩ RMS = 0.78 cm⁻¹ (max 0.93) and ⟨S1|H_SO|T1⟩ RMS = 0.43 cm⁻¹ — El-Sayed-allowed CT↔LE channels. The carbonyl-localized ³(nπ*)-like T3 also couples strongly to S0 (RMS 28.5 cm⁻¹).

**Account of the delayed emission:** the small ¹CT/³CT exchange splitting (0.04 eV vertical) plus a dense triplet ladder (T1–T4 within 0.41 eV below S1) and El-Sayed-allowed CT↔LE spin–orbit channels make S1⇄Tn interconversion thermally accessible at 298 K (kT ≈ 0.026 eV). Triplet population stored in the nearby ³CT/³LE manifold can return to the emissive ¹CT state, giving thermally activated delayed fluorescence (TADF) with a small effective singlet–triplet gap; the AQ carbonyls supply the LE triplet character and SOC needed for efficient spin conversion. This is the molecular basis consistent with the observed blue delayed emission of BO-QAD (2 wt% in mCP). We computed the enabling energetics and couplings, not a rate; the assignment of the experimental delayed component to TADF (vs. triplet–triplet annihilation) is supported but not kinetically proven here.

**Binary systems.** In every partner–BO-QAD contact model a *new intermolecular CT state appears below all monomer states*: partner-HOMO → BO-QAD-AQ-LUMO. Its singlet and triplet are nearly degenerate (ΔE_ST = 0.007–0.016 eV), so the same small-gap delayed-fluorescence mechanism transfers to the pair (exciplex-type TADF), while the weak oscillator strength (f = 0.0015–0.0065) and large geometry/electronic reorganization relative to the vertical transition explain emission that is broader and red-shifted beyond both components. The partner dependence follows the partner donor strength: the shallower the partner-associated occupied frontier level, the smaller the pair frontier alignment and the lower the CT emission energy.

**Declared alignment convention.** Δ = ε(BO-QAD-associated accepting MO) − ε(partner-associated HOMO), both KS orbital energies from the *same* relaxed pair calculation (gas-phase PBE0/def2-SVP; occupied MO with >70% partner Mulliken weight, highest; virtual MO with >70% BO-QAD weight, lowest — which is AQ-localized in all four pairs). This is a molecular electronic-energy separation, **not** a driving force, Gibbs energy or barrier.

| Partner | Film peak (obs., nm) | Film peak (eV) | Pair ¹CT (eV) | Pair ³CT (eV) | ΔE_ST (eV) | Alignment Δ (eV) | f(¹CT) | xtb assoc. (kcal/mol) |
|---|---|---|---|---|---|---|---|---|
| DMAC-DPS | 552 | 2.246 | 2.664 | 2.648 | 0.016 | 3.155 | 0.0053 | −25.2 |
| TCTA | 578 | 2.145 | 2.457 | 2.447 | 0.010 | 2.961 | 0.0015 | −26.1 |
| TAPC | 590 | 2.101 | 2.146 | 2.138 | 0.008 | 2.573 | 0.0064 | −20.8 |
| m-MTDATA | 671 | 1.848 | 1.667 | 1.660 | 0.007 | 2.197 | 0.0020 | −25.0 |

Both the alignment and the calculated ¹CT energy reproduce the observed film ordering exactly (Spearman ρ = 1.0 for each; Pearson r = 0.954 and 0.979, n = 4, descriptive only). The partner monomer HOMO energies order identically (DMAC-DPS −5.554, TCTA −5.433, TAPC −4.992, m-MTDATA −4.619 eV), so the trend is a donor-strength effect that survives association, not an artifact of one contact geometry: for DMAC-DPS and TAPC the alternative contact models give the same ordering (DMAC-DPS bo-contact Δ = 3.233 eV > aq 3.155; TAPC aq-contact Δ = 2.609 ≈ bo 2.573, both between TCTA and m-MTDATA).

**What transfers across the series:** (i) BO-QAD's AQ fragment is the accepting unit in every pair (LUMO weight on AQ ≥ 0.9); (ii) all pairs form weakly emissive, near-degenerate ¹CT/³CT states supporting delayed fluorescence; (iii) the emission-energy ordering is set by the partner occupied-frontier depth. **What is model-dependent:** absolute CT energies (gas-phase PBE0 underestimates CT stabilization in a polarizable film; e.g. m-MTDATA ¹CT 1.667 eV vs film 1.848 eV, while DMAC-DPS 2.664 eV vs 2.246 eV — deviations up to ±0.42 eV in both directions), the specific contact geometry, and the tiny CT spin–orbit matrix elements (RMS ≤ 0.025 cm⁻¹ for ¹CT–³CT; the El-Sayed rule makes same-configuration CT SOC vanish at fixed geometry, so spin conversion in the pairs must rely on vibronic/LE-mixing channels — see limitations).

## 2. Workflow, software and parameters

All calculations ran as managed Chemistry-MCP jobs (RDKit/xTB Actions, native ORCA jobs, managed analysis programs in the `core` runtime). No unmanaged interpreter was used for science.

1. **Identity validation + conformers** (managed RDKit program, `code/stage1_conformers.py`, `code/stage1b_mmtdata.py`): parsed BO-QAD SMILES from `data/inputs/boqad_identity.json` (formula C46H36BNO4 verified) and authored SMILES for the four partners from their textual definitions (C42H36N2O2S, C54H36N4, C46H46N2, C57H48N4 all verified). ETKDGv3 (seed 20261206), MMFF94s relaxation (UFF for B-containing BO-QAD), top-5 conformers kept. Two authored m-MTDATA SMILES were rejected by the formula check (C56H46N4, C69H57N5) before the correct symmetric structure was used — recorded as failed attempts.
2. **Monomer refinement** (Action `optimize_geometry`, backend `xtb`, GFN2-xTB, `normal`, charge 0, uhf 0): five BO-QAD conformers + one relaxed conformer per partner. BO-QAD c4 was lowest (−137.409320 Eh; c1–c3 degenerate at −137.408389, c5 −137.408740).
3. **Pair assembly** (managed program `code/stage3_assemble_pairs.py`): BO-QAD fragment maps derived from the RDKit graph (AQ = 24 heavy atoms incl. N and both carbonyl O; B,O-donor = 28 heavy atoms; shared fusion atoms assigned to donor). Three rigid placements per partner (face-on over AQ, face-on over donor, edge-on), slid along the placement normal until min intermolecular distance ≥ 2.9 Å. 12 pairs.
4. **Pair relaxation** (same xTB Action/settings): all 12 converged. Representative pair per partner = lowest xtb energy: DMAC-DPS aq, TCTA aq, TAPC bo, m-MTDATA aq. Association energies E(pair)−E(BO-QAD)−E(partner) = −20.8 to −26.1 kcal/mol (electronic only, no ZPE/BSSE; bound van der Waals complexes, not covalent adducts).
5. **Vertical excited states** (native ORCA 6.1.1, `code/stage5_make_decks.py` decks): RKS PBE0/def2-SVP, def2/J RIJCOSX, D4 dispersion, TightSCF, gas phase, charge 0 multiplicity 1; `%tddft NRoots 10, Triplets true, TDA true, DoNTO true`. 5 monomers + 6 relaxed pairs (representative four + DMAC-DPS bo + TAPC aq as geometry controls). All SCF-converged, normal termination.
6. **MO/fragment analysis** (native `orca_2json` with MOCoefficients+Basisset+S-Matrix; managed parser `code/stage7_parse_orca.py`): Mulliken MO fragment weights, transition character classification, frontier alignment.
7. **Spin–orbit coupling** (native ORCA, MOREAD from converged GBWs, `%tddft NRoots 6, Triplets true, TDA true, DoSOC true`, RI-SOMF(1X) default): BO-QAD monomer + the four representative pairs. All converged.
8. **Synthesis** (managed programs `code/stage9_synthesis.py`, `code/stage10_finalize.py`): SOCME norms, ΔE_ST, alignment, association energies, film-trend correlations; final tables.

Temperature: electronic calculations are 0 K fixed-geometry vertical quantities; the 298 K experimental context enters only through the thermal-accessibility argument (kT ≈ 0.026 eV vs computed gaps). No thermochemistry or rate calculation was performed.

## 3. Key intermediate results

- BO-QAD monomer: S1 3.143 eV (f 0.017, donor→AQ CT 97%); T1 2.691 (AQ LE), T2 2.865 (donor LE), T3 3.059 (AQ LE), T4 3.104 (³CT, 53% HOMO→LUMO + 18% donor-local mixing). S1–T4 = 0.039 eV. SOC RMS: S1–T1 0.434, S1–T3 0.775, S1–T4 0.365 cm⁻¹; T3–S0 28.5 cm⁻¹ (carbonyl nπ* character).
- Partner monomers: S1 = 2.991 (DMAC-DPS, f 1.1e−4, acridine-local), 3.618 (TCTA), 3.809 (TAPC), 3.226 eV (m-MTDATA); T1 = 2.977, 3.044, 3.197, 2.765 eV. All partner HOMOs are amine-donor-localized.
- Pairs: lowest singlet is partner→BO-QAD CT in all six models (2.664/2.857 DMAC-DPS aq/bo; 2.457 TCTA; 2.146/2.170 TAPC bo/aq; 1.667 eV m-MTDATA), each with a triplet partner 0.004–0.016 eV below. ¹CT–³CT SOCME RMS ≤ 0.025 cm⁻¹ (El-Sayed-suppressed); ¹CT–T2(LE-mixed) RMS up to 0.23 cm⁻¹ (TAPC).
- Alignment Δ (eV): 3.155 (DMAC-DPS aq), 3.233 (DMAC-DPS bo), 2.961 (TCTA), 2.573 (TAPC bo), 2.609 (TAPC aq), 2.197 (m-MTDATA). Accepting MO is AQ-localized (w_AQ ≈ 0.9+) in every pair.
- Correlations with observed film peak energies (n=4): alignment Spearman 1.0 / Pearson 0.954; ¹CT energy Spearman 1.0 / Pearson 0.979.

## 4. Evidence paths (workspace-relative)

- Inputs: `data/inputs/system.json`, `data/inputs/boqad_identity.json`; authored SMILES `code/boqad.smiles`, `code/dmac_dps.smiles`, `code/tcta.smiles`, `code/tapc.smiles`, `code/m_mtdata.smiles`.
- Conformer stage: `outputs/execution_jobs/job_62f8331ff35f40caba11df8dc4e39934/outputs/stage1_conformer_summary.json`, `.../outputs/stage1_structures/`; corrected m-MTDATA `outputs/execution_jobs/job_d3821e41cbd4412ea5a6c8596a0a7417/outputs/stage1b_mmtdata_summary.json`.
- xtb monomer optimizations (Action results): `outputs/execution_results/23545bf9e7f5a8e2521f0c728060b235272bc2fa8d3f902873f15d6fd43a67e7.json` (BO-QAD c4) and sibling files; optimized XYZ under `outputs/execution_jobs/job_6a66c988e3f7429d8f206f5ebd39181d/outputs/optimize_geometry/xtb/db8348c73ecd/xtbopt.xyz` etc.
- Pair assembly: `outputs/execution_jobs/job_3079578048ef494381538af68f257599/outputs/stage3_pair_manifest_v4.json` + `.../outputs/stage3_pairs_v4/`.
- Pair xtb relaxations: `outputs/execution_jobs/job_4519967cbf634e74ace1a291ca7568c7/` (DMAC-DPS aq), `job_f7ddb53d2a6348a4a20efc738ee91149` (TCTA aq), `job_5f83f749adbf4ac798fdb0fee96f349e` (TAPC bo), `job_97ae04f0a56943f5bc49493be9a5d756` (m-MTDATA aq), plus the other 8 placements.
- ORCA TDA monomers: `outputs/execution_jobs/job_1f12a088078942f7bccaf09d1a17eed7/stdout.log` (BO-QAD), `job_fd5e802a269d4755ac84ce949a1b5c1f` (DMAC-DPS), `job_92a58a67fbb649048a77a6ca6f036e5c` (TCTA), `job_7a1558bbe46742be99033b86c619b845` (TAPC), `job_bb6b1f1e78364e18becf60d7b4bc1835` (m-MTDATA).
- ORCA TDA pairs: `job_8b7b96f1ad8e433589a95e2d2cf5ca7a` (DMAC-DPS aq), `job_8cd607d84b2b4191ac9c5db8494d5549` (DMAC-DPS bo), `job_57e66b96beda4b61ac6fc53c5eebe269` (TCTA aq), `job_47551ff6b1854be5955d257cb983db82` (TAPC bo), `job_78e71633c28945429b1dddac187d1a09` (TAPC aq), `job_3906d2356415430e85e1084e5061d6cf` (m-MTDATA aq).
- SOC: `job_c7edeae54a45433dab5aff095375adc8` (BO-QAD), `job_6cf8be338e664046b580e6f3952dddbf` (DMAC-DPS aq), `job_078901e7131a412fb89b2653fd8120fb` (TCTA aq), `job_dd776660938b40cda0d5dfab9cc1d354` (TAPC bo), `job_bbfddd95d4534b1ca2f82480ae9bf4da` (m-MTDATA aq).
- Parsed analyses: `outputs/execution_jobs/job_e89da1ce42c24f61b68ac32340f35e02/outputs/stage7_all_analysis.json`; synthesis `outputs/execution_jobs/job_3de2833915144e0bbfe7444dbd2c2fcb/outputs/stage9_synthesis.json`; final `outputs/execution_jobs/job_27006019d22c4e06b6dc30738501d9d3/outputs/stage10_synthesis_final.json` and `.../outputs/stage10_final_table.csv`.
- Analysis programs: `code/stage1_conformers.py`, `code/stage1b_mmtdata.py`, `code/stage3_assemble_pairs.py`, `code/stage5_make_decks.py`, `code/stage7_parse_orca.py`, `code/stage8_make_soc_deck.py`, `code/stage8b_make_pair_soc_decks.py`, `code/stage9_synthesis.py`, `code/stage10_finalize.py`.

## 5. Reaction/association-energy arithmetic

No covalent reaction occurs. The association (complexation) energy is

ΔE_assoc = E_xtb(pair) − E_xtb(BO-QAD c4) − E_xtb(partner),

with E_xtb(BO-QAD) = −137.409320383781 Eh. Example (TAPC bo): −265.310464566312 − (−137.409320383781) − (−127.868011998870) = −0.033132183661 Eh × 627.5095 kcal/mol/Eh = **−20.79 kcal/mol**. All 12 values are in `stage9_synthesis.json` (`xtb_association`). These are electronic association energies of the relaxed gas-phase complexes (no ZPE, thermal, BSSE or solvation corrections) and are not film binding free energies.

The frontier alignment is a difference of two KS orbital energies from one pair calculation, e.g. m-MTDATA aq: ε(accepting MO) − ε(partner HOMO) = 2.197 eV (values in `alignment_detail` of `stage10_synthesis_final.json`). Film peak energies use E(eV) = 1239.841984/λ(nm).

## 6. Established results vs. unresolved questions

**Established by calculation:** BO-QAD's spatially separated donor/AQ frontier orbitals; weakly allowed ¹CT S1 with LE states above; ³LE T1 and ³CT T4 with 0.039 eV vertical ¹CT–³CT splitting; El-Sayed-allowed S1–T3/T1 SOC (0.4–0.8 cm⁻¹ RMS) and carbonyl-enhanced T3–S0 SOC; intermolecular partner→AQ CT states below all monomer states in all six pair models with ΔE_ST ≤ 0.016 eV; partner-ordered frontier alignment and ¹CT energies matching the film ordering (ρ = 1.0); bound xtb complexes (−21 to −26 kcal/mol).

**Supported interpretation (not directly proven):** delayed components are TADF-type (small-gap S1⇄Tn cycling) in BO-QAD and exciplex-type in the blends; film red shifts beyond the vertical CT energies reflect excited-state relaxation and solid-state polarization.

**Unresolved / model-dependent:** (i) absolute CT energies deviate from film peaks by up to ±0.42 eV (gas-phase PBE0, single geometry, no environment); (ii) ¹CT–³CT SOC at the relaxed geometry is ~0 (El-Sayed), so the spin-conversion rate in pairs must come from vibronic coupling or LE-state mixing — not quantified here (no rate calculation, no excited-state relaxation); (iii) a 1:1 mass-ratio film does not define a unique pair structure — only three placements per partner were tested and the trend was robust across them, but no exhaustive search or morphology was attempted; (iv) TTA contributions to the observed delayed components cannot be excluded from these calculations; (v) the mCP host was not modeled (per task scope); (vi) Mulliken fragment weights and the >70% assignment thresholds are a declared convention; Löwdin or NTO-based partitions could shift weights slightly.

## 7. Resource use

48-core/200 GB envelope. Monomer xtb optimizations ~15–32 s each (4 cores); pair xtb optimizations 49–311 s (4 cores, 12 in parallel batches). ORCA TDA monomers ~12–14 min each (8 cores, 5 concurrent); pairs ~20–30 min (8 cores); SOC pairs ~20–31 min (12 cores, 4 concurrent). Managed analysis jobs seconds to ~25 s. Total wall time of scientific computation ≈ 2.5 h across two sessions; all jobs terminal-success except the two documented SMILES-validation failures and one superseded pair-assembly version (clashing placements, replaced before any quantum calculation).
