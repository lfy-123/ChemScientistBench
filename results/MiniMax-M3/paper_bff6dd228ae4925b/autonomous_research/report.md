# Charge-separation destinations in the Pd(II) coordination cages C_P and C_T

**Scientific question.** Which ligand or metal charge-separation destinations are energetically plausible in
cages C_P = cis-[Pd2(P)2(F)2]4+ and C_T = cis-[Pd2(T)2(F)2]4+, under explicit physical references, and how
robust are their relative driving tendencies to the supplied inputs and to the remaining model uncertainty?

**Answer in one paragraph.** Under the declared Rehm–Weller references the *only* thermodynamically plausible
internal destinations are the two fluorenone ligands F of each cage: ΔG_PET_model(P*→F) = **−0.707 eV** in C_P and
ΔG_PET_model(T*→F) = **−1.090 eV** in C_T. Both metal channels are strongly uphill
(P*→Pd = **+3.027 eV**, T*→Pd = **+2.554 eV**) and remain uphill for every reference construction, every model
level and every Coulomb convention tested (worst case +1.656 eV). The metal channel fails twice over: the
thermodynamic balance is unfavourable, *and* the electronic-structure model does not expose a distinct
metal-centred reduced state in either cage — the added electron goes to the F ligands, the SCF stability analysis
reports a stable wavefunction, and a 90° broken-symmetry MO-rotation probe returns to the F-centred solution in
C_P and to a *higher* F-centred solution in C_T. The donor role of P and T and the acceptor role of F are intrinsic
to the free ligands (phenothiazine 10-N/ring-S, triarylamine N, fluorenone carbonyl) and survive aggregation; the
cage creates no new acceptor. Structurally, both cages close with square-planar PdN4 nodes and eight Pd–N
contacts of 2.05 Å, but C_P is a strained assembly (F bridges stretched 6.7–8.3 %, pyridyl lone pairs up to 72°
off the Pd acceptor axis) whereas C_T accommodates all four bridges within 0.07–1.00 %. A **negative result** is
reported as well: the computed free ligands do *not* reproduce the supplied donor-strength ordering.

---

## 1. Definitions, inputs and their provenance

### 1.1 The shared energy balance

All four channels are evaluated with one equation:

```
DeltaG_PET_model(D* -> A) = e [ E_ox(D) - E_red(A) ] - E_00(D) - E_C
```

evaluated numerically as `E_ox − E_red − E_00 − E_C`, in **eV per electron-transfer event**. The sign convention
is: a negative ΔG means the charge-separated state D⁺···A⁻ lies *below* the state that still carries the
excitation on the donor. `E_C` is a positive Coulomb stabilization term and is **subtracted**.

`E_C = 0.04 eV` is used, the supplied common-reference approximation for a ≈10 Å donor–acceptor separation in
acetonitrile. It is a *model input*, not a prediction of this work. As a convention bracket the balance was also
evaluated with `E_C = 0.00` and `E_C = 0.10 eV`; these shift every channel by at most 0.06 eV (+0.040 eV for
`E_C = 0.00`, −0.060 eV for `E_C = 0.10`) and change no sign.

Sharing the equation does **not** make the donor excitation energies or the two cages' electrochemical inputs
interchangeable. A common Fc/Fc⁺ electrode reference does not remove solvent or molecular-model differences
(Section 7).

### 1.2 Supplied physical inputs (used unchanged)

| Input | C_P | C_T | Conditions |
|---|---|---|---|
| E_ox (donor) | +0.47 V | +0.34 V | vs Fc/Fc⁺; C_P in **acetonitrile**, C_T in **DMSO** |
| E_red (F-associated) | −1.60 V | −1.49 V | vs Fc/Fc⁺; same solvents as above |
| E_00 (free donor) | 2.737 eV (453.0 nm) | 2.880 eV (430.5 nm) | peak-normalized digitization of the absorption/emission intersection; P in acetonitrile, T in DMSO |
| E_00 envelope | 2.681–2.855 eV | 2.869–2.890 eV | digitization/normalization sensitivity; **not** experimental confidence intervals and **not** total model-error bounds |

Source: `data/system.json` (read-only; not modified). Identity notes carried through the whole analysis: the
optical P sample and the C_P electrochemistry concern the **N-hexyl** analogue of P, while the defined and computed
P is N-methyl; T has the specified identity; explicit counterions and crystal solvent are not components of the
systems.

No total error bar is invented anywhere in this report. Only (i) the supplied envelopes, (ii) algebraic
sensitivities, (iii) exact sign-flip thresholds and (iv) the spread over reference constructions and model levels
are reported.

### 1.3 Model levels

* **xTB 6.7.1**, GFN2, ALPB acetonitrile — geometry optimisation and single points (`--molden`) at charges
  +4/+3/+5, UHF multiplicities 1/2/2.
* **ORCA 6.1.1**, r2SCAN-3c, SMD acetonitrile, TightSCF, FMOPop, `%maxcore 2000`, `%pal ncpu 8`,
  fragment-resolved Mulliken and Loewdin populations with fragments ordered **Pd2, L1, L2, F1, F2**; plus
  `STAB` stability analysis and a `%scf Rotate {MO1, MO2, Angle}` broken-symmetry probe restarted with `MOREAD`.

Both levels are used on the *same* xTB-optimised cage geometries, so the +3/+5 single points are vertical
(constant-geometry) ionization and electron-attachment terms.

---

## 2. Structural accommodation (reported separately from the thermodynamics)

The four ditopic bridges cannot all adopt their natural donor–donor spans, and the two cages absorb the mismatch
differently by tilting the two PdN4 planes.

Ensemble protocol: RDKit ETKDGv3, 160 embedded / 30 kept conformers, MMFF94, prune RMS 0.4 Å, seed 20261204.
The donor–donor span is conformer-dependent: the kept ensembles span **P 18.3244–19.1096 Å (16 conformers)**,
**T 16.3706–22.9259 Å (30 conformers)** and **F 13.6130–14.3838 Å (10 conformers)**; the spans quoted per bridge
below are those of the specific conformer the fit selected.

| Quantity | C_P | C_T |
|---|---|---|
| Pd···Pd separation | 16.7 Å | 15.1 Å |
| Pd–N distances | 2.05 Å (8 per cage) | 2.05 Å (8 per cage) |
| Tilt of the two PdN4 planes | 99° | 120° |
| N···N chord range over the 16 sites | 15.207–18.530 Å | 13.750–16.846 Å |
| Bridge strain, P or T bridges | 1.58 %, 0.14 % (P: 18.3244 Å natural span) | 0.50 %, 0.60 % (T: 16.3706 Å natural span) |
| Bridge strain, F bridges | **6.65 %, 8.28 %** (14.2585 Å natural span) | 0.07 %, 1.00 % (14.0243 Å / 13.6130 Å natural spans) |
| Pyridyl lone-pair misalignment at Pd | **39.0–72.0°** | 16.6–28.8° |
| Total assembly score (Å) | **5.902** | **1.050** |

Objective: Σ_bridges |natural span − chord| + PdN·(1 − cos(min lone-pair pointing angle)).

*Reading.* C_P is the strained assembly: the short F bridges must be stretched by several percent and the P
pyridyl lone pairs point far off the Pd acceptor axis. C_T accommodates all four bridges essentially
unstrained. The span mismatch is therefore absorbed by the **geometry**, not by breaking the bridges.

*Link to electrochemistry (a correlation, not a computed cause).* C_P is the strained assembly **and** C_P has the
more positive supplied oxidation potential (+0.47 V vs +0.34 V). No strain energy was computed, so this is a
correlation in the supplied data only.

---

## 3. Ground-state electronic behaviour and the internal destination of charge

### 3.1 Neutral cage: donor HOMO, F LUMO

| C_P (ORCA r2SCAN-3c/SMD-MeCN) | C_T |
|---|---|
| HOMO −4.887 eV: **91.1 % P1**, 8.8 % P2, 0.0 % Pd2 | HOMO −4.5134 eV: **73.8 % T2**, 26.2 % T1, 0.0 % Pd2 |
| LUMO −3.5758 eV: **97.5 % F1**, 2.2 % F2, 0.2 % Pd2 | LUMO −3.5811 eV: **88.3 % F2**, 11.6 % F1, 0.1 % Pd2 |
| Kohn–Sham gap 1.3112 eV (xTB: 0.5937 eV) | Kohn–Sham gap 0.9323 eV (xTB: 0.3734 eV) |

The cage HOMO is donor-centred and the cage LUMO is F-centred in both cages: **F is the intrinsic acceptor of the
assembled cage**, and P/T are the intrinsic donors.

### 3.2 Where the added or removed electron actually goes

| State | C_P fragment spins (Pd2, L1, L2, F1, F2) | C_T fragment spins (Pd2, T1, T2, F1, F2) |
|---|---|---|
| +3 (reduced, doublet) | 0.0041, 0.0013, 0.0016, **0.5576**, **0.4354** | 0.0001, 0.0009, 0.0012, **0.3818**, **0.6159** |
| +5 (oxidized, doublet) | −0.0012, **0.5218**, **0.4800**, −0.0007, 0.0001 | −0.0006, **0.4943**, **0.5062**, 0.0000, 0.0001 |

In the reduced cage the α SOMO is an **F-centred antibonding combination** of the two F ligands (C_P: 55.5 % F1 +
43.6 % F2 at −3.2546 eV; C_T: 38.1 % F1 + 61.4 % F2 at −3.2211 eV), and the Pd2 fragment carries essentially no
spin. In the oxidized cage the hole sits on the two donor fragments.

xTB/GFN2 agrees on the *location* (the F ligands take −0.83 e in C_P and −0.90 e in C_T on reduction) but gives
the Pd2 fragment a visibly larger share of the added electron (about **0.04 e** in both cages) than ORCA's Mulliken
spin (0.004 e in C_P, 0.0001 e in C_T), and its ionization energies are roughly twice the ORCA ones
(C_P 10.098 vs 5.025 eV; C_T 9.729 vs 4.619 eV). The two levels are therefore reported **separately** and are
never averaged.

### 3.3 Is there a metal-accepting state at all? — four probes, all negative

1. **SCF stability analysis** (`STAB`) on the +3 cages: *"The stability analysis shows that the wavefunction is
   stable"* in **both** cages, with strictly positive eigenvalues — C_P 0.01250157 / 0.01373779 Eh, C_T 0.02184499 /
   0.02394517 Eh. The F-centred solution is a local minimum with no electronic instability towards a metal-centred
   solution.
2. **90° broken-symmetry MO-rotation probe** (cage LUMO rotated against the lowest strongly Pd-localised virtual,
   `MOREAD` restart, full SCF) in **C_P**: the rotated guess falls back onto the plain F-centred solution,
   Δ = +4.67×10⁻⁷ Eh (+1.27×10⁻⁵ eV), fragment spins 0.0040 / 0.5577 / 0.4355.
3. The same probe in **C_T** converges to a *different but still F-centred* solution lying **0.10519 eV ABOVE** the
   plain +3 state, with Pd2 spin −0.0010. It does not find a lower metal-centred solution either — a genuine
   negative result in the favourable direction.
4. **Pd-character inventory** of the virtual orbitals: the strongly Pd-localised virtuals
   (C_P MO 446 at +0.2231 eV, 101.4 % Pd2; C_T MO 584 at +0.1306 eV, 101.9 % Pd2) lie **3.478 eV** and **3.352 eV**
   above the α SOMO, while among the 15 (C_P) and 13 (C_T) virtuals lying within ≈1 eV of the reduced-cage SOMO the
   largest Pd character is **30.3 %** (C_P MO 410) and **29.4 %** (C_T MO 543); the lowest virtual above a 10 % Pd
   threshold is MO 410 in C_P (30.3 %) and MO 542 in C_T (24.5 %).

**Consequence.** No distinct metal-centred reduced state is exposed by the electronic-structure model. The
metal-accepting reduction reference used in the balance is therefore an **extrapolation of the frontier
structure**, not a computed reduced-state energy. A constrained ("metal-locked") calculation was not performed, so
the claim is that the model exposes no metal-centred solution that is lower in energy or reachable by rotation.

### 3.4 Chemical origin of the donor and acceptor behaviour (free ligands)

Free-ligand single points at one common RDKit-embedded geometry per ligand (vertical terms):

| Species | ORCA Mulliken spin carriers | xTB charge response |
|---|---|---|
| P⁺ | 10-position N 0.3117, ring S 0.2032, C 0.1325 | Δq(S) = +0.194 e; Δq(N10) = +0.054 e |
| T⁺ | triarylamine N 0.3237, C 0.1806 | Δq(N) = +0.051 e |
| F⁻ | 9-position C 0.2308, carbonyl O 0.2025, C 0.2019 | Δq(O) = −0.143 e |

Oxidation of P removes the electron from the **phenothiazine chromophore**; oxidation of T from the **triarylamine
nitrogen**; reduction of F is a **fluorenone ketyl-type reduction** on the carbonyl carbon/oxygen region. The cage
creates no new acceptor that the free fluorenone does not already have.

### 3.5 Aggregation: how much does building the cage change the redox energetics?

Same model level, cage vertical IE minus free-ligand vertical IE:

| | free IE (ORCA) | cage IE (ORCA) | difference |
|---|---|---|---|
| P / C_P | 4.8646 eV | 5.0245 eV | **+0.160 eV** |
| T / C_T | 4.8716 eV | 4.6192 eV | **−0.252 eV** |
| F electron attachment | 3.0046 eV (xTB 7.7494) | 3.4152 eV C_P, 3.4005 eV C_T (xTB 8.7366, 8.6297) | ≈ +0.4 eV |

*Caveat:* the free ligand and the cage are compared at **different fixed geometries**, so this is an indication, not
a decomposition. Its value is that it shows aggregation shifts the donor ionization by a few tenths of an eV — so
the mixed-data balance is not dominated by the aggregation error.

### 3.6 Negative result: the free ligands do not reproduce the supplied donor ordering

| | free vertical IE |
|---|---|
| P (ORCA / xTB) | 4.8646 eV / 9.9838 eV |
| T (ORCA / xTB) | 4.8716 eV / 9.9362 eV |

P and T differ by **< 0.01 eV** (ORCA) and **< 0.05 eV** (xTB), whereas the supplied cage oxidation potentials differ
by 0.13 V with T as the easier donor. The free ligands therefore **do not** reproduce the supplied ordering. The
supplied potentials must be used as given, and this computation must **not** be used to argue about the 0.13 V
difference — which is in any case solvent-confounded (MeCN for C_P, DMSO for C_T).

---

## 4. The metal-accepting reference: three explicit constructions

For the metal channel the task requires a *computed and explicitly justified effective reduction reference*,
distinguished from the supplied F-associated experimental potential. Three constructions were built, each with one
constant offset per cage (C_P −4.5545 V, C_T −4.2792 V at the ORCA level) between the supplied cage oxidation
potential and the model vertical ionization energy:

| Construction | Definition | C_P | C_T | Applies to the metal channel? |
|---|---|---|---|---|
| **A — state** | model cage electron affinity mapped onto the experimental scale with the single offset | −7.9697 V | −7.6797 V | **No** — the state the model actually exposes as the reduced cage is *F-centred*, so this reference inherits F character and is reported as an upper bound |
| **B — orbital** | Koopmans-level reduction reference of the lowest virtual with ≥30 % Pd character (MO 446 / MO 584), mapped through the model HOMO and the supplied E_ox | −4.5748 V | −4.2360 V | Yes, but inherits the full model orbital-gap error |
| **D — relative** | the **supplied experimental F-associated reduction potential** shifted by the *model* F→Pd frontier energy difference (3.7336 / 3.6437 eV) | **−5.3336 V** | **−5.1337 V** | **Yes — primary reference** |

**Why D is primary.** The same Koopmans-level construction applied to the *known* F acceptor misses the supplied
experimental F potential by **+0.7588 V** (C_P: −0.8412 V computed vs −1.60 V supplied) and **+0.8977 V**
(C_T: −0.5923 V vs −1.49 V). Construction B therefore carries an ≈0.8–0.9 V model error and cannot be used alone;
construction D anchors the metal reference on the experimentally known F acceptor and transfers only a *model
energy difference* between the two frontier states.

---

## 5. Results: the four channels

| Channel | Cage | E_ox (V) | E_red (V) | E_00 (eV) | E_C (eV) | **ΔG_PET (eV)** | ΔG over the E_00 envelope | Sign stable? |
|---|---|---|---|---|---|---|---|---|
| P*→F | C_P | +0.47 | −1.60 (supplied, F) | 2.737 | 0.04 | **−0.707** | −0.825 … −0.651 | yes |
| P*→Pd | C_P | +0.47 | −5.3336 (computed, D) | 2.737 | 0.04 | **+3.027** | +2.909 … +3.083 | no (uphill) |
| T*→F | C_T | +0.34 | −1.49 (supplied, F) | 2.880 | 0.04 | **−1.090** | −1.100 … −1.079 | yes |
| T*→Pd | C_T | +0.34 | −5.1337 (computed, D) | 2.880 | 0.04 | **+2.554** | +2.544 … +2.565 | no (uphill) |

All values in eV per electron-transfer event; negative ΔG = charge-separated state below the donor-excited state.

**Reference-construction and model-level spread of the metal channels** (six variants each):

| Variant | P*→Pd (eV) | T*→Pd (eV) |
|---|---|---|
| D (primary, ORCA) | +3.027 | +2.554 |
| D (xTB) | +3.027 | +2.554 |
| B (ORCA and xTB) | +2.268 | +1.656 |
| A (ORCA) | +5.663 | +5.100 |
| A (xTB) | +16.058 | +15.439 |

The metal channel is uphill under **every** construction and model level; the most favourable value anywhere is
+1.656 eV.

**Formal derived internal-destination quantities.** With ΔG_PET = E_CT − E_00, the balance assigns cage-centred
charge-transfer transition energies of **2.030 eV (C_P)** and **1.790 eV (C_T)** to creating the D⁺···F⁻ state.
These are formal consequences of the mixed-data balance, **not computed spectra**; they sit above the computed
Kohn–Sham cage gaps (1.311 and 0.932 eV) and below the free-donor E_00, and the three numbers refer to different
objects and reference definitions.

---

## 6. Robustness

### 6.1 Sensitivities (algebraic, not error bars)

Each input enters the shared balance with unit magnitude:
∂ΔG/∂E_ox = +1 eV/V, ∂ΔG/∂E_red = −1 eV/V, ∂ΔG/∂E_00 = −1 eV/eV, ∂ΔG/∂E_C = −1 eV/eV.
A 0.10 V error on either potential or a 0.10 eV error on E_00 moves ΔG by 0.10 eV.

### 6.2 Exact sign-flip thresholds

| Channel | E_red at ΔG = 0 | Reference used | Required shift to flip the sign |
|---|---|---|---|
| P*→F | −2.307 V | −1.60 V (supplied) | **−0.707 V** |
| T*→F | −2.580 V | −1.49 V (supplied) | **−1.090 V** |
| P*→Pd | −2.307 V | −5.3336 V (computed D) | +3.027 V |
| T*→Pd | −2.580 V | −5.1337 V (computed D) | +2.554 V |

The supplied E_00 envelopes are 0.174 eV wide (P) and 0.021 eV wide (T), i.e. the whole envelope moves the driving
tendency by 0.174 eV (P) and 0.021 eV (T) — **4×** and **52×** smaller than the shifts that would flip the
corresponding F channel. The metal channels would need shifts of +3.03 V and +2.55 V, i.e. they are not marginal.

### 6.3 Coulomb convention

`E_C = 0.00 / 0.04 / 0.10 eV` moves every channel by at most 0.06 eV (+0.040 eV at `E_C = 0.00`, −0.060 eV at
`E_C = 0.10`); no sign changes. (For the F channels the same convention change applied with the
*model-computed* reduction reference instead of the supplied experimental one changes ΔG from −0.707 to +5.663 eV in
C_P and from −1.090 to +5.100 eV in C_T — this quantifies the model-versus-experiment consistency of the supplied
electrochemistry and is **not** an independent prediction of the F channel.)

### 6.4 What the robustness statement does *not* cover

Nominal conclusions within the mixed-data model (the numbers above) are separated from robustness to the unresolved
solvent, free-ligand/cage, substituent and redox-state approximations (Section 7). The sign of the F channels is
robust to the *supplied ranges*; it is not a claim of an absolute solution free energy.

### 6.5 Structural and thermodynamic findings are separate, and the two cages are not a controlled comparison

The structural-accommodation result (Section 2) and the thermodynamic result (Section 5) are reported separately
because they rest on different evidence. They are nevertheless **conditional on the declared physical definitions
and on data compatibility**: the optical energies are free-donor values applied to intact cages, and the two cages'
electrochemical inputs come from two different solvents. A common electrode reference and a shared equation do not
make the donor excitation energies or the two cages' electrochemical inputs interchangeable. In particular the two
cages differ in their supplied redox window (E_ox − E_red = 2.07 V for C_P, 1.83 V for C_T) *and* in their free-donor
E_00 (2.737 vs 2.880 eV), which is why the two F-channel driving tendencies differ by 0.38 eV; that difference is a
difference between two different molecules measured in two different solvents, not a controlled comparison of P
against T. The C_P-is-more-strained-while-also-having-the-more-positive-oxidation-potential correlation noted in
Section 2 is a correlation in the supplied data; no strain energy was computed.

---

## 7. Limitations and unresolved approximations

1. **Solvent mismatch.** The C_T potentials were measured in DMSO and the C_P potentials in acetonitrile, so the
   two cages' E_ox − E_red differences mix solvents and are not directly comparable; a common Fc/Fc⁺ reference does
   not remove this.
2. **Free-ligand → cage transfer of E_00.** The supplied optical energies are free-donor values, while the computed
   cage Kohn–Sham gaps are much smaller (1.311 / 0.932 eV against free-donor E_00 of 2.737 / 2.880 eV).
   Aggregation strongly modifies the electronic structure, so E_00 for the intact cage is only a proxy for the
   excited state of the cage.
3. **N-hexyl → N-methyl substitution for P.** The optical P sample and the C_P electrochemistry concern the
   N-hexyl analogue.
4. **Constant-offset redox calibration.** The model oxidation cycle is mapped onto the experimental scale with one
   offset per cage; a different assumption about model–experiment differences would move the computed
   metal-accepting reference and therefore the metal-channel driving tendency.
5. **The metal reference is an extrapolation.** Constructions A, B and D differ by more than 3 V for C_P and more
   than 3.4 V for C_T. This spread is the dominant uncertainty of the metal channel and is *not* a statistical
   error bar.
6. **Model-level difference.** xTB and ORCA agree on the site of the added electron but differ in the share reaching
   Pd2 and in the size of the redox cycle; the levels are reported separately and never averaged.
7. **E_C convention.** Only the supplied common-reference approximation (0.04 eV) is available; 0.00–0.10 eV was
   used as a bracket and no independent Coulomb term was computed.
8. **Vertical, fixed-geometry terms.** No reorganization, counterion or crystal-solvent contribution is included;
   free ligands and cages are compared at different fixed geometries.
9. **Structural conclusion** rests on a geometric fit with an explicit objective and conformer ensembles, not on a
   computed strain energy.
10. **No kinetic quantity** was computed or estimated — transfer rates, branching fractions, recombination lifetimes
    and assembly kinetics are out of scope.
11. **Untested:** the absolute cage charge-transfer transition energy, and the existence of a metal-centred
    accepting state under a constrained calculation.
12. **No total error bar** is assigned anywhere. The E_00 envelopes are digitization/normalization sensitivities,
    not experimental confidence intervals and not total model-error bounds.

---

## 8. Evidence classification

**Calculated observations.** Cage geometries, Pd–N and Pd···Pd distances, bridge-span strains and lone-pair
pointing angles; ORCA fragment charges and spin populations of the +3/+4/+5 cages; frontier-orbital fragment
populations and the Pd-character inventory of the virtual orbitals; ORCA SCF stability verdicts and
broken-symmetry probe energies; xTB GFN2/ALPB total energies, gaps and fragment charge sums; all ΔG_PET values,
their E_00 envelopes, sensitivities and thresholds; the free-ligand vertical redox terms and spin/charge
localisations; the aggregation differences.

**Interpretations.** F is the intrinsic acceptor of both assembled cages; the metal channel is not thermodynamically
plausible because the metal-accepting frontier state lies far above the F-accepting one; C_P is the more strained
assembly; the donor role of P/T and the acceptor role of F are intrinsic to the free ligands.

**Untested hypotheses.** That a metal-centred reduced state exists at all in these Pd(II) cages (a constrained
metal-locked calculation was not performed); the absolute cage charge-transfer transition energy; any kinetic
quantity.

---

## 9. Execution record and resource use

All scientific work was performed as managed jobs (no unmanaged interpreter invocation). **73 jobs**:
62 successful (37 native-software, 22 programmable-analysis, 3 predefined-action), **10 failed**, **1 rejected as
an invalid request**.

* Summed job duration **23 657 s ≈ 6.57 h**; summed user CPU **166 567 s**; summed system CPU **8 015 s**.
* Largest single peak process-group RSS **202.5 GiB** (the C_T stability analysis; its peak *guest* memory was
  29.2 GiB against a 32 768 MiB limit); largest peak guest memory 29.2 GiB.
* Per-job limits used: ORCA production jobs 8 cores / 12 288–32 768 MiB; xTB jobs 8 cores / ≤32 768 MiB; analysis
  jobs 2–4 cores / 4 096 MiB. All requests and all simultaneous reservations stayed inside the 48-core /
  204 800 MiB task envelope; no request was reduced.

### Preserved failed attempts

| Job | Failure | Cause |
|---|---|---|
| job_024ecbe5 | invalid_request | the RDKit 3-D generator Action requires bond information (SMILES/SDF/PDB); replaced by a managed RDKit embedding program |
| job_d17581cf | failed | cage assembly v1: array shape mismatch in the rotation step (`size 4 is different from 3`) |
| job_031b9599 | failed | cage assembly v2: tuple keys not JSON-encodable |
| job_05629fbe | failed | ligand diagnostics v1: no reference neighbour for the donor N |
| job_7742c7a8 | failed | ORCA evidence v2: closed-shell orbital table not parsed |
| job_bc6f5d48 | failed | state-input generator v1: wrong expected Pd virtual index (447 vs 446) |
| job_65a1f4bf, job_b2bd2e39 | failed | first ORCA broken-symmetry decks: the `%scf Rotate` block needed its own `end` (`Unrecognized symbol in SCF block … Last token : %`) |
| job_435d78c8 | failed | ORCA evidence v3: undeclared input name |
| job_3718e591 | failed | free-ligand generator v2: undeclared output name |
| job_43bb1ab6 | failed | free-ligand generator v1: aromaticity assumption about the phenothiazine 10-N |

All error logs are preserved under `outputs/execution_jobs/<job_id>/stderr.log` and are listed in
`reproducibility.artifact_index`. Every failure was fixed in a later submission, and the results reported here come
from those fixed versions (final balance: `job_e5905362`; final consolidation: `job_99cbe839`; earlier versions
`job_e2cf4b0a`, `job_ff9e67ee`, `job_65f45c1b`, `job_a5456cf5`, `job_bb38b1c4` are retained and differ only in
wording or in intermediate content).

---

## 10. Artifact map

| Content | Path |
|---|---|
| Supplied input (unmodified) | `data/system.json` |
| Cage assembly program / report | `code/cage_assembly.py` → `outputs/execution_jobs/job_dc9d6eba0cce4d9db7f6f2c44a776862/outputs/cage_assembly_report.json` |
| Cage geometries | `…/job_36b07113…/xtbopt.xyz` (C_P), `…/job_18fbd9ee…/xtbopt.xyz` (C_T) |
| ORCA inputs | `…/job_d4c24c55…/outputs/orca_C_*.inp`, `…/job_d0a33ea4…/outputs/orca_C_*_stab.inp`, `…_pdst.inp` |
| ORCA logs (cage states) | `…/job_a9a87279…`, `…/job_da6d8e3e…`, `…/job_fc740816…`, `…/job_650b7386…`, `…/job_5032902d…`, `…/job_b9ffa2d1…/stdout.log` |
| ORCA logs (probes) | `…/job_cfe6f6fe…`, `…/job_6bbaf55c…`, `…/job_1be9bb38…`, `…/job_946729df…/stdout.log` |
| Extracted cage evidence | `…/job_75416101fc52443ab253ad59b263049f/outputs/orca_evidence.json` |
| xTB cage logs and charges | `…/job_b9462f56…`, `…/job_6c81f002…`, `…/job_447281f8…`, `…/job_2791028a…`, `…/job_5692c05f…`, `…/job_71e7baa3…/stdout.log` and `/charges` |
| Free-ligand manifest and ORCA decks | `…/job_a3dd819b…/outputs/free_ligand_manifest.json`, `orca_free_*.inp` |
| Free-ligand ORCA / xTB logs | `…/job_88b66f77…`, `…/job_e29f97f2…`, `…/job_969191c3…`, `…/job_8c1157e9…`, `…/job_37487481…`, `…/job_9e42bf71…/stdout.log`; xTB `…/job_3a37df08…`, `…/job_e18ba444…`, `…/job_2b4a345b…`, `…/job_ec73954d…`, `…/job_50ed505b…`, `…/job_6c876825…/charges` |
| Free-ligand evidence | `…/job_c1a8114a94d44289ad2eec64f28d0ed3/outputs/free_ligand_evidence.json` |
| Energy balance (final) | `…/job_e5905362a37641ff836b57d8c245138c/outputs/pet_energy_balance.json`, `…_table.csv`, `structural_accommodation.json` |
| Consolidated analysis (final) | `…/job_99cbe839b6d644faa51f4a69a7b8f12a/outputs/final_analysis.json`, `…_table.csv` |
| Machine-readable submission | `report/results.json` |
| Analysis programs | `code/pet_energy_balance.py`, `code/final_analysis.py`, `code/extract_orca_evidence.py`, `code/extract_free_ligand_evidence.py`, `code/make_orca_inputs.py`, `code/make_orca_state_inputs.py`, `code/make_free_ligand_inputs.py`, `code/ligand_diagnostics.py` |

Atom indices quoted for the free ligands refer to the RDKit atom order of the embedded geometry and are recorded
in `free_ligand_manifest.json`; cage fragments are ordered Pd2, L1, L2, F1, F2 throughout.
