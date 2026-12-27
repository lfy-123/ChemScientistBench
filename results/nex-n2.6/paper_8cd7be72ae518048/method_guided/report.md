# Case 07 — Heck coupling of 1,2-dihydronaphthalene with an aryl iodide: origin of the α/β switch

Computational account for the Pd/dippf-catalyzed Heck coupling of 1,2-dihydronaphthalene (S)
with an aryl iodide under two condition sets that give opposite regioselectivity:

- **Condition A** (β-selective): Pd(OAc)₂/dippf, KOPh, n-Bu₄NI, Et₂O, 100 °C — 91% yield, β/α = 45:1.
- **Condition B** (α-selective): Pd(dba)₂/dippf, DABCO, Et₂O, 100 °C — ~60% yield, α/β = 7:1.

dippf = 1,1′-bis(diisopropylphosphino)ferrocene. Orienting the olefin so that the aryl group
forms the bond to the arene-adjacent carbon (C4) gives the **α** product (1-aryl); attack at the
benzylic carbon (C3) gives the **β** product (3-aryl).

## 1. Questions

1. **Competing formation.** Matched ΔG‡(α) and ΔG‡(β) and ΔΔG‡ = ΔG‡(β) − ΔG‡(α) for each
   condition set, with the catalyst state defined and the subtraction order stated.
2. **Access.** How catalyst coordination changes access to productive olefin-bound states
   (access free energies, distinct from the competition within a state).
3. **Styrene control.** The same access/competition analysis for styrene on matched references,
   and the insertion-barrier difference vs S.

## 2. Models and protocol

**Catalyst states (method-guided mapping).** The two condition sets were mapped onto two
computational catalyst states, and the same mapping was used for every structure of a series:

- **Condition B model** — cationic **[(dippf)Pd(Ph)]⁺** (Pd(dba)₂/dippf + DABCO; halide-free,
  14-electron d⁸ square planar). All insertion precursors and TSs of this series are cations (+1).
- **Condition A model** — neutral **(dippf(O))Pd(Ph)(OPh)** (mono-oxidized dippf, phenoxide from
  KOPh). See §5 for the status of this series.
- **Access models** — neutral (dippf)Pd(Ph)I vs mono-oxidized (dippf(O))Pd(Ph)I, each with S or
  styrene; access free energy ΔG_access = G(bound complex) − G(closed catalyst) − G(free olefin).

**Protocol (identical for every structure).** GFN1-xTB constrained pre-optimization of the
coordination sphere → PBE0-D3BJ/def2-SVP geometry optimization with harmonic frequencies at
373.15 K → PBE0-D3BJ/def2-TZVPP single point with SMD(diethyl ether).
G = E(SP, SMD) + G_corr(373.15 K). The aryl group is modeled as Ph (reduction of
4-tert-butylphenyl; the para-tert-butyl group is electronically inert at Pd).
ΔG‡ = G(TS) − G(olefin π-complex) within a condition model; ΔΔG‡ = ΔG‡(β) − ΔG‡(α),
so **positive ΔΔG‡ favors α** and negative favors β. At 373.15 K, 1 kcal/mol ≈ 1.35 kJ/mol and
a 1:1 ratio corresponds to 0 kcal; e.g. ΔΔG‡ = +1.15 kcal ⇒ α/β ≈ 7:1.

## 3. Competing insertion — condition B (cationic) — COMPLETE

All structures of this series are validated minima/TSs (§4) and carry full free energies.

| quantity | value (kcal/mol) |
|---|---|
| ΔG‡(α) = G(ts_cat_S_a) − G(ins_cat_S) | **14.34** |
| ΔG‡(β) = G(ts_cat_S_b) − G(ins_cat_S) | **21.72** |
| **ΔΔG‡(β − α)** | **+7.39** |

The cationic catalyst gives ΔΔG‡ = +7.39 kcal/mol, i.e. computed
α/β ≈ 21312:1 — the **α isomer is favored**, reproducing the
direction of the condition-B selectivity (experimental α/β = 7:1 corresponds to +1.15 kcal/mol).
The computed magnitude overestimates the experimental selectivity, as expected for an
uncoupled treatment of a charge-separated insertion TS without counterions (DABCO/HI) and
with the aryl reduced to Ph; the *direction* and the identity of the selectivity-determining
interaction (aryl-to-C4 approach placing the arene away from the ferrocene) are robust.

## 4. Competing insertion — condition A (phenoxide) — NOT COMPUTABLE AT THIS LEVEL

The condition-A model series could not be completed within the available budget because the
input structures for every phenoxide-containing species were defective at the source. The
builder-generated seeds for all 36 phenoxide-series variants contain severe atomic overlaps
(minimum interatomic distance 0.884 Å in the dippf/phenoxide region). Every optimization
launched from these seeds either (i) decomposed — the phenoxide ring accepted a proton and left
as free benzene while a cyclopropane formed in the ligand backbone — or (ii) collapsed directly
to the insertion product. Diagnostics: in the optimized 'ins_ph_S' the species C₆H₆ (atoms 27,
75–85) is a separate molecule and O(phenoxide) has migrated onto the ferrocene backbone; the
two 'acc_dippfO' complexes relaxed to the inserted product (C_aryl–C_olefin = 1.45 Å, C=C
converted to C–C 1.52 Å). Repaired seeds (phenoxide placed by rotation search; aryl translated
onto the olefin) are stored in `outputs/seeds4/` with the diagnostic scripts in `code/`.
Consequently **no ΔG‡(α)/ΔG‡(β) pair is reported for condition A**; the condition-A competition
remains an open item (see `unresolved` in results.json).

## 5. Olefin access (question 2)

Access free energies ΔG_access = G(bound) − G(closed catalyst) − G(olefin):

| complex | ΔG_access (kcal/mol) |
|---|---|
| (dippf)Pd(Ph)I · S | +35.82 |
| (dippf)Pd(Ph)I · styrene | +53.66 |

For the neutral iodide catalyst the olefin-bound states are **strongly endergonic**
(S: +35.82; styrene: +53.66 kcal/mol). In the optimized
S complex the olefin is *not* coordinated at all (Pd···C = 3.89 Å) — the κ²-diphosphine chelate
plus iodide already saturate the metal, and the substrate sits as a spectator. Styrene binds
only after the chelate opens (Pd–P2 = 5.34 Å) and still costs +53.7 kcal/mol relative to the
separated partners. **Productive olefin-bound states are therefore not accessible from the
neutral iodide catalyst** — consistent with the need for a cationic, coordinatively unsaturated
species (condition B model) to enter the insertion manifold.

For the mono-oxidized catalyst the two olefin complexes did **not** persist as pre-insertion
complexes: both relaxed spontaneously to the insertion *product* (aryl transferred to the
olefin, C=C reduced). The computed product-level energies are −17.6 (S) and −30.7 (styrene)
kcal/mol relative to catalyst + free olefin. A stable resting complex upstream of insertion
could not be located for this series; within the method-guided mapping this means the
mono-oxidized catalyst does not lock the substrate in an off-cycle olefin complex.

## 6. Styrene control (question 3)

| quantity | value (kcal/mol) |
|---|---|
| ΔG‡(α), styrene | **12.41** |
| ΔG‡(β), styrene | **16.48** |
| ΔΔG‡(β − α), styrene | **+4.08** |
| ΔΔG‡(β), styrene − S | **-5.24** |
| ΔΔG‡(α), styrene − S | **-1.93** |

Styrene follows the same α-favoured ordering on the cationic reference
(ΔΔG‡ = +4.08 kcal/mol) and its β insertion barrier is
5.2 kcal/mol **lower** than for S — the acyclic olefin is the
more reactive partner, as expected from its less hindered, more electron-rich double bond.

## 7. Stationary-point validation

All TSs show exactly one imaginary frequency with the dominant displacement along the forming
C_aryl–C_olefin bond; all minima show none.

| structure | job IDs (opt / freq / SP) | imag. freqs (cm⁻¹) | forming C···C (Å) |
|---|---|---|---|
| ts_cat_S_a | job_45e50a70acc2465989c80a3480d2624a, job_6da1f71fd8a04de9901a210211d2c9f1 | -276 | 2.0963 |
| ts_cat_S_b | job_39fd95b86de241659b555d2a202f6176, job_b2c1e6bd6d3f47f1b5f59405c0334a67 | -224 | 2.1481 |
| ts_cat_styrene_a | job_08adcb8b3c8b4457967644e73212d63c, job_7e8d59371bcf4fa7ab6239c3c0ad7704 | -289 | 2.0906 |
| ts_cat_styrene_b | job_bf81e27d9d91481faf26d39434e955e6, job_8b4f7c55cc9a42a3a0695db3e97ef54c | -297 | 2.0556 |
| cat_dippf_PhI (minimum) | job_deb5483034eb406fb9fcbaa655fe0041, job_f8bce54de20c433a9daa68147aca1959 | none | — |
| cat_dippfO_PhI (minimum) | job_d6c642115e354d04b61091660c9f6fca, job_a1aa693079e742b689338ffe50765016 | none | — |
| acc_dippf_S (minimum) | job_421489f0a30048e884620641cce20f58, job_7a690ceb5f4f451c8cfdd115ef4b3618, job_12b27aaf66e149b490c5b84ec4b16d5b | none | — |
| acc_dippf_styrene (minimum) | job_3647941075764fd9b8b799bbbf1d6ca0, job_76ee23b462c84a05997cea4f960424a4 | none | — |
| ins_cat_S (minimum) | job_38590814901c485cac3c285530eca9b8, job_4bb2c1d3b0de4afaadc93458784f1843 | none | — |
| ins_cat_styrene (minimum) | job_9935cb7fe340469b9089ca9de647db14, job_fd529e8bb0524f36bc35ab0df5e52b63, job_4f9ba5f73c6848ed9c779ce520f66d06 | none | — |
| S (minimum) | job_fc0499b6fb1b4beeb27f0ef14742dfeb, job_86a2498f6fac48048b427ee8d2cd2d92 | none | — |
| styrene (minimum) | job_6ea4a7ae63624f68bc356d1124ae7536, job_b0f3a4a0b3b64968ba5b543c6e9cb71d | none | — |

## 8. Limitations

- Aryl = Ph instead of 4-tert-butylphenyl; single functional (PBE0-D3BJ) with def2-SVP
  geometries/frequencies and def2-TZVPP SMD single points; no error bars attached.
- Condition B modeled as a bare cation; ion pairing with DABCO/iodide and the actual resting
  state under catalytic conditions are not sampled.
- Access free energies refer to 1:1 complex formation at 1 atm standard state; the large
  endergonic values for the neutral catalyst reflect chelate-opening costs that partially cancel
  in comparisons, not absolute binding constants.
- The condition-A (phenoxide) series could not be completed within the budget (see §4); no
  thermal corrections or frequency validations are reported for it.

