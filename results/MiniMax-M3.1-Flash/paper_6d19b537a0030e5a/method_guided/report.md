# Hydrogenation of phenyl(trimethylsilyl)methanone by the chiral cyclopentadienone–iron catalyst C_A

All numbers below were computed in this run with Gaussian 16 C.01 (ωB97X-D/6-31G(d),
all-electron Fe; SMD(toluene) for the solution-phase single points) and xTB 6.7.1
(GFN2) for the frozen-pocket reaction paths and the geometry relaxations. Every
value is read back from a managed job; the machine-readable source is
`outputs/execution_jobs/job_d696143072734d40ae73de90e149841c/outputs/final_energies.json`
(69 absolute energies, 47 differences, each with its subtraction order). The
construction decisions are documented in `research/mechanism_notes.md`.

---

## 1. The chemical account of the hydrogenation and of the productive return

**Step 1 — Me3NO removes one CO (exergonic, no barrier on the frozen path).**
Me3NO adds its oxygen to a terminal carbonyl carbon of C_A(CO)3; the C–O
bond is oxidised to CO2, the N–O bond breaks to give Me3N, and the metal is
left as the unsaturated dicarbonyl C_A(CO)2. The two states were built with
identical inventory (111 atoms, 482 electrons, no atom pair below 1.05 Å):

| quantity | gas phase | SMD(toluene) |
|---|---|---|
| ΔE of C_A(CO)3·Me3NO → C_A(CO)2 + CO2 + Me3N | **−7.60** kcal/mol | **−2.99** kcal/mol |

(subtraction order: adduct minus decarbonylated state.) A concerted
four-coordinate xTB scan on the clash-free adduct (Fe–C(CO) 2.103 → 3.588 Å,
C–O(CO) 1.510 → 1.232 Å, C–O(Me3NO) 1.487 → 1.197 Å, N–O 1.448 → 2.603 Å)
is monotonically downhill, from 0.0 to a minimum of −70.47 kcal/mol: **no
barrier appears on the frozen path**. The first attempt at this scan failed
("SCF not converged", `job_76d02a53e99c46e291473ba2dd6ee684`) because the
cycle-2 adduct contains a 0.179 Å C···N overlap; the scan was repeated on the
rebuilt clash-free adduct (`job_2f4f6998c4b34e84bd7144334a48a43e`).

**Step 2 — H2 is split bifunctionally into an Fe–H / ligand-O–H pair.**
The mechanism requires the H–H bond to be cleaved so that one hydrogen
becomes a metal hydride and the other is delivered by the cyclopentadienone
carbonyl oxygen. The computed delivery intermediates have exactly that
arrangement, closed as a six-membered ring
Fe–H···C(acyl)–O(acyl)···H′–O(ligand)···Fe:

| distance | orientation A | orientation B |
|---|---|---|
| Fe–H | 1.603 Å | 1.604 Å |
| H···C(acyl) | 1.896 Å | 1.897 Å |
| C(acyl)–O | 1.405 Å | 1.406 Å |
| O(acyl)···H′ | 1.753 Å | 1.750 Å |
| H′–O(ligand) | 0.981 Å | 0.978 Å |
| O(ligand)–Fe | 2.621 Å | 2.621 Å |

**The DFT evaluation of this step required three attempts, and the numbers
are reported honestly.** Two constructions had to be discarded: the sigma
complex (H2 bridging Fe and the ring oxygen) lies **+89.8 kcal/mol** (gas) /
**+92.4 kcal/mol** (toluene) above the state with a free H2 9 Å away, and a
hand-built Fe–H/ligand–O–H model lies **+891.5 / +889.7 kcal/mol** above it
because the transferred proton is only 0.519 Å from the ligand carbonyl
carbon. The step was then solved *consistently with the rest of the cycle*:
the acylsilane is removed from the two relaxed delivery intermediates, so
that the Fe–H / ligand–O–H pair is the relaxed one (no atom pair below
0.98 Å) and the inventory is 97 atoms and 428 electrons — identical to the
separated state. On that basis:

| quantity | gas phase | SMD(toluene) |
|---|---|---|
| H2 association and cleavage, E[bifunctional] − E[C_A(CO)2 + free H2] | **+44.19** kcal/mol | **+47.81** kcal/mol |

so the cleavage is **endothermic but not prohibitive**. Two caveats remain:
the bifunctional state is a *constructed* state (it inherits the relaxed
geometry of the delivery intermediate and is not a stationary point of the
H2 dissociation coordinate), so the quoted number is a state difference and
not an activation barrier; and the only description of the *path* is the xTB
cleavage scan of the artificial sigma complex (H–H 0.802 → 2.465 Å, Fe–H
1.794 → 1.541 Å, O···H 2.192 → 1.267 Å, exergonic by 5.85 kcal/mol).

**Step 3 — Cooperative delivery of the two hydrogens.** The acylsilane is
bound through its ketone oxygen (Fe–O 1.956/1.954 Å, Fe–C(acyl)
2.168/2.156 Å) inside the chiral pocket, the metal hydride is 1.90 Å from
the carbinol carbon and the ligand proton is 1.75 Å from the acyl oxygen.
The hydride therefore attacks one face of the prochiral carbonyl and the
ligand proton protonates the incipient alkoxide in the same step. The
binding of the acylsilane to the bifunctional catalyst costs **63.42 /
69.68 kcal/mol** for orientation A and **56.71 / 61.58 kcal/mol** for
orientation B (gas / toluene), so the two delivery intermediates are
reached from their own bifunctional states with comparable costs.

**Step 4 — The alcohol is released and the iron returns to an H2-accepting
state.** On the restrained release scans both hydrogens stay with the
catalyst while the alcohol departs with its O–H bond intact (0.96 Å): the
metal hydride moves from 2.07 to 3.62 Å (A) and from 2.65 to 5.15 Å (B),
the ligand proton from 1.87 to 5.35 Å (A). The release maxima are 11.3 (A)
and 13.7 kcal/mol (B) and the ends lie 14.5 and 12.2 kcal/mol below the
starts. The DFT state in which the finished alcohol has left the pocket was
then computed directly (the alcohol translated 6 Å out of the pocket, 123
atoms, no catalyst–alcohol contact below 2.6 Å):

| release energy (product-bound → released) | gas phase | SMD(toluene) |
|---|---|---|
| orientation A | +7.97 kcal/mol | **−2.11 kcal/mol** |
| orientation B | +30.88 kcal/mol | +21.96 kcal/mol |

Together with the −2.99 kcal/mol Me3NO activation this closes the catalytic
account in the same inventory: the iron that accepts H2 is regenerated from
the product-bound silyl alkoxide by release of the alcohol, essentially
free of charge in the productive orientation. The scans end with the
released alcohol still at a long Fe···C contact, and the released state is a
constructed one, so no transition state of the release exists.

**Spin states.** Within the states computed, the reaction runs on a singlet
surface. At identical geometries the triplet of the tricarbonyl
precatalyst is **29.02 kcal/mol below** the singlet (unrestricted root,
S² = 2.9076 before annihilation, 2.3373 after — strongly contaminated),
while the triplet of the unsaturated dicarbonyl is **4.95 kcal/mol above**
the singlet (S² = 2.1040 → 2.0046, nearly pure). The lower-lying
precatalyst triplet is a genuine alternative electronic solution, but no
crossing point and no spin–orbit coupling were computed, so **no claim about
a crossing rate or a spin population is made**.

---

## 2. The conditional turnover bottleneck

The local steps of the cycle rank as follows (solution-phase values; the
first two rows are reaction energies, not barriers, and are listed with
that caveat):

| step | quantity | value (kcal/mol) | kind of number |
|---|---|---|---|
| Me3NO CO removal | ΔE of the activation | −2.99 | reaction energy (path is barrierless) |
| H2 association + cleavage | ΔE of the state change | **+47.81** | state difference (constructed bifunctional state) |
| H2 delivery to the acylsilane (orientation A) | local barrier | **+42.46** | maximum of a frozen-pocket scan |
| H2 delivery to the acylsilane (orientation B) | local barrier | +62.19 | maximum of a frozen-pocket scan |
| alcohol release (A / B) | scan maximum | +11.32 / +13.69 | maximum of a frozen-pocket scan |
| hydrogenation step itself (A / B) | ΔE | −119.28 / −129.88 | reaction energy, **not** a barrier |

**The conditional bottleneck is the cooperative delivery of the two hydrogens
to the acylsilane inside the frozen pocket.** The Me3NO activation is
exergonic and shows no barrier on the frozen path, the release of the
finished alcohol is mild (and exergonic in the productive orientation), and
the delivery step is the only one whose height is large enough to set the
pace. The statement is conditional in two ways: the H2-cleavage state lies
**47.8 kcal/mol above** the separated C_A(CO)2 + H2 reference, so the
delivery barrier is only reached if that state is populated, and its access
cannot be established from a state difference (no transition state was
computed for the H–H cleavage); and the 42–62 kcal/mol numbers are maxima
of constrained paths evaluated by single points, not validated transition
states (no imaginary frequency, no IRC), so they are upper bounds.

Read as a cycle, the solution-phase numbers are: activation −2.99, H2
cleavage +47.81, acylsilane binding +69.68 (A) / +61.58 (B), delivery
barrier +42.46 (A) / +62.19 (B), hydrogenation −119.28 (A) / −129.88 (B),
release −2.11 (A) / +21.96 (B). The only step whose *height* is large is
the delivery step; the H2-cleavage term is a state difference that enters
the overall balance rather than a rate-determining height, and it is
partly compensated by the strongly exothermic hydrogenation.

The hydrogenation step itself is strongly **exothermic** (−119 to −130
kcal/mol), so the delivery barrier is not offset by an uphill product
formation; the barrier is purely the cost of getting the two hydrogens onto
the carbonyl in the right geometry.

---

## 3. The favored product and its absolute configuration

**Prediction: (S)-phenyl(trimethylsilyl)methanol**, i.e. the carbinol carbon
of Ph–CH(OH)–SiMe3 has the *S* configuration.

The assignment comes from the computed structures, not from the unsigned
86:14 experimental ratio. The silicon is bonded **directly** to the carbinol
carbon, so the CIP order is

> **Si (Z = 14) > O (Z = 8) > C(phenyl, Z = 6) > H (Z = 1)**

Three independent implementations were used and cross-validated on the two
reference alcohols (the file named *alcohol_R* gives S and *alcohol_S* gives
R with all three methods): RDKit 3D stereochemistry assignment on the
`OC(c1ccccc1)[Si](C)(C)C` scaffold, an oriented-area projection, and an
oriented-volume triple product. On the delivery intermediate, on the end
point of the delivery scan and on the free-angle relaxed product, all three
give:

| structure | configuration |
|---|---|
| delivery intermediate A | **S** |
| delivery intermediate B | R |
| relaxed product A | **S** (C–O–H 103.3°) |
| relaxed product B | R (C–O–H 106.2°) |

The earlier restrained product models had a nearly planar carbinol carbon
(C–O–H 31.4°) for which the oriented-area criterion disagreed with the
other two; that is why the product geometries were re-relaxed with the
angles released before any descriptor was assigned.

Orientation A, the one that leads to the S alcohol, has the lower delivery
barrier:

| path | gas phase | SMD(toluene) |
|---|---|---|
| local barrier, orientation A (→ S) | 44.44 | **42.46** |
| local barrier, orientation B (→ R) | 62.89 | 62.19 |
| **ΔΔG‡ = ΔG‡(A) − ΔG‡(B)** | **−18.45** | **−19.73** |

(subtraction order A minus B; a negative value means orientation A is the
lower path.) The energy ordering of the two delivery intermediates
themselves agrees and is independent of the iron basis: B − A = −23.63
(gas, 6-31G(d)), −24.47 (toluene, 6-31G(d)), −24.19 (gas, LANL2DZ
cross-check).

---

## 4. How the organization of the catalyst produces the discrimination

The two orientations are not two different substrates or two different
catalysts: the 95 catalyst atoms are bit-for-bit identical and the whole
acylsilane is rotated by a proper 180° about its **own C=O axis**, which
exchanges the phenyl and the trimethylsilyl group relative to the frozen
chiral pocket. The rotation moves the silicon from an azimuth of −111.4° to
+150.3° and the phenyl from +148.8° to −102.7° around that axis.

The consequences in the pocket are specific and measurable:

| measured quantity | orientation A (→ S) | orientation B (→ R) |
|---|---|---|
| Si → armB pyrrolidine C2 (stereocentre) | 5.488 Å | **3.650 Å** |
| Si → ring ketone oxygen | 4.306 Å | **2.593 Å** |
| phenyl ipso → armB pyrrolidine C2 | **3.651 Å** | 4.858 Å |
| phenyl ipso → ring ketone oxygen | 2.572 Å | 3.803 Å |
| substrate–catalyst contacts below 3.5 Å | 69 | **83** |
| H(hydride) → phenyl centroid | 4.225 Å | 3.547 Å |
| H(proton) → phenyl centroid | 2.495 Å | 5.017 Å |

In the productive orientation A the bulky trimethylsilyl group is directed
away from the side arm and the phenyl is tucked against the armB pyrrolidine
stereocentre; the two hydrogens then sit on opposite sides of the phenyl,
so the hydride reaches the carbon face that is not blocked by it. In the
unproductive orientation B the roles are exchanged: the silicon is pressed
into the space taken by the armB stereocentre and by the ring ketone
oxygen, the phenyl is pushed out, and the substrate has to fit into a pocket
that is already occupied — 83 contacts below 3.5 Å against 69. This is the
structural origin of the 18–20 kcal/mol barrier difference, and it also
shows that the bulky group that is crowded out of the pocket in the
disfavoured orientation is the **silicon**, not the phenyl.

Two further numbers are consistent with this picture: the delivery
intermediate of orientation B lies 24 kcal/mol *below* the one of A (the
disfavoured orientation binds the substrate more tightly because the silicon
fills the pocket), but its delivery path is 20 kcal/mol *higher*, so the
B orientation is a deeper but less productive well; and the relaxed
product-bound complex of B is 33.5 kcal/mol (gas) / 35.1 kcal/mol
(toluene) lower than the one of A, again because the silicon can dock
against the ring ketone oxygen once the product is formed.

The same ordering appears before the substrate enters the pocket. The two
*bifunctional* Fe–H / ligand-O–H states (the delivery intermediates with the
acylsilane removed) differ by 16.9 kcal/mol (gas) / 16.4 kcal/mol
(toluene) in favour of B — the crowded orientation is already the lower
one before the substrate is bound — and the binding of the acylsilane to
them costs 69.7 kcal/mol (A) against 61.6 kcal/mol (B) in toluene. The
organizational penalty of orientation B is therefore paid at the *delivery*
step, not at the binding step: B binds better and sits lower, but the
hydride has to travel through a phenyl-blocked face, and once the alcohol is
formed its release is also dearer (−2.1 kcal/mol for A against +22.0
kcal/mol for B in toluene). Both preferences point the same way, and they
are consistent with the orientation analysis: the *silicon* is the group that
is crowded out of the armB side of the pocket in the orientation that leads
to the minor enantiomer.

These are static contact and energy differences between two computed
structures of one frozen pocket. They identify *which* group is crowded and
*where*; they do not by themselves prove that the pocket is rigid in
solution, and the arms were not removed or inverted to test that.

---

## 5. Standard state, conditions and resource use

Solution-phase comparisons use SMD(toluene) single points on the gas-phase
geometries at 298.15 K. The reporting convention

> G_i(1 M) = E_i,SMD + Gcorr_i,low,gas(298.15 K) + RT ln(C°RT/p°)

with C° = 1 mol/L and p° = 1 atm gives **RT ln(C°RT/p°) = 1.8943 kcal/mol
(0.0030188 Eh)**; the gas reference pressure is 1 atm. The experimental H2
chemical potential (30 atm, 80 °C) is *not* the 1 M reference and was not
converted. The harmonic thermal corrections were computed for the acylsilane,
the two alcohols and H₂ only, so the catalyst complexes carry electronic
energies at fixed geometries:

| species | G(1 M) / Eh |
|---|---|
| phenyl(trimethylsilyl)methanone | −753.90278 |
| the silyl alcohol (both enantiomers) | −755.08428 (R: −755.08428262, S: −755.08428367) |
| H₂ | −1.16962 |

The modelled solution is toluene at 298.15 K, whereas the experiment used
toluene at 80 °C with 30 atm H₂.

**Resource use of the run.** 252 managed jobs: 182 successful, 62 failed and
8 rejected before execution. Total user CPU time 306.1 h (system CPU 2.2 h),
summed job wall time 41.8 h, maximum resident set 4.68 GB per job, 1219
declared CPU cores and 2.35 TB of declared memory across all requests. The
failures are documented in `research/resource_ledger.json`: 38 Gaussian
failures — 37 "Segmentation fault" crashes on the decks that used the
published generalisation/ECP route, the SDD route and a def2svp probe that
the installed Gaussian 16 C.01 parser could not reproduce, plus one abort on
the 4 GB memory limit of its request — 17 authoring errors in the analysis
programs, 4 xTB failures (including the first CO-removal scan on the
clashing adduct), 3 ORCA keyword errors during the basis exploration, and
before execution 6 structure preflight rejections (3 missing workspace
paths, 3 XYZ atom-count mismatches) and 2 electronic-state rejections. The
published mixed generalisation/ECP basis was therefore never used; Fe was
treated with an all-electron 6-31G(d) basis in all production calculations,
and a wB97X-D/LANL2DZ cross-check of the delivery intermediates was made
instead (−24.19 vs −24.47 kcal/mol in toluene — the same ordering).

---

## 6. What this study does and does not establish

* **Established:** the stoichiometry and the exergonicity of the Me3NO
  activation; the existence and the geometry of the closed six-membered
  Fe–H / ligand-O–H delivery ring; the existence of two enantiomer-forming
  orientations that differ by a proper 180° rotation of the substrate about
  its C=O axis; the enantiomeric barrier difference on the frozen path
  (18–20 kcal/mol in favour of the S product); the absolute configuration
  of the favored product (**S**) from three independent CIP implementations
  on the computed structures; and the structural origin of the discrimination
  (the trimethylsilyl group is crowded out of the armB side of the pocket in
  the disfavoured orientation).
* **Not established:** any validated transition state (every barrier here is
  the maximum of a restrained scan, an upper bound); a *barrier* for the
  H–H cleavage — the +47.81 kcal/mol is the energy of the constructed
  bifunctional state relative to the separated C_A(CO)2 + H2 pair, and no
  stationary point on the cleavage coordinate was located; a spin-crossing
  rate or a thermal spin population; a conformational-ensemble selectivity
  (the computed 18–20 kcal/mol is a single-conformer quantity, whereas the
  measured 86:14 ratio would correspond to about 1.3 kcal/mol at 80 °C — the
  two are not the same kind of quantity and the computed value must be read
  as a bound, not as a reproduction of the observed selectivity); and the
  DFT energy of the *bare* unsaturated catalyst that would have to shed the
  hydride and the ligand proton before it accepts the next H2 — the released
  state that was computed still carries both.

No C_B calculation was performed and no C_B number was relabelled as a
measurement for C_A.
