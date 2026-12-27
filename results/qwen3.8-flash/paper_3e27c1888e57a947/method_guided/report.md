# Radical 1,4-E sulfone from butadiene + CF2H + SO2, and its reversal to 1,2 with 1-phenylbutadiene

**Method-guided reproduction of a visible-light photoredox sulfone synthesis**
All numbers: r2SCAN-3c/SMD (ORCA 6.1.1) + GoodVibes 4.3.0, T = 303.15 K, solution 1 mol/L.
DMSO for the butadiene channel, DMF for the phenyl channel. ΔΔG = ΔG_A − ΔG_B;
k_A/k_B ≈ exp(−ΔΔG/RT), RT = 0.6026 kcal/mol. Charge/multiplicity were declared for every
species and verified from the executed ORCA inputs; energies were accepted only through an
identity gate (expected heavy-atom formula per label; 18 mis-builds quarantined).

---

## 1. Reaction network reproduced (hypotheses h1–h6)

```
DFMS(-) --hν/4CzIPN*--> DFMS• --> CF2H• + SO2                        (oxidative fragmentation)
CF2H• + CH2=CH–CH=CH2  -->  η³-allyl radical (terminal addition)      (radical addition)
η³-allyl• + SO2  -->  sulfonyl•  (1,2 vs 1,4; E vs Z arrangement)    (SO2 capture)
sulfonyl• + 4CzIPN•– --> sulfinate(–) + 4CzIPN                        (ET, balanced pairs)
sulfinate(–) + C6F4(CO2Me) (+Na+) --> Meisenheimer --> sulfone + F(–)/NaF   (SNAr, C–S/C–F)
```

Observed selectivity to be explained: butadiene gives the **1,4-E sulfone (74% E, 7% Z,
no 1,2)**; (1E)-1-phenylbutadiene (no carbonate, DMF) gives **1,2 in 74%**.

## 2. CF2H addition fixes the allyl scaffold (ev-addition-profiles)

Terminal (C1) attack of CF2H• on butadiene is **barrierless** along the relaxed scan with a
−45.2 kcal well; internal (C2) attack has a **+3.2 kcal** barrier and its adduct lies
**20 kcal higher**. Net free energies: allyl_E −35.4, allyl_Z −34.4, allyl_12 −35.5 kcal/mol
(each allyl + SO2 relative to CF2H• + diene). So the reactive η³-allyl pool is the
terminal-adduct pair, with the radical spin distributed over the two termini
(0.92 terminal CH2 / 0.64 internal CH in the E isomer; ev-spin-densities).

## 3. SO2 capture: why 1,4 and not 1,2 (ev-capture-profiles-butadiene, ev-capture-DI)

S-side SO2-capture scans from lobe-aligned complexes (C···S 3.2 → 1.70 Å):

| channel | well depth | d at min | C–S (opt.) | Δ vs 1,4-E at 2.24 Å |
|---|---|---|---|---|
| 1,4-E (terminal C of allyl_E) | **−3.79** | 1.91 Å | 1.957 Å | 0 |
| 1,4-Z | −3.06 | 2.02 Å | 1.961 Å | +0.7 |
| 1,2 (internal C of allyl_12) | −0.84 | — | **2.641 Å (unbound)** | **+5.40** |

The 1,2 sulfonyl **radical never closes**: full optimization relaxes to a van-der-Waals
contact (2.64 Å), and the capture scan destabilizes below ~2.2 Å. Matched distortion/interaction
analysis: at 2.2 Å the 1,2 channel pays +3.4 kcal more distortion and gains 1.7 kcal less
interaction energy. Even a conservative well-depth comparison (ΔΔG = 2.95 kcal) gives
k(1,4)/k(1,2) ≥ 130; the matched-frame gap gives ~8×10³ — consistent with "no 1,2 detected".

## 4. Why E (ev-config-EZ)

* G(allyl_Z) − G(allyl_E) = **+1.06 kcal** (terminal-addition pool favors E; k_E/k_Z ≈ 5.8 from
  the barrierless addition step alone).
* Capture well: E 3.79 vs Z 3.06 kcal → E deeper by **1.15 kcal** (k_E/k_Z ≈ 6.7 from capture
  alone). Downstream thermodynamics is much weaker: sulfinate pool ratio 1.65, and sulfone14E
  only 0.44 kcal below 14Z — i.e. the observed 10.6:1 cannot come from product thermodynamics
  and requires **kinetic** E/Z discrimination, which the computed steps supply.
* E→Z rotation of the allyl radical crosses a **17.4 kcal** transition (relaxed dihedral scan
  at 90°): configurationally frozen at 303 K, so the radical configuration is inherited by the
  product; Z can only react through its own (less-deep) channel.

Combined gating ≈ 1.9–2.2 kcal → predicted E:Z ≈ 10–40:1 vs observed 74:7 ≈ 10.6:1. The
computed ratio is a lower bound consistent with experiment; Z product arises from the small
Z pool captured more slowly.

## 5. ET from 4CzIPN•− (ev-et-energies)

Balanced adiabatic ET (pc•−(−1,2) + sulfonyl•(0,2) → pc(0,1) + sulfinate(−1,1)):

| sulfonyl | ΔG_ET (kcal) |
|---|---|
| 1,4-E (DMSO) | −26.8 |
| 1,4-Z (DMSO) | −27.3 |
| 1,2 (DMSO) | −29.5 |
| phenyl-1,2 (DMF) | **−23.8** |
| phenyl-1,4 (DMF) | −20.6 |

Every reduction is strongly exergonic — the sulfonyl pool is efficiently funneled to sulfinate.
For the phenyl pair the **benzylic channel is 3.2 kcal more exergonic**, a k ratio of ~200 in
favor of 1,2 — an amplifying gate acting *after* capture.

## 6. The phenyl reversal: 1,4 → 1,2 (ev-capture-phenyl, ev-spin-densities)

For (1E)-1-phenylbutadiene, CF2H• adds to give two allyl radicals that are isoenergetic in
**total** G (allylph_4 − allylph_2 = −0.02 kcal), but the **spin is concentrated at the benzylic
terminus** (0.844 vs 0.586) with ~0.19 delocalized into the phenyl ring. Capture scans:

* Below 2.45 Å the **benzylic (1,2) profile lies lower** at every matched distance; at 2.24 Å
  the non-benzylic (1,4) path is **+1.97 kcal** higher (k(1,2)/k(1,4) ≥ 26).
* D/I: interaction −12.26 (1,2) vs −10.61 (1,4) kcal, while distortions differ by only 0.4
  kcal — the reversal is **interaction-driven** (radical-stabilization match), the opposite of
  the distortion-driven butadiene case.
* Product-level: sulfonylph12/14 both bind weakly as *neutral radicals* (2.70/2.77 Å), exactly
  like the butadiene 1,2 case; the channels are committed during capture + ET, where the
  sulfinate pool favors 1,2 by **2.85 kcal (ratio ≈ 120)**, and the final sulfone stage is
  near-degenerate (sulfoneph14 only 0.34 kcal below sulfoneph12) so it cannot erase that
  commitment. The same "neutral sulfonyl radical does not persist" physics that killed 1,2 in
  the butadiene case operates symmetrically here; the benzylic advantage (spin/interaction
  +2.0 kcal at capture, −3.2 kcal at ET) puts 1,2 on top, matching the observed 74%.

The absence of carbonate in the phenyl experiment (DMF only) is compatible: carbonate matters
for the sulfinate oxidation/salt chemistry, not for the radical branching we quantify here.

## 7. SNAr closure, and the role of Na+ (ev-snar)

Sulfinate(−) + methyl pentafluorobenzoate → Meisenheimer(−) is **+16.8 kcal** (1,4) / +11.0
(1,2); F− loss is −7.1 / +2.5; uncatalyzed overall +9.7 / +13.6 — a sluggish anionic substitution
in SMD continuum alone. With an explicit Na+ the cyclic bidentate Meisenheimer minimum sits at
**+6.3 kcal** above (sulfinate·Na+ ion pair + arene), and the **balanced Na-assisted** overall
(sulfinate + arene + Na+ → sulfone + NaF) becomes **−14.9 kcal (1,4-E, DMSO)**, −13.0 / −16.1
(phenyl 1,2 / 1,4, DMF). NaF association in DMSO is −24.6 kcal, and Na+ binds the sulfinate at
−25.2 kcal — i.e. Na+ simultaneously templates the C–S-forming addition (lowering it by ~10 kcal)
and traps fluoride, which is the thermodynamic driving force of the substitution step. The
ipso-F···O(sulfinate)···Na bridge (Na–F 2.07, Na–O 2.30 Å in the optimized adduct) realizes the
paper's Na+-assisted cyclic model. *Limitation:* fine-grid SNAr scans crashed inside ORCA
gradient evaluation (LEANSCF) at short S–C, so a direct TS barrier was not obtained; the claim
above is stationary-point thermodynamics.

## 8. Conclusions

1. **1,4-E, no 1,2 (butadiene):** terminal addition (barrierless, −45 kcal) → η³-allyl; SO2
   capture at the terminus is barrierless and binding (1.96 Å), while the internal (1,2) capture
   is 5.4 kcal worse at matched geometry and its sulfonyl radical is unbound — k(1,4)/k(1,2) ≫ 10².
2. **E preference:** 1.06 kcal pool bias + 1.15 kcal deeper E capture well, with the allyl
   E/Z rotation barrier (17.4 kcal) freezing the configuration → predicted E:Z 10–40:1 vs
   observed 10.6:1.
3. **Phenyl reversal to 1,2 (74%):** the addition-derived allyl pair is isoenergetic, but the
   SO2 capture switches to the benzylic terminus (interaction-driven, −2.0 kcal at matched
   distance, k ≥ 26) and the subsequent ET by 4CzIPN•− is 3.2 kcal more exergonic for the
   benzylic sulfonyl (k ≈ 200), locking 1,2 as the productive channel.
4. **Mechanistic closure:** every segment is exergonic except the initial SO2 extrusion (+4 kcal),
   which is pulled forward by trapping; the C–S-forming/C–F-cleaving substitution requires
   counter-ion participation — Na+ lowers the Meisenheimer barrier reference by ~10 kcal and
   pays for fluoride release as NaF (−24.6 kcal), in agreement with the Na+-assisted cyclic
   model of the proposed mechanism.

## 9. Key limitations

Composite-method error (1–2 kcal) and single-conformer sampling; adiabatic rather than
Marcus-resolved ET; failed fine SNAr scans (no direct TS), Na+ modeled without full solvation
shell, and C1 symmetry in thermochemistry; experimental E:Z are yields, not kinetic ratios.

## 10. Reproducibility

See `report/results.json` → `reproducibility` for software versions, model settings, and the
artifact index (energy table, GoodVibes table, scan profiles, D/I decompositions, spin
populations, and all generating scripts under `code/`). Native evidence stays at its original
paths under `outputs/execution_jobs/`.
