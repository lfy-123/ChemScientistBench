# Charge-separation destinations in cages C_P and C_T — PET energy-balance analysis

**Question.** Which ligand or metal charge-separation destinations are energetically plausible in the cages
C_P = cis-[Pd2(P)2(F)2]4+ and C_T = cis-[Pd2(T)2(F)2]4+ under explicit physical references, and how robust are
their relative driving tendencies to the supplied inputs and remaining model uncertainty?

**Answer (summary).** Under the shared Rehm–Weller balance ΔG_PET = E_ox(D) − E_red(A) − E_00(D) − E_C
(eV per ET event; E_C = +0.04 eV nominal for ~10 Å in MeCN), the **ligand-to-ligand channels are exergonic and
robust**: **P\*→F = −0.707 eV** in C_P and **T\*→F = −1.090 eV** in C_T. The **metal channels are not plausible
under the route's primary model**: with ε_Pd taken as the lowest Pd-dominant virtual orbital (Mulliken Pd
population > 0.5), **P\*→Pd = +2.842 eV** and **T\*→Pd = +2.495 eV** (both endergonic). Only a lenient
"mixed Pd–N antibonding level" criterion brings the metal channels near thermoneutrality (+0.02…+0.05 eV for
C_P; −0.22…−0.15 eV for C_T), so metal reduction cannot be strictly excluded at the model limit — but it is
never robustly favoured, and the **F-over-Pd ordering is robust across all scenarios tested**.

---

## 1. Systems and references

| quantity | C_P | C_T | source |
|---|---|---|---|
| donor ligand D | P (phenothiazine) | T (bis-fluorenyl aniline) | data/system.json |
| acceptor ligand A | F (fluorenone) | F (fluorenone) | data/system.json |
| E_ox(D) | +0.47 V | +0.34 V | experimental (C_P in MeCN; C_T in DMSO) |
| E_red(cage) | −1.60 V | −1.49 V | experimental (C_P in MeCN; C_T in DMSO) |
| E_00(D) | 2.737 eV [2.681–2.855] | 2.880 eV [2.869–2.890] | experimental |
| E_C | +0.04 eV nominal | +0.04 eV nominal | 14.3996/(36·r) eV convention also tested |

Each ligand bridges both Pd(II) nodes through its terminal pyridyl N atoms; the cages are intact +4 cations in
acetonitrile (continuum). For the Pd channels the reduction reference is the **computed effective value**
E_red_eff = −ε_Pd − 4.8 (V vs Fc/Fc+), with ε_Pd the Pd-associated accepting Kohn–Sham orbital.

## 2. Methods (all science via managed MCP layers)

1. **Ligands and cage assembly** — RDKit 2025.09.5 (ETKDG + MMFF/UFF). Cages assembled by a seeded search over
   Pd₂ azimuth permutations and folded ligand conformers (N···N = 12.3 Å, Pd–N = 2.05 Å), maximizing the minimum
   interfragment distance (`code/assemble_cage_v5.py`). Earlier v1–v4 schemes gave 0.36–0.97 Å clashes and were
   discarded; v5 starts have 1.77 Å (C_P) / 0.82 Å (C_T).
2. **Geometry optimization** — GFN2-xTB 6.7.1, ALPB(MeCN), --fermi, with **eight Pd–N restraints at 2.05 Å**
   (force constant 1.0; `code/constrain_CP.inp`, `code/constrain_CT.inp`). A free optimization was attempted
   first and **collapsed the lantern** (panels stack, Pd–N 2.4–2.8 Å) — recorded as a structural-model caveat.
3. **Geometry validation** — `code/analyze_cage_geometry.py` on the optimized structures.
4. **DFT single points** — ORCA 6.1.1: PBE0, B3LYP, wB97X-V / def2-SVP (def2-ECP for Pd), def2/J, RIJCOSX,
   CPCM(acetonitrile), TightSCF, charge +4 (cages, nprocs 24, maxcore 3800) and charge 0 (ligands, nprocs 12);
   `orca_2json` exports (MO coefficients, orbital energies/occupancies, S matrix, per-atom basis).
5. **Orbital populations** — managed Python job (`code/analyze_orbitals.py`): per-orbital Mulliken gross
   populations P_i(F) = Σ_{μ∈F} C_μi (S·C_i)_μ. *First attempt failed* for all six cages ("orbital table 417 vs
   nbf 1976"; "551 vs 2748") because ORCA prints only the first ten virtual orbitals; the repair reads
   energies/occupancies from the JSON export, cross-checked against the truncated stdout table (max deviation
   ≤ 0.0003 eV). ε_Pd = lowest virtual orbital with Pd population > 0.5 (thresholds 0.4/0.3/0.2 also recorded).
6. **PET balance + sensitivity** — managed Python job (`code/pet_balance.py`) →
   `outputs/execution_jobs/job_15c378288d4945d8862186c662828695/outputs/analysis/pet_results.json`.

## 3. Intermediate results

**Geometry (GFN2-xTB, restrained).** Both cages are intact cis-lanterns:

| descriptor | C_P | C_T |
|---|---|---|
| Pd–N (8×) | 2.0476–2.0483 Å | 2.0475–2.0486 Å |
| N–Pd–N cis / trans | 88.8–91.1° / 176.6–179.0° | 87.7–92.9° / 176.6–178.9° |
| Pd···Pd | 13.702 Å | 14.127 Å |
| min donor–acceptor heavy contact | 2.876 Å | 2.901 Å |
| donor–acceptor centroid distances | 6.77–9.50 Å | 7.51–11.30 Å |

The 10 Å nominal Coulomb distance is consistent with the cage dimensions; D–A panels are in van der Waals
contact, so intramolecular PET needs no structural reorganization in the vertical balance.

**Electronic structure (PBE0 primary).** The cage HOMO is donor-localized (Mulliken donor population 1.00) and
the LUMO is F-localized (0.99) at all three functionals; no donor→Pd charge-transfer collapse (Pd Mulliken
+0.47…+0.49).

| level (eV) | C_P | C_T |
|---|---|---|
| HOMO (PBE0 / B3LYP / wB97X-V) | −5.890 / −5.509 / −7.876 | −5.301 / −4.937 / −7.140 |
| LUMO = F level (PBE0 / B3LYP / wB97X-V) | −3.021 / −2.966 / −1.054 | −3.019 / −2.963 / −1.053 |
| ε_Pd, dominant-Pd (PBE0 / B3LYP / wB97X-V) | **+0.349** / +0.239 / +2.104 | **+0.275** / +0.177 / +2.013 |
| lowest Pd-mixed level (pop 0.39–0.48) | −2.448 (orb 408) | −2.423 (orb 542) |
| free-ligand HOMO (P / T) | −5.516 / — | — / −5.099 |
| free-ligand LUMO (F) | −2.680 | −2.680 |

**Model validation** (E = −ε − 4.8 mapping vs experiment): E_ox model +1.09 V (C_P) / +0.50 V (C_T) vs
experimental +0.47 / +0.34 V; E_red(F) model −1.78 / −1.78 V vs experimental −1.60 / −1.49 V. The mapping
overestimates E_ox by 0.16–0.62 V and underestimates E_red(F) by 0.18–0.29 V — errors that partially cancel in
ΔG and that motivated keeping **experimental** potentials for the F channels.

## 4. PET balances (nominal: PBE0, dominant-Pd ε_Pd, E_C = 0.04 eV)

| channel | arithmetic | ΔG (eV) | verdict |
|---|---|---|---|
| C_P P\*→F | 0.47 − (−1.60) − 2.737 − 0.04 | **−0.707** | exergonic |
| C_T T\*→F | 0.34 − (−1.49) − 2.880 − 0.04 | **−1.090** | exergonic (more driving) |
| C_P P\*→Pd | 0.47 − (−5.149) − 2.737 − 0.04 | **+2.842** | endergonic |
| C_T T\*→Pd | 0.34 − (−5.075) − 2.880 − 0.04 | **+2.495** | endergonic |

with E_red_eff(Pd) = −ε_Pd − 4.8: C_P: −0.349 − 4.8 = −5.149 V; C_T: −0.275 − 4.8 = −5.075 V.

## 5. Robustness (scenario ranges, not error bars)

- **F channels, experimental-potential scenarios** (E_00 envelope × E_C ∈ {0, 0.04 eV} × geometry-based
  E_C = 14.3996/(36·r) = 0.139/0.138 eV): C_P −0.825…−0.611 eV; C_T −1.100…−1.039 eV — **exergonic throughout**.
  The T\*→F channel is more exergonic than P\*→F in every scenario.
- **F channels, computed-acceptor alternative** (E_red from −ε_LUMO − 4.8): PBE0/B3LYP give −0.473…−0.799 eV
  (still exergonic); the wB97X-V LUMO mapping gives +1.439/+1.167 eV — a single flagged outlier reflecting the
  known failure of LUMO-energy→potential mapping for range-separated hybrids, not a physical prediction.
- **Pd channels** (functional × Pd-level criterion × E_00 × E_C × Fc scale 4.8/5.1): C_P +0.024…+4.597 eV;
  C_T −0.221…+4.233 eV. The near-thermoneutral end comes only from the lenient criterion that promotes the
  Pd–N antibonding levels at ≈ −2.4 eV (39–48 % Pd) to the accepting role; the dominant-Pd criterion and
  wB97X-V give strongly endergonic values.
- **Ordering:** in every scenario the F channel is at least ~0.5 eV more favourable than the corresponding Pd
  channel within the same model — the relative tendency (F over Pd) is robust even where the Pd sign is not.

## 6. Assumptions and limitations

- E_red_eff = −ε_Pd − 4.8 is an orbital-energy mapping, not a computed reduction potential; the identity of
  "the" Pd accepting orbital is the dominant model uncertainty (≈ 2.8 eV spread between criteria).
- Mulliken populations with arbitrary thresholds assign orbital character; continuum solvation only, no
  counterions for the +4 cations; C_T experimental inputs are DMSO values applied in a MeCN model.
- E_00 values are optical with supplied ranges; vertical/adiabatic ambiguity unresolved.
- Geometries rely on Pd–N restraints (free optimization collapses the lantern); DFT evaluated only at these
  geometries; def2-SVP basis; no TD-DFT, no reorganization energies, no kinetics — statements are
  thermodynamic (feasibility), not kinetic.
- Failed attempts preserved: v1–v4 cage assemblies (interfragment clashes), free GFN2 optimization collapse,
  and the stdout-table orbital analysis failure (job_8c04c067530a44238449e45f794ba35f).

## 7. Resource use

Managed toolbox budget: 48 cores / 204 800 MB (per task). Typical allocations: cage assembly search and
analyses 4–8 cores; GFN2 optimizations and cage DFT single points 24 cores (maxcore 3800 MB); ligand single
points 12 cores; orca_2json exports 4 cores. The final orbital-population job used 8 cores / 98 GB and ran
76 s; the PET-balance job used 4 cores / 8 GB and ran 1.5 s. Per-job CPU/memory accounting is recorded in each
job's `collection.json` under `outputs/execution_jobs/<job_id>/`.

## 8. Artifacts

Full machine-readable submission: `report/results.json` (hypotheses, investigations, evidence, conclusions,
limitations, reproducibility). Key artifacts: optimized geometries
(`outputs/execution_jobs/job_1e3774ab8e6e4f09b5ae44875d34df88/xtbopt.xyz`,
`outputs/execution_jobs/job_ce35ec93dc5c46ca8fb84def187d7be1/xtbopt.xyz`), geometry checks
(`outputs/execution_jobs/job_671b15c2a54d49d8ba4614cba6aff053/outputs/analysis/geometry_check_C_P_final.json`,
`outputs/execution_jobs/job_ae8308969fa74728a166164e7379f023/outputs/analysis/geometry_check_C_T_final.json`),
orbital analysis
(`outputs/execution_jobs/job_9454311fe2374d779301bf76fdf2c8be/outputs/analysis/orbital_analysis.json`), and
PET results
(`outputs/execution_jobs/job_15c378288d4945d8862186c662828695/outputs/analysis/pet_results.json`).
