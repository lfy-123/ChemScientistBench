# Ground-state electronic structure and bonding of neutral complex4 (C87H72Cl2N2NiO)

**Research question.** What ground-state electronic and bonding model is supported for the supplied nickel carbaporphyrinoid complex4, and what oxidation-state interpretation follows?

**Paper:** `paper_72822e4ddb5d9b11`. Machine-readable companion: `report/results.json` (identical conclusions).

---

## 1. Direct answer

The supported ground-state description is a **closed-shell singlet (¹A₁-type) low-spin d⁶ nickel center** in a **six-coordinate N₂C₂NiCl₂ environment**:

- **Equatorial:** the fused carbaporphyrinoid acts as a **dianionic N₂C₂ chelate** — two amide-type pyrrolic N (Ni–N 2.005 Å) and two carbanion-type meso-adjacent C (Ni–C 1.894 Å) — essentially planar (Ni displaced 0.001 Å from the donor plane).
- **Axial:** **two chloride ligands**, both bound and retained, in a strongly distorted *trans* arrangement (Ni–Cl 2.162 Å both; Cl–Ni–Cl 168.6°).
- **Formal valence bookkeeping:** neutral complex = 2 × Cl⁻ + macrocycle²⁻ + **Ni(IV), d⁶, S = 0**. The competing Ni(II)-type descriptions (triplet diradical-ligand, quintet) lie **28–34 kcal/mol** and **67–75 kcal/mol** above the singlet and are excluded.
- **Physical-bonding character (QTAIM, not bond counts):** every Ni–donor interaction is a **closed-shell coordinate bond** — BCP Laplacian ∇²ρ > 0 and total energy density H(ρ) > 0, with ρ(Ni–C) 0.133 > ρ(Ni–Cl) 0.090 > ρ(Ni–N) 0.086 au — while the chelate framework itself is shared-shell covalent (flanking C33–C49 / C17–C59 BCPs: ρ = 0.318 au, ∇²ρ < 0, H < 0).
- **Oxidation-state limit:** Ni(IV) is a **formal** label only. The computed electron partition is fractional and partition-dependent (Mulliken q(Ni) = −1.15 at R2SCAN-3c vs −0.01 at B3LYP-3c), and partition-invariant basin (Bader/ADCH) charges could not be obtained on this platform. The electronic structure identifies the *state* (LS d⁶ closed shell) firmly, the *integer physical charge* not.

The meso carbonyl stays a closed-shell **ketone** in every state examined (Mayer 1.966, shared-shell BCP, no spin anomaly); it is not the non-innocent redox site.

---

## 2. Action sequence (what was run, in order)

| # | Action / job | Key ids | Result used |
|---|---|---|---|
| 1 | Read supplied identity (`data/complex4_identity.json`, 165 atoms, 185 edges) | — | basis for construction |
| 2 | 3D build from adjacency: Kekulé perfect matching → RDKit ETKDGv3 embedding of 163-atom skeleton → planar projection of NiN₂C₂ → geometric *trans*-Cl | `job_96888c37843147289ee2fe298f93a326`, key `build3d-complex4-v10` | `outputs/complex4_3d_template.xyz` |
| 3 | GFN2-xTB tight optimizations, M = 1/3/5 (678 electrons → odd multiplicities only) | `job_05e93055…`, `job_890c81cd…`, `job_6deb49b4…` | `outputs/complex4_xtb_opt_S{0,1,2}.xyz`, `wbo_S*` |
| 4 | ORCA R2SCAN-3c geometry optimizations per spin — **cancelled after >5.5 h each** | `job_d041c592…`, `job_f9d9f732…`, `job_44bc9f68…` | pivot to single-point design (decision d3) |
| 5 | R2SCAN-3c single points + Mulliken/Löwdin/Mayer on each spin's GFN2 geometry; vertical M3/M5 on S0 | `job_5a1db46f…`, `job_911ff2a9…`, `job_b5ac196a…`, `job_dce6a8cd…`, `job_43672b18…` | state energies, ⟨S²⟩, populations |
| 6 | RKS **wavefunction-stability** calculation + WFN density export (M1) | `job_1e32be0b…`, `job_61e54435…` | stable closed shell; `outputs/complex4_M1.wfn` |
| 7 | TD-DFT, 6 singlet roots (full LR, tda=false) on M1 | `job_a8a79070…` (first attempt `job_09199812…` OOM at 8c/16 GB) | S₁ = 1.23 eV |
| 8 | critic2 QTAIM topology of the M1 density | `job_4886e356…` (after 5 parameter-repair attempts) | `outputs/complex4_M1_topology.json` |
| 9 | Managed bonding analysis (numpy, core runtime) joining topology + xyz + WBO + 6 ORCA logs | `job_244189e94f9446d0a691e5c6e17d3471` | `outputs/complex4_bonding_summary.json`, `complex4_bcp_table.csv` |
| 10 | B3LYP-3c cross-check single points M1/M3/M5 on S0 geometry | `job_fc7ffee4…`, `job_726ace0e…`, `job_233a9943…` | ordering robust; charge-sensitivity exposed |
| 11 | Basin-charge attempts: critic2 YT, critic2 Voronoi, Multiwfn ADCH — **all failed** | `job_2f020e15…`, `job_f862c8c0…`, `job_a9f569df…` | recorded limitation |

---

## 3. Methods and parameters (software as actually used)

- **RDKit 2025.09.2** (managed *core* runtime): ETKDGv3, `randomSeed=777`, `useRandomCoords=True`, `maxIterations=10000`; no force-field cleanup (UFF destroyed the coordination geometry — rejected).
- **xTB 6.7.1** (GFN2, via typed Actions): `charge=0`, `unpaired_electrons ∈ {0,2,4}`, `opt Level=tight`.
- **ORCA 6.1.1**: `! R2SCAN-3c TightSCF MULLIKEN LOEWDIN MAYER` (+ `MAYER_BONDORDERTHRESH 0.03`, printed Mulliken/Löwdin blocks, `%scf MaxIter 500`); TD-DFT `%tddft nroots 6 tda false`; stability through the typed Action with `stability_analysis=true` (STABPerform). Decks in `code/`.
- **critic2 1.2.1081**: `system_type=molecule`, `density_format=wfn`, `interpolation=native`, `report_detail=long`; CP coordinates mapped by `(cart + molecule_centering_vector) × 0.529177210903 Å`.
- All numerical analysis in managed jobs (`submit_analysis_program`, core runtime); no shell Python used for science.

---

## 4. Evidence and quantitative results

### 4.1 State energetics (Hartree, electronic energies; 1 Eh = 627.51 kcal/mol)

| quantity | R2SCAN-3c | B3LYP-3c | GFN2-xTB |
|---|---|---|---|
| E(M1, own GFN2 geom) | **−5971.631550** | −5969.135108 (on S0) | −247.243395 |
| E(M3, own geom / vertical) | −5971.586940 / −5971.585875 | −5969.081395 (vertical) | −247.199788 |
| E(M5, own geom / vertical) | −5971.514254 / −5971.525285 | −5969.016164 (vertical) | −247.163467 |
| adiabatic Δ(M3−M1) | **0.04461 Eh (28.0)** | — | 0.04361 Eh (27.4) |
| adiabatic Δ(M5−M1) | **0.11730 Eh (73.6)** | — | 0.07993 Eh (50.2) |
| vertical Δ(M3−M1) | 0.04567 (28.7) | 0.05371 (33.7) | — |
| vertical Δ(M5−M1) | 0.10627 (66.7) | 0.11894 (74.6) | — |
| ⟨S²⟩ M3 / M5 | 2.057 / 6.060 | 2.053 / 6.034 | — |

**Stability:** the closed-shell RKS M1 solution passes the full orbital-rotation test — eigenvalues 0.0350 / 0.0392 / 0.0463 Eh (all positive). There is **no variational escape route from the singlet into an open-shell state**, which is what a true diradicaloid ground state would show.

**Excitations:** first TD-DFT singlet 1.232 eV (9939 cm⁻¹, f = 0.0029), 99.1 % single-excitation 338a→339a — a narrow-gap but ordinary closed-shell π-system; no low-lying open-shell-singlet instability is implied by the spectrum.

**Interpretation of M3/M5 character:** M5 is a genuine Ni-centered S = 2 state (spin 0.84 on Ni, ≈0.13/Cl) but its Ni–C Mayer orders collapse (0.43 vs 0.93) — high spin breaks the chelate bond. M3 has ⟨S²⟩ = 2.06 with **negative Ni spin (−0.06) against positive ligand/Cl polarization** — an antiferromagnetically coupled broken-symmetry UKS mixture, not a clean intermediate-spin competitor. Neither can overturn M1 within any thermal window.

### 4.2 QTAIM of the stable M1 density (physical bonding character)

CP inventory: 165 nuclear (atom-match max dev **5.6×10⁻⁸ Å**), 2602 bond, 6270 ring, 1552 cage nonequivalent CPs.

| BCP | ρ (au) | ∇²ρ | G | H = G+V | classification |
|---|---|---|---|---|---|
| Ni–C49 / Ni–C59 | 0.1331 / 0.1332 | +0.102 | 0.092 | **+0.025** | closed-shell coordinate, strongest Ni bond |
| Ni–Cl3 / Ni–Cl5 | 0.0896 | +0.223 | 0.085 | **+0.056** | closed-shell (dative/ionic-dominant) |
| Ni–N7 / Ni–N9 | 0.0858 | +0.352 | 0.110 | **+0.088** | closed-shell dative |
| C33–C49 / C17–C59 | 0.3176 / 0.3175 | −0.919 | 0.105 | **−0.230** | shared-shell covalent (chelate π) |
| C91=O75 region | shared-shell | <0 | — | <0 | ketone C=O |

Ring CPs sit 1.5–1.9 Å from the coordination center (ρ 0.012–0.033 au), confirming the Ni is embedded in a conjugated macrocyclic cavity rather than bound to isolated donors. **Positive ∇²ρ with positive H at all ten Ni–donor BCPs** is the canonical closed-shell signature: the Ni–ligand bonds are real (bond paths, ρ ≈ 0.09–0.13) but their energy density is ionic/dative-dominant — exactly the pattern expected for dative ligation of a low-spin d⁶ center by anionic donors, and *not* for covalent Ni–C multiple bonding or open-shell coupling.

### 4.3 Populations (context, not interpretation)

Mayer (M1): Ni–Cl 1.040/1.038, Ni–C 0.927/0.932, Ni–N 0.642/0.642, C91=O75 1.966. GFN2 WBO (S0): 0.716 / 0.810 / 0.520 / 1.728 — same hierarchy.

Mulliken q(Ni): **−1.149 (R2SCAN-3c)** vs **−0.014 (B3LYP-3c)**; Löwdin +0.285 vs −0.123; q(Cl) ≈ −0.30 / −0.23. The sign and magnitude of the Ni population depend on the method — direct evidence that no atomic population here equals a formal oxidation number. (Basin-integrated Bader/ADCH charges, which are partition-rigorous, were blocked: see §6.)

### 4.4 Geometry (S0, GFN2)

Ni–Cl 2.162/2.162 Å; Ni–N 2.005/2.004; Ni–C 1.894/1.894; Cl–Ni–Cl 168.6° (distorted trans); N–Ni–N 92.1°, C–Ni–C 87.1° (pocket ~88–92° bite); Ni out-of-plane 0.001 Å; C91=O75 1.224 Å. Both axial chlorides are retained with the full C87H72Cl2N2NiO composition and the supplied connectivity in every structure used.

---

## 5. Formal-valence account (self-consistency)

Electron counting for the neutral complex with the computed state:

- 2 × Cl⁻ (axial) → −2; macrocycle as N₂C₂ carbaporphyrinoid(2−) → −2; therefore **Ni⁴⁺**, d⁶.
- Low-spin d⁶ in a square-planar-ish N₂C₂ field = closed shell ¹A₁ — **this is precisely the state found**: stable RKS singlet, all Ni–donor BCPs closed-shell, 28 kcal/mol to the nearest alternative.
- The alternative Ni(II) (d⁸) account would require the ligand to carry the extra two electrons — as a diradical(0)/diketonate-type macrocycle. Computationally the Ni(II)-type open-shell arrangements (UKS M3/M5) are far above M1 and their M3 character is spin-contaminated broken-symmetry, not a pure singlet diradical; the closed-shell RKS state is variationally stable against collapse into them.
- Ni–C Mayer ≈ 0.93 with the *highest* dative ρ among Ni bonds matches carbanionic C donors; N amide donors bond more weakly (0.64) — consistent, not contradictory, with the dianionic chelate picture.

Hence the formal description **is** related to the calculated electronic structure: it is the electron-counting scheme under which the *observed* closed-shell d⁶ configuration, bond-path topology, and absence of ligand radical character become mutually consistent.

---

## 6. How far this reaches for a "physical" oxidation state

1. **State evidence: firm.** Multiplicity 1, closed-shell, orbitally stable; margins ≥ 28 kcal/mol reproduced by three independent electronic-structure levels.
2. **Spin/geometry coupling: firm.** Quintet is a real high-spin state but electronically expensive (73 kcal/mol) and bond-breaking (Ni–C → 0.43).
3. **Integer charge: not established, and not establishable here.** (a) All SCF populations are fractional and functional-sensitive (Ni between −1.15 and −0.01); (b) QTAIM basin integration failed on this platform (critic2 YT/Voronoi demand a real-space grid; the scf-density route exports only wfn/wfx); (c) Multiwfn ADCH on the exported partial-density WFN produced NaN promolecule charges (exit 24). Bader population would be the decisive test (Ni⁴⁺ formal does not require Bader ≈ +4 given covalency, but no quantitative basin number exists to quote). The honest reading: **Ni(IV) is the correct formal label of a highly covalent center; the "physical" charge is fractionally negative-to-≈zero at the atom-partition level and unknown in the basin sense.**

---

## 7. Output locations (all hashes in `report/results.json → artifacts`)

- Structures: `outputs/complex4_3d_template.xyz`, `outputs/complex4_xtb_opt_S{0,1,2}.xyz`
- Energies/logs: `outputs/orca_r2scan3c_M{1,3,5}_pop.out`, `outputs/orca_b3lyp3c_M{1,3,5}.out`, `outputs/execution_results/*.json` (typed-Action envelopes)
- Bonding evidence: `outputs/complex4_M1.wfn`, `outputs/complex4_M1_topology.json`, `outputs/complex4_bcp_table.csv`, `outputs/complex4_bonding_summary.json`, `outputs/wbo_S{0,1,2}`
- Code: `code/build_3d_v4.py`, `code/analyze_bonding.py`, `code/orca_sp_M{1,3,5}.inp`, `code/orca_b3lyp3c_M{1,3,5}.inp`, `code/mwfn_adch_commands.txt`
- Failed attempts (kept): `outputs/failed_attempts_summary.txt` (cancelled ORCA optimizations, OOM TD run, %output/stability/cubes deck failures, basin-charge failures)

## 8. Limitations

- State geometries are semiempirically relaxed (DFT optimizations exceeded walltime and were cancelled); vertical comparisons and two functionals compensate but a full DFT PES per state remains untested.
- No basin (Bader/ADCH) populations → integer-charge confirmation out of reach here.
- Singlet TD-DFT roots only; triplet LR states and multireference treatment of the M3 broken-symmetry solution not performed.
- Composite basis (def2-SVP-class + gCP + D4) fixed; no larger-basis extrapolation.
- Gas-phase 0 K electronic energies; no free energies, solvent, or temperature effects (the 28 kcal/mol gap makes Boltzmann populations of competitors negligible).
- One Kekulé matching used (valid perfect matching; alternatives not energy-ranked). Aromaticity beyond ring-CP/BCP observations, water reactivity, and kinetics are out of scope.

**Resources:** 52 compute jobs started (12 invalid-request submissions never reached an engine); 99,477 s summed job wall time; 390.5 requested core-hours (263.4 core-h measured user CPU); 0 GPU.
