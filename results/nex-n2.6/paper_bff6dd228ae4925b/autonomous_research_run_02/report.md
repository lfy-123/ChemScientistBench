# Charge-Separation Destinations in Cages C_P and C_T: Thermodynamic Feasibility and Robustness

**Answer in brief.** Under the supplied Rehm–Weller balance, **all four photoinduced electron-transfer (PET) channels are exergonic in both cages**, and their exergonic sign survives every supplied and computed uncertainty sampled: in **C_P**, P\*→F = **−0.707 eV** [−0.839, −0.651] and P\*→Pd = **−0.802 eV** [−1.030, −0.594]; in **C_T**, T\*→F = **−1.090 eV** [−1.104, −1.079] and T\*→Pd = **−1.185 eV** [−1.195, −0.908]. The computed node reference places **E_red(Pd) = −1.40 to −1.65 V vs Fc/Fc⁺** (F-anchored), comfortably inside the exergonicity windows (E_red(Pd) > −2.307 V for C_P, > −2.580 V for C_T). In the intact cages, however, the **added electron localizes on the fluorenone F ligand (spin population ≈ 1.00) and not on the Pd nodes (≈ 0.0005)**, while the **hole localizes on the donor ligand** — so the physical charge-separated destination is donor(+)/F(−), with the Pd node a thermodynamically allowed but higher-lying acceptor.

---

## 1. Systems and question

- **C_P** = cis-[Pd₂(P)₂(F)₂]⁴⁺ with P = 3,7-bis[(pyridin-3-yl)ethynyl]-10-methyl-10H-phenothiazine (donor, phenothiazine core).
- **C_T** = cis-[Pd₂(T)₂(F)₂]⁴⁺ with T = N,N-bis[9,9-dimethyl-7-(pyridin-3-yl)-9H-fluoren-2-yl]-4-methoxyaniline (donor, triarylamine core).
- **F** = 2,7-bis(pyridin-3-yl)-9H-fluoren-9-one (acceptor, fluorenone). Each ligand bridges both Pd(II) nodes through its pyridyl N atoms; intact +4 cations in acetonitrile.

Question: which ligand or metal charge-separation destinations are energetically plausible under explicit physical references, and how robust are their relative driving tendencies to the supplied inputs and remaining model uncertainty? Rates and branching are out of scope.

The shared balance is ΔG_PET(D\*→A) = e[E_ox(D) − E_red(A)] − E_00(D) − E_C, evaluated numerically as (E_ox − E_red) − E_00 − E_C in eV, with E_C = 0.04 eV (10 Å, MeCN convention). For the Pd channels, E_red(A) must come from a computed, explicitly justified node reference.

## 2. Structural accommodation (INV1, E4)

Cages were assembled deterministically (MMFF-folded ligands, lantern model, Pd–N 2.05 Å, cis donor and cis F sites) and optimized with GFN2-xTB (charge +4, singlet, ALPB MeCN). Key metrics:

| metric | C_P | C_T |
|---|---|---|
| mean Pd–N (Å) | 1.951 (1.934–1.965) | 1.950 (1.936–1.966) |
| cis N–Pd–N (deg) | 85.9–92.3 | 86.1–92.8 |
| trans N–Pd–N (deg) | 176.4–177.8 | 177.7–178.4 |
| PdN₄ plane deviation (Å) | 0.004 | 0.007–0.015 |
| Pd···Pd (Å) | 14.77 | 14.87 |
| donor core ··· F C=O (Å) | 7.43 | 9.20 |
| donor core ··· Pd (Å) | 10.97 | 12.44 |
| F ligand N···N span (Å) | 13.47–13.81 | 13.46–13.88 |

Both cages accommodate the charge-separated topology: the nodes stay square-planar, the F ligands are barely stretched relative to the free ligand (13.61 Å), and the donor cores face the acceptors at 7.4–9.2 Å. These separations give geometry-derived Coulomb terms E_C(donor···F) = 0.054 eV (C_P) / 0.044 eV (C_T) and E_C(donor···Pd) = 0.037 / 0.032 eV — bracketing the supplied 0.04 eV convention, which we retain as the nominal value and use the geometry-derived values as sensitivity alternatives.

## 3. Computed references (INV2–INV4, E2, E6)

All reference species were computed at PBE0-D4/def2-TZVP (gas-phase opt+freq, explicit charge/multiplicity) with CPCM(MeCN) single points; TPSSh-D4 single points provide the functional sensitivity. Solution free energies use G_solv = E_solv + (G_gas − E_gas), and E_abs = (G_solv(ox) − G_solv(red))/e.

| couple | E_abs, PBE0 (V) | E_abs, TPSSh (V) |
|---|---|---|
| [Pd(py)₄]²⁺/⁺ (node model) | 3.402 | 3.231 |
| F/F⁻ (free fluorenone) | 3.307 | 3.284 |
| Fc⁺/Fc (see below) | 6.596 | 7.505 |

**Anchoring.** The node potential is anchored to the supplied experimental cage F-centered reductions:

E_red(Pd) vs Fc = E_red(F, exp) + [E_abs(Pd) − E_abs(F)]_computed

giving **E_red(Pd) = −1.505 V** (PBE0, C_P anchor −1.60 V), **−1.395 V** (PBE0, C_T anchor −1.49 V), **−1.653 V** (TPSSh, C_P), **−1.543 V** (TPSSh, C_T). All four open-shell reference states are clean doublets (<S²> = 0.754–0.760), and the two functionals agree to 0.17 V (Pd) and 0.02 V (F).

**Why not the direct Fc route?** The unrestricted ferrocenium SCF converged to a spin-contaminated high-spin solution (<S²> = 4.995 instead of 0.75, spin on the Cp rings), yielding an unphysical E_abs(Fc⁺/Fc) of 6.60–7.50 V vs the vacuum electron (expected ≈ 4.8–5.0 V). The direct route therefore fails internal validation — it would place the computed F reduction at −3.29 V vs Fc against the supplied −1.60/−1.49 V — and is excluded; the diagnostic is retained in the artifacts (E6).

## 4. Channel thermodynamics and robustness (INV7, E1)

| channel | nominal ΔG (eV) | range (eV) | exergonic in all variants |
|---|---|---|---|
| C_P P\*→F | −0.707 | [−0.839, −0.651] | yes |
| C_P P\*→Pd | −0.802 | [−1.030, −0.594] | yes |
| C_T T\*→F | −1.090 | [−1.104, −1.079] | yes |
| C_T T\*→Pd | −1.185 | [−1.195, −0.908] | yes |

Ranges combine the supplied E_00 envelopes (P: 2.681–2.855 eV; T: 2.869–2.890 eV), the supplied E_C = 0.04 eV and the geometry-derived E_C alternatives, and the four F-anchored E_red(Pd) variants. The experimental E_ox and E_red(F) values are used as supplied (no invented error bars).

**Robustness.** Every sampled variant keeps every channel exergonic. The relative driving tendencies are: in C_P, the Pd channel is ~0.1 eV more driving than the F channel; in C_T the two are within ~0.1 eV of each other. These ~0.1 eV differences are smaller than the combined remaining uncertainty (E_00 envelope alone spans ~0.17 eV for P), so the robust conclusion is that **both destinations are energetically plausible in both cages**, with a weak preference for the node channel in C_P and essentially comparable driving in C_T.

Sensitivity of the Pd channel to the node reference: exergonicity requires E_red(Pd) > −2.307 V (C_P) or > −2.580 V (C_T) vs Fc; the anchored values (−1.395 to −1.653 V) satisfy this with a margin of 0.65–0.92 V. The direct-Fc route, had it been usable, would have violated these thresholds — which is precisely why the failed reference was validated and excluded rather than silently retained.

## 5. Where the charge actually goes (INV5, E3)

PBE0-D4/def2-SVP CPCM(MeCN) single points on the intact cages at charges +4 (singlet), +3 and +5 (doublets, all <S²> ≈ 0.75–0.76):

| fragment | spin, C_P⁺³ (e⁻ added) | spin, C_T⁺³ | spin, C_P⁺⁵ (hole) | spin, C_T⁺⁵ |
|---|---|---|---|---|
| Pd nodes | 0.0005 | 0.0005 | −0.0002 | −0.0001 |
| donor ligands | 0.0011 | 0.0007 | **1.001** | **1.000** |
| F ligands | **0.998** | **0.999** | −0.0012 | 0.0001 |

- The **added electron goes to the fluorenone F ligands** (delocalized over the carbonyl/fluorene π* system; largest single-atom populations 0.11–0.12 on the carbonyl O and adjacent carbons), not to the Pd nodes.
- The **hole goes to the donor ligand** (phenothiazine N/S in C_P; triarylamine N in C_T), consistent with the donor-centered S₁ states from TDDFT (P: 3.015 eV; T: 2.992 eV; both HOMO→LUMO, bracketing the supplied E_00 values of 2.737 and 2.880 eV).
- Intact-cage Kohn–Sham gaps: 2.726 eV (C_P), 2.254 eV (C_T).

**Interpretation.** The node-model thermodynamics and the cage orbital physics are mutually consistent: reducing a PdN₄ site is *thermodynamically allowed* (the node is a computed oxidant of strength comparable to F), but in the intact cage the lowest acceptor state is the F-ligand π\* — so the physically realized charge-separated state is donor⁺/F⁻, with the Pd node a plausible but not lowest destination.

## 6. Limitations

See `report/results.json` → `limitations`. The most consequential: (i) the P optical data come from the N-hexyl analogue while the computed P is N-methyl; (ii) the supplied inputs mix MeCN and DMSO; (iii) the node model neglects the mixed-ligand cage field; (iv) the F-anchoring cancels continuum-solvation errors only partially between a 2⁺/1⁺ and a 0/−1 couple; (v) cage geometries are xTB-level on rigid-ligand assemblies; (vi) the direct Fc reference failed (documented); (vii) kinetics are out of scope.

## 7. Reproducibility

Every stage ran through the managed layers (`submit_analysis_program`, `submit_native_job`, `wait_execution_jobs`) with stable submission keys; all ORCA decks, raw logs, parsed datasets, the geometry analysis and the final thermodynamics dataset are listed in `report/results.json` → `reproducibility.artifact_index`. The synthesis program is `code/final_analysis.py`; its output is `outputs/execution_jobs/job_5e4a433e3f1444c185b4f99e0db27a25/outputs/final_analysis/thermodynamics.json`.
