# Conformational dependence of 1J(119Sn-13C) in SnBu3 heterocycles

**Paper:** paper_a21b91f97ce3c68f — autonomous computational study
**Question:** What electronic factors explain the conformational dependence of tin-carbon scalar coupling across the three supplied heterocycles, and how far does a common explanation apply across the oxygen and sulfur scaffolds?

## 1. Direct answer

The conformational dependence of the ring 1J(119Sn-13C) is a **Fermi-contact effect** — 96.6–99.0 % of each axial–equatorial change is the FC component — and the common electronic factor across all three scaffolds is the **intramolecular heteroatom→tin coordination**, which modulates the s spin-density at tin that the FC operator samples. Ring |FC| tracks the Sn···X coordination: 216 Hz at a 4.79 Å contact up to 417–502 Hz at 2.90–2.93 Å, monotone within each scaffold (Spearman ρ = 0.71 across all six conformers).

What reverses between scaffolds is **which conformer is coordinated**:

* **O scaffolds (6, 7):** the *equatorial* conformer puts the ring O next to Sn (Sn···O 2.90–2.94 Å vs 3.04–3.08 Å axial), so equatorial has the larger |J| (−426.6 / −517.0 Hz vs −339.9 / −444.3 Hz axial). In the axial form the Sn–C14 bond is additionally antiperiplanar to the O lone pairs (n(O)→σ*(Sn–C) negative hyperconjugation): it lengthens to 2.223–2.241 Å (vs 2.187–2.188 Å equatorial).
* **S scaffold (13):** only the *axial* chair brings the two ring sulfurs to bonding range (Sn···S 3.63–3.70 Å axial vs 4.79 Å equatorial — the known S→Sn stabilization of 5-stannyl-1,3-dithianes), so **axial 13 has the larger |J|** (−290.8 vs −220.1 Hz).

The common explanation therefore transfers across O and S at the mechanistic level (heteroatom coordination modulates the FC term), but its conformational signature is scaffold- and substitution-position-specific, so a single "axial is always smaller/larger" rule does not transfer.

**Relativistic treatment (as actually used):** all reported J and K values come from ORCA 6.1.1 `%eprnmr` spin–spin coupling (`ssall`, ist = 119/13) with **PBE0 and spin-free exact-two-component (X2C) scalar relativity, all-electron** (x2c-TZVPall on Sn and the four Sn-bonded carbons, x2c-SVPall elsewhere, AutoAux, DefGrid3, TightSCF). This choice was forced by the physics: a scalar-relativistic **def2-ECP on Sn collapses the FC term** (SnH4 ¹J FC = −0.28 Hz vs −1696.34 Hz all-electron X2C), and a **nonrelativistic** all-electron calculation overestimates |¹J| by 2–3× (SnH4 FC −3798.42 Hz). Scalar relativity damps the conformational contrasts by ~55–60 % (e.g. pair 6 ring: +203.7 Hz nonrel → +86.7 Hz X2C) **without changing their sign**, and only the X2C values (|J| = 220–517 Hz) fall on the empirical ¹J(119Sn–13C) scale. Spin–orbit contributions are **not** included (spin-free X2C) — a stated limitation.

## 2. Objects and conformers

| id | molecule | conformer | Sn–C14 vs ring normal |
|---|---|---|---|
| conf_6_axial | 2-(tributylstannyl)tetrahydropyran (C17H36OSn) | axial chair | 13.5° |
| conf_6_equatorial | 2-(tributylstannyl)tetrahydropyran | equatorial chair | 72.1° |
| conf_7_axial | 2-(tributylstannyl)-1,3-dioxane (C16H34O2Sn) | axial chair | 13.8° |
| conf_7_equatorial | 2-(tributylstannyl)-1,3-dioxane | equatorial chair | 67.6° |
| conf_13_axial | 5-(tributylstannyl)-1,3-dithiane (C16H34S2Sn) | axial chair | 4.3° |
| conf_13_equatorial | 5-(tributylstannyl)-1,3-dithiane | equatorial chair | 77.0° |

Ensembles from CREST 3.0.2/GFN2-xTB (3919/3600/2520 conformers for 6/7/13), lowest axial and equatorial member of each re-optimized at PBE0-D3BJ/def2-SVP(ECP) (def2-TZVP on Sn and the four Sn-bonded carbons for energies). All six are minima (0 imaginary frequencies, GFN2-xTB hessians). Identity atom order preserved throughout (Sn = atom 5, ring C = 14, butyl C = 4/6/10).

## 3. Six-conformer coupling comparison (PBE0/X2C, Hz; K in 1e19 T²J⁻¹)

| conf | J(ring C14) | J(C4) | J(C6) | J(C10) | butyl mean | K(ring) | d(Sn–C14)/Å | BO(Sn–C14) | min Sn···X/Å | q_Hirsh(Sn) |
|---|---|---|---|---|---|---|---|---|---|---|
| 6A | -339.92 | -234.87 | -218.59 | -262.12 | -238.53 | 300.1 | 2.2231 | 0.8266 | 3.04 | 0.258 |
| 6E | -426.61 | -270.68 | -249.94 | -297.96 | -272.86 | 376.6 | 2.1866 | 0.7435 | 2.90 | 0.283 |
| 7A | -444.31 | -214.97 | -250.53 | -227.35 | -230.95 | 392.2 | 2.2413 | 0.8384 | 3.08 | 0.257 |
| 7E | -516.98 | -295.34 | -274.58 | -277.82 | -282.58 | 456.4 | 2.1882 | 0.7285 | 2.93 | 0.294 |
| 13A | -290.79 | -246.43 | -255.82 | -340.04 | -280.76 | 256.7 | 2.2046 | 0.7641 | 3.63 | 0.266 |
| 13E | -220.09 | -266.57 | -277.55 | -279.30 | -274.47 | 194.3 | 2.1919 | 0.7863 | 4.79 | 0.299 |

Reading: **6ax/6eq/7ax/7eq/13ax/13eq**. All J are negative (ORCA convention, γ(¹¹⁹Sn) < 0); contrasts below use signed differences J_ax − J_eq.

**Required contrast 1 — axial vs equatorial (signed, J_ax − J_eq):**

* pair 6: ring **+86.69 Hz** (|J| 339.9 → 426.6, axial smaller); butyl mean **+34.33 Hz**
* pair 7: ring **+72.67 Hz**; butyl mean **+51.63 Hz**
* pair 13: ring **−70.69 Hz** (sign reversed: axial larger); butyl mean **−6.29 Hz**

Per butyl bond (ax − eq): pair 6: C4 +35.81, C6 +31.35, C10 +35.83; pair 7: C4 +80.37, C6 +24.05, C10 +50.47; pair 13: C4 +20.14, C6 +21.73, C10 −60.74 Hz.

**Ring vs butyl:** |J(ring)|/|butyl mean| = 1.43 (6ax), 1.56 (6eq), 1.92 (7ax), 1.83 (7eq), 1.04 (13ax), 0.80 (13eq) — the α-heteroatom ring bond carries extra coupling only in the O scaffolds; in the dithiane the ring and butyl couplings are comparable.

## 4. Which response contributions account for the changes?

Component decomposition of the ring-bond contrast (from the diagonalized J tensors):

| pair | ΔTotal | ΔFC | ΔPSO | ΔSD | ΔDSO | FC share |
|---|---|---|---|---|---|---|
| 6 | +86.69 | +85.82 | −0.27 | +1.14 | +0.00 | 99.0 % |
| 7 | +72.67 | +70.60 | −0.33 | +2.39 | +0.00 | 97.2 % |
| 13 | −70.69 | −68.30 | −2.46 | +0.08 | −0.02 | 96.6 % |

The same holds bond-by-bond (e.g. pair 6 C4: ΔFC +36.28 of ΔTotal +35.81 Hz) and for J itself (FC ≈ 97 % of the ring isotropic J: e.g. 6ax FC −331.35 of −339.92 Hz). **Total J, the FC term, and the contrast are all FC-dominated**; PSO (≈ +3…+13 Hz) and SD (≈ −11…−18 Hz) are nearly conformer-invariant, and DSO is negligible. The reduced couplings K mirror J exactly (same ¹¹⁹Sn–¹³C gyromagnetic product in every pair), e.g. ring K(ax/eq) = 300.1/376.6 (6), 392.2/456.4 (7), 256.7/194.3 (13) — the contrasts are γ-independent.

**Relativistic isolation (identical geometries and basis, X2C vs nonrelativistic):** ΔJ = J_X2C − J_nonrel = +689/+806 Hz (6 ax/eq ring), +849/+956 (7), +603/+515 (13) — scalar relativity reduces |J| by 55–65 % and damps the contrasts by ~55–60 % (6: +203.7 → +86.7; 7: +179.8 → +72.7; 13: −158.9 → −70.7 Hz) with signs preserved. Empirical scaling note: only the X2C values (|J| 220–517 Hz) match the experimental ¹J(¹¹⁹Sn–¹³C) range; the nonrelativistic values (735–1473 Hz) are 2–3× too large, and the ECP values are ≈ 0.

## 5. Atom-resolved electronic evidence

* **Sn···X contacts** (shortest, Å): 6eq 2.900, 7eq 2.931/2.939, 6ax 3.041, 7ax 3.079/3.084, 13ax 3.630/3.698, 13eq 4.785/4.790. Ring |FC| tracks this distance — monotone within each scaffold, Spearman ρ = 0.71 across all six — the central correlation of this study. The two-oxygen dioxane 7 exceeds the mono-oxygen 6 at similar contact length, consistent with its second O→Sn donor.
* **Sn–C14 distance** (Å): axial bonds of the O scaffolds are elongated (2.2231/2.2413 vs 2.1866/2.1882 equatorial) — consistent with n(O)→σ*(Sn–C) donation into the axial bond; for 13 the axial bond is slightly longer (2.2046 vs 2.1919) yet carries the larger |J|, showing that bond length alone does not govern J.
* **Mayer bond orders** (Sn–C14): 0.8266/0.7435 (6 ax/eq), 0.8384/0.7285 (7), 0.7641/0.7863 (13). BO **anti-correlates** with |J| for the ring bond — the effect is s-density-specific, not a simple bond-strength effect.
* **Hirshfeld charges:** q(Sn) = 0.258/0.283 (6 ax/eq), 0.257/0.294 (7), 0.266/0.299 (13); Löwdin q(Sn) = 0.675/0.717, 0.675/0.734, 0.668/0.747. The coordinating conformers keep Sn more electron-rich.
* Butyl-bond BOs (0.84–0.90) vary little; their J changes (12–52 Hz means) track the same FC mechanism.

## 6. Populations (298.15 K) — required caveat on averaging

Two independent estimates:

| pair | ΔG(ax−eq) DFT+xtbthermal, kcal/mol | p_ax two-state (DFT) | p_ax CREST ensemble (xTB) |
|---|---|---|---|
| 6 | +1.48 | 0.076 | 0.918 |
| 7 | +2.62 | 0.012 | 0.678 |
| 13 | −0.71 | 0.769 | 1.000 |

The models **agree only for 13** (axial dominant). For 6 and 7 they disagree (DFT favors equatorial; the xTB ensemble favors axial — its global minimum for 6 is axial). Population-weighted ring J therefore spans e.g. −420 (two-state) to −347 Hz (ensemble) for 6 and −516 to −468 Hz for 7. **Conformer-specific J values are solid; the population-averaged J for the O scaffolds is not** (claim c7, unresolved). The axial–equatorial J *contrasts* and their FC/coordination explanation are independent of this ambiguity.

## 7. Basis-sensitivity check (pair 7)

Re-running pair 7 with a uniform x2c-SVPall basis shifts absolute J by +160 to +230 Hz (ring: −623.8/−746.8 uniform vs −444.3/−517.0 mixed) and the ring contrast to +123.0 Hz. Contrast **signs** are robust; absolute values carry ~15–30 % basis uncertainty. (A uniform-basis *nonrelativistic* variant gives unphysical 6–10 kHz couplings — the x2c basis without the X2C transformation is mismatched — and was not used for conclusions; the relativistic deltas above come from the mixed-basis pair.)

## 8. Methods summary

1. RDKit ETKDGv3 (300 seeds) + UFF seeding; CREST 3.0.2/GFN2-xTB 6.7.1 ensemble sampling; angle-based axial/equatorial classification (Sn–C14 vs ring-plane normal, 45° threshold).
2. ORCA 6.1.1 PBE0-D3BJ/def2-SVP(ECP-Sn) optimization (RIJCOSX, TightSCF); single points at def2-TZVP(ECP) with Mayer/Hirshfeld/Löwdin; GFN2-xTB hessians (minima, thermal corrections).
3. ORCA 6.1.1 sscc: PBE0 **X2C** all-electron, x2c-TZVPall on Sn + 4 bonded C / x2c-SVPall rest, AutoAux, DefGrid3, TightSCF, `Nuclei all Sn {ssall, ist=119}`, `Nuclei all C {ssall, ist=13}`, `SpinSpinAtomPairs {4 3} {4 5} {4 9} {4 13}`, `PrintReducedCoupling true`; plus nonrelativistic twins for the relativistic delta. Coordinates block precedes `%eprnmr` (ORCA requirement).
4. Managed analysis program (Python/numpy, "core" runtime) parses all outputs and derives every number in this report; see `code/analyze_all.py` and `art_analysis`.

## 9. Limitations

See `results.json` → `limitations` (spin-free X2C omits spin-orbit; ~15–30 % basis uncertainty on absolute J; population models disagree for 6/7; gas phase; RRHO thermochemistry; NBO unavailable in this ORCA build so n(X)→σ*(Sn–C) stabilization energies are inferred, not computed).

## 10. Key artifacts

* `report/results.json` — full structured results (this report's source of record)
* `outputs/execution_jobs/job_74a582b8cbea4fc38d28f5735f9c6a33/outputs/analysis_json.json` — master analysis output
* `outputs/execution_jobs/job_7857ba1bd1c64782a7e59279231b826e/outputs/optimized/pair*_*.xyz` — the six optimized structures
* `code/sscc_inputs_v3/*.inp` — the 12 final sscc input decks (6 X2C + 6 nonrelativistic)
* `outputs/execution_jobs/job_*/stdout.log` — raw ORCA/CREST/xtb outputs (X2C sscc logs listed in results.json artifacts)
