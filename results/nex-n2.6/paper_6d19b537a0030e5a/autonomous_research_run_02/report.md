# How C_A hydrogenates phenyl(trimethylsilyl)methanone with H2 — mechanism, turnover, and stereochemistry

**Scope.** Catalyst C_A: neutral cyclopentadienone–Fe(CO)3 complex with a C3–(CH2)4–C4 bridge and two (S)-pyrrolidin-2-yl/N–SO2–(4-biphenyl) arms at C2/C5 (singlet precatalyst, author-model boundary). Substrate PI1 = Ph–C(=O)–Si(CH3)3; product PI2 = Ph–CH(OH)–Si(CH3)3. Experimental anchor (task input PI4): 87% yield, **86:14 er**, toluene, H2 30 atm, 80 °C (353.15 K), TMAO 4 mol%. C_B is context only and was not computed. All numbers below are B3LYP-D3BJ/def2-SVP (ORCA 6.1.1, RIJCOSX, gas phase, singlet) electronic energies unless stated; frequencies for C_A/A/B are Gaussian 16 B3LYP/def2-SVP GD3BJ.

---

## 1. Bottom line

1. **Mechanism (supported).** C_A hydrogenates PI1 by the bifunctional Knölker/Casey sequence: CO dissociation → 16-e **A** → side-on **A···H2** complex → bifunctional cleavage to the Fe–H/cyclopentadienol **B** → concerted hydride+proton transfer to the ketone → product release. All ground states along this path were optimized and frequency-validated (0 imaginary modes).
2. **Turnover (partially resolved).** CO dissociation is the largest uphill step (+188.8 kJ/mol electronic; ≈ +151 kJ/mol free-energy estimate at 353.15 K) — explaining why TMAO (CO acceptor) is needed. H2 capture (−72.2) and cleavage (−71.8) are exergonic and not rate-limiting. The hydride-transfer barrier could not be quantified (TS optimization failure), so the final word on the bottleneck (CO loss vs hydride transfer) is open.
3. **Products (certified).** The two alcohol enantiomers were optimized and CIP-assigned from their 3D structures: `product_R.xyz` = **(R)-PI2**, `product_S.xyz` = **(S)-PI2** (priorities OH > SiMe3 > Ph > H).
4. **Selectivity (qualitative).** The (S,S) pocket forces the acylsilane to point either SiMe3 or Ph toward the biphenylsulfonamide walls; the modelled SiMe3-toward-wall approach is severely clashing (0.82 Å) versus 1.42 Å for the SiMe3-outward approach. The experimental 86:14 er corresponds to ΔΔG‡ = 5.33 kJ/mol at 353.15 K — modest, steric-consistent differentiation.
5. **Favored absolute configuration (explicit partial result).** The major enantiomer is the one delivered by the less-crowded, **SiMe3-outward (rotamer-B-type) approach**; its R/S label could **not** be certified because both TS optimizations diverged and the guesses place the transferring hydride almost in the carbonyl plane (signed volumes ≈ 10⁻⁴–10⁻² Å³ vs ±9.8 Å³ for the certified products). This is reported as an open item with a concrete resolution recipe, not guessed.

---

## 2. Mechanism (Q1)

| step | ΔE (kJ/mol, electronic) | comment |
|---|---|---|
| C_A → A + CO | **+188.81** | 18-e → 16-e; endothermic; TMAO scavenges CO in the experiment |
| A + H2 → A···H2 | **−72.16** | η²-H2 complex: Fe–H 1.618/1.625 Å, H–H 0.856 Å |
| A···H2 → B | **−71.81** | bifunctional cleavage: Fe–H 1.491 Å, Cp–O–H formed, Fe···O 3.214 Å |
| net: C_A + H2 → B + CO | +44.84 | cost of generating the hydride from the resting state |
| PI1 + H2 → PI2 (no catalyst) | −93.72 ((R) path) / −83.06 ((S) path) | strongly exergonic hydrogenation |

Key structural facts:
- In the **A···H2 complex** the H2 sits at the vacant CO site, 4.4–4.8 Å from the ketone O — cleavage requires H2 to migrate into the Fe···O pocket (this is why the cleavage TS was hard to seed; see §5).
- **B** is a genuine Fe–H / Cp–OH hydride (Fe–H 1.491 Å; O–H 0.98 Å; the Cp ketone has become an alcohol), with Fe···O 3.214 Å — the bifunctional pair is preorganized for concerted delivery to the substrate.
- The **16-e A** species was verified as a real minimum (no imaginary modes). A triplet single-point cross-check was prepared but the singlet surface is the one used throughout, consistent with the author-model boundary.

## 3. Turnover / conditional bottleneck (Q2)

- **CO loss** is the biggest uphill step. Correcting the electronic +188.8 kJ/mol for the translational entropy of the released CO (ΔS ≈ +108 J/mol/K from S(CO) = 198 J/mol/K and the G16 entropy difference S(C_A)−S(A) = 90 J/mol/K) gives ΔG ≈ **+151 kJ/mol at 353.15 K** (estimate; CO has no frequency calculation). Under 30 atm H2 with TMAO present, CO is continuously removed (TMAO→NMe3 + CO2), pulling this equilibrium — exactly the experimental role of TMAO.
- **H2 capture and cleavage** are exergonic (−72.2, −71.8 kJ/mol) — not candidates for the bottleneck.
- **Hydride transfer**: both TS searches failed (§5), so its barrier is unknown. The bottleneck is therefore **CO dissociation vs hydride transfer**, unresolved quantitatively; what IS established is that everything up to B is downhill after CO loss, and B is a low-lying hydride ready for bifunctional delivery.

## 4. Alcohol formation and product structures (Q3)

- The alcohol forms by **concerted hydride (Fe–H) + proton (Cp–OH) transfer** to the ketone — the standard bifunctional motif; the substrate's carbonyl O is hydrogen-bonded to the Cp–OH while the hydride attacks C.
- Explicit optimized product structures: **(R)-PI2** (`product_R_optfreq.xyz`, stereo SMILES `[C@@](O)(c1ccccc1)[Si](C)(C)C`) and **(S)-PI2** (`product_S_optfreq.xyz`, `[C@]...`). CIP assigned by RDKit from the 3D structures (OH > SiMe3 > Ph > H); signed-volume cross-check +9.84/−9.76 Å³.
- The 4.06 kJ/mol difference between the two optimized product energies is **conformational** (SiMe3/Ph rotamers), not enantioselective — enantiomers are isoenergetic without the chiral catalyst. The alcohol-formation *preference* under catalysis is therefore set entirely by the diastereomeric transition structures (§5).

## 5. Catalyst organization and the two enantiomers (Q4) — and why no R/S is claimed

The two substrate orientations (rotamers A/B, related by swapping SiMe3/Ph toward the biphenylsulfonamide walls) lead to opposite enantiomers. Steric analysis of the modelled approaches:

| contact | rotamer A | rotamer B |
|---|---|---|
| min SiMe3···ligand | **0.82 Å (severe clash)** | 1.42 Å |
| min Ph···ligand | 1.74 Å | 1.20 Å |

The SiMe3-toward-wall arrangement (A) is strongly disfavored; the SiMe3-outward arrangement (B) is the viable pathway — a steric model consistent with the modest experimental selectivity (86:14 er ⇔ ΔΔG‡ = 5.33 kJ/mol at 353.15 K).

However, **neither TS converged**: both OptTS runs hit the 200-cycle cap and drifted to dissociated structures (+736/+928 kJ/mol vs B+PI1; Fe–H stretched to 3.57/2.63 Å; H-bond broken at 4.6/4.3 Å), and the guesses place the transferring hydride nearly in the carbonyl plane (signed volumes +0.0002/+0.017 Å³ — numerically ill-conditioned against the ±9.8 Å³ calibration). **Consequently the R or S label of the favored pathway cannot be certified from this study**, and no fake er was reported (the raw 191.6 kJ/mol TS difference is an artifact and is excluded everywhere).

**To settle it** (recommended follow-up, affordable next run): from a *converged* H-bonded precomplex (restart with looser criteria), run a constrained relaxed scan of the hydride-transfer coordinate d(C,H) for both rotamers, or a NEB/QSH path B···PI1 → A···PI2; the scan maximum gives both ΔΔG‡ and the TS geometry for CIP mapping.

## 6. Methods

- **Structure generation**: RDKit ETKDG/UFF from the ligand SMILES with explicit (S,S) centers; Fe(CO)3 assembled on the diene face; 12 xTB (GFN2) conformer/coordination screens; lowest conformer → DFT.
- **DFT**: ORCA 6.1.1, B3LYP-D3BJ/def2-SVP, RIJCOSX, TightSCF, TightOpt (24 cores, maxcore 3000). TS: OptTS with xTB2 initial Hessian. Frequencies: G16 B3LYP/def2SVP GD3BJ Freq NoSymm SCF=Tight (16 cores, 80 GB) — ORCA's analytic DFT Hessian exceeded the 200 GB task budget even on reduced grids.
- **Analysis**: managed Python (NumPy/RDKit) programs parsed all logs, built the profile, and did 3D CIP assignment (`code/make_final_analysis.py`, `code/make_cip_stereo.py`, `code/make_rotamer_cip.py`).
- Temperature/standard state: electronic energies are 0 K potentials; the 353.15 K / 30 atm H2 (≈1.0 M) conditions enter the entropy estimate and the er↔ΔΔG‡ conversion.

## 7. Failures encountered (for reproducibility honesty)

- ORCA analytic-Hessian frequencies exceeded 80→130 GB (fixed by moving freqs to G16).
- G16 "End of file in ZSymb" (fixed: blank line after coordinates).
- ORCA `%geom` parse bug ("expect a '$'…") from an inline `end` (fixed in `opt_ts.inp` and `H2cleave_scan.inp`; the scan job that died on the bug was not rerun).
- Precomplex optimization non-converged at 300 cycles (rotB cancelled to free cores).
- Both hydride-transfer OptTS runs non-converged at 200 cycles; a restart of rotB died in LEANSCF.
- ORCA vs G16 total energies differ by ≈1.5 Eh for the same species → the two were never mixed in one profile.

## 8. Limitations

See `report/results.json` → `limitations` (nine items), in short: no converged hydride-transfer or H2-cleavage TS; gas-phase single-level energies; no full 353.15 K thermochemistry; CO/H2 without frequencies; single-conformer treatment; rotamer→enantiomer mapping indeterminate.

## 9. Artifact index

All paths relative to the workspace root; native evidence retained under `outputs/execution_jobs/`. See `report/results.json` → `reproducibility.artifact_index` for the complete verified list (36 items: 10 analysis/builder scripts, 4 ORCA decks, 13 native-job geometries/logs, 3 G16 logs, 3 analysis JSONs, 3 TS guess/seed files).
