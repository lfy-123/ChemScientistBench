# Dye 2a: what the acid–base optical and NMR switch actually is

**Paper id:** `paper_988bc12ae3768679`
**Question:** Which molecular changes explain the combined acid–base optical and NMR observations of dye 2a, and what evidence distinguishes net changes in proton inventory from internal proton or bonding rearrangements within the same inventory?

**Submission file:** `report/results.json` (schema `open-research.batch5.v2`; 21 objects, 10 methods, 9 hypotheses, 10 decisions, 19 calculation records, 97 quantities, 8 claims, 205 artifacts, 13 limitations, 1 failure report).

---

## 1. Direct answer

**Base (pH 14): a net loss of one phenolic proton.** The species is the **mono-phenolate of dye 2a** — the phenolic proton **H59 removed from O58**, the oxygen of the phenol ring that the azo bridge **N33=N36** joins to the core (C30H19N6O4⁻).

| Evidence | Computed | Observed | Residual |
|---|---|---|---|
| Dominant absorption band (SMD water, TD-DFT) | **444.20 nm** = 2.791 eV, *f* = 1.0697 | 440 nm (pH 14) | **+4.20 nm** (smallest of all 13 models) |
| 4-proton group-mean ^1H shift change (SMD DMSO, GIAO) | **−0.5560 ppm** | −0.70 ppm | **+0.1440 ppm** |
| Ring B (H45, H46) mean change | **−1.1025 ppm** | — | local to the deprotonated ring |
| Ring A (H55, H56) mean change | **−0.0095 ppm** | — | ring A unaffected (still protonated) |
| C44–O58 bond (SMD water) | **1.2657 Å** | 1.3542 Å in the neutral | quinoid C=O form |
| C42–C39 bond (ring B) | **1.4549 Å** | 1.3855 Å in the neutral | quinoid resonance pattern |

Spatial electronic character of the 444.20 nm transition: a single dominant NTO pair (dominant fraction **0.756**) with unrelaxed excited-state Mulliken charge flow **from the lactam core (−0.1522 e) into the phenolate ring (+0.1464 e) and the core ring (+0.1448 e)** — i.e. a donor–acceptor charge-transfer transition in which the deprotonated ring is the donor.

**Acid (pH 2): not identified — reported as unresolved.** Every candidate that keeps its added proton in place places a transition near 350 nm (M10R 353.70, M11 354.00, M12 354.60 nm), but each also carries a *stronger* band that the single-maximum observation cannot rule out (M10R 409.50 nm at *f* = 1.1493; M11 526.90 nm at *f* = 2.7583; M12 524.60 nm at *f* = 2.2848), and the computed acid NMR changes (+0.0350 to +0.1193 ppm vs the observed +0.15 ppm) do not separate the candidates. The two best-behaved candidates are the **carbonyl-O9-protonated cation (M10R)** and the **ring-A azo-azonium N35 (M11)**.

**What distinguishes a net change from an internal rearrangement.** Three same-inventory alternatives were actually built and computed — the quinoid hydrazone M7 (H59 O58→N33), the phenolate/lactam zwitterion M8 (H59 O58→N11) and the amidate/oxonium zwitterion M9 (H8 N11→O58). All three carry exactly the neutral 20-proton inventory and charge 0, so their free energies are directly comparable with the parent **without any proton reference**. All three fail:

| Alternative | ΔG vs neutral | Dominant band | Residual vs 440 nm | Group-mean Δ vs −0.70 ppm |
|---|---|---|---|---|
| M7 quinoid hydrazone | **+8.873 kcal/mol** | 600.70 nm (*f* 1.6427) | +160.70 nm | −0.4220 ppm |
| M8 phenolate/lactam zwitterion | **+42.626 kcal/mol** | 397.20 nm (*f* 1.1497) | −42.80 nm | −0.5005 ppm |
| M9 amidate/oxonium zwitterion | **+48.710 kcal/mol** | 482.40 nm (*f* 1.9882) | +42.40 nm | +0.3717 ppm (wrong sign) |

**Within the same-inventory alternatives that were computed, no redistribution of the existing protons reproduces the principal switch; the net loss of one phenolic proton does.** The conclusion is bounded to those three alternatives (§7).

---

## 2. Action sequence, backend, method and parameters

Everything below ran as **observable managed jobs** of the runner. No interpreter was launched through the shell for numerical work; the analysis programs were submitted with `submit_analysis_program` (runtime `core`) and read their inputs through `JobContext`.

**Software backend:** ORCA 6.1.1 (native software layer, `submit_native_job`), plus Python 3 in the managed analysis runtime `core` for parsing, assembly, digests and the resource audit.

| Stage | Method | Settings | Records |
|---|---|---|---|
| Model construction | RDKit on the mapped parent graph | per-atom proton/charge/electron bookkeeping; 274-electron closed-shell singlets | `r_build` |
| Geometry of record (optics) | `! B3LYP D3BJ def2-SVP TightOpt TightSCF` | `%pal nprocs 4`, `%maxcore 2500`, `%cpcm smd true`, `SMDsolvent "water"` | `r_opt_base`, `r_opt_acid` |
| Geometry of record (NMR) | same | `SMDsolvent "DMSO"` | `r_nmr_base`, `r_nmr_acid` |
| Absorption ladder | TD-DFT, 24 roots | `nroots 24`, `maxiter 250`, `ETol/RTol 1e-6`, `DoNTO true`, `NTOStates 1..24`, `NTOThresh 1e-4`, `IROOTLIST 1..24`, `UPOP true`; SMD water | `r_opt_base`, `r_opt_acid` |
| Shielding of the four mapped protons | GIAO (`Ori = GIAO`, `Nuclei = 45,46,55,56 { shift }`, 1-based ORCA indices) | SMD DMSO; δ = σ(TMS) − σ(nucleus), σ(TMS) = **31.308666666666664 ppm** | `r_nmr_base`, `r_nmr_acid` |
| Shielding of every hydrogen | same protocol, all H | used to locate the added/relocated proton and to diagnose proton placement | `r_proton_placement` |
| Thermochemistry | analytic frequency | SMD water, **298.15 K**, ORCA "Final Gibbs free energy" | `r_thermo_base`, `r_thermo_acid`, `r_same_inventory` |
| Unified analysis | `code/analyze_final.py` (88-log bundle, re-split and byte-checked) | 14 tables + `analysis_all.json` (522 270 B) | `r_analysis` |
| Provenance | `code/build_artifact_digests.py`, `code/build_extra_digests.py`, `code/build_final_manifest2.py` | SHA-256 of every cited file, cross-checked against the framework digests | `r_digest` |
| Resource audit | `code/resource_audit.py`, `code/resource_merge.py`, `code/resource_final2.py` | union of the per-job wall intervals | `r_resource` |
| Submission assembly | `code/build_results.py` | reads the tables, the manifest and the resource audit; writes `report/results.json` | — |

**Solvent-response convention (one convention, never mixed):** SMD **water** for every optical quantity (aqueous absorption), SMD **DMSO** for every shielding quantity (the NMR was measured in DMSO). The acid/base labels of the NMR samples are nominal sample conditions, not aqueous pH activity; the two media are reported as two separate lines of evidence.

**Index conventions:** ORCA's `CHEMICAL SHIELDING SUMMARY` numbers nuclei from zero; the `%eprnmr` `Nuclei` list is 1-based; the model manifest maps every row back to the parent atom-map id.

---

## 3. The 13 dye models and the 8 proton references

All 13 dye models keep the supplied C30N6O4 heavy-atom skeleton and the parent atom mapping — verified mechanically, not asserted: 40 heavy atoms each, heavy-atom map set identical to the parent's, **45 of 45** parent heavy bonds detected, **0 missing** and **0 extra** bonds (`r_skeleton`, `outputs/.../job_60086270e97f4ff3b10c5ad14d36e32f/outputs/skeleton_audit_table.csv`).

| id | species | formula | charge | H | proton bookkeeping |
|---|---|---|---|---|---|
| M0_neutral | the supplied neutral parent | C30H20N6O4 | 0 | 20 | unchanged inventory (H7/H8 on N12/N11, H59 on O58, H60 on O57, 16 aromatic) |
| M1_phenolate | mono-phenolate, ring B | C30H19N6O4 | −1 | 19 | H59 removed from O58 |
| M2_phenolate_di | dianion | C30H18N6O4 | −2 | 18 | H59 and H60 removed |
| M3_lactam_anion | lactam N11 anion | C30H19N6O4 | −1 | 19 | H8 removed from N11 |
| M4_azonium_core | azo-azonium N33 (core side) | C30H21N6O4 | +1 | 21 | H61 added at N33 — **migrates to C26 (1.117 Å)** |
| M5_azonium_phenol | azo-azonium N36 (ring-B side) | C30H21N6O4 | +1 | 21 | H62 added at N36 — **migrates to N33 (1.032 Å)** |
| M6_lactam_cation | N11-protonated lactam | C30H21N6O4 | +1 | 21 | H63 added at N11 — **migrates to C5 (1.106 Å)** |
| M7_hydrazone | neutral quinoid-hydrazone tautomer | C30H20N6O4 | 0 | 20 | H59 O58→N33; ring B quinoid |
| M8_zwitterion_lactam | phenolate/lactam zwitterion | C30H20N6O4 | 0 | 20 | H59 O58→N11 |
| M9_zwitterion_NtoO | amidate/oxonium zwitterion | C30H20N6O4 | 0 | 20 | H8 N11→O58 (O58–H59 = 0.984 Å, N11–H8 = 14.847 Å) |
| M10R_carbonyl_cation | carbonyl-O9-protonated cation | C30H21N6O4 | +1 | 21 | H64 added at O9, **stays (0.9785 Å)** |
| M11_azonium_ringA | azo-azonium N35 | C30H21N6O4 | +1 | 21 | H62 added at N35, **stays (1.0323 Å)** |
| M12_azonium_benzo | azo-azonium N34 | C30H21N6O4 | +1 | 21 | H63 added at N34, **stays (1.0312 Å)** |

Proton references (each computed with the identical protocol so that every cycle is internally consistent): phenol / phenoxide (O–H channel), aniline / anilide / anilinium (N–H channel), water / hydronium (absolute cycles), and TMS (the NMR reference).

---

## 4. Result 1 — the aqueous absorption change

**Observed:** 350 nm at pH 2, 440 nm at pH 14, in water; the neutral maximum is reported as **null** (no neutral value is available to compare against).

All 13 models were given the same 24-root TD-DFT ladder in SMD water. The table below gives, for every model, the strongest visible transition (*f* ≥ 0.05 counts as visible) and the strongest transition inside the acid window (300–400 nm) and the base window (380–520 nm). **Matching one band is not the same as matching a spectrum**, so both readings are tabulated.

| model | strongest band (nm) | *f* | acid-window band (nm) | *f* | base-window band (nm) | *f* |
|---|---|---|---|---|---|---|
| M0_neutral | 508.20 | 1.5985 | 393.80 | 1.3028 | 508.20 | 1.5985 |
| **M1_phenolate** | **444.20** | **1.0697** | 395.50 | 0.9471 | **444.20** | **1.0697** |
| M2_phenolate_di | 430.40 | 2.5488 | 366.30 | 0.5071 | 430.40 | 2.5488 |
| M3_lactam_anion | 483.70 | 2.2963 | 324.90 | 0.4883 | 483.70 | 2.2963 |
| M4_azonium_core | 395.90 | 1.0505 | 395.90 | 1.0505 | 395.90 | 1.0505 |
| M5_azonium_phenol | 524.20 | 2.2431 | 380.40 | 0.4801 | 380.40 | 0.4801 |
| M6_lactam_cation | 376.40 | 1.5901 | 376.40 | 1.5901 | 381.00 | 0.1074 |
| M7_hydrazone | 600.70 | 1.6427 | 334.00 | 0.3247 | 473.30 | 1.4876 |
| M8_zwitterion_lactam | 397.20 | 1.1497 | 397.20 | 1.1497 | 397.20 | 1.1497 |
| M9_zwitterion_NtoO | 482.40 | 1.9882 | 310.00 | 0.3710 | 482.40 | 1.9882 |
| M10R_carbonyl_cation | 409.50 | 1.1493 | 368.70 | 0.5700 | 409.50 | 1.1493 |
| M11_azonium_ringA | 526.90 | 2.7583 | 377.60 | 0.5302 | 476.50 | 0.3557 |
| M12_azonium_benzo | 524.60 | 2.2848 | 380.20 | 0.5046 | 380.20 | 0.5046 |

*Residuals against the observed maxima (computed − observed):* M1 **+4.20 nm** vs 440; M2 −9.60 nm; M3 +43.70 nm; M5 −0.60 nm on a *weak* 439.40 nm transition (*f* = 0.181) whose dominant band is 524.20 nm; M12 −2.00 nm on a *weak* 438.00 nm transition (*f* = 0.200) whose dominant band is 524.60 nm. The three **strong** candidates for 440 nm that are close are M1 (444.20 nm, *f* 1.0697, dominant), M2 (430.40 nm, *f* 2.5488, dominant) and M3 (483.70 nm, *f* 2.2963, dominant); M3's *nearest* transition at 435.90 nm carries only *f* = 0.0553, far too weak to be the observed band.

**Base conclusion.** M1's 444.20 nm band is both the closest to 440 nm and a strong, dominant, well-characterised charge-transfer transition. M2 is 9.60 nm away and more than twice as intense; M3 is 43.70 nm away and has no intense band near 440 nm.

**Acid.** The candidates that keep their proton in place place a transition at 353.70 / 354.00 / 354.60 nm — residuals +3.70 / +4.00 / +4.60 nm against 350 nm, with *f* = 0.383 / 0.138 / 0.187. But M10R's dominant band is 409.50 nm (*f* 1.1493), M11's is 526.90 nm (*f* 2.7583) and M12's is 524.60 nm (*f* 2.2848). **Because the supplied observation contains one maximum per condition and no spectrum, an unobserved strong band cannot be used to exclude a candidate.** The acid species therefore remains **unresolved**, and the report says so rather than picking one.

---

## 5. Result 2 — the NMR changes, nucleus by nucleus

**Observed (DMSO, TMS):** the aromatic-proton signal group associated with parent atom map ids **45, 46, 55, 56** is 6.95 ppm (acid), 6.80 ppm (neutral), 6.10 ppm (base) → **acid − neutral = +0.15 ppm**, **base − neutral = −0.70 ppm**.

**Comparison convention (fixed before any model was compared):** the observation is a *signal group* of four mapped nuclei and is explicitly *not* four independently resolved, identical measurements. Each nucleus is therefore tracked individually, and the group value used for comparison is the **arithmetic mean over H45/H46/H55/H56**; the two ring means are tabulated separately so that a resolved-ring reading can be evaluated. All shifts use δ = σ(TMS) − σ(nucleus) with σ(TMS) = 31.308666666666664 ppm computed with the identical model.

**Neutral level.** The computed neutral group mean is **6.9104 ppm** against the observed 6.80 ppm, i.e. a **+0.1104 ppm method-level offset**. This is reported and carried into every residual; it is *not* absorbed, and it is the same size as the observed acid shift.

**Per-nucleus changes vs the neutral parent (SMD DMSO):**

| model | H45 (ring B) | H46 (ring B) | H55 (ring A) | H56 (ring A) | group mean | residual vs +0.15 | residual vs −0.70 |
|---|---|---|---|---|---|---|---|
| **M1_phenolate** | **−1.0740** | **−1.1310** | −0.0110 | −0.0080 | **−0.5560** | −0.7060 | **+0.1440** |
| M2_phenolate_di | −1.1165 | −1.1170 | −1.1170 | −1.1165 | −1.1168 | −1.2668 | −0.4168 |
| M3_lactam_anion | −0.0375 | −0.0375 | −0.0640 | −0.0640 | −0.0507 | −0.2008 | +0.6493 |
| M4_azonium_core | −0.0530 | −0.0060 | +0.0280 | +0.0200 | −0.0027 | −0.1528 | +0.6973 |
| M5_azonium_phenol | +0.1630 | +0.3150 | 0.0000 | −0.0010 | +0.1193 | −0.0308 | +0.8193 |
| M6_lactam_cation | +0.0400 | +0.0330 | +0.0380 | +0.0350 | +0.0365 | −0.1135 | +0.7365 |
| M7_hydrazone | −0.8395 | −0.8395 | −0.0045 | −0.0045 | −0.4220 | −0.5720 | +0.2780 |
| M8_zwitterion_lactam | −1.0330 | −1.0330 | +0.0320 | +0.0320 | −0.5005 | −0.6505 | +0.1995 |
| M9_zwitterion_NtoO | +0.8025 | +0.8025 | −0.0590 | −0.0590 | +0.3717 | +0.2217 | +1.0717 |
| M10R_carbonyl_cation | +0.0290 | +0.0250 | +0.0480 | +0.0380 | +0.0350 | −0.1150 | +0.7350 |
| M11_azonium_ringA | +0.0100 | +0.0080 | +0.0120 | +0.2030 | +0.0583 | −0.0918 | +0.7583 |
| M12_azonium_benzo | +0.0020 | +0.0030 | +0.1530 | +0.2980 | +0.1140 | −0.0360 | +0.8140 |

**Trend assessment.** The base response is unambiguous in direction, magnitude and site: the observed −0.70 ppm is reproduced in sign by M1 (−0.5560), M2 (−1.1168) and by the same-inventory M7 (−0.4220) and M8 (−0.5005), and it is **local to one phenol ring** — M1 moves ring B by −1.1025 ppm and ring A by −0.0095 ppm. M2 instead moves both rings equally (−1.1165 / −1.1170), which is what a dianion would do and which the observed single-ring signature does not support; M3 does not move the signal at all.

The acid response is **not** separable. The computed group-mean changes span +0.0350 to +0.1193 ppm against an observed +0.15 ppm, and the neutral offset (+0.1104 ppm) is of the same size as the effect. The observed signal is a *group*; a resolving reading of the four nuclei is not available, so no site-specific acid conclusion is drawn.

**Resonances of the added / relocated protons** (all-hydrogen GIAO, same TMS constant) — predictions, not matches, since the supplied observations contain no such signals: M4 H61 5.4817 (C–H), M5 H62 11.0417 (azo N–H⁺), M6 H63 7.1307, M7 H59 10.7557 (N–H), M8 H59 4.8907 (C–H), M9 H8 7.9807, **M10R H64 7.4287 (O–H)**, M11 H62 11.2637, M12 H63 11.0567.

---

## 6. Result 3 — the discriminating same-inventory test

This is the part that cannot be done by listing candidates. Three chemically admissible same-inventory alternatives were **built, optimised and computed** with the identical protocol as the parent. Because M0/M7/M8/M9 all carry the neutral 20-proton inventory and charge 0, their Gibbs free energies are directly comparable **without any proton reference** — the comparison is exact in form, not approximate.

* Same-inventory **isomer** comparison (SMD water, 298.15 K): M7 = **+8.873**, M8 = **+42.626**, M9 = **+48.710 kcal/mol** above the neutral parent.
* Optical: strongest bands 600.70 / 397.20 / 482.40 nm → residuals +160.70 / −42.80 / +42.40 nm against 440 nm.
* NMR: group-mean changes −0.4220 / −0.5005 / **+0.3717 ppm** against the observed −0.70 ppm (M9 has the wrong sign).
* Placement diagnostics: in M7 the O58–H59 distance opens to **5.9444 Å** and in M8 to **12.4430 Å**, i.e. the proton is still migrating rather than residing on the new host; in M9 the N11–H8 distance opens to **14.8466 Å** and the proton has genuinely moved to O58 (O58–H59 = 0.9840 Å), so M9 does reach a different species — it is simply 48.71 kcal/mol higher.

**Bound on the conclusion.** The exclusion applies to the three alternatives that were actually computed. A further quinoid form on ring A, a proton transfer between the two azo bridges, and an excited-state proton-transfer mechanism were **not** built; and two of the three that were built do not settle on their intended proton, so they bound rather than exclude what such a mechanism could achieve.

---

## 7. Result 4 — species assignments, and what is identified vs unresolved

**Base assignment (supported).** The pH 14 species is the **mono-phenolate of ring B**. *Identified:* the loss of one phenolic proton (H59 from O58), the resulting anionic charge delocalised over that ring in the quinoid form, and the identity of the responding ring. *Not identified:* whether the mono-phenolate is the **majority** species at pH 14 — the absolute water/hydronium deprotonation cycle is unfavourable (+30.236 kcal/mol) while the isodesmic phenol/phenoxide cycle is favourable (−8.733 kcal/mol) and the second deprotonation is only a further +6.583 kcal/mol away. The calculation shows which species reproduces the observations, not that it dominates.

**Acid assignment (unresolved, deliberately not made).** The protonated lactam carbonyl O9 (M10R) and the ring-A azo-azonium N35 (M11) are the best-behaved candidates: both keep their added proton in place, both place a transition within ~4 nm of the observed 350 nm, and both give an acid NMR change of the right sign (M10R +0.0350 ppm, M11 +0.0583 ppm against +0.15 ppm). Neither is established: each carries a strong band the single-maximum observation does not exclude (409.50 nm and 526.90 nm), M11 and M12 are thermodynamically *favoured* for protonation in the absolute cycles (−13.294 and −15.131 kcal/mol) while M10R is not (+3.452 kcal/mol), and the NMR line does not separate them.

**What would close it:** an acid spectrum (not only the single 350 nm maximum) or band intensities, or an NMR observation of the added proton (an O–H or an N–H signal for M10R, M11, M12), or a calibrated observable-error model. This is the release condition recorded in `failure_report`.

---

## 8. Reaction energies — stoichiometry and arithmetic

Every free-energy comparison in the report is either a comparison between species of **identical** proton inventory (M0/M7/M8/M9, no reference needed) or a proton-transfer cycle **balanced by an explicit reference**. Conversions: 1 Eh = 627.5094740631 kcal/mol = 27.211386245988 eV.

Gibbs free energies used (SMD water, 298.15 K, Eh): M0 −1782.08256969; M1 −1781.61969245; M2 −1781.15338859; M3 −1781.61401656; M4 −1782.45520515; M5 −1782.52119161; M6 −1782.47686608; M7 −1782.06843023; M8 −1782.01464009; M9 −1782.00494611; M10R −1782.49176093; M11 −1782.51844833; M12 −1782.52137510; R_phenol −307.01831843; R_phenoxide −306.54152422; R_aniline −287.15974214; R_anilinium −287.59794129; R_anilide −286.64488351; R_h2o −76.33026293; R_h3o −76.74495544.

### 8.1 Isodesmic cycles (phenol/phenoxide and aniline/anilide/anilinium references)

| # | Stoichiometry | Signed sum (Eh) | ×627.5094740631 | eV |
|---|---|---|---|---|
| A1 | Dye–OH + PhO(−) → Dye–O(−) + PhOH | (−1781.61969245) + (−307.01831843) − (−1782.08256969) − (−306.54152422) = **−0.01391697** | **−8.733 kcal/mol** | −0.3787 |
| A2 | Dye(−)–OH + PhO(−) → Dye(−2) + PhOH | (−1781.15338859) + (−307.01831843) − (−1781.61969245) − (−306.54152422) = **−0.01049035** | **−6.583 kcal/mol** | −0.2855 |
| B | Dye–NH + PhNH(−) → Dye–N(−) + PhNH2 | (−1781.61401656) + (−287.15974214) − (−1782.08256969) − (−286.64488351) = **−0.04630550** | **−29.057 kcal/mol** | −1.2600 |
| C (N33) | Dye + PhNH3(+) → Dye–NH(+) + PhNH2 | (−1782.45520515) + (−287.15974214) − (−1782.08256969) − (−287.59794129) = **+0.06556369** | **+41.142 kcal/mol** | +1.7841 |
| C (N36) | Dye + PhNH3(+) → Dye–NH(+) + PhNH2 | (−1782.52119161) + (−287.15974214) − (−1782.08256969) − (−287.59794129) = **−0.00042277** | **−0.265 kcal/mol** | −0.0115 |
| C (N11) | Dye + PhNH3(+) → Dye–NH2(+) + PhNH2 | (−1782.47686608) + (−287.15974214) − (−1782.08256969) − (−287.59794129) = **+0.04390276** | **+27.549 kcal/mol** | +1.1947 |
| C (O9) | Dye + PhNH3(+) → Dye–OH(+) + PhNH2 | (−1782.49176093) + (−287.15974214) − (−1782.08256969) − (−287.59794129) = **+0.02900791** | **+18.203 kcal/mol** | +0.7893 |
| C (N35) | Dye + PhNH3(+) → Dye–NH(+) + PhNH2 | (−1782.51844833) + (−287.15974214) − (−1782.08256969) − (−287.59794129) = **+0.00232051** | **+1.456 kcal/mol** | +0.0631 |
| C (N34) | Dye + PhNH3(+) → Dye–NH(+) + PhNH2 | (−1782.52137510) + (−287.15974214) − (−1782.08256969) − (−287.59794129) = **−0.00060626** | **−0.380 kcal/mol** | −0.0165 |

### 8.2 Absolute cycles (water/hydronium reference)

| # | Stoichiometry | Signed sum (Eh) | ×627.5094740631 | eV |
|---|---|---|---|---|
| D (N33) | Dye + H3O(+) → Dye–NH(+) + H2O | (−1782.45520515) + (−76.33026293) − (−1782.08256969) − (−76.74495544) = **+0.04205705** | **+26.391 kcal/mol** | +1.1444 |
| D (N36) | Dye + H3O(+) → Dye–NH(+) + H2O | (−1782.52119161) + (−76.33026293) − (−1782.08256969) − (−76.74495544) = **−0.02392941** | **−15.016 kcal/mol** | −0.6512 |
| D (N11) | Dye + H3O(+) → Dye–NH2(+) + H2O | (−1782.47686608) + (−76.33026293) − (−1782.08256969) − (−76.74495544) = **+0.02039612** | **+12.799 kcal/mol** | +0.5550 |
| D (O9) | Dye + H3O(+) → Dye–OH(+) + H2O | (−1782.49176093) + (−76.33026293) − (−1782.08256969) − (−76.74495544) = **+0.00550127** | **+3.452 kcal/mol** | +0.1497 |
| D (N35) | Dye + H3O(+) → Dye–NH(+) + H2O | (−1782.51844833) + (−76.33026293) − (−1782.08256969) − (−76.74495544) = **−0.02118613** | **−13.294 kcal/mol** | −0.5765 |
| D (N34) | Dye + H3O(+) → Dye–NH(+) + H2O | (−1782.52137510) + (−76.33026293) − (−1782.08256969) − (−76.74495544) = **−0.02411290** | **−15.131 kcal/mol** | −0.6561 |
| E (phenol) | Dye–OH + H2O → Dye–O(−) + H3O(+) | (−1781.61969245) + (−76.74495544) − (−1782.08256969) − (−76.33026293) = **+0.04818473** | **+30.236 kcal/mol** | +1.3112 |
| E (2nd phenol) | Dye(−)–OH + H2O → Dye(−2) + H3O(+) | (−1781.15338859) + (−76.74495544) − (−1781.61969245) − (−76.33026293) = **+0.05161135** | **+32.387 kcal/mol** | +1.4044 |
| E (lactam) | Dye–NH + H2O → Dye–N(−) + H3O(+) | (−1781.61401656) + (−76.74495544) − (−1782.08256969) − (−76.33026293) = **+0.05386062** | **+33.798 kcal/mol** | +1.4656 |

### 8.3 Reference cycles (control on the references themselves)

| Stoichiometry | ΔG (kcal/mol) |
|---|---|
| PhOH + H2O → PhO(−) + H3O(+) | **+38.969** |
| PhNH2 + H2O → PhNH(−) + H3O(+) | **+62.855** |
| PhNH2 + H3O(+) → PhNH3(+) + H2O | **−14.751** |

### 8.4 Same-inventory comparison (no proton reference)

| Reaction | Signed sum (Eh) | kcal/mol |
|---|---|---|
| M0 → M7 (H59 O58→N33) | (−1782.06843023) − (−1782.08256969) = **+0.01413946** | **+8.873** |
| M0 → M8 (H59 O58→N11) | (−1782.01464009) − (−1782.08256969) = **+0.06792960** | **+42.626** |
| M0 → M9 (H8 N11→O58) | (−1782.00494611) − (−1782.08256969) = **+0.07762358** | **+48.710** |

---

## 9. Intermediate tool results that carried the argument

1. **Skeleton audit** (`r_skeleton`): 13/13 models, 40 heavy atoms, map set identical, 45/45 parent heavy bonds, 0 missing, 0 extra.
2. **Proton-placement diagnostic** (`r_proton_placement`): M4, M5 and M6 do **not** keep their added proton; M10R, M11, M12 and M9 do. This is what down-weights M4/M5/M6 and what makes M10R the best-behaved acid candidate.
3. **Optical match, closest *and* strongest** (`r_opt_acid`, `r_opt_base`): 26 rows, 2 observations × 13 models. The distinction between "a transition at 350 nm" and "the dominant band at 350 nm" is what keeps the acid assignment open.
4. **Parsed-error check**: `td_errors` empty for all 13 models (312 transitions), `nmr_errors` empty for all 13 models and the TMS reference, `allh_nmr_errors` empty, `thermo_missing_species` empty (20/20 species have a final Gibbs free energy), `orca_log_bundle.byte_check_problems` empty (88/88 members restored to their recorded byte length).
5. **Digest cross-checks**: 16 framework digests compared in the chunk jobs, 0 mismatches; the late files are cross-checked individually against the framework digests of the same bytes (32 comparisons, 30 of them against a framework record, 0 mismatches); the catalogue corrections (7 duplicated reference-NMR entries dropped, 1 mislabelled TMS frequency entry dropped, 1 rename, 3 corrected late-file digests) are recorded in `final_manifest_check.json`.
6. **Resource audit**: 211 managed jobs with a status record, union of the wall intervals **49 926.871 s = 13.8686 h = 14.4464 %** of the 345 600 s research budget; sum of the per-job durations 448 066.631 s; total user CPU 1 437 404.01 s = **399.2789 core hours**; 183 success / 26 failed / 2 cancelled; 48 merged intervals, 0 unusable. Exactly three bookkeeping jobs are not in the figure, because their status records are written after the audit has finished: the audit itself, the artefact-manifest build that follows it and the results-assembly build that follows that one; each runs for about one second, so the gap is below 0.01 % of the reported wall clock.

---

## 10. Paths to the output files

| What | Path |
|---|---|
| Submission JSON | `report/results.json` |
| This report | `report/report.md` |
| Unified analysis tables + `analysis_all.json` | `outputs/execution_jobs/job_60086270e97f4ff3b10c5ad14d36e32f/outputs/` (14 tables, `analysis_all.json`) |
| TD-DFT state table (312 rows) | `outputs/execution_jobs/job_60086270e97f4ff3b10c5ad14d36e32f/outputs/td_state_table.csv` |
| NMR shift / change tables | `.../outputs/nmr_shift_table.csv`, `.../outputs/nmr_change_table.csv` |
| Optical match / window tables | `.../outputs/optical_match_table.csv`, `.../outputs/optical_window_table.csv` |
| Proton inventory / resonance tables | `.../outputs/proton_inventory_table.csv`, `.../outputs/proton_resonance_table.csv` |
| Geometry and skeleton tables | `.../outputs/geometry_bond_table.csv`, `.../outputs/skeleton_audit_table.csv` |
| Thermodynamic cycles (18 + 3) | `.../outputs/thermo_cycle_table.csv` |
| Same-inventory isomers | `.../outputs/isomer_inventory_table.csv` |
| Corrected artefact manifest (202 entries) | `outputs/execution_jobs/job_1da75938a4544375856087b0f215f647/outputs/final_manifest.json` |
| Manifest cross-check / corrections | `.../outputs/final_manifest_check.json` |
| Final resource figure | `outputs/execution_jobs/job_01d7ba8e683b4c998af2de88f822772e/outputs/resource_final7.json` |
| Resource coverage statement | `.../outputs/resource_final7_check.json` |
| Results assembly job | `outputs/execution_jobs/job_6be1fb1f63e848f88357ac246ee6a203/outputs/results.json` |
| Native ORCA logs (per model) | `outputs/execution_jobs/<job_id>/stdout.log`, listed individually in `report/results.json` → `artifacts` |
| Authored programs | `code/` (29 authored programs cited, plus `code/artifact_catalog.json`, the catalogue they share) |

All 205 cited artifacts exist, are non-empty, and their SHA-256 digests were verified against the bytes on disk; the 32 late files were additionally cross-checked against the digests the execution framework recorded for the same bytes (0 mismatches). Two entries have no framework counterpart to compare against, because they are the manifest programs that hash themselves.

---

## 11. Failures, and what was done about them

28 managed jobs did not reach a usable result and are reported as failed attempts rather than dropped:

* **15 ORCA decks** were rejected on input syntax before any physics ran (exit codes 4, 126, 55, 11) — chiefly the `%eprnmr` block placement and an unknown identifier in a CIS block. Each was followed by a corrected deck whose job completed.
* **11 managed analysis programs** exited non-zero: three model builders with status 1, the first M10R builder with a NameError, the first unified analysis with a KeyError on a map id, and seven programs of the report machinery itself (the first resource merge with a TypeError on datetime-versus-string comparison, the first artefact manifest with an undeclared input name, and five versions of the results-assembly program). All were rewritten and rerun.
* **2 jobs were cancelled** deliberately and resubmitted under new keys (the M11 water optimisation and the M8 GIAO-NMR job); both replacements completed.

A further **5 ORCA jobs on the original carbonyl-protonated model M10** aborted inside the SMD-CDS code **although the execution framework reported them as successes**; they are therefore counted as successes in the resource audit of §9 and are reported here as failed attempts. They were detected by the absence of a `FINAL SINGLE POINT ENERGY` and the presence of the ORCA error-termination marker in the stdout log; the model was rebuilt (H64 placed 1.02 Å from O9 instead of 0.197 Å from C6) as **M10R**, every job was rerun, and the original M10 contributes **no number** to the report.

Two further defects of the report machinery itself were found and corrected during the final assembly: the first artefact-manifest program addressed its late files **positionally** and therefore put three digests on the wrong files (the files themselves were always correct and the framework had recorded the correct digests — this was caught by re-hashing every cited file against the bytes on disk), and the first five versions of the results-assembly program failed on a `%`-format string containing an ORCA keyword, on a missing dictionary key, on an unknown artefact id and on an artefact id that the manifest it read did not contain; each was rewritten, rerun and re-verified. The stderr logs of the six late failures are themselves cited as diagnostic artefacts, so the failures are documented by evidence rather than by assertion.

**Release condition.** The report is released with the acid assignment explicitly unresolved rather than guessed. It would be closed by an acid spectrum or band intensities, an NMR observation of the added proton, or a calibrated observable-error model.

---

## 12. Limitations (full list in `report/results.json` → `limitations`)

1. No calibrated observable-error model is supplied and none was invented; every comparison with an observation is a signed residual (base: +4.20 nm, +0.1440 ppm; acid candidates: +3.70…+5.90 nm in wavelength, −0.1528…−0.0308 ppm in shift).
2. One maximum per condition, no spectrum ⇒ an unobserved strong band cannot exclude a candidate; this is the main reason the acid species stays open.
3. The neutral aqueous maximum is reported as **null**, so the neutral model could not be checked against a measured neutral band (its computed strongest transition is 508.20 nm, *f* 1.5985).
4. The NMR value is a signal group; the arithmetic mean over the four nuclei is a convention, and the per-ring means are tabulated so an alternative reading can be evaluated.
5. The NMR acid/base labels are nominal sample conditions, not aqueous pH activity in DMSO; water optics and DMSO NMR are never combined.
6. The computed neutral group mean (6.9104 ppm) sits +0.1104 ppm from the observed 6.80 ppm — the same size as the observed acid shift, so the acid NMR evidence cannot discriminate alone.
7. One optimised conformer per model; no conformer ensemble, no temperature-dependent averaging of shieldings, no Boltzmann population model.
8. B3LYP-D3BJ/def2-SVP + SMD: the reference cycles bound the systematic error of the proton references (phenol O–H deprotonation +38.969, aniline N–H deprotonation +62.855, aniline N–H protonation −14.751 kcal/mol).
9. The free energies are not pKa values: no ionic-strength correction, no activity model, no explicit electrolyte.
10. The same-inventory exclusion is bounded by the three alternatives computed; two of them do not settle on their intended proton after optimisation.
11. Three of the six acid models (M4, M5, M6) do not keep their added proton on the intended atom and are reported but down-weighted.
12. `data/parent_structure.sdf` is a 2D depiction and was not used as a calculation geometry; all geometries were generated from the mapped molecular graph in `data/parent_identity.json`.
13. The five silent ORCA aborts were detected by log inspection only; no other managed job shows that signature, but the possibility cannot be excluded for logs that were not parsed.

---

## 13. Conclusion

Dye 2a's base response is a **net loss of one phenolic proton**: the pH 14 species is the mono-phenolate (H59 removed from O58 of the ring joined through the N33=N36 bridge), whose 444.20 nm / 2.791 eV / *f* = 1.0697 charge-transfer band matches the observed 440 nm with a +4.20 nm residual, and whose four-proton group mean moves −0.5560 ppm against the observed −0.70 ppm with the change localised on the deprotonated ring (−1.1025 ppm on ring B, −0.0095 ppm on ring A) and the quinoid geometry change (C44–O58 1.3542 → 1.2657 Å). The acid response is **not identified** and is reported as unresolved, with the carbonyl-O9-protonated cation and the ring-A azo-azonium as the two best-behaved candidates. The evidence that separates a net inventory change from an internal rearrangement is the same-inventory comparison: three chemically admissible proton relocations within the unchanged neutral 20-proton inventory were built and computed, and all three lie above the parent (+8.873, +42.626, +48.710 kcal/mol), fail to reproduce the 440 nm band (+160.70, −42.80, +42.40 nm) and fail to reproduce the −0.70 ppm shift (−0.4220, −0.5005, +0.3717 ppm). The exclusion is bounded to those three alternatives.
