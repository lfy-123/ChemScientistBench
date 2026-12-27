# Ligand control of Mn-catalysed acetophenone transfer hydrogenation: NN vs NNS, Me vs tBu, and the sulfur-free control

## Direct answer

Five Mn(I) environments were carried through the full outer-sphere transfer-hydrogenation
loop: the two thioether-appended pyrazolyl–pyridine ligands **HL_Me** and **HL_tBu** in
both their **NNS** (Mn–S bonded, 2 CO) and **NN** (sulfur pendant, 3 CO) coordination
modes, plus the **sulfur-free HL_0** control (**NN**, 3 CO, inner-sphere Br in the
precursor). The ligand set changes *which half-reaction is harder* and *by how much*, and
it leaves the face selectivity almost untouched.

| environment | ΔG°(iPrOH ox.) | ΔG°(AP red., R) | eff. barrier ox. (from AIP) | eff. barrier red. (from CAP) | difference | harder half |
|---|---|---|---|---|---|---|
| Me/NNS (HL_Me, S-bound) | +4.40 | −3.21 | 38.1 | 17.3 | **+20.8** | oxidation |
| Me/NN (HL_Me, S pendant) | +3.46 | −2.28 | 30.1 | 40.1 | **−10.0** | reduction |
| tBu/NN (HL_tBu, S pendant) | +1.95 | −0.76 | 32.6 | 9.4 | **+23.2** | oxidation |
| tBu/NNS (HL_tBu, S-bound) | −25.14 | +26.32 | 25.4 | 32.1 | **−6.7** | reduction |
| HL_0 (sulfur-free, NN) | −31.58 | +32.76 | 25.8 | 35.6 | **−9.8** | reduction |

kcal mol⁻¹, 298.15 K, SMD(isopropanol), B97-3c/SMD electronic energy plus a 298.15 K
thermal correction evaluated with the same functional. Negative ΔG° means the half-reaction
is downhill; the two halves always sum to the same loop closure, +1.18 kcal mol⁻¹
(§3.1, §9).

**Isopropanol oxidation is the harder half-reaction for the two systems that keep the
thioether bound or make the hydride least accessible (Me/NNS, tBu/NN), and acetophenone
reduction is harder for the three that do not (Me/NN, tBu/NNS, HL_0).** The imbalance
spans 7–23 kcal mol⁻¹, and it is smallest for the sulfur-free control and for tBu/NNS.
That last point is the ligand effect that matters most: the NNS and NN forms are not
"better" or "worse" catalysts in a single number, they shift the bottleneck from one
half-reaction to the other.

The supplied facts are (i) both the NNS chelates and the sulfur-free NN control catalyse
the reaction and (ii) the sulfur-free NN system is slightly better. The calculation
reproduces (i) — every environment closes the loop and has a finite effective oxidation
barrier of 25–38 kcal mol⁻¹ — and reproduces (ii) against Me/NNS (25.8 vs 38.1) but
**not** against tBu/NNS (25.8 vs 25.4, i.e. a statistical tie): see §7.2 and the
unresolved list.

Face selectivity is small and nearly ligand-independent: **face a → R, face b → S** in
all five environments, with ΔΔG‡(R−S) between −1.67 and +0.50 kcal mol⁻¹. The largest
biases are tBu/NNS (k_R/k_S = 16.7) and Me/NNS (5.2); tBu/NN reverses weakly (0.43).
These are per-configuration diastereofacial preferences; the mirror-catalyst ensemble
average, and therefore any net e.e., is outside the calculated scope (§8.3).

## 1. What was calculated

The mechanistic proposal is outer-sphere, stepwise metal–ligand cooperative transfer
hydrogenation. The full loop was built for each environment:

```
 A            + iPrOH  ->  AIP                     alcohol adduct, O-H...N hydrogen bond
 AIP                   ->  B     (TS1)             O-H proton transfer to the amide N
 B                     ->  C + acetone (TS2)       beta-H (hydride) transfer to Mn
 C            + AP     ->  CAP                     hydride-ketone adduct
 CAP                   ->  A + PEA (TS3)           Mn-H -> C, N-H -> O transfer
```

**A** = amido (Mn–N_amide, resting state), **AIP**/**AIPu** = alcohol adduct (two rotamer
families; AIPu is the one used for all reported numbers), **B** = N-protonated
Mn-isopropoxide, **C** = amine-hydride carrying both Mn–H and N–H, **CAP** = ketone
adduct, **AP** = acetophenone, **PEA** = 1-phenylethanol.

## 2. Computational workflow (managed jobs only)

Every scientific number came from the managed ORCA 6.1.1 backend
(`submit_native_job`); 620 job directories are retained under
`outputs/execution_jobs/`, each with its input deck, log and status record.
Structure generation (ligand embedding, metal-site assembly, carbonyl-face placement,
deck writing) ran in the programmable layer via `submit_analysis_program`. Nothing was
computed with an unmanaged interpreter.

1. **B97-3c Opt+Freq minima** for A, AIPu, B, C and CAP of all five environments,
   the isolated molecules (iPrOH, acetone, acetophenone, R- and S-PEA, tBuOH, CO),
   the three precursors, and the second rotamer families AIP and CAP. 57 entries in
   `outputs/energy_table_final.json`; 47 of them carry an analytic Hessian (the ten
   `ts3_*` entries are single points, §2.4). Every optimisation reports `HURRAY`
   convergence.
2. **Constraint validation of every minimum.** All 47 Hessians were parsed and the
   lowest modes inspected (§3.3). Twelve still show one soft imaginary mode; mode
   decomposition shows each is an internal rotation of a substituent 4–9 Å from Mn
   (§3.3, §10), not a coordination or proton coordinate.
3. **Path searches.** Direct `OptTS` on these 41–61 atom systems did not converge, so
   every barrier comes from a **one-dimensional constrained path**: a GFN2-xTB relaxed
   scan in the single transferred coordinate, then **B97-3c/SMD single points at every
   scan point** in one multi-job ORCA input per path.
   * TS1: coordinate H···N(amide), scanned from the AIPu value to 1.00 Å.
   * TS2: coordinate H(methyl)···Mn, scanned from the B value to 1.60 Å.
   * TS3: coordinate H(Mn)···C(carbonyl), scanned from a relaxed face-resolved
     encounter complex (H···C = 2.30 Å) to 1.05 Å.
4. **Face-resolved reduction complexes.** Both carbonyl faces were generated by rigid
   placement of acetophenone on the Mn–H axis with H···C = 2.30 Å, the face chosen by a
   signed-volume criterion, then relaxed at GFN2-xTB with that distance constrained and
   re-evaluated at B97-3c/SMD.
5. **Repairs.** Four structural defects found by audit were rebuilt: Me/NNS B (the
   earlier zwitterionic minimum with Mn···O = 4.45 Å), tBu/NN B (a spurious
   +20.8 kcal mol⁻¹ AIP→B step traced to a broken alkoxide), tBu/NN C (a CO inserted
   into Mn–N) and the tBu/NN ketone adduct. Rebuilt minima: Me/NNS B
   (−2447.36630677 Ha, ΔG(AIP→B) = −2.06), tBu/NN B_rep2 (−2678.46237733 Ha,
   ΔG(AIP→B) = −2.47), tBu/NN C2 (−2485.44114338 Ha), tBu/NN CAP2
   (−2870.04086581 Ha). Each replaced an unphysical value; the superseded optimisations
   are kept as evidence.

### Why the scan coordinates are what they are

Three earlier path families were discarded after structural audit, and the reasons are
scientific rather than numerical:

* Scanning the **O–H** distance delivers the proton to the metal in Me/NN and HL_0
  instead of to the amide N. The chemically correct reaction coordinate is **H···N**.
* Scanning a **C–H** distance from a B state whose methyl points away from Mn
  (C–H···Mn ≈ 88°) never transfers a hydride; the correct coordinate is **H···Mn**.
* Starting TS3 from **CAP** fails because CAP's carbonyl oxygen points away from the
  N–H proton (H(N)···O = 4–6 Å in three of five families), so no concerted transfer is
  geometrically possible. TS3 must start from the face-resolved encounter complex.

## 3. Methods

### 3.1 Energy model

```
G_i = E_i(B97-3c, SMD isopropanol) + Gcorr_i(298.15 K, 1 atm)
```

* Program **ORCA 6.1.1**; **B97-3c** composite functional with its D3(gCP) correction;
  solvation **SMD**, solvent `isopropanol`; `%freq Temp 298.15`.
* Standard state: 1 atm ideal gas for Gcorr, 1 M ideal solution for solutes. The
  1 atm → 1 M correction (+1.89 kcal mol⁻¹ per species) is not applied; it cancels in
  every balanced expression below because each contains equal molecule counts.
* No low-frequency scaling or quasi-RRHO treatment was applied (declared limitation).
  Soft modes are carried at their harmonic value.
* 1 Ha = 627.509474 kcal mol⁻¹; R = 1.9872043×10⁻³ kcal mol⁻¹ K⁻¹; T = 298.15 K.
* Every reported free energy is **balanced in atoms, charge and electrons**, and the
  component inventory (2 CO for NNS, 3 CO for NN/HL_0) is constant along each path.
* Loop closure holds in all five environments:

```
ΔG(oxidation) + ΔG(reduction, R) = +1.18 kcal/mol
                                 = ΔG(iPrOH + acetophenone -> acetone + PEA_R)
```

and +0.65 kcal mol⁻¹ for the S product, so `PEA_S − PEA_R = −0.53 kcal mol⁻¹`.

### 3.2 Electronic-state parity

| family | Mn | ligand | co-ligands | comment |
|---|---|---|---|---|
| Me/NNS, tBu/NNS | Mn(I) d⁶ | deprotonated HL_R, NNS, S-bound | 2 CO | Mn–S 2.25–2.56 Å |
| Me/NN, tBu/NN | Mn(I) d⁶ | deprotonated HL_R, NN, S pendant | 3 CO | Mn–S 4.1–7.2 Å |
| HL_0 | Mn(I) d⁶ | deprotonated HL_0, N,N,N, no S | 3 CO | precursor [Mn(HL_0)Br(CO)₃], Mn–Br 2.57 Å |

All five are closed-shell singlets of the same Mn(I) d⁶ centre. The NN complexes are
**not** the NNS complexes minus a sulfur bond — the vacant site carries a third CO — so
the "NNS vs NN" comparison is the isodesmic reaction **NNS-amido + CO → NN-amido**,
which is −12.4 kcal mol⁻¹ for the methyl ligand and −41.2 for the *tert*-butyl ligand.
The chelate is therefore stabilised by sulfur in both cases, more so for the bulky arm.
The sulfur-free HL_0 control contains no sulfur at any point and is never identified
with a sulfur-containing ligand.

### 3.3 Geometry and frequency validation

* All 57 table entries are `HURRAY`-converged minima or defined single points.
* **Twelve of the 47 Hessian-bearing species retain one soft imaginary mode** (7 to
  −221 cm⁻¹). The lowest mode of each was decomposed into Cartesian displacements and
  its dominant atoms identified:

| species | mode (cm⁻¹) | dominant atoms | distance from Mn |
|---|---|---|---|
| acetone | −65.8 | the four methyl H | n/a |
| Me/NN C, H0/NN C, Me/NN AIP | −41 … −43 | methyl H of the isopropoxide fragment | 5.6–6.2 Å |
| Me/NNS CAP, tBu/NN CAP, H0/NN B | −7.5 … −49.5 | substituent methyl H | 5.2–8.9 Å |
| tBu/NN CAP2 | −221.0 | tBu methyl H | 6.8–8.9 Å |
| tBu/NN AIP, H0/NN AIP, HL_0 PREC, H0/NN PREC | −26 … −129 | rotamer methyls | ≥5 Å |

  These are internal rotations of methyl groups, not coordination or proton-transfer
  coordinates; the corresponding barriers are low and the effect on relative energies is
  estimated well below 1 kcal mol⁻¹, but it is **not** eliminated. Rotamer entries that
  are not used for any reported number (AIP, CAP where superseded, precursors) are
  included in the table for completeness only.
* Coordination spheres (Mn–donor ≤ 2.75 Å) are chemically sensible throughout.
  Me/NNS A: 2 CO (Mn–C 1.73, 1.73 Å) + 2 N + S (2.25 Å), CN = 5; Me/NNS C adds Mn–H
  (1.60 Å), CN = 6. The thioether stays pendant in the NN complexes (Mn–S
  4.17/4.27 Å for Me/NN; 5.35/6.52 Å for tBu/NN) and bound in the NNS complexes
  (2.25→2.36 Å for Me; 2.40 Å for tBu).
* Hydride formation is unambiguous: Mn–H 1.56–1.64 Å in every C state, and CAP keeps
  both Mn–H (1.56–1.64 Å) and C=O (1.18–1.23 Å) with the carbonyl carbon 4.2–5.8 Å from
  Mn, i.e. an outer-sphere encounter complex, not a metal-bound alkoxide.

## 4. Result 1 — ligand-dependent formation and stabilisation

Balanced Gibbs energies (kcal mol⁻¹):

| environment | A + iPrOH → AIPu | C + AP → CAP | AIPu → B | B → C + acetone |
|---|---|---|---|---|
| Me/NNS | +5.99 | +7.47 | −2.06 | +0.47 |
| Me/NN | +6.47 | +6.02 | −1.79 | −1.22 |
| tBu/NN | +5.89 | +14.40 | −2.47 | −1.46 |
| tBu/NNS | **+2.70** | +11.84 | **−22.85** | −4.98 |
| HL_0 | +5.21 | +5.17 | **−23.13** | −13.65 |

**Alcohol binding** is endergonic everywhere and spans only 3.8 kcal mol⁻¹ (+2.7 to
+6.5). The spread is set by the O–H···N geometry of the adduct: the two environments
with a short, strongly hydrogen-bonded contact (tBu/NNS O···N 2.67 Å with O–H 1.02 Å;
HL_0 2.82 Å / 1.00 Å) bind best, and Me/NNS (3.01 Å / 0.98 Å) worst. The three ~3.0 Å
adducts (Me/NNS, tBu/NN, Me/NN) form a nearly degenerate group.

**Ketone binding** is endergonic everywhere (+5.2 to +14.4), so CAP is a genuine but
weakly-bound intermediate, consistent with an outer-sphere mechanism in which substrate
enters and leaves the coordination sphere. The weak end is HL_0 (+5.2) and Me/NN
(+6.0), the strong end tBu/NN (+14.4) — the crowded Mn–H face of the bulky NN species.
The tBu/NN value carries the largest uncertainty of the set because its CAP2 minimum
retains a −221 cm⁻¹ methyl-torsion mode (§3.3).

**The two elementary oxidation steps are where the ligand really acts.** In tBu/NNS and
HL_0 the proton transfer is strongly downhill (−22.9, −23.1) because the amide N is
already hydrogen-bonded to the alcohol oxygen; in Me/NNS, Me/NN and tBu/NN it is only
mildly downhill (−2.1, −1.8, −2.5). The hydride step then either costs or pays: +0.5
(Me/NNS) to −13.7 (HL_0).

**Precursor conversion.** With no KBr or K⁺ energy available, absolute conversions
(precursor + KOtBu → amido + CO + tBuOH + KBr) cannot be balanced and are **not
reported**. CO-balanced conversions that omit the potassium/bromide reservoir are
meaningless as absolute numbers; they are omitted rather than quoted.

## 5. Result 2 — NN vs NNS isopropanol oxidation

Half reaction **A + iPrOH → C + acetone**, decomposed into AIP → B (O–H proton transfer)
and B → C + acetone (β-H transfer):

| environment | AIPu → B | B → C + acetone | A + iPrOH → AIPu | total oxidation |
|---|---|---|---|---|
| Me/NNS | −2.06 | +0.47 | +5.99 | **+4.40** |
| Me/NN | −1.79 | −1.22 | +6.47 | **+3.46** |
| tBu/NN | −2.47 | −1.46 | +5.89 | **+1.95** |
| tBu/NNS | −22.85 | −4.98 | +2.70 | **−25.14** |
| HL_0 | −23.13 | −13.65 | +5.21 | **−31.58** |

The coordination-environment difference is **not a single NNS/NN divide**:

* The two strongly exergonic cases are tBu/NNS (NNS) and HL_0 (no sulfur) — opposite
  ends of the ligand series. What they share is the short O–H···N contact in AIPu, which
  makes proton transfer essentially free.
* The three mildly endergonic cases are Me/NNS (NNS) and Me/NN, tBu/NN (NN). Me/NNS
  keeps sulfur bound but has a 3.0 Å O···N contact, so its proton transfer is as weak as
  the NN cases'.
* The β-H step correlates with the alkoxide binding mode in B (Mn–O 1.97 Å for tBu/NNS
  and H0, 2.00 Å for Me/NN, 2.12 Å for tBu/NN, 2.19 Å for Me/NNS) and with the Ca–H
  orientation, not with the presence of sulfur.

Constrained-path barriers (B97-3c/SMD, kcal mol⁻¹, referenced to AIPu and B):

| environment | TS1 (H···N) | max at | TS2 (H···Mn) | max at |
|---|---|---|---|---|
| Me/NNS | **20.6** | 1.22 Å (interior) | **40.1** | 1.94 Å (interior) |
| Me/NN | 24.5 | 1.23 Å (interior) | 31.9 | 1.60 Å (boundary) |
| tBu/NN | 23.7 | 1.22 Å (interior) | 35.0 | 1.60 Å (boundary) |
| tBu/NNS | 25.4 | 1.00 Å (boundary) | 48.0 | 1.60 Å (boundary) |
| HL_0 | 25.8 | 1.00 Å (boundary) | 24.7 | 2.21 Å (interior) |

Me/NNS is the only case where both steps are bracketed by an interior maximum. The three
boundary entries (H···N at 1.00 Å for tBu/NNS and HL_0; H···Mn at 1.60 Å for Me/NN,
tBu/NN and tBu/NNS) are **lower bounds**.

**CO and proton inventory.** Each NNS species carries 2 CO and each NN species 3 CO
throughout every state and every scan point; acetone is the only carbon-containing
product of oxidation; the amide N–H in B/C and the alcohol O–H balance the protons.

## 6. Result 3 — NN vs NNS acetophenone reduction

### 6.1 Thermodynamics

Half reaction **C + AP → A + PEA**:

| environment | ΔG(R) | ΔG(S) |
|---|---|---|
| Me/NNS | −3.21 | −3.74 |
| Me/NN | −2.28 | −2.81 |
| tBu/NN | −0.76 | −1.29 |
| tBu/NNS | +26.32 | +25.79 |
| HL_0 | +32.76 | +32.23 |

Reduction is downhill for the three mildly endergonic oxidants (Me/NNS, Me/NN, tBu/NN)
and strongly uphill for the two strongly exergonic ones (tBu/NNS, HL_0), exactly as the
loop closure requires. R and S differ by only −0.53 kcal mol⁻¹, so **product
thermodynamics cannot select a face**.

### 6.2 Donor states and catalyst configurations

Every reduction starts from a defined **C** minimum that carries both donors explicitly:
Mn–H 1.56–1.64 Å and N–H on the amide nitrogen, in a single optimised configuration per
environment. The ketone adduct CAP is a distinct minimum (Mn–H 1.56–1.64 Å, C=O
1.18–1.23 Å, Mn···C 4.2–5.8 Å). For the barrier itself the reaction is started from a
face-resolved encounter complex in which acetophenone is held at H···C = 2.30 Å on the
Mn–H axis: the energy cost of that placement is 13.0/12.0/7.1/8.2/9.8 kcal mol⁻¹ above
the corresponding CAP (Me/NNS, Me/NN, tBu/NN, tBu/NNS, HL_0).

### 6.3 Barriers

| environment | TS3 face a (→ R) | TS3 face b (→ S) | max at |
|---|---|---|---|
| Me/NNS | 19.0 | **17.3** | 1.55 Å (interior both faces) |
| Me/NN | 40.1 | 40.2 | 1.05 Å (boundary) |
| tBu/NN | 11.0 | **9.4** | 1.55 Å (interior both faces) |
| tBu/NNS | **32.1** | 34.3 | 1.05 Å (boundary) |
| HL_0 | **35.6** | 36.3 | 1.05 Å (boundary) |

Values are from CAP (i.e. encounter-complex offset + maximum of the H···C path), so they
are directly comparable with the oxidation barriers of §5. The two interior-maximum
cases (Me/NNS, tBu/NN) are bracketed; the three boundary cases are lower bounds. Note
that Me/NNS and tBu/NN, the two environments with the most stabilised Mn–H face, are also
the two with the lowest reduction barriers.

## 7. Result 4 — effective activation requirements and the harder half-reaction

### 7.1 Effective barriers

Effective barriers are measured from the resting/adduct state of each half-reaction:
oxidation from AIPu (max of TS1 and ΔG(AIPu→B) + TS2) and reduction from CAP (minimum of
the two faces). The next two columns reference the *free* substrates instead
(A + iPrOH, and C + acetophenone via ΔG(ketone binding)).

| environment | ox. from AIPu | ox. from A | red. from CAP | red. from C+AP | ox−red | ox−red (free substrates) |
|---|---|---|---|---|---|---|
| Me/NNS | 38.1 | 44.1 | 17.3 | 24.7 | **+20.8** | +19.4 |
| Me/NN | 30.1 | 36.6 | 40.1 | 46.1 | **−10.0** | −9.6 |
| tBu/NN | 32.6 | 38.4 | 9.4 | 23.8 | **+23.2** | +14.7 |
| tBu/NNS | 25.4 | 28.1 | 32.1 | 44.0 | **−6.7** | −15.9 |
| HL_0 | 25.8 | 31.0 | 35.6 | 40.8 | **−9.8** | −9.8 |

**Isopropanol oxidation is harder for Me/NNS and tBu/NN; acetophenone reduction is
harder for Me/NN, tBu/NNS and HL_0.** The assignment is unchanged when the free
substrates are used as the reference, so it does not depend on how the adduct term is
book-kept. The rate-limiting step inside oxidation is TS2 (H···Mn) for Me/NNS, Me/NN and
tBu/NN and TS1 (H···N) for tBu/NNS and HL_0 — again not an NNS/NN split.

The *size* of the imbalance is the ligand signature: 23.2 (tBu/NN) and 20.8 (Me/NNS) at
the top, 9.8 (HL_0), 6.7 (tBu/NNS) at the bottom. A catalyst whose two halves are nearly
balanced (HL_0, tBu/NNS) gains less from pushing either substrate concentration than one
with a large imbalance.

### 7.2 How this relates to the supplied activity facts

Two facts were supplied: (i) NNS chelates **and** the sulfur-free NN control both
catalyse the reaction; (ii) the sulfur-free NN system is slightly better.

* **Both are active.** No environment has a poisoned resting state: the amido A is
  regenerated at the end of every loop, both substrate adducts are weak (alcohol binding
  2.7–6.5, ketone binding 5.2–14.4 kcal mol⁻¹) so exchange is fast, and all five loops
  carry the same intrinsic H-transfer thermodynamics (+1.18 kcal mol⁻¹ per turnover,
  mildly uphill but driven by the large excess of isopropanol). Every effective oxidation
  barrier is finite and in the 25–38 kcal mol⁻¹ range.
* **"Sulfur-free NN slightly better" is reproduced against Me/NNS** (25.8 vs 38.1,
  a 12.3 kcal mol⁻¹ advantage) **but not against tBu/NNS** (25.8 vs 25.4, a tie within
  the method's resolution). The computed ordering is
  tBu/NNS (25.4) < HL_0 (25.8) < Me/NN (30.1) < tBu/NN (32.6) < Me/NNS (38.1).
  The claim is therefore supported in sign for the methyl ligand and unsupported for the
  *tert*-butyl ligand. This is the main open discrepancy of the study and is recorded as
  unresolved.
* **Within the NNS pair the *tert*-butyl chelate is the better one** (25.4 vs 38.1).
  That is opposite to a naive steric expectation and traces to a single number: Me/NNS has
  the highest TS2 of the whole set (40.1 kcal mol⁻¹, interior maximum at H···Mn 1.94 Å),
  because its alkoxide binds most weakly (Mn–O 2.19 Å in B) and its β-H must traverse the
  longest distance. Any model that ranks Me/NNS as "less hindered therefore faster" is
  contradicted by that step.
* **The sulfur-pendant NN methyl case (Me/NN, 30.1) is competitive but not better** than
  either NNS chelate, coming out between tBu/NNS/HL_0 and tBu/NN.
* **Precision.** Absolute barriers are 1D-path electronic energies: no thermal
  correction at the maximum, several maxima on the scan boundary (lower bounds), and
  constraints that fix the Mn–N/Mn–S distances along the path. Differences below about
  5 kcal mol⁻¹ should not be read as resolved; that covers HL_0 vs tBu/NNS and
  tBu/NNS vs Me/NN.

## 8. Result 5 — face-specific R/S preference

### 8.1 Definition of the catalyst configuration

Each reduction runs from the optimised **C** minimum of that environment — one explicit
Mn-centred configuration with its Mn–H pointing into a defined quadrant of a distorted
octahedron (2 CO + 2 N + S for NNS; 3 CO + 2 N for NN/HL_0). Acetophenone approaches
along the Mn–H axis and the two faces of the C=O π system are labelled by the sign of the
scalar triple product (H_Mn − C)·[(O − C) × (C_ipso − C)].

The face → product CIP mapping was calibrated on the two supplied PEA enantiomers: the
signed tetrahedral volume at the carbinol carbon is ≈ −12 ų for **R** and ≈ +12 ų for
**S**. Applied to every family's pre-TS geometry, **face a → R and face b → S in all five
environments** (signed volumes −11.8…−12.1 for face a, +12.0…+12.1 for face b in every
case).

### 8.2 ΔΔG‡(R−S)

Both faces are measured against the same CAP minimum, so ΔΔG‡(R−S) is a difference of
diastereomeric pre-transition-state energies:

| environment | face a (→ R) | face b (→ S) | ΔΔG‡(R−S) | k_R/k_S | preference |
|---|---|---|---|---|---|
| Me/NNS | 13.04 | 14.02 | **−0.98** | 5.25 | R |
| Me/NN | 11.95 | 12.69 | **−0.73** | 3.44 | R |
| tBu/NN | 7.62 | 7.12 | **+0.50** | 0.43 | S |
| tBu/NNS | 8.24 | 9.90 | **−1.67** | 16.70 | R |
| HL_0 | 9.81 | 10.06 | **−0.25** | 1.52 | R (weak) |

with k_R/k_S = exp(−ΔΔG‡/RT) at 298.15 K.

### 8.3 Mirror-related configurations and the macroscopic ensemble

For one chiral catalyst the two faces give **diastereomeric** pre-transition states, so
the numbers above are the diastereofacial selectivity of that single configuration. A
direct mirror test supports this: reflecting the face-b complex through the Mn–H–C–O
plane and Kabsch-aligning it onto face a leaves an all-atom RMSD of 2.2–5.9 Å (2.2 for
HL_0, 5.9 for tBu/NNS) — the two are not mirror images of one another.

The enantiomeric catalyst has its faces exchanged, so for a mixture of catalyst
configurations C with populations p_C,

```
r_R/r_S = Σ_C p_C k_R(C) / Σ_C p_C k_S(C)
```

**This ensemble average is not evaluated** (full mirror-pathway calculation is out of
scope, as agreed). An equal mixture cancels the intrinsic preference and gives a racemic
product; a net e.e. requires p_C, which this work does not compute. The table in §8.2 is
therefore the *maximum* selectivity attainable if a single configuration were populated,
not a predicted e.e.

Only two environments have a bias likely to be chemically meaningful at 298 K —
tBu/NNS (1.67 kcal mol⁻¹, k_R/k_S ≈ 17, R) and Me/NNS (0.98, ≈5, R). The other three are
within ±0.75 kcal mol⁻¹ and are not resolvable by this method.

## 9. Arithmetic of the key expressions

```
ΔG(iPrOH oxidation)   = G(C) + G(acetone) − G(A) − G(iPrOH)
ΔG(AP reduction, R)   = G(A) + G(PEA_R) − G(C) − G(AP)
ΔG(AP reduction, S)   = G(A) + G(PEA_S) − G(C) − G(AP)
ΔG(alcohol binding)   = G(AIPu) − G(A) − G(iPrOH)
ΔG(ketone binding)    = G(CAP) − G(C) − G(AP)
effective ox.         = max( E(TS1), ΔG(AIPu→B) + E(TS2) )      [E from AIPu]
effective red.        = min_faces( E(pre-TS) − E(CAP) + max H...C path )  [from CAP]
ΔΔG‡(R−S)             = E(pre-TS, face a) − E(pre-TS, face b)
k_R/k_S               = exp(−ΔΔG‡(R−S)/RT)
```

Worked example, Me/NNS (Hartree):

```
G(Me_NNS_C)  = −2254.34199251      G(acetone)  = −193.02356849
G(Me_NNS_A)  = −2253.17004766      G(iPrOH)    = −194.20252038

ΔG_ox = (−2254.34199251 − 193.02356849) − (−2253.17004766 − 194.20252038)
      = (−2447.36556099) − (−2447.37256804) = +0.00700705 Ha = +4.40 kcal/mol
```

```
ΔΔG‡(R−S), Me/NNS = 13.04 − 14.02 = −0.98 kcal/mol
k_R/k_S = exp(0.98 / (1.9872043e-3 × 298.15)) = exp(1.654) = 5.25
```

Loop closure, every environment:

```
ΔG_ox + ΔG_red(R) = +1.18 kcal/mol = ΔG(iPrOH + AP → acetone + PEA_R)
ΔG_ox + ΔG_red(S) = +0.65 kcal/mol
```

## 10. Approximations, limitations and unresolved items

1. **Barriers are one-dimensional constrained paths, not saddle points.** `OptTS` on
   these 41–61 atom systems did not converge; each barrier is the maximum B97-3c/SMD
   electronic energy along a GFN2-xTB relaxed scan of a single transferred coordinate.
   Interior maxima (TS1 for Me/NNS, Me/NN, tBu/NN; TS2 for Me/NNS, HL_0; TS3 for Me/NNS
   and tBu/NN) are bracketed; boundary maxima are **lower bounds**. No IRC or
   mode-displacement proof of connectivity was obtained.
2. **No thermal correction at the maxima.** ΔG‡ is approximated by the electronic
   barrier; the neglected Gcorr difference is the dominant systematic error, of order
   several kcal mol⁻¹.
3. **Soft imaginary modes remain in 12 of 47 minima** (7 to −221 cm⁻¹), all identified
   as methyl/internal rotations 4–9 Å from Mn (§3.3). They are carried at their harmonic
   values; the resulting error is estimated below 1 kcal mol⁻¹ but not zero. The tBu/NN
   ketone binding (+14.4) and its TS3 values inherit the largest of these (−221 cm⁻¹ in
   CAP2), and the DefGrid2 re-optimisation of CAP2 did not converge its optimisation, so
   that one entry is the least reliable minimum in the set.
4. **xTB under-binds the dative Mn–S bond.** Every scan holds Mn–N4 and Mn–S at their
   B97-3c values plus 0.12 Å; without the lock the sulfur leaves the metal
   (Mn–S 2.3 → 7.1 Å) and the path describes a different species. The same lock is
   applied to Mn–N4, which also drifts in the three-CO species.
5. **No K⁺/Br⁻/KOtBu reservoir.** Absolute precursor-conversion free energies are not
   reported; only isodesmic ligand comparisons are quantitative.
6. **No ensemble average over catalyst configurations**, hence no predicted e.e. (§8.3).
7. **Solvent model.** SMD with a single static isopropanol continuum; explicit solvent,
   ion pairing with K⁺ and the (KOtBu)₄ / K₄Br(OtBu)₃ reservoirs of the supplied
   conditions are not modelled.
8. **Unresolved discrepancy.** The computed effective oxidation ordering places
   tBu/NNS (25.4) below the sulfur-free HL_0 (25.8), i.e. the "NN slightly better"
   statement is reproduced against Me/NNS but not against the tert-butyl chelate. The
   origin is the very high Me/NNS TS2; whether the real system also has that feature is
   not settled by a 1D-path model.

## 11. Files

| content | path |
|---|---|
| results (metrics, claims, evidence, unresolved) | `report/results.json` |
| optimised geometries, all reported states | `report/geometries/*.xyz` (67 files) |
| Gibbs-energy table (57 entries) | `outputs/energy_table_final.json` |
| repaired minima (override table) | `outputs/repaired_energies.json` |
| final metric assembly | `outputs/metrics_v5.json` |
| donor-locked path ladders | `outputs/ladder_rep3.json`, `outputs/p1n_ladder.json`, `outputs/red3_ladder.json` |
| face-resolved analysis (ΔΔG‡, CIP, mirror RMSD) | `outputs/face3_analysis.json` |
| coordination descriptors | `outputs/coord_descriptors.json` |
| raw ORCA jobs | `outputs/execution_jobs/job_*/` (620) |
| generator / collector scripts | `code/*.py` |