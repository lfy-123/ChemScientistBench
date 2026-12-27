# PM6 → PM6-CN-x: molecular account of the BDD → 3T-CN terminal substitution in matched finite backbones

**Deliverable of run** `paper_reproduction-paper_77c20672a308a94c-claude-20261207_225635-50b142`, following `computational_route.md` (sections 4.1–4.5 executed in order).
All numbers below are machine-extracted from logged job output via `code/analyze_all.py` → `outputs/analysis_evidence.json` and `code/derived_scalars.py` → `outputs/derived_scalars.json` (analysis jobs `job_8488a0f9d4ad46b78c619cc9d23d2af7`, `job_71fc5da6b22d43d38012669a4eb3bd3d`).

---

## 1. Direct answer (one paragraph, with units)

Replacing the fourth unit BDD by 3T-CN in the matched four-unit backbone changes the **donor energetics of the chain by essentially nothing that a constituent-unit picture would predict** — HOMO −4.918 → −4.902 eV (+0.016 eV), LUMO −3.279 → −3.251 eV (+0.028 eV), Koopmans gap +0.011 eV, vertical IP 5.340 → 5.340 eV (Δ 0.000 eV), vertical EA 2.800 → 2.793 eV (Δ −0.007 eV), r2SCAN-3c/CPCM(toluene), identical neutral optimum — while it **reorganizes the molecule locally and vectorially**: the S1 oscillator strength of the backbone rises 0.343 → 0.473 (λ 725.1 → 711.0 nm), the chain ground-state dipole *falls* 1.257 → 0.843 D even though the incorporated unit alone carries 2.054 D, the junction and its BDT-F neighbour lose 0.134/0.135 e of negative skeleton charge while the nitrile keeps its unit-like −0.536 e, the junction torsion basin flattens toward trans (r2SCAN-3c diad: 1-D trans weight 0.293 → 0.547, planarity barrier 4.97 → 3.73 kcal/mol; GFN2-xTB chain: 0.016 → 0.101), and the whole substituted chain is flatter (skeleton out-of-plane RMS 1.461 → 0.746 Å). At a clash-valid common registry the 3T-CN junction fragment stacks **2.31 kcal/mol more strongly** than the BDD fragment (−15.92 vs −13.61 kcal/mol, gas-phase r2SCAN-3c, z = 4.5 Å), and at 3.5 Å the BDD fragment sits on the repulsive wall (+64 kcal/mol) where the 3T-CN fragment is already bound (−22 kcal/mol). **The molecular explanation is therefore substitution-at-the-junction, not substitution-of-the-donor:** 3T-CN leaves the frontier energetics of the PM6 segment untouched (the BDT-F/BDD repeat fixes them), but plants a charge-dense, high-oscillator-strength, sterically smoother terminus that straightens the backbone, cancels polarity in the vector sum, and makes the junction face a better π-stacking partner. The aggregation *tendency* consequence (which is what experiment sees) is a **proposed implication of these calculated local effects**; the bulk free energy itself is out of the model's reach (§6).

---

## 2. Models and what was kept matched

| species | composition (verified formula) | role |
|---|---|---|
| chain A | BDT-F–BDD–BDT-F–BDD, C80H42F4O4S16 | PM6 segment, reference |
| chain B | BDT-F–BDD–BDT-F–**3T-CN**, C75H41F4NO2S15 | PM6-CN segment, terminal junction = U3→U4 (BDT3–5″ of 3T-CN) |
| diad A / B | BDT-F–BDD / BDT-F–3T-CN | smallest fragment containing the compared junction |
| unit BDT-F / BDD / 3T-CN | C20H12F2S4 / C20H12O2S4 / C15H11NS3 | constituent controls |

Conventions exactly as mandated: every long alkyl → methyl (same set in both chains), free backbone valences → H, 3T-CN attached at 5″ with the 5 end H-capped, all skeleton bond orders/fluorines preserved. Built from the labelled graphs of `data/inputs/system.json` with RDKit (explicit Kekulé graphs, no SMILES round-trip), verified formula- and site-wise: `outputs/system_manifest.json` ("problems": none), `outputs/structures/*.xyz`.

## 3. Action sequence (backend → job → what it gave)

**Stage 1–2 — constituent units (route §4.1–4.2).**
- Managed Actions, backend `xtb` (GFN2-xTB), `optimize_geometry` tight + `calculate_energy`, electronic state declared in every `method_spec` → 7 neutral optima, ±1 vertical SPs, ±1 relaxed optima (`outputs/action_batches/`, scalars hand-indexed in `outputs/xtb_energies.json`).
- ORCA 6.1.1 native, `! r2SCAN-3c Opt TightSCF CPCM(Toluene)` + Freq: units `job_20011ccf…`, `job_662e8e51…`, `job_6d5328db…` — all true minima (0 imaginary).
- ORCA `! r2SCAN-3c TightSCF CPCM(Toluene) CHELPG` + `%tddft nroots 10 tda false`: `job_e7e5887f…`, `job_e9625e08…`, `job_7174d817…` (on xTB-stage geometries; see limitations).

**Stage 3–4 — diads and chains (route §4.3–4.4).**
- Diad opt + CHELPG: `job_74701f5d…` (A), `job_8fac4d66…` (B); TD: `job_a84df3d2…`, `job_b675404c…`.
- Diad junction-torsion relaxed scans, ORCA `%geom Scan D … end end`, 15 × 24°: `job_e7bec6eb…` (BDD), `job_27162834…` (3T-CN; re-run after fixing a GSTEP initial-constraint mismatch by starting the list at 168°).
- Chain opt: `job_bcb19939…` (A), `job_a7c1d172…` (B) — both converged to ≤5·10⁻⁵ Eh with CPCM(Toluene) verified in-log.
- Chain property SP (TD nroots 8, CHELPG, Hirshfeld): `job_403cd154…`, `job_f37d02ae…`. First chain-A attempt at nroots 20 was killed (exit −9, memory limit) and resubmitted leaner; recorded honestly.
- Charged chain SPs at the *same* neutral optimum, (1, 2)/(−1, 2): `job_6aa8eae8…`, `job_0b185cd8…`, `job_1fbb59e7…`, `job_0cb6d44a…`.
- Chain torsion scans: ORCA attempt `job_9570a034…`/`job_94e1317c…` cancelled after >12 h for 2/15 points; replaced by managed Action `scan_reaction_coordinates` (backend `xtb`, pysisyphus, 13 × 30°) — artifacts `art_69f97756…` (A), `art_ef96fb14…` (B), plus diad xTB scans `art_581f372b…`, `art_627a8250…` as level cross-check.

**Stage 5 — stacking probes (route §4.5).**
- Chain dimers: analysis `job_63081445…` (rigid offset stacks, 3.5 Å interplane) + 6 ORCA SPs (`job_2e8330e7…`, `job_50a30193…`, `job_59ddd0d5…`, `job_d5be59ce…`, monomers `job_56c33660…`, `job_a98285bb…`). **Registry screen failed** (min interfragment 0.43–2.00 Å; full 14×7 Å offset search finds no clash-free registry at 3.5 Å) → numbers archived as invalid.
- Diad dimers (rescoped): joint clash-screened registry a = 5.0, t = 0.5 Å, z = 3.5 and 4.5 Å (`job_c2d5a07f…`, `job_4c7d3c5c…` + 6 ORCA SPs).

**Consolidation.** `code/analyze_all.py` (`job_f3f7cc71…` v1 fail float-cast → `job_cdd2c124…` v2 → `job_444da987…` v3 → `job_8488a0f9…` v4 final: parses 30 stdouts, 2 allxyz, 4 scan artifacts; removes the CIS root-1 term from TD-job FINAL energies; de-duplicates the periodic 360° scan endpoint) and `code/derived_scalars.py` (`job_71fc5da6…`).

## 4. Energy arithmetic (exact, reproducible)

Vertical energies at the common neutral optimum (r2SCAN-3c/CPCM(Toluene), 1 Eh = 27.2113862 eV):

| | chain A | chain B |
|---|---|---|
| E⁰ (neutral, ground) | −10144.251145 Eh | −9459.253278 Eh |
| E⁺ (vertical, +1, ²D) | −10144.054919 Eh | −9459.057042 Eh |
| E⁻ (vertical, −1, ²D) | −10144.354028 Eh | −9459.355910 Eh |
| vIP = (E⁺−E⁰)·27.2114 | **5.340 eV** | **5.340 eV** |
| vEA = (E⁰−E⁻)·27.2114 | **2.800 eV** | **2.793 eV** |

(Ground E⁰ for the TD property jobs recovered as FINAL − DE(CIS-root1): −10144.251145/−9459.253278 Eh, matching the optima to <3·10⁻⁵ Eh.)

Stacking, Eint = (E_dimer − 2·E_monomer)·27.2114·23.0605 kcal/mol, gas r2SCAN-3c, registry a=5.0/t=0.5:
- z=4.5 Å (valid): A (−10145.420095 − 2·−5072.699207) = −0.021682 Eh → **−13.61 kcal/mol**; B (−8775.430119 − 2·−4387.702375) = −0.025368 Eh → **−15.92 kcal/mol**; Δ(B−A) = **−2.31 kcal/mol**.
- z=3.5 Å: A (−10145.296388 − 2·−5072.699207) = +0.102025 Eh → **+64.02** (repulsive wall, 3 contacts <2.4 Å); B (−8775.440438 − 2·−4387.702375) = −0.035687 Eh → **−22.39**.

xTB adiabatic cross-check (relaxed ions): IP 10.696/10.705 eV, EA 7.660/7.581 eV — same invariance direction as vIP, EA separation larger than the ORCA vertical one; quoted as ordinal.

## 5. Results — what belongs to the units, what arises in the backbone

### 5.1 Unit-intrinsic (isolated) properties — the constituent baseline
- Frontier (r2SCAN-3c/CPCM): BDT-F −5.032/−2.355 (2.677 eV), BDD −5.255/−3.051 (2.204 eV), 3T-CN −5.218/−2.836 (2.383 eV).
- Polarity: |μ| = 0.756 / 0.520 / **2.054 D**; 3T-CN CHELPG nitrile N −0.533 / C +0.445 e; range q ∈ [−0.591, +0.445].
- TD: 3T-CN S1 **2.724 eV (455 nm), f = 0.684** (allowed); BDD 2.491 eV f 0.262; BDT-F 3.620 eV f 0.193.
→ These three facts alone do **not** transfer: a property of one isolated unit is not a result for the polymer backbone (next sections).

### 5.2 The chain ignores the unit gap (donor energetics are repeat-unit-owned)
Substituting the terminal acceptor moves every global electronic quantity by ≤0.03 eV (table §1, §4) — against unit-level separations of 0.18–0.48 eV. The chains' HOMO (−4.90/−4.92 eV) sits *above* both individual units' HOMOs and the 1.64–1.65 eV backbone gap is ~0.55–0.75 eV below any unit gap: the BDT-F/BDD donor–acceptor repeat *creates* the frontier ladder, and one terminal BDD→3T-CN swap does not dent it. Same invariance at xTB level for adiabatic IP (Δ0.009 eV). **The "donor electronic behavior" change reported experimentally cannot be a simple frontier-level shift of the segment** — in the model it shows up instead as intensity redistribution (§5.3) and is more plausibly a bulk-level (§6) consequence.

### 5.3 What *does* change: local polarity survives, the vector dipole cancels, oscillator strength concentrates
- Nitrile charge unit-like in chain: N −0.536 (chain) vs −0.533 (unit) — the polar handle is intact *locally*.
- Induction is short-ranged: per-residue CHELPG skeleton sums shift +0.134 e (terminal unit) and +0.135 e (junction BDT-F) going A→B, while the far end changes by −0.012/+0.009 e — the substitution repolarizes its immediate neighbours, not the backbone.
- Dipole arithmetic: diad B is +1.59 D more polar than diad A, and the 2.05 D unit is the source — yet **chain B (0.843 D) is less polar than chain A (1.257 D)**. In the assembled, trans-folded backbone the 3T-CN vector partially cancels the BDT-F/BDD moment. The cancellation is a chain-level (conformation-dependent) property with no unit-level counterpart.
- TD: S1 energy barely moves (+0.034 eV) but f(S1) +0.130 (0.343→0.473) and the window max 0.511→0.654: the substitution re-gains absorption intensity at almost fixed gap.

### 5.4 Junction conformation: the backbone gets straighter and the torsion basin flatter (calculated)
r2SCAN-3c relaxed PES of the *compared* junction (diads): A minimum cis-side (348°), trans only +0.58 kcal/mol, barrier 4.97; B minimum trans-side (156°), cis +0.62, barrier 3.73; 1-D Boltzmann trans weight at 298.15 K **0.293 → 0.547**. GFN2-xTB chain scans reproduce the direction (trans weight 0.016 → 0.101; cis–trans separation tightens from 2.85 to 1.6 kcal/mol even though xTB biases toward cis). The DFT-optimal chains carry the consequence: chain A has a cis-folded internal junction (−7.6°) and skeleton out-of-plane RMS/max = 1.461/5.182 Å; **chain B has no cis junction and RMS/max = 0.746/2.223 Å** — twice as planar a backbone. A flatter, more trans-persistent chain is the classical single-molecule signature for stronger π–π association.

### 5.5 Stacking: fragment-level support, chain-level non-sense (delimited honestly)
- Full-chain rigid stacks at any 3.5 Å registry are sterically impossible for these conformers (corrugating methyls, ±4.6 Å out-of-plane): the four chain-dimer "energies" (+77…+12545 kcal/mol) are hard-wall artifacts and are excluded from conclusions. This is itself a model finding: **this finite representation cannot deliver a chain-level stacking number**, and any aggregation statement at chain length is a projection.
- At the matched, clash-valid diad registry the substituted junction stacks deeper (−15.92 vs −13.61 kcal/mol at z=4.5) and is far more registry-tolerant at 3.5 Å (bound −22.4 vs wall +64.0). Direction consistent across both separations and with §5.4.

## 6. Calculated relationships vs proposed bulk implications (explicit split)

**Calculated (this submission):** all of §5.1–5.5 — frontier invariance, charge redistribution, dipole cancellation, S1 intensity shift, junction torsion/planarity change, diad-level stacking difference, plus the negative result on chain-length registries.
**Proposed, not calculated:** that the straighter, flatter-junction, junction-cohesive, locally polar but globally less dipolar chain aggregates more readily in film (the PM6-CN-x experimental observation), that this raises crystallite connectivity/charge transport, and that the effect scales with x ∈ {5…20}. None of these follows from a single 4-unit chain: they require ensembles, copolymer statistics, and bulk free energies (out of scope by the task's own boundary; not simulated).
**Not separable with this model:** (i) stacking vs aggregation at chain length (registry impossibility, §5.5); (ii) the torsion-basin change vs side-chain packing change as co-drivers of aggregation (methyl truncation is matched but real C8/EH chains dominate interdigitation); (iii) any solvation/processing-solvent kinetics contribution (CPCM(toluene) is equilibrium, single-molecule); (iv) sequence effects of 3T-CN at *internal* positions or of two 3T-CN in one segment (only one terminal instance computed); (v) decomposition of the S1 intensity gain into transition-localization vs planarity contributions (8 roots, no natural-transition-orbital analysis was requested of the backend).

## 7. Verification ledger
- Constitution: formulas/site graphs (§2); junction atoms from manifest used for every torsion definition.
- Geometry sanity: element-order check in `extract_xtb` run (`job_28c07217…`, element_order_ok=true ×7); junction bonds 1.422–1.428 Å (xTB) → 1.435–1.437 Å (DFT).
- Stationary points: units Freq 0 imaginary ×3; chain/diad opt final-frame energies re-verified against stdout (`FINAL … OPTIMIZATION RUN DONE`).
- Electronic state: every quantum job declares charge/multiplicity; open-shell SPs converged (20–21 cycles); spin contaminations recorded (`s2_expectation` keys).
- Arithmetic: all derived quantities recompute from `analysis_evidence.json` + the two-line formulas in §4; `derived_scalars.json` embeds the inputs.
- Contract: `validate_output_contract` run before submission (see §8).

## 8. Output map
- `outputs/system_manifest.json`, `outputs/structures/`, `outputs/geoms_orca_in/` — build + xTB stage.
- `outputs/xtb_energies.json` — xTB Action scalar index (job ids inline).
- `outputs/execution_jobs/<job_id>/` — full provenance (request, stdout, artifacts) for every job in §3.
- `outputs/chain_orca/`, `outputs/diad_orca/`, `outputs/dimers/`, `outputs/diad_dimers/`, `outputs/diad_dimers_z45/` — geometries used downstream.
- `outputs/analysis_evidence.json` — 94-key raw parse; `outputs/derived_scalars.json` — every quoted comparison value.
- `report/results.json` — structured hypotheses/investigations/evidence/conclusions/limitations/reproducibility.
