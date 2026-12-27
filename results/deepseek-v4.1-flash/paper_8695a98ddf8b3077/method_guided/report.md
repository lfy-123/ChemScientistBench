# Reconciling the emission of 5-methoxyflavone in solution and in poly(vinyl alcohol) films

## 1. The question and the short answer

The supplied observations are: negligible fluorescence in 1,4-dioxane, tetrahydrofuran,
acetonitrile and dimethyl sulfoxide; appreciable fluorescence in ethanol and ethylene
glycol; emission that grows as water is added to tetrahydrofuran and then falls at 98%
water; an emission that is stable from pH 4.5 to 11 and collapses below pH 3.3 in
ethanol/water 2:98; a film cast from pH 6.2 solution that emits near 420 nm; more acidic
films with a new band near 500 nm and a weaker 420 nm band; and polymer solutions that
emit near 460 nm.

The molecular account that emerges from the calculations is this. **Neutral
5-methoxyflavone has a dark n→π\* state as its lowest singlet, built on the in-plane
lone pair of the carbonyl oxygen, with the bright π→π\* state 0.42–0.61 eV above it.** The
molecule absorbs into both, but after relaxation the dark state has a minimum 0.36 eV below
the bright one and radiates with an oscillator strength of ~10⁻⁶. In an aprotic solvent
nothing changes that: seven continuum dielectrics from dioxane to water leave the ordering
and the character untouched. **What changes it is hydrogen bonding to the carbonyl oxygen.**
One water raises the dark minimum relative to the bright one (gap 0.36 → 0.11 eV) and lifts
the population-weighted oscillator strength by two to four orders of magnitude. Two waters
do not reverse that: the relaxed two-water model has three minima — dark n→π\*, a bright
π→π\* in the desolvated region only 0.025 eV above it, and a solvated bright π→π\* 0.16 eV
above it — and its population-weighted oscillator strength is comparable to or larger than
the one-water value. **Protonation of the same oxygen** produces a hydroxyflavylium-type
cation that is itself bright and whose emission is red-shifted by 0.40–0.64 eV depending on
which neutral bright minimum is used as the reference, a range that brackets the 0.47 eV
implied by the observed 420 → 500 nm change — a consistent assignment for the new band in
the acidic films.

A methodological finding belongs in the short answer because it bounds every number above.
Every excited-state optimization in this study ran under **equilibrium** LR-CPCM (ORCA
switches to it for analytic excited-state gradients) and every fresh single point under
**non-equilibrium** LR-CPCM. At identical coordinates the bright-state energies differ by
0.11–0.15 eV between the two, while the dark-state energies differ by only 0.003–0.015 eV.
That is the size of the bright/dark gaps themselves, so all bright-state results below are
reported as an interval across the two protocols rather than as single numbers.

Three parts of the observation set are *not* explained. The fall of emission at 98% water
is not reproduced: the one- and two-water clusters become more emissive, not less, and
something outside the cluster model — aggregation, a full hydration shell, or a
non-radiative channel — must be responsible. The collapse of emission below pH 3.3 in
water-rich solution is not reproduced either, because the computed cation is bright. And
the 460 nm polymer-solution versus 420 nm film difference was not modelled at all. All
three are stated as open.

## 2. What was computed, and why those models

The identity was fixed before any quantum chemistry. Two candidate SMILES were built and
distinguished by graph distance: in 5-methoxyflavone the methoxy-bearing ring carbon is
two bonds from C4 and three from the ring oxygen O1. The first build happened to be the
8-methoxy isomer (three bonds from C4, two from O1); it was rejected by that test and
replaced, and the discarded ORCA run is excluded from everything below
(`outputs/execution_jobs/job_f838ec558063473192dc4a13c8f07d31/outputs/models2/build_identity.json`).

Six models were then built, each with a specific job in the argument:

| model | composition | what it tests |
|---|---|---|
| **M0_bare** | C₁₆H₁₂O₃ | the reference neutral chromophore with no local interaction |
| **M1w_O4** | + 1 H₂O donating to the carbonyl O | whether a single hydrogen bond changes the balance |
| **M1w_OMe** | + 1 H₂O at the methoxy O (control) | whether the effect is site-specific |
| **M2w_O4** | + 2 H₂O at the carbonyl | whether more hydration crosses a threshold |
| **M3_cation** | [C₁₆H₁₃O₃]⁺, O4 protonated | the acidic species |
| **M3_cation_1w** | the same cation + 1 H₂O | whether a water spectator changes it |

Waters were placed by a Fibonacci-sphere search restricted to the carbonyl hemisphere with
staged contact thresholds and a planarity filter, so every starting cluster is hydrogen
bonded rather than clashing. All structures were then optimized, and the geometry audit in
§5 confirms where each water actually ended up.

The computational route was followed as authorized: neutral bare and water-associated
ground states under a matched continuum (§3), vertical low states with physical character
(§3–4), the hydrated bright and dark branches plus the bare comparison (§4–5), the
protonated model and its relaxed optical state (§6), then integration (§7). Two further
checks were added after the route: a search of the two-water bright surface in the region
where the carbonyl loses its hydrogen bond (which found a third minimum), and a
protocol and desolvation audit of every stationary point (§5, §8).

## 3. Method

ORCA 6.1.1, native jobs. CAM-B3LYP/def2-SVP with the def2/J auxiliary basis, RIJCOSX,
D3BJ dispersion, TightSCF (TolE 1e-8), in a CPCM continuum. Vertical spectra used TDA
(the ORCA 6 default) with ten roots and natural transition orbitals. Geometry
optimizations used TolRMSG 1e-5, TolMaxG 3e-5, TolRMSD 1.2e-4, TolMaxD 3e-4; excited-state
optimizations additionally used NRoots 6 with IRoot 1 or 2 and FOLLOWIROOT.

State character was **not** assumed. Every assignment is derived from Loewdin reduced
orbital populations: a state is n→π\* when the donor MO puts more than 5% of its weight on
the carbonyl-O in-plane pₓ+p_y components and more than three times the p_z weight, while
the acceptor carries more than 15% carbon p_z. Otherwise it is π→π\*. All numbers quoted
below come from those parsers; the flat digest of every cited quantity for the first stage,
with units, conditions and definitions, is
`outputs/execution_jobs/job_23cd15215af9439f99c0e1fc32daa24c/outputs/analysis/report_digest.json`.

Two additions belong to the later stage and use the same machinery. First, every
excited-state minimum was re-typed at its own geometry by a separate single point with ten
roots and populations printed, because an optimization prints populations only for its
first geometry; that is how the two-water states are assigned in §5. Second, the wells were
combined into a normalised population-weighted radiative balance at 298.15 K, ⟨f⟩ = Σ w_i f_i
with w_i ∝ exp(−E_i/kT) from the adiabatic totals E(SCF)+DE(CIS), and R = (Σ_bright w f)/
(w_dark f_dark). ⟨f⟩ is the thermally weighted oscillator strength of the lowest excited
state; neither ⟨f⟩ nor R is a rate or a quantum yield.

One consequence of running these calculations had to be tracked down and is reported in §5:
an excited-state *optimization* and a *single point* do not evaluate the continuum the same
way. ORCA prints `LR-CPCM (equilibrium)` inside an optimization, because analytic excited-
state gradients require equilibrium dielectric conditions, and `LR-CPCM (non-equilibrium)`
for a vertical single point. The program that detects and quantifies this is
`code/protocol_balance.py`; the output is
`outputs/execution_jobs/job_732654679de04864852ab435d77b9860/outputs/analysis/protocol_balance.json`.

## 4. The neutral molecule: a dark lowest state that a dielectric cannot move

Seven continuum solvents were run at the bare S0 geometry
(`.../job_6ce577a6417f494cad4a54dae46309ec/outputs/analysis4/absorption_vs_emission.csv`):

| solvent | S1 (n→π\*) | f | S2 (π→π\*) | f | S2−S1 |
|---|---|---|---|---|---|
| 1,4-dioxane | 3.943 eV / 314 nm | 6.1e-5 | 4.556 eV / 272 nm | 0.542 | 0.613 eV |
| tetrahydrofuran | 4.041 / 307 | 1.1e-4 | 4.518 / 274 | 0.521 | 0.477 |
| acetonitrile | 4.078 / 304 | 1.3e-4 | 4.510 / 275 | 0.495 | 0.432 |
| dimethyl sulfoxide | 4.080 / 304 | 1.4e-4 | 4.500 / 276 | 0.518 | 0.420 |
| ethanol | 4.074 / 304 | 1.3e-4 | 4.510 / 275 | 0.502 | 0.436 |
| 1,2-ethanediol | 4.079 / 304 | 1.4e-4 | 4.499 / 276 | 0.523 | 0.420 |
| water | 4.084 / 304 | 1.3e-4 | 4.509 / 275 | 0.491 | 0.425 |

The whole S1 range across these media is 0.14 eV and the S2 range 0.06 eV. S1 is dark and
n→π\* everywhere; S2 is bright and π→π\* everywhere. **A bulk-polarity explanation of the
aprotic/protic contrast is therefore excluded.** The population analysis makes the
character assignment concrete: the S1 donor MO carries 56.1% of its Loewdin weight on
carbonyl-O pₓ+p_y and 0.0% on p_z, while the S2 donor carries 0.1%
(`.../analysis4/state_character.csv`).

## 5. Relaxed excited states: three wells, and a solvation-protocol caveat that turned out to matter

The decisive quantity is not the vertical gap but the relationship between the *relaxed*
minima and their oscillator strengths. For the bare molecule and the one-water cluster both
branches were relaxed from the same S0 geometry. For the two-water cluster the bright
branch A was relaxed from S0, the dark branch from a frame reached by a failed first
attempt (typed in advance, then followed as the lowest root), and a third minimum was found
by accident: an S2 relaxation started *from the dark minimum* lost the requested root and
followed the bright state into the desolvated region, and re-converging that structure
under TightOpt gave a second bright minimum **B** (all criteria met, RMS gradient 1.3×10⁻⁶).
Every minimum's electronic character was checked at its own geometry by a separate
ten-root single point, because an optimization prints Loewdin populations only for its
first geometry.

**A protocol difference has to be stated before any number is used.** Every
excited-state *optimization* prints `LR-CPCM (equilibrium)` — ORCA switches to equilibrium
dielectric conditions when analytic excited-state gradients are requested. Every fresh
*single point* prints `LR-CPCM (non-equilibrium)`. At identical frozen coordinates the two
differ by **0.115 eV** for the two-water bright A state, **0.139 eV** for bright B,
**0.120 eV** for the one-water bright state and **0.147 eV** for the bare bright state, but
only **0.003–0.015 eV** for the dark n→π\* states
(`.../job_732654679de04864852ab435d77b9860/outputs/analysis/protocol_balance.json`). Each
shift compares the *same* state in the two protocols; for the bare bright state that means
root 2 at the single point against root 1 in the optimizer, because the dark state drops
below it there, and the `protocol_shift_ev` field stored in that file (which always reads
the last S1 block) gives −0.054 eV instead. That
is the size of the gaps being discussed, so both protocols are reported below.
Equilibrium solvation is the correct choice for a relaxed excited-state energy;
non-equilibrium is the correct choice for a vertical transition out of a frozen solvent
shell. A real emission is neither exactly, so the truth lies between the two columns.

The relaxed minima themselves (in-optimizer, equilibrium protocol):

| model | state | emission | f | E(SCF)+DE(CIS) relative |
|---|---|---|---|---|
| **M0 bare** | dark n→π\* | 3.491 eV / 355 nm | 1.2e-6 | 0 (lower) |
| | bright π→π\* | 3.903 / 318 | 0.934 | +0.360 eV |
| **M1w_O4** | dark n→π\* | 3.420 / 363 | 4.0e-6 | 0 (lower) |
| | bright π→π\* | 3.824 / 324 | 0.846 | +0.113 eV |
| **M2w_O4** | dark n→π\* | 3.573 / 347 | 2.7e-3 | 0 (lower) |
| | bright π→π\* **B** | 3.791 / 327 | 0.903 | **+0.025 eV** |
| | bright π→π\* A | 3.726 / 333 | 0.770 | +0.160 eV |
| **M3_cation** | bright π→π\* | 3.323 / 373 | 0.657 | — (single bright state) |
| **M3_cation_1w** | bright π→π\* | 3.183 / 390 | 0.401 | — |

Two things in that table are new relative to a simple two-well picture. First, the
two-water dark and bright-B minima are **nearly degenerate, 0.025 eV apart**, and B is
0.135 eV below A. Second, both of the two lowest two-water minima are *desolvated*: bright
B has one water at O···O4 = 4.21 Å and the dark minimum at 3.96 Å, while bright A holds
both waters on the carbonyl (2.68 and 2.71 Å). The region of the surface where the carbonyl
loses its hydrogen bond carries both a dark and a bright minimum.

The population-weighted oscillator strength is where this becomes interpretable:

| model | ⟨f⟩ equilibrium | ⟨f⟩ non-equilibrium |
|---|---|---|
| M0 bare | 1.6×10⁻⁶ | 1.1×10⁻⁶ |
| M1w_O4 | 6.9×10⁻³ | 1.1×10⁻⁴ |
| M2w_O4, bright A only | 2.6×10⁻³ | 1.6×10⁻³ |
| M2w_O4, bright A and B | **0.17** | 2.7×10⁻³ |
| M3_cation | 0.66 (its single bright emitter, not a Boltzmann average) | — |

⟨f⟩ = Σ w_i f_i at 298.15 K from the adiabatic totals, with the oscillator strengths taken
from the vertical (non-equilibrium) single points, because those are the emission
strengths. The cation has one bright minimum, so its entry is simply that emitter's f. The conclusions that survive the protocol band are:

* **No water: no emissive channel.** ⟨f⟩ is 10⁻⁶ under both protocols. This is the aprotic
  result and it is robust.
* **One water switches emission on.** ⟨f⟩ rises by two to four orders of magnitude
  (1.1×10⁻⁴ to 6.9×10⁻³); the bright well holds only 1.2% of the population under the
  equilibrium protocol (0.02% under the non-equilibrium one) but its oscillator strength is
  1.7–2.1×10⁵ times the dark state's, i.e. five orders of magnitude. The *magnitude* depends on
  protocol; the *order of magnitude change* does not.
* **Two waters do not switch it off.** Once bright B is included, ⟨f⟩ is 10⁻³ to 0.17 —
  comparable to or above the one-water value. The observed fall of emission at 98% water is
  therefore **not** reproduced by this cluster series.

So the earlier picture of a clean maximum at one water was an artefact of not having found
bright B. What the calculations actually support is monotone in hydration number
(1e-6 → 1e-4…1e-2 → 1e-3…0.2 across the two protocols), with the 98%-water decrease left
as an open observation that a one- and two-water cluster cannot address.

**What the two-water result does establish** is a mechanism rather than a trend: the bright
π→π\* state can relax into the same desolvated carbonyl region as the dark state, and when
it does it is essentially isoenergetic with it and radiates with f ≈ 0.9. The dark/bright
competition in a hydrated environment is therefore not fixed by the vertical ordering; it
is decided by which of two structurally distinct bright minima (solvated A, desolvated B)
is reached, and by whether the dark state retains its hydrogen bond.

The structures corroborate the state assignments and, importantly, show that **a converged
excited-state optimization does not imply emission, and convergence does not identify the
state**
(`.../job_7b2533bc238249a2bffd8af2db10ea1e/outputs/analysis/structure_table_v2.json`;
two-water values from `.../job_b8d2cf06d5134fb5bc5b573ebb739c5d/outputs/analysis/structure_table_three.json`):

| | C4=O4 | C5–OMe (aryl-O) | OMe···O4 (peri) | phenyl twist |
|---|---|---|---|---|
| M0 S0 | 1.224 Å | 1.338 | 2.697 | 5.6° |
| M0 dark min | **1.302** | **1.345** | **2.503** | 4.5° |
| M0 bright min | 1.251 | **1.324** | 2.689 | 1.8° |
| M1w dark min | 1.305 | 1.345 | 2.509 | 2.1° |
| M1w bright min | 1.267 | 1.318 | 2.681 | 3.5° |
| M2w S0 | 1.239 | 1.334 | 2.672 | 0.5° |
| M2w dark min | **1.309** | **1.345** | **2.499** | 5.8° |
| M2w bright min A | 1.278 | 1.310 | 2.675 | 0.7° |
| M2w bright min B | 1.269 | 1.319 | 2.666 | 2.4° |

The dark n→π\* minima lengthen the carbonyl and the methoxy aryl-O bond and pull the peri
methoxy oxygen 0.19 Å closer to the carbonyl; the bright π→π\* minima shorten the aryl-O
bond and leave the peri contact essentially at its ground-state value. Both bright minima
are in that family, B sitting between A and the dark structure on every metric — consistent
with B being reached by a partial dark-like distortion of the carbonyl environment while the
electronic state stays π→π\*.

The two-water dark relaxation also changes the hydration of the carbonyl
(`.../job_6a112337549347ed9800f30de6d3ba1d/outputs/analysis/water_hbond_minima.json`).
At bright A both waters hydrogen-bond to O4 (O···O4 = 2.68 and 2.71 Å, H···O4 = 1.70 and
1.74 Å). At the dark minimum one water stays (2.77 Å / 1.89 Å) and the other leaves the
first shell (O···O4 = 3.96 Å, H···O4 = 3.36 Å) and hydrogen bonds to the retained water
(O···O = 2.74 Å). The one-water dark minimum shows the smaller version: H···O4 stretches
from 1.78 Å in S0 to 2.28 Å. **The dark n→π\* state prefers a less solvated carbonyl**, and
so does the desolvated bright minimum B. At B the expelled water sits at O···O4 = 4.21 Å
(H···O4 = 3.50 Å) and hydrogen bonds to the water that stayed (O···O = 2.67 Å, shorter than
at the dark minimum), which itself remains on the carbonyl at O···O4 = 2.60 Å — the
tightest carbonyl contact anywhere in the set. All four two-water geometries (S0 and the
three minima) are measured by the same program, so every distance in this paragraph comes
from one stored table
(`.../job_5f48136700164f0f81667e1ae63a856d/outputs/analysis/water_three_min.json`).

That caveat can be made quantitative without relaxing anything
(`.../job_4871f1f860eb4e9ea56d6e431248c045/outputs/analysis/desolvation_test.json`).
Holding the 37-atom dark geometry fixed and putting one water rigidly back into a free
first-shell site on the carbonyl (O···O4 = 2.75 Å, H···O4 = 1.84 Å, 2.91 Å clearance) raises
the dark state by **0.096 eV** and lowers the bright state by **0.091 eV**, narrowing the
vertical bright−dark gap from 0.600 to 0.412 eV. The added hydrogen bond accounts for about
**0.19 eV** of gap closure — larger than the 0.025 eV dark/B separation itself. So the
near-degeneracy in the two-water model is a property of the *desolvated* cluster, and a full
solvent shell that can replace the broken hydrogen bond would move both minima back up
together. The direction is clear; the residual ordering is not.

The relaxations also reveal a *dynamical* feature that the vertical calculation does not:
following the one-water dark branch changes the leading configuration label from
67a→71a to 69a→71a as MO ordering shifts, and the reorganization energy of that state is
0.86 eV, the largest in the set. The Loewdin populations at the minimum still give 69%
carbonyl-O in-plane weight and no p_z, so it is still n→π\* — the relabelling is an orbital
ordering effect, not a state change. This is exactly the "track state identity, a change of
root is not a trajectory" caution from the route, and it is why populations rather than
promotion labels were used as the character criterion.

## 6. The acidic species

O4 protonation gives the hydroxyflavylium-type cation: C4–O4 lengthens from 1.224 Å in the
neutral molecule to **1.299 Å** and the proton sits covalently on O4 at **0.989 Å**, with
no bridging hydrogen to the nearest other oxygen (2.56–2.66 Å;
`.../job_767e928de99743f8948f829187d7fa7c/outputs/analysis/proton_inventory.json`).

Its first singlet is a bright π→π\* state at **3.873 eV / 320 nm, f = 0.565**, i.e. 0.53 eV
below the neutral's bright π→π\* absorption (S2 at 4.404 eV with one water). The comparison
with the neutral's *S1* would give 0.42 eV, but there S1 is the dark n→π\* state, so that
difference mixes two different transitions. It stays bright: the
relaxed S1 minimum is at **3.323 eV / 373 nm, f = 0.657**, with the proton still on O4
(O4–H 0.972 Å, C4–O4 1.336 Å). The dioxane/ethanol/water series (3.874 / 3.871 / 3.873 eV)
is as insensitive as the neutral, so the cation's brightness is intrinsic rather than
solvent-driven.

The assignment of the new band is made on the **shift**, not on the absolute position. The
computed protonation-induced red shift of the emission maximum is 0.501 eV for the bare
cation and 0.641 eV for the water-containing cation, against 0.472 eV for the observed
420 → 500 nm change. Those are the same size. The absolute computed numbers, by contrast,
sit 0.77–0.87 eV above the corresponding observed band (0.843 eV for the cation against
500 nm; 0.774–0.872 eV for the neutral minima against 420 nm). The offset is systematic and
shared by the neutral and the cation, which is why it largely cancels in the difference and
prevents the absolute numbers from being used to "predict" 500 nm.

The reference matters less than it might: if the two-water bright minima are used as the
neutral anchor instead of the one-water one, the shift becomes 0.468 eV (from bright B) or
0.403 eV (from bright A), and with the water-containing cation 0.608 or 0.543 eV. The whole
set therefore spans **0.40–0.64 eV**, and the observed 0.472 eV falls inside it without any
choice of reference being singled out.

Two qualifications. The cation relaxations were run under the same equilibrium LR-CPCM as
every other optimization, and their fresh vertical single points were not computed, so the
0.501/0.641 eV shifts carry the same 0.11–0.15 eV bright-state protocol uncertainty as the
neutral numbers; the comparison with 0.472 eV is therefore a consistency check at the
±0.1 eV level, not a precise match. Second, the relaxed cation stays bright (f = 0.66), so
protonation does not provide a dark species that could explain the emission loss below
pH 3.3 (§7).

## 7. Integration: what explains what, and what does not

**The neutral-environment response.** In aprotic media the bare molecule's dark n→π\*
minimum is the only populated well and it does not radiate: ⟨f⟩ = 1.1–1.6×10⁻⁶ under both
solvation protocols, five to six orders of magnitude below an emissive chromophore. Ethanol
and ethylene glycol hydrogen-bond to the carbonyl; one hydrogen bond raises the dark minimum
relative to the bright one and lifts ⟨f⟩ to 1.1×10⁻⁴ (non-equilibrium protocol) or
6.9×10⁻³ (equilibrium). That single step is the whole contrast: the bright well still holds
only 1.2% of the population (equilibrium protocol; 0.02% under the other), but its
oscillator strength is 1.7–2.1×10⁵ times the dark state's, i.e. five orders of magnitude.

Two waters do not undo it. The two-water model has three converged minima — dark n→π\*,
bright π→π\* **B** in the desolvated region 0.025 eV above the dark one, and solvated bright
π→π\* **A** 0.16 eV above — and ⟨f⟩ comes out at 2.7×10⁻³ (non-equilibrium) or 0.17
(equilibrium). Neither value is below the one-water value, so **the computed hydration
dependence is monotone, not a maximum, and the observed fall of emission at 98% water is
not reproduced by this cluster series.** That is a real failure of the model, not a
rounding: the trend in the data goes the other way.

What the two-water result contributes instead is a mechanism. Both of the two lowest
two-water minima are desolvated: the dark state and bright B each expel one water from the
carbonyl (O···O4 3.96 and 4.21 Å), and in both cases the expelled water joins the other
one. The bright state can therefore relax into the same local environment as the dark state
and become nearly degenerate with it. Whether it does depends on the path, not on the
vertical ordering: from S0 the bright state relaxes to the solvated minimum A; from the
desolvated dark geometry it finds B. A cluster cannot say which path a real solvent shell
takes, and the near-degeneracy (0.025 eV) is well inside the 0.11–0.15 eV solvation-protocol
band, so the ordering at that level is unresolved.

The 460 nm polymer-solution emission and the 420 nm film emission are consistent with a
neutral hydrated species whose relaxation is freer in solution than in the matrix, but that
specific comparison was not computed.

**The acidity-dependent change.** The new 500 nm band in films from acidic precursors is
accounted for by the O4-protonated cation: a bright, red-shifted π→π\* chromophore whose
computed protonation shift matches the observed one. The narrow pH window of the
fluorescence loss (below 3.3) and the modest acidity of the casting solutions (pH 2.3–2.9)
are consistent with a species that forms only at high local proton activity, i.e. with
protonation of the weakest base in the molecule, the carbonyl oxygen.

**What is not explained.** Two observations remain outside the model. The fall of emission
at 98% water is not reproduced by the one- and two-water clusters, which become more
emissive with hydration; a full solvation shell, aggregation or a non-radiative channel
would be needed. And the collapse of emission below pH 3.3 in ethanol/water 2:98 is
*not* reproduced: the cation is bright and, at its relaxed minimum, emits 0.50 eV to the
red of the hydrated neutral bright minimum (0.64 eV for the water-containing cation) —
a shifted band, not a quenched one. The most obvious static quenching
mechanism — excited-state proton transfer from the hydroxyflavylium O4–H to a neighbouring
water — was tested directly in the water-containing cation: at its relaxed S1 minimum the
proton is still covalently on O4 (0.972 Å), the water has actually moved out to 4.21 Å from
O4 rather than accepting the proton
(`.../job_a812027cd7884b37a38ab05e93538e10/outputs/analysis/o4_contacts.json`), and the state
remains bright (3.183 eV, f = 0.40).
Within this model, therefore, no excited-state proton transfer occurs, and the quenching
must come from something the model does not contain — aggregation, a further protonation,
or a non-radiative pathway a static two-state picture cannot represent. The polymer film
was not modelled at all.

## 8. Status of the calculations, honest accounting

**Converged and used.** All S0 minima (M0, M1w_O4, M1w_OMe, M2w_O4, M3_cation); all seven
bare verticals; all cluster verticals; the bare dark and bright relaxations; the one-water
dark and bright relaxations; the two-water bright minimum A (re-verified under the tight
thresholds, returning to its own stationary point in one cycle); the two-water **dark**
relaxation; the two-water bright minimum **B**, found in the desolvated region and
confirmed under TightOpt in one cycle with all four criteria met; the cation relaxation.
The bare and one-water minima are reported in `.../analysis4/model_summary.json`, the
two-water ones in `.../analysis/structure_table_three.json`.

**Failed, superseded, or unresolved.**
* The first geometry build was the 8-methoxy isomer and its ORCA run was discarded.
* The first cation optimization retained a water spectator and oscillated for 91 cycles
  (RMS gradient 8.7e-5 against a 1e-5 threshold); it was cancelled rather than accepted,
  and the spectator-free cation converged in 8 cycles. The cancelled trajectory's last
  frame is what the water-containing cation relaxation started from, and its results are
  reported as a perturbation check only.
* The **first** two-water dark attempt (`job_742b3d9704304ef7a82e3aa80765f416`) failed and
  is superseded. ORCA's overlap table reported 0.993 for the requested dark root after the
  first step but switched IROOT from 2 to 1 anyway, and the run wandered for 75 cycles
  without converging. Its last geometry was typed by a single point
  (`job_d35b4cb94a464c29b278541538c07378`): n→π\*, 62.7% carbonyl-O in-plane, f = 3.6×10⁻⁶
  — i.e. the state was right and the protocol was not.
* The **restart** (`job_2c0da98477254a2b9d911c20dc70160a`) followed the n→π\* state as
  IRoot 1 and converged at cycle 88 under the equilibrium-solvation protocol. ORCA signalled convergence on the gradient
  (RMS 2.1×10⁻⁶, MAX 7.9×10⁻⁶) while the step and energy-change criteria were still unmet,
  using its "gradient convergence is overachieved with reasonable convergence on the
  displacements" rule; that is recorded rather than hidden. The converged minimum is
  0.160 eV below the bright one. An independent typing single point at the same geometry
  (`job_5d0a192f61e04a81a890e096d21b2b94`) gives the same state at 3.576 eV with
  f = 1.6×10⁻³, i.e. a factor 1.7 weaker than the optimizer's own 2.7×10⁻³. That factor
  moves the bright/dark ratio by 1.7 in any balance. It is smaller than the effect of
  including bright B under the equilibrium protocol, where ⟨f⟩ changes by a factor of 66,
  but comparable to it under the non-equilibrium protocol, where including B changes ⟨f⟩
  by only 1.7 — so in that protocol the two-water ⟨f⟩ is uncertain at roughly the same
  factor as the one-water value.
* The S2 relaxation started from the converged two-water dark minimum
  (`job_4df7a921e5ea42a49e40f5d7b20f7d71`) did **not** follow the requested root: ORCA
  switched IROOT from 2 to 1 at cycle 3 and it followed the bright state for 90 cycles,
  ending at a bright pi-pi* structure in the desolvated region. Re-converging that
  structure under TightOpt (`job_231b08efce93483a915f1d767f4523a6`) met all four criteria
  in one cycle (RMS gradient 1.3e-6, MAX step 1.2e-4) at E(SCF)+DE(CIS) = -994.138120 Ha,
  0.0249 eV above the dark minimum and 0.135 eV below bright A. That is the third
  converged two-water minimum and it is included in the balance in §5. Its existence was
  not planned: it came out of an attempt that failed at what it was asked to do.
* A further check was attempted and **abandoned before it could test anything**. To separate
  the electronic part of the two-water dark stabilisation from the loss of the hydrogen
  bond, the expelled water was put back on the carbonyl — by rigid superposition of the
  bright chromophore onto the dark one — and a single point was run
  (`job_637b078c6981431a87ba3a6e15070163`). The placement put the restored water on top of
  the retained one (O···O = 1.96 Å, H···H = 1.44 Å), so the resulting energy and spectrum
  describe a steric clash, not a hydrogen-bonded carbonyl. It is recorded and not used.
* The intended methoxy-only control did not remain methoxy-specific: its water bridges the
  methoxy and the carbonyl (2.864 Å to OMe, 2.798 Å to O4), so its spectrum duplicates the
  carbonyl-bound model and it is uninformative, not contradictory.

**Not attempted by design.** No frequencies (so the minima are not verified as minima), no
conical intersections, no non-adiabatic dynamics, no rates, no quantum yields, no polymer
model. The route explicitly scoped these out; the consequence is that "the dark minimum is
where the excitation ends up" is inferred from energies and oscillator strengths, not
followed as a trajectory.

**Caveats specific to the two-water numbers.** Three separate effects all push the
two-water bright/dark separation around by amounts comparable to the separation itself, so
the two-water ordering is reported as unresolved rather than as a result.
* *Desolvation.* The dark state and bright B both lower their energy partly by expelling a
  water from the carbonyl. A rigid refill of that site at fixed geometry raises the dark
  vertical state by 0.096 eV and lowers the bright one by 0.091 eV - about 0.19 eV of gap
  closure, eight times the 0.025 eV dark/bright-B separation.
* *Solvation protocol.* Equilibrium LR-CPCM (inside every optimization) and
  non-equilibrium LR-CPCM (every single point) differ by 0.115-0.147 eV for the bright
  states and 0.003-0.015 eV for the dark states, so the adiabatic gap is 0.025 eV under one
  protocol and 0.161 eV under the other.
* *Oscillator strength.* The dark state's f at that geometry is 2.7e-3 from the optimizer
  and 1.6e-3 from an independent single point, a factor 1.7.

The robust part of the two-water result is qualitative: both of its two lowest minima are
desolvated, and a bright minimum exists in the same region as the dark one with
f of order 1. The two-water entries in §5 and §7 must be read as statements about this
37-atom model, not as a solvent-phase prediction.


**One inconsistency to record.** The neutral cluster S0 minima were optimized in
CPCM(ethanol) while the two-water and cation relaxations used CPCM(water). The vertical
spectra differ by less than 0.01 eV between these two continua (§4), so state ordering is
unaffected, but the convention is not uniform.

## 9. What a finite molecular model can and cannot say about the film

A cluster of one chromophore and at most two waters cannot represent a PVA matrix. What it
can do is establish which *molecular* degrees of freedom control emission: the identity of
the lowest excited state, the depth of the dark well relative to the bright one, and the
oscillator strength of each. Those are intrinsic to the chromophore–water–proton system and
largely independent of how the surrounding medium confines it. The calculations therefore
support statements of the form "the hydrogen-bonded state of the carbonyl sets the
population-averaged oscillator strength, and hydration lifts it by orders of magnitude" and
"protonation of the carbonyl produces a bright, red-shifted species". They do not support
statements about matrix viscosity, restricted relaxation, aggregation or energy transfer,
which is precisely where the 460 vs 420 nm and the pH 3.3 quenching questions live. Those
need either an explicit polymer model or time-resolved data, and they are left open.

The 98%-water drop is the sharpest example. The clusters become more emissive with added
water, not less, so on this evidence the drop cannot be a property of a well-defined
hydrated monomer at all: it must involve either a larger hydration shell, whose extra
hydrogen bonds raise both minima (the rigid-refill test shows how, at about 0.19 eV), or a
supramolecular species — an aggregate, an excimer, or a protonated form that becomes
accessible in near-pure water. The same logic applies to the film: a one- or two-water
cluster has no way to distinguish a 460 nm solution environment from a 420 nm PVA
environment except through relaxation freedom, which is exactly what a static cluster
cannot model.

## 10. Evidence index

Primary analysis artifacts (all under `outputs/execution_jobs/`):

* `job_6ce577a6417f494cad4a54dae46309ec/outputs/analysis4/` — `absorption_vs_emission.csv`,
  `state_character.csv`, `model_summary.json` (all verticals, all relaxed minima, state
  character, adiabatic energies).
* `job_7b2533bc238249a2bffd8af2db10ea1e/outputs/analysis/structure_table_v2.json` —
  connectivity-derived geometry table (carbonyl, aryl-O, peri contact, phenyl twist).
* `job_3c126c1e35754021b3ff0d050ae3b4b8/outputs/analysis/water_site_audit.json` — which
  oxygen each water binds to after optimization.
* `job_767e928de99743f8948f829187d7fa7c/outputs/analysis/proton_inventory.json` — proton
  location before and after excitation.
* `job_d7d32fb476584df18fbd99be241d3873/outputs/analysis/state_tracking_v2.json` — state
  identity through every relaxation.
* `job_a23658a9bd1942d18a057b7fce1eeaf2/outputs/analysis/competition_and_comparison.json`
  — Boltzmann and oscillator-weighted bright/dark competition for the bare and one-water
  models, and the comparison with 420/460/500 nm.
* `job_f1bec1efa5064f4d9efa8fe04ac7f64b/outputs/analysis/radiative_balance.json` — the
  two-well radiative balance (⟨f⟩ and R) across the bare, one-water and two-water models
  (superseded by the three-well balance below for the two-water model).
* `job_732654679de04864852ab435d77b9860/outputs/analysis/protocol_balance.json` — every
  relaxed minimum evaluated under both LR-CPCM protocols, with the protocol shifts (E20).
* `job_8ca13e88fe0c43e0b58a931714323f72/outputs/analysis/three_well.json` — the three-well
  Boltzmann balance for the two-water model (E22, I20).
* `job_231b08efce93483a915f1d767f4523a6/stdout.log` — TightOpt confirmation of the third
  two-water minimum, bright B (E21).
* `job_b8d2cf06d5134fb5bc5b573ebb739c5d/outputs/analysis/structure_table_three.json` —
  structure table for all three converged two-water minima (E18, E21).
* `job_4ffbe359882c4eb0a55a57b836c65e3f/outputs/analysis/reproducibility_audit.json` —
  protocol audit of every stationary-point energy (E20).
* `job_4f892bd22d7a4456a13ffe3bbe4bcc3c/outputs/decks_U/deck_index.json` and the eight
  `U_*.inp` decks — the uniform single-point protocol applied to every relaxed minimum.
* `job_a812027cd7884b37a38ab05e93538e10/outputs/analysis/o4_contacts.json` — every O4···O
  contact at the three cation geometries, with water identified by connectivity (E7).
* `job_3e379581d1174e3eae38aee9f093f6cd/outputs/analysis/final_charge.json` — consolidated
  two-water comparison: both converged minima, per-cycle trajectory, last-frame geometry.
* `job_6a112337549347ed9800f30de6d3ba1d/outputs/analysis/water_hbond_minima.json` — water
  positions at every relaxed minimum (carbonyl hydrogen-bond distances).
* `job_5f48136700164f0f81667e1ae63a856d/outputs/analysis/water_three_min.json` — the same
  contact analysis for **all three** two-water minima plus their S0 structure, including the
  first-shell count at a 3.0 Å O···O cut-off and the water–water O···O distances (E17, E21).
* `job_b60f9f4bd14f46c8b228e9c086bf2ebf/outputs/analysis/structure_table_new.json` —
  structure table for the dark and bright-A two-water minima.
* `job_2c0da98477254a2b9d911c20dc70160a/stdout.log` — the converged two-water dark
  relaxation (E14).
* `job_6ee0b6d8c1fd4342aa299b116ac32dca/stdout.log` — tight re-verification of the
  two-water bright minimum (E15).
* `job_5d0a192f61e04a81a890e096d21b2b94/stdout.log` — independent typing single point at
  the converged dark minimum.
* `job_23cd15215af9439f99c0e1fc32daa24c/outputs/analysis/report_digest.json` — every cited
  quantity for the earlier stages, with unit, conditions and definition.
* `job_d35b4cb94a464c29b278541538c07378/stdout.log` — typing single point at the last
  geometry of the **superseded** two-water dark attempt (E13; superseded by E14).
* `job_f838ec558063473192dc4a13c8f07d31/outputs/models2/build_identity.json` — isomer
  identity record, including the discarded 8-methoxy build.

Native ORCA outputs for every job cited are retained at
`outputs/execution_jobs/<job_id>/stdout.log`. The complete list, with what each job did, is
in the `reproducibility.artifact_index` of `report/results.json`.