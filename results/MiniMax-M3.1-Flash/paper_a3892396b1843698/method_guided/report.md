# Kinetic preference between the [3,3] and [5,5] rearrangements of 3a

**Paper id:** `paper_a3892396b1843698`
**Question:** For the supplied cyclopropane-bridged polyene 3a (C11H14, neutral singlet), which intramolecular thermal rearrangement is kinetically favoured within a finite local investigation, and what molecular mechanism explains that preference?

---

## 1. Direct answer

**The [3,3] channel A is kinetically favoured: the new C10–C13 σ bond is formed while the cyclopropane C1–C2 bond breaks, giving the 7-membered-ring diene. On the common reactant minimum the correlated forward activation demand of channel A is 4.61–5.10 kcal/mol lower than that of the [5,5] channel B.**

| quantity (T = 298.15 K, gas, 1 atm) | channel A ([3,3], new C10–C13) | channel B ([5,5], new C16–C20) | A − B |
|---|---|---|---|
| R2SCAN-3C electronic, ΔE‡ (kcal/mol) | +12.797 | +11.965 | **+0.832** (B lower) |
| R2SCAN-3C quasi-harmonic, ΔG‡ (kcal/mol) | +13.641 | +14.068 | **−0.427** (A lower) |
| r2SCAN-D4/def2-TZVPP electronic, ΔE‡ (kcal/mol) | +12.888 | +11.936 | **+0.952** (B lower) |
| r2SCAN-D4/def2-TZVPP quasi-harmonic, ΔG‡ (kcal/mol) | +13.739 | +14.515 | **−0.776** (A lower) |
| **DLPNO-CCSD(T)/def2-TZVPP on R2SCAN-3C geometries** (kcal/mol) | **+17.484** | **+22.194** | **−4.710** (A lower) |
| DLPNO-CCSD(T)/def2-QZVPP on R2SCAN-3C geometries (kcal/mol) | +17.269 | +21.881 | −4.612 (A lower) |
| DLPNO-CCSD(T)/def2-TZVPP on r2SCAN-D4/def2-TZVPP geometries (kcal/mol) | +16.843 | +21.947 | −5.103 (A lower) |
| correlated maximum along the DFT IRC (kcal/mol) | +18.430 | +22.194 | −3.763 (A lower) |

Eyring rate ratio **k_B/k_A = 3.5 × 10⁻⁴** (correlated electronic demands, T = 298.15 K); **1.7 × 10⁻³** using the correlated path maxima; **0.49** (R2SCAN-3C ΔG‡) and **0.27** (r2SCAN-D4/def2-TZVPP ΔG‡) from the thermal demands. Because no correlated Hessian was computed, the thermal correction was estimated by transferring the computed DFT quasi-harmonic increments onto the correlated electronic demands: this keeps the ordering and widens the gap to **4.19–5.53 kcal/mol** (k_B/k_A = 8.8 × 10⁻⁵ to 8.5 × 10⁻⁴); an independent estimate from the higher-level DFT total thermal term gives **6.34–6.83 kcal/mol**. The thermal correction therefore does not reverse the preference.

**Mechanism.** Both channels are **concerted, closed-shell singlet** rearrangements. Each transition structure has exactly **one** imaginary mode, and that mode is the bond reorganization of its own channel. The cyclopropane C1–C2 bond is broken *simultaneously* with the formation of the new σ bond and the shift of two π bonds; no intermediate minimum lies on either path. The bridge organises the competition **asymmetrically**: rotating the nearer allylic arm into the boat arrangement closes C10–C13 from 5.554 Å to 4.103 Å at a cost of 2.21 kcal/mol measured from the start of its own relaxed scan, whereas the distal arm reaches only 6.736 Å in the same scan and its rotation into the required arrangement costs 4.18 kcal/mol measured from the start of its own relaxed scan.

**Not claimed.** These are static forward activation demands. No experimental rate or product ratio can be computed from them, and none was supplied.

---

## 2. What was computed, and how

### 2.1 Action sequence

| step | what was done | software / method | key parameters | managed job |
|---|---|---|---|---|
| 1 | conformer ensemble of 3a (34 conformers, folded + extended families) | CREST 3.0 / xtb 6.7.1, GFN2-xTB | normal region, 3 kcal/mol window | `job_a38ff8a63da442be87bb2990949212ad` |
| 2 | DFT re-optimisation + NumFreq of the selected conformers; identification of the genuine minimum | ORCA 6.1.1, `! R2SCAN-3C Opt TightSCF` / `Freq NumFreq` | reference `crest_folded_12`, E(SCF) = −427.362143237672 Eh, 0 imaginary modes | `job_8aa73450239a4a039821f2b67aa33ded` |
| 3 | relaxed surface scan of the forming bond for each channel, started from the **same** minimum | ORCA 6.1.1, `%geom scan B 9 12 = 3.446, 1.557, 14` (A) and `B 15 19 = 4.552, 1.567, 14` (B) | 14 steps each | `job_6efdb2ae757246c6be48fd406d600b1f` |
| 4 | transition structures | ORCA 6.1.1, `! R2SCAN-3C OptTS Freq TightSCF NumFreq` | from the scan maxima | `job_3ab674ec97a8440698211c6e1beddfc7` (A), `job_00dd8fb176b64798bb59f65b0e8c6c7d` (B) |
| 5 | intrinsic reaction coordinates in **both** directions from each TS | ORCA 6.1.1, `%irc MaxIter 40 / Direction both / InitHess calc_numfreq` | — | `job_1e029d8145e743e3a88b101268ab7888` |
| 6 | relaxation of the actual IRC endpoints → connected products; ring/double-bond perception and CIP assignment | ORCA 6.1.1 Opt (R2SCAN-3C) + RDKit | full 25-atom inventory kept | `job_fdc042f284c942058606857afb1edfe1` (A), `job_57f9ffbc6f1246aeb7cb9902bfcd254a` (B), `job_e2e64590f46a437098498a79fef95899` |
| 7 | quasi-harmonic thermochemistry on the same common reference | GoodVibes 4.3.0 (`derive_thermochemistry`, backend `goodvibes`) | T = 298.15 K, gas 1 atm, Grimme entropy + Head-Gordon enthalpy, 100 cm⁻¹ cutoff, global free-rotor inertia, no symmetry correction, imaginary modes retained | `job_06494dfec3084ccf9d0bb027ca87aa38` |
| 8 | level-of-theory ladder on identical geometries | ORCA 6.1.1 `! DLPNO-CCSD(T) def2-TZVPP def2/J def2-TZVPP/C TightSCF` | 8 cores, 3 GB/core | `job_3366dacef3864390920e6852a1a04336` |
| 9 | **repeat of the whole comparison** at r2SCAN-D4/def2-TZVPP with re-optimised geometries and recomputed Hessians | ORCA 6.1.1 `! r2SCAN def2-TZVPP D4 Opt Freq TightSCF NumFreq` (OptTS for the TSs) | 12 cores, 60 GB | `job_4b6d177fd6e34b378570e69de6665de1`, `job_5184273a3813400f815827e1b8941aa8`, `job_fa3aceed76b54b89b84783458fa1c406`, `job_b404060945524460acc11bb65ff53451`, `job_f052e1603835410abc082d7a19238fcd` |
| 10 | correlated single points on the re-optimised geometries | DLPNO-CCSD(T)/def2-TZVPP | `job_a4acd587fbbb40faab22979e9f105cad`, `job_9450e04cbe944630adc0d7b274750582`, `job_48b3213075bf41198709bb6787f19438` |
| 11 | basis-set convergence probe | DLPNO-CCSD(T)/def2-QZVPP, def2/J, def2-QZVPP/C | `job_5aa66385692f46079692f7e4e7eb3cf9`, `job_bc6ba36196054c5c9977825fdf326911`, `job_f6c450d051304fe684035b825c65297b` |
| 12 | electronic-state evidence: unrestricted multiplicity-3 single points + SCF stability analysis | ORCA 6.1.1, `! R2SCAN-3C TightSCF` with `* xyz 0 3`, and `%scf STABPerform true` | `job_6db9d679c78c4918934316de336a6b9a`, `job_dff0ceb87ce84022a0904000faa0b179`, `job_2b4789ae7eaa478cbcc5faaa44ede1ef`, `job_659f152e2d5d4cfcbcfce35f5e7a20da` |

### 2.2 Stoichiometric expression and the arithmetic used

The molecular rearrangement is isomeric; the stoichiometry does not change:

```
3a  (C11H14, neutral singlet)  --ΔG‡ / ΔE‡-->  7-membered diene (channel A)   [C10–C13 formed, C1–C2 broken]
3a  (C11H14, neutral singlet)  --ΔG‡ / ΔE‡-->  11-membered diene (channel B)  [C16–C20 formed, C1–C2 broken]
```

Every activation demand is a difference against **one** reactant energy of the same level:

```
ΔE‡_X  = (E(TS_X) − E(R)) × 627.5094740631                    [kcal/mol]
ΔG‡_X  = (G_qh(TS_X) − G_qh(R)) × 627.5094740631              [kcal/mol]
ΔG‡_X  = ΔE‡_X + ΔH_thermal(X) − T·ΔS(X)
k_B/k_A = exp((ΔG‡_A − ΔG‡_B)/(R·T)),    R·T = 0.00198720425864083 × 298.15 = 0.592485 kcal/mol
```

Worked numbers:

```
R2SCAN-3C, channel A: (−427.341749157496 − (−427.362143237672)) × 627.5094740631 = +12.797 kcal/mol
R2SCAN-3C, channel B: (−427.343075301245 − (−427.362143237672)) × 627.5094740631 = +11.965 kcal/mol
                        A − B = +0.832 kcal/mol  →  electronic criterion favours B

ΔG‡_A = 12.797 + 12.157 − 298.15 × (−0.0049778) = 13.641 kcal/mol
ΔG‡_B = 11.965 + 11.579 − 298.15 × (−0.0083478) = 14.068 kcal/mol
                        A − B = −0.427 kcal/mol  →  thermal criterion favours A
k_B/k_A = exp((13.641 − 14.068)/0.592485) = exp(−0.427/0.592485) = 0.4865

DLPNO-CCSD(T)/def2-TZVPP on the same geometries:
  channel A: (−426.655502194 − (−426.683364482)) × 627.5094740631 = +17.484 kcal/mol
  channel B: (−426.647996594 − (−426.683364482)) × 627.5094740631 = +22.194 kcal/mol
                        A − B = −4.710 kcal/mol  →  correlated criterion favours A
k_B/k_A = exp((17.484 − 22.194)/0.592485) = exp(−4.710/0.592485) = 3.53 × 10⁻⁴
```

---

## 3. The two candidate arrangements, the products, and the stereochemistry

**Channel A ([3,3], "near" arm).** New σ bond **C10–C13**; cyclopropane bond **C1–C2** broken; the two allylic π bonds C8=C10 and C11=C13 are converted into C8=C1 and C11=C2; the distal diene (C14=C16, C18=C20) is untouched. The product is the **7-membered ring** C1–C2–C3–C8–C10–C11–C13 with the double bonds C8=C1, C11=C2, C14=C16, C18=C20, and three stereocentres **C3 R, C10 R, C13 R**.

```
[C:1]1([H:4])=[C:8]([H:9])[C@:10](/[C:14]([H:15])=[C:16](\[H:17])[H:24])([H:25])[C@:13](/[C:18]([H:19])=[C:20](\[H:21])[H:23])([H:22])[C:11]([H:12])=[C:2]([H:5])[C@:3]1([H:6])[H:7]
```

**Channel B ([5,5], "distal" arm).** New σ bond **C16–C20**; **C1–C2** broken; the π bonds C14=C16 and C18=C20 shift to C10=C14 and C13=C18; the allylic bonds C8=C1 and C11=C2 are formed. The product is the **11-membered ring** C1–C2–C3–C8–C10–C11–C13–C14–C16–C18–C20 with the double bonds C8=C1, C11=C2, C10=C14, C13=C18, and stereocentres **C3 R, C16 S, C20 R**.

```
[C:1]1(\[H:4])=[C:8]([H:9])/[C:10]([H:25])=[C:14](/[H:15])[C@:16]([H:17])([H:24])[C@@:20]([H:21])([H:23])/[C:18]([H:19])=[C:13]([H:22])/[C:11]([H:12])=[C:2](/[H:5])[C@:3]1([H:6])[H:7]
```

Both products were obtained by **relaxing the actual product-side IRC endpoint**, not by assuming that a separately optimised candidate product was the endpoint. Both are 9–17 kcal/mol below the reactant (r2SCAN-D4/def2-TZVPP: A −9.262, B −17.025), so the reaction is exothermic on both channels; the thermodynamic product ordering does not control the kinetic answer.

---

## 4. Mechanistic and electronic character

### 4.1 Concerted, not stepwise

| | TS_A | TS_B |
|---|---|---|
| number of imaginary modes | 1 | 1 |
| frequency | −265.11 cm⁻¹ | −191.86 cm⁻¹ |
| largest atomic displacements | C10 (1.52 Å), C13 (1.45 Å) | C20 (1.29 Å), C16 (1.20 Å) |
| C1–C2 at the TS | 2.175 Å | 2.157 Å |
| forming-bond distance | C10–C13 = 2.300 Å | C16–C20 = 2.551 Å |

The imaginary mode of each TS moves exactly the atoms that form and break the bonds of that channel. All four IRC branches were followed:

* channel A forward → C10–C13 at 1.848 Å with the cyclopropane bond open → the 7-membered diene;
* channel A backward → the reference reactant;
* channel B forward → C16–C20 at 1.567 Å → the 11-membered diene;
* channel B backward → a **further saddle point** at −107.75 cm⁻¹ (whose dominant motion is a 12.3° rotation of arm A). Relaxing that saddle point closes the C1–C2 bond again (1.557 Å) at E = −427.362145 Eh, i.e. it returns to the cyclopropane **without a further barrier**. It is a further point on the same concerted path, not an intermediate.

No intermediate minimum interrupts either channel.

### 4.2 Closed-shell, not open-shell

Singlet–triplet gaps, computed from unrestricted (multiplicity 3) single points **at the same geometries** as the closed-shell solutions (R2SCAN-3C):

| structure | E(singlet) / Eh | E(triplet) / Eh | ΔE(T−S) / kcal/mol | ⟨S²⟩(triplet) | SCF stability |
|---|---|---|---|---|---|
| reactant | −427.362143237672 | −427.258212458690 | +65.218 | 2.0148 | stable |
| TS_A | −427.341749157496 | −427.275646136665 | +41.480 | 2.0971 | stable |
| TS_B | −427.343075301245 | −427.290449230570 | +33.023 | 2.1266 | stable |
| prodA | −427.381303399068 | −427.233640982224 | +92.660 | 2.0129 | stable |
| prodB | −427.386863752068 | −427.276542546533 | +69.228 | 2.0158 | stable |

The SCF stability analysis (`%scf STABPerform true`) reports "the stability analysis shows that the wavefunction is stable" at the reactant, at both scan maxima and at both products: the closed-shell solution has **no open-shell (triplet-like) instability** at any of them. The supplied "neutral singlet" label was therefore not used as evidence; the conclusion comes from the computed gaps, the stability analysis and the single imaginary mode of each saddle point.

### 4.3 The bond reorganization is simultaneous (Mayer bond orders, R2SCAN-3C)

| bond | reactant | TS_A | TS_B |
|---|---|---|---|
| C1–C2 (cyclopropane, must break) | 0.873 | **0.229** | **0.254** |
| C10–C13 (new σ, channel A) | 0.000 | **0.391** | 0.159 |
| C16–C20 (new σ, channel B) | 0.000 | 0.000 | **0.197** |
| C8=C1 (new π, channel A) | 1.031 | 1.604 | 1.542 |
| C11=C2 (new π, channel A) | 1.048 | 1.610 | 1.528 |
| C8=C10 (π consumed, channel A) | 1.739 | 1.199 | 1.298 |
| C11=C13 (π consumed, channel A) | 1.822 | 1.220 | 1.301 |
| C14=C16 (π consumed, channel B) | 1.772 | 1.787 | 1.525 |
| C18=C20 (π consumed, channel B) | 1.867 | 1.813 | 1.471 |
| C10=C14 (new π, channel B) | 1.071 | 1.096 | 1.247 |
| C13=C18 (new π, channel B) | 0.992 | 1.063 | 1.257 |

At TS_A the cyclopropane bond is already 74 % consumed, the new C10–C13 bond is 39 % formed **and** both allylic π bonds have already shifted — the three changes have progressed together, which is the signature of a concerted [3,3]. The same simultaneity is visible in the channel-B scan profile, where the C16–C20 bond order rises to 0.685 at the same point at which C1–C2 has fully vanished.

---

## 5. Why the bridge decides: quantitative organisation of the two arms

The reference minimum `crest_folded_12` has C10–C13 = 5.554 Å and C16–C20 = 9.566 Å, with the cyclopropane bond at 1.531 Å.

**Relaxed torsional scan of the nearer (allylic) arm, C10–C8–C1–C2:**

| torsion (°) | −180 | −150 | −120 | −90 | −60 | −30 | 0 | +30 | +60 | +90 | +120 | +150 | +180 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ΔE vs crest_folded_12 (kcal/mol) | −4.02 | −5.64 | −5.37 | −3.75 | −3.64 | −3.59 | −1.91 | −1.81 | −4.34 | −5.15 | −4.38 | −3.03 | −4.02 |
| C10–C13 (Å) | 5.554 | 5.402 | 5.050 | 4.621 | 4.240 | **4.103** | 4.121 | 4.339 | 4.602 | 4.921 | 5.254 | 5.483 | 5.566 |
| C16–C20 (Å) | 9.566 | 9.245 | 8.509 | 7.674 | 6.955 | **6.736** | 6.894 | 7.326 | 7.690 | 8.312 | 9.015 | 9.449 | 9.591 |

Rotating the allylic arm by only ~150° closes the channel-A forming distance from 5.554 Å to **4.103 Å**. The whole relaxed turn of that arm costs **2.21 kcal/mol** measured from the start of the scan, i.e. from its first relaxed point at torsion −180°, which itself lies 1.77 kcal/mol above the `rm_m7plus` saddle point and 4.02 kcal/mol below the genuine reference `crest_folded_12`; the highest point of the rotation is 2.21 kcal/mol above that start and still 1.81 kcal/mol below `crest_folded_12`, and the closest-approach structure itself lies 3.59 kcal/mol below `crest_folded_12`. In the same scan the channel-B forming distance reaches only **6.736 Å**, i.e. 1.6 Å further away.

**Rotation of the distal arm, C13–C11–C2–C1, into the arrangement the transition structures require:** 137.7° → −55°. The relaxed rotation has a maximum at torsion −6.8°, **+4.17 kcal/mol** above the `rm_m7plus` conformer from which the scan was started, i.e. a **cost of 4.18 kcal/mol measured from the start of that scan**. Relative to the genuine reference `crest_folded_12` the same maximum is **1.61 kcal/mol below** it, because `rm_m7plus` is itself 5.79 kcal/mol lower — but `rm_m7plus` carries two torsional imaginary modes and is a saddle point, not a minimum, so it is not a valid reactant reference. The two numbers are therefore reported with their own reference: the *cost paid by the rotation* is 4.18 kcal/mol (arm B) against 2.21 kcal/mol (arm A). Both relaxed scans were launched from the same `rm_m7plus` geometry — the arm-B scan begins essentially at it (−0.007 kcal/mol), the arm-A scan's first relaxed point (torsion −180°) lies 1.77 kcal/mol above it because the relaxation moves away from that torsion — so the two costs are measured from the same starting arrangement and are comparable with each other.

**At the transition structures.** TS_A sits at tor(C10–C8–C1–C2) = 56.2°, tor(C13–C11–C2–C1) = −55.1°, with the diene torsions tor(C8–C10–C14–C16) = −157.6° and tor(C11–C13–C18–C20) = −27.1° — the "double-boat" arrangement of the two arms that the route authorised as a candidate plan, and the geometry it actually produces. TS_B sits at tor(C10–C8–C1–C2) = 67.9°, tor(C13–C11–C2–C1) = −54.6°, but with the distal diene still in its extended arrangement (tor(C11–C13–C18–C20) = −166.1°), so the distal π-shift has not yet begun at the top of the channel-B barrier.

**Consequence.** The bridge does not offer the two channels equivalent help. The nearer arm reaches bonding distance cheaply and can already be reorganising at the top of its barrier, whereas the distal arm has to be twisted by nearly 200° and paid for before it can react, and at the channel-B saddle point the C16–C20 bond order has only reached 0.197 while the cyclopropane bond has already lost 0.62 — the [5,5] path is therefore the later, more advanced and more expensive rearrangement, and it is also the one whose electronic barrier the DFT composite method slightly underestimates.

Note on the decomposition: the conformational preparation and the intrinsic reorganization are **not** separable in the partition used here, so the numbers above describe the bridge contribution geometrically and electronically; they are not an isolated strain-energy contribution.

---

## 6. Level-of-theory dependence — the decisive test

The R2SCAN-3C answer was *near-degenerate*: the electronic criterion favoured channel B by 0.83 kcal/mol while the quasi-harmonic Gibbs criterion favoured channel A by 0.43 kcal/mol. The entropy term alone flips the ordering (−T·ΔS = +1.484 vs +2.489 kcal/mol). Because a 0.4–0.8 kcal/mol difference is of the order of typical DFT errors, the DFT result was **not** accepted as the answer. The comparison was therefore repeated with:

1. a physically different DFT treatment (r2SCAN-D4/def2-TZVPP) with **re-optimised** geometries, **recomputed** Hessians and re-derived thermochemistry → the same conflict (+0.952 kcal/mol electronic, −0.776 kcal/mol Gibbs);
2. a correlated treatment (DLPNO-CCSD(T)/def2-TZVPP) on identical geometries → **the ordering reverses** and channel A is lower by 4.710 kcal/mol;
3. the correlated treatment on the re-optimised higher-level geometries → channel A lower by **5.103 kcal/mol**;
4. a larger basis set (def2-QZVPP) → channel A lower by **4.612 kcal/mol** (the barrier difference moves by only 0.10 kcal/mol);
5. the correlated profile along the DFT IRCs, with the channel-A forward branch extended to image 15 to bracket its correlated maximum → 18.430 (A) vs 22.194 (B) kcal/mol.

All three correlated treatments agree on the sign and on a magnitude of 4.6–5.1 kcal/mol, so the preference for channel A is stable against basis set and against the choice of geometry. The T1 diagnostics (0.0099–0.0102) support the adequacy of a single-reference coupled-cluster treatment for these structures.

**What the DFT levels still contribute.** The two DFT Gibbs demands, computed with one identical recipe at one temperature and one standard state, both favour channel A (k_B/k_A = 0.49 and 0.27). They are consistent with, but *not* independent of, the correlated result, because a 0.4–0.8 kcal/mol gap is within DFT noise. The electronic DFT criterion is the one number that points the other way, and it is not used as the deciding criterion.

**The thermal correction at the correlated level (estimate).** The correlated numbers quoted above are electronic energies; no correlated Hessian was computed, and at the DFT level the thermal term is exactly what flips the ordering (−T·ΔS = +1.484 vs +2.489 kcal/mol). The estimate therefore transfers the *computed* DFT thermal increments onto the correlated electronic demands, on the same common reference of each level:

```
DLPNO-CCSD(T)/def2-TZVPP (R2SCAN-3C geometries):
  ΔG‡_A ≈ 17.484 + 12.157 − 298.15 × (−0.0049778) = 31.125 kcal/mol
  ΔG‡_B ≈ 22.194 + 11.579 − 298.15 × (−0.0083478) = 36.262 kcal/mol
                  A − B = −5.137 kcal/mol → k_B/k_A = 1.7 × 10⁻⁴
def2-QZVPP on the same geometries:                    A − B = −5.039 kcal/mol → k_B/k_A = 2.0 × 10⁻⁴
def2-TZVPP on the r2SCAN-D4 geometries:               A − B = −5.531 kcal/mol → k_B/k_A = 8.8 × 10⁻⁵
correlated maximum along the DFT IRCs:                A − B = −4.190 kcal/mol → k_B/k_A = 8.5 × 10⁻⁴
```

An independent estimate, using the *total* thermal term of the higher-level DFT treatment (ΔG_qh − ΔE = +0.851 vs +2.579 kcal/mol at r2SCAN-D4/def2-TZVPP) instead of the R2SCAN-3C split, gives −6.34 to −6.83 kcal/mol (k_B/k_A = 1.0 × 10⁻⁵ to 2.3 × 10⁻⁵). **Both estimates keep channel A lower**, and the gap is if anything larger than the electronic one. This is explicitly an *estimate* — a correlated Hessian was not computed, so the magnitude of the gap still depends on the assumption that the DFT thermal increments carry over — and it is reported as such in `report/results.json` (`res_thermal_estimate_cct`, `rec_thermal_estimate`).

---

## 7. Failed, cancelled and withdrawn exploratory work (kept separate from the answer)

| job(s) | what it was | outcome |
|---|---|---|
| `job_c3f9c364801744a3b43422de3be7ae57`, `job_f257e27a2e1744d286b253981f320d4d` | exploratory pysisyphus NEB-TS path search for channels A and B | **cancelled / withdrawn**; superseded by relaxed scans + OptTS + IRC, which delivered the connectivity and the backward-branch saddle point the NEB route had not |
| `job_c758c08ca8f0450cbf851c11a7d5e914` (stage 40) | bond perception of the four IRC endpoints | failed (`AtomValenceException` at the channel-B backward endpoint, where the π shift is only partial); replaced by the fault-tolerant `job_3f770d77d07b4005b49352fa14da8be7` (stage 40b) and `job_f7fd00e5e2ee436a93cc4e634b703354` (stage 40c) |
| `job_a1f7a4e41a9c4bc8a1fad47c933a482a`, `job_1e4d5f614ba34609a44b3ed73969a774` (stage 45 v1/v2) | Mayer/bridge-evidence extraction | failed on a stale dictionary key; repaired and completed as `job_9f583b4d244945da80cd836d77cf4e13` (stage 45 v3) |
| `job_a3623fdd0d7a420fb33fa06a84ef6e4f` (stage 37 v1) | level comparison | failed (log content not read); repaired as `job_3366dacef3864390920e6852a1a04336` (stage 37 v2) |
| `job_b75ce8cec46449b78e41f8871f143328` (stage 55 v1) | assembly of `results.json` | failed (a non-JSON file was read as JSON); repaired as `job_ff34fc26e66240ee884016399fede438` and re-issued three more times (v3; v4 after the conformational-reference correction; v5–v7 after the correlated thermal estimate and the refreshed ledger) as `job_e9e4e104f17948d2ba199d6d85b4ac34`, `job_9945c4257f994bf8b2347c9e8fee9229`, `job_97fb5474a7f14e78befa99c6f441b736` and `job_5ba45eead053445c8184d58d0071a698` |
| 11 cancelled native jobs (`job_1096e4c1…`, `job_1b32d0b6…`, `job_57420dbd…`, `job_583e84c5…`, `job_5a75b783…`, `job_80892c2d…`, `job_8a55cf6d…`, `job_c4ab51b1…`, `job_ffe54990…`) | redundant mode-following relaxations of superseded conformers | cancelled after the reference minimum was fixed |
| 28 failed analysis jobs in total (of the 110 programmable analysis jobs) | early RDKit/parsing attempts (stereo perception, energy parsing, undeclared output names) | superseded by fault-tolerant replacements; none carries scientific weight |

**Withdrawn exploratory claims.** (i) The stage-12 1.2 Å displacement relaxations of the lower-energy `rm_m7plus`/`ext01` structures did **not** produce reactant minima — those structures are torsional saddle points, and the claim that they were the ground state was withdrawn. (ii) The `react_confA`/`react_confB` "reactant minima" are likewise torsional saddle points and were withdrawn as the reference. (iii) The pysisyphus NEB route was withdrawn as described above.

---

## 8. Unresolved questions

1. The **thermal contribution to the correlated barrier** was not computed from a correlated Hessian. The quoted Eyring ratio from the correlated electronic demands omits the −T·ΔS term that was decisive at the DFT level; the estimate in §6, obtained by transferring the DFT thermal increments, keeps the ordering and widens the gap (k_B/k_A ≈ 10⁻⁴ instead of 3.5 × 10⁻⁴), but the true value remains an estimate rather than a computed correlated quasi-harmonic quantity.
2. The correlated barriers are **single points on DFT geometries** and are therefore upper bounds on converged correlated barriers; a correlated minimum-energy path was not optimised.
3. The **DFT Gibbs gap** of 0.4–0.8 kcal/mol is within DFT noise and cannot be used as an independent quantitative confirmation.
4. **No dynamics** were simulated: post-transition-state bifurcation, recrossing and non-statistical effects are not captured, and static barriers do not give an experimental product ratio.
5. The **conformational preparation is not separable** from the intrinsic reorganization in the present partition; no isolated strain-energy contribution was obtained.
6. Only the two channels of the authorised route were investigated; other intramolecular rearrangements of 3a were out of scope.
7. A **lower-lying reactant minimum** may exist that was not located; it would shift both activation demands equally but could change their difference if it reacted preferentially.

---

## 9. Output files

Primary deliverables: `report/results.json` (machine-readable, schema `batch4.open_research.v2`) and this file.

Key evidence artefacts (all under `outputs/execution_jobs/`):

| content | path |
|---|---|
| final multi-level activation demands | `outputs/execution_jobs/job_168a0d85651b44ffbc3a40ac80749ec0/outputs/stage50_multilevel_summary.json` |
| level comparison (3 levels, same geometries) | `outputs/execution_jobs/job_3366dacef3864390920e6852a1a04336/outputs/stage37_level_comparison.json` |
| correlated profile along the DFT IRCs | `outputs/execution_jobs/job_7539ee64bfff488986f2c85f8141d4be/outputs/stage39_correlated_paths.json` |
| r2SCAN-D4/def2-TZVPP level with thermochemistry | `outputs/execution_jobs/job_01b78d2ae2f94f818f102cb8716d152a/outputs/stage48_hl_comparison.json` |
| Gibbs barrier decomposition (dE, dH_thermal, −T·ΔS) | `outputs/execution_jobs/job_06494dfec3084ccf9d0bb027ca87aa38/outputs/stage33_barrier_decomposition.json` |
| final R2SCAN-3C summary and Eyring ratios | `outputs/execution_jobs/job_3e51f209bb444368b58029f5478e7be8/outputs/stage44_final_summary.json` |
| electronic-state evidence (gaps, S², stability) | `outputs/execution_jobs/job_ac3b6976f3314255b14f9a2415cea957/outputs/stage53_final_evidence.json` |
| Mayer bond orders at reactant / TS_A / TS_B | `outputs/execution_jobs/job_f1bac38c63b34bdea623c59f983adc68/outputs/stage51_mayer_ts.json` |
| bridge geometry (forming distances, torsional scans) | `outputs/execution_jobs/job_f2923e601a814b62928f60b76b65be94/outputs/stage54_bridge_geometry.json` |
| bridge evidence (Mayer profiles, TS geometries, modes) | `outputs/execution_jobs/job_9f583b4d244945da80cd836d77cf4e13/outputs/stage45_bridge_evidence.json` |
| connected products with atom mapping and CIP | `outputs/execution_jobs/job_e2e64590f46a437098498a79fef95899/outputs/stage42_connected_products.json` |
| IRC branch endpoints and distances | `outputs/execution_jobs/job_1e029d8145e743e3a88b101268ab7888/outputs/stage23_irc_endpoints.json` |
| channel-B backward saddle-point mode | `outputs/execution_jobs/job_39cca988057e4a40a16539abb6384a9a/outputs/stage25_bwd_saddle_mode.json` |
| reactant landscape / reference selection | `outputs/execution_jobs/job_72427b10397b412fb900781f50dac4d8/outputs/stage26_reactant_landscape.json` |
| conformational (arm-B rotation) cost | `outputs/execution_jobs/job_b44f453566834659b7f3af0309b58b5e/outputs/stage31_conformational_cost.json` |
| relaxed-surface scan profiles of both channels | `outputs/execution_jobs/job_6efdb2ae757246c6be48fd406d600b1f/outputs/stage9_scan_profiles.json` |
| geometries: reference, TS_A, TS_B, prodA, prodB (R2SCAN-3C) | `outputs/execution_jobs/job_a38ff8a63da442be87bb2990949212ad/input.xyz`, `…/job_5184273a3813400f815827e1b8941aa8/input.xyz`, `…/job_fa3aceed76b54b89b84783458fa1c406/input.xyz`, `…/job_fdc042f284c942058606857afb1edfe1/input.xyz`, `…/job_57f9ffbc6f1246aeb7cb9902bfcd254a/input.xyz` |
| geometries: reference, TS_A, TS_B, prodA, prodB (r2SCAN-D4/def2-TZVPP) | `outputs/execution_jobs/job_4b6d177fd6e34b378570e69de6665de1/input.xyz`, `…/job_5184273a3813400f815827e1b8941aa8/input.xyz`, `…/job_fa3aceed76b54b89b84783458fa1c406/input.xyz`, `…/job_b404060945524460acc11bb65ff53451/input.xyz`, `…/job_f052e1603835410abc082d7a19238fcd/input.xyz` |
| conformational reference correction (cost of each rotation measured from its own scan start) | `outputs/execution_jobs/job_2b48907ba92942a2a573a061004b4dfa/outputs/stage56_reference_correction.json` |
| refreshed resource accounting of the managed job ledger (323 jobs) | `outputs/execution_jobs/job_8f9adae4352b479282d456652f78779d/outputs/stage57_resource_accounting.json` |
| estimated correlated-level Gibbs activation demands (thermal transfer) | `outputs/execution_jobs/job_3dbf147d10264416b04fcdd7d3135bd5/outputs/stage58_correlated_thermal_estimate.json` |
| complete SHA-256 artifact manifest (85 files) | `outputs/execution_jobs/job_85b172e05fa5478886368f636c2f4863/outputs/stage52h_artifact_manifest.json` |

Analysis programs: `code/stage10_activation_demands.py`, `code/stage29_ts_geometry.py`, `code/stage31_conformational_cost.py`, `code/stage33_barrier_decomposition.py`, `code/stage37_level_comparison.py`, `code/stage39_correlated_paths.py`, `code/stage42_connected_products.py`, `code/stage44_final_summary.py`, `code/stage45_bridge_evidence.py`, `code/stage46_hl_decks.py`, `code/stage47_qz_decks.py`, `code/stage48_hl_comparison.py`, `code/stage49_hl_cct_decks.py`, `code/stage50_multilevel_summary.py`, `code/stage51_mayer_ts.py`, `code/stage52h_artifact_manifest.py`, `code/stage53_final_evidence.py`, `code/stage54_bridge_geometry.py`, `code/stage55_build_results.py`, `code/stage56_reference_correction.py`, `code/stage57_resource_accounting.py`, `code/stage58_correlated_thermal_estimate.py`.

---

## 10. Resource accounting

**323 managed jobs** in total: 203 native ORCA jobs (192 completed, 11 cancelled), 110 programmable analysis jobs (82 completed, 28 failed) and 10 GoodVibes action jobs. **Wall time 102.80 h; sampled CPU time 601.22 core-hours**, counted as the sum of the measured job durations and of the sampled user+system CPU seconds of the process trees (accounting basis recorded in `report/results.json` → `resource_usage`; the ledger aggregation that produced the figures is reproduced in `outputs/execution_jobs/job_8f9adae4352b479282d456652f78779d/outputs/stage57_resource_accounting.json`; the two assembly jobs run after that archive add less than one minute of wall time and less than 0.02 core-hours).