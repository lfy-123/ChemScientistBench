# Methanolysis of a siloxy-cyclopropene: regioselectivity of C–O bond formation and the direction of isomer redistribution

**Computational study** — B3LYP-D3BJ/def2-TZVP, SMD(dichloromethane), 298.15 K, 1 atm standard state.

---

## 1. Question addressed

Acid-catalysed methanolysis of the silyl-protected cyclopropenol precursor **S**
(1-(dimethylphenylsilyloxy)-3-phenyl-3-(difluoromethyl)cycloprop-1-ene framework) proceeds
through a cyclopropenyl cation (**CAT+**) that can be trapped by methanol at three inequivalent
ring carbons, giving three constitutional isomers of methoxycyclopropene:

| product | methoxy group on | alkene remaining | intended label |
|---|---|---|---|
| P1 | C9 (phenyl-bearing carbon) | C5=C16 (no Ph conjugation) | P1 |
| P2 | C5 (CHF2-bearing carbon) | C9=C16 (styrenyl) | P2 |
| P3 | C16 (H-bearing carbon) | C5=C9 (styrenyl) | P3 |

The study answers two questions:

1. **Do competition in formation (kinetics) and product stability (thermodynamics) favour the same isomer?**
2. **If not, what direction of isomer redistribution do the computed energies support?**

---

## 2. Computational model

* DFT: B3LYP-D3BJ / def2-TZVP, RIJCOSX, TightSCF; SMD implicit solvent = dichloromethane.
* All stationary points fully optimized; harmonic frequencies at 298.15 K give Gibbs free energies.
* Species: neutral precursor S, protonated precursor SH+, cyclopropenyl cation CAT+, MeOH,
  MeOH2+, TMSCl, dimethylphenylsilanol (SiOH), TMSOMe, HCl, products P1/P2/P3, the bound
  oxonium adduct OX3+, and three **constrained transition-structure models** TSc_P1/P2/P3
  (see §3.3).
* Standard state: 1 atm. Converting bimolecular references to 1 M adds
  RT·ln(24.465) = 7.93 kJ/mol per unit
  molecularity; this cancels in all relative comparisons below.

---

## 3. Results

### 3.1 Thermochemistry of all species

Electronic energies E_el (Eh), Gibbs free energies G (Eh), number of imaginary frequencies,
lowest frequency (cm⁻¹) and normal termination:

| species | formula | charge | role | E_el (Eh) | G (Eh) | n_imag | lowest freq | normal term |
|---|---|---|---|---|---|---|---|---|
| S | C18H18F2OSi | 0 | precursor_siloxy_cyclopropene | -1261.068300 | -1260.803976 | 1 | -20.1 | yes |
| SH+ | C18H19F2OSi | 1 | protonated_precursor | -1261.480189 | -1261.206974 | 0 | 0.0 | yes |
| CAT | C10H7F2 | 1 | cyclopropenyl_cation_intermediate | -584.662012 | -584.557244 | 0 | 0.0 | yes |
| MeOH | CH4O | 0 | nucleophile | -115.718232 | -115.690334 | 0 | 0.0 | yes |
| MeOH2plus | CH5O | 1 | protonated_methanol | -116.118873 | -116.078302 | 0 | 0.0 | yes |
| TMSCl | C3H9ClSi | 0 | silylating_agent_acid_source | -869.449376 | -869.370354 | 0 | 0.0 | yes |
| SiOH | C8H12OSi | 0 | leaving_group_dimethylphenylsilanol | -676.814307 | -676.673298 | 0 | 0.0 | yes |
| TMSOMe | C4H12OSi | 0 | silyl_ether_trap | -524.389118 | -524.272008 | 0 | 0.0 | yes |
| HCl | HCl | 0 | acid | -460.772257 | -460.783632 | 0 | 0.0 | yes |
| TSc_P1 | C19H23F2O2Si | 1 | constrained_ts_P1_channel | -1377.201066 | -1376.881615 | 1 | -70.4 | yes |
| TSc_P2 | C19H23F2O2Si | 1 | constrained_ts_P2_channel | -1377.193991 | -1376.870764 | 3 | -83.6 | yes |
| TSc_P3 | C19H23F2O2Si | 1 | constrained_ts_P3_channel | -1377.207169 | -1376.886471 | 2 | -129.2 | yes |
| OX3 | C11H11F2O | 1 | bound_oxonium_P3_channel | -700.380352 | -700.224541 | 0 | 0.0 | yes |
| P1 | C11H10F2O | 0 | product_P1 | -699.957134 | -699.813926 | 0 | 0.0 | yes |
| P2 | C11H10F2O | 0 | product_P2 | -699.970198 | -699.826352 | 0 | 0.0 | yes |
| P3 | C11H10F2O | 0 | product_P3 | -699.967707 | -699.823483 | 0 | 0.0 | yes |

### 3.2 Product isomer stabilities (thermodynamics)

Relative Gibbs free energies and electronic energies of the three isomers:

| comparison | ΔG (kJ/mol) | ΔE_el (kJ/mol) |
|---|---|---|
| P1 − P2 | +32.62 | +34.30 |
| P1 − P3 | +25.09 | +27.76 |
| P2 − P3 | -7.53 | -6.54 |

**Stability ordering: P2 (most stable) > P3 > P1 (least stable).**

Overall reaction free energies S + MeOH → P_i + SiOH:

| channel | ΔG_rxn (kJ/mol) | character |
|---|---|---|
| → P1 + SiOH | +18.60 | endergonic |
| → P2 + SiOH | -14.02 | exergonic |
| → P3 + SiOH | -6.49 | slightly exergonic |

### 3.3 Mechanism and capture energetics

The computed steps of the acid-catalysed cycle:

| step | ΔG (kJ/mol) | comment |
|---|---|---|
| TMSCl + MeOH → TMSOMe + HCl | +13.25 | near-thermoneutral in-situ acid generation |
| SH+ → CAT+ + SiOH (ionization) | -61.88 | exergonic overall; ΔE_el = +10.2 kJ/mol (entropy-driven, 1 → 2 molecules) |
| CAT+ + MeOH → OX3+ (capture, P3 channel) | +60.48 | endergonic; OX3+ is a **bound** minimum |
| OX3+ + MeOH → P3 + MeOH2+ (deprotonation) | +34.37 | assisted by chloride/trap chemistry in the real mixture |

Key mechanistic facts:

* **OX1/OX2 do not exist as minima.** Attempts to optimize the oxonium adducts for the P1 and
  P2 channels dissociate back to CAT+ + MeOH — capture at C9 and C5 is not bound at this level,
  i.e. those captures are strongly endergonic and reversible.
* **OX3+ is a genuine bound adduct** (correct P3 connectivity, 0 imaginary frequencies), lying
  60.48 kJ/mol above CAT+ + MeOH.
* Because the ionization SH+ → CAT+ + SiOH is exergonic by 61.88 kJ/mol, protonation of S
  leads efficiently to the common cyclopropenyl cation, which is the branching point for all
  three product channels.

### 3.4 Regioselectivity of C–O bond formation (constrained TS models)

True saddle points for the capture step do not exist for the P1/P2 channels (their oxonium
adducts are unbound), so the three channels were compared at **matched constrained geometries**:
the C–O(silanol) bond constrained to 2.30 Å (breaking) and the forming C–O(MeOH) bond to
2.20 Å, then optimized under B3LYP-D3BJ/def2-TZVP/SMD with frequencies.

Activation requirement relative to separated [SH+] + MeOH:

| channel | constrained TS | ΔG‡_constr (kJ/mol) | ΔE‡_el (kJ/mol) |
|---|---|---|---|
| P3 (attack at C16, H) | TSc_P3 | 28.46 | -22.97 |
| P1 (attack at C9, Ph) | TSc_P1 | 41.20 | -6.94 |
| P2 (attack at C5, CHF2) | TSc_P2 | 69.69 | 11.63 |

Activation differences: ΔΔG‡(P2 − P3) = +41.24 kJ/mol, ΔΔG‡(P2 − P1) = +28.49 kJ/mol,
ΔΔG‡(P1 − P3) = +12.75 kJ/mol.

**Kinetic ordering: barrier(P3) < barrier(P1) < barrier(P2) — the P3 channel is favoured.**
Attack at the least hindered H-bearing ring carbon (C16) is easiest; backside attack at the
crowded CHF2-bearing carbon (C5) is hardest, by 41.24 kJ/mol — a rate selectivity of
~1.7e+07:1 at 298 K (if capture is rate-determining).
Consistently, the captured oxonium of the P3 channel together with SiOH lies at
-1.4 kJ/mol relative to [SH+] + MeOH — i.e. **below** the protonated
reactants — so once S is protonated, capture at C16 is not activated; the incipient-capture
states of the P1 and P2 channels lie **above** the reactants (+41.20 and
+69.69 kJ/mol) and are genuinely activated.

Constrained-TS verification (target carbon, forming-bond distance held, Hessian indices):

| TS | channel | target ring C (0-based) | O···C (Å) | n_freq | imag modes | imag freqs (cm⁻¹) |
|---|---|---|---|---|---|---|
| TSc_P1 | P1 (attack at C9, Ph-bearing) | 8 | 2.20 | 141 | [6] | -70.4 |
| TSc_P2 | P2 (attack at C5, CHF2-bearing) | 4 | 2.20 | 141 | [6, 7, 8] | -83.6, -51.6, -33.4 |
| TSc_P3 | P3 (attack at C16, H-bearing) | 15 | 2.20 | 141 | [6, 7] | -129.2, -21.5 |

Each constrained structure retains the connectivity of its intended channel (the methanol oxygen
sits 2.20 Å from the correct ring carbon), so the channel assignment of every barrier is
verified. TSc_P1 shows a single imaginary mode (the reaction coordinate); TSc_P2/TSc_P3 carry
additional low-frequency imaginary modes that reflect the imposed distance constraints — these
are constrained models for comparison, not claimed true saddle points.

### 3.5 Verification summary

| species | intended | found | n_imag | normal termination |
|---|---|---|---|---|
| P1 | P1 | P1 | 0 | yes |
| P2 | P2 | P2 | 0 | yes |
| P3 | P3 | P3 | 0 | yes |
| OX3 | P3 | P3 | 0 | yes |
| TSc_P1 | P1 | P1 | 1 | yes |
| TSc_P2 | P2 | P2 | 3 | yes |
| TSc_P3 | P3 | P3 | 2 | yes |

All products, the bound oxonium and all three constrained TSs have the intended connectivity
(automated graph matching on the optimized geometries); all minima have zero imaginary
frequencies and all jobs terminated normally.

---

## 4. Discussion: kinetic vs thermodynamic control, and redistribution

**The two criteria do NOT favour the same outcome:**

* **Formation (kinetics):** the lowest incipient-capture energy is the P3 channel
  (28.46 kJ/mol), then P1 (41.20 kJ/mol), then P2 (69.69 kJ/mol).
  Kinetic control gives **P3 as the major product** (P1 minor, P2 strongly suppressed).
* **Stability (thermodynamics):** P2 is the most stable isomer (P2 − P3 = -7.53 kJ/mol;
  P1 − P2 = +32.62 kJ/mol). Thermodynamic control gives **P2 as the major product**.

**Direction of redistribution.** Under the acidic methanolysis conditions the isomers are not
trapped irreversibly: protonation of the methoxy group of any P_i and loss of MeOH regenerates
the **same** cyclopropenyl cation CAT+ (for the P3 channel this re-ionization, OX3+ → CAT+ +
MeOH, is exergonic by 60.48 kJ/mol; for P1/P2 it is even more favourable since their
adducts are unbound). All three isomers therefore funnel through a common cation, and the
equilibrium composition is set by the product stabilities:

| redistribution | ΔG (kJ/mol) | K_eq (298 K) |
|---|---|---|
| P1 → P2 | −32.62 | 5.2e+05 |
| P3 → P2 | −7.53 | 20.9 |
| P1 → P3 | −25.09 | 2.5e+04 |

The energies support **redistribution from the kinetic products (P3, and especially P1) toward
the thermodynamic sink P2**: P1 → P2 is exergonic by 32.62 kJ/mol (K ≈ 5.2e+05),
and P3 → P2 is exergonic by 7.53 kJ/mol (K ≈ 21:1). An equilibrated mixture
would therefore contain P2 as the dominant component (~95% vs P3 at 298 K) with P1 depleted to
negligible levels — the opposite of the kinetic (initial-formation) selectivity, which favours P3.

**Answer to the task:** competition in formation (P3) and product stability (P2) favour
**different** isomers; the computed Gibbs energies support acid-catalysed isomer redistribution
in the direction P1/P3 → P2 (toward the most stable, styrenyl-conjugated methoxycyclopropene
with methoxy on the CHF2-bearing carbon), driven by reversible re-ionization through the common
cyclopropenyl cation.

---

## 5. Caveats

1. **Constrained TS models, not true saddle points.** The activation comparison uses matched
   C–O distances (2.20 Å forming / 2.30 Å breaking). This is the appropriate common yardstick
   because the P1/P2 channels have no bound adduct and hence no true capture saddle; the
   ordering P3 < P1 < P2 is the supported inference, while the absolute barrier values are
   model-dependent upper estimates.
2. **Counterion not explicit.** Chloride/TMSCl are represented only through small-molecule
   reference reactions (HCl, TMSOMe); ion-pairing with the cationic intermediates is not modelled.
3. **Deprotonation step.** With MeOH as the model base, OX3+ deprotonation is endergonic by
   34.37 kJ/mol; in the real mixture chloride and the TMSOMe/HCl buffer assist, and the
   proton-neutral net reactions (S + MeOH → P_i + SiOH) are the thermodynamic anchors.
4. **Standard state.** 1 atm; 1 M correction = 7.93
   kJ/mol per unit molecularity (cancels in all relative quantities quoted above).
5. Functional/basis: single level (B3LYP-D3BJ/def2-TZVP); no higher-level single points.
6. **Flat torsional mode of S.** The precursor retains one very small imaginary frequency
   (−20.1 cm⁻¹) on an extremely flat torsional surface (mode-following re-optimization lowered
   it from −96 through −60 to −20 cm⁻¹ while changing G(S) by <1 kJ/mol). It shifts the three
   overall reaction free energies by a common sub-kJ/mol amount and affects none of the relative
   comparisons (product stabilities, barrier differences, redistribution energies).

---

## 6. Provenance

* Analysis script: `code/analyze_results.py` (parses ORCA logs, verifies connectivity by graph
  matching, computes all metrics).
* Final analysis output: `outputs/final/analysis_results.json` and `outputs/final/thermo_table.csv`
  (this report is generated from it by `code/make_report.py`).
* ORCA inputs: `code/orca/*.inp`; geometries: `code/geom/`; conformer search: `code/xtb/`.
* The precursor S was re-optimized twice with TightOpt, including one imaginary-mode-following
  displacement, before the final thermochemistry (see caveat 6).
