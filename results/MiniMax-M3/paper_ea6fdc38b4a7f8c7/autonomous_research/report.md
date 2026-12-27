# Benzoate substitution of α-carbonyl TEMPO alkoxyamines: what the computed evidence supports

**Task:** account for the contrasting benzoate-substitution outcomes and electrochemical behaviour
of the seven α-carbonyl TEMPO-derived alkoxyamines PI1–PI7, and for how carbonyl functionality,
α-carbon substitution and side-chain structure control productive substitution versus unproductive
reaction under the stated experimental conditions.

**Evidence base:** 118 native ORCA 6.1.1 calculations (r2SCAN-3c + SMD), a CREST/GFN2-xTB
conformer ensemble (2091 conformers), an identity/structure audit of all seven substrates, and the
managed reduction job `job_e6166e71696040c481d69ff902235564`. Conventions, sign definitions, the
failure inventory and the artifacts that must not be cited are documented in
`research/methods_and_conventions.md`. Every number below is a **thermodynamic** difference
between optimised minima (or between a minimum and a fixed-geometry single point) unless stated
otherwise; **no transition states, no activation barriers and no rate constants were computed**.

---

## 0. Headline outcome (read this first)

1. **The computed reaction energies do not reproduce the observed yield order.** The productive
   benzoate-substitution channel is endothermic by **+32.0 to +36.1 kcal/mol for every one of the
   seven substrates**, a spread of only 4.1 kcal/mol, while the observed yields run
   82 % (PI1) → 70/66 % (PI2) → 44 % (PI3) → 12 % (PI7) → 0 % (PI5, PI6) → 0 % (PI4). No
   monotonic dependence on carbonyl type (ketone, ester, Weinreb amide, aldehyde, acid) or on
   α-carbon substitution is present in the computed ΔE. **This is a negative result and is reported
   as such.**
2. **The computed oxidation-potential ordering is not reproduced by the observed voltammetry.**
   Computed Eox versus Fc spans only 0.37 V across the seven substrates (all *negative*, i.e.
   2.3–2.6 V below the observed values), and the rank order disagrees with experiment
   (computed easiest→hardest PI6 < PI4 < PI2 < PI1 < PI7 < PI3 < PI5; observed
   PI1 ≈ PI4 < PI3 < PI2 < PI7 < PI5 < PI6). The ranking is also **not stable** against the choice
   of neutral reference geometry (see §3.4).
3. **What the computations *do* discriminate** is (i) the **conformational ensemble of the two
   Weinreb amides** (PI3 syn/anti 0.53/0.47 versus PI4 syn/anti 0.92/0.08, with **no** chelated
   conformer for either and a DFT syn–anti gap of only 0.03 / 0.38 kcal/mol, so the difference is
   entropic/statistical rather than enthalpic); (ii) the **extra intramolecular H-atom-transfer
   sites** that only the butyl side chain (PI4) provides; (iii) the **identity of the oxidation**
   (N-centred aminoxyl radical cation with Cα–O bond elongation of 0.05–0.06 Å and O–N shortening
   of ~0.11 Å), which makes Cα–O cleavage the chemically reasonable follow-up and is consistent
   with the irreversible voltammograms; and (iv) a **quantified, condition-matched comparison of
   the productive channel in MeCN versus DCM for PI7**.
4. **The strongest experimental counter-example is PI7:** its MeCN voltammogram is *reversible*
   (E1/2 = 0.95 V, i.e. the radical cation is electrochemically persistent) yet it gave only 12 %
   benzoate. Electrochemical persistence of the radical cation therefore does **not** imply
   productive capture — and PI7's yield was measured under **unmatched** DCM screening conditions
   (0.2 M, 6 F/mol, no water quantity), so PI1-vs-PI7 yield is not a condition-matched comparison.
5. **Unresolved:** no computed quantity in this study ranks the seven substrates the way the
   yields do. The discriminating information is (on the evidence available) kinetic — barrier
   heights for benzoate capture, α-cation recombination, and the unproductive channels — and
   **no barrier was computed**. Whether the unproductive pathways are the retro-hemiaminal
   fragmentation, the hydrolysis, the α-cation recombination, or the radical-cation follow-up
   chemistry is **not resolved by this evidence**.

---

## 1. The seven substrates and the evidence baseline

Identity audit (`outputs/execution_jobs/job_4eb2dc6f386f43b4b15426d8dd852e98/outputs/identity_report.csv`,
built by `code/build_structures.py` from the atom-mapped SMILES in `code/substrate_definitions.json`):

| ID | Name | Class | Formula | Heavy atoms | Unassigned stereocentres | Observed outcome |
|---|---|---|---|---|---|---|
| PI1 | 1-Phenyl-2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)propan-1-one | secondary ketone | C18H27NO2 | 21 | 1 | 82 % benzoate, isolated; quasi-reversible E1/2 0.86 V |
| PI2 | Methyl 2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)propanoate | secondary methyl ester | C13H25NO3 | 17 | 1 | 70 % crude qNMR / 66 % isolated; reversible E1/2 0.90 V |
| PI3 | N-methoxy-N-methyl-2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)propanamide | secondary methyl Weinreb amide | C14H28N2O3 | 19 | 1 | 44 %; largely reversible E1/2 0.87 V |
| PI4 | N-methoxy-N-methyl-2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)hexanamide | secondary butyl Weinreb amide | C17H34N2O3 | 22 | 1 | no desired product; irreversible Ep/2 0.86 V, no reverse-scan feature |
| PI5 | 2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)propanal | secondary aldehyde | C12H23NO2 | 15 | 1 | no detected product; irreversible Ep/2 1.0 V with pronounced reverse-scan peak |
| PI6 | 2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)propanoic acid | secondary carboxylic acid | C12H23NO3 | 16 | 1 | no detected product; irreversible Ep/2 1.1 V with pronounced reverse-scan peak; no detection limit given |
| PI7 | 1-Phenyl-2-((2,2,6,6-tetramethylpiperidin-1-yl)oxy)ethan-1-one | primary ketone | C17H25NO2 | 20 | 0 | 12 % benzoate + 10 % SM (crude qNMR, **unmatched DCM screening**); MeCN CV reversible E1/2 0.95 V |

Each molecule carries one unassigned stereocentre at the α-carbon (PI7 has none, because its
α-carbon is CH2), so **every computed value is for an unspecified stereoisomer** and the
experiment is likewise reported without a stereochemical assignment.

Experimental facts taken directly from `data/system.json` and used here without modification:
baseline electrolysis (PI1–PI6) = 0.3 mmol substrate, 3.0 equiv benzoic acid, 2.0 equiv
2,4,6-trimethylpyridine (TMP), 0.3 mmol TBAPF6, 50 µL DI water, 3.0 mL anhydrous MeCN, undivided
cell, graphite anode/Pt cathode, 15 mA, 13 F/mol. CV in MeCN, 2.5 mM, 0.1 M TBAPF6, GC/Pt/Ag-AgNO3,
250 mV/s, Fc-calibrated; **for irreversible profiles Ep/2 is a half-peak potential, not a
half-wave potential**.

---

## 2. Computed thermochemical network (r2SCAN-3c/SMD(MeCN), "total" energy scale)

Energy identity used for every value, verified on all 118 native outputs:
`total = FSPE − (dispersion + gCP) = NRE + Electronic energy + CPCM dielectric + SMD CDS`
(max |residual| 1.19 × 10⁻⁹ Eh and 5.00 × 10⁻¹⁰ Eh respectively). All ΔE are
`ΣE(products) − ΣE(reactants)` in kcal/mol; the channels are atom- and charge-balanced
(audit in `research/methods_and_conventions.md` §3).

| Channel (definition) | PI1 | PI2 | PI3 (syn) | PI4 (syn) | PI5 | PI6 | PI7 |
|---|---|---|---|---|---|---|---|
| **Productive:** PI + Bz⁻ → benzoate + TEMPOOL | **+32.00** | **+33.88** | **+32.90** | **+36.06** | **+35.75** | **+33.97** | **+35.34** |
| Retro-hemiaminal: PI → α-dicarbonyl + N–H piperidine | −31.49 | −28.26 | −31.34 | −31.72 | −28.39 | −28.13 | −21.96 |
| Hydrolysis: PI + H2O → α-hydroxy carbonyl + TEMPOH | +2.48 | +6.92 | +3.16 | +7.05 | +7.43 | +6.77 | +8.52 |
| α-cation formation: PI → Cα⁺ (TEMPO-free) + TEMPOOL | +100.81 | +116.51 | +90.49 | +103.41 | +116.64 | +117.77 | +108.60 |
| α-cation trapping: Cα⁺ + Bz⁻ → benzoate | −68.81 | −82.63 | −57.59 | −67.35 | −80.89 | −83.80 | −73.26 |
| BDE(Cα–O), positive | 28.59 | 31.12 | 31.57 | 34.43 | 26.81 | 29.67 | 31.88 |
| BDE(N–O), positive | 38.80 | 42.77 | 40.14 | 39.11 | 42.13 | 42.97 | 42.32 |
| Electron affinity of the α-dicarbonyl (E(anion) − E(neutral)) | −72.07 | −60.77 | −49.98 | −55.13 | −72.82 | −62.81 | −78.20 |
| Bz⁻ + TMPH⁺ − BzOH + TMP (colli**dine** deprotonation of benzoic acid) | +4.95 kcal/mol (same for all) | | | | | | |
| PI6 acid + TMP → PI6 carboxylate + TMPH⁺ | +13.18 kcal/mol (PI6 only) | | | | | | |

Conventions: the "productive" channel is written with **benzoate** as the nucleophile because the
electrolysis medium contains 3 equiv benzoic acid and 2 equiv TMP; the computed neutralisation
`BzOH + TMP → Bz⁻ + TMPH⁺` is uphill by +4.95 kcal/mol, i.e. the base is only partially consumed by
benzoic acid, so free benzoate is present at a defined but non-trivial concentration. The α-cation
family is constructed **without the TEMPO group** by design; it models the dissociated ion pair
`Cα⁺ + TEMPOOL`, never a species in solution, and its energies are a thermodynamic decomposition,
not an intermediate energy.

**How to read this table.** The productive channel is uniformly uphill (+32 to +36 kcal/mol) and
essentially flat; the retro-hemiaminal fragmentation is uniformly downhill (−22 to −32 kcal/mol)
and, crucially, is downhill **even for PI1, the best-yielding substrate**; hydrolysis is mildly
uphill (+2.5 to +8.5 kcal/mol) and again flat. None of these three quantities separates
PI1 (82 %) from PI5/PI6 (0 %). The only large internal spreads are in α-cation formation
(+90.5 for PI3 to +117.8 for PI6; 27 kcal/mol) and in α-cation trapping (−57.6 for PI3 to −83.8 for
PI6; 26 kcal/mol), and these two large spreads very nearly cancel: their sum (the productive
channel) is flat. That cancellation is the single most important computed fact for the carbonyl
question.

---

## 3. Required result 1 — carbonyl functionality and the voltammetric record

### 3.1 The numerical comparison for the secondary substrates

Restricting to the six secondary substrates (PI1, PI2, PI3, PI4, PI5, PI6) the productive channel is

```
PI1 ketone        +32.00
PI2 ester         +33.88
PI3 Weinreb amide +32.90   (anti conformer: +32.93)
PI4 Weinreb amide +36.06   (anti conformer: +36.44)
PI5 aldehyde      +35.75
PI6 acid          +33.97
```

The carbonyl type therefore changes the computed ΔE by at most ~4 kcal/mol, and the sequence is
**non-monotonic in exactly the way that rules out a simple carbonyl-electrophilicity explanation**:
the ketone PI1 is the *most* uphill of the ketones and esters yet gives the *highest* yield; the
aldehyde PI5 is nearly as uphill yet gives none; the ester PI2 is more uphill than the amide PI3
yet gives more product.

The two large, opposing carbonyl-dependent terms are

* **ionisation cost** (how hard it is to make the Cα-centred radical cation with TEMPOOL loss):
  amide PI3 **+90.5** < ketone PI1 +100.8 < amide PI4 +103.4 < ketone PI7 +108.6 < ester PI2 +116.5
  < aldehyde PI5 +116.6 < acid PI6 +117.8;
* **α-cation trapping by benzoate** (how exothermic capture of the free α-cation by benzoate is):
  amide PI3 **−57.6** > amide PI4 −67.4 > ketone PI1 −68.8 > ketone PI7 −73.3 > aldehyde PI5 −80.9 >
  ester PI2 −82.6 > acid PI6 −83.8.

The amide is simultaneously the easiest to ionise *and* the least favourably trapped; the acid and
aldehyde are the hardest to ionise and the most favourably trapped. Both trends point the same way
in the observed data (PI3 44 % < PI2 70/66 %; PI5/PI6 0 %) except in one respect: **PI3 gives 44 %
of product, whereas PI4 — which has the *same* carbonyl and a nearly identical trapping and
ionisation profile — gives none.** That single comparison cannot be explained by any computed
energy in the table above (PI3 and PI4 differ by 12.9 kcal/mol in ionisation cost and 9.8 kcal/mol
in trapping, and by 3.2 kcal/mol in the productive channel). §4 treats that difference separately.

### 3.2 What the voltammetry actually reports, and how it maps onto the computations

| Substrate | Computed Eox, relaxed radical cation vs Fc (V) | Computed Eox, vertical (fixed-geometry) vs Fc (V) | Observed | voltammetric shape |
|---|---|---|---|---|
| PI1 | −1.626 | −0.936 | E1/2 0.86 V | quasi-reversible |
| PI2 | −1.585 | −0.940 | E1/2 0.90 V | reversible |
| PI3 | −1.803 | −1.026 | E1/2 0.87 V | largely reversible |
| PI4 | −1.553 | −0.941 | Ep/2 0.86 V | irreversible, **no** reverse-scan feature |
| PI5 | −1.836 | −0.898 | Ep/2 1.0 V | irreversible, pronounced reverse-scan peak |
| PI6 | −1.465 | −0.770 | Ep/2 1.1 V | irreversible, pronounced reverse-scan peak |
| PI7 | −1.649 | −1.027 | E1/2 0.95 V | reversible (MeCN CV) |

(Fc anchor: idealised D5h sandwich, fixed geometry, Δ = 0.247632 Eh = 6.7384 eV in MeCN;
0.254271 Eh = 6.9191 eV in DCM. `derived_quantities.csv` uses the partial-success optimisation
references instead of the fixed-geometry single points, which differ by ≈3 × 10⁻⁷ Eh.)

Three statements follow, and only three:

1. **The computed absolute values are not usable as potentials.** All seven are negative and
   2.3–2.6 V below the measured values. r2SCAN-3c systematically underestimates oxidation
   potentials; the constant offset is unquantified here. Only *differences* could have been
   meaningful, and they are not (point 2).
2. **The computed ordering is not the observed ordering.** Computed easiest→hardest is
   PI6 < PI4 < PI2 < PI1 < PI7 < PI3 < PI5; observed is PI1 ≈ PI4 < PI3 < PI2 < PI7 < PI5 < PI6.
   The two most obvious mismatches are at the extremes: **PI6 is computed to be the easiest to
   oxidise (by 0.16 V over PI4) but is observed to be the hardest (Ep/2 1.1 V)**, and **PI5 is
   computed among the hardest but is observed second-hardest with a *pronounced reverse-scan
   peak*, i.e. a species that is formed and then consumed**. The computed span is only 0.37 V
   across substrates whose measured potentials span 0.24 V (E1/2 0.86–0.95) plus two clearly
   harder oxidations (1.0 and 1.1 V) — the computed set does not even contain the 0.15 V step that
   separates the ester/amide/ketone group from the aldehyde/acid group in experiment.
3. **The *shape* of the voltammogram is the informative part, and it is consistent with the
   computed spin/structure analysis.** PI1/PI2/PI3/PI7 show a reversible or quasi-reversible
   response (E1/2), meaning the radical cation survives the sweep; PI4/PI5/PI6 are irreversible
   (Ep/2), meaning the radical cation is consumed. The computed radical cations are **N-centred
   aminoxyl radical cations** with the Cα–O bond already weakened (§3.3), which supplies a
   chemical reason for that consumption — and a reason why it should be *larger* for substrates
   whose radical cation is longer-lived. It does not, however, predict *which* substrates behave
   which way.

**PI6 deserves a specific caveat that cuts in the observed direction.** The computed PI6 oxidation
is of the **neutral acid** (−1.465 V vs Fc), but under the baseline electrolysis conditions
(2 equiv TMP) the carboxylate is the species present (computed PI6_CARBOXYLATE, q −1, m 1). The
computed deprotonation `PI6(acid) + TMP → PI6(carboxylate) + TMPH⁺` is **+13.18 kcal/mol** uphill,
i.e. 8.2 kcal/mol less favourable than the analogous deprotonation of benzoic acid (+4.95), so
PI6's carboxylate is only partially formed. Either way, oxidising the carboxylate is harder than
oxidising the neutral acid, so the true oxidation potential of PI6 under the reaction conditions is
**at least as high as** the computed value and consistent with the observed Ep/2 of 1.1 V being the
hardest of the series. This is the one place where the computation and the experiment point the
same way, and it is a *speciation* argument, not an energy ranking.

### 3.3 What oxidation actually does to the molecule (all seven substrates)

From the relaxed radical cations (`species_summary.csv`, all seven converged, all terminated
normally, S² = 0.7552–0.7555, i.e. essentially pure doublets):

* **Spin is N-localised**: Mulliken spin on the TEMPO nitrogen 0.7438 (PI4) – 0.7791 (PI7),
  Loewdin 0.6044 (PI3) – 0.6499 (PI6).
* **The carbonyl is not oxidised**: Mulliken spin on the carbonyl oxygen ≤ 0.0165 and on the
  carbonyl carbon ≤ 0.047 (Loewdin on Cα 0.0186 – 0.0375).
* **The alkoxyamine oxygen carries substantial spin**: Mulliken 0.0405 (PI7) – 0.1648 (PI3),
  Loewdin 0.1070 – 0.2247.
* **Geometry:** the Cα–O(alkoxyamine) bond **lengthens by 0.045–0.060 Å** on oxidation
  (1.4156 → 1.4634 Å for PI7; 1.4299 → 1.4885 Å for PI5; 1.4377 → 1.4923 Å for PI2) while the
  N–O bond **shortens by 0.100–0.131 Å** (1.4470 → 1.3495 Å for PI7; 1.4618 → 1.3340 Å for PI5).
  The Cα–C(=O) and C=O distances are essentially unchanged (≤0.002 Å), so the carbonyl is a
  spectator.
* **Electrostatics:** the dipole moment increases on oxidation by 0.27 D (PI5) to 4.94 D (PI4);
  the HOMO–LUMO gap of the neutral (2.68–4.75 eV) collapses to a SOMO–LUMO gap of 1.32 eV (PI4)
  to 2.00 eV (PI6); the CPCM (solvation) contribution to the oxidation energy changes by
  −1.86 to −2.15 eV, i.e. oxidation is *less* costly in solution than in the gas phase because the
  cation is better solvated.

**Supported conclusion:** the first step of the anodic event is a one-electron oxidation at the
TEMPO nitrogen, producing an N-centred aminoxyl radical cation in which the Cα–O bond is
substantially weakened and the N–O bond strengthened. The chemically reasonable follow-up is
therefore **Cα–O cleavage** (loss of the alkoxyamine as the TEMPO alkoxide, i.e. TEMPOOL, plus
the α-cation), which is exactly the process the thermochemical decomposition in §2 quantifies.
This is a *consistent mechanistic picture*, but it is the same picture for all seven substrates and
therefore does not by itself discriminate between them.

### 3.4 Honest summary for the carbonyl question

* **Supported:** carbonyl type changes the computed productive-channel ΔE by ≤4 kcal/mol; the two
  large opposing terms (ionisation cost and trapping exothermicity) nearly cancel; the oxidation is
  N-centred with Cα–O activation; PI6's carboxylate speciation makes it the hardest to oxidise,
  consistent with the observed Ep/2 = 1.1 V.
* **Not supported:** the claim that a carbonyl-dependent computed energy explains the yield order
  (ketone > ester > amide > aldehyde/acid). The computed numbers do not carry that order.
* **Not supported:** the computed Eox ranking as an explanation of the observed voltammetry. It
  disagrees in ordering, in absolute value, and in stability: the computed Eox depends on which
  neutral is used, because for PI2, PI3, PI5 and PI7 the two independently optimised neutral
  geometries differ by up to 0.35 V in the resulting Eox (e.g. PI3: −1.803 V against the
  `bPI3` neutral vs −1.469 V against the converged CREST-seeded neutral, because the `bPI3`
  optimisation did not converge — see §5). A quantity that moves by 0.33 V when the reference
  geometry is changed cannot rank substrates that the experiment separates by 0.24 V.
* **Unresolved:** the relative *rates* of productive capture versus the unproductive channels for
  each carbonyl class, and the identity of the unproductive products (none were characterised).

---

## 4. Required result 2 — the methyl (PI3) versus butyl (PI4) Weinreb amide

PI3 and PI4 share the carbonyl (N-methoxy-N-methyl Weinreb amide) and differ only in the α-side
chain: PI3 is the methyl derivative (α-CH(CH3)), PI4 the butyl derivative (α-CH(CH2CH2CH2CH3)).
Experimentally PI3 gives 44 % benzoate with a largely reversible voltammogram (E1/2 0.87 V),
while **PI4 gives no desired product** and an irreversible voltammogram (Ep/2 0.86 V) with **no
reverse-scan feature** — i.e. the radical cation is consumed without leaving a detectable
electrochemical signature (unlike PI5/PI6, whose reverse-scan peaks show that a reduced product is
formed and then re-oxidised).

### 4.1 Structural comparison

| Quantity | PI3 | PI4 |
|---|---|---|
| Formula / heavy atoms | C14H28N2O3 / 19 | C17H34N2O3 / 22 |
| Cα–O(alkoxyamine), neutral | 1.4348 Å | 1.4368 Å |
| Cα–O, relaxed cation | 1.4875 Å | 1.4956 Å |
| N–O, neutral → cation | 1.4614 → 1.3303 Å | 1.4554 → 1.3424 Å |
| Cα–C(=O) / C=O, neutral | 1.5360 / 1.2273 Å | 1.5392 / 1.2313 Å |
| Neutral dipole | (not printed) | 6.539 D |
| Cation dipole | 9.387 D | 11.479 D (Δ = +4.94 D, the largest of the seven) |
| Neutral HOMO–LUMO gap | 4.468 eV | 4.750 eV |
| Ionisation cost (PI → Cα⁺ + TEMPOOL) | **+90.49** kcal/mol | +103.41 kcal/mol |
| Productive channel | **+32.90** | **+36.06** kcal/mol |
| α-cation trapping | −57.59 | −67.35 kcal/mol |
| Retro-hemiaminal | −31.34 | −31.72 kcal/mol |
| Hydrolysis | +3.16 | +7.05 kcal/mol |
| BDE(Cα–O) / BDE(N–O) | 31.57 / 40.14 | 34.43 / 39.11 kcal/mol |

The Weinreb amide is, thermodynamically, the **friendliest** carbonyl class for the intended
chemistry: the lowest ionisation cost of all seven (−12.9 kcal/mol below PI1) and the *least*
exothermic α-cation trapping (−57.6, i.e. 11 kcal/mol less exothermic than PI2). That combination
— easy to oxidise, hard to capture — is exactly the profile that should give a modest yield, and it
is consistent with PI3's 44 %.

But PI4 has the same profile (ionisation +103.4, trapping −67.4) and gives **zero**. No energy in
the table distinguishes PI3 from PI4 in the required direction. Two computed differences do exist,
and both point in the same qualitative direction as the experiment:

### 4.2 Conformational preference, quantified

CREST/GFN2-xTB (ALPB, MeCN) conformer ensembles, 10 kcal/mol window, 2091 conformers total
(`conformer_descriptors.csv`), analysed in `code/analyze_conformers.py`:

| | PI3 (methyl) | PI4 (butyl) |
|---|---|---|
| Conformers in window | 137 | **1391** |
| Population within 3 kcal/mol | 0.9817 | 0.9763 |
| **syn** population (\|O(Me)–N–C(=O)–O\| ≤ 30°) | **0.52805** | **0.91823** |
| **anti** population (≥ 150°) | 0.47195 | 0.08177 |
| Conformers classified syn / anti | 78 / 59 | 827 / 564 |
| Count ratio syn/anti | 1.322 | 1.466 |
| Population ratio syn/anti | 1.119 | **11.23** |
| Lowest-energy syn / anti conformer | 0.000 / 0.054 kcal/mol | 0.000 / 0.562 kcal/mol |
| Pop-weighted mean relative energy, syn / anti | 0.332 / 0.331 kcal/mol | 0.624 / 1.870 kcal/mol |
| Conformers within 3 kcal/mol, syn / anti | 9 / 7 | 93 / 41 |
| DFT ΔE(syn − anti) at r2SCAN-3c/SMD (total scale) | **+0.0295 kcal/mol** | **+0.3825 kcal/mol** |
| Entropic term −RT·ln(P_syn/P_anti) | −0.0665 kcal/mol | −1.4329 kcal/mol |
| Conformational entropy contribution ΔS_conf (syn − anti) | +0.00022 kcal/mol·K | +0.00481 kcal/mol·K |
| Minimum O(Me)···O(H) / O···O contact | 3.806 Å (no H-bond) | 3.798 Å (no H-bond) |
| Minimum O(alkoxyamine)···O(carbonyl) | 2.686 Å | 2.612 Å |
| **Chelated conformers (Weinreb O···O ≤ 2.5 Å)** | **0** (pop 0) | **0** (pop 0) |

**The headline is the second-to-last row.** In both amides the syn conformer is only
0.03 kcal/mol (PI3) / 0.38 kcal/mol (PI4) lower in DFT energy than the anti conformer, and
**neither amide has a chelated (five-membered O–Me···O=C) conformer at all** — the closest
O···O approach in the entire ensemble is 2.61 Å (PI4) / 2.69 Å (PI3), above the 2.5 Å chelated
threshold, and the closest O–H···O contact is ≈3.80 Å, i.e. no hydrogen bond. So the classic
"chelated Weinreb amide" explanation is **explicitly excluded by the data**.

Consequently, the large population difference (0.53/0.47 for PI3 vs 0.92/0.08 for PI4) is
**not enthalpic**: it is the ratio of how many conformers of each type the butyl chain can access
(1391 conformers for PI4 vs 137 for PI3, i.e. a 10× richer ensemble), i.e. an **entropic/statistical**
effect. The implied −RT ln(P_syn/P_anti) is −0.07 kcal/mol for PI3 but −1.43 kcal/mol for PI4, and
the corresponding conformational entropy contribution differs by a factor of 21 (+0.00022 vs
+0.00481 kcal/mol·K). In other words: **the butyl side chain does not create a new favourable
conformation; it creates many more conformations, and they happen to be syn.** The entropic pull
towards the syn (closed) arrangement is ~1.4 kcal/mol stronger for PI4 than for PI3.

Whether a 91.8 % syn population with *no* chelate and a 0.38 kcal/mol enthalpic preference is
chemically decisive for the reaction is **not resolvable from these calculations**, because no
barrier for benzoate capture from either conformer was computed.

### 4.3 Side-chain-specific reaction channels available only to PI4

PI4's extra butyl chain creates intramolecular H-atom-transfer (HAT) sites that PI3 does not have.
Computed **relative to the corresponding parent alkoxy radical** (all q 0, m 2, all converged):

| HAT isomer | PI3 | PI4 |
|---|---|---|
| H to the Weinreb **N-methyl** (1,5-HAT, 6-membered TS) | **−7.08** kcal/mol | **−8.71** kcal/mol |
| H to the Weinreb **O-methyl** (1,6-HAT, 7-membered TS) | −7.66 | −7.26 |
| H to the **γ-CH2 of the butyl chain** (1,4-HAT, 5-membered TS) | *not possible* | **−2.78** |
| H to the **terminal CH3 of the butyl chain** (1,6-HAT, 7-membered TS) | *not possible* | **+0.30** |

This is a **tested finding**: the butyl chain does provide two additional accessible HAT isomers,
and the γ-CH2 (five-membered-transition-state) channel is exothermic by 2.8 kcal/mol. It is
**also** a finding that the added channels are thermodynamically *much less favourable* than the
N-methyl HAT that **both** amides already possess (−2.78 and +0.30 versus −8.71 kcal/mol), so the
computation does not show the butyl HAT to be the preferred decay route.

What these isomer energies **do** establish is the *plausibility* of a productive
decomposition of the alkoxy radical into a new C-centred radical (the HAT isomers are the
α-oxy radicals with the H moved and the radical relocated to the side chain), which is the classic
unproductive fate of a TEMPO alkoxy radical: **radical fragmentation instead of ionic capture**.
Whether that actually happens for PI4 requires the HAT **barrier** and the fate of the resulting
C-radical (fragmentation of the Weinreb amide, β-scission, or simply back-reaction), none of which
was computed.

### 4.4 Tested findings versus possible subsequent chemical fates

* **Tested (computed and converged):** the identity of the oxidation (N-centred aminoxyl radical
  cation, §3.3); the Cα–O/N–O geometry changes; the presence and relative stability of the four
  HAT isomers for PI4 and the two for PI3; the absence of any chelated Weinreb conformer in either
  amide; the syn/anti populations and their entropic origin; the absence of a computed energetic
  reason for PI4 to fail.
* **Possible but not tested:** (i) HAT in the alkoxy radical followed by C–C or C–N fragmentation of
  the resulting carbon radical — no barrier, no product computed; (ii) benzoate capture via the
  anti rather than the syn conformer, and the barrier difference — not computed;
  (iii) whether the missing reverse-scan feature for PI4 means a *chemically silent* consumption of
  the radical cation (e.g. a fast bimolecular step with the abundant benzoate or the base) or a
  direct one-electron reduction of the radical cation at the Pt cathode of the undivided cell —
  not computed; (iv) whether PI4's product would have been detectable — the "no desired product" is
  a statement about the product, not about total consumption.

### 4.5 Conclusion for the Weinreb pair

**Supported:** the two amides are *not* distinguished by any computed reaction energy (productive
channel differs by 3.2 kcal/mol in the "wrong" direction for PI4 but only by that, and the same
sign is obtained from either neutral reference); they *are* distinguished by their conformational
ensemble (0.53/0.47 vs 0.92/0.08 syn/anti, entropically driven, no chelate in either) and by the
two extra HAT channels the butyl chain provides (−2.78 and +0.30 kcal/mol). The difference
between 44 % and 0 % is therefore attributed, on this evidence, to **kinetic and entropic
pathways that this study did not compute** — most plausibly the competition between benzoate
capture and alkoxy-radical HAT/fragmentation, with the butyl chain adding two extra
low-enthalpy HAT channels and a much richer conformer ensemble.

**Unresolved:** whether the syn/anti population or the HAT channels actually control the outcome;
no barrier for either pathway exists in this evidence set.

---

## 5. Required result 3 — primary (PI7) versus secondary (PI1) ketone, and why electrochemical persistence ≠ productive capture

PI1 (α-CH(CH3), secondary) gives 82 % benzoate; PI7 (α-CH2, primary) gives 12 % benzoate and 10 %
starting material. Both are α-aryl ketones (acetophenone-derived) and both have reversible or
quasi-reversible MeCN voltammograms (PI1 quasi-reversible E1/2 0.86 V; PI7 reversible E1/2 0.95 V).

### 5.1 Numerical comparison

| Quantity | PI1 (secondary) | PI7 (primary) | Difference |
|---|---|---|---|
| Productive channel, MeCN (CREST-seeded neutral) | +32.00 | +35.34 | PI1 more favourable by **3.34** |
| Productive channel, MeCN (second, independently optimised neutral) | +32.13 | +31.20 | **sign flips** (PI7 by 0.93) |
| Productive channel, **DCM** (solvent-consistent set) | +31.85 | **+30.98** | PI7 more favourable by 0.87 |
| Retro-hemiaminal | **−31.49** | **−21.96** | PI1 more exothermic by **9.53** |
| Hydrolysis | +2.48 | +8.52 | PI1 more favourable by 6.04 |
| Ionisation cost | +100.81 | +108.60 | PI7 harder by 7.79 |
| Computed Eox relaxed vs Fc (CREST-seeded neutral) | −1.632 V | −1.469 V | PI7 harder by 0.163 V |
| Computed Eox relaxed vs Fc (second neutral) | −1.626 V | −1.649 V | **sign flips** |
| Computed Eox relaxed vs Fc, DCM (DCM Fc anchor) | — | **−1.659 V** | PI7 harder in DCM by 0.19 V vs its MeCN value on the same neutral basis |
| BDE(Cα–O) | 28.59 | 31.88 | PI1 weaker by 3.29 |
| BDE(N–O) | 38.80 | 42.32 | PI1 weaker by 3.52 |
| Electron affinity of the α-dicarbonyl (phenylglyoxal for PI7) | −72.07 | **−78.20** | PI7's by-product accepts an electron 6.13 kcal/mol more exothermically (−3.391 vs −3.125 eV) |
| Spin on TEMPO N in the cation (Mulliken/Loewdin) | 0.7565 / 0.6367 | 0.7791 / 0.6485 | comparable |
| Cα–O, neutral → cation | 1.4352 → 1.4873 Å (+0.052) | 1.4156 → 1.4634 Å (+0.048) | comparable |
| Cation dipole change | +2.68 D | +3.995 D | PI7 larger |
| ΔE(syn − anti) / conformer count | not applicable | not applicable | — |

**Reading.** The single largest and most robust computed difference between the two ketones is the
**retro-hemiaminal fragmentation**: PI1's hemiaminal is 9.5 kcal/mol *more* thermodynamically
prone to collapse to the α-dicarbonyl (1-phenylpropane-1,2-dione) + N–H piperidine than PI7's
(phenylglyoxal). Since that fragmentation is exothermic for both (−31.5 and −22.0 kcal/mol), the
α-dicarbonyl is an accessible thermodynamic sink for both; the *primary* ketone simply has less
driving force to reach it. The α-dicarbonyls are also respectable electron acceptors
(EA 2.17–3.39 eV exothermic), so in an undivided cell they constitute a **cathodic sink** competing
with the intended anodic chemistry — PI7's phenylglyoxal being the strongest of the seven
acceptors. Note carefully that this concerns the *by-product*, not the substrate.

The **other** differences are small and/or unstable: the productive-channel difference is 3.3 kcal/mol
with one neutral and −0.9 kcal/mol with the other (sign flip); the computed Eox difference is
0.16 V with one neutral and −0.02 V with the other (sign flip). Only two computed differences
survive as directional statements: PI7's ionisation is ~7.8 kcal/mol more costly than PI1's
(consistent with the observed E1/2 0.95 V vs 0.86 V, i.e. PI7 harder to oxidise by 0.09 V), and
PI1's retro-hemiaminal is 9.5 kcal/mol more exothermic.

### 5.2 Why electrochemical persistence can differ from productive capture

The voltammograms of PI1 and PI7 are both reversible/quasi-reversible, i.e. **the radical cation is
electrochemically persistent on the CV timescale for both**. The yields are nevertheless 82 % and
12 %. This is a direct, internally consistent demonstration that **the lifetime of the radical
cation is not the yield-determining quantity**: what the CV reports is whether the radical cation
returns to the electrode (reversible) or is consumed (irreversible), whereas the yield depends on
whether the radical cation is intercepted by benzoate *at all* — an outcome that a reversible
voltammogram cannot report, because a cation that survives the sweep may still never meet a
nucleophile (the CV contains 2.5 mM substrate and 0.1 M electrolyte and **no benzoate at all**;
the electrolysis contains 3 equiv benzoic acid, 2 equiv TMP and 50 µL water, i.e. a completely
different composition).

The reverse logic also holds for PI5/PI6: their **pronounced reverse-scan peaks** show that a
reduced product is formed at the anode, re-reduced at the cathode and re-oxidised on the reverse
scan — a chemically productive *electron* shuttle, but not a benzoate. And PI4's irreversible
trace **without** any reverse-scan feature indicates consumption that leaves no electrochemically
visible fingerprint — the radical cation is removed by a chemical step rather than by a
electrochemical one.

### 5.3 The unmatched reaction-condition limitation (retained)

**PI7's 12 % yield was not obtained under the baseline conditions.** It is a screening result in
**DCM** at 0.2 M substrate, 3 equiv benzoic acid, **1 equiv** TMP (not 2), 0.1 M TBAPF6,
graphite/Pt, 15 mA, **6 F/mol** (not 13), with **no water-additive quantity specified**; the
baseline (PI1–PI6) uses anhydrous MeCN at ~0.1 M (0.3 mmol in 3.0 mL), 2 equiv TMP, 50 µL water
and 13 F/mol. The yields are therefore **not condition-matched** and must not be compared as if
they were. The computation quantifies how much that mismatch could matter: on a fully
solvent-consistent basis the PI7 productive channel is **+30.98 kcal/mol in DCM versus +35.34 in
MeCN**, i.e. 4.37 kcal/mol *more* favourable in the solvent in which PI7 was actually run, and the
PI7 computed Eox is **−1.659 V in DCM versus −1.469 V in MeCN** (same neutral and cation,
DCM-anchored Fc), i.e. oxidation is 0.19 V harder in DCM. Both effects push in opposite directions
and neither is large enough to explain 82 % versus 12 %. The conclusion that survives is the
narrow one: **the PI1/PI7 yield comparison cannot be used as evidence for a mechanistic difference
between primary and secondary ketones, because the two yields were measured under different
solvents, base loadings, charge densities and water contents.** This limitation is retained
throughout and is not resolved by any calculation in this study.

---

## 6. The PI6 decarboxylation channel (specific, atom-balanced)

Because PI6 is a carboxylic acid, the oxidative decarboxylation route was computed explicitly
(every step atom- and charge-balanced):

| Step | ΔE (kcal/mol) |
|---|---|
| PI6 (neutral acid) → PI6 carboxylate (q −1, m 1) | +306.60 (deprotonation; +13.18 when coupled to TMP → TMPH⁺) |
| PI6 carboxylate → PI6 acyloxy radical (q 0, m 2) | **+105.15** |
| PI6 acyloxy radical → decarboxylated α-oxy radical + CO2 | **−1.39** |

So the second step is strongly uphill (+105 kcal/mol) while the decarboxylation itself is
essentially thermoneutral (−1.4 kcal/mol). Consistent with the computed Eox of the *neutral acid*
(−1.465 V, the easiest of the seven on the computed scale), PI6 is nonetheless the **hardest to
oxidise experimentally** (Ep/2 1.1 V), and the computed carboxylate route is even harder than the
acid route. **What this does establish** is that once an acyloxy radical does form, CO2 loss is
essentially free (ΔE ≈ 0) — i.e. *if* decarboxylation occurs, it will occur, and it will produce
a carbon-centred (α-oxy) radical that is a plausible precursor to a variety of unproductive
products. **What it does not establish** is that this channel is the reason PI6 gave no benzoate:
the entry barrier (the +105 kcal/mol oxidation step) is the same kind of quantity that the
computations cannot resolve for the other substrates either. The "no detected product" for PI6 is
also not a statement of zero yield — **no detection limit was supplied**.

---

## 7. What is supported, and what remains unresolved

### Supported by the present evidence
1. All seven substrates are correctly identified (formula, heavy-atom count, one unassigned
   stereocentre each except PI7) and their oxidations are **N-centred aminoxyl radical cations**
   with Cα–O elongation (0.045–0.060 Å) and N–O shortening (0.100–0.131 Å).
2. The productive benzoate-substitution channel is **thermodynamically uphill by +32 to +36 kcal/mol
   for every substrate**; the retro-hemiaminal fragmentation is **exothermic for every substrate**
   (−22 to −32 kcal/mol); hydrolysis is mildly uphill (+2.5 to +8.5 kcal/mol).
3. Consequently the computed thermochemistry **does not explain the yield order**, and the computed
   Eox ordering **does not reproduce the observed voltammetry**; the computed Eox is also
   unstable (±0.33 V) against the choice of neutral reference geometry.
4. The Weinreb syn/anti populations differ strongly between PI3 (0.53/0.47) and PI4 (0.92/0.08),
   but **the difference is entropic/statistical, not enthalpic** (DFT gap 0.03 / 0.38 kcal/mol) and
   **neither amide has a chelated conformer**.
5. The butyl side chain of PI4 provides two additional intramolecular HAT isomers (−2.78 and
   +0.30 kcal/mol relative to its parent alkoxy radical) that the methyl analogue cannot access,
   but both are much less favourable than the N-methyl HAT (−8.71 kcal/mol) available to both.
6. For PI6 the carboxylate is the species present under the reaction conditions, its oxidation is
   harder than that of the neutral acid, and the decarboxylation step, once reached, is
   thermoneutral (−1.39 kcal/mol).
7. Reversible/quasi-reversible voltammograms (PI1, PI2, PI3, PI7) coexist with widely different
   yields (82 %, 66–70 %, 44 %, 12 %), so **radical-cation lifetime does not determine the yield**.

### Unresolved
1. **The mechanistic reason for the yield order.** No computed quantity separates PI1 from PI5/PI6
   or PI3 from PI4 in the observed direction. The discriminating information is kinetic
   (barriers for benzoate capture, α-cation recombination, alkoxy-radical HAT/fragmentation), and
   **no transition state was located for any channel**.
2. **The identity of the unproductive products** for PI4, PI5, PI6 (none were characterised) and
   the mechanism of the reverse-scan peaks of PI5/PI6.
3. **Whether the Weinreb conformational population is chemically decisive** (would require barriers
   for capture from the syn and anti conformers).
4. **Whether the PI6 decarboxylation channel operates** under the actual conditions.
5. **Absolute potentials**: the ≈2.4 V systematic offset between computed and observed Eox is
   unquantified, so only differences were even considered, and those are unreliable.
6. **PI7's yield is not condition-matched** (§5.3); the primary-vs-secondary-ketone comparison is
   therefore not established.
7. **Stereochemistry**: every substrate (except PI7) has one unassigned stereocentre at Cα, so all
   computed energies are for an unspecified stereoisomer, and no experiment reports one.
8. **Level of theory**: a single level (r2SCAN-3c + SMD) with an idealised fixed-geometry
   ferrocene reference; no higher-level single points, no explicit-solvent sampling, no
   conformational free-energy surfaces beyond a static GFN2-xTB ensemble.

---

## 8. Provenance

Native calculation evidence (118 ORCA outputs), the identity and conformer tables, the managed
reduction outputs, the structure-building code, and the real logs of every failed, partial and
rejected job are listed in `outputs/artifact_index_paths.txt` (186 paths, all verified to exist and
be non-empty) and in `report/results.json` → `reproducibility.artifact_index`. Conventions, the
corrected energy identity, the two defective columns of the automated reduction that are **not**
cited, the PI3 non-convergence and its propagation, and the failure inventory are documented in
`research/methods_and_conventions.md`.
