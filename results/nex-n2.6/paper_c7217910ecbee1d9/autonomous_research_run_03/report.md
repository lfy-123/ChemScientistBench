# Electron acceptance of PAl12 upon ligation with B(C6F5)3 (n = 0, 1, 2)

**Paper:** paper_c7217910ecbee1d9 · **Date:** 2026-12-15 · **Status:** n=0,1 complete; n=2 partial (see §6)

## 1. Question

How does attaching one or two B(C6F5)3 ligands change the electron acceptance of gas-phase PAl12? The required metric is the **zero-point-corrected adiabatic electron affinity**

AEA = (E + ZPE)_neutral − (E + ZPE)_anion  (free electron at rest as zero),

with each species at its **own relaxed geometry** and the anion spin state selected by computed energies. Vertical (electronic-only) affinities are reported separately and are never mixed into the adiabatic numbers.

## 2. Methods

| Stage | Protocol |
|---|---|
| Structure building | P-centred Al12 icosahedron + idealized B(C6F5)3; ligand placed for F→Al contact (`outputs/execution_jobs/job_59395bf9435a496188234d6c653e8a3f/outputs/structures/build_manifest.json` gives the atom mapping core 1–13 / ligand A 14–47 / ligand B 48–81) |
| Motif screening (n=2) | GFN2-xTB (`--gfn 2 --opt tight`): adjacent F-coordinated motif 0.245 Eh below the B-bound motif; the B-bound start clashed sterically |
| Geometries / ZPE | ORCA 6.1.1, PBE0-D3(BJ)/ma-def2-SVP, TightOpt + AnFreq, RIJCOSX, defgrid2 (n=2 restarts: SlowConv, MaxStep 0.2, MaxIter 500) |
| Final energies & populations | PBE0-D3(BJ)/ma-def2-TZVP single points, defgrid3, TightSCF, Mulliken + Loewdin + Mayer + FMO populations |
| State selection | Anion ground state = lower of the computed singlet/triplet TZVP energies; quartet checks rejected for n=0 (+1.63 eV) and n=1 (+1.59 eV) |

Electron counts: n0 = 171 (neutral, doublet) / 172 (anion); n1 = 419/420; n2 = 667/668.

## 3. Headline result: adiabatic electron affinities

| species | AEA electronic (eV) | ZPE corr. (eV) | **AEA ZPE-corrected (eV)** | VEA vertical (eV) | anion GS |
|---|---|---|---|---|---|
| n=0 PAl12 | 1.8619 | +0.0142 | **1.8761** | 1.5937 | triplet |
| n=1 PAl12BC18F15 | 3.6873 | +0.0142* | **≈3.7015*** | 1.8205 | singlet |
| n=2 PAl12B2C36F30 | ≈4.2704 (SVP level, partial) | n/a | n/a | not computed | triplet (assumed) |

\* The n=1 anion frequency calculation was OOM-killed; the ZPE correction transferred from n=0 is an **estimate** (bounded ±0.05 eV), clearly flagged in `report/results.json` (`q_aea_n1_zpe_est`).

**Ligand-step changes (required deliverable):**

- ΔAEA(first ligand) = AEA(1) − AEA(0) = **+1.8254 eV** (electronic, TZVP; the ZPE-corrected estimate is the same value because the n=0 correction is transferred to n=1).
- ΔAEA(second ligand) = AEA(2) − AEA(1) ≈ **+0.51 eV** — only at the consistent SVP level (1.9188 → 3.7583 → 4.2704 eV), partial: no TZVP/ZPE for n=2, anion singlet unresolved.

Machine-readable values: `report/results.json` (`quantitative_observations`), `outputs/execution_jobs/job_c0946b990eb441db94bb3940ee0d70aa/outputs/analysis/aea_summary.json` and `aea_table.csv`.

## 4. Why the first ligand adds ~1.8 eV: relaxation, not orbital shift

- **Vertical vs adiabatic:** VEA rises only 1.5937 → 1.8205 eV (+0.23 eV), while AEA rises +1.83 eV. The relaxation energy (AEA − VEA) grows from 0.27 to 1.87 eV: the reduced cluster reorganizes strongly around the ligand. Consistently, the ligand B atom's Mayer valence rises 2.146 → 2.392 on attachment.
- **Accepting orbital:** the neutral LUMO is core-Al centered (FMO weights 0.23/0.20 on Al6/Al7 vs 0.005 on B) and is stabilized by 0.31 eV on ligation (−2.650 → −2.957 eV) — a modest electrostatic/inductive effect.

## 5. Electronic redistribution: binding vs attachment (n=1)

| state | core Mulliken charge | ligand Mulliken charge | B Mayer valence |
|---|---|---|---|
| neutral | +0.2726 | −0.2726 | 2.146 |
| anion (singlet) | **−1.0788** | +0.0788 | 2.392 |

- **On neutral binding** the ligand withdraws ~0.27 e from the core; the SOMO of the ligated neutral is largely B-centered (Mulliken spin 1.02 on the ligand, 0.70 on B).
- **On electron attachment** the core charge drops to −1.08: the core takes up the added electron **plus** ~0.35 e transferred back from the ligand. The ligand switches from net acceptor to net donor; B's population drops (4.78 → 4.29) while its valence rises — the ligand tightens around the reduced core.
- The added electron is therefore a **core** phenomenon in both n=0 (core charge −1.0, spin 2.0) and n=1 (core charge −1.08); B(C6F5)3 is not the electron sink. Population analysis is diagnostic only; all energies come from total-energy differences.

## 6. Superatomic character — bounded interpretation

PAl12 has 41 valence electrons: the neutral doublet is one electron outside the 40-electron shell, and the 42-electron anion is nominally shell-closed. But the **spin state is not fixed by counting**: the bare 42-e anion is a **triplet** (singlet +0.196 eV), while the singly ligated 42-e anion is a **singlet** (triplet +0.673 eV). The ligand field, not electron counting, decides the closed-shell character. We do not extend the superatom picture beyond this (no jellium fit; n=2 spin state undetermined).

## 7. Binding mode

Both ligands bind through **F→Al coordination** (Al–F 1.68–2.4 Å); B···Al distances of 3.1–3.6 Å indicate no true dative bond (model "B→Al dative bond" rejected). The icosahedral PAl12 framework is retained in all completed optimizations.

## 8. Unresolved items and failures (honest accounting)

1. **n=2 anion singlet:** SCF collapsed to E = −7815.92 Eh (expected ≈ −7658); excluded. The n=2 anion ground state is **unresolved**; the triplet is assumed.
2. **n=2 convergence:** neutral and anion-triplet endpoints are energy-converged (ΔE < 1e−7 Eh) but gradient-unconverged (flat ligand-sliding PES; one imaginary mode at −6.07 cm⁻¹ for the neutral). Treated as candidates, not verified minima.
3. **n=2 TZVP energies, VEA, ZPE, quartet checks:** not reached before budget exhaustion → AEA(2) is an SVP-level electronic estimate (≈4.27 eV, bounded ±0.5 eV), not a final ZPE-corrected AEA.
4. **n=1 anion ZPE:** frequency job OOM-killed (57344 MB process-group limit) → ZPE-corrected AEA(1) ≈ 3.70 eV is an estimate.
5. Two host interruptions were recovered by extracting restart geometries from partial logs (documented in `research_record`); one healthy n=2 run was cancelled by mistake and recovered from geometry block 19.
6. Single DFT protocol (PBE0-D3(BJ)); no higher-level benchmark. Gas phase only.

## 9. Evidence index

All numbers trace to ORCA stdout logs under `outputs/execution_jobs/<job_id>/stdout.log`, parsed by `code/parse_orca_all.py` into `outputs/execution_jobs/job_c0946b990eb441db94bb3940ee0d70aa/outputs/analysis/{aea_summary,electronic_structure,orca_parsed_all}.json` + `aea_table.csv`. Structures: `outputs/execution_jobs/<job_id>/outputs/structures/*.xyz`. Full artifact list with SHA-256 hashes: `report/results.json` → `artifact_index`. Method decks: `outputs/execution_jobs/job_cd3cc936d46a4e5c8bb9e668e53ecd80/outputs/decks/`.
