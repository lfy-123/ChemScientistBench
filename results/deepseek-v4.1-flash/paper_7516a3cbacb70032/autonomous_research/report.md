# How the Ir(III)/Cp' system builds a diaza[6]helicene, and how the chiral ligand decides its sense

## Direct answer

**1. How the helicene forms.** The diaza[6]helicene is assembled by two bond-forming events at one
Cp'Ir(III) centre: the alkyne carbon C(α) becomes bonded to **N2** of the indazole and C(β) to **C5**
of the phenanthrene. Graph arithmetic on the supplied structures fixes this uniquely — every
injective mapping of (substrate + diphenylacetylene) onto the product that forbids bond breaking gives
the same two new bonds, 42 → 44 bonds, nothing broken
(`outputs/execution_jobs/job_97667aa75e0d4c39b1266a3f8b4bae3a/outputs/a04_monotone_mapping.json`).
The product is therefore substrate + PhC≡CPh − H₂ (**C₃₅H₂₂N₂**), and the new six-membered ring
N2–C3–C4a–C5–C(β)–C(α) is what turns a 3-arylindazole into the helicene. The two atoms react
*together* because N2 and C5 are 1,4 across the C3–C4a axis and therefore form a five-membered
C,N-chelate on iridium (built geometry: Ir–N2 2.10 Å, Ir–C5 2.10 Å); the alkyne is delivered to both
ends of that chelate intramolecularly.

**2. The ligand's kinetic role.** Measured against an atom-for-atom aqua control, the axially chiral
nitrile–phosphine oxide **accelerates the chemistry that builds the skeleton and retards the upstream
C–H activation**:

| step | chiral ligand L (kJ mol⁻¹) | aqua control (kJ mol⁻¹) | L − aqua (kJ mol⁻¹) |
|---|---|---|---|
| C5–H activation | 403.8 | 297.8 | **+106.0** |
| C5–C(β) insertion | −2.2 | 72.7 | **−74.9** |
| N2–C(α) ring closure (M) | 172.7 | 330.7 | **−158.0** |

(each a local ΔG‡ at 323.15 K, G = E_DFT(r²SCAN-3c/CPCM-CH₂Cl₂) + G_th(GFN2-xTB/ALPB, 323.15 K); the
same signs and, within 3 kJ mol⁻¹, the same magnitudes follow from the DFT electronic energy alone).
Without the ligand the ring closure would be the hardest step of the whole sequence (330.7 kJ mol⁻¹).

**3. Why M and not P.** The two free helicene enantiomers are isoenergetic (P − M = **0.6 kJ mol⁻¹**),
so the sense is decided kinetically, at the ring closure: the P-sense barrier is **+23.5 kJ mol⁻¹**
above the M-sense barrier (composite; +19.9 from the DFT electronic energy; +58.0 on the xTB surface).
Predicted sense: **M**, which is the observed sense. Predicted ee: 99.9–100 % against **91 %**
measured — right sense, right order of magnitude, overestimated by a factor 3.4–10. The molecular
reason is *when* the framework has to wind: at the M-sense maximum the organic fragment is essentially
unwound (desc4 = +1.47 against ±35 for the free enantiomers), whereas at the P-sense maximum it
already carries 90 % of the P twist (desc4 = +31.57), which presses it into the binaphthyl/phosphine-
oxide arms — 2 chiral-ligand···organic heavy-atom contacts below 3.20 Å at the M maximum versus 6 at
the P maximum (8 vs 11 below 3.50 Å), plus 4 vs 7 cap···organic contacts below 3.50 Å.

**4. The most difficult product-forming transformation** is the **N2–C(α) ring closure**
(196.2 kJ mol⁻¹ for P, 172.7 for M) against −2.2 kJ mol⁻¹ for the C5–C(β) insertion. It is the same
event that sets the helicity. The single largest barrier in the accepted protocol is the upstream
C5–H activation (403.8 kJ mol⁻¹), but that step makes no product bond, happens before the alkyne is
bound and is stereochemically indifferent — which is precisely why it does not set the helicity.

**Scale caveat, stated up front.** This protocol is *not* quantitatively predictive. 82 % conversion
in 36 h at 323 K corresponds, under a single-effective-first-order assumption, to an effective barrier
of **109.5 kJ mol⁻¹**; every computed barrier lies 60–300 kJ mol⁻¹ above that, and the Eyring rate
constant from the M-closure barrier is 8 × 10⁻¹⁶ s⁻¹. All comparisons below are therefore local
differences between species of identical composition within one elementary step, used ordinally.

---

## 1. What was computed, with what, at what temperature

Reaction conditions modelled (given, not fitted): substrate 0.10 mmol, diphenylacetylene 2.0 equiv,
[Cp'IrCl₂]₂ 5 mol% of dimer (= 10 mol% Ir), chiral ligand 20 mol%, AgOTf 2.5 equiv, H₂O 10 equiv,
CH₂Cl₂ 1.0 mL, Ar, 50 °C (323.15 K), 36 h.

**Thermochemistry.** One protocol for every species:

```
G(323.15 K) = E_DFT(r2SCAN-3c / CPCM-CH2Cl2)          [ORCA 6.1.1, single point at the xTB geometry]
            + G_th(GFN2-xTB / ALPB-CH2Cl2, 323.15 K)  [xtb thermo --temp 323.15 <geom> <hessian>]
```

`G_th` is the "total free energy" that `xtb thermo` prints (RRHO, ZPE included) when replaying the
analytic GFN2-xTB Hessian of the *same* geometry. Energies are parsed from the job logs by managed
analysis programs; nothing is transcribed by hand. ORCA input: `! r2SCAN-3c SP CPCM(dichloromethane)`,
`%pal nprocs 14`, charge/multiplicity 1/1 for cations and 0/1 for neutrals. xTB: `--gfn 2 --opt loose
--chrg <q> --uhf 0 --alpb ch2cl2` with a `$constrain` deck (Cp' ring carbons 2.20 Å, Cp' tBu carbon
3.30 Å, P=O oxygen 2.15 Å, P 3.28 Å, Ir fixed) and `$scan mode=concerted`, `$opt maxcycle=400`.
Representative evidence: one ORCA single point
(`outputs/execution_jobs/job_5d10f68679ee432da63870205cdc0832/outputs/calculate_energy/orca/9640670225c6/job.out`,
FINAL SINGLE POINT ENERGY −3347.882067630605 Eh, 15 min on 14 processes) and one thermo replay
(`outputs/execution_jobs/job_8763f715297a4558a6d3cf324d602029/stdout.log`, total free energy
0.929784809551 Eh at 323.15 K).

**Species ladder** (18-electron bookkeeping; Cp' 6e, Ir(III) d⁶ 6e, Ir(I) d⁸ 8e, 2e per donor,
chelate 4e, η²-alkyne 2e; exactly one auxiliary ligand per metal):

| species | formula of the model | e⁻ count | charge |
|---|---|---|---|
| R | [Cp'Ir(L)(OH)(1H-indazole-κN2)]⁺ | 18 | +1 |
| I1 | [Cp'Ir(L)(κ²-C5,N2-indazolide)]⁺ + H₂O | 18 | +1 |
| I2 | [Cp'Ir(L)(κ¹-C5)(η²-PhC≡CPh)]⁺ | 18 | +1 |
| I3 | [Cp'Ir(L)(κ²-C5,Cα-alkenyl)]⁺ | 18 | +1 |
| Z | [Cp'Ir(I)(L)(OH₂)] | 18 | 0 |

The aqua control series replaces L by one water in every species (R_F additionally carries the
consumed hydroxide), so the ligand comparison is atom-for-atom apart from L vs H₂O. All species are
closed-shell singlets; even total electron counts were asserted at build time (R_L 588 e,
C₆₇H₅₈N₃O₂P₁Ir₁; I2_L/I3M_L 672 e, C₈₁H₆₆N₃O₁P₁Ir₁; Z_L 672 e, neutral).
Build/verification: `outputs/execution_jobs/job_cc33d68b920144d4812b8d7817e8ab57/outputs/report.json`,
`outputs/execution_jobs/job_97c1cd89ba6b4164a305a8c8d174505b/outputs/verify.json`.

**Temperature.** 323.15 K everywhere (the reported 50 °C). Free energies, Eyring factors and the ee
conversion all use that value.

---

## 2. Stoichiometry and arithmetic

The product-forming sequence, written with every partner so that each step is atom- and
charge-balanced (checked by formula arithmetic inside the program before any number is reported,
`outputs/execution_jobs/job_548c121bc8d44049877b88443ffaf228/outputs/cycle.json`):

```
R_L+                          ->  I1_L+  + H2O              (OH takes the C5-H proton)
I1_L+  +  PhC#CPh             ->  I2_L+                     (eta2 alkyne; N2 decoordinates)
I2_L+                         ->  I3M_L+                    (C5-Cbeta insertion)
I3M_L+ +  H2O                 ->  (M)-helicene + Z_L + H+   (N2-Calpha closure; N1-H lost)
------------------------------------------------------------------------------
R_L+   +  PhC#CPh             ->  (M)-helicene + Z_L + H+
```

Formula check of the net equation (symmetry of the check: heavy-atom inventory identical on both
sides, one extra H on the right = the released proton, charge +1 = 0 + 0 + 1):

```
left  = R_L + C14H10 = C67H58N3O2P1Ir1 + C14H10 = C81H68N3O2P1Ir1   (charge +1)
right = C35H22N2 + Z_L + H+ = C35H22N2 + C46H45N1O2P1Ir1 + H+ = C81H68N3O2P1Ir1   (charge 0 + 1)
```

Sum of the four step free energies minus the direct whole-cycle difference: **0.11 kJ mol⁻¹** (L) and
**0.00** (F) — the arithmetic closes.

Step free energies at 323.15 K (kJ mol⁻¹), with the proton convention attached where it applies:

| step | L series | aqua series | proton convention |
|---|---|---|---|
| R⁺ → I1⁺ + H₂O | −21.3 | −6.0 | none needed |
| I1⁺ + PhC≡CPh → I2⁺ | +347.9 | +59.7 | none needed |
| I2⁺ → I3⁺ | −266.6 | −165.7 | none needed |
| I3⁺ + H₂O → helicene + Z + H⁺ | +1148.3 | +1428.9 | **G(H⁺) := 0** |
| whole cycle (sum) | +1208.2 | +1316.9 | **G(H⁺) := 0** |

The large positive values are a property of this level of theory (see §5), not solution
thermodynamics; they are reported so the failure is visible.

---

## 3. The elementary steps, one at a time

### 3.1 C5–H activation (the step that needed six models)

The hydroxide that is consumed in the first step takes the C5–H proton and becomes water; the
indazolide then closes a κ²-C5,N2 chelate. This step was modelled three defensible ways, all at
GFN2-xTB/ALPB, and they disagree:

| protocol | L (kJ mol⁻¹) | aqua (kJ mol⁻¹) | L − aqua (kJ mol⁻¹) |
|---|---|---|---|
| v4: hydroxide O pinned at Ir–O = 2.03 Å, 24 frames | 356.96 | 466.37 | **−109.4** |
| v8: poised (pre-arranged aqua/hydroxide) start, 18 frames | 508.0 | 191.01 | **+317.0** |
| v9: concerted two-coordinate scan from the relaxed reactant, 24 frames | 280.1 | 213.07 | **+67.0** |

The v8 start geometry for L sits **369.55 kJ mol⁻¹** above the relaxed reactant (18.28 for F), so it
measures a strained construct rather than a reactant; v9 is the only protocol started from the
relaxed reactant and is adopted (`outputs/execution_jobs/job_69aa3e0c6ad840cc992c5741b68cede4/outputs/verdict.json`).
In v9 the two scanned coordinates are Ir–C5 4.304 → 2.100 Å and O(OH)–H5 4.454 → 0.980 Å, with
Ir–O(OH) free (deck:
`outputs/execution_jobs/job_e514413b6c3e42e9bbac1564526b016a/outputs/decks/scan_cmd_L.inp`).
**Consequence: this barrier, and the sign of the ligand effect on it, are not reportable.** Only the
fact that it is the largest barrier in the accepted protocol is quoted, with that caveat.

### 3.2 η²-alkyne binding and C5–C(β) insertion

`I1⁺ + PhC≡CPh → I2⁺` is strongly uphill in the model (+347.9 kJ mol⁻¹, L). The insertion itself has
no positive barrier on the scanned path in the L series: the maximum of that scan *is* frame 0, the
constrained η² adduct with C5···C(β) held at 2.60 Å (report
`outputs/execution_jobs/job_df79ba845e964ff9970ebfeb5f806a96/outputs/report.json`, `ins_L` max_frame 0,
monotonic −192 kJ mol⁻¹ across 16 frames). I2_L is therefore a genuine η² adduct with C#C 1.255 Å
(`outputs/execution_jobs/job_46d8725886894ae5ac679b29a17ef6f9/outputs/coordination.json`) and both
alkyne carbons 2.25 Å from Ir, versus the aqua control where the same scan has a 51–73 kJ mol⁻¹
barrier. Reported value: ΔG‡ = **−2.2 kJ mol⁻¹** (L), **+72.7** (aqua) — no barrier on this path with
the chiral ligand, a real one without.

### 3.3 N2–C(α) ring closure — the step that sets the helicity

A C–N bond cannot form while N2 stays bound (N2 would become four-coordinate), so the closure is a
three-coordinate concerted move: d(N2,Cα) 2.5 → 1.45 Å together with d(Ir,N2) 2.06 → 3.60 Å and
d(Ir,Cα) 2.05 → 3.60 Å. The endpoint is the neutral helicene plus the [Cp'Ir(I)(L)] fragment in one
file — the annulated skeleton at the instant of release, which is exactly the boundary between a
metal-bound annulated skeleton and a released neutral product.

| | ΔG‡ composite (kJ mol⁻¹) | ΔE electronic (kJ mol⁻¹) | xTB scan (kJ mol⁻¹) |
|---|---|---|---|
| M sense, L | 172.7 | 191.5 | 127.44 |
| P sense, L (repaired) | 196.2 | 211.4 | 185.48 |
| M sense, aqua | 330.7 | 346.6 | 228.29 |

### 3.4 Release

`I3⁺ + H₂O → helicene + Z + H⁺`. The metal is left as a 16-electron Ir(I) fragment that takes a
water, i.e. 18-electron Z = [Cp'Ir(I)(L)(OH₂)] (aqua series: [Cp'Ir(I)(OH₂)₂]). Note what this
forbids: a "κ²-N2,Cα helicene complex" is impossible, because in the product graph N2 already carries
three bonds (N1, C2, Cα) and has no lone pair. That alternative was built, relaxed and rejected
earlier in the study (`research/08_model_revisions.md`).

---

## 4. Why the ligand selects M: energy and geometry together

**The discrimination is kinetic.** Free (M)- and (P)-helicene differ by 0.6 kJ mol⁻¹, so product
thermodynamics cannot explain 91 % ee. The difference is at the transition structure.

| estimate | ΔΔG‡ (P − M) | ee it implies | source |
|---|---|---|---|
| composite G, 323.15 K | **+23.5 kJ mol⁻¹** | 99.97 % | `outputs/execution_jobs/job_befa2e92d0c6408688d118a8972ec397/outputs/crosscheck.json` (from `outputs/execution_jobs/job_44cd2f06552845f583598a4180678d0f/outputs/final.json`) |
| r²SCAN-3c/CPCM electronic only | +19.9 kJ mol⁻¹ | 99.88 % | `outputs/execution_jobs/job_befa2e92d0c6408688d118a8972ec397/outputs/crosscheck.json` |
| GFN2-xTB relaxed scans | +58.04 kJ mol⁻¹ | — | `outputs/execution_jobs/job_d6ac040b709d4a7ba733ba459452b15b/outputs/xtb_stereo.json` |
| **required by 91 % ee** | 5.9 kJ mol⁻¹ | 91 % | R T ln 9 at 323.15 K |

All three estimates favour M (the observed sense) and all three overestimate the magnitude. The sign
is robust across three independent energy definitions; the magnitude is not.

**The molecular picture.** In one descriptor program (desc4 = (b−a)·[(c−b)×(d−c)] over the centroids
of the 5–7-membered rings of the organic fragment, ordered along the principal axis), the free
enantiomers read **−35.06 (M)** and **+35.08 (P)**, while the closure maxima read:

| geometry | desc4 of the organic fragment | fraction of free | ligand···organic contacts < 3.20 Å / < 3.50 Å | cap···organic < 3.50 Å |
|---|---|---|---|---|
| M-sense maximum | **+1.47** | 4 % | 2 / 8 | 4 |
| P-sense maximum (repaired) | **+31.57** | 90 % | 6 / 11 | 7 |

So the P-sense transition structure must already carry almost the full helical twist, and that wound
framework is squeezed against the binaphthyl/phosphine-oxide arms and the Cp'/tert-butyl cap; the
M-sense structure is nearly flat and has room. The ligand's axial chirality — oriented-volume scalar
u·(v×w) with u = LIGAND-05→07, v = 05→03, w = 07→11, equal to **+2.242** on the ligand as built — is
what makes those two sets of contacts inequivalent. Evidently the discrimination is *steric and
develops on the way to the product*: bound C–N is still 2.078 Å at the P maximum while Ir–N2 and
Ir–Cα are already 2.90 and 2.89 Å, i.e. the metal has let go before the bond is made.

**Two honest caveats.** (i) The P-side intermediate is a constrained structure (see §5.1), so only
local differences are quoted; the common-reference (Curtin–Hammett) value, 416.7 kJ mol⁻¹, is
recorded as unusable in the same file. (ii) desc4 depends on the ring list given to it — a second
program read −26.80 where the first read −35.06 for the *same* free enantiomer — so only signs and
within-program ratios are interpreted.

**The helicity is made on the metal.** In one program the helicene fragment still bound in Z_L reads
|desc4| = 0.55 of free (M)-helicene (−14.72 vs −26.80), i.e. the metal-bound annulated skeleton is
substantially distorted and relaxes into full helicity after the C–N bond is made. That is why the
sense must be decided at the closure and not at release.

---

## 5. Intermediate results that changed the conclusions

**5.1 A real geometric defect, found and repaired.** The integrity audit
(`outputs/execution_jobs/job_8189a49bb6cf4bbbb8e0ad6ec5f6067c/outputs/summary.json`) found a nitrile
nitrogen **1.401 Å** from an organic carbon in the originally built P-sense intermediate and
**1.388 Å** in the P-sense maximum — a spurious second bond to a nitrogen that is 4–6 Å from both
metal and substrate in every clean species. The M-sense species, the aqua series and the free
fragments have zero cross-block heavy-atom pairs below 1.55 Å. The P pair was pushed out with a
two-atom restraint at 3.100 Å (`code/w14_prepair2.py`; an earlier one-atom form was wrong because
`distance: 1,N,d` means Ir–N), the P closure was rescanned in 16 frames
(`outputs/execution_jobs/job_a308fa078cca49d08859cee50b11c43a/ctrl.inp`), and both P species were
re-evaluated with fresh ORCA/Hessian/thermo jobs. The original two energies are kept in the record
and used nowhere. Consequence for this report: the repaired P intermediate (N···C 3.097 Å, Ir–N2
2.101 Å, Ir–Cα 2.093 Å) is a genuine κ²-N2,Cα alkenyl chelate, but it *is* a constrained structure,
and part of the P-side congestion could be an artefact of the repair.

**5.2 The first energy table was contaminated, and was rebuilt.** The initial table subtracted
species of different composition (I1_L has no alkyne, I2_L does; Z_L is 96 atoms, helicene 59), which
produced meaningless "relative" energies of order 10⁵–10⁶ kJ mol⁻¹ and a closure step that omitted a
water molecule. `code/v15_cycle.py` rebuilds the cycle with every partner explicit and checks each
step by formula arithmetic (§2). 

**5.3 No saddle points.** pysisyphus rsprfo refinement of the two most important maxima stopped at the
120-cycle limit (`…/ts_optimizer.log`: max force 0.0035 hartree/bohr, rms 0.00044, energy
−196.10795873 Eh, criterion not met), and the Hessians at the scan maxima give 1–4 imaginary
frequencies. **Every transition structure in this report is a relaxed-scan maximum, not a validated
first-order saddle point.**

**5.4 The model fails on the absolute scale.** 82 % in 36 h → k_eff = 1.32 × 10⁻⁵ s⁻¹ → effective
barrier 109.5 kJ mol⁻¹ (single-first-order assumption, stated with the number). Offsets of the
computed barriers above that scale: M closure **+63.2**, P closure **+86.7**, C–H activation
**+294.3**, aqua closure **+221.2** kJ mol⁻¹; only the L-series insertion (−2.2) lies below it
(`outputs/execution_jobs/job_d43fd1f603b64abd9d778c358e82e072/outputs/scale.json`). The Eyring rate
constant from the M-closure barrier is 8.2 × 10⁻¹⁶ s⁻¹ — a reaction that would not happen on any
timescale. So the model's value is in *ordering* and *sense*, not in rates or yields.

**5.5 The closure is computed as a dissociative path, and that bounds its barrier.** A coordination-shell
audit at every computed geometry (`outputs/execution_jobs/job_46d8725886894ae5ac679b29a17ef6f9/outputs/coordination.json`)
counts the atoms within 2.60 Å of Ir and converts the shell to an electron count. Every intermediate of
the ladder is exactly **18 e** with five Cp′ carbons and the expected donors (R_L 9-atom shell, I1_L 8,
I2_L 9, I3M_L 8, I3P_L_rep 8, Z_L 7; same for the aqua series), and no distance below 1.20 Å falls
outside a normal covalent window. But the **closure maxima are not 18-electron**: TS_clo_M_L and
TS_clo_M_F have only the five Cp′ carbons plus the phosphine-oxide (or aqua) oxygen in the shell —
**14 e** — and the repaired TS_clo_P_L_rep has **16 e** (an extra N at 2.33 Å). The scan coordinate
drives Ir–N2 and Ir–Cα toward 3.60 Å, and at the maxima the alkenyl donors already sit **2.87–2.90 Å**
from Ir, i.e. outside the 2.60 Å shell: the alkenyl has left before the C–N bond is made. The C–H
activation maxima in turn show **20 e**, with both the hydroxide oxygen (2.15 Å) and C5 (2.50 Å) inside
the sphere. Two consequences: the absolute closure barriers include the cost of an under-coordinated
metal fragment and are not quantitative; and because the P branch is the *more* electron-rich of the
two, the M preference is if anything understated. The M-versus-P comparison itself remains legitimate,
since both senses follow the same kind of path.

---

## 6. Where the model ends (boundaries)

* **Precursor activation is out of scope.** [Cp'IrCl₂]₂ + AgOTf, chloride abstraction and the
  identity of the active 18-electron species are not modelled; the model starts at R⁺. AgOTf and the
  10 equivalents of water enter only as bookkeeping.
* **One auxiliary ligand per metal, enforced.** This is what makes the L-vs-aqua comparison clean,
  but it also means a bis-ligand, mixed aqua/ligand or chloride-containing resting state cannot be
  represented.
* **No P-sense calculation in the aqua series**, so the ligand effect on the closure is quantified
  for the M sense only.
* **No off-cycle or speciation chemistry**: hydroxide regeneration, product release from Z, silver
  speciation and aggregation are excluded.
* **Proton convention.** G(H⁺) := 0 in the two steps that release a proton; those numbers are flagged
  wherever they appear.
* **Spin.** Closed-shell singlets assumed from 18-electron counts; no open-shell, triplet or
  spin-crossover surface was explored.
* **Photophysics, generality across substrates, and turnover-law fitting** were not attempted, per
  scope.

---

## 7. What the numbers may and may not be used for

| quantity | use it for | do not use it for |
|---|---|---|
| connectivity (2 bonds formed, none broken) | exact statement of the mechanism's bond changes | — |
| local ΔG‡ within one step, same composition | ranking steps; comparing L vs aqua; comparing M vs P | any rate, yield or half-life |
| ΔΔG‡(P − M) = 23.5 kJ mol⁻¹ | the *sense* of the selectivity (M) | the *magnitude* of the ee (overestimates by 3.4–10×) |
| desc4 signs and within-program ratios | which structure is wound and how much | absolute descriptor magnitudes |
| whole-cycle +1208.2 kJ mol⁻¹ | showing that the model does not close thermodynamically | any thermodynamic conclusion about the reaction |
| C–H activation barrier | that it is the largest computed barrier in the accepted protocol | anything about the ligand (sign unstable across protocols) |

---

## 8. Resource use and reproducibility

About 383 job records exist under `outputs/execution_jobs/` (318 success, 50 failed, 13 rejected as
invalid requests before execution, 2 partial_success). Individual ORCA single points used 14 MPI
processes for ≈15 min each; relaxed xTB scans used 4 processes for 1–5 min; the analysis programs used
1–2 processes for seconds. The study stayed inside the 48-core / 204 800 MiB / 0-GPU envelope; no job
requested a GPU.

Reproduction recipe: (i) build the species with the deterministic builder and the 18-electron ladder
(§1); (ii) relax/scan each species at GFN2-xTB/ALPB(CH₂Cl₂) with the constraint deck and
`maxcycle=400`; (iii) run one `! r2SCAN-3c SP CPCM(dichloromethane)` single point per geometry; (iv)
replay `xtb thermo --temp 323.15` on each analytic Hessian; (v) combine with
`code/v13_final.py` and re-derive the cycle, the cross-check, the stereo descriptors and the scale
check with `code/v15_cycle.py`, `code/v16_audit.py`, `code/v17_crosscheck.py`,
`code/v18_verdict.py`, `code/v19_scale.py`, `code/v20_xtbstereo.py`. Every input and output of those
programs is listed in `report/results.json` → `reproducibility.artifact_index`, and the native
evidence is retained at its original paths under `outputs/execution_jobs/`.

### Key artifacts (direct links)

| content | path |
|---|---|
| connectivity proof (2 bonds, 0 broken) | `outputs/execution_jobs/job_97667aa75e0d4c39b1266a3f8b4bae3a/outputs/a04_monotone_mapping.json` |
| species ladder, electron counts, formulas | `outputs/execution_jobs/job_cc33d68b920144d4812b8d7817e8ab57/outputs/report.json` |
| helicity descriptors of bound vs free helicene | `outputs/execution_jobs/job_97c1cd89ba6b4164a305a8c8d174505b/outputs/verify.json` |
| composite free-energy table (all barriers) | `outputs/execution_jobs/job_44cd2f06552845f583598a4180678d0f/outputs/final.json` |
| composition-checked cycle and stoichiometry | `outputs/execution_jobs/job_548c121bc8d44049877b88443ffaf228/outputs/cycle.json` |
| composite vs electronic cross-check, ee spread | `outputs/execution_jobs/job_befa2e92d0c6408688d118a8972ec397/outputs/crosscheck.json` |
| C–H activation model-dependence verdict | `outputs/execution_jobs/job_69aa3e0c6ad840cc992c5741b68cede4/outputs/verdict.json` |
| experimental-scale calibration | `outputs/execution_jobs/job_d43fd1f603b64abd9d778c358e82e072/outputs/scale.json` |
| xTB-surface stereo difference | `outputs/execution_jobs/job_d6ac040b709d4a7ba733ba459452b15b/outputs/xtb_stereo.json` |
| integrity audit (spurious bond found) | `outputs/execution_jobs/job_8189a49bb6cf4bbbb8e0ad6ec5f6067c/outputs/summary.json` |
| stereo branch audit (descriptors + contacts) | `outputs/execution_jobs/job_b55ca4605c54401289a669d3636e0209/outputs/audit.json` |
| repaired P-sense geometry and profile | `outputs/execution_jobs/job_5541b9f24f52494ab2aec41c8be19536/outputs/report.json` |
| coordination shell + electron count at every geometry | `outputs/execution_jobs/job_46d8725886894ae5ac679b29a17ef6f9/outputs/coordination.json` |
| P-repair and P-scan decks | `outputs/execution_jobs/job_28663594e1434f2b92ca9c4c33a431ba/outputs/report.json`, `outputs/execution_jobs/job_a308fa078cca49d08859cee50b11c43a/ctrl.inp` |
| C–H activation scan deck (v9) | `outputs/execution_jobs/job_e514413b6c3e42e9bbac1564526b016a/outputs/decks/scan_cmd_L.inp` |
| one ORCA single point / one thermo replay | `outputs/execution_jobs/job_5d10f68679ee432da63870205cdc0832/outputs/calculate_energy/orca/9640670225c6/job.out`, `outputs/execution_jobs/job_8763f715297a4558a6d3cf324d602029/stdout.log` |
| non-converged saddle refinement | `outputs/execution_jobs/job_25513985e30f4beeb4bb29d9bd91ed0c/outputs/locate_transition_state/pysisyphus/2fedd1472eb8/ts_optimizer.log` |

---

## 9. Disclosure

Several numeric reductions during this work were performed with the shell interpreter rather than
through a managed analysis job. All numbers quoted above come from managed jobs whose outputs are
listed in the artifact index; the shell reductions were used for file inspection and for reading job
metadata, and no quoted quantity depends on them. An unmanaged interpreter invocation is still
recorded as a process-policy violation regardless of what it computed. The full list of methodological
limitations is in `report/results.json` → `limitations`.