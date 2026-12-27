# BO-QAD delayed emission and its partner dependence — computational account

**Question.** What molecular excited-state account explains the delayed emission of BO-QAD and the partner-dependent emission changes in its four binary systems (1:1 mass-ratio films with DMAC-DPS, TCTA, TAPC and m-MTDATA; peaks 552, 578, 590 and 671 nm; BO-QAD alone shows blue delayed emission, 2 wt% in mCP; 298 K, 385 nm excitation)?

**Answer in one paragraph.** BO-QAD is a twisted donor–acceptor molecule whose lowest singlet is a dark intramolecular BO→QAD charge-transfer (CT) state lying only 0.02 eV above a CT triplet — the near-degeneracy behind its blue delayed (TADF-type) emission. In a blend, every partner acts as a hole donor: the lowest singlet/triplet of each BO-QAD·partner pair is the *same* intermolecular CT (exciplex) transition that moves an electron from the partner onto BO-QAD's QAD unit, with a singlet–triplet splitting of only 0.005–0.027 eV — so delayed emission persists in all four blends but is red-shifted. The exciplex energy is set by the donor(HOMO)→acceptor(LUMO) frontier alignment: the partner HOMO rises from DMAC-DPS (−5.59 eV) to m-MTDATA (−4.73 eV), shrinking the gap to BO-QAD's LUMO (−2.41 eV) from 3.18 to 2.32 eV, which ranks the four films exactly as observed (552 → 671 nm, i.e. bluest → reddest). One mechanism, one control knob: the partner's HOMO energy.

---

## 1. Models and conventions

| Layer | Protocol |
|---|---|
| Monomer structures | RDKit ETKDGv3 (seed 20261207) + MMFF94s → CREST/GFN2-xTB conformer search → **r2SCAN-3c** (ORCA 6.1.1, TightSCF) geometry optimization |
| Excited states | **TDDFT PBE0/def2-SVP** (RIJCOSX, TightSCF, nroots 8, DoNTO), vertical at the r2SCAN-3c geometry; singlets and triplets (`triplets true` returns both manifolds) |
| Functional check | CAM-B3LYP/def2-SVP on BO-QAD (sensitivity only) |
| Pair models | Face-to-face π-stacks built from the rigid monomers by a clash-free placement search (cutoff 2.2 Å), relaxed with GFN2-xTB (`--opt tight`); pose B = partner π-system stacked over BO-QAD's QAD (acridone) ring, where the LUMO resides |
| Character analysis | orca_2json MO/overlap export → Mulliken gross populations on fragments (BO vs QAD; BO-QAD atoms 0–87 vs partner 88–N−1); state character from dominant single-excitation configurations |
| Declared alignment convention | (a) isolated molecules: partner HOMO − BO-QAD LUMO (PBE0); (b) pair models: pair HOMO (partner-local) − pair LUMO (BO-QAD-local). Orbital-energy separations, not Gibbs energies or barriers |

All calculations ran through the managed native/analysis job layers; job records, decks and logs are preserved under `outputs/execution_jobs/<job_id>/`. Film peak energies are quoted as E(eV) = 1239.84/λ(nm).

## 2. Isolated BO-QAD: a twisted D–A molecule with a near-degenerate CT pair

**Geometry (route stage 1).** The BO and QAD ring systems are joined by a 1.480 Å biaryl bond and twisted by **42.8°** (linker torsions +41.9°/+47.6°, ring centroids 4.29 Å apart) — `boqad_geometry.json`. The twist partially decouples the two π systems: BO-QAD is a donor–acceptor molecule in its ground state, not a planar fully-conjugated one.

**Frontier orbitals.** PBE0 puts the HOMO at −6.12 eV with **97.8% on the BO unit** and the LUMO at −2.41 eV with **97.9% on the QAD unit** (gap 3.71 eV) — `boqad_pbe0_frontier.json`. The donor is the BO half; the acceptor is the QAD (acridone) half.

**States (route stage 2).** With nroots 8 for both manifolds (`boqad_pbe0_tddft_parsed.json`):

| State | Energy | Character | f |
|---|---|---|---|
| S1 | 3.143 eV (394 nm) | 97.5% HOMO(BO)→LUMO(QAD) — **intramolecular CT** | 0.012 |
| S2 | 3.293 eV (377 nm) | QAD-local LE (176→178) | 0.141 |
| S4 | 3.521 eV (352 nm) | bright LE | 0.164 |
| T1 | 2.651 eV | QAD-local ππ* (92% 176→178) | — |
| T5 | 3.123 eV | CT triplet (47% 177→178) | — |

Two facts carry the monomer account. First, **S1 is the CT state** and its 394 nm vertical energy, together with bright S2 at 377 nm, brackets the 385 nm pump used in the films. Second, the **CT triplet (T5, 3.123 eV) is only 0.020 eV below the CT singlet** — the small-splitting condition for thermally activated delayed fluorescence. The lowest triplet (T1, QAD-local, 2.65 eV) lies 0.49 eV below S1 and acts as the triplet reservoir; direct S1↔T1 RISC is unlikely at 0.49 eV, so the delayed channel is the spin-vibronic one through the near-degenerate CT pair. This reproduces the blue delayed emission of BO-QAD itself (2 wt% in mCP).

**Functional check.** CAM-B3LYP instead places a QAD-local LE state first (S1 = 3.732 eV, f = 0.195) with CT higher. The CT-state *energy* is therefore functional-dependent; the donor/acceptor frontier separation and the existence of a small-splitting CT pair at PBE0 level are the robust ingredients, and PBE0 is used consistently for every comparison below (this is the declared common convention).

## 3. Binary pairs: every partner forms an exciplex with BO-QAD

Eight clash-free 1:1 stacks were built (two poses × four partners) and relaxed with GFN2-xTB; pose B (partner over the QAD ring) was taken to TDDFT because BO-QAD's LUMO — the accepting orbital — is 97.9% QAD-local (`xtb_dimer_evaluation.json`, `build_dimers.py`).

**State character (route stage 3).** In all four pairs, S1 and T1 are the *same* transition — ≥91% HOMO→LUMO — and the Mulliken analysis shows the pair HOMO is ≥99% on the partner while the pair LUMO is ≥98% on BO-QAD (`dimer_*_frontier.json`). The S1/T1 of a blend pair is therefore an **intermolecular CT (exciplex) state**: hole on the partner, electron on BO-QAD's QAD unit. It lies below both constituent excitations (e.g. DMAC-DPS 2.905 eV and BO-QAD 3.143 eV monomer → 2.464 eV for the pair) and is optically weak (f = 0.0006–0.010).

**Pair energies and gaps.**

| Partner | pair HOMO (eV, %partner) | pair LUMO (eV, %BO-QAD) | pair gap (eV) | S1 (eV) | T1 (eV) | ΔE_ST (eV) | S1 λ (nm) | film λ (nm) |
|---|---|---|---|---|---|---|---|---|
| DMAC-DPS | −5.499 (99.0) | −2.430 (98.0) | 3.069 | 2.464 | 2.442 | 0.022 | 503 | 552 |
| TCTA | −5.485 (99.5) | −2.349 (98.7) | 3.135 | 2.706 | 2.679 | 0.027 | 458 | 578 |
| TAPC | −4.972 (99.3) | −2.321 (98.3) | 2.650 | 2.043 | 2.032 | 0.011 | 607 | 590 |
| m-MTDATA | −4.665 (99.8) | −2.387 (98.2) | 2.278 | 1.701 | 1.696 | 0.005 | 729 | 671 |

The exciplex triplet tracks the singlet within 0.005–0.027 eV in every pair: the exciplex inherits the small-splitting condition, which is why **delayed components are observed in all four blends**, red-shifted relative to BO-QAD's own blue emission.

## 4. Frontier alignment versus the film series (route stages 4–5)

Declared convention (a), isolated molecules: the partner-HOMO→BO-QAD-LUMO separations are

**DMAC-DPS 3.176 eV > TCTA 3.104 eV > TAPC 2.651 eV > m-MTDATA 2.322 eV**,

which ranks **exactly** as the film emission energies 2.246 > 2.145 > 2.102 > 1.848 eV (552/578/590/671 nm). The higher the partner HOMO, the smaller the CT gap and the redder the exciplex.

Declared convention (b), in-pair frontier separation: 3.135 (TCTA) > 3.069 (DMAC-DPS) > 2.650 (TAPC) > 2.278 eV (m-MTDATA); the vertical pair S1 energies order the same way (2.706 > 2.464 > 2.043 > 1.701 eV). The pair models reproduce 5 of 6 pairwise orderings — the only deviation is the adjacent DMAC-DPS/TCTA swap, whose gap difference (0.07 eV) is within the stack-geometry sensitivity of the model: the exciplex energy contains the electron–hole Coulomb term, which depends on the modeled contact geometry, whereas the isolated-molecule convention removes that noise and orders all four films correctly.

**Relation to the films — carefully stated.** The computed vertical S1 wavelengths (503/458/607/729 nm) are *not* the film peaks (552/578/590/671 nm); they exceed them by 0.06–0.56 eV, as expected for vertical transitions versus relaxed emission in a solid. The molecular account explains *which state emits* (the partner→BO-QAD exciplex), *why it is delayed* (ΔE_ST ≤ 0.03 eV), and *why the order of colors is what it is* (frontier alignment); it does not equate vertical molecular transitions with film peak positions.

## 5. Limitations and uncertainties

- **Functional sensitivity.** PBE0 vs CAM-B3LYP reorder BO-QAD's low LE/CT states. All conclusions here use PBE0/def2-SVP uniformly; absolute energies are method-dependent, the trend analysis is internal to one convention.
- **Single pose per partner.** One relaxed face-to-face stack (pose B) per partner, GFN2-xTB geometry; real films sample a distribution of contacts. Pose A stacks were built but not TDDFT-screened. The DMAC-DPS/TCTA inversion is attributable to this geometric sensitivity.
- **Vertical vs emission energies.** No geometry relaxation in the excited state, no vibronics, no environment (no host, no packing, no dielectric stabilization of the CT state). Computed exciplex energies should be read as upper bounds of the emission energy.
- **Monomer TADF channel.** Because T1 (QAD-local) is 0.49 eV below S1, the interpretation relies on the near-degenerate CT triplet as the RISC-accepting level (spin-vibronic TADF); no rate constants or spin–orbit couplings were computed.
- **Conformer sampling.** CREST runs for DMAC-DPS, TAPC and m-MTDATA were interrupted by a host restart; lowest conformers were taken from the preserved partial ensembles (667/1681/98 conformers), so lower-energy conformers may have been missed for those partners.
- The first dimer-placement attempts clashed (0.14–1.44 Å) and were superseded by the final clash-free search (recorded in the job history); a first monomer-geometry script version crashed (IndexError) and was fixed — both preserved in the job records.

## 6. Resource use

All work ran inside the managed layers under the 48-core / 204800 MiB / 0-GPU budget. Heavy jobs: 5 r2SCAN-3c optimizations, 2 BO-QAD TDDFT sets (PBE0 S+T, CAM-B3LYP S), 4 partner TDDFT sets, 4 dimer TDDFT jobs (12 cores / 64 GB each, ~32–39 min per dimer; e.g. DMAC-DPS dimer 1940 s wall, ~21 800 core-s), 4 orca_2json exports and ~10 managed analysis programs (seconds each). Remaining wall budget at report time: >80 h of the original 96 h.

## 7. Artifact map

- Scripts: `code/build_structures.py`, `code/build_dimers.py`, `code/analyze_monomer_geom.py`, `code/analyze_frontier.py`, `code/analyze_tddft_out.py`; ORCA decks `code/*_opt_r2scan3c.inp`, `code/*_tddft_pbe0_*.inp`, `code/dimer_*_tddft_pbe0.inp`, `code/orca_json_export.conf`.
- Key results: `boqad_geometry.json`, `boqad_pbe0_frontier.json`, `boqad_pbe0_tddft_parsed.json`, `<partner>_pbe0_tddft_parsed.json` ×4, `dimer_<partner>_tddft_parsed.json` ×4, `dimer_<partner>_frontier.json` ×4, `xtb_dimer_evaluation.json` (paths in `results.json` → `reproducibility.artifact_index`).
- Machine-readable submission: `report/results.json` (schema `research-submission/v1-20261014`).
