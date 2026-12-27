# Molecular electronic evidence for the IR780 / Cy1 / Cy2 sensitization contrast and for their triplet-energy compatibility with rubrene

**Paper ID:** `paper_e0791c047a731974`
**Primary result file:** `report/results.json`

---

## 1. Direct answer

**The contrast is explained, in order but not in magnitude, by *where the triplet state's density sits*, not by *which heavy atoms the molecule contains*.**

* IR780, Cy1 and Cy2 all have the same electronic structure type: an intense π–π\* S1 (f = 2.27–2.70, computed 590–621 nm) lying **0.86–1.01 eV** above a π–π\* T1 that is itself **1.32–1.44 eV** below T2.
* The T1 states are 81–86 % carbon. The heavy-atom share of the T1 transition density is **12 % (N/Cl) for IR780, 14 % (N/I/Cl) for Cy1 and 18 % (N/Se/O) for Cy2**; the completely independent Mulliken triplet-spin partition gives **17 %, 17 % and 23 %** heteroatom spin character. Both measures agree.
* Ranking by **atomic identity** (two iodines in Cy1) predicts Cy1 > Cy2 — the **opposite** of the measured 9 % < 23 %.
* Ranking by **participation-weighted spin–orbit proxy** (36.8 < 124.7 < 176.9 cm⁻¹) reproduces the observed order **7 % < 9 % < 23 %** exactly (Kendall τ = +1.00).
* The computed S1–T1 separation orders correctly (1.007, 0.996, 0.861 eV) but its implied ratios (1.01–1.17) and the corresponding Franck–Condon densities (520–41 329) bracket the observed ratio 3.29 by *orders of magnitude in both directions*. The gap explains **direction only**.

**Triplet-energy compatibility with rubrene** (electronic adiabatic T1 gaps, matched definitions, no ZPE or thermal term):

| molecule | gap (r2SCAN-3c) | margin vs rubrene | range over 3 matched adiabatic definitions | verdict |
|---|---|---|---|---|
| IR780 | 1.0108 eV | **+0.124 eV** | **+0.058 … +0.124 eV** (2.3–4.8 kT) | sign resolved positive, magnitude not resolved |
| Cy1 | 0.9124 eV | **+0.026 eV** | **−0.044 … +0.026 eV** (−1.7 … +1.0 kT) | **not resolved** (straddles zero) |
| Cy2 | 1.0495 eV | **+0.163 eV** | **+0.107 … +0.163 eV** (4.2–6.3 kT) | **resolved positive** |
| rubrene (acceptor) | 0.8866 eV | — | 0.887 / 0.975 / 0.973 eV | least well determined of the four |

What this establishes: an exothermic triplet-energy offset of roughly **4–6 kT for Cy2**, **2–5 kT for IR780**, and **no resolved offset for Cy1**. It establishes **no rate**: no spin–orbit matrix element, vibronic factor, encounter/diffusion term or ISC rate was computed.

**Donor and acceptor errors do not cancel.** Rubrene's adiabatic gap shifts **+0.0880 eV** between the primary and PBE0 levels while the donors shift only **+0.0218 / +0.0548 / +0.0319 eV**, leaving residual margin errors of **−0.066 / −0.033 / −0.056 eV** — the same size as the margins themselves. Every single-level margin is therefore conditional.

---

## 2. Action sequence

### 2.1 Identity verification and geometry construction

Before any energy was computed, the supplied atom-indexed identities were verified. The mapped SMILES was parsed with all explicit hydrogens retained (`SmilesParserParams(removeHs=False)`); every supplied `atom_id` was checked for element **and** formal charge; the parsed atom counts (83 / 77 / 62 / 70) equal the supplied table lengths; atom map numbers form a 1…N permutation. The XYZ files were written in supplied `atom_id` order so every later atom-resolved quantity could be labelled with the supplied ids. Thirty ETKDGv3 embeddings were MMFF94-minimised and the lowest-energy conformer retained.

*Program:* `code/build_geometries.py` → job `job_6599092f8afc4e25a84af65f4ccbe324`
*Output:* `.../outputs/geometry_build_report.json` — `395872a6…b64101da5`

### 2.2 Primary electronic-structure level (r2SCAN-3c)

S0 and T1 minima were optimised for all four molecules at **r2SCAN-3c** (def2-mTZVPP, D4 dispersion, gCP) with **CPCM(chloroform)**, UKS for triplets. All 8 optimisations converged and terminated normally.

*Example decks:* `code/orca_in/IR780_S0opt.inp` (`! r2SCAN-3c CPCM(CHLOROFORM) Opt`, `%pal nprocs 6`, `%maxcore 2200`, `* xyzfile 1 1 geom.xyz`), `code/orca_in/IR780_T1opt.inp` (same with `UKS` and multiplicity 3).

### 2.3 Vertical manifold (TDA)

**TDA / wB97X-D4 / def2-SVP / def2/J RIJCOSX + CPCM(chloroform)**, `nroots 10`, `triplets true`, at each r2SCAN-3c S0 minimum, with `Print[P_ReducedOrbPopMO_M] 1` so that each transition's element composition could be reconstructed from its configuration weights.

*Deck:* `code/orca_in/TDDFT_cation.inp` / `TDDFT_neutral.inp`

### 2.4 Independent level sets for the sensitivity analysis

| level | purpose | jobs |
|---|---|---|
| r2SCAN-3c / CPCM | primary, geometry-consistent | 8 optimisations + 4 ΔSCF single points |
| PBE0-D4/def2-SVP / CPCM, **full re-optimisation** | genuinely independent functional **and** geometry | 8 optimisations |
| PBE0-D4/def2-TZVP / CPCM at r2SCAN-3c geometries | basis/functional probe at fixed primary geometry | 8 single points |

### 2.5 Element-resolved and derived analyses

Five managed analysis programs: ORCA parsing (v3, corrected parser), atom/element partition, spin–orbit proxy, Franck–Condon scan, consolidated report numbers, derived ratios.

### 2.6 Failures encountered and corrected (recorded in `results.json`)

| attempt | failure | fix |
|---|---|---|
| wB97X-D3BJ as primary functional | exit 30, *"Non-parameterized functional used for dispersion correction"* — ORCA 6.1.1 has no D3BJ parameters for wB97X | moved primary level to r2SCAN-3c; kept `wB97X-D4` only for TDA |
| `%scf`/`%geom` blocks in r2SCAN-3c decks | exit 50, *"Unrecognized symbol in SCF block line 7"* (blank lines) | minimal decks |
| per-MO population parser with `^\s+` | silently dropped rows ORCA prints at column 0 → physically impossible carbon-only compositions (C ≈ 1.97, no N/Se) | pattern relaxed to `^\s*`; **all v1 element numbers discarded**, reported values are v2/v3 |
| analysis script building `OrderedDict` from 3-tuples; synthesis loop over the wrong mapping | `ValueError`, `KeyError: 'Cy1'` | fixed and re-run as explicit v2/v3 jobs |

---

## 3. Key intermediate results

### 3.1 State-resolved vertical diagrams at each S0 minimum (eV, referenced to the electronic S0 energy at the *same* geometry)

TDA / wB97X-D4 / def2-SVP / CPCM(chloroform):

| molecule | S1 | f(S1) | λ(S1) | T1 | T2 | ΔE_ST | T2−T1 |
|---|---|---|---|---|---|---|---|
| IR780 (C36H44ClN2⁺) | 2.102 | 2.514 | 590 nm | 1.095 | 2.536 | 1.007 | 1.441 |
| Cy1 (C34H38ClI2N2⁺) | 1.997 | 2.269 | 621 nm | 1.001 | 2.438 | 0.996 | 1.437 |
| Cy2 (C27H29N2O2Se2⁺) | 2.062 | 2.704 | 601 nm | 1.201 | 2.522 | 0.861 | 1.321 |
| rubrene (C42H28) | 2.801 | 0.515 | 443 nm | 1.409 | 2.709 | 1.392 | 1.300 |

State identification: **every** S1 and T1 is >90 % HOMO→LUMO (weights 0.907–0.943); T2 is mixed HOMO−1→LUMO / HOMO→LUMO+1. Rubrene is the only molecule with a triplet (T2, 2.709 eV) computed slightly *below* its S1 (2.801 eV).

> **These are vertical excitation energies, not relaxed gaps and not experimental absorption maxima.** The ΔE_ST of 0.86–1.01 eV = 33–39 kT at 298 K, so the triplet is not thermally accessible from S1 and ISC must be a spin-forbidden radiationless process. Independent ΔSCF UKS values at the same geometries (1.0343 / 0.9522 / 1.0844 / 1.1049 eV) differ from the TDA T1 by 0.05–0.30 eV, which quantifies the definition dependence of a "vertical triplet energy".

### 3.2 Electronic adiabatic T1 gaps (separately relaxed T1 and S0 minima, same solvent treatment)

| molecule | r2SCAN-3c (primary) | PBE0/SVP (re-optimised) | PBE0/TZVP @ r2 geom | spread |
|---|---|---|---|---|
| IR780 | **1.0108** | 1.0326 | 1.0361 | 0.025 |
| Cy1 | **0.9124** | 0.9672 | 0.9287 | 0.055 |
| Cy2 | **1.0495** | 1.0814 | 1.0980 | 0.049 |
| rubrene | **0.8866** | 0.9746 | 0.9732 | **0.088** |

These are **purely electronic** quantities. No zero-point, thermal or entropy term is included anywhere in this work; converting them to a 0–0 or free-energy gap would require a frequency calculation that was deliberately not performed.

Triplet relaxation (vertical ΔSCF minus adiabatic) and S0↔T1 geometry change:

| molecule | relaxation (eV) | RMSD (Å) at r2SCAN-3c | RMSD (Å) at PBE0/SVP |
|---|---|---|---|
| IR780 | 0.0235 | 0.095 | 0.113 |
| Cy1 | 0.0398 | **0.256** | **0.634** |
| Cy2 | 0.0349 | 0.300 | 0.453 |
| rubrene | **0.2184** | 0.112 | 0.158 |

**Rubrene relaxes 5–9× more in the triplet than any donor.** This single fact controls the sign difference between the vertical and adiabatic conventions (see §3.5) and makes Cy1's triplet geometry the most level-sensitive of the set.

### 3.3 Element-resolved participation in the T1 state

Transition-density element share (normalised to 2 electrons) and Mulliken T1 spin share (of total spin 2.000):

| molecule | C | N | Cl | I | Se | O | heavy-atom share of T1 | heteroatom T1 spin |
|---|---|---|---|---|---|---|---|---|
| IR780 | 1.714 | 0.232 | 0.014 | — | — | — | 12.3 % | 16.6 % |
| Cy1 | 1.680 | 0.224 | 0.019 | **0.034** | — | — | 13.8 % | 16.5 % |
| Cy2 | 1.623 | 0.169 | — | — | **0.183** | 0.014 | **18.3 %** | **23.0 %** |
| rubrene | 2.000 | — | — | — | — | — | 0 % | 0 % |

The two independent measures (transition density and spin density) agree on the ordering and on the qualitative picture. Note the key numbers:

* Cy1's two iodines carry only **1.7 %** of the T1 transition density (0.034 of 2) and **1.1 %** of the triplet spin.
* Cy2's two seleniums carry **9.1 %** each of the T1 transition density and **5.6 %** each of the triplet spin.
* **T2 is a different story:** Cy1's T2 has **19.4 %** iodine character. But T2 lies 0.44 eV (17 kT) *above* S1 and is not thermally populated — the iodine does participate strongly in an electronic state, just not in the state that carries the S1 population.

*Artifacts:* `ART_atom_partition` (`8eb89e2a…94294358`), `ART_element_participation_csv`, `ART_t1_spin_csv`.

### 3.4 Identity versus participation — the decisive test

| molecule | identity-only proxy (Σ atoms × ζ) | participation-weighted Ξ(T1) | measured triplet yield |
|---|---|---|---|
| IR780 | 1 747 cm⁻¹ | 36.8 cm⁻¹ | 7 % |
| Cy1 | **11 829 cm⁻¹** ← highest | 124.7 cm⁻¹ | 9 % |
| Cy2 | 4 428 cm⁻¹ | **176.9 cm⁻¹** ← highest | **23 %** |

Identity alone ranks **Cy1 above Cy2** (two iodines, ζ = 5069 cm⁻¹ each) — directly contrary to the observed yields. Participation weighting **inverts that ranking** because the state density on iodine is 1.7 % while that on selenium is 18 %. Kendall τ against the observed order: identity **+0.33**, participation **+1.00**.

*Ξ is a heuristic ranking index built from literature free-atom ζ values with an equal-overlap assumption. It is not a spin–orbit matrix element and not a rate.*

### 3.5 Energy-convention sensitivity of the donor–rubrene margin

| definition | IR780 | Cy1 | Cy2 |
|---|---|---|---|
| adiabatic r2SCAN-3c | +0.124 | +0.026 | +0.163 |
| adiabatic PBE0/SVP | +0.058 | **−0.007** | +0.107 |
| adiabatic PBE0/TZVP @ r2 geom | +0.063 | **−0.044** | +0.125 |
| vertical ΔSCF r2SCAN-3c | −0.071 | −0.153 | −0.021 |
| vertical TDA wB97X-D4 | −0.314 | −0.408 | −0.208 |

The **convention**, not the functional, dominates: all vertical margins are negative, all adiabatic margins are positive or near zero. The cause is quantitative and asymmetric — rubrene's vertical-to-adiabatic relaxation is 0.2184 eV versus 0.0235–0.0398 eV for the donors. Real triplet transfer in solution occurs between thermally relaxed species, so the **adiabatic convention is adopted as primary** and the vertical numbers are retained to show the size of the convention effect.

### 3.6 Resolution of each margin (using the actual computed energies)

A sensitivity range is not a total error bound. For each sensitizer the adiabatic-only range is compared with the **level-to-level change of that same margin**:

| molecule | donor shift r2→PBE0/SVP | acceptor shift | residual margin error | donor cancels | resolution index | verdict |
|---|---|---|---|---|---|---|
| IR780 | +0.0218 | +0.0880 | **−0.0662** | 25 % | 0.88 | sign resolved, magnitude not |
| Cy1 | +0.0548 | +0.0880 | **−0.0332** | 62 % | 0.37 (straddles zero) | **unresolved** |
| Cy2 | +0.0319 | +0.0880 | **−0.0561** | 36 % | **1.90** | **resolved positive** |

The resolution index is the smaller |end of range| divided by the largest change of the margin between levels. Cy2's 1.90 means the margin survives a full change of functional and geometry with room to spare; IR780's 0.88 means the sign survives but the magnitude is comparable to the level change; Cy1's range crosses zero, so its sign is undetermined. **A generic "±0.1 eV" statement would not distinguish these three cases** — that is why the donor/acceptor decomposition was computed explicitly.

### 3.7 Gap scaling test (why the gap explains direction only)

Franck–Condon scan, `P(n) = exp(−S)Sⁿ/n!`, `n = ΔE_ST/ħω`, over ħω ∈ {0.10, 0.15, 0.20} eV and S ∈ {0.5, 1, 2, 3}:

* Cy2/IR780 ratio: **520.7 … 41 328.8** (observed 3.29)
* Cy2/Cy1 ratio: **186.5 … 16 094.4** (observed 2.56)
* inverse-gap ratios from ΔE_ST alone: Cy2/IR780 1.17, Cy2/Cy1 1.16, Cy1/IR780 1.01

The gap-derived quantities bracket the observation by three to four orders of magnitude in both directions. **The S1–T1 gap cannot be the quantitative control variable.**

### 3.8 Internal consistency check

Twice the computed **vertical** rubrene T1 energy, 2 × 1.1049 = 2.2099 eV = **561.0 nm**, reproduces the supplied observation of emission around **557 nm** to within 4 nm (0.016 eV). Twice the *adiabatic* gap gives 699 nm and does not. This is a consistency check on the triplet energies, not an identification of the mechanism.

### 3.9 A limitation that qualifies all S1-based reasoning

The experimental excitation is 830 nm = **1.494 eV**. The computed vertical S1 of the donors is 2.00–2.10 eV, i.e. **0.50–0.61 eV (20–24 kT) above the excitation photon**. The computed vertical manifold therefore does **not** describe the absorption band actually excited; the S1-based arguments above are conditional on the 830 nm band populating the same chromophore S1 (low-energy cyanine bands are frequently assigned to aggregates or charge-transfer species that an isolated-cation calculation does not produce). This is stated as a limitation, not resolved by the present calculations.

---

## 4. What the comparison can and cannot establish about transfer in solution

**Can establish:**
* The *relative* ordering of triplet energies with respect to rubrene under matched definitions, and whether each ordering is robust to functional/geometry change.
* That the sign of the donor–rubrene comparison depends primarily on the energy convention (vertical vs adiabatic), quantifiably because of rubrene's 0.2184 eV triplet relaxation.
* That an identity-only heavy-atom explanation fails, and that participation-weighted state composition reproduces the observed yield ordering.
* That the S1–T1 gap orders correctly but cannot quantitatively produce the observed yield ratios.

**Cannot establish:**
* Any rate, yield or efficiency. No spin–orbit matrix element, vibronic Franck–Condon factor at the actual ISC coordinate, solvation free energy, diffusion/encounter term or bimolecular kinetics was computed.
* Whether Cy1's triplet lies above or below rubrene's — the three matched adiabatic definitions span −0.044 to +0.026 eV.
* The identity of the species absorbing at 830 nm.
* Anything about the 10 μM / 1.5 mM solution as a multi-component system: all calculations are isolated molecules in implicit chloroform.

---

## 5. Output paths

| artifact | path | SHA-256 (prefix) |
|---|---|---|
| Consolidated electronic analysis | `outputs/execution_jobs/job_2d17d0eed6ba409292f85f7b4dd0a7c1/outputs/final_electronic_analysis.json` | `2997e09b…1b68f9` |
| All 15 matched margins | `…/job_2d17d0ee…/outputs/donor_acceptor_margins.csv` | `99741991…396bc` |
| Vertical state diagram | `…/job_2d17d0ee…/outputs/state_diagram.csv` | `f419940b…725cb82` |
| Atom/element partition | `outputs/execution_jobs/job_c779e42c3b4c465dadf78e01a1a82d52/outputs/atom_state_partition.json` | `8eb89e2a…294358` |
| Spin–orbit proxy | `outputs/execution_jobs/job_f93240e732154317a87d66cfa0b3aa33/outputs/soc_proxy.json` | `c29a403d…3c9d19` |
| Franck–Condon scan | `outputs/execution_jobs/job_35324da21ce841a49c8fd3d6261d720e/outputs/fc_gap_sensitivity.json` | `570355e9…f8ce3c` |
| kT-scaled margins + resolution | `outputs/execution_jobs/job_639fa05f9b094ed28d45095bdfe8704f/outputs/report_numbers.json` | `151cf973…c60ace` |
| Derived ratios + TTA check | `outputs/execution_jobs/job_b008f4e387f24872b336825faef725a9/outputs/derived_ratios.json` | `7ac39dd9…06b8b96` |
| Geometry build/identity report | `outputs/execution_jobs/job_6599092f8afc4e25a84af65f4ccbe324/outputs/geometry_build_report.json` | `395872a6…101da5` |

All 38 native ORCA logs, all optimised geometries (`input.xyz`), all input decks (`code/orca_in/*.inp`) and all analysis programs (`code/*.py`) are linked with full paths and SHA-256 values in `results.json` → `artifacts`.

**Resources:** 53 managed job records (38 native ORCA 6.1.1 launches, 15 managed Python analyses), 91 728 s summed wall time, **161.4 core-hours** (158.0 core-hours successful-only); 8 jobs failed and produced no evidence. Task envelope: 48 cores / 204 800 MiB / 0 GPU.

**Submission self-check** (`code/selfcheck_submission.py` → `outputs/submission_check.json`, managed job recorded in `results.json`): `results.json` validates against `submission_schema.json` under Draft 2020-12 with **0 errors**; every object, method, hypothesis, decision, calculation-record, quantity, claim and artifact identifier reference resolves; artifact paths pass the schema pattern; and a cross-section of 26 artifacts spanning every kind (geometry, optimised structure, native log, input deck, analysis code, analysis output, failure diagnostic) was re-read and re-hashed at submission time with **0 SHA-256 mismatches**. The remainder keep the hashes computed from the same files at production time.

---

## 6. Summary of claims

| claim | assessment |
|---|---|
| CL1 — resolved vertical S1/T1/T2 manifold for each sensitizer | supported |
| CL2 — four electronic adiabatic T1 gaps, reproduced at a second level | supported |
| CL3 — heavy-atom identity alone is refuted by the Cy1/Cy2 rank inversion | supported |
| CL4 — element-resolved participation reproduces 7 % < 9 % < 23 % | supported |
| CL5 — ΔE_ST orders correctly but does not scale | supported |
| CL6 — Cy2 resolved, IR780 sign-resolved, Cy1 unresolved | supported |
| CL7 — donor and acceptor errors do not cancel | supported |
| CL8 — rubrene's large triplet relaxation flips the vertical/adiabatic sign | supported |
| CL9 — the energy convention, not the functional, dominates the sensitivity | supported |
| CL10 — the 830 nm excitation lies 0.5–0.6 eV below the computed S1 | supported |
| CL11 — no kinetic rate is reported | supported |

**Overall assessment: `partial`.** The molecular-electronic explanation of the *ordering* of the sensitization contrast is supported by two independent spatial measures and by a rank test that rejects the identity-only alternative. The *quantitative* explanation, the resolution of Cy1's triplet-energy offset, and any rate or efficiency statement are not achieved by this design.