# Charge-separation destinations in the cis-Pd2L2F2 cages C_P and C_T

## Short answer

Within the declared reference model, **the fluorenone ligand F is the energetically preferred
photoinduced electron acceptor in both cages, and it is the acceptor that actually receives the
electron.** For C_P (P* donor) the driving forces are **−0.707 eV for P\*→F** and **−0.166 eV for
P\*→Pd**; for C_T (T* donor) they are **−1.090 eV for T\*→F** and **−0.707 eV for T\*→Pd**
(per electron-transfer event, equation and inputs below). Fluorenone wins by **0.541 eV in C_P** and
**0.383 eV in C_T**, and that ordering survives every scenario tested. **C_T is the more strongly
driven cage in both channels** (−0.383 eV nominal difference), and that ordering is also robust in
sign, though its magnitude depends on how the mixed-solvent and free-ligand data are handled.
The one genuinely unresolved question is whether the **Pd channel in C_P** is exergonic at all: it
changes sign between two defensible treatments of the cage environment (+0.266 to −0.340 eV).

Nothing here establishes that charge separation happens, how fast, or with what yield.

---

## 1. What was computed and how

All numerical work ran as managed jobs (54 native ORCA jobs, 16 native xtb jobs, 32 managed analysis
programs). No calculation was performed outside a managed job.

| step | method | purpose |
|---|---|---|
| ligand conformers | RDKit ETKDGv3 + MMFF94, then MMFF94 with a harmonic N···N constraint (10.5–17.0 Å) | free-ligand span distribution and bending strain |
| cage assembly | deterministic rigid-body placement on two square-planar PdN4 caps, Pd–N = 2.05 Å, two azimuthal registries, Pd–Pd 12–16 Å | auditable start geometries with clash scores |
| cage relaxation | GFN2-xTB / ALPB acetonitrile, 14 optimisations | the accommodated geometry (no force field in this environment parameterises Pd) |
| electronic structure | ORCA 6.1.1, r2SCAN-3c (def2-mTZVPP + D4), SMD; TightSCF; charge/multiplicity declared per deck | potentials, spin populations, frontier orbitals |
| optical check | ORCA PBE0/def2-SVP, TDA, 12 singlet roots, SMD | vertical S1 of P (MeCN), T (DMSO), F (MeCN) |
| energy balance | managed analysis program, single equation | the four channels, a seven-scenario grid per cage, and a cross-cage decomposition |

Two attempts failed and are kept in the record: ORCA rejected `SMDsolvent "dimethyl sulfoxide"`
("Solvent name not found", job_61cfbf475ccf4d5eaf70fe5ce0b9cacd) and the deck was rewritten with
`SMDsolvent "DMSO"`; and the relaxed optimisation of the reduced PdN4 node was cancelled after 108
cycles without meeting its gradient criterion (job_568dda74348e45c7a0ba4192a04bd05c), so the metal
reference uses a vertical attachment energy instead.

### Declared model

```
DeltaG_PET_model(D* -> A) = e [E_ox(D) - E_red(A)] - E_00(D) - E_C
```

numerically `E_ox - E_red - E_00 - E_C`, potentials in V vs Fc/Fc+, energies in eV per transferred
electron. `E_C` is the positive Coulomb stabilisation and is subtracted. The supplied common
reference `E_C = 0.04 eV` is verified to be exactly a point-charge pair at 10 Å in acetonitrile
(14.3996/(35.688 × 10) = 0.0403 eV), and is used as the nominal value for all four channels.

Potentials computed here follow `E_ox = [G(cation) − G(neutral)] − IP(Fc)` and
`E_red = [G(neutral) − G(anion)] − IP(Fc)`; a difference of two reduction potentials cancels
`IP(Fc)` exactly.

### Supplied inputs actually used (with conditions)

| quantity | C_P | C_T |
|---|---|---|
| E_ox vs Fc/Fc+ | +0.47 V, MeCN | +0.34 V, DMSO |
| E_red vs Fc/Fc+ | −1.60 V, MeCN | −1.49 V, DMSO |
| E_00 | 2.737 eV (453.0 nm), MeCN | 2.880 eV (430.5 nm), DMSO |
| E_00 envelope (not a confidence interval) | 2.681–2.855 eV | 2.869–2.890 eV |

The optical P sample is the N-hexyl analogue while the computational P is N-methyl; the C_P
electrochemistry is in MeCN and the C_T electrochemistry in DMSO. Both are approximations carried
explicitly below.

### The Pd reduction reference (not supplied — constructed and tested)

There is no measured Pd(II)/Pd(I) potential for these cages, so the metal channel needs an
effective reference. It is built as

```
E_red_eff(Pd) = E_red(supplied, that cage) + [ E_red(PdN4 node) - E_red(fluorenone) ]_computed
```

where both computed quantities are **vertical attachments at the same geometry, in the same
solvent, at the same level**, so the bracket is free of the ferrocene reference and of the absolute
scale error. The assumption is that the cage environment shifts the metal and fluorenone acceptor
sites by the same amount. The result is

* C_P: −1.60 V + (−0.541 eV) = **−2.141 V**
* C_T: −1.49 V + (−0.383 eV) = **−1.873 V**

and it is deliberately distinguished from the F-associated experimental reduction potential
(−1.60 / −1.49 V), which is used only for the ligand-acceptor channel. Two alternatives bracket the
assumption: adding the computed 0.174 eV relaxation gain of the metal centre, and removing the
differential cage stabilisation of the fluorenone anion.

---

## 2. Structural accommodation (separate from thermodynamics)

Both intact +4 cations relax to a **barrel** in which each ligand bridges the two PdN4 caps.

| descriptor | C_P | C_T |
|---|---|---|
| Pd–Pd | 14.379 Å | 14.540 Å |
| mean Pd–N (4 bonds × 2 nodes) | 1.997 Å (1.988–2.005) | 1.997 Å (1.992–2.003) |
| N···N span, donor ligands | 15.29 / 15.39 Å (P) | 15.72 / 15.82 Å (T) |
| N···N span, F ligands | 13.32 / 13.29 Å | 13.35 / 13.31 Å |
| minimum inter-ligand heavy contact | 2.81 Å (2.78–2.82 over all C_P barrels) | 2.80 Å (2.73–2.81 over all C_T barrels) |
| smallest donor–acceptor centroid distance | 6.00 Å (median 7.89 Å) | 7.92 Å (median 9.81 Å) |
| cis-PdN4 nodes | 2 of 2 | 2 of 2 |

The topology requirement is met literally, not by assumption: at every node the six N–Pd–N angles
are four near 90° and two near 180°, and the two donors of the same kind are the adjacent pair
(C_P: 90.6, 89.7, 177.9, 179.0, 89.7, 90.0°; C_T: 89.2–92.0 and 177.7–179.5°).

**What accommodation costs.** Free-ligand spans are 18.32–19.11 Å (P), 16.37–22.93 Å (T) and
13.61–14.38 Å (F). To reach the chords actually adopted, MMFF bending strain is 1.9 kcal/mol for P
(15.2 Å), 0.4 kcal/mol for T (15.2 Å) and 1.6 kcal/mol for F (13.2 Å). Fluorenone is essentially at
its unstrained span and cannot be stretched beyond about 15 Å (55 kcal/mol at 16 Å), so **F sets the
barrel circumference while P and T are the ones that must bend**.

**The registry is not locked.** Across 14 relaxed barrels the C_P variants lie within 1.4 kcal/mol
and the C_T variants within 0.6 kcal/mol of their respective minima; eclipsed rails and 90°-twisted
rails are energetically indistinguishable at this level. Starts at Pd–Pd = 15 Å collapse to a
1.61 Å contact and lie 75–78 kcal/mol higher, so the barrel height is bounded near 14.5 Å.

---

## 3. Ground-state donation and acceptance, and its origin

Computed on the same ferrocene scale (MeCN unless stated):

| | computed | supplied |
|---|---|---|
| E_ox(P), N-methyl | +0.365 V | +0.47 V (cage, MeCN) |
| E_ox(P), N-hexyl | +0.287 V | — |
| E_ox(T) | +0.029 V (MeCN), +0.041 V (DMSO) | +0.34 V (cage, DMSO) |
| E_red(F) | −1.502 V vertical | −1.60 V (cage, MeCN) |
| E_red(PdN4 node) | −2.043 V vertical (MeCN), −2.022 V (DMSO) | not supplied |
| E_ox(cage) | +0.590 V (C_P), +0.128 V (C_T) | +0.47, +0.34 V |
| E_red(cage) | −1.070 V (C_P), −1.252 V (C_T, DMSO) | −1.60, −1.49 V |

The computed absolute values sit 0.11–0.53 V away from the supplied ones — the known offset of this
absolute scale (computed ferrocene ionisation potential 4.495 eV versus the experimental absolute
value near 4.9–5.0 eV). **Only computed differences are therefore used**; no computed potential
replaces a supplied one in the energy balance.

**Chemical origin of the difference between the cages.** Replacing phenothiazine by the
triarylamine raises the cage HOMO by 0.43 eV (−4.943 → −4.517 eV; the free donors differ by 0.39 eV)
and narrows the HOMO–LUMO gap from 1.35 to 0.93 eV. Phenothiazine is a folded, sulfur-bridged donor
whose nitrogen lone pair is strongly coupled into two aryl rings; the triarylamine nitrogen is
planarised by three aryl substituents and delocalises better, so T is the better donor. This is
visible in the computed oxidation gap: the intact cages differ by −0.462 V and the same-medium free
donors in DMSO by −0.243 V, against a supplied difference of only −0.130 V.

**The accepting orbital is fluorenone-based, but the frontier orbitals alone say so only weakly.**
The cage LUMO is −3.59 eV in both cages, 0.32 eV below free F (−3.27 eV) and 0.43 eV below the PdN4
node (−3.16 eV) — note that free F and the isolated node differ by only 0.11 eV, so orbital
energies are not decisive. The separation is decisive in the attachment potentials
(0.541 eV in MeCN, 0.383 eV in DMSO) and in the spin populations below.

---

## 4. Where the charge actually goes

Fragment-resolved spin populations of the intact cage single points (Mulliken; Loewdin agrees):

| state | on the two P or T ligands | on the two F ligands | on Pd |
|---|---|---|---|
| C_P(+3), 1 e added | 0.002 | **0.998** | −0.000 |
| C_T(+3), 1 e added | 0.002 | **0.998** | 0.000 |
| C_P(+5), 1 e removed | **1.001** | 0.000 | −0.001 |
| C_T(+5), 1 e removed | **1.000** | 0.000 | −0.001 |
| isolated PdN4 node, reduced (MeCN, vertical) | — | — | **0.252** |
| isolated PdN4 node, reduced (DMSO) | — | — | **0.794** |

Two conclusions follow. First, the **hole is donor-centred and the electron is acceptor-centred**:
the destination of internal charge separation is a P⁺···F⁻ (or T⁺···F⁻) ligand-to-ligand state, not a
metal-centred one. Second, **a metal-centred state is intrinsically accessible** — in the isolated
node the added electron is substantially Pd-centred (up to 0.79 e in DMSO) — but in the intact +4
cage it is not the state the extra electron occupies, because the fluorenone sites lie lower.

---

## 5. The four channels

Nominal evaluation of the shared equation with the supplied inputs and E_C = 0.04 eV:

| channel | E_ox (V) | E_red (V) | E_00 (eV) | **ΔG (eV)** |
|---|---|---|---|---|
| P\*→F in C_P | 0.47 | −1.60 | 2.737 | **−0.707** |
| P\*→Pd in C_P | 0.47 | −2.141 (effective) | 2.737 | **−0.166** |
| T\*→F in C_T | 0.34 | −1.49 | 2.880 | **−1.090** |
| T\*→Pd in C_T | 0.34 | −1.873 (effective) | 2.880 | **−0.707** |

Arithmetic, e.g. C_P→F: 0.47 − (−1.60) − 2.737 − 0.04 = −0.707 eV; C_P→Pd:
0.47 − (−2.141) − 2.737 − 0.04 = −0.166 eV.

All four are nominally exergonic, and **F is preferred over Pd in both cages** by 0.541 eV (C_P) and
0.383 eV (C_T). The F-channel preference is not an independent measurement: within a cage it is
exactly the negative of the computed metal-minus-fluorenone attachment offset, so it is set by the
calculation, while the supplied potentials fix only the overall driving force.

### Stepping outside the nominal model

Seven scenarios per cage, same equation, one assumption changed at a time:

| scenario | C_P ΔG_F | C_P ΔG_Pd | C_T ΔG_F | C_T ΔG_Pd |
|---|---|---|---|---|
| S0 nominal | −0.707 | −0.166 | −1.090 | −0.707 |
| S1 E_C at the actual donor–acceptor distance | −0.718 | −0.177 | −1.081 | −0.698 |
| S2a E_00 at the low envelope end | −0.651 | −0.110 | −1.079 | −0.696 |
| S2b E_00 at the high envelope end | −0.825 | −0.284 | −1.100 | −0.717 |
| S3 computed vertical S1 instead of E_00 | −1.114 | −0.573 | −1.349 | −0.966 |
| S4 Pd reference + computed Pd relaxation | −0.707 | −0.340 | −1.090 | −0.881 |
| S5 Pd reference with no differential cage environment | −0.707 | **+0.266** | −1.090 | −0.320 |

Reading of the grid, deliberately without a synthetic total error bar:

* **F always wins**, margin 0.21–0.97 eV, in every scenario, in both cages.
* **The F channel is always exergonic**, even at the most unfavourable envelope end.
* **The Pd channel of C_T is always exergonic** (−0.32 to −0.97 eV).
* **The Pd channel of C_P is unresolved**: it is exergonic under S0–S4 (−0.11 to −0.57 eV) and
  becomes endergonic (+0.27 eV) under S5. S5 asks what happens if the 0.432 eV by which the cage
  stabilises the fluorenone anion is *not* mirrored at the metal site; S4 asks what happens if the
  metal centre additionally gains its 0.174 eV relaxation. These are the two bracketing physical
  pictures and they differ by 0.61 eV — this is a concrete sensitivity argument, not generic
  uncertainty, and resolving it requires a same-medium charge-separated-state calculation of the
  intact cage, which is out of scope.
* **The Coulomb term is not critical.** Re-evaluating E_C at the actual centroid separations
  (7.89 Å in C_P at ε = 35.7; 9.81 Å in C_T at ε = 46.8) gives 0.051 and 0.031 eV and shifts every
  ΔG by ≤ 0.012 eV. E_C = 0.04 eV is retained.

---

## 6. C_T versus C_P: a robust ordering with an honest magnitude

Nominal decomposition of ΔG(C_T) − ΔG(C_P) for the F channel:

| term | eV |
|---|---|
| oxidation (E_ox smaller for C_T) | −0.130 |
| reduction (E_red less negative for C_T) | −0.110 |
| excitation (E_00 larger for T) | −0.143 |
| **total** | **−0.383** |

Two of those three terms are compromised by the supplied data themselves, so the difference was
rebuilt:

| variant | ΔG(C_T) − ΔG(C_P) |
|---|---|
| nominal | −0.383 |
| with the computed solvent transfer applied to E_red (0.1365 eV easier in MeCN) | −0.520 |
| solvent + computed vertical S1 difference (+0.005 eV) in place of the supplied +0.143 eV | −0.372 |
| with the computed intact-cage oxidation gap (−0.462 V) in place of the supplied −0.130 V | −0.577 |
| Pd channel, solvent-corrected | −0.362 |

Two independent calculations support the ordering without using any supplied potential at all: with
every potential taken from the computed scale, the F channel is −0.685 eV in C_P and −1.290 eV in
C_T, and the Pd channel −0.144 and −0.749 eV. The sign is therefore robust; the magnitude is
0.37–0.61 eV, a span of corrections rather than a statistical error bar.

**What is genuinely unresolved in the cross-cage comparison** is the excitation term. The supplied
E_00 values differ by 0.143 eV, but PBE0/def2-SVP TDA gives 3.144 eV for P (MeCN) and 3.139 eV for T
(DMSO): a difference of −0.005 eV. Each computed value is 0.26–0.41 eV above its supplied
counterpart — an ordinary systematic blue shift — but the *difference* is not reproduced. Since that
term is the largest single contribution to the nominal −0.383 eV, the cross-cage magnitude should be
read as "C_T more strongly driven by a few tenths of an eV", not as a precise number. The same
discrepancy appears in the oxidation term: the computed cage oxidation gap (−0.462 V) is more than
three times the supplied one (−0.130 V), and the computed same-medium free-donor gap in DMSO
(−0.243 V) lies in between; the free-ligand versus intact-cage transfer is not resolved by the data.

---

## 7. What the results do and do not establish

**Established (conditional on the declared model).**

1. The cis-Pd2L2F2 topology is geometrically and energetically accessible in both cages, with small
   ligand strain and registry-degenerate barrels.
2. In both cages the fluorenone ligand is a better electron acceptor than the Pd(II) node, by
   0.21–0.97 eV depending on the treatment of the metal reference, and it is the site that actually
   receives the electron.
3. All four channels are nominally exergonic; C_T is more strongly driven than C_P in both channels.
4. The E_C convention is self-consistent and numerically unimportant at these separations.

**Not established.**

* Whether charge separation actually competes with other decay channels. No electronic coupling,
  reorganisation energy, excited-state lifetime, transfer rate or branching fraction was computed.
* Any charge-separated-state geometry or energy: the +3/+5 cage states are vertical at the ground-state
  geometry, so they characterise the destination at the Franck–Condon point only. The 0.174 eV metal
  relaxation energy is carried as a scenario precisely because it is not in the nominal number.
* The absolute potentials: the computed scale is offset from experiment by 0.11–0.53 V and was used
  only for differences.
* Whether the Pd channel of C_P is exergonic; this remains model-dependent (S4 versus S5).
* Anything about assembly, speciation, counterion effects, or the +4 charge environment, none of
  which is represented (the SMD model is applied to a highly charged cation without counterions).

---

## 8. Assumptions and limitations

1. **No measured Pd reduction potential exists.** The metal reference is constructed from a computed
   metal-minus-fluorenone offset plus the supplied cage reduction, assuming equal environmental
   shifts at the two acceptor sites. Its medium spread is itself 0.158 eV.
2. **Mixed solvents in the supplied data**: C_P electrochemistry in MeCN, C_T in DMSO. The computed
   solvent transfer for the fluorenone attachment (0.137 eV) is used to size the inconsistency, not
   to correct the nominal values.
3. **Free-ligand optical data applied to intact cages**, and the P optical sample is the N-hexyl
   analogue while the computed P is N-methyl (computed E_ox shift −0.078 V; the E_00 shift is not
   determinable from the supplied data).
4. **Cage geometries are GFN2-xTB, not DFT**, because no force field in this environment
   parameterises Pd (RDKit UFF has no Pd parameters; a single-bond Pd–N graph cannot be kekulized).
5. **Single points on fixed geometries with implicit solvation**; no explicit solvent, no
   counterions, no counter-charge correction for a +4 cation.
6. **TD-DFT at PBE0/def2-SVP with TDA**: systematic blue shift, no vibronic or solvatochromic
   refinement.
7. **The Coulomb term is a point-charge model** with a bulk permittivity; its insensitivity at
   7.9–9.8 Å does not validate that form for a delocalised charge pair in a polycation.
8. **One consistency-check state** (T radical cation in MeCN) comes from an SCF that did not
   converge; it is used in no reported conclusion, and all same-medium statements about T use the
   completed DMSO run.
9. **The supplied E_00 envelopes are digitisation/normalisation sensitivities**, not confidence
   intervals, and were propagated as such — one at a time, never combined into a total error bar.

---

## 9. Resource use and reproducibility

Roughly 31.6 h of summed job wall time and 218 core-hours of user CPU across 104 jobs with recorded
timings (54 native ORCA, 16 native xtb, 32 managed analysis programs, 2 predefined-action probes); the four largest single jobs were the two PdN4 node optimisations (~17–18 ks wall each) and
the T radical-cation optimisation (~11 ks). Peak concurrent reservation was 48 cores (the task
budget), 0 GPUs.

Every reported number is reproduced by the managed analysis programs listed below, which read either
the supplied data file or the archived ORCA outputs:

| program | output | contents |
|---|---|---|
| `code/parse_orca_inventory.py` | `outputs/orca_inventory.json` | energies, charges, fragment spins, frontier orbitals, TD-DFT roots |
| `code/summarise_gfn2_scan.py` | `outputs/gfn2_scan.json` | 14 relaxed barrels: energies, spans, contacts |
| `code/topology_check.py` | `outputs/topology_check.json` | cis-PdN4 angles and donor assignment |
| `code/electronic_detail.py` | `outputs/electronic_detail.json` | cage frontier orbitals, Pd character |
| `code/pet_analysis.py` | `outputs/pet_analysis.json` | the four channels, Pd reference, Coulomb and optical checks |
| `code/robustness_grid.py` | `outputs/robustness.json` | the seven-scenario grid |
| `code/cross_cage_decomposition.py` | `outputs/cross_cage_decomposition.json` | cross-cage terms and corrections |
| `code/state_qualifiers.py` | `outputs/state_qualifiers.json` | convergence flags, same-medium gaps |
| `code/report_numbers.py` | `outputs/report_numbers.json` | the audited table behind this report |

Raw ORCA outputs for every state are kept at their original job paths
(`outputs/execution_jobs/<job_id>/stdout.log`) and mirrored for convenience under
`outputs/orca_logs/`. Cage geometries used throughout are `outputs/redox_inputs/cage_C_P_min.xyz`
and `outputs/redox_inputs/cage_C_T_min.xyz`.