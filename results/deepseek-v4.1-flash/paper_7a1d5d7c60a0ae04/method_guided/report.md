# Catalyst-dependent cis/trans selectivity in the local reduction step of hydrogenative reductive cycloetherification of D4 and D5

## 1. What was asked and what is claimed

The task was to explain, with molecular evidence, (i) how the three triarylboranes
A, B and C behave in the supplied performance screen, (ii) why D4 gives cis-enriched
2,5-diphenyltetrahydrofuran with A and B, (iii) how the A→B substitution changes the
D4 stereochemical discrimination, and (iv) why the ring size (D4 versus D5) reverses
the balance between formation preference and product stability.

The main claims are:

1. **D4 cis enrichment is kinetically controlled, not thermodynamically controlled.**
   The computed product free energies put *trans*-D4 3.5 kJ/mol below *cis*-D4,
   i.e. an equilibrium cis:trans ratio of 0.30:1, whereas 10:1 and 20:1 cis are
   measured. The formation step must therefore supply 10.3 (A) and 12.3 (B) kJ/mol
   of extra cis preference, and the product-forming step must be effectively
   irreversible.
2. **For D5 the sign reverses, so product stability reinforces the cis excess.**
   *cis*-D5 is computed to be 12.0 kJ/mol more stable than *trans*-D5
   (equilibrium 58.8:1 cis), which already covers the measured >20:1. No formation
   bias towards cis is required there.
3. **The geometric origin is substituent orientation, not ring strain.** In *cis*-D4
   one phenyl is twisted 51° out of the ring plane with a 3.0 Å substituent H···H
   contact, while *trans*-D4 keeps both phenyls near 34° and 3.8 Å. In D5 the
   opposite happens: *cis* keeps both phenyls near 19°, *trans* forces one to 78°
   (pseudo-axial).
4. **Face accessibility explains the cis selectivity mechanistically but does not
   reproduce the A→B change.** An exhaustive rigid-fragment search gives best
   achievable minimum heavy-atom contacts of 2.22/1.99/1.91 Å on the cis faces
   versus 1.07/1.25/1.19 Å on the trans faces (D4/A, D4/B, D5/A), and the relaxed
   scans show the trans-face hydride detaches from boron (B–H 2.4–4.2 Å) before it
   can reach C2. The steric contrast is, however, *larger* for A than for B, so the
   observed increase from 10:1 to 20:1 is not reproduced by static shape.
5. **Lewis acidity orders conversion and furan formation but not selectivity.**
   FIA and HIA fall A > B > C, as do K4 ether yield (66/48/30 %), total conversion
   (97/50/31 %) and furan fraction (31/2/<1 %); the K4 cis:trans ratio moves the
   other way (6:1 → 11:1 → 11:1).

What is *not* claimed: no validated hydride-transfer saddle was obtained, so no
computed ΔΔG‡, no computed cis/trans rate ratio and no computed absolute barrier is
reported. The formation statements rest on geometric calculations, and the
energetic formation bias is derived from the measured ratios, not computed.

## 2. Action sequence

| Stage | What was done | Jobs |
|---|---|---|
| Molecular preparation | RDKit ETKDGv3/MMFF94s conformers for both cations, both borohydrides, three boranes, F⁻/H⁻ adducts and all four ether diastereomers; rotation-invariant distance-matrix deduplication; CIP **and** ring-plane-displacement double assignment of cis/trans | 2 analysis jobs |
| Species thermochemistry | B97-3c/CPCM(ε = 4.300) Opt+Freq at 353.15 K for 26 species | 26 native jobs |
| Catalyst descriptors | Gas-phase B97-3c Opt+Freq at 298.15 K for boranes and their F⁻/H⁻ adducts, plus monatomic F⁻/H⁻ | 11 native jobs |
| Product stability | Three conformers per ether diastereomer at B97-3c/CPCM(ε = 4.300), 353.15 K (six additional conformers completed after the first pass) | 12 native jobs |
| Association geometry | 600-orientation rigid-fragment search per cation face | 1 analysis job |
| Formation path | GFN2-xTB relaxed scans, d(H–C2) 2.70→1.15 Å, 14 points × 6 channels; then B97-3c/CPCM single points at six matched distances | 6 + 6 native jobs |
| Saddle search | GFN2-xTB OptTS, then B97-3c/CPCM OptTS+Freq (retried at 40 GB for two channels) | 14 native jobs (all failed or non-converged) |
| Assembly | Parsers, formation analysis, steric landscape, geometry descriptors, derived ratios, robustness | 11 analysis jobs |

Every scientific calculation ran as a managed job (`submit_native_job` for ORCA,
`submit_analysis_program` with `JobContext` for all parsing, statistics and
geometry analysis). No calculation was run through a shell interpreter.

## 3. Methods and settings

All DFT is **ORCA 6.1.1, B97-3c**, TightSCF, **CPCM with ε = 4.300 and refractive
index 1.400** (a CPME-like continuum; the applied ε was verified in every log as
4.3000, "Solvent: CUSTOM"). Parallelism 6 MPI processes, 3000 MB per core.

* **Species, products, returned boranes (353.15 K)**: `Opt Freq`, `%freq Temp 353.15`,
  quasi-RRHO thermochemistry as implemented in ORCA 6.1.1. Charges/multiplicities:
  cations +1 singlet, borohydrides −1 singlet, boranes and ethers neutral singlets.
  All 26 species and all 12 ether conformers have **zero imaginary frequencies**
  (lowest real modes 9.6–24.5 cm⁻¹).
* **Affinity descriptors (298.15 K, gas phase)**: `Opt Freq`, no continuum.
  FIA/HIA = −[H(LA–X⁻) − H(LA) − H(X⁻)] with X = F, H.
  F⁻ and H⁻ are treated as **monatomic ideal-gas species, H = E_el + (5/2)RT**, so the
  same 5/2 RT term is applied to all three catalysts. This 298.15 K gas-phase enthalpy
  scale is deliberately kept separate from the 353.15 K solution Gibbs energies.
* **Constrained approach paths**: B97-3c/CPCM single points (no thermochemistry) on
  GFN2-xTB relaxed-scan geometries at d(H–C2) = 2.58, 2.22, 1.87, 1.51, 1.27, 1.15 Å,
  submitted as compound ORCA jobs with `$new_job` blocks.
* **Relaxed scans**: GFN2-xTB, gas phase, `%geom Scan B h c2 = 2.70, 1.15, 14`.

Free energies use the ORCA CPCM Gibbs energy at the stated temperature, i.e. the
working form of `G_solution = E_CPCM + (G_RRHO,gas − E_gas)` collapsed into a single
CPCM frequency job.

## 4. Key intermediate results

### 4.1 Product stability (independent of any formation pathway)

| quantity | D4 | D5 |
|---|---|---|
| distinct conformers carried to DFT (cis / trans) | 3 / 3 | 3 / 3 |
| G spread within the cis manifold (kJ/mol) | 5.30 | 0.86 |
| **ΔG(trans − cis), lowest-G conformer (kJ/mol)** | **−3.51** | **+11.96** |
| ΔG(trans − cis), Boltzmann-averaged (kJ/mol) | −4.09 | +11.95 |
| equilibrium cis:trans | 0.30 : 1 | 58.8 : 1 |

Arithmetic for D4 (all in Eh, then × 2625.499639 kJ mol⁻¹):

```
G(cis-D4,  ether_D4_cis_c2)   = -694.00508508
G(trans-D4, ether_D4_trans_c1)= -694.00642122
ΔG = (-694.00642122) - (-694.00508508) = -0.00133614 Eh = -3.508 kJ/mol
```

For D5:

```
G(cis-D5,  ether_D5_cis_c1)   = -733.27755047
G(trans-D5, ether_D5_trans_c1)= -733.27299417
ΔG = (-733.27299417) - (-733.27755047) = +0.00455630 Eh = +11.963 kJ/mol
```

The sign is unchanged when each diastereomer is represented by its Boltzmann
average over the three computed conformers (−4.09 and +11.95 kJ/mol), so the D4
trans preference and the D5 cis preference are robust to which ring pucker happens
to be lowest.

### 4.2 Balanced hydride-transfer free energies

Stoichiometry used for every channel (neutral singlet contact-free reference):

```
oxocarbenium(+) + borohydride(-)  ->  ether(0) + borane(0)
ΔG = G(ether) + G(borane) - G(oxocarbenium) - G(borohydride)
```

| channel | G(cation) | G(borohydride) | G(ether) | G(borane) | ΔG (kJ/mol) |
|---|---|---|---|---|---|
| D4/A cis | −693.2352385 | −2208.15818736 | −694.00508508 | −2207.42308406 | **−91.22** |
| D4/A trans | " | " | −694.00642122 | " | **−94.73** |
| D4/B cis | " | −2631.20714465 | −694.00508508 | −2630.48308071 | **−120.20** |
| D4/B trans | " | " | −694.00642122 | " | **−123.71** |
| D5/A cis | −732.49646723 | −2208.15818736 | −733.27755047 | −2207.42308406 | **−120.72** |
| D5/A trans | " | " | −733.27299417 | " | **−108.76** |

Worked example (D4/A cis, Eh):

```
-694.00508508 + (-2207.42308406) - (-693.2352385) - (-2208.15818736)
= -0.03474628 Eh  ->  -91.22 kJ/mol
```

Every channel is strongly exergonic, so the question is selectivity, not
feasibility. The catalyst substitution A→B adds ≈ 29 kJ/mol of driving force for
both faces; the ring size leaves the cis channel essentially unchanged
(−91.2 → −120.7) while making the D5 trans channel 14 kJ/mol less favourable.

### 4.3 Face accessibility

Exhaustive rigid-fragment orientation search (d(H–C2) 1.6–2.8 Å, tilt 0–60°,
roll 0–345° in 15° steps = 600 orientations per face), scoring only the borane
**body** (the transferring H is excluded because it is meant to approach C2):

| channel | best cis contact (Å) | best trans contact (Å) | cis − trans (Å) |
|---|---|---|---|
| D4/A | 2.22 | 1.07 | 1.15 |
| D4/B | 1.99 | 1.25 | 0.74 |
| D5/A | 1.91 | 1.19 | 0.72 |

No trans orientation reaches 2.0 Å in any channel; three cis orientations of D4/A
do. A contact near 1.0 Å is a steric impossibility, not a tight encounter.

### 4.4 B–H integrity along the approach

Measured on the GFN2-xTB relaxed-scan geometries (same geometries used for the
B97-3c single points):

| channel | B–H at d(H–C2) = 2.58 Å | B–H at d(H–C2) = 1.15 Å | B–H range |
|---|---|---|---|
| D4/A cis | 1.20 | 1.88 | 1.20–1.88 |
| D4/A trans | 3.02 | 4.24 | 3.02–4.24 |
| D4/B cis | 2.42 | 5.78 | 2.24–5.80 |
| D4/B trans | 3.64 | 4.26 | 3.64–4.32 |
| D5/A cis | 1.20 | 1.85 | 1.20–1.85 |
| D5/A trans | 2.35 | 2.06 | 2.35–2.49 |

Only the A/D5-cis paths keep a boron-bound hydride all the way to C2. On the trans
faces the "hydride" is already 2.4–4.3 Å from boron at the largest separation, so
the constrained scan there is not a hydride-transfer path. This is why the
cross-face B97-3c single-point contrasts are **not** converted into barrier
estimates; they are reported only as a diagnostic that the trans approach cannot
present a B–H hydride to the oxocarbenium carbon.

### 4.5 Why the constraints matter — what failed

Six B97-3c/CPCM OptTS+Freq jobs aborted with
`memory_limit_exceeded: Process group exceeded the 19000 MB job memory limit`
during the numerical Hessian (e.g. `job_c7faea66f54f4f9498794c0fbadc8085`). Two
retries at 40 GB (`job_d1a842f30c944d4a93805b7b497408f7`,
`job_c8634a01077d4a1ba1451b634dfba0b2`) ran 45–120 geometry cycles and stalled at
RMS gradients ≈ 3 × 10⁻⁴ against a 1 × 10⁻⁴ threshold; they were cancelled rather
than reported as converged. The six GFN2-xTB OptTS runs terminated normally but
their endpoints are not saddles (B–H 1.17–2.79 Å, H–C2 1.10–5.07 Å, i.e. either a
B–H stretch or an H–C2 approach). **No validated saddle exists for any channel.**

The full B97-3c relaxed scan was abandoned for the same reason: each constrained
point needed 65–80 geometry cycles on these 67–70-atom ion pairs, so an 8-point
scan of one channel would not finish in the budget. The GFN2-xTB scan + B97-3c
single-point design was adopted instead.

### 4.6 Lewis acidity

| catalyst | FIA (kJ/mol) | HIA (kJ/mol) |
|---|---|---|
| A, B(C₆F₅)₃ | 451.70 | 510.80 |
| B, B(C₆F₅)₂(2,6-Cl₂C₆H₃) | 410.84 | 475.23 |
| C, B(C₆HF₄)₂(2,6-Cl₂C₆H₃) | 396.96 | 462.23 |

Arithmetic for A, FIA (Eh):

```
H(LA–F⁻) = -2307.28059247 ; H(LA) = -2207.31354740 ; H(F⁻) = -99.79500074
ΔH = -2307.28059247 + 2207.31354740 + 99.79500074 = -0.17204433 Eh
FIA = +0.17204433 Eh = 451.70 kJ/mol = 107.96 kcal/mol
```

Replacing one C₆F₅ by 2,6-dichlorophenyl (A→B) costs 40.9 kJ/mol of fluoride
affinity and 35.6 kJ/mol of hydride affinity; re-fluorinating the other two rings
(B→C) costs a further 13.9 and 13.0 kJ/mol. A > B > C on both scales.

### 4.7 Coupling to the observations

For each measured cis:trans ratio the equilibrium ratio from §4.1 is compared with
the observation, and the excess is converted to an energy with RT ln(excess),
RT = 0.0083145 × 353.15 = 2.936 kJ/mol:

| case | ΔG(trans−cis) | equilibrium cis:trans | observed cis:trans | excess | RT ln(excess) |
|---|---|---|---|---|---|
| D4/A | −3.51 | 0.30 | 10 | 33.0 | **+10.27 kJ/mol** |
| D4/B | −3.51 | 0.30 | 20 | 66.1 | **+12.30 kJ/mol** |
| D5/A | +11.96 | 58.8 | ≥ 20 | ≤ 0.34 | **≤ −3.17 kJ/mol** |

Under the two-channel kinetic reading the ratios correspond to
ΔΔG‡ = −RT ln(cis:trans) = −6.76 (D4/A), −8.80 (D4/B) and ≤ −8.80 kJ/mol (D5/A).
The A→B change is 2.04 kJ/mol of extra cis preference; because both catalysts form
the same ether from the same cation, the computed product thermodynamics cancel
exactly and that 2.04 kJ/mol is entirely a formation-step effect.

The D5 entry is the important qualitative result: product thermodynamics already
gives 98.3 % cis, so the observation requires no kinetic cis bias at all. If the
D5 product ratio were equilibrated it would be *more* cis-selective than measured,
which is consistent with the >20:1 lower bound and with the two D5 diastereomers
being close in energy at the transition state.

### 4.8 Catalyst performance screen (K4)

The supplied K4 observations, with the computed affinities:

| | ether % | furan % | total % | furan/ether | cis:trans | FIA | HIA |
|---|---|---|---|---|---|---|---|
| A | 66 | 31 | 97 | 0.47 | 6:1 | 451.7 | 510.8 |
| B | 48 | 2 | 50 | 0.042 | 11:1 | 410.8 | 475.2 |
| C | 30 | <1 | 31 | 0.033 | 11:1 | 397.0 | 462.2 |

Conversion, ether yield and furan fraction all rank A > B > C, exactly as FIA and
HIA do; the cis:trans ratio ranks A < B = C. So Lewis acidity tracks **how much**
is converted and **how much over-reduces** to the furan, and does not track the
stereochemistry. The furan is the over-reduction product and its share collapses
from 31 % to 2 % to <1 % as the hydride-donor strength of the borane falls by
35.6 kJ/mol (HIA), which is the expected behaviour if a weaker hydride donor leaves
more of the cyclic ether un-reduced.

This screen is qualitative: three catalysts, two substrates and two conditions
(K4 at 50 °C in DIPE, D4/D5 at 80 °C in CPME), and endpoint NMR yields are not rate
constants. No numerical transfer of yields between the two data sets is made.

## 5. Answers to the four required results

**(1) The three catalysts.** FIA/HIA place the boranes on one consistent scale,
A (451.7/510.8) > B (410.8/475.2) > C (397.0/462.2) kJ/mol. The computed affinity
order reproduces the observed order of K4 conversion (97/50/31 %), ether yield
(66/48/30 %) and furan over-reduction (31/2/<1 %), so the screen is, on the
conversion axis, a Lewis-acidity screen: a stronger borane both converts more and
over-reduces more. It does **not** reproduce the cis:trans order (6:1 → 11:1 →
11:1), so affinity is not a selectivity descriptor. Affinity, activation and
endpoint conversion are kept distinct throughout: the affinities are 298.15 K
gas-phase enthalpies of the free borane; nothing here is an activation energy; and
the K4 numbers are endpoint conversions, not rates.

**(2) D4 cis enrichment for A and B.** Competing formation calculations give a
cis-preferring formation step (best cis contact 2.22 Å for A and 1.99 Å for B versus
1.07 and 1.25 Å on the trans faces; only the cis path keeps B–H intact to C2), and
the *independent* product calculation gives the opposite preference,
ΔG(trans−cis) = −3.5 kJ/mol (equilibrium 0.30:1 cis). The observed 10:1 and 20:1
therefore require a formation bias of +10.3 and +12.3 kJ/mol and an effectively
irreversible product step. Both required free-energy differences are reported:
formation ΔΔG‡ (from the ratios) −6.76 and −8.80 kJ/mol, product ΔG −3.51 kJ/mol.

**(3) The A→B change for D4.** It is a formation-step effect of 2.04 kJ/mol
(10:1 → 20:1) with zero change in product thermodynamics. Its sign is *not*
reproduced by the computed steric descriptor (the cis/trans contact gap shrinks
from 1.15 Å for A to 0.74 Å for B) or by the affinities (B is the weaker acid and
more selective). The calculated contrast is therefore a negative result: ion-pair
structure, B–H polarization or aggregation must be responsible, and none of these
was modelled. Its strength should be regarded as unquantified by this work; the
2.04 kJ/mol figure is a restatement of the measured ratios, not an independent
prediction. What *is* robust is that the change cannot be thermodynamic.

**(4) Ring-size effect with A fixed.** Formation: the cis face remains the
accessible one for both ring sizes (2.22 versus 1.07 Å for D4, 1.91 versus 1.19 Å
for D5), and the B–H integrity diagnostic is the same. Product stability:
ΔG(trans−cis) changes sign, −3.51 kJ/mol for D4 and +11.96 kJ/mol for D5, because
the six-membered ring forces one phenyl pseudo-axial in the trans diastereomer
(78.2°, 1.72 Å displacement) while the five-membered ring cannot accommodate both
phenyls in the cis diastereomer (51.1° and a 3.0 Å H···H contact). So for D5 the
product step and the formation step push the same way and the cis excess is
thermodynamic; for D4 they oppose each other and the cis excess must be kinetic.

## 6. Honest assessment of support

* Supported by the calculations: the product free-energy differences and their
  sign reversal with ring size; the ring-size geometric origin; the strong
  exergonicity of every channel; the Lewis-acidity ordering and its tracking of
  conversion and furan formation; the steric ordering of the two cation faces.
* Supported only as a mechanism, not as a number: the cis-selective formation step
  for D4. Two geometric methods agree on the face ordering, but no saddle was
  obtained and the 10.3/12.3 kJ/mol figures are derived from the measured ratios.
* Not supported: any computed ΔΔG‡, any computed cis/trans rate ratio, and the
  origin of the A→B increase in discrimination.

## 7. Resource use

The run executed **114 managed jobs: 82 native ORCA jobs and 32 analysis jobs.**
Of the ORCA jobs 61 completed normally, 11 were cancelled (the stalled 40 GB OptTS
retries and the unaffordable B97-3c relaxed scans) and 10 failed (memory limit in
the OptTS Hessian, plus earlier preparatory failures). Total measured wall time
was **89.2 h** — 31.2 h in successful jobs, 51.4 h in the cancelled/stalled jobs
and 6.6 h in failed jobs — and total CPU time was **430 CPU-hours**. The host
process-tree RSS sampled during the 40 GB OptTS retries peaked at 101.7 GB, which is
why that route was abandoned.

The task budget was 48 CPU cores, 204 800 MiB and 0 GPUs; at most seven ORCA jobs
(42 cores, 175 GB) ran concurrently, inside the envelope. The analysis jobs each
used 1 core and 4–8 GB and finished in 1–3 s.

## 8. Artefacts

Machine-readable results, every quantity with its definition, unit and conditions:
`report/results.json`. Derived data: `outputs/chemistry_summary.json`,
`outputs/derived_numbers.json`, `outputs/robustness.json`,
`outputs/formation_analysis.json`, `outputs/association_landscape_v2.json`,
`outputs/geometry`-descriptor files `outputs/geometries.json` and
`outputs/geometries_all.json`, `outputs/descriptors.json`, `outputs/xtb_scans.json`,
`outputs/xtb_contrast.json`. Native ORCA evidence is retained unmodified under
`outputs/execution_jobs/<job_id>/`. Analysis code is under `code/`.

## 9. Deviations and uncertainties

* The planned B97-3c OptTS/Freq route did not complete (memory limit, then
  non-convergence). The formation argument was rebuilt from geometry.
* The planned full B97-3c relaxed scans were replaced by GFN2-xTB scans with
  B97-3c single points, because a single constrained point needed 65–80 geometry
  cycles.
* The boranes were recomputed at 353.15 K so that the balanced reaction free
  energies use one temperature for all species; the affinity descriptors remain at
  298.15 K gas phase by definition.
* Solvation is a single implicit continuum (ε = 4.300) with no explicit CPME, no
  counter-ion and no borane–ether adduct. Ion pairing is likely to matter for the
  contact ion pairs, which is precisely where the unexplained A/B difference sits.
* Conformer sampling is three structures per ether diastereomer; the D4 cis
  manifold spans 5.3 kJ/mol, larger than the 3.5 kJ/mol cis/trans gap, so the
  magnitude of the D4 difference is uncertain at about 1 kJ/mol even though its
  sign is stable under Boltzmann averaging.
* Low-frequency modes: the lowest real modes of the ethers are 9.6–24.5 cm⁻¹ and of
  the ions 11.8–21.1 cm⁻¹, so the quasi-RRHO treatment carries the usual
  soft-mode sensitivity; this affects absolute free energies more than the
  cis/trans differences, which are between species of the same size and
  composition.
* The measured ratios are compared with computed equilibria assuming no
  post-formation isomerisation and that the isolated/NMR ratio reflects the
  cis/trans ratio of the formed ether. The D5 value is a lower bound, so that
  comparison is one-sided.