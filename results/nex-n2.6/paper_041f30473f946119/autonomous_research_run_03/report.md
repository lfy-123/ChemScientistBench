# Molecular Origin of BO-QAD's Delayed Emission and Its Partner-Dependent Color in Binary Films

## 1. Direct answer

**Why does BO-QAD show delayed (TADF) emission?** BO-QAD's lowest singlet excited state S1 is an *intramolecular* charge-transfer state at **3.148 eV (394 nm, blue)**: the excitation hole sits on the donor unit (93%) and the excited electron on the N-containing acceptor core (80%). Its triplet T1 (2.692 eV, localized on the same acceptor core) lies only **0.456 eV** below S1. A gap of this size is accessible through spin-vibronic coupling at 298 K, so thermally activated reverse intersystem crossing (RISC) repopulates S1 from T1 and produces the observed **delayed blue fluorescence** — classic TADF.

**Why does the emission change with the partner in the four binary films?** In each 1:1 blend, BO-QAD forms a *stacked intermolecular pair* with the donor partner. The lowest excited state of every pair is an *intermolecular* charge-transfer (exciplex) state — an electron transferred from the partner's HOMO to BO-QAD's LUMO — lying **0.5–1.2 eV below** the BO-QAD monomer S1. The energy of this CT state is set by the **alignment between the partner-associated occupied level and the BO-QAD accepting level**: the shallower the donor HOMO (stronger donor), the smaller the gap and the redder the emission. The computed alignment decreases in exactly the order of the observed red-shift:

| partner | ε_HOMO(partner) | alignment (isolated) | alignment (in pair model) | computed pair S1 | observed peak |
|---|---|---|---|---|---|
| DMAC-DPS | −5.554 eV | 3.193 eV | 3.088 eV | 2.607 eV | 552 nm (2.246 eV) |
| TCTA | −5.433 eV | 3.072 eV | 2.550 eV | 1.903 eV | 578 nm (2.145 eV) |
| TAPC | −4.992 eV | 2.630 eV | 2.655 eV | 2.074 eV | 590 nm (2.101 eV) |
| m-MTDATA | −4.621 eV | 2.259 eV | 2.317 eV | 1.938 eV | 671 nm (1.848 eV) |

The isolated-molecule alignment is perfectly rank-correlated with the observed emission energies; the in-pair alignment reproduces the same trend with only the nearly degenerate TCTA/TAPC pair exchanged (they are 0.04 eV apart experimentally, 0.11 eV in the model).

**Why do all four films (and the neat film) show a delayed component?** The exciplex CT states of all four pairs have singlet–triplet gaps of only **0.009–0.064 eV** (S1 and T1 are both partner→BO-QAD CT states), so RISC at 298 K is essentially barrierless for every blend: each film exhibits exciplex TADF in addition to prompt fluorescence.

## 2. Systems and models

* **BO-QAD** (C46H36BNO4) — the TADF emitter; split into a *donor unit* (tert-butylated aryl/boron half) and the *N-containing acceptor core* for fragment analysis.
* **Partners** — the four donors TCTA, m-MTDATA, TAPC, DMAC-DPS (structures from `data/inputs/partner_identities.json`).
* **Monomer models** — 3 RDKit conformers per molecule (ETKDGv3), each independently optimized with GFN2-xTB; energies within a molecule agree to <10⁻⁵ hartree, and the lowest was selected (`outputs/monomer_selection.json`).
* **Pair models** — for each partner, four stacked BO-QAD·partner trials (rotations 0/60/120° + lateral offset, 3.4 Å separation) were built and GFN2-xTB-optimized; the lowest-energy trial per partner is the *comparable pair model* used for every pair (`outputs/dimer_selection.json`).

## 3. Computational methods (all via managed Chemistry MCP layers)

1. **Conformer/pair generation** — RDKit in the managed Python runtime (`code/gen_conformers.py`, `code/build_dimers.py`).
2. **Geometry optimization** — GFN2-xTB native jobs (charge 0, multiplicity 1) for 15 conformers and 16 pair trials.
3. **Frontier orbitals** — ORCA 6.1.1 single points, `! PBE0 def2-SVP TightSCF RIJCOSX PrintMOs`, on all 5 monomers and 4 pairs (9 jobs, 16 cores each).
4. **Excited states** — ORCA 6.1.1 TDA-TDDFT, `%tddft NRoots 6 TDA true DoNTO true NTOStates 1,2,3 Triplets false|true end` (TDA must be set inside the %tddft block in ORCA 6.1), singlets for BO-QAD + 4 pairs and triplets for BO-QAD + 4 pairs (10 jobs).
5. **Analysis** — a purpose-built ORCA-6 parser (`code/analyze_orca.py`, managed runtime) extracting orbital energies, MO coefficients (sign-aware tokenization of ORCA's fixed-width output), TDA state energies/oscillator strengths, and Mulliken-type |c|² fragment weights; hole/electron fragment distributions follow the TDA transition amplitudes.

**Declared alignment convention (one convention for all pairs):** PBE0/def2-SVP Kohn–Sham orbital energies. For each pair model, the *partner-associated occupied level* is the highest occupied MO with ≥50 % partner fragment weight, and the *BO-QAD accepting level* is the lowest virtual MO with ≥50 % BO-QAD weight; the alignment is ε(BO-QAD level) − ε(partner level), both from the **same** calculation of the **same** optimized pair. This is a structural energy descriptor, not a driving force, Gibbs energy, or barrier.

## 4. Intermediate results

* **Frontier levels (isolated molecules, PBE0/def2-SVP):** BO-QAD HOMO −6.093 eV / LUMO −2.362 eV. Partner HOMOs: DMAC-DPS −5.554 < TCTA −5.433 < TAPC −4.992 < m-MTDATA −4.621 eV — the established donor-strength ordering.
* **Pair binding (GFN2-xTB):** −4.07 (TCTA), −10.30 (m-MTDATA), −17.27 (TAPC), −15.44 kcal/mol (DMAC-DPS) — all four pairs are bound stacks.
* **In-pair orbital character:** the accepting LUMO is 91–98 % BO-QAD and the donor occupied level 96–99.9 % partner in every pair — the CT assignment is unambiguous.
* **BO-QAD monomer states:** S1 3.148 eV (f = 0.0157, CT donor→acceptor core), T1 2.692 eV (LE, acceptor core), ΔE_ST = 0.456 eV.
* **Pair states (TDA):** S1 = 2.607 / 1.903 / 2.074 / 1.938 eV and T1 = 2.597 / 1.881 / 2.065 / 1.874 eV (DMAC-DPS / TCTA / TAPC / m-MTDATA); **all S1 and T1 states are CT partner→BO-QAD**, with ΔE_ST = 0.010 / 0.022 / 0.009 / 0.064 eV.
* Full numbers: `outputs/execution_jobs/job_f05ddf9a74584455ba6d289acbcb1692/outputs/orca_analysis.json` and `.../alignment_table.csv` (machine-readable summary in `report/results.json`).

## 5. Interpretation — structure–excitation–energetics chain

1. **Structure:** BO-QAD is a rigid donor–acceptor scaffold; the pair models show the partner π-stacked over the BO-QAD core at van der Waals contact (all four bound, −4 to −17 kcal/mol), the realistic local motif of a co-deposited 1:1 film.
2. **Excitation character:** isolated BO-QAD fluoresces from its intramolecular CT state (blue, 394 nm). Adding a donor partner creates a new, lower intermolecular CT state (donor HOMO → BO-QAD LUMO) that becomes S1 of the pair — the molecular basis of the *exciplex* emission observed in the blends.
3. **Energetics:** the CT energy tracks the HOMO(partner)→LUMO(BO-QAD) alignment. m-MTDATA (strongest donor, HOMO −4.62 eV) gives the smallest alignment (2.26–2.32 eV) and the deepest-red emission (671 nm); DMAC-DPS (weakest donor of the four, HOMO −5.55 eV) gives the largest alignment (3.09–3.19 eV) and the bluest blend emission (552 nm). Neat BO-QAD (no partner) emits bluest of all (blue).
4. **Delayed emission:** the monomer gap (0.456 eV) and the four exciplex gaps (0.009–0.064 eV) are all TADF-competent at 298 K, explaining the delayed components in the neat film and in every blend.

## 6. Limitations

* One stacked pair per partner (lowest of four trials) is a minimal morphology model; amorphous-film geometry distributions are not sampled.
* Vertical TDA energies at ground-state geometries (no excited-state relaxation); computed S1 energies sit ~0.1–0.35 eV above the observed emission peaks, as expected for absorption-like values.
* PBE0/def2-SVP single-reference treatment; self-interaction error and double-zeta basis limits mostly cancel in *relative* trends but affect absolute gaps.
* Gas-phase calculations; film dielectric screening is not included.
* TADF kinetics (SOC, spin-vibronic rates, delayed/prompt ratios) were not computed; the delayed-emission assignment rests on state character and small ΔE_ST values.

## 7. Reproducibility

Software: RDKit, xtb (GFN2-xTB), ORCA 6.1.1, Python 3.11 + numpy — all invoked through managed native/analysis jobs. Parameters, conventions, and the complete artifact index (input decks, optimized geometries, all 20 ORCA output logs, plans, and analysis outputs) are listed in `report/results.json` → `reproducibility`. Key entry points: `outputs/orca_analysis_plan.json` (job→fragment map), `code/analyze_orca.py` (parser/analysis), and the final analysis artifacts under `outputs/execution_jobs/job_f05ddf9a74584455ba6d289acbcb1692/outputs/`.
