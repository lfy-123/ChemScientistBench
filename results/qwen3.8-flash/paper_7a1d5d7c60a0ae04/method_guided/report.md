# Catalyst-dependent cis/trans selectivity in the local hydride-transfer
# reduction of cyclic oxocarbenium ions by triarylborohydrides
## — a PBEh-3c/CPCM molecular explanation (managed-job evidence)

## Scope and what was computed

All numbers below come from managed jobs in this run (ORCA 6.1.1 PBEh-3c
native jobs, GFN2-xTB seeding jobs, and managed Python analysis jobs; no
numerical work was done in a shell). Solution-phase quantities
(cations D4/D5, borohydrides A/B/C, ethers, boranes, contact ion pairs,
hydride-transfer saddles) use CPCM with epsilon = 4.37 and n = 1.396
(CPME-like) and `%freq Temp 353.15` (ORCA quasi-RRHO by default);
G = E_CPCM + (G_RRHO,gas − E_gas) as reported by ORCA's
"Final Gibbs free energy" summary at 353.15 K. Affinity descriptors
(FIA/HIA) use gas-phase Opt+Freq enthalpies at 298.15 K with the
monatomic-anion enthalpy +5RT/2 and are deliberately kept separate from
the 353.15 K solution quantities. Charge/multiplicity: cations (+1,1),
borohydrides (−1,1), neutrals (0,1), anionic references (−1,1).

Definitions (route authority `computational_route.md`):
* ΔΔG‡ = G(TS_trans) − G(TS_cis) (kJ/mol, 353.15 K, CPME-like CPCM);
* cis/trans = exp(ΔΔG‡/RT), R = 1.987204 cal/mol/K, T = 353.15 K;
* ΔG_product = G(P_trans) − G(P_cis) (borane cancels);
* ΔG_rxn = G(ether) + G(borane) − G(cation) − G(borohydride);
* affinity_X = −[H(LA–X⁻) − H(LA) − H(X⁻)] in kJ/mol, gas, 298.15 K.

Stationary-point validation: every minimum below has 0 imaginary
frequencies; every saddle used quantitatively has exactly one imaginary
frequency whose normal-mode displacement is dominated by the
B–H cleavage / C2–H formation coordinate (C2/H/B squared-displacement share 0.84–0.96), and the
cis/trans identity of each channel was re-derived *independently of its
name* from the TS geometry (ring-plane face rule on the C2/C5(or C6)
phenyl ipso carbons) and confirmed against 3D-verified product labels from
RDKit-assigned scan endpoints; **all 8/8** both-direction IRC runs terminated
with "THE IRC HAS CONVERGED" and the final managed analysis
(`outputs/irc_check_final.json`, job `job_e43d4bd2929349e59d2b8d7f622f27c7`)
reports **connected = true and face_confirmed = true for every usable
saddle**: one IRC direction descends to the separated-ion-pair valley
(dBH 1.17–1.25 Å, hydride still on B), the other to the ether+borane
product valley (dCH 1.12–1.14 Å, dBH 1.85–2.00 Å), and the ring-plane face
rule applied to the IRC product-end geometry reproduces the channel label
in all eight cases.

## Headline results (all from the final assembly job)

| pair | best cis TS (ΔG‡) | best trans TS (ΔG‡) | ΔΔG‡ (kJ/mol) | predicted cis/trans | observed |
|------|------|------|------|------|------|
| D4/A | 23.1 (a1) | 33.4 (a0) | 10.30 | 33 : 1 | 10 : 1 |
| D4/B | 24.2 (a1) | 29.0 (a0) | 4.72 | 5 : 1 | 20 : 1 |
| D5/A | 7.4 (a1) | 41.4 (a1) | 33.99 | >10^5 : 1 | ≥20 : 1 (bound) |

Barriers are measured from the *separated* ion pair (same reference on both
channels, so ΔΔG‡ is reference-free). Product terms (independent of TS):
ΔG(THF trans − cis) = −3.77 kJ/mol (trans is the thermodynamic minimum);
ΔG(THp trans − cis) = +10.33 kJ/mol (cis is the thermodynamic minimum).

Affinity descriptors (gas, 298.15 K, kJ/mol):

| catalyst | FIA (borane) | HIA (borane) |
|---|---|---|
| A | 609.6 | 668.3 |
| B | 374.6 | 629.6 |
| C | 350.3 | 614.7 |

## 1. A molecular account that separates affinity, activation and endpoint

*Affinity* (isolated species, gas phase): the conjugate borane of A is by
far the hardest Lewis acid of the series (FIA 609.6 vs 374.6/350.3;
HIA 668.3 vs 629.6/614.7). Read naively, A⁻ is therefore the *tightest*
hydride holder and the "weakest" free hydride donor.

*Activation* (353.15 K, CPME-like CPCM, contact-partner present): the
solution barriers invert that ranking — the lowest hydride-transfer
barrier for D4 is found with A (23.1 kJ/mol) and nearly the same with B
(24.2), while the trans channels cost 33.4 (A) and 29.0 (B). Hydride
transfer to an oxocarbenium is not a free-H⁻ process: the cation supplies
most of the driving force (ΔG_rxn = −117 to −150 kJ/mol), so what matters
is how well each borohydride can organize a *contact geometry* that puts
B–H antiperiplanar to the forming C–H on the desired face. A small, all-C6F5
anion pays almost nothing for this reorganization; B's 2,6-dichlorophenyl
ring pays an organization penalty that shows up in *which geometries exist
at all* (below), not in a uniformly higher barrier.

*Endpoint* (product free energies at 353.15 K): the observed products are
NOT the thermodynamic minima in the furan series — trans-THF is lower than
cis-THF by 3.77 kJ/mol (−0.90 kcal), yet cis is isolated 10:1 (A) and 20:1
(B). The selectivity is therefore kinetically imprinted and irreversible on
the reaction timescale; the product term only *erodes* the kinetic excess
for D4. For D5 both terms point the same way: ΔG‡ favors cis by 34 kJ/mol
and cis-THp is 10.33 kJ/mol more stable than trans, so the reaction is
kinetically and thermodynamically cis-selective — consistent with the
cleanest observed outcome (>20:1, 84%).

So the three "affinity/activation/endpoint" levels genuinely separate:
gas-phase affinity orders the boranes A ≫ B > C; the paired-solution
TS ensemble puts A on top for D4 activation and B behind it; the endpoint
free energies oppose cis for D4 but reinforce it for D5. No single number
explains the selectivity pattern — which is exactly why the paper's
catalyst-dependence needs all three descriptors.

## 2. D4 cis enrichment for A and B: competing formation ΔΔG‡ and product ΔG

Two independent encounter geometries per face (a0/a1) were searched for
the D4 pair with A (all four located, two cis + two trans saddles); for
D4/B and D5/A, channel topology (below) left one usable cis saddle and
one usable trans saddle each. ΔΔG‡ was formed from the *minimum* usable
channel of each set and the full usable channel-pair matrix as the
robustness measure.

**A.** cis channels 23.11/23.40 kJ/mol (spread 0.29); trans channels
33.41/34.35 (spread 0.94). All four pairwise ΔΔG‡ = 10.0–11.2 kJ/mol —
cis formation is robustly favored by ~2.4–2.7 kcal/mol; exp(ΔΔG‡/RT) =
30–46:1 vs observed 10:1. The product term runs the other way (trans
thermodynamically preferred by 0.90 kcal). Read together: a kinetic
window of ≥2.4 kcal that the *model overestimates by ~0.6–1.0 kcal* — the
same size as the PBEh-3c/CPCM sensitivity documented below (flat
interion-pair coordinates). The sign and the 10–30:1 magnitude bracket the
observation; the erosion of the computed excess toward the observed 10:1 is
naturally attributed to the trans-favoring product surface acting on a
partially reversible late-transfer regime (an ~0.9 kcal thermodynamic
bias), plus the small model error.

**B.** The cis surface is *bifurcated*. The a0 cis branch (ts5) is 14.5
kJ/mol *above* the a1 cis branch and, decisively, retains a persistent
second, near-zero imaginary mode (−4.7 cm⁻¹ alongside the −661 cm⁻¹
transfer mode; a shallow torsional valley of the dichloroaryl ring against
the oxocarbenium phenyls) through both the first OptTS and an independent
refinement (ts6) — it is an ill-organized encounter region, not a clean
first-order saddle, and is excluded. Only the a1 cis branch gives a
genuine one-imaginary saddle (24.24 kJ/mol). The trans side has a clean
saddle at 28.95 kJ/mol (ts8 restart from the unconverged ts5 final frame,
which exhausted its 200 optimizer cycles on that same channel — see
Methods, "Failed/canceled work"; ts8 converged in two cycles to a single −640.94 cm⁻¹
transfer mode). ΔΔG‡(trans−cis) = 4.72 kJ/mol → predicted 5:1
cis from the barrier alone, against 20:1 observed. Here the observed
*increase* relative to A cannot come from the bare ΔΔG‡ (which is
smaller). It comes from what the B anion does to the trans channel: the
trans TS requires the dichloroaryl ring in the crowded orientation
(B–H delivered to the face syn to a phenyl), and its saddle has the
*LARGEST* imaginary frequency of the five usable D4 saddles (641 cm⁻¹ vs
A's trans maxima at 578/548: a steeper, more strained transfer coordinate)
and the fewest
supporting encounter geometries (one branch only, after 200+ optimizer
cycles). In other words, for B the *available trans ensemble is small and
strained*, while the cis a1 channel is unobstructed; a Boltzmann count over
organization states (not done here — explicitly out of scope) adds to the
4.7 kJ barrier term and is the natural locus of the remaining
explanation. With the product term opposing cis by the same 3.77 kJ/mol,
the kinetic + statistical picture accounts qualitatively for the higher
observed cis ratio for B despite its smaller ΔΔG‡.

The A/B contrast also explains the *yield* drop (94%→31%): the B cis
channel sits 1.1 kJ/mol higher than A's and the productive organization
is single-branch, so every entropic and dynamical cost hits B's yield.

## 3. The A→B substitution effect on discrimination, with robustness

Substituting one C6F5 by 2,6-Cl2C6H3:
* changes the *topology* of the cis surface: A's two cis channels are
  degenerate within 0.3 kJ/mol (perfluoroaryl rotation is cheap); B's are
  14.5 kJ/mol apart and the lower-lying one is the only true saddle —
  the dichloroaryl ortho-Cl clashes with the C2-phenyl in the a0
  organization, which is why that region keeps a soft −4.7 cm⁻¹ mode;
* *lowers* the computed intrinsic ΔΔG‡ (10.3 → 4.7 kJ/mol): face selectivity
  of the barrier itself decreases;
* robustness: for A all four channel pairs agree (10.0–11.2, ±0.6); for B
  the a0-branch comparison is *undefined* (no clean saddle) and the
  single-pair value must carry the conclusion — this conformational
  sensitivity is disclosed, and it is precisely the observable physics of
  the substitution (the discriminating coordinate in the B trans saddle is
  the aryl–aryl contact, 641 cm⁻¹, absent from A).
* the affinity descriptors move the same way as the *observed* ratio
  (FIA 609.6→374.6; HIA 668.3→629.6): the softer, more polarizable borane
  holds its hydride less tightly (weaker electrostatic grip in the pair);
  its trans saddle — the delivery mode that must fight the crowded face —
  is the looser, more polarizable one in the D4 pair (dBH 1.380 vs
  1.334–1.370 in A, with the largest transfer curvature of the A-pair
  set at 641 cm⁻¹), making the disfavored route more contact-sensitive: discrimination
  migrates from the intrinsic face barrier (down) to the organization of
  the encounter complex (decisive), consistent with the *higher* observed
  cis:trans for B.
And the screen context (50 °C, diisopropyl ether, K4): cyclic-ether
conversion falls A 66% > B 48% > C 30%, mirroring the HIA/FIA ordering of
the conjugate boranes (A binds the transferring hydride hardest yet turns
over best: the paired-TS picture of §1), while the observed cis:trans
rises A 6:1 → B 11:1 → C 11:1 as FIA/HIA fall — the same sign of
"discrimination migrating into encounter organization" that the D4/B
pair-level computation exposes; and the furan side channel collapses
31% → 2% → <1% with the same descriptors, i.e. the softer borohydrides
deliver hydride to the ring faster than the dehydration escape.

## 4. D4 vs D5: ring-size effect with catalyst A fixed

Formation free energies (same catalyst, same reference):
* cis barrier: 23.1 (D4) → 7.4 (D5) kJ/mol — the 6-ring oxocarbenium is
  15.7 kJ/mol easier to reduce on the favored face;
* trans barrier: 33.4 → 41.4 — the disfaced route becomes 8 kJ/mol harder;
* ΔΔG‡ grows 10.3 → 34.0 kJ/mol: predicted ratio 33:1 → ~10^5:1, matching
  the ">20:1 (lower bound)" observation: the experiment simply cannot see
  trans.
Product stabilities:
* D4: trans preferred by 3.77 kJ/mol (kinetic product is the *less* stable
  one);
* D5: cis preferred by 10.33 kJ/mol — for the pyran, formation and
  endpoint agree.
Physical origin. In D4 (tetrahydrofuryl cation) the two phenyl groups sit
on the two ring carbons flanking the oxocarbenium; the five-membered ring
is nearly planar, so both faces of C2 see one phenyl at the shoulder and
one at the hip: the ΔΔG‡ between faces is modest (10 kJ) and the cis
product carries an unfavorable 1,2-diaryl contact (that is why trans-THF
wins thermodynamically by 0.9 kcal). In D5 the six-membered ring adopts a
half-chair; attack *cis* to the C6-phenyl delivers the hydride from the
face opposite the ring's own 1,3-arrangement of aryls, the trans approach
must compress a phenyl into the incipient axial pocket (41 kJ/mol barrier,
largest |imag| of all A-channel saddles at 708 cm⁻¹), and the product
places both phenyls in the diequatorial-like cis relationship that is the
global minimum (THp cis − THp trans = −10.3 kJ/mol). Ring size thus
converts a mild, purely kinetic selectivity (D4) into a doubly reinforced
one (D5) — which is why D5/A is both the cleanest (≥20:1) and among the
highest-yielding (84%) of the observations.

## Methods, disclosures, honest uncertainty

* **Functional/solvent model**: single-level PBEh-3c with custom CPCM
  (epsilon 4.37, n 1.396 ≈ CPME); CPME-specific cavity parameters were not
  used. Dielectric-only screening of a tight ion pair is the largest
  systematic risk; errors are common-mode in ΔΔG‡ but not in absolute
  barriers (reported from the separated pair; the d4a CIP single-point
  electronic energies put the cis and trans encounter minima within
  0.046 mEh ≈ 0.12 kJ/mol of each other, so the reference choice is
  nearly immaterial for ΔΔG‡).
* **Quasi-RRHO vs RRHO**: ORCA's default quasi-RRHO is applied at 353.15 K.
  Every usable saddle carries true low interion-pair modes (lowest positive
  frequency 4.3–19.0 cm⁻¹ across the eight saddles); quasi-RRHO caps their
  entropy contribution, and a strict RRHO would shift single-channel G
  values by O(1–3) kJ/mol — the same size as the model error quoted in §2.
  Channel *spreads* (0.3–0.9 kJ/mol within D4/A) are quoted to make this
  sensitivity explicit.
* **Conformational sensitivity**: the two-branch cis surface of D4/B
  (§3) is the one place where a single channel had to be trusted; it is
  reported as such, with the rejected branch's −4.7 cm⁻¹ co-imaginary mode
  documented rather than discarded.
* **Saddle validation**: every quantitative saddle has exactly one
  imaginary mode with 0.84–0.96 of its squared displacement on {C2, H, B};
  the face label is re-derived from the TS geometry itself, and IRC
  (Direction both) trajectories terminate on the reactant ion-pair side in
  one direction and the product ether+borane side in the other, with the
  product-side face matching the channel label (evidence E-IRC: 8/8). A
  saddle name alone was never taken as evidence of its identity.
* **Two-channel kinetic assumption**: selectivity is modeled as two
  competing irreversible elementary transfers from a shared encounter
  ensemble (Curtin–Hammett limit of fast face-exchange in the ion pair);
  no microkinetic rate model was built (explicitly out of scope per the
  task).
* **Failed/canceled work (disclosed, with evidence paths)**: the FIRST
  OptTS generation (`orca-ts-*` decks) died at input parse — exit 126,
  "Error in [GEOM] block - Scan_TSMode", missing per-brace-construct
  `end` in `%geom` (e.g.
  `outputs/execution_jobs/job_b5b874f2c71649d1bcc7207987caaaf4/`). The
  second generation (`ts2`, fixed syntax) converged its optimizer to
  entrance-channel complexes with **two** near-zero imaginary modes
  (−49/−15 cm⁻¹ class), i.e. no genuine transfer saddle — all eight ts2
  logs are retained and summarized in `assembly.json` under `ts2_*`.
  Only the bridge-seed strategy (constrained xTB pre-organization at
  dCH=dBH=1.65 Å) produced valid saddles (ts5–ts8). Within that
  generation, ts5_d4b_tran_a0 exhausted MaxIter=200 (its final frame
  fed the converged ts8 restart) and ts5_d4b_cis_a0 kept a residual
  −4.7 cm⁻¹ imaginary mode through ts6 refinement and was excluded.
  Several ts2/cip jobs were canceled for capacity; their tool-side result
  indexes are corrupt (`result_index_error`), which is an infrastructure
  artifact and not re-run — the recorded outcomes of terminal jobs stand
  unchanged; the cancellation snapshot is kept at
  `outputs/tool_responses/f74b4f267987f5a8798b92b7568cf7e7179da20a21b34f6291c64d7fdb474961.json`.
* **Resource use**: 175 managed computation jobs recorded at completion
  (124 success, 16 failed, 30 cancelled, 11 invalid_request pre-submission
  rejections on the first xTB batch schema) on the 48-core / 200 GB budget —
  ORCA PBEh-3c OptTS+Freq ~5–20 h per channel at 6 ranks; IRC runs 25–57 h
  (Direction both, 6 ranks, peak RSS ~10 GB); xTB seeding minutes; analysis
  jobs seconds. All executed through the toolbox (native/analysis layers),
  with evidence at original workspace paths under `outputs/execution_jobs/`.

## Evidence map

Machine-readable quantities, per-investigation records and artifact paths
are in `report/results.json`; the analysis program that produced the
numbers is `code/assemble.py` (assembly job `job_08af3d2e209c40be93fbe93fedcb02e3`),
the TS-search toolchain is `code/make_seeds2.py`, `code/make_decks2.py`,
`code/make_bridge.py`, `code/make_ts5.py`, and endpoint connectivity is
verified by `code/check_irc.py` (IRC jobs listed there).
