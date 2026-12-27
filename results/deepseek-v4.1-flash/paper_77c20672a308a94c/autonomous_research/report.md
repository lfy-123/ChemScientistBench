# What the 3T-CN substitution actually does to a PM6-type backbone

## Answer in one paragraph

The change is **not** "a narrow-gap unit is inserted, so the gap narrows". The isolated units do behave that way: 3T-CN has a smaller Kohn-Sham gap than BDT-F
(2.29 vs 3.21 eV) and a LUMO 0.10 eV above BDD's. But once 3T-CN sits at the fourth
backbone site, **its own frontier orbitals drop out of both band edges** — it carries 0.1 %
of the chain HOMO and 7.0 % of the chain LUMO, and its levels are hybridised ~0.05 eV
*below* the HOMO. What survives incorporation is a small, uniform **tightening** of the
frontier levels (chain HOMO −4.809 vs −4.751 eV, vertical IP 5.68 vs 5.62 eV, LUMO also
deepened by 0.04 eV) plus a **geometric** change at the junction: the BDT-F→3T-CN link is
near-coplanar (177.9°, 2.1° from planar; relaxed torsion barrier 61.5 kJ/mol) against a
twisted BDT-F→BDD link (168.3°, 11.7°; 35.7 kJ/mol). The aggregation difference the model
supports is therefore **structural, not electronic**: at identical relative stacking geometry
the BDT-F–BDD ending binds a partner about twice as strongly (−98.0 vs −52.7 kJ/mol) purely
because its bowed shape presents 40 close atom pairs instead of 3 — per unit of r⁻⁶ contact
weight the two endings are equal within 2 %.

## 1. Representation and what each level is allowed to claim

Seven molecules, all methyl-substituted (2-ethylhexyl/octyl → CH₃), all H-capped at free
backbone ends, formulas verified against the input specification
(`outputs/structures/build_summary.json`):

| object | role | formula | atoms |
|---|---|---|---|
| `BDTF_control` | constituent unit | C20H12F2S4 | 38 |
| `BDD_control` | constituent unit | C20H12O2S4 | 38 |
| `3TCN_control` | constituent unit | C15H11NS3 | 30 |
| `dyad_A_BDTF_BDD` | junction | C40H22F2O2S8 | 74 |
| `dyad_B_BDTF_3TCN` | junction | C35H21F2NS7 | 66 |
| `chainA_BDTF_BDD_BDTF_BDD` | backbone | C80H42F4O4S16 | 146 |
| `chainB_BDTF_BDD_BDTF_3TCN` | backbone | C75H41F4NO2S15 | 138 |

3T-CN is attached through its 5″ position to the third BDT-F C6p; its unprimed 5 position is
H-capped. The three levels are used strictly as three different claims:

* **constituent unit** — a property of an isolated molecule, never quoted as a polymer result;
* **junction dyad** — what the *link* does, including its own torsion and charge-transfer character;
* **four-unit chain** — the smallest object in which incorporation itself can be measured.

## 2. Actions taken (all managed jobs)

1. **Graph build** (RDKit, `code/build_graphs.py`) → 7 structures + label/atom-index maps.
2. **Geometry**: GFN2-xTB 6.7.1 optima (managed batch actions, neutral singlet declared).
3. **Electronic structure**: ORCA 6.1.1 `! r2SCAN-3c TightSCF DefGrid3 FMOPop` with
   `Print[P_Mulliken]`, `Print[P_Loewdin]`, `Print[P_Hirshfeld]`, `Print[P_AtPopMO_L]` on all
   seven objects — 7 × ~10 min, all SCF-converged and normally terminated.
4. **Ions**: 14 Δ-SCF UKS doublet single points (charge ±1) at the neutral geometries.
5. **Excited states**: TDA, 6 roots, singlet, on the two dyads only.
6. **Torsion scans**: pysisyphus relaxed scans of both junctions on the xTB surface, 0–180° in 10° steps.
7. **Stacks**: rigid same-conformer π-stacks of both dyads on one matched grid with a hard
   clash screen; 5 r2SCAN-3c dimer single points.
8. **Consolidation**: one programmable analysis job (`code/final_analysis.py`, job
   `job_2d3a104fdd1f4daa85647a81bc470444`) that re-parses every log and emits
   `outputs/analysis/final_analysis.json`; every number below comes from that file.

### A convention that matters for the arithmetic

ORCA prints `FINAL SINGLE POINT ENERGY` **after** the TDA block. For the two dyad decks,
that number contains the root-1 TDA energy (−4.841 ...), so it is *not* a ground-state energy.
The analysis therefore uses **E_ground = E_SCF + E_D4 + E_gCP** everywhere. For the five
objects without TDA the identity `FINAL − (E_SCF+E_D4+E_gCP)` closes to ≤ 6.4·10⁻¹⁰ Eh, which
validates the convention (E9).

## 3. Constituent units (the reference that does *not* transfer)

| | HOMO / eV | LUMO / eV | gap / eV | dipole / D | IP / eV | EA / eV |
|---|---|---|---|---|---|---|
| BDT-F | −5.2597 | −2.0517 | 3.2079 | 0.81 | 7.118 | 0.265 |
| BDD | −5.1148 | −2.9548 | 2.1600 | 0.02 | 6.780 | 1.258 |
| 3T-CN | −5.1392 | −2.8519 | 2.2873 | 4.31 | 6.933 | 1.066 |

Isolated, 3T-CN is a **higher-LUMO, narrower-gap, strongly polar** unit relative to BDD. Every
naive expectation about the substituted polymer follows from that row — and every one of those
expectations fails at the chain level.

## 4. The junction dyads: same link topology, different electronic role

| | dyad A (BDT-F–BDD) | dyad B (BDT-F–3T-CN) |
|---|---|---|
| HOMO / eV | −4.7818 | −4.8407 |
| LUMO / eV | −3.0918 | −3.0691 |
| gap / eV | 1.6899 | 1.7715 |
| dipole / D | 2.118 | 5.222 |
| vertical IP / EA / eV | 6.042 / 1.776 | 6.118 / 1.747 |
| HOMO on BDT-F | 73.1 % | 65.7 % |
| LUMO on acceptor | 83.1 % (BDD) | 79.6 % (3T-CN) |
| S1 energy / fosc | 1.795 eV / 0.004 | 1.969 eV / 0.122 |
| leading S1 configuration | 211→213, w 0.82 | 183→184, w 0.69 |
| estimated S1 charge transfer | 0.59 e | 0.32 e |

Both dyads are donor–acceptor: the HOMO is BDT-F, the LUMO is the fourth unit, so S1 is a
charge-transfer state with small oscillator strength. That part of the picture *does* hold at
the junction.

**But the junction is also a geometric object.** Using the GFN2-xTB geometries and relaxed
scans:

| junction | dihedral | deviation from planar | relaxed barrier |
|---|---|---|---|
| BDT-F C6p → BDD C5a | 168.29° | 11.7° | 35.7 kJ/mol |
| BDT-F C6p → 3T-CN C5d | 177.89° | 2.1° | 61.5 kJ/mol |

The nitrile occupies the position that would carry an ortho C–H across the BDD link, so the
substituted junction is both flatter and about 1.7× stiffer. This is a genuine junction-level
consequence of the substitution, distinct from any electronic effect.

## 5. Incorporation: where the isolated-unit picture dies

Four-unit chains, per-unit Loewdin shares of each frontier orbital (MO index in brackets):

| chain | unit 1 | unit 2 | unit 3 | unit 4 |
|---|---|---|---|---|
| A HOMO [422] | BDT-F 21.1 % | BDD 28.4 % | BDT-F 46.7 % | BDD 2.8 % |
| A LUMO [423] | 5.9 % | 62.7 % | 15.5 % | 14.8 % |
| B HOMO [394] | BDT-F 35.5 % | BDD 37.3 % | BDT-F 25.4 % | **3T-CN 0.1 %** |
| B LUMO [395] | 4.7 % | 69.8 % | 17.2 % | **3T-CN 7.0 %** |
| B H−1 [393] (−4.863 eV) | 8.7 % | 4.1 % | 48.0 % | **3T-CN 38.1 %** |

**The 3T-CN unit is not the edge.** Its levels appear as a hybridised H−1, 0.05 eV below the
HOMO, and the LUMO stays on BDD. The substitution therefore does *not* do what the unit
data predicted.

### Same substitution, three levels of organisation

| quantity | unit level (3T-CN − BDD) | dyad level (B − A) | chain level (B − A) | surviving fraction |
|---|---|---|---|---|
| HOMO / eV | −0.024 | −0.059 | −0.058 | ~240 %* |
| LUMO / eV | **+0.103** | +0.023 | **−0.044** | sign inverted |
| gap / eV | +0.127 | +0.082 | **+0.014** | 11 % |
| IP (vertical) / eV | +0.153 | +0.075 | +0.058 | 38 % |
| EA (vertical) / eV | **−0.192** | −0.029 | **+0.007** | sign inverted |
| dipole / D | +4.292 | +3.104 | +0.929 | 22 % |

\* the HOMO difference is not a cancellation but a *replacement*: at the chain level the HOMO
shift comes from re-hybridisation of the whole segment, not from the 3T-CN HOMO sitting higher.

So: **89 % of the unit-level gap difference disappears on incorporation, the LUMO and EA
differences reverse sign, and three quarters of the dipole difference is quenched.** Any model
that adds unit properties to predict the backbone overestimates the effect by 3–30× and gets the
acceptor side wrong. This is the central methodological result.

### What *does* survive

* HOMO and IP both move the same way and by the same amount (−0.058 eV, +0.058 eV): the
  substituted segment is a slightly **deeper, less easily ionised donor**.
* The LUMO deepens too (−0.044 eV) even though the 3T-CN LUMO is *higher* than the BDD LUMO —
  an incorporation effect with the opposite sign to the constituent-unit expectation.
* The segment dipole grows by 0.93 D, i.e. ~22 % of the unit-level 4.29 D, because the polar
  nitrile is embedded in a delocalised π system that screens it.

### Energetics of the substitution itself

Atom-balanced isodesmic reactions (net atom balance verified element-by-element as exactly zero):

```
chainB + BDD  ->  chainA + 3T-CN      ΔE = +18.19 kJ/mol
dyadB  + BDD  ->  dyadA  + 3T-CN      ΔE = +11.48 kJ/mol
```

Placing 3T-CN at that site is uphill, and more uphill in the longer backbone — the segment
accommodates the nitrile unit less well than an isolated pair does.

## 6. Donor character and the cation

| | chain A | chain B |
|---|---|---|
| vertical IP / eV | 5.619 | 5.677 |
| vertical EA / eV | 2.262 | 2.269 |
| fundamental gap / eV | 7.881 | 7.946 |
| hole on unit 1 / 2 / 3 / 4 | 0.319 / 0.140 / 0.382 / 0.150 | 0.324 / 0.154 / 0.347 / **0.168** |

(Loewdin spin populations, total spin 1.000 in every cation.) The 3T-CN unit holds **16.8 %** of
the hole — statistically the same as the fourth BDD holds in the unsubstituted chain (15.0 %) and
far less than either BDT-F (32–35 %). The substitution therefore does **not** create a localised
hole-trapping donor site; it deepens the whole segment's donor level slightly.

## 7. Aggregation tendency: what can and cannot be concluded

Rigid same-conformer stacks, fragment 2 generated by a **proper rotation** (180° about the
in-plane intermediate principal axis, determinant +1) so both fragments are isoenergetic, then
displaced along the stacking normal with a 2.0 Å long-axis slip and screened for clashes
(min interfragment distance ≥ 3.10 Å). E_int = E(dimer) − 2·E(monomer).

| d0 / Å | E_int A / kJ mol⁻¹ | E_int B / kJ mol⁻¹ | ratio | min dist A / B | pairs < 4 Å A / B |
|---|---|---|---|---|---|
| 4.20 | −125.5 | (clash: 3.00 Å) | — | 3.21 / — | 102 / — |
| 4.60 | −98.0 | −52.7 | 0.54 | 3.50 / 3.36 | 40 / 3 |
| 5.00 | −66.2 | −32.9 | 0.50 | 3.80 / 3.73 | 9 / 3 |

Decomposition at d0 = 4.60 Å (kJ/mol):

| | total | SCF | D4 | gCP |
|---|---|---|---|---|
| A | −98.0 | −40.5 | −57.6 | +0.1 |
| B | −52.7 | −19.9 | −32.7 | +0.0 |

**The raw difference is a contact-count effect, not a per-contact electronic one.** Normalised by
the summed interfragment r⁻⁶ weight (Σ r⁻⁶, Å⁻⁶): A −1263.6 vs B −1284.0 kJ mol⁻¹ Å⁶ at 4.60 Å
(1.6 % apart), and −1267.3 vs −1135.7 at 5.00 Å. The dispersion-only parts are −742.5 vs −798.1.

Why the contact counts differ is **shape**, measured on the isolated dyads:

| | out-of-plane RMS | max | end-unit plane angle |
|---|---|---|---|
| BDT-F–BDD | 0.661 Å | 1.771 Å | 22.82° |
| BDT-F–3T-CN | 0.413 Å | 1.257 Å | 1.88° |

The 3T-CN ending is flatter, so a rigid face-to-face partner finds fewer contacts — the same
flattening that makes its junction coplanar in §4. The four-unit chains inherit this: single-plane
RMS rises to 1.584 Å (A) and 1.367 Å (B), with end-unit plane angles of 48.1° and 35.1°.

**This is not an aggregation free energy.** It is a rigid, single-orientation, zero-temperature
interaction energy of two isolated dyads, with no entropy, no conformational sampling, no
environment and no crystal packing. It ranks *contact multiplicity*, and that is all that should
be read from it. In particular it must not be converted into a statement about which composition
aggregates more in a film.

## 8. Established vs unresolved

**Established within this model**
1. The isolated-unit picture inverts on incorporation: 89 % of the gap difference, all of the LUMO
   and EA differences (which reverse sign) and 78 % of the dipole difference are quenched.
2. 3T-CN is not a band-edge unit in the four-unit backbone (0.1 % HOMO, 7.0 % LUMO); it enters as
   a hybridised H−1 at 38 % weight.
3. The substituted segment is a slightly deeper donor: HOMO −0.058 eV, IP +0.058 eV, both from
   independent observables (eigenvalue and Δ-SCF).
4. The BDT-F→3T-CN junction is near-coplanar and 1.7× torsionally stiffer than BDT-F→BDD.
5. On an atom-balanced isodesmic scale the substitution is uphill by 11.5–18.2 kJ/mol.
6. The stacking difference is fully explained by contact multiplicity, with equal per-contact
   energies.

**Not established / cannot be separated here**
* Whether the residual ~0.05 eV shifts are *electronic* (conjugation/induction through the
  nitrile) or *steric/geometric* (the flatter junction changing the effective conjugation length).
  The two changes are simultaneous in this backbone; only the rigid-stack normalisation and the
  isodesmic balance partially disentangle them, and neither is decisive.
* Anything about composition: the two chains correspond to one substitution in four units (25 %
  local stoichiometry). The 5/10/15/20 % labels are site ratios; no composition series, random
  sequence or chain-length distribution was calculated.
* Anything about bulk: no band structure, polaron, interchain coupling, dielectric screening,
  morphology or free energy.
* Absolute comparison with experiment: Kohn-Sham gaps are not optical gaps, and the TDA singlets
  (no range-separated correction) overestimate CT energies; the S1 numbers are diagnostics only.

## 9. Reproducibility

Software: ORCA 6.1.1 (r2SCAN-3c: r2SCAN + def2-mTZVPP-type basis + D4 + gCP; TightSCF, DefGrid3,
FMOPop, `Print[P_AtPopMO_L]`), xTB 6.7.1 (GFN2-xTB optima), pysisyphus (relaxed dihedral scans),
RDKit (structure construction), Python/numpy (managed analysis job).

Key settings: neutral singlet for all neutrals; UKS doublet at charge ±1 for IP/EA; TDA 6 roots
singlet for the dyads; `%pal`/`%maxcore` sized inside the per-job CPU/memory reservation
(6 cores × 2500 MB for the units and dyads, 12 × 3000 MB for the chains and 6 × 2500 MB for the
dimers).

Input decks: `code/orca_sp/*.inp` (7 single points + 5 dimer grid points), `code/orca_sp/ip_*.inp`
and `ea_*.inp` (14 ion runs). Scripts: `code/build_graphs.py`, `code/build_dimers_v9.py`,
`code/final_analysis.py`. Consolidated numbers: `outputs/analysis/final_analysis.json`
(= `outputs/execution_jobs/job_2d3a104fdd1f4daa85647a81bc470444/outputs/final_analysis.json`);
its human-readable printout is `outputs/analysis/final_analysis_stdout.log`. The complete artifact
list is in `report/results.json` → `reproducibility.artifact_index`.

Integrity: all 7 objects SCF-converged and normally terminated; Loewdin and Hirshfeld atomic
charges integrate to |q| ≤ 1·10⁻⁴ e; per-MO Loewdin unit shares sum to 98.9–100.2 % of each
frontier orbital (0.1 % print threshold); formulas and atom counts match the specification for
all seven structures.
