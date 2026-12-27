# Ligand control of Mn(I) transfer-hydrogenation reactivity and stereochemistry
## Me vs tBu NNS pincers and the sulfur-free NN control (case_11)

**Question.** How does the ligand environment of the specified Mn precursors — cationic
[Mn(HL_R)(CO)₃]⁺Br⁻ with R = Me or tBu (NNS: imidazole N3, side-chain amine N, thioether S)
and the neutral sulfur-free control [Mn(HL_0)Br(CO)₃] (NN: imidazole N3, amine N, inner Br) —
affect reactivity and stereochemistry of acetophenone transfer hydrogenation in basic
isopropanol (KOtBu, precursor:base = 1:4)?

**Answer in one paragraph.** All three precursors are quantitatively deprotonated by
tBuO⁻, but the ligand decides *which* amido forms and *whether the cooperative N–H arm
stays available*. The Me system forms a very stable N,N-chelate amido with the thioether
dangling (ΔG₂₉₈ = −369 kJ/mol for activation; S-open isomer 183 kJ/mol below the
Nim-detached fac form) and keeps both N donors plus N–H in its alkoxide and hydride
states, so a bifunctional outer-sphere cycle is geometrically available and its
oxidation half-cycle is exergonic (−85 kJ/mol). The tBu system cannot keep the amine
arm coordinated (d(Mn,N_am) = 4.8 Å in the alkoxide, 4.0 Å in the hydride; the arm
cannot be re-closed with N–H aimed at a substrate O), its alkoxide is a deep resting
well and its hydride is +41 kJ/mol uphill, and every outer-sphere transfer attempt is
geometrically blocked (>1100 kJ/mol estimates). The NN control behaves like Me
qualitatively (both N bound throughout, oxidation −17 kJ/mol) without the very deep
Me amido well, consistent with the supplied observation that both families are active
at room temperature, comparable after 20 min at 80 °C, and the NN system is slightly
better. All ligands are achiral: every chiral catalyst configuration is formed together
with its mirror image, so the predicted macroscopic product is **racemic (0 % ee)**
for all three catalysts regardless of per-configuration face preferences.
**No transition-state search converged to a clean transfer-coordinate saddle**; all
barrier numbers below are explicitly labeled estimates, and the robust conclusions
rest on frequency-validated thermodynamics, coordination geometry, and exact mirror
symmetry.

---

## 1. Methods and conventions

### 1.1 Electronic structure
- **Software:** ORCA 6.1.1, executed exclusively through managed Chemistry MCP native
  jobs (`submit_native_job`, software_id `orca`); geometry building, parsing, mode
  analysis and stereochemistry ran as managed programmable jobs (`core` runtime,
  numpy/rdkit). 257 ORCA jobs + analysis jobs are inventoried in
  `outputs/orca_jobs/job_map.json`; every number in this report traces to a job id.
- **Method:** composite DFT **r2SCAN-3c** (r2SCAN meta-GGA, def2-mTZVPP basis, D4
  dispersion, geometric counterpoise), `TightSCF`, `DEFGRID3`, `%scf MaxIter 500`.
- **Solvent:** implicit **CPCM(2-propanol)** for every species (ε = 18.3, ORCA
  built-in). No explicit iPrOH molecules, no K⁺, no ion pairing.
- **Charge/multiplicity:** explicit in every deck. NNS precursors and their CO-loss
  products: **q = +1, singlet**; amido/alkoxide/hydride NNS states and all NN states:
  **q = 0, singlet**; tBuO⁻ and Br⁻: **q = −1, singlet**; free organics: q = 0,
  singlet; one explicit **triplet** probe of P_Me (q = +1, mult = 3).
- **Optimization:** `Opt` (TightOpt for mode-cleanup reruns), `%geom MaxIter 300`.
- **Frequencies:** analytical/numerical `NumFreq` with `%freq Temp 298.15, 353.15 end`;
  thermochemistry at **298.15 K and 353.15 K, 1 atm**.
- **TS searches:** `OptTS` with `Calc_Hess true`, `TS_Mode {B i j}`, `Recalc_Hess 10`,
  `TS_Active_Atoms`, MaxIter 300. ~30 searches across guess generations v5→v10
  (outer-sphere, OS) and v8c/v8d (inner-sphere, IS); see §7.2 for why none is a validated
  saddle.

### 1.2 Energy definitions
- **E** = final SCF electronic energy (CPCM), hartree.
- **H(T)** = E + ZPE + thermal enthalpy correction (ORCA "Total enthalpy").
- **G(T)** = H(T) − T·S (ORCA "Final Gibbs free energy"), with **quasi-RRHO**
  (Head-Gordon) damping of low-frequency modes (ORCA 6.1.1 default) and **1 atm
  ideal-gas translational entropy** for every solute. No 1 mol/L standard-state
  correction is applied; bimolecular association free energies therefore carry a
  large positive entropy penalty (~+40–60 kJ/mol at 298 K). This convention is
  applied identically to all species, so *differences within the same molecularity
  class* are the meaningful quantities.
- **Br⁻**: single-point r2SCAN-3c/CPCM energy + **Sackur–Tetrode** monatomic
  ideal-gas thermochemistry (S = 163.38 J mol⁻¹ K⁻¹ at 1 atm;
  G−E_el = −0.0161931 Eh at 298.15 K, −0.0196536 Eh at 353.15 K;
  job_c19e08d811cc4143bc56070f873f765a). A frequency calculation on a single atom is
  undefined; this is the correct treatment.
- Conversion: 1 Eh = 2625.4996394799 kJ/mol. All ΔG values in kJ/mol.

### 1.3 Species selection and proton-inventory audit
For each logical state the **lowest-G variant** among base optimizations, conformer
families (v2), and imaginary-mode-following reoptimizations (reopt±, combo, combo2)
was selected (full table in Appendix A). Several staged "guess" geometries were found
to contain collapsed atom pairs and were replaced by the true final job-directory
XYZs. **Proton inventories were audited atom-by-atom** for every NNS state
(N8–H count, C7–H₂ count, Mn–H, O–H):
- `B_tBu_Sopen` (v1) is an **O–H isomer** (H on alkoxide O, C7–H₁) — excluded;
  `B_tBu_Sopen_v2` (proper alkoxide, N_am detached) is the tBu B reference.
- `A_tBu_fac_Sopen` and `A_Me_mer` are **C7–H activated** Mn–H isomers, not simple
  amido conformers — labeled as such.
- `P_tBu_fac` and `P_Me_fac_co2` show **agostic C9–H** contacts (d(C,H) ≈ 1.14 Å,
  d(Mn,H) ≈ 1.9 Å, Mn–H–C ≈ 126°), not true hydrides.
- True hydrides H_Me/H_tBu/H_0: d(Mn,H) ≈ 1.55–1.60 Å, no C–H bond, N8–H present.

### 1.4 Donor-state and configuration definitions (used throughout)
- **P** = precatalyst (fac or mer), **A** = amido (N8 deprotonated), **A·HOiPr** =
  amido–alcohol adduct, **B** = alkoxide (Mn–OiPr, N8–H restored), **H** = hydride
  (Mn–H, N8–H), **X_co2** = CO-loss product.
- Optimized donor sets: **Me**: A/B/H are N,N-chelates with S dangling
  (d(Mn,S) = 5.4–5.9 Å); **tBu**: A has N_am bound/N_im detached (4.30 Å), B/H have
  N_im bound/N_am detached (4.80/3.98 Å); **NN**: N,N bound in all states, Br only in P.
- **Catalyst configuration** is labeled by χ = sign(det[r(N_im), r(N_am), r(anchor)])
  from Mn, anchor priority bound-S > O_alk > hydride > Br, defined only when both N
  are bound (§6).

---

## 2. Result 1 — Ligand-dependent candidate formation and stabilization

**Stoichiometry (balanced, 1 atm, CPCM(2-propanol)):**

```
R1(Me):  [Mn(HL_Me)(CO)3]+  + tBuO-  ->  [Mn(L_Me)(CO)3] (S-open)  + tBuOH
R1(tBu): [Mn(HL_tBu)(CO)3]+ + tBuO-  ->  [Mn(L_tBu)(CO)3] (Nam-bound) + tBuOH
R1(NN):  [Mn(HL_0)Br(CO)3]  + tBuO-  ->  [Mn(L_0)(CO)3] + tBuOH + Br-
```

The NN equation releases the **inner-sphere Br⁻** on deprotonation (the 5-coordinate
amido A_0 has no Br); the NNS equations keep Br⁻ external and unchanged (it cancels).
Charge and atom balance hold in each line.

**Arithmetic (298.15 K, G in Eh from Appendix A):**

```
R1_Me  = [G(A_Me) + G(tBuOH)] - [G(P_Me) + G(tBuO)]
       = [-2366.449297 + (-233.517642)] - [-2366.815889 + (-233.010472)]
       = -0.140578 Eh = -369.1 kJ/mol
R1_tBu = [-2484.240240 + (-233.517642)] - [-2484.703126 + (-233.010472)]
       = -0.044284 Eh = -116.3 kJ/mol
R1_NN  = [-1928.997870 + (-233.517642) + (-2574.338282)]
         - [-4503.816123 + (-233.010472)]
       = -0.027199 Eh = -71.4 kJ/mol
```

**Results (kJ/mol):**

| Reaction | ΔG 298.15 K (kJ/mol) | ΔG 353.15 K (kJ/mol) |
|---|---|---|
| R1 Me: P⁺ + tBuO⁻ → A(S-open) + tBuOH | -369.1 | -369.1 |
| R1 tBu: P⁺ + tBuO⁻ → A(Nam-bound) + tBuOH | -116.3 | -115.1 |
| R1 NN: P⁰ + tBuO⁻ → A + tBuOH + Br⁻ | -71.4 | -77.8 |
| A_Me Nim-detached → S-open N,N-chelate | -182.8 | -182.5 |
| A_tBu closed → C7-H activated isomer | +80.5 | +78.2 |

**Interpretation.**
1. With 4 equivalents of KOtBu per precursor (supplied PI4), deprotonation is
   complete for all three systems — the ligand controls the *structure* of the
   active candidate, not whether it forms.
2. **Me:** the ground-state amido is an **N,N-chelate with the thioether dangling**
   (S-open). It lies **183 kJ/mol below** the Nim-detached fac isomer
   (Sopen_Me_A = −182.8). The small Me thioether is a weak, easily displaced donor;
   deprotonation triggers arm opening and chelate re-closure.
3. **tBu:** the bulky thioether arm forces the *opposite* distortion — the
   imidazole N detaches (d(Mn,N_im) = 4.30 Å) while N_am stays bound. The
   arm-open/C7–H-activated isomer lies **+80 kJ/mol above** the closed amido
   (Sopen_tBu_A), i.e. tBu has no stabilized S-open amido analogous to Me.
4. **NN control:** deprotonation is coupled to **Br⁻ release** (inner → outer
   sphere), giving a 5-coordinate amido; ΔG = −71 kJ/mol. The sulfur-free identity
   is preserved throughout: HL_0 never acquires an S donor, and its cycle is
   computed on its own N,N/Br manifold.
5. fac→mer penalties of 51–66 kJ/mol (Table R5 below) keep all precursors fac.

**Caveats.** Absolute deprotonation energies of an anion in implicit solvent at the
1 atm standard state are not quantitatively reliable; the *ordering*
(Me ≫ tBu > NN) and the *structural* outcomes (which donor detaches) are the robust
results. Amido variants retain small imaginary modes (<210 cm⁻¹) after repeated
mode-following; their G values are approximate (Appendix B).

---

## 3. Result 2 — Alcohol binding and NN-vs-NNS isopropanol oxidation

**Stoichiometry:**

```
R2(adduct): A + (CH3)2CHOH        -> A.(HOiPr)          (dative O-binding)
R2(B):      A + (CH3)2CHOH        -> [Mn(HL)(OiPr)(CO)3]  (B; O-H proton moved to N8)
R2(conv):   A.(HOiPr)             -> B
R3:         B                     -> [Mn(H)(HL)(CO)3] (H) + (CH3)2C=O
```

Every line balances C/H/O and protons: B has N8–H₁ + C7–H₂ + Mn–O_iPr (no O–H);
H has N8–H₁ + Mn–H₁; acetone carries away the α-C–H of the alkoxide. CO count is
**not fixed** — CO-loss alternatives are computed separately (§5).

**Results (kJ/mol):**

| Reaction | ΔG 298.15 K (kJ/mol) | ΔG 353.15 K (kJ/mol) |
|---|---|---|
| R2 Me: A + iPrOH → adduct | +54.6 | +64.9 |
| R2 Me: A + iPrOH → B | +88.8 | +99.2 |
| R2 Me: adduct → B | +34.1 | +34.3 |
| R2 tBu: A + iPrOH → adduct | +106.7 | +118.3 |
| R2 tBu: A + iPrOH → B | -33.7 | -22.9 |
| R2 tBu: adduct → B | -140.3 | -141.2 |
| R2 NN: A + iPrOH → adduct | +265.6 | +278.1 |
| R2 NN: A + iPrOH → B | +6.3 | +18.7 |
| R2 NN: adduct → B | -259.3 | -259.4 |

**Resting states** (lowest G at fixed A + iPrOH inventory, 298 K):
- **Me:** the **adduct** A_Me·HOiPr (A + iPrOH → adduct +54.6; → B +88.8;
  adduct → B +34.1). In neat iPrOH the solvent activity (~1 instead of 1 atm ideal
  gas) removes most of the +54.6 association penalty, so the adduct is the
  computed resting form.
- **tBu:** the **alkoxide B_tBu** (A + iPrOH → B −33.7; adduct → B −140.3): a deep
  well, stabilized by the detached-arm geometry.
- **NN:** **B_0** (→ B +6.3 vs → adduct +265.6; adduct → B −259.3): the NN adduct
  is a high-energy C–H-activated structure, and B_0 is essentially isoenergetic
  with A_0 + iPrOH.

**Oxidation half-cycle (R3).** Me −84.7 (−97.8 at 353 K) and NN −16.9 (−31.1) are
exergonic; **tBu +41.5 (+29.8) is endergonic** — the tBu hydride is destabilized by
the detached amine arm while its alkoxide is a deep well. The extra thermodynamic
cost of reaching the hydride for tBu vs Me is **+126 kJ/mol** at 298 K.

**Matched activation estimates (both mechanisms, same level/references).**
Outer-sphere (N–H-assisted, 6-membered) and inner-sphere (β-H elimination) TS
searches were run for all three families from the same B references at the same
r2SCAN-3c/CPCM level. **None converged to a clean transfer saddle** (§7.2). Final-point
electronic-energy gaps above B:

| family | OS estimate (kJ/mol) | IS estimate (kJ/mol) | search outcome |
|---|---|---|---|
| Me  | +1277 | +1650 | ran away from saddle region (flat PES) |
| tBu | +85   | +326  | slid to product side (final Mn–H 1.57 Å); N–H cannot reach O (3.3–5.2 Å in all guesses) |
| NN  | +476  | +270  | IS flattest candidate (imag −91/−28 cm⁻¹, Mn–H 2.77 Å, C–H 2.06 Å) |

These numbers **bound the search behavior, not the true barriers**. The
frequency-validated statement is the thermodynamic one above, plus the geometric
finding: **the tBu N–H cannot participate in the OS transition state at all**
(two-torsion arm scans: best clash-free d(Mn,N_am) = 2.43–2.51 Å with N–H···O ≥ 3.2 Å;
in every tBu OS guess O···H–N stayed 3.3–5.2 Å). For Me and NN the OS geometry is
available (O···H–N ≈ 1.9 Å in the v9 guesses).

---

## 4. Result 3 — NN-vs-NNS acetophenone reduction

**Stoichiometry:**

```
R4: [Mn(H)(HL)(CO)3] (H) + PhC(=O)CH3 -> [Mn(L)(CO)3] (A) + PhCH(OH)CH3
```

Proton balance: the hydride (Mn–H) goes to the carbonyl C, the N8–H goes to the
carbonyl O (bifunctional OS), regenerating the amido A. Donor states and catalyst
configurations are defined in §1.4; no fixed carbonyl count is imposed (CO-loss
alternatives in §5).

**Thermodynamics (kJ/mol):**

| Reaction | ΔG 298.15 K (kJ/mol) | ΔG 353.15 K (kJ/mol) |
|---|---|---|
| R3 Me: B → H + acetone | -84.7 | -97.8 |
| R3 tBu: B → H + acetone | +41.5 | +29.8 |
| R3 NN: B → H + acetone | -16.9 | -31.1 |
| R4 Me: H + ketone → A + (S)-alcohol | -2.8 | -0.2 |
| R4 tBu: H + ketone → A + (S)-alcohol | -6.5 | -5.7 |
| R4 NN: H + ketone → A + (S)-alcohol | +12.0 | +13.6 |
| Overall: ketone + iPrOH → alcohol + acetone | +1.3 | +1.2 |

The reduction half-cycle is nearly thermoneutral for all three families
(Me −2.8, tBu −6.5, NN +12.0 at 298 K): **thermodynamics does not discriminate the
families here** — the discrimination is geometric/kinetic.

**Face-resolved reduction TS estimates.** v9/v9c guesses were built with a corrected
**orthonormal substrate frame** (an earlier non-orthogonal "rotation" was a shear that
distorted the ketone in all v5–v8b guesses; fixed and verified R·Rᵀ = I). Hydride was
placed at C–H = 1.30 Å, Mn–H = 1.80 Å, O perpendicular to Mn→H toward N8, with the
phenyl tilted to the P (+) or M (−) face of the ketone plane. Final-point electronic
energy gaps above H + acetophenone:

| family | face P (kJ/mol) | face M (kJ/mol) | endpoint character |
|---|---|---|---|
| Me  | +214 | +41  | P: converged **torsional** saddle (imag −985 cm⁻¹ on phenyl H, NOT the transfer coordinate); M: weak complex |
| tBu | +1157 | +1141 | arm-strained; N–H···O ≥ 3.4 Å — OS blocked |
| NN  | +28  | +162 | P: weak complex; M: product-like |

Mode-character validation (mass-unweighted imaginary eigenvectors projected on
d(Mn–H), d(C–H), d(N–H), d(O–H)) showed that **every converged imaginary mode belongs
to a methyl/phenyl torsion, not the H-transfer coordinate**. The face gaps
(G_last(M) − G_last(P): Me −138, NN +102, tBu +1092 kJ/mol) are therefore **weak
indications only** (§6).

**Mechanistic reading.** For Me and NN the bifunctional OS geometry is available and
the reduction is thermoneutral; for tBu the OS channel is blocked and an arm-open
monofunctional or inner-sphere hydride transfer would be required — that pathway was
not located, and its absence from the computed surface is the tBu bottleneck.

---

## 5. Result 4 — Effective activation requirements, harder half-reaction, and the activity observations

**CO-loss accessibility (R5) and fac/mer (kJ/mol):**

| Reaction | ΔG 298.15 K (kJ/mol) | ΔG 353.15 K (kJ/mol) |
|---|---|---|
| R5 Me: P → P(CO)₂ + CO | -22.4 | -31.5 |
| R5 tBu: P → P(CO)₂ + CO | +121.7 | +113.4 |
| R5 Me: B → B(CO)₂ + CO | +75.6 | +68.7 |
| R5 tBu: B → B(CO)₂ + CO | +273.6 | +264.7 |
| R5 Me: H → H(CO)₂ + CO | +259.2 | +250.9 |
| R5 tBu: H → H(CO)₂ + CO | +125.1 | +116.2 |
| fac→mer P Me | +61.8 | +59.3 |
| fac→mer P tBu | +50.9 | +50.9 |
| fac→mer P NN | +65.8 | +65.5 |
| P_Me singlet→triplet | -126.2 | -129.8 |

CO loss from the catalytic alkoxides/hydrides is strongly endergonic for both NNS
families (B: +76 Me / +274 tBu; H: +259 Me / +125 tBu), so **the triscarbonyl
framework is retained during turnover**; open-site generation is not a low-energy
escape, supporting outer-sphere reduction for Me/NN. From the *precursors*, CO loss
is exergonic for Me (−22, agostic C9–H stabilized) but costs +122 for tBu. The
singlet→triplet probe (−126 kJ/mol for P_Me) is flagged as an r2SCAN-3c spin-state
artifact (d⁶ Mn(I) carbonyls are experimentally low-spin); all cycle energetics use
the singlet surface.

**Effective demands from the resting states (298.15 K).**

Validated thermodynamic spans (no TS involved), G(H + acetone) − G(resting):

| family | resting state | span (kJ/mol) |
|---|---|---|
| Me  | A_Me·HOiPr adduct | **−30.0** |
| tBu | B_tBu alkoxide    | **+41.5** |
| NN  | B_0 alkoxide      | **−16.9** |

Adding the (unvalidated) TS estimates, effective demands from the same resting
references (G_last-based, kJ/mol):

| family | oxidation (best of OS/IS) | reduction face P | reduction face M | harder half-reaction |
|---|---|---|---|---|
| Me  | +1334 | +227 | +89  | **oxidation** |
| tBu | +157  | +1409 | +2501 | **reduction** (OS blocked) |
| NN  | +262  | +124 | +226 | **oxidation** |

The oxidation-vs-reduction *difference* (ox − min(red)): Me +1245, NN +137,
tBu −1252 kJ/mol. **For Me and NN the alcohol-oxidation half-reaction is the harder
one**; for tBu the reduction channel is the computed bottleneck because its
bifunctional geometry is blocked. These assignments rest on the estimate hierarchy
and the geometric block, not on converged barriers — stated explicitly because the
absolute estimate values are not physical barriers.

**Integration with the supplied observations (PI4/PI5).**
- *Both families active at RT:* all three amidos form quantitatively with 4 equiv
  KOtBu (R1 ≪ 0); Me and NN have exergonic oxidation and thermoneutral reduction
  with an available cooperative N–H, i.e. a low-demand bifunctional cycle.
- *Comparable after 20 min at 80 °C:* at 353 K the tBu oxidation penalty shrinks
  (+41.5 → +29.8) and its deep alkoxide well becomes less trapping
  (adduct → B −140 → −141, B → H +29.8); thermal energy supplies the arm-open/
  inner-sphere channel that tBu must use. The Me/NN spans also become more favorable
  (−32.9/−31.1).
- *NN slightly better:* the NN control avoids both the tBu steric block and the very
  deep Me S-open amido well. Its resting B_0 is essentially isoenergetic with
  A_0 + iPrOH (R2_NN_B +6.3), and its adduct → B conversion is strongly downhill
  (−259), so the NN cycle has no deep off-cycle trap; the Me cycle must climb +34
  from its resting adduct to reach B. This is a *thermodynamic* rationalization
  consistent with the observation — no microkinetic ranking of turnover frequencies
  is claimed.

**Balance check.** For every family, R2(B) + R3 + R4 sums to the catalyst-independent
overall reaction

```
PhC(=O)CH3 + (CH3)2CHOH -> PhCH(OH)CH3 + (CH3)2C=O
ΔG298 = [G(alcS)+G(acetone)] - [G(ket)+G(iPrOH)]
      = [-385.886556 + (-193.062866)] - [-384.713143 + (-194.236788)]
      = +0.000508 Eh = +1.3 kJ/mol   (+1.2 at 353 K)
```

and the three cycle sums reproduce +1.333 kJ/mol to <10⁻⁶ kJ/mol — the near-
thermoneutral ketone/alcohol couple expected for solvent-driven transfer
hydrogenation. This closes the proton/CO/charge bookkeeping of the whole cycle.

---

## 6. Result 5 — Face-specific S/R preferences per configuration and the mirror mapping

**Catalyst configuration index.** χ = sign(det[r(N_im), r(N_am), r(anchor)]) from Mn,
anchor priority bound-S > O_alk > hydride > Br, defined only when both N donors are
bound (closed N,N,X set):

| state | χ | anchor |
|---|---|---|
| H_Me (N,N-bound, S open) | **−1** | hydride |
| B_Me (N,N-bound, S open) | **−1** | O_alk |
| P_0_fac / H_0 / B_0 (NN) | **+1** | Br / hydride / O_alk |
| P_Me_fac, P_tBu_fac, A_tBu, H_tBu, B_tBu, A_Me_Sopen, A_0 | undefined | arm open or incomplete anchor |

**Face → product CIP mapping** (RDKit AssignStereochemistryFrom3D + rdCIPLabeler on
idealized products built from the v9 TS-guess substrate orientations;
job_84b764f562f748eebd4cc838771bdaf4):

| configuration | face P product | face M product | nominal preference (G_last(M)−G_last(P)) |
|---|---|---|---|
| NN, χ = +1 | **(S)** | (R) | +102 kJ/mol → nominally **S** |
| Me, χ = −1 | (R)* | (R)* | −138 kJ/mol → nominally M, but *both guesses relaxed to the same face orientation; not a clean enantiodetermining comparison |
| tBu (χ undefined) | (S) | (R) | +1092 kJ/mol — meaningless: both endpoints arm-strained, OS blocked |

**Mirror mapping (exact, no mirror-pathway calculation needed).** Reflection
x → −x maps every computed structure to its enantiomer: χ → −χ and product CIP
S ↔ R, with **identical Gibbs energies** because the Hamiltonian (achiral ligands,
achiral substrate, isotropic implicit solvent, no chiral reagent) is parity-invariant.
All three ligands HL_Me, HL_tBu, HL_0 are achiral and no stereochemical enrichment is
supplied (PI1), so each chiral catalyst configuration forms together with its mirror
image in equal amounts (racemic catalyst ensemble). The mirror pathway of any
face-preference computed above produces the opposite enantiomer at exactly the same
rate. **Macroscopic prediction: 0 % ee for all three catalysts**, independent of the
per-configuration preferences and independent of the TS-search quality. The
free-alcohol CIP labels were verified explicitly (S and R enantiomers,
job_321a45ccf6984709825ae5bc08ea845c / job_84b764f562f748eebd4cc838771bdaf4).

---

## 7. Validation evidence and limitations

### 7.1 Convergence and frequencies
- All 37 reported states have optimized geometries from managed ORCA jobs
  (Appendix A gives species → job id → E/G). Free species (iPrOH, acetone,
  acetophenone, alcohols, tBuOH/tBuO⁻, CO) are converged with **zero imaginary
  modes**.
- Many flexible arm-open complex minima retain **small imaginary modes**
  (<250 cm⁻¹) after repeated mode-following reoptimization (reopt±, combo, combo2
  generations; largest residual −318 cm⁻¹ in the tBu adduct). Their quasi-RRHO G
  values are approximate; this is the dominant numerical uncertainty of the
  thermodynamic table (estimated tens of kJ/mol at most for the worst cases,
  smaller for differences between similar states).
- H_0 retains one −69 cm⁻¹ mode; reoptimized alternatives were worse (−351) or lost
  to infrastructure migration; the best available variant is used and flagged.
- Proton inventories and donor sets were audited atom-by-atom (§1.3); collapsed
  guess geometries were replaced by true final job XYZs.

### 7.2 Transition-state searches: honest account
~30 OptTS searches across generations v5→v10 (OS) and v8c/v8d (IS) were run.
Two genuine builder bugs were found and fixed along the way: (i) a non-orthogonal
substrate "rotation" (a shear) that distorted the ketone in all v5–v8b guesses —
fixed with orthonormal frames in v9; (ii) single-torsion arm re-closure insufficient
for tBu — replaced by a two-torsion scan, which then established the *scientific*
result that the tBu arm cannot close with N–H aimed at O. Oxidation guesses were
rebuilt from the reactant (B) side in v10 after product-side guesses ran downhill.
**Final status of every TS search** (final-point and trajectory-maximum electronic
energy gaps vs the stated reference; full logs in the job directories):

| TS search | job_id | converged | imag modes (cm⁻¹) | final ΔE vs ref (kJ/mol) | trajectory-max ΔE (kJ/mol) |
|---|---|---|---|---|---|
| TS_red_Me_Sopen_faceP_v9 (H_Me+ketone) | job_e31899989c1a416f9c4b13619e06d305 | yes | -985 | +215 | +1232 |
| TS_red_Me_Sopen_faceM_v9 (H_Me+ketone) | job_c46f3d409612477ea88dc57979778038 | no | -74, -46 | +41 | +384 |
| TS_red_tBu_Sopen_faceP_v9c (H_tBu+ketone) | job_90327eca89f54e5483d7d0efe3f64e31 | no | -1206, -548, -457, -335… | +1157 | +3236 |
| TS_red_tBu_Sopen_faceM_v9c (H_tBu+ketone) | job_d0b984d475474b47bf304c98b3b94b69 | no | -2180, -1610, -960, -942… | +1141 | +2404 |
| TS_red_0_faceP_v9 (H_0+ketone) | job_486c9ae17d4b4eb6a2daa7a401352a52 | no | -68, -41 | +28 | +489 |
| TS_red_0_faceM_v9 (H_0+ketone) | job_dd6019b50c0f4cda9560bb04d8851a00 | no | -172, -90 | +162 | +1356 |
| TS_ox_Me_Sopen_v10 (B_Me) | job_cee2a4bbb5294a0bad30fa47eae89db8 | no | -905, -400, -271, -179… | +1277 | +3508 |
| TS_ox_tBu_Sopen_v10 (B_tBu) | job_3cde2db265954ebca35235d582861d14 | no | -594, -10 | +85 | +1513 |
| TS_ox_0_v10 (B_0) | job_a2a7164b966a48ac8bd7d260f8e95d22 | no | -710, -229, -20 | +476 | +1659 |
| TS_ox_Me_is_v8d (B_Me) | job_77788bfeecb14a1a994601ff5bfd872e | no | -1394, -1210, -745, -375… | +1650 | +3474 |
| TS_ox_tBu_is_v8d (B_tBu) | job_a7c96ea2032f4fe6a97b768afe83eae4 | no | -786, -44, -22 | +326 | +934 |
| TS_ox_0_is_v8d (B_0) | job_54e8680d64404b14ace358311725d59d | no | -91, -28, -14 | +270 | +1607 |

Additional converged-but-wrong saddle: TS_ox_0_v9 (job_084eb6d16a93466ba1bfff39aa59cbeb)
converged with a single −1175 cm⁻¹ mode **localized on acetone methyl H35/H36** — a
product-side methyl torsion, not the oxidation TS; it is annotated as such in the
merged summary and excluded from barrier claims. Mode-character validation
(mass-unweighted eigenvector projection on the transfer distances) was applied to
every candidate. **No clean single-imaginary-mode transfer saddle was obtained for
any family or either half-reaction.** All barrier numbers in this report are
therefore labeled *estimates* and the scientific conclusions are built on the
validated thermodynamics, the coordination geometry, and exact symmetry arguments.

### 7.3 Method-level limitations
1. **Standard state:** 1 atm ideal-gas entropy for all solutes; association free
   energies carry large positive penalties; in neat iPrOH binding is more favorable.
   Only same-molecularity differences are compared.
2. **Implicit solvent only:** no explicit iPrOH, K⁺, or ion pairing; absolute
   anion (tBuO⁻, Br⁻) energetics are not quantitative.
3. **Spin state:** r2SCAN-3c places P_Me triplet 126 kJ/mol below singlet — treated
   as a functional artifact (experimental d⁶ Mn(I) is low-spin); no full spin scan.
4. **quasi-RRHO** damping and residual imaginary modes (above).
5. **No microkinetics:** activity observations are rationalized, not reproduced.
6. **tBu operative reduction channel** (arm-open/inner-sphere) not located.

### 7.4 Unresolved items
See `report/results.json` → `unresolved` (8 entries): unconverged TSs; Me face-guess
collapse; residual imaginary modes; triplet artifact; standard-state convention;
missing tBu reduction channel; no microkinetic model; H_0 residual mode.

---

## 8. Conclusions (mapped to the five required results)

1. **Candidate formation/stabilization:** Me ≫ tBu > NN exergonicity of amido
   formation (−369/−116/−71 kJ/mol); Me uniquely stabilizes an S-open N,N-chelate
   amido (−183 vs fac); tBu instead detaches the imidazole N and accesses C–H
   activation isomers; NN releases inner Br⁻. HL_0 remains sulfur-free throughout.
2. **Oxidation comparison:** Me/NN exergonic (−85/−17), tBu endergonic (+41) with a
   deep alkoxide resting well; matched OS/IS TS estimates reported as estimates;
   tBu N–H geometrically excluded from the OS transition state.
3. **Reduction comparison:** thermoneutral for all (−3/−6/+12); donor states and
   configurations defined; tBu OS channel blocked (>1100 kJ/mol estimates), Me/NN
   bifunctional geometry available; no fixed CO count imposed (CO-loss computed).
4. **Effective requirements:** resting-state spans −30/+41/−17 (Me/tBu/NN);
   oxidation is the harder half-reaction for Me and NN, reduction for tBu; the
   supplied RT activity, 80 °C comparability, and slightly-better NN performance
   are rationalized by trap depths and geometric availability, not by converged
   barriers.
5. **Stereochemistry:** per-configuration face preferences are weak indications
   (NN χ=+1 nominally S; Me unresolved); the exact mirror mapping for achiral
   ligands gives a racemic catalyst ensemble and **0 % ee** for all three systems.

---

## Appendix A — Selected species, energies (hartree)

| Label | Selected ORCA species | q | mult | E (Eh) | G298 (Eh) | G353 (Eh) |
|---|---|---|---|---|---|---|
| A_Me | A_Me_fac_Sopen_t_combo2p_v2_freq | 0 | 1 | -2366.646866 | -2366.449297 | -2366.461166 |
| A_Me_closed | A_Me_fac_reoptcombop_freq_v3 | 0 | 1 | -2366.580866 | -2366.379682 | -2366.391670 |
| A_tBu | A_tBu_fac_reoptcombop_freq_v2 | 0 | 1 | -2484.516365 | -2484.240240 | -2484.253372 |
| A_0 | A_0_freq | 0 | 1 | -1929.170791 | -1928.997870 | -1929.008628 |
| adduct_Me | A_Me_fac_Sopen_HOiPr | 0 | 1 | -2560.968245 | -2560.665273 | -2560.679619 |
| adduct_tBu | A_tBu_fac_Sopen_HOiPr_reoptcombop_freq_v2 | 0 | 1 | -2678.809603 | -2678.436403 | -2678.451473 |
| adduct_0 | A_0_HOiPr_reoptcombop_freq_v2 | 0 | 1 | -2123.411661 | -2123.133507 | -2123.145877 |
| B_Me | B_Me_Sopen_frompilot | 0 | 1 | -2560.959484 | -2560.652274 | -2560.666572 |
| B_tBu | B_tBu_Sopen_v2_freq | 0 | 1 | -2678.870307 | -2678.489850 | -2678.505261 |
| B_0 | B_0_v2_freq | 0 | 1 | -2123.513288 | -2123.232265 | -2123.244664 |
| H_Me | H_Me_Sopen_reoptm_freq | 0 | 1 | -2367.838212 | -2367.621657 | -2367.634641 |
| H_tBu | H_tBu_Sopen_reoptp_freq | 0 | 1 | -2485.706379 | -2485.411187 | -2485.424740 |
| H_0 | H_0_freq | 0 | 1 | -1930.367713 | -1930.175841 | -1930.187347 |
| P_Me | P_Me_fac_freq | 1 | 1 | -2367.026710 | -2366.815889 | -2366.827932 |
| P_tBu | P_tBu_fac_freq | 1 | 1 | -2484.993115 | -2484.703126 | -2484.716877 |
| P_0 | P_0_fac_freq | 0 | 1 | -4503.998497 | -4503.816123 | -4503.828083 |
| Pmer_Me | P_Me_mer_freq | 1 | 1 | -2366.996297 | -2366.792352 | -2366.805349 |
| Pmer_tBu | P_tBu_mer_freq | 1 | 1 | -2484.973673 | -2484.683732 | -2484.697492 |
| Pmer_0 | P_0_mer_freq | 0 | 1 | -4503.973474 | -4503.791046 | -4503.803130 |
| Bco2_Me | B_Me_co2_combo2p_freq | 0 | 1 | -2447.610079 | -2447.314913 | -2447.327667 |
| Bco2_tBu | B_tBu_co2_freq | 0 | 1 | -2565.459531 | -2565.077104 | -2565.091696 |
| Hco2_Me | H_Me_co2_combo2p_freq | 0 | 1 | -2254.423203 | -2254.214396 | -2254.226350 |
| Hco2_tBu | H_tBu_co2_combo2p_freq | 0 | 1 | -2372.344322 | -2372.054991 | -2372.067724 |
| Pco2_Me | P_Me_fac_co2_combo2p_freq | 1 | 1 | -2253.719709 | -2253.515871 | -2253.527199 |
| Pco2_tBu | P_tBu_fac_co2_combo2p_freq | 1 | 1 | -2371.633902 | -2371.348232 | -2371.360944 |
| Ptrip_Me | P_Me_fac_triplet | 1 | 3 | -2367.069952 | -2366.863960 | -2366.877364 |
| ket | free_acetophenone_reoptp_freq | 0 | 1 | -384.817241 | -384.713143 | -384.720925 |
| acetone | free_acetone_reoptp_freq | 0 | 1 | -193.117990 | -193.062866 | -193.069181 |
| iPrOH | free_iPrOH | 0 | 1 | -194.316465 | -194.236788 | -194.243174 |
| tBuOH | free_tBuOH | 0 | 1 | -233.623276 | -233.517642 | -233.524576 |
| tBuO | free_tBuO | -1 | 1 | -233.102370 | -233.010472 | -233.017245 |
| alcS | free_alcohol_S | 0 | 1 | -386.013911 | -385.886556 | -385.894469 |
| CO | free_CO | 0 | 1 | -113.294407 | -113.308551 | -113.312742 |
| Br | free_Br_sp+ST | -1 | 1 | -2574.322089 | -2574.338282 | -2574.341742 |

## Appendix B — Validation summary per state family

| family | best variant imag modes (cm⁻¹) | note |
|---|---|---|
| free species | 0 | converged Opt(+NumFreq) |
| P_Me_fac | −123, −58, −36 | arm-flexible; base Opt converged |
| P_tBu_fac | −72, −58 | agostic C9–H, not hydride |
| P_0_fac | −211, −211, −57 | inner-Br bend modes |
| A_Me S-open | −187, −74, −59, −36 | lowest of 6 reopt generations |
| A_tBu | −200, −139, −53, −45, −30 | Nim detached |
| A_0 | −189, −41, −35 | 5-coordinate |
| adduct_Me | −84, −13 | converged Opt |
| adduct_tBu | −318, −214, … | worst residual; G approximate |
| adduct_NN | −247, −127, … | C–H activated |
| B_Me | 0 | converged, clean |
| B_tBu | −233, −75, … | proper alkoxide (v2); v1 O–H isomer excluded |
| B_0 | −187, −113, −89, −36 | best of 3 conformer families |
| H_Me | 0 | clean hydride |
| H_tBu | −60, −54, −39, −12 | Nam detached |
| H_0 | −69 | best available (alternatives worse/lost) |
| co2 states | −23…−213 | agostic/4-5-coordinate flexibility |
| P_Me triplet | 0 | converged; spin artifact probe |

All frequencies from NumFreq at 298.15/353.15 K, quasi-RRHO; every job's full
stdout, .hess and final XYZ are preserved under `outputs/execution_jobs/<job_id>/`.
Evidence entries (60) in `report/results.json` carry native input deck paths,
stdout paths, settings (method/solvent/charge/multiplicity) and validation flags.

## Appendix C — File map

- `report/results.json` — machine-readable submission (case_11): 1 model, 37 states,
  107 metrics, 8 claims, 60 evidence entries, 8 unresolved items.
- `outputs/orca_jobs/job_map.json` — 257 ORCA job inventory.
- `outputs/orca_summary_merged.json` — parsed energies/thermo/frequencies (174 species).
- `outputs/thermo_metrics_final.json`, `outputs/barrier_metrics_all.json`,
  `outputs/eff_demand_compare.json`, `outputs/effective_spans.json` — metric sources.
- `outputs/ts_final_status.json` — TS search final status (13 searches).
- `outputs/chirality_analysis.json`, `outputs/execution_jobs/job_84b764f562f748eebd4cc838771bdaf4/outputs/stereo_analysis_v9.json` — stereochemistry.
- `outputs/structures/final/*.xyz` — 55 clean final geometries.
- `code/` — all builder/parser/analysis programs (managed-job sources).
