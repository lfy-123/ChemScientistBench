# H2 hydrogenation of phenyl(trimethylsilyl)methanone by the chiral cyclopentadienone–iron catalyst C_A

**Question.** How does H2 hydrogenate Ph–C(=O)–SiMe3 to Ph–CH(OH)–SiMe3 on catalyst C_A, what controls
turnover, how does the catalyst's organisation decide which enantiomer forms, and which absolute
configuration is favoured?

**Answer in one paragraph.** C_A works as a metal–ligand bifunctional (Knölker-type) catalyst, but not by
the concerted outer-sphere route usually drawn for that family. The two transferable hydrogens of the
active species A1, `(η5-C5H4OH)Fe(H)(CO)2`, sit 4.68 Å apart with only a ~1.25 Å cavity between them, and
an exhaustive grid of 82 800 six-membered `[Fe–H···C–O···H–O]` arrays has no clash-free member (best
scaled heavy-atom contact 0.47). The reaction therefore proceeds **inner-sphere, hydride-first**: H2 is
split on the metal, and the terminal Fe–H delivers hydride to the carbonyl carbon of the acylsilane bound
in the pocket; the CpO–H then protonates the alkoxide. The step that controls turnover is the **H2
heterolysis** `I1 + H2 → A1`, the only uphill Gibbs step in a closed cycle (+5.95 kcal/mol at 298.15 K,
1 atm; +4.96 at 353.15 K, 30 atm H2). Because the species formed after hydride transfer is
geometrically identical to the H2-binding resting state (Kabsch RMSD 0.008 Å over all 75 atoms), exactly
one H2 is consumed per turnover and the cycle closes to −0.02 kcal/mol. Of the two diastereotopic
approaches, the one that delivers the **(S)** alcohol is lower at every matched C···H distance
(1.64 / 2.83 / 3.25 kcal/mol at 3.10 / 2.40 / 1.75 Å) and has the smaller constrained-scan barrier
(10.62 vs 12.23 kcal/mol). Decomposing the gap into B97-3c's own correction terms shows that it is the
D3 dispersion term that carries it (+2.8 to +3.6 kcal/mol in favour of S) against a small SCF preference
for R (−0.4 to −1.1), which is why the sign of the prediction is tied to the dispersion model. The
predicted favoured configuration is therefore **(S)-phenyl(trimethylsilyl)methanol**
 = `[H]O[C@]([H])(c1ccccc1)[Si](C)(C)C`, CIP priority at the carbinol carbon Si > O > C(aryl) > H.

---

## 1. System, method, conventions

### 1.1 Model

The C_A ligand graph of PI3 was built in full and its two pyrrolidine C2 centres were verified to be (S,S)
by RDKit CIP labelling before anything was optimised. The working model then keeps the entire
stereo-directing environment — cyclopentadienone ring with its fused six-membered ring, both
(S)-pyrrolidines, both sulfonamide SO2 groups and their first aryl rings — and replaces the distal phenyl
of each 4-biphenylyl group with hydrogen (**M1**, 77 atoms). This truncation, and the failed attempt to
relax the full 97-atom catalyst, are documented in §7.1.

Species names used throughout (charge 0, singlet unless stated):

| label | species |
|---|---|
| **P1** | C_A precatalyst, `(η4-C5H4O)Fe(CO)3`, 18 e (η4 ring + 3 CO) |
| **I1** | resting state after Me3NO decarboxylation, `(η4-C5H4O)Fe(CO)2` + a datively bound sulfonyl O (2.10 Å) |
| **I1t** | the same fragment in the triplet state |
| **DH** | non-classical η2-H2 adduct of I1, H–H 0.84 Å, Fe–H 1.63/1.64 Å |
| **A1** | bifunctional active species, `(η5-C5H4OH)Fe(H)(CO)2`, Fe–H 1.477 Å, CpO–H 0.965 Å |
| **A1_syn** | the same species with the ring O–H rotated to the *syn* (dihedral 0°) conformer |
| **A2** | species after hydride transfer; identical to I1 |
| **sub** | Ph–C(=O)–SiMe3 |
| **prodR / prodS** | (R)- and (S)-Ph–CH(OH)–SiMe3, C10H16OSi |

### 1.2 Electronic structure method

ORCA 6.1.1, **B97-3c** — the B97 GGA with the D3(BJ) dispersion correction *including its three-body
(ATM) term*, a short-range bond-length correction (printed as `SRB correction`) and the stripped-down
triple-ζ basis def2-mTZVP (ORCA 6.1 manual §3.6.2) — TightSCF, RI-J,
**CPCM(toluene)** for geometry optimisation and for all reported CPCM electronic energies. Analytic
harmonic Hessians were computed **in the gas phase at the CPCM-optimised geometries** (the CPCM analytic
Hessian exceeded the memory budget; see §7.2). Charge 0 for every species; the precatalyst starts at
multiplicity 1 as the supplied author-model boundary, and every other electronic state is justified
explicitly in §5.

### 1.3 Energy conventions (kept strictly separate)

| symbol | meaning |
|---|---|
| `E(CPCM, 0 K)` | B97-3c/CPCM(toluene) electronic energy, no thermal correction |
| `G(298, gas)` | E(gas) + thermal correction from a gas-phase Hessian at 298.15 K; **ideal gas, p = 1 atm**, every species; no 1 mol/L conversion |
| `G(298, CPCM)` | E(CPCM) + the same thermal correction |
| `H(298)`, `−TΔS(298)` | the decomposition of `G(298, gas)`; ORCA prints the entropy term already multiplied by T |
| `G(353)` | `H(298) − (353.15/298.15)·TΔS(298)` — the same H and S reused at 353.15 K, an extrapolation, not a new Hessian |

A 1 mol/L standard state would shift each step by `Δn_gas·RT·ln(RT)` = ∓1.89 kcal/mol at 298 K for the
bimolecular steps; table 2c lists that conversion so the numbers can be moved between conventions
without ambiguity. All values below are the ideal-gas/1 atm set unless labelled otherwise.

---

## 2. The catalytic cycle, and what controls turnover

### 2.1 Stoichiometry and closure

One H2 per turnover. The proof is geometric rather than assumed: **A2 is I1**. After Kabsch
superposition of all 75 atoms the RMSD is 0.008 Å and the largest single-atom deviation is 0.023 Å, with
`ΔE(A2−I1) = −0.01` kcal/mol. The hydride-transfer product therefore *is* the H2-binding resting state, so
no separate "catalyst return" H2 step exists. With that bookkeeping the three steps sum to the net
hydrogenation with a residual of **−0.02 kcal/mol** for both faces.

### 2.2 Table 2 — cycle steps

kcal/mol; Δn = change in moles of gas; all at charge 0, singlet.

| step | stoichiometry | ΔE(CPCM,0 K) | ΔG(298,gas) | ΔG(298,CPCM) | ΔH(298) | −TΔS(298) | ΔG(353) | ΔG(353,30 atm H2) | K_eq(298) |
|---|---|---|---|---|---|---|---|---|---|
| T1 | P1 + Me3NO → I1 + CO2 + Me3N | −39.89 | **−53.24** | −52.54 | −41.95 | −11.29 | −55.32 | — | 1.1×10³⁹ |
| T2 | I1 + H2 → A1 | −8.32 | **+5.95** | +3.75 | −1.62 | +7.57 | +7.35 | **+4.96** | 4.3×10⁻⁵ |
| T3 (R) | A1 + sub → A2 + prodR | −9.88 | −8.87 | −6.67 | −10.46 | +1.59 | −8.58 | — | 3.2×10⁶ |
| T3 (S) | A1 + sub → A2 + prodS | −9.88 | −8.91 | −6.71 | −10.47 | +1.56 | −8.63 | — | 3.4×10⁶ |
| **NET (R)** | sub + H2 → prodR | −18.19 | −2.90 | −2.90 | −12.06 | +9.17 | −1.20 | **−3.59** | 133 |
| **NET (S)** | sub + H2 → prodS | −18.19 | −2.94 | −2.94 | −12.07 | +9.14 | −1.25 | **−3.64** | 143 |
| T2a | I1 + H2 → DH | −4.24 | +7.08 | +6.68 | −1.26 | +8.33 | +8.61 | +6.22 | 6.5×10⁻⁶ |
| T2b | DH → A1 | −4.08 | −1.12 | −2.93 | −0.36 | −0.76 | −1.26 | — | 6.7 |

T2 is split into the two stages that were actually located (T2a + T2b = T2). The decomposition matters:
the whole entropic penalty (+8.33 kcal/mol of −TΔS) is paid on forming the η2-H2 adduct DH, and the
subsequent isomerisation to the bifunctional hydride A1 gives 0.76 kcal/mol of it back and is downhill in
both H and G.

### 2.3 The bottleneck is T2, and it is conditional in three specific ways

1. **It is an entropy-of-mixing bottleneck.** The heterolysis is enthalpically favourable (ΔH −1.62) but
   costs +7.57 kcal/mol of −TΔS at 298 K, because one free H2 molecule disappears and the fragments lose
   translational freedom. That is why a step with a strongly negative ΔE(CPCM) = −8.32 kcal/mol is still
   uphill in G.
2. **Its height is H2-pressure dependent.** Being bimolecular in H2 it moves by −RT ln p_H2: +7.35 at
   1 atm, +4.96 at 30 atm (353.15 K). The 30 atm of the C_A protocol buys 2.39 kcal/mol, a factor of ~13
   in K, and does **not** make the step downhill; thermoneutrality would need ~3.5×10⁴ atm. This is the
   quantitative reason why hydrogen pressure — not temperature or catalyst loading — is the productive
   lever in this system.
3. **It is a gate as well as a barrier, and it is not a kinetic barrier at all.** In the Cp=O resting
   state I1 the ligand carries no O–H, so there is no proton acceptor and the whole hydride/proton
   manifold is closed: the same step is then not a barrier but a switch. Conversely, if T2 were made
   cheap (very high p_H2), the next-highest point would be the hydride transfer itself — its
   constrained-scan barrier is 10.6 (S) / 12.2 (R) kcal/mol **measured from the encounter minimum**, which
   is a different quantity from T2's endergonicity.

| candidate bottleneck | value | what kind of quantity |
|---|---|---|
| T1 decarbonylation | −53.24 kcal/mol | reaction Gibbs energy; irreversible, not limiting |
| **T2 H2 heterolysis** | **+5.95 (298/1 atm); +4.96 (353/30 atm)** | reaction Gibbs energy of the only uphill step |
| T3 hydride transfer | −6.71 overall; local barrier proxy 10.62 (S) / 12.23 (R) | reaction Gibbs energy vs a constrained-scan barrier |

These three columns are deliberately not mixed: a local barrier, an overall energy height and a reaction
free energy are different quantities throughout this report.

---

## 3. Chemical account of the hydrogenation and of catalyst return

1. **Activation (T1).** Me3NO abstracts a CO from the 18 e precatalyst P1. The resulting fragment I1 is a
   16 e `(η4-C5H4O)Fe(CO)2` unit that caps its fourth site with a sulfonyl oxygen at 2.10 Å (18 e on an
   Fe(0) d⁸ count). No free coordination site remains, so H2 cannot bind until that donor lets go. T1 is
   strongly downhill (−53.24 kcal/mol) and irreversible.
2. **H2 binding and splitting (T2).** H2 enters the pocket and forms the non-classical η2 adduct DH
   (H–H 0.84 Å, Fe–H 1.63 and 1.64 Å, ring oxygen still carrying no hydrogen). Isomerisation then moves
   one hydrogen to the ring oxygen: A1 is `(η5-C5H4OH)Fe(H)(CO)2` with a terminal hydride at 1.477 Å and
   an O–H at 0.965 Å. The ring goes from η4 to η5 and the metal–ligand bifunctional pair is now installed.
3. **Hydride transfer (T3).** The acylsilane binds carbonyl-down in the pocket, hydride leaves Fe for the
   carbonyl carbon, and the CpO–H proton reaches the carbonyl oxygen. Both products are formed in one
   turnover, and the metal fragment relaxes back to I1 (= A2).
4. **Catalyst return is free.** Because A2 ≡ I1, the next turnover begins immediately at step 2 with a
   fresh H2. The species that would have to be "returned" is the species that starts the next cycle.

Evidence for the inner-sphere, hydride-first assignment rather than an outer-sphere concerted transfer:

* In A1 the two transferable hydrogens are **4.676 Å** apart (dihedral C_ring–C_ipso–O–H = −162.1°); the
  most favourable ring O–H rotamer (A1_syn, dihedral 0.0°, only 0.59 kcal/mol higher) brings them to
  **4.417 Å**. The midpoint cavity has a radius of only 1.246 Å (1.351 Å in A1_syn).
* A grid of **82 800** six-membered `[Fe–H···C–O···H–O]` arrays built on A1 (r_HC = 2.55 Å,
  ∠HC–O = 115°, r_HO window 1.85–2.95 Å, r_CO = 1.25 Å) produced **no** clash-free candidate: the best
  scaled heavy-atom contact was **0.473**, i.e. atoms at less than half the sum of their van der Waals
  radii.
* I1 and A2 carry **no ring O–H at all**, so a proton source only exists after heterolysis. A concerted
  pathway that needs the proton before the heterolysis is therefore not merely crowded but impossible.

The steady-state picture that follows is: I1 (16 e, capped) ⇌ A1 (hydride + O–H) as the slow, entropy-
taxed equilibrium, then fast hydride transfer, then fast return. C_A is thus a bifunctional catalyst whose
bifunctionality is *sequential*, not concerted.

---

## 4. Face discrimination and the predicted configuration

### 4.1 What the two approaches actually are

The acylsilane was placed hydride-first along the Fe→H axis in the two diastereotopic orientations that
differ by a 180° rotation about its own C=O axis, so that phenyl and SiMe3 exchange sides. Each pose was
then relaxed with the C···H distance constrained at 3.10, 2.40 and 1.75 Å (B97-3c/CPCM(toluene)). The
constrained distance is the hydride-transfer coordinate; the substrate itself was never allowed to
distort (C=O 1.233–1.246 Å, C–Si 1.947–1.953 Å, C–C_aryl 1.480–1.498 Å at every point), and **no
inter-fragment contact is shorter than the sum of the covalent radii** in any of the six relaxed poses.

### 4.2 Table 5 — diastereomeric comparison at matched C···H distance

kcal/mol, E(CPCM, 0 K), relative to separated A1 + acylsilane.

| r(C···H) | R-face (→ R alcohol) | S-face (→ S alcohol) | gap (R − S) |
|---|---|---|---|
| 3.10 Å | −8.34 | **−9.98** | **1.64** |
| 2.40 Å | −5.42 | **−8.25** | **2.83** |
| 1.75 Å | +3.89 | **+0.64** | **3.25** |

The S face is lower at all three distances and the preference grows as the hydride approaches. Two
different readings follow, and both point the same way (and are consistent to 0.01 kcal/mol, which is a
useful arithmetic check):

* **late-point difference** 3.25 kcal/mol = the encounter difference at 3.10 Å (1.64) **plus** the
  difference of the two barrier proxies (1.61);
* **barrier proxy difference** `[E(1.75) − E(3.10)]_R − [E(1.75) − E(3.10)]_S` = 12.23 − 10.62 =
  **1.61 kcal/mol**, i.e. each face measured against its own encounter minimum.

For scale: the measured 86:14 ratio of C_A corresponds to ΔΔG = **1.274 kcal/mol** at 353 K (ee 72%).
The computed 1.6–3.3 kcal/mol are the same order and the same sign. **No equality is claimed**: the
computed quantity is an electronic-energy difference between constrained encounter structures, not a
difference of activation free energies, and one conformer per face was used. (C_B's 93:7 → 1.815 kcal/mol
is quoted only as observational context and calibrates nothing here.)

### 4.3 Table 6 — geometric discriminators at each scan point

| pose | r(C···H) | r(O···H) | r(Fe–H) | r(C=O) | r(O_carbonyl···H_OCp) | ∠O–C–H | contacts < Σr_cov |
|---|---|---|---|---|---|---|---|
| encounter R, 3.10 Å | 3.100 | 3.343 | 1.476 | 1.233 | 7.916 | — | 0 |
| encounter S, 3.10 Å | 3.100 | 3.573 | 1.481 | 1.233 | 7.928 | — | 0 |
| R, 2.40 Å | 2.400 | 2.621 | 1.496 | 1.233 | 7.275 | — | 0 |
| S, 2.40 Å | 2.400 | 2.906 | 1.502 | 1.233 | 7.362 | — | 0 |
| R, 1.75 Å | 1.750 | 2.369 | 1.566 | 1.246 | 7.052 | 103.2° | 0 |
| S, 1.75 Å | 1.750 | 2.396 | 1.566 | 1.244 | 7.014 | 105.1° | 0 |

The transferring hydrogen stays on the carbonyl carbon throughout (∠O–C–H 103–105° at the late point,
H bonded to C not O; the earlier, rigidly placed R point at 1.75 Å had ∠O–C–H = 32.7° and was discarded).
The carbonyl-O···H(OCp) distance never drops below 7.0 Å, which is the quantitative statement that the
proton cannot arrive together with the hydride.

### 4.4 Table 9 — the outer-sphere test, and where the discrimination is *not*

| quantity | value |
|---|---|
| A1: H(Fe)···H(OCp) | 4.676 Å (dihedral −162.1°); 4.417 Å in the *syn* rotamer (0.59 kcal/mol higher) |
| cavity radius at the H···H midpoint | 1.246 Å (1.351 Å *syn*) |
| grid of six-membered arrays | 82 800 candidates, best scaled heavy contact 0.473 → none viable |
| DH: H–H / Fe–H | 0.84 Å / 1.63, 1.64 Å (η2-H2, ring O still bare) |

The group-resolved contact matrix below is from the final revision (v4) of the partition
(`outputs/contact_partition_v4.json`; the earlier versions of this bookkeeping and what was wrong with
them are documented in §7.5 and in `research/README.md`). It reports the minimum scaled contact d/(r_i+r_j) between each
substrate group and each catalyst group, with Bondi radii, in the six relaxed poses.

| contact | R, 3.10 Å | R, 2.40 Å | R, 1.75 Å | S, 3.10 Å | S, 2.40 Å | S, 1.75 Å |
|---|---|---|---|---|---|---|
| phenyl ··· SO2 | **0.927** | **0.956** | 1.719 | 0.978 | 0.965 | 0.976 |
| SiMe3 ··· SO2 | 1.014 | 0.967 | **0.893** | 0.952 | 0.912 | 0.913 |
| SiMe3 ··· pyrrolidine N | **1.168** | **1.022** | **0.910** | 1.635 | 1.455 | 1.427 |
| phenyl ··· fused-ring CH2 | 1.478 | 1.496 | 1.313 | **0.930** | **0.869** | **0.807** |
| phenyl ··· terminal CO | 1.024 | 0.987 | **0.882** | 1.329 | 1.300 | 1.266 |

Read the numbers as distances: **a larger scaled contact means the two groups are farther apart**, so the
bold entry in each row marks the more crowded face for that pair. Three observations follow, and they do
not add up to a single steric cause:

1. **There is no unphysical overlap anywhere.** The number of inter-fragment contacts shorter than the sum
   of covalent radii is zero in all six poses (`outputs/contact_crosscheck.json`), and the closest
   inter-fragment contacts other than the constrained transferring C78···H75 pair (2.34–2.59 Å, H···H,
   H···O and C···H) are ordinary van der Waals contacts, not clashes.
2. **The two crowding measures disagree, and neither orders the energies.** Of the 20 group pairs that
   realise a contact at all three matched distances, 15 differ with a consistent sign
   (`outputs/face_discriminators_v2.json`, ring-plane angles from `outputs/face_discriminators_v3.json`): 11 of those 15 put the tighter contact on the R face, only 4 on
   the S face — yet the S face is the *lower* one. But the single largest systematic difference points the
   other way: the phenyl is 0.55 scaled units closer to the fused-ring methylene hydrogens on the S face
   (0.807 vs 1.313 at 1.75 Å, i.e. 2.34 vs 3.81 Å). A raw count of contacts below 0.95 Σr_vdw is
   likewise flat: 1/4/11 (R) versus 1/5/11 (S) at 3.10/2.40/1.75 Å. So the face that is lower by
   1.6–3.3 kcal/mol is the face with the tighter of the individual contacts and with the *fewer* of the
   systematically tighter group pairs. **No monotone steric count reproduces the energy order.**
3. **The two substituents trade places, and each face pays for what it gains.** On the R face the phenyl
   is jammed against the SO2 (0.927/0.956 at 3.10/2.40 Å) and against the terminal CO ligands
   (0.88–1.02), while SiMe3 is the group pressed near the pyrrolidine nitrogen (0.91–1.17; on the S face
   that same nitrogen is left open at 1.43–1.64). On the S face SiMe3 takes over the SO2 contact at the two
   shorter distances (0.952 vs 1.014 at 3.10 Å, 0.912 vs 0.967 at 2.40 Å — though at 1.75 Å the R face is
   the tighter one, 0.893 vs 0.913), while the phenyl is pushed onto the fused-ring methylenes (0.81–0.93,
   against 1.31–1.50 on R) and pulled away from the CO ligands (1.27–1.33, against 0.88–1.02 on R). Neither
   face is uniformly more crowded; the two groups simply swap which wall they touch, and the swap is not
   monotone in the C···H distance.

The correct reading is therefore narrower than a steric story: the catalyst presents two inequivalent,
differently shaped halves — an S,S-pyrrolidine / SO2-aryl wall on one side, the Cp ring and the two CO
ligands on the other — and the acylsilane's phenyl and SiMe3 groups see genuinely different environments
in the two orientations. But the ~1.6–3.3 kcal/mol preference is the *net* of several opposing contact
terms plus the attractive dispersion between the electron-rich sulfonamide aryl/SO2 wall and whichever
substituent faces it. That decomposition *is* now available at the level of the total D3 term (§4.6):
the contact analysis establishes the geometry of the discrimination, and §4.6 shows which energy term
turns that geometry into the 1.6–3.3 kcal/mol.

### 4.5 What the two orientations differ by, quantitatively

Three descriptors that do not depend on the contact count separate the faces, and they separate them with
a consistent sign at all three matched distances (`outputs/face_discriminators_v2.json`, ring-plane angles from `outputs/face_discriminators_v3.json`):

| descriptor | R, 3.10 Å | S, 3.10 Å | R, 2.40 Å | S, 2.40 Å | R, 1.75 Å | S, 1.75 Å |
|---|---|---|---|---|---|---|
| approach angle ∠O=C···H at the carbonyl carbon | 90.3° | 102.4° | 86.1° | 101.4° | 103.2° | 105.1° |
| true angle between the C=O bond vector and the Fe–H bond | 110.7° | 116.4° | 105.1° | 109.4° | 84.4° | 94.7° |
| phenyl centroid ··· Fe | 4.57 Å | 5.25 Å | 4.47 Å | 5.11 Å | 4.54 Å | 4.93 Å |
| Si ··· Fe | 5.73 Å | 4.96 Å | 5.18 Å | 4.39 Å | 4.32 Å | 4.02 Å |
| phenyl centroid ··· nearest sulfonyl S | 5.98 Å | 4.98 Å | 6.22 Å | 5.03 Å | 7.68 Å | 5.01 Å |
| Si ··· nearest sulfonyl S | 4.64 Å | 5.45 Å | 4.43 Å | 5.40 Å | 4.59 Å | 5.38 Å |
| phenyl normal ··· centroid→S angle | 25.4° | 46.6° | 23.9° | 45.9° | 29.5° | 21.8° |

(The first two rows are different quantities and are reported separately: the ∠O=C···H approach angle at
the carbon is not the angle between the two bond vectors. Confusing the two is what the first version of
this table did; both are now computed and tabulated.)

Six of these seven descriptors point the same way at all three matched distances (all but the last row).
In the
**S-selective** orientation the hydride approaches the carbonyl carbon at the wider ∠O=C···H angle
(102.4°/101.4°/105.1° vs 90.3°/86.1°/103.2°), the **phenyl ring is closer to the sulfonyl sulfur**
(4.98/5.03/5.01 Å vs 5.98/6.22/7.68 Å) and further from the metal (5.25/5.11/4.93 vs 4.57/4.47/4.54 Å from
Fe), and the **SiMe3 is further from the sulfonyl sulfur** (5.45/5.40/5.38 Å vs 4.64/4.43/4.59 Å). In the
R-selective orientation the assignment is reversed: SiMe3 faces the sulfonamide/SO2 wall and the phenyl
sits over the metal/Cp/CO side. So the discrimination is a *placement* decision — which of the two
substituents is presented to the electron-rich sulfonamide wall — and the energy prefers the phenyl there
by 1.6–3.3 kcal/mol. That is the structural statement the pocket selects.

How the phenyl ring is oriented relative to that wall does **not** stay constant, and I report that too
rather than smoothing it over. The angle between the phenyl plane normal and the centroid→S vector is
25.4° (R) vs 46.6° (S) at 3.10 Å and 23.9° vs 45.9° at 2.40 Å — the R-face phenyl, though farther from
sulfur, is the more nearly face-on of the two — and then reverses at 1.75 Å (29.5° vs 21.8°). A
face-on/edge-on stacking argument therefore cannot be the consistent discriminator either; what is
consistent is *which* substituent is close to the sulfur, not how its ring plane is tilted. Because the
two substituents differ in size, polarizability and shape, the preference is not reducible to a contact
count (§4.4, point 2). §4.6 then tests the obvious physical candidate — dispersion — directly from the
D3 term that ORCA prints, and finds that it does carry the preference.

### 4.6 Where the preference comes from: the D3 term carries it

The previous two subsections say what the two faces differ by, but not which energy term produces the
1.6–3.3 kcal/mol. That can be answered without any further calculation, because B97-3c prints its own
decomposition. In every job the total is

```
E(total) = E(SCF part) + E(dispersion D3) + E(SRB short-range bond-length correction)
```

and the D3 block itself is printed as `Edisp = E6 + E8 + E6(ABC)` (two-body dipole–dipole, two-body
dipole–quadrupole, and the Axilrod–Teller–Muto three-body term). Both members of a pair have the same
composition (103 atoms) and the same constrained C···H distance, so the *differences* of these four
numbers between the two faces are directly their contributions to the reported gap
(`outputs/dispersion_decomposition2.json`; the identity `Edisp = E6 + E8 + E6(ABC)` is checked to
0.01 kcal/mol in all six jobs).

Sign convention: gap = E(R) − E(S), so a positive number means that term favours the **S** face.

| r(C···H) | net gap | two-body D3 (E6+E8) | three-body D3 | total D3 | SRB | SCF remainder | D3 share |
|---|---|---|---|---|---|---|---|
| 3.10 Å | 1.63 | **+2.87** | −0.09 | **+2.78** | −0.02 | −1.13 | 170% |
| 2.40 Å | 2.83 | **+3.70** | −0.13 | **+3.58** | −0.10 | −0.65 | 126% |
| 1.75 Å | 3.25 | **+3.69** | −0.16 | **+3.53** | +0.09 | −0.36 | 108% |

(all kcal/mol; the raw per-pair numbers, including E6, E8 and E6(ABC) for each job, are in
`outputs/final_tables.json` table 12. The net gaps here are the exact differences of the two electronic
energies, 1.63 / 2.83 / 3.25; table 5 shows 1.64 at 3.10 Å because there each face is first rounded to
−8.34 and −9.98 and then subtracted. Both are quoted, and the 0.01 kcal/mol is rounding, not
disagreement.)

Read plainly: **the D3 dispersion term favours the S face by 2.8–3.6 kcal/mol, which is more than the
whole net gap, while everything in the SCF part — electrostatics, exchange, charge transfer, the
semi-local correlation — favours the R face by 0.4–1.1 kcal/mol.** The Axilrod–Teller–Muto three-body
term is small and of the *opposite* sign (0.09–0.16 kcal/mol for R), and the short-range bond-length
correction is ≤ 0.10 kcal/mol. The predicted configuration is therefore decided by the dispersion correction: at the
B97-3c level the two faces are close to balanced on the SCF surface and the aryl/sulfonamide dispersion
tips them.

Turned round, that is a sharp and falsifiable statement: **at these geometries a dispersion-free
evaluation of the same structures would place the R face lower by 0.36–1.13 kcal/mol and would predict the
(R) alcohol.** The (S) prediction is therefore a genuine consequence of including D3 dispersion, not a
detail of the geometry optimisation, and the calculation that would discriminate is a functional with
different or no dispersion (which this work did not run). The two terms also move in opposite directions
along the transfer coordinate: the D3 preference for S rises from 2.78 at 3.10 Å to 3.5–3.6 at the two
shorter distances, while the SCF preference for R shrinks from 1.13 to 0.65 to 0.36 kcal/mol, so the net
gap widens from 1.63 to 3.25 kcal/mol as the hydride approaches. That is consistent with the
constrained-scan barrier also being lower on the S face, and it is the reason the *late* points are the
cleanest discriminator.

Two honest limits on this statement, and one check:

* **The decomposition is arithmetically exact but not fragment-resolved.** E6 and E8 are summed over all
  atom pairs, including intra-fragment pairs, and the two poses are independently relaxed, so an unknown
  part of the difference is intra-fragment. `outputs/dispersion_locality.json` bounds that part: between
  the two faces the acylsilane's bond lengths change by at most 0.012 Å, its free torsions (phenyl twist,
  three methyl rotations) by at most 5°, while the C(carbonyl)–Si–C(methyl) angles differ by 15.6–17.5°
  (up to 20.8° if every substrate bond angle is included) and the catalyst framework relaxes by 0.22–0.46 Å
  RMSD. A fragment-resolved energy decomposition — which
  this work did **not** do — would be needed to split the 2.9–3.7 kcal/mol into inter- and intra-fragment
  pieces. What *is* established is that the total D3 term, not the SCF part, carries the preference.
* **It makes the prediction conditional on the dispersion model.** Two-body D3(BJ) with B97-3c's
  parameters is the whole of the effect, so a method with different dispersion (or none, as in a
  dispersion-free GGA) would not necessarily reproduce the sign. This is a property of the calculation,
  and it is the honest reason the computed gap is quoted as an electronic-energy difference and not as a
  prediction of the measured er.
* **Check that the numbers are not an artefact of the terms being large.** Each dispersion correction is
  −0.362 to −0.380 Eh (≈ −228 to −239 kcal/mol) and the face-to-face differences are 0.0044–0.0057 Eh, i.e.
  1.2–1.6% of the terms being subtracted. That is small but far above the print precision (10⁻⁶ Eh in the
  reported corrections, 10⁻⁹ Eh in the totals) and it is reproducible: the differences have the same sign
  and nearly the same size at all three distances, which is what a smooth geometric effect looks like and
  not what rounding noise looks like.

### 4.7 Table 7 — absolute configuration, assigned from explicit structures

CIP priority at the carbinol carbon: **Si (Z=14) > O (Z=8) > C(aryl) (Z=6) > H (Z=1)**.

| structure | RDKit bond perception | validated geometric test | formula | SMILES |
|---|---|---|---|---|
| product_R.xyz | R | R | C10H16OSi | `[H]O[C@@]([H])(c1ccccc1)[Si](C)(C)C` |
| product_S.xyz | S | S | C10H16OSi | `[H]O[C@]([H])(c1ccccc1)[Si](C)(C)C` |

The geometric test (rotate the lowest-priority substituent to −z, take the sign of the projected triangle
1→2→3) was **validated against RDKit on both DFT-optimised products** before being applied to the
transfer geometries; that validation is what licenses its use on the encounter structures, where no
molecule exists yet. Applied to the poses it gives faceA → **R**, faceB → **S**, at both 3.10 and 2.40 Å
and again at the corrected 1.75 Å late points. Since the S face is the lower one at every distance:

> **Predicted favoured product: (S)-phenyl(trimethylsilyl)methanol.**
> Carbinol carbon S; substituents H, OH, SiMe3, phenyl; CIP Si > O > C(aryl) > H.

---

## 5. Electronic state

The precatalyst starts at multiplicity 1 as supplied (author-model boundary, not a measurement). Every
later species was checked for a competing triplet:

| quantity | value |
|---|---|
| I1 triplet at the singlet geometry (vertical) | **+22.29** kcal/mol |
| I1 adiabatic triplet − singlet, E(CPCM) | **+21.12** kcal/mol |
| I1 adiabatic triplet − singlet, G(298, gas) | **+17.51** kcal/mol |
| P1 triplet at the singlet geometry (vertical) | **+54.78** kcal/mol |
| I1t lowest vibrational mode | 12.38 cm⁻¹, 0 imaginary |

The triplet single points were run with UKS, multiplicity 3, and `⟨S²⟩ = 2.089` (essentially pure triplet
with minor contamination); the singlets are closed-shell RKS. The triplet is 17–22 kcal/mol above the
singlet at every level examined, and the triplet minimum has a different coordination (η4 with Fe–C
2.14–2.26 Å and only 16 e on an Fe(0) count). The whole pathway reported here is therefore **a
conditional closed-shell singlet pathway**, stated as such. No spin-crossing rate is claimed — the
vertical and adiabatic gaps above are energetics of two minima, not a crossing probability, and no
minimum-energy-crossing point was located.

---

## 6. Numerical summary of the electronic ladder

E(CPCM, 0 K) kcal/mol, referenced to I1 + H2 + substrate:

| point | ΔE |
|---|---|
| I1 + H2 + sub (resting state) | 0.00 |
| A1 + sub (after H2 heterolysis) | −8.32 |
| encounter R, 3.10 Å | −16.67 |
| encounter S, 3.10 Å | −18.30 |
| R, 2.40 Å | −13.74 |
| S, 2.40 Å | −16.57 |
| R, 1.75 Å | −4.44 |
| S, 1.75 Å | −7.69 |
| A2 + prodR (separated) | −18.20 |
| A2 + prodS (separated) | −18.20 |

In this purely electronic ladder the late points lie *below* the resting state, because binding dominates
at 0 K. The Gibbs ladder is the different object that identifies the bottleneck (§2.3), and the two must
not be conflated: the +7.6 kcal/mol of −TΔS in T2 is what lifts the real path above the resting state.

---

## 7. What was not obtained, and why

### 7.1 Full-ligand model

The 97-atom C_A precatalyst was built (`outputs/qc_geometry.json` lists six conformers with Fe–C(CO)
1.79 Å and no short contacts) and a B97-3c/CPCM optimisation was submitted as
`outputs/execution_jobs/job_9fce31d4f3d045a5b31fa3c4408eaff4` (deck `p_recat_opt.inp`). It **aborted
during the initial guess** with ORCA's `Diagonalization failed with error code: -5` in GUESS, produced no
energy, and was not retried. Consequence: all energetics use the truncated M1 model. A probe was run to
bound the effect — in all five relaxed poses the acylsilane never comes closer than **5.017 Å** to a para
carbon of a sulfonamide aryl ring, **4.201 Å** to the probe point where the omitted 4-phenyl ring would
sit, and **4.462 Å** to any aryl-ring carbon. The truncation reshapes the far wall of the pocket, not the
part the substrate touches, so it is unlikely to reverse the sign of the discrimination; it certainly
prevents any quantitative claim about the magnitude, and it cannot be used to argue that the distal biaryl
is irrelevant for the real catalyst.

### 7.2 Frequency calculations

Every species used in the thermodynamics has an analytic harmonic Hessian with **zero imaginary
frequencies** (P1 15.79, I1 16.22, I1t 12.38, DH 16.14, A1 9.78, A2 16.07, sub 18.62, prodR 29.72,
prodS 29.54 cm⁻¹ as the lowest real modes; Me3NO 228.85, Me3N 264.21, CO2 657.02, CO 2143.62, H2
4369.71). The Hessians are gas phase at the CPCM geometries because the CPCM analytic Hessian job
(`M1_A1_freq_cpcm.inp`) exceeded the 28 GB process-group limit. The encounter structures and constrained
scan points are **not** stationary points and carry **no** frequency check — they are constrained
electronic energies, and are labelled as such everywhere.

### 7.3 Transition structures

No genuine hydride-transfer saddle point was located. The six scan points are constrained
optimisations at fixed C···H distance; the "barrier proxies" of §4.2 are differences between two of them,
explicitly **not** frequency-verified transition states and **not** free-energy barriers. Two
saddle-point guesses were built (a six-membered array and a hydride-first orientation) but both scored as
clashing (best scaled contacts 0.473 and 0.646) and were not optimised, because the geometry search
already showed the array cannot exist. This is why the enantioselectivity statement is a comparison of
diastereomeric energies, not of ΔΔG‡.

### 7.4 Kinetics

No concentration–time data were supplied, so no rate constant, turnover frequency or order in substrate
is reported. K_eq values in table 2 are thermodynamic ratios from ΔG, not measured constants.

### 7.5 Other limitations

* One conformer per face; conformer averaging of the acylsilane orientation (rotation about C=O, rotation
  of SiMe3) was not enumerated beyond the two 180°-related faces.
* Solvent is a continuum (CPCM(toluene)); explicit toluene is not in the model, and the experimental
  medium is 0.3 mL toluene for 0.2 mmol substrate (~0.67 M), far from ideal-gas standard state.
* The gas-phase Hessian gives ideal-gas translational entropy for every species, so absolute ΔG values
  carry an error of a few kcal/mol even though differences within a stoichiometric step largely cancel.
* B97-3c is a composite GGA; it does not resolve dispersion-driven conformational fine structure at the
  1 kcal/mol level at which the two faces differ.
* The steric account does not by itself explain the energy (§4.4–4.5): the S-selective pose does not have
  fewer intimate contacts than the R-selective one, so the group-resolved contact analysis locates the
  tight corner but not the term that pays for it. §4.6 supplies that term — the D3 dispersion correction
  — but only as a total: E6 and E8 run over all atom pairs and the two poses are independently relaxed, so
  the split into inter-fragment (orientation) and intra-fragment (relaxation) parts is unknown, and no
  fragment-resolved energy decomposition was carried out. The Si–C(methyl) angles at silicon differ by up
  to 17° between the faces, so the intra-fragment part is not negligible. A further consequence is that
  the sign of the predicted configuration is tied to the D3(BJ) model inside B97-3c.
* No attempt was made to convert the electronic-energy gap into an activation free-energy difference, and
  no conformer averaging was done over the SiMe3 rotation or the phenyl twist (both of which differ between
  the faces by up to 5° in the relaxed structures).
* **Two analysis errors were found in the contact bookkeeping and are recorded rather than hidden.**
  (i) The first group partition grew the phenyl ring by nearest-neighbour distances, which absorbed the
  carbonyl carbon into "phenyl", and assigned catalyst atoms by distance to Fe, which merged 49 atoms into
  one class; its numbers were withdrawn (`outputs/contact_partition_relaxed.json`, kept unchanged). (ii)
  The replacement searched rings over all heavy atoms, so the exhaustive five-membered-cycle search found
  `C1–C2–C17–C22–Fe`, a ring *through the iron*: the cyclopentadienone ring was never perceived and the
  ring carbons fell into a catch-all class (`outputs/contact_partition_v3.json`, kept unchanged). The
  final version (`code/contact_partition_v4.py`) restricts ring search to C/N/O/S and asserts the metal is
  in no ring, the ring sizes, the ring-fusion pattern and the 31-carbon bookkeeping; it reproduces the same
  atom–atom contacts with correct group labels. The numeric conclusions of §4.4 are unchanged by the
  repair, because the closest pairs were never in the mislabelled groups.
* The first version of the orientation table (§4.5) labelled the ∠O=C···H approach angle at the carbonyl
  carbon as "the angle between the C=O axis and the Fe–H bond". That is wrong: the two differ by up to
  20° (110.7° vs 90.3° on the R face at 3.10 Å). Both are now computed and tabulated separately
  (`code/face_discriminators_v3.py`), and no conclusion depends on the mislabelled one.
* No tunnelling, no recrossing, no Boltzmann averaging over the constrained coordinate.
* C_B is used only as observational context; nothing computed here is a claim about C_B.

---

## 8. Resource use (actual)

The counts below are a frozen snapshot: every job whose `status.json` existed when the audit archive was
packed, all of them terminal, up to the cut-off `2026-11-09T14:26:12Z`. The workspace holds more job
directories than that, because the analysis work continued after the snapshot: the later jobs are audit
re-runs, the dispersion decomposition of §4.6 and successive consolidations of the same tables. They are
deliberately outside the counts rather than being counted as successes, and none of them changes a number
in this report — each one reads the same archives and recomputes the same tables from them. The per-job
record of every one of them is in `outputs/execution_jobs/<job_id>/status.json`.

| item | value |
|---|---|
| job directories | **145** (55 native ORCA, 90 programmable analysis) |
| job status | **106 success, 33 failed, 6 cancelled** |
| ORCA wall time (jobs printing `TOTAL RUN TIME`) | 291 333 s = **80.9 h** |
| ORCA core-hours at 8 processes | ≈ **647** (upper bound; not every stage parallelises) |
| peak single-calculation memory | 7 056 MB |
| retained scratch | 34 GB under `outputs/execution_jobs/`, plus a 35 MB consolidated log archive |

Failure modes, all recorded rather than hidden:

* **9 ORCA memory-limit terminations** — six at the 14 GB process-group cap and one each at 16, 28 and
  32 GB. Most were relaxations that had already printed `THE OPTIMIZATION HAS CONVERGED` and their final
  energy and then died in the memory-hungry frequency/property stage appended to the same deck; those
  geometries and energies are complete and were used. The genuine out-of-memory cases were resubmitted as
  4 processes × 7 500 MB instead of 8 × 1 700/3 000 MB.
* **4 ORCA input errors** — a deck with a duplicated `Opt` keyword, rejected immediately with
  `UNRECOGNIZED OR DUPLICATED KEYWORD(S) IN SIMPLE INPUT LINE: OPT`; fixed by editing the deck.
* **1 ORCA input error** — a first A2 starting structure built as "A1 minus the CpO–H proton" had
  76 atoms and therefore 347 electrons at multiplicity 1:
  `multiplicity (1) is odd and number of electrons (347) is odd -> impossible`. That construction was
  wrong: the true hydride-transfer product is the 75-atom `(η4-C5H4O)Fe(CO)2` fragment, the same atom
  count as I1 — which is exactly what §2.1 then confirmed geometrically. The optimisation was rerun from
  a 75-atom structure and converged.
* **6 superseded cancellations** — three replaced by better starting structures after a geometry check,
  three abandoned when the CPCM analytic Hessian proved to need more memory than the budget allows (hence
  all thermochemistry uses gas-phase Hessians at CPCM geometries).
* **1 ORCA initial-guess failure** — the first S-face point at r(C···H) = 1.75 Å
  (`HY_faceB_r175.inp`) died with `Diagonalization failed with error code: -5` in GUESS and produced no
  energy; it was replaced by a rigid translation from the converged 2.40 Å geometry
  (`HYr2_faceB_r175.inp`, +0.64 kcal/mol), which is the value used.
* **19 analysis-script failures** (`Program exited with status 1`), each a bug or contract error in my own
  analysis code, each corrected and resubmitted under a new submission key. The audit names them from the
  last diagnostic line of their `stderr.log` instead of leaving them as "status 1": three
  `IndexError: list index out of range`, two `ValueError: min() arg is an empty sequence`, one
  `RuntimeError: no geometric solution for the six-membered array` (the grid search that later returned zero
  viable candidates instead of raising — this failure is itself part of the evidence for §4.4), one
  `RuntimeError: substrate carbonyl not found`, one `KeyError: 'I1'`, one `KeyError: 'faceA_r310'`, one
  `NameError: name 'runau' is not defined`, one `TypeError: unsupported operand type(s) for -: 'list' and
  'list'`, one `TypeError: d() missing 1 required positional argument`, one
  `IndexError: arrays used as indices must be of integer (or boolean) type`, and six assertion failures
  from the self-tests of the group-partitioned contact analysis — `([1, 71, 73], [0, 72, 74])` (the Cp
  carbonyl mistaken for a terminal CO), `('orphan hydrogen', 75)` (the Fe–H bond longer than the 1.25 Å
  attachment cut-off), `[88, 86, 78, 87]` (the carbonyl carbon counted as a methyl), `(5, False)` and
  `(6, True)` (ring-size and ring-fusion labelling) and the full group counter of v4. Those assertion
  failures are the reason the final partition is trustworthy: the checks fired on real errors.

---

## 9. Conclusions

1. C_A hydrogenates Ph–C(=O)–SiMe3 by **sequential metal–ligand bifunctional catalysis**: Me3NO
   decarboxylation → 16 e η4-Cp=O resting state → η2-H2 adduct → H–H heterolysis giving
   `(η5-C5H4OH)Fe(H)(CO)2` → hydride to the carbonyl carbon with proton delivery to oxygen → return to the
   resting state, one H2 per turnover, cycle closure −0.02 kcal/mol.
2. The **turnover bottleneck is the H2 heterolysis** (+5.95 kcal/mol at 298.15 K/1 atm, +4.96 at
   353.15 K/30 atm) — conditional on H2 pressure, on the presence of the CpO–H, and distinct from the
   local hydride-transfer barrier (10.6–12.2 kcal/mol) and from the (favourable) reaction free energy.
3. The **outer-sphere concerted transfer is sterically impossible** in this catalyst (H···H 4.4–4.7 Å,
   cavity radius 1.25 Å, 82 800 grid candidates all clashing), so the observed bifunctionality is
   sequential, not concerted.
4. The **predicted favoured configuration is (S)** — (S)-phenyl(trimethylsilyl)methanol, carbinol CIP S,
   Si > O > C(aryl) > H. The S-delivering approach is lower by 1.64 / 2.83 / 3.25 kcal/mol at C···H =
   3.10 / 2.40 / 1.75 Å, and its constrained-scan barrier is 1.61 kcal/mol smaller; the measured 86:14
   corresponds to 1.27 kcal/mol at 353 K, the same sign and order. The gap is dispersion-driven (§4.6):
   the printed D3 term supplies +2.8 to +3.6 kcal/mol for S while the SCF part opposes it by 0.4 to 1.1.
5. The discrimination is **orientational — which substituent the pocket presents to the sulfonamide wall —
   and not a single steric clash**, and it is carried by **dispersion**. In the lower (S) orientation the
   phenyl ring is the group held against the sulfonyl/sulfonamide side (5.0 Å from the nearest sulfonyl S
   versus 6.0–7.7 Å on R) and away from the metal (5.25 vs 4.57 Å from Fe), SiMe3 sits toward the metal and
   the Cp/CO side (4.96 vs 5.73 Å from Fe; 5.45 vs 4.64 Å from sulfonyl S), and the hydride approaches at a
   wider ∠O=C···H angle (102° vs 90°). The
   S pose is however *not* the less crowded one (S 11 versus R 11 intimate contacts at 1.75 Å, S 5 versus
   R 4 at 2.40 Å, and 11 of the 15 systematically differing group pairs are tighter on R), and the
   phenyl-plane tilt relative to that wall does not keep a consistent sign. The 1.6–3.3 kcal/mol is
   therefore not a steric count. Decomposing each pair's total into B97-3c's printed correction terms
   (§4.6) shows that the D3 dispersion term favours S by 2.8–3.6 kcal/mol — more than the whole gap —
   while the SCF part favours R by 0.4–1.1 kcal/mol, and within D3 it is the two-body term (E6 + E8)
   that does the work while the three-body ATM term slightly favours R. So the preference is
   *dispersion-driven*, it is consistent with the aryl/SO2 wall meeting the phenyl rather than the SiMe3
   (the placement §4.5 identifies), and its sign is tied to the dispersion model. A fragment-resolved
   decomposition that would localise it to specific groups was not carried out, and that is the main
   reason the computed gap is quoted as an electronic-energy difference and not as a prediction of the er.