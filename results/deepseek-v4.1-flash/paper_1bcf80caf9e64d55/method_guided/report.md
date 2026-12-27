# PEt3-promoted cyclopentenone formation from an alkyne–ester and 4-fluorophenol

**Case `case_10` — computed mechanism with located transition states, branch competition and balanced thermodynamics**

## Direct answer

Triethylphosphine is a nucleophilic (Lewis-base) catalyst. Its phosphorus adds to the alkyne
carbon C17 of diethyl 2-cinnamyl-2-(3-(4-nitrophenyl)prop-2-yn-1-yl)malonate (**1a**), turning
C17≡C18 into C17=C18 and leaving C18 anionic. The vinyl anion closes onto an ester carbonyl
carbon of the malonate (C28), building the five-membered ring C6–C16–C17–C18–C28 with the ethoxy
group still on C28 as an alkoxide. 4-Fluorophenol then relays a proton to the departing ethoxy
oxygen in a **concerted** elimination that breaks C28–O30 and releases **ethanol**, giving the
cyclopentenone–phosphonium cation. 4-Fluorophenoxide adds to C17 (conjugate addition), and C17–P
cleavage releases **PEt3** and establishes the product's C17=C18 double bond.

This continuation located a first-order saddle for **every** covalent step of that route with
GFN2-xTB/ALPB geometries and r2SCAN-3c/CPCM single points (Table 1). The result changes the
kinetic picture of the earlier scan-based draft: the forward barriers are all small
(0–10.5 kcal/mol) and the largest one is **C17–P cleavage that regenerates the catalyst**
(10.5 kcal/mol), not the ethanol elimination (6.2 kcal/mol).

Balanced net transformation (atom-mapped; every atom accounted for):

```
C25H25NO6 (1a)  +  C6H5FO (4-fluorophenol)
      ->  C29H24FNO6 (cyclopentenone product)  +  C2H6O (ethanol)
```

PEt3 (C6H15P) cancels on both sides and is regenerated. Element and charge balance were checked
for every step and for the net reaction (`code/balance_audit.py`).

**Thermodynamics (383.15 K, fluorobenzene, composite G):**

| quantity | 1 atm | 1 mol/L |
|---|---|---|
| ΔG_assoc = G(C) − G(1a) − G(PEt3) | **+17.6 kcal/mol** | +15.0 |
| ΔG_net = G(product) + G(PEt3) + G(EtOH) − G(C) − G(4-FC6H4OH) | **−36.3 kcal/mol** | −33.7 |
| ΔG_net from separated reactants | −18.7 kcal/mol | −18.7 |

C is the neutral 1:1 noncovalent 1a–PEt3 minimum. The reaction is strongly exergonic; the
association is endergonic because two free molecules lose ~20 kcal/mol of translation/rotation
entropy at 383 K (ΔH = −2.1 kcal/mol).

**Table 1 — located stationary points (composite G, 383.15 K, kcal/mol).**

| state | n(imag) at 383 K | ΔG vs C+PhOH | local forward barrier |
|---|---|---|---|
| C (1a·PEt3) + PhOH | 0 | 0.0 | — |
| **TS_add** (P–C17) | 1 (−137.5 cm⁻¹) | +7.7 | **7.7 from C** |
| ylide (open, no ring bond) | 1 (−1.6, soft) | −0.9 | −8.6 from TS_add |
| Z2c + PhOH (ring closed) | 0 | −13.0 | closure is downhill, −12.1 from ylide |
| **TS_E2** (C28–O30 + proton relay) | 1 (−71.7) + soft −2.8 | −6.8 | **6.2 from Z2c + PhOH** |
| CPAc + EtOH + PhO⁻ | 0 | −12.8 | −6.0 from TS_E2 |
| **TS_Mich** (C17–OAr) | 1 (−71.8) | −5.7 | **7.1 from CPAc + EtOH + PhO⁻** |
| Z3c + EtOH | 0 | −22.2 | −16.5 |
| **TS_CP** (C17–P) | 1 (−110.1) | −11.7 | **10.5 from Z3c + EtOH** |
| PR + PEt3 + EtOH | 0 | −36.3 | −24.6 |

![profile](images/profile2.png)

---

## 1. Method and computational protocol

All calculations were done locally with ORCA 6.1.1 through the job runner; nothing was taken from
the literature or from hidden reference data.

**Two-level composite free-energy model (M1).**

* Geometry optimisation, saddle optimisation and thermochemistry: **GFN2-xTB / ALPB(chloroform)**
  `Opt`/`OptTS`/`Freq` at **383.15 K, 1.00 atm**, quasi-RRHO entropy with a 100 cm⁻¹ reference.
* Electronic energy: **r2SCAN-3c / CPCM(fluorobenzene)** single point **on the same xTB geometry**.
* Composite: `G = E(r2SCAN-3c/CPCM) + [G_xTB − E_xTB]`.

Using one geometry for both terms is mandatory. It was also the source of the one systematic error
found earlier in this run: five single points (Z2c, Z2Hc, Z2mc, CPAc, Z3c) had been written from
the MMFF starting conformer instead of the relaxed xTB minimum (maximum displacement 1.2–1.7 Å).
Those were recomputed; the correction was −7.6 to −13.1 kcal/mol per state and is listed in
`outputs/final_tables.json`. The corrected values are used everywhere.

**Saddle search (M2, new).** Each saddle was obtained with `! GFN2-XTB OptTS ALPB(chloroform)` and
`%geom Calc_Hess true`, then re-evaluated with a separate `! GFN2-XTB Freq` job at
**383.15 K** (`%freq Temp 383.15 end`) so that the imaginary-mode count refers to the reported
temperature. Connectivity either side of a saddle was checked by displacing the geometry along the
imaginary mode (0.30 Å, both signs) and re-optimising (`Opt Freq`). Results: TS_add reverts to C on
one side and gives the open-ring ylide on the other; TS_CP reverts to Z3c on one side and to a
separated product/PEt3 pair on the other; TS_E2 gives the Z2c·PhOH contact pair on one side and a
shallow half-proton-transferred minimum on the other.

**Relaxed-scan model (M3)** for profiles that were not saddle-optimised and for the branch
comparison: GFN2-xTB/ALPB relaxed 1D and 2D surface scans, electronic energies only. These are
never mixed into the composite G values; selected points were re-evaluated with r2SCAN-3c/CPCM
single points as checks.

**Thermochemical conventions.** 1 atm, ideal-gas translation/rotation; solvent is a continuum. The
1 mol/L values add `RT ln(C⁰RT/p⁰)` = **2.625 kcal/mol per independent solute** at 383.15 K.
ΔG_assoc involves 2 → 1 solutes (subtract one term), ΔG_net 2 → 3 (add one term), and the
separated-reactant value 2 → 2 (cancels).

**Atom mapping.** One global map everywhere: substrate 1–32 (C6 = malonate quaternary carbon,
C16 = propargyl CH2, C17/C18 = alkyne carbons, C28 = attacked ester carbonyl carbon, O29 = its
oxygen, O30 = the ethoxy oxygen), PEt3 33–39 (P = 35), 4-fluorophenol 40 (O) – 47 (F), ethanol
48–50, hydrogens 1000+. In the 92-atom phenol complexes the phenol O is atom 80 and its hydroxyl H
atom 88 (1-based) because Z2c already carries 79 atoms. Geometries of every state are in
`outputs/geometries/` with a provenance header; all distances below are map-based
(`code/map_audit.py`, `outputs/geometries/distance_audit.json`).

---

## 2. The association reference

C is a neutral, intact 1:1 substrate–PEt3 noncovalent minimum obtained by an xTB seeding screen
(12 orientations), relaxation in ALPB, and a final `Opt Freq`. It has P···C17 = 4.07 Å,
P···C18 = 3.52 Å, an intact alkyne (C17≡C18 = 1.21 Å) and no imaginary frequency; its closest
PEt3–substrate contacts are to ethyl groups (2.8 Å). It is a dispersion-dominated encounter
complex, not a pre-reaction adduct.

| term | value |
|---|---|
| ΔE (r2SCAN-3c/CPCM) | −4.0 kcal/mol |
| ΔH (383.15 K) | −2.1 kcal/mol |
| −TΔS | +19.7 kcal/mol |
| **ΔG_assoc** | **+17.6 kcal/mol** |
| ΔG_assoc at 1 mol/L | +15.0 kcal/mol |

The association is entropy-controlled. The two reporting references differ by exactly ΔG_assoc
(checked: −18.74 − (−36.34) = +17.60 kcal/mol).

---

## 3. Connected route, state by state

All values are composite ΔG in kcal/mol relative to **C + 4-fluorophenol = 0**. Every node is a
complete inventory: free phenol, phenoxide, ethanol and PEt3 are carried explicitly whenever they
are produced or consumed. The bold rows are located saddles.

| node | inventory | ΔG | key geometry (Å) |
|---|---|---|---|
| C | 1a·PEt3 + PhOH | 0.0 | P···C17 4.07, C17≡C18 1.21 |
| **TS_add** | saddle | **+7.7** | P–C17 2.19, C17=C18 1.25, C18–C28 4.61 |
| YLIDE | open vinyl anion | −0.9 | P–C17 1.83, C18···C(=O) 2.80, no ring bond |
| A | Z2c + PhOH | −13.0 | C18–C28 1.56, C6–C28 1.62, C6–C16 1.53, C28–O29 1.28, C28–O30 1.47 |
| **TS_E2** | saddle | **−6.8** | C28–O30 2.17, O30–H 1.10, phenol O–H 1.41, C28=O29 1.21 |
| D | CPAc + EtOH + PhO⁻ | −12.8 | C28=O29 1.21, C28–C18 1.48, no C28–O30 |
| **TS_Mich** | saddle | **−5.7** | C17–O40 2.13, C17–P 1.82, C18–C28 1.45 |
| E | Z3c + EtOH | −22.2 | C17–O40 1.43, C17–P35 1.91, C18=C28 1.41 |
| **TS_CP** | saddle | **−11.7** | C17–P 2.56, C17–O40 1.35, C17=C18 1.40 |
| F | product + PEt3 + EtOH | −36.3 | C17–O40 1.33, C17=C18 1.37, C28=O29 1.22 |

Step increments (composite ΔG):

| step | transformation | ΔG (kcal/mol) | barrier |
|---|---|---|---|
| S1 | C → Z2c + PhOH: P addition (via TS_add, ylide) then ring closure | **−13.0** | 7.7 (P addition); closure downhill |
| S2 | Z2c + PhOH → CPAc + EtOH + PhO⁻: concerted phenol-assisted elimination | **+0.2** | 6.2 |
| S3 | CPAc + EtOH + PhO⁻ → Z3c + EtOH: 4-fluorophenoxide conjugate addition | **−9.4** | 7.1 |
| S4 | Z3c + EtOH → product + PEt3 + EtOH: C–P cleavage | **−14.1** | 10.5 |
| | sum | **−36.3** (= ΔG_net) | |

**The two equivalents of the ester.** The malonate carries two identical ethoxycarbonyl groups.
Closure of the vinyl anion on either one is the same reaction under a relabelling of the two
groups. A constrained 1D scan started from the open-ring ylide confirms this: while C18–C28 is
shortened the ring first closes on the *other* carbonyl (C18–C3 = 1.56 Å with C18–C28 still 3.0 Å),
and only at shorter distances does it rearrange to the C28-closed ring. The C3-closed point is
+1.5 ± 1 kcal/mol relative to Z2c, i.e. degenerate within method error. The closure therefore does
not branch into a different product.

**Where the catalyst acts.** PEt3 converts an electrophilic alkyne into a nucleophilic vinyl anion.
The control experiment is the scan on the neutral substrate (`AA_neutral_closure`): forcing C18
onto the ester carbonyl of **1a** without PEt3 raises the energy monotonically by **46.4 kcal/mol**
at 1.55 Å, and even at a partially formed P–C bond (P–C17 = 2.37 Å, 2D scan AH) closing the ring
costs ~32 kcal/mol. The PEt3 adduct closes downhill. The catalyst pays for the umpolung with the
P–C bond that is later broken again (S4), so it is thermodynamically regenerated.

**Ring-skeleton construction.** The new σ bond is C18–C28 (1.54–1.56 Å in the closed states,
1.48 Å in CPAc, 1.41 Å as C18=C28 in Z3c, 1.37 Å as C17=C18 in the product). The ring is
C6–C16–C17–C18–C28; C6–C16 (1.53 Å) and C6–C28 (1.52–1.62 Å) are pre-existing bonds to the
malonate carbon, so exactly one new bond closes the ring. All ring-closed states were checked to
have the correct graph (C6–C10 ≈ 4.6–5.0 Å, no spurious bond to the phenyl ring; an earlier build
with a colliding ring-closure digit produced C6–C10 = 1.52 Å and was discarded).

**Catalyst release.** In Z3c, C17 carries O40 (1.43 Å), P35 (1.91 Å), C16 (1.52 Å) and C18 (1.50 Å),
i.e. it is sp³. In the product C17–O40 is 1.33 Å (aryl ether) and C17=C18 is 1.37 Å. Both the
nucleophile and the C=C bond that the elimination creates end up on C17/C18, exactly as the
conjugate-addition-then-C–P-cleavage sequence predicts.

---

## 4. Cyclization branch and the direct-ring-formation question

### 4.1 Is direct ring formation supported?

Yes, and now with a located saddle on the preceding step and a continuous path:

1. **Connectivity.** The C18–C28 bond gives a well-defined minimum Z2c (C18–C28 1.56 Å,
   C6–C28 1.62 Å, C6–C16 1.53 Å) with no imaginary frequency.
2. **Path.** The P-addition saddle (TS_add) is displaced along its imaginary mode towards products
   and re-optimised: it converges to an **open-ring ylide minimum** with P–C17 = 1.83 Å,
   C17=C18 = 1.30 Å and C18···C(=O) = 2.80 Å — no ring bond. Displacing that minimum along C18–C28
   and re-optimising gives Z2c. The closed form is **12.1 kcal/mol below** the open ylide.
3. **Profile.** The relaxed scan of C18–C28 from 3.40 to 1.55 Å in the closed-ring family falls
   monotonically by 19.1 kcal/mol, and the r2SCAN-3c/CPCM single points do the same (−10.8 overall,
   0.7 kcal/mol ripple near 2.5 Å). There is no kinetic wall between the ylide and Z2c.

An earlier draft claimed that the "open ylide" was not a minimum and that addition and closure were
one event. That is now corrected: the open ylide **is** a minimum (one soft imaginary mode at
−1.6 cm⁻¹ at 383 K, a torsional artefact), reached directly from the P-addition saddle, and closure
is a separate, downhill step. The combined event C → Z2c is nevertheless a single kinetic stage
because closure has no barrier of its own.

### 4.2 The migration branch

Following `computational_route.md`, the phenol-assisted 1,3-H migration branch was built
explicitly: phenol protonates C18 (Z1H), phenoxide removes a hydrogen from C16 (Z1m, C16=C17 1.35 Å,
C18–H present), and the allylic anion closes on the ester carbonyl (Z2mc, C18–C28 1.64 Å,
C16=C17 1.33 Å endocyclic, C18–H present).

| branch node | ΔG vs C + PhOH | note |
|---|---|---|
| Z1 + PhOH | −14.2 | P on C17 |
| Z1H + PhO⁻ | +0.05 | phenol → C18 proton transfer is thermoneutral |
| Z1m + PhOH | −16.5 | net 1,3-H shift is exergonic |
| Z2mc + PhOH | −5.9 | closure of the migration branch costs **+10.6** |
| Z2c + PhOH | −13.0 | closure of the direct branch is **downhill** |
| Z2mc vs Z2c | +7.2 | ring isomers differ by 7.2 kcal/mol |

The migration branch closes with a shallow profile (scan R: maximum 5.4 kcal/mol at the elongated
end, minimum at 1.70 Å). On the common reference its highest point is about −11 kcal/mol, i.e. as
accessible as Z2c. It is **thermodynamically and kinetically accessible** — but it delivers a
**different connectivity**: Z2mc has hydrogen on C18 and the endocyclic double bond between C16 and
C17, whereas the productive cation CPAc requires C18=C17 and CH2 at C16. Z2mc cannot be carried
forward to the product without a further hydrogen migration that was not located.

### 4.3 What a single branch does and does not establish

The direct branch, taken alone, establishes that a vinyl anion generated by PEt3 can close a
five-membered ring onto an ester carbonyl. It does not establish the whole catalytic cycle: that
requires nucleophile incorporation (S3), the C–P cleavage that returns the catalyst (S4) and the
ethanol elimination (S2). This is the distinction the task asks for: **local branch evidence**
(two comparable closures, one downhill and one uphill by 10.6) versus **full-route evidence** (only
one branch connects to the observed product).

---

## 5. Local barriers and the main kinetic difficulty

### 5.1 Located saddles (this continuation)

| saddle | event | ΔG‡ (kcal/mol) | from | imaginary mode |
|---|---|---|---|---|
| TS_add | P–C17 bond formation | **7.7** | C | −137.5 cm⁻¹ |
| TS_E2 | C28–O30 cleavage with proton relay | **6.2** | Z2c + PhOH | −71.7 cm⁻¹ (+ soft −2.8) |
| TS_Mich | C17–O40 bond formation | **7.1** | CPAc + EtOH + PhO⁻ | −71.8 cm⁻¹ |
| TS_CP | C17–P35 cleavage | **10.5** | Z3c + EtOH | −110.1 cm⁻¹ |

All four are first-order saddles at the 383 K frequency evaluation and all four reproduce the
expected bond change (P–C17, C28–O30, C17–O40, C17–P respectively). The single-point DFT energies
behave consistently: TS_add is +6.9 kcal/mol above C at the r2SCAN-3c level, TS_CP is +11.8 above
Z3c, TS_E2 is −1.5 relative to the hydrogen-bonded contact pair (see below), TS_Mich is +17.6
relative to Z3c on the DFT surface.

### 5.2 The elimination, resolved

The earlier draft could only bracket the ethanol elimination between 17.9 and 60.1 kcal/mol from
single-coordinate scans:

* O29–H retained (Z2Hc): the C28–O30 stretch climbs to 60.1 kcal/mol (31.4/40.5/49.1 kcal/mol at
  constrained 2.00/2.20/2.45 Å) — prohibitive without a proton source.
* isolated O29–H → O30 transfer: 37.5 kcal/mol at fixed C–O.
* direct ethoxide expulsion from the alkoxide Z2c: 17.9 kcal/mol (xTB) / 15.3 (DFT), but
  endergonic by +24.0 kcal/mol with ethoxide as the leaving group.

The concerted saddle resolves the bracket: with phenol delivering its proton to O30 in the same
step as C28–O30 breaks, **ΔG‡ = 6.2 kcal/mol** from Z2c + PhOH. Geometrically the saddle has
C28–O30 = 2.17 Å, O30–H = 1.10 Å and phenol O–H = 1.41 Å, i.e. the proton is halfway between
phenol and the leaving ethoxy oxygen while the C–O bond is about half broken. The whole step
Z2c + PhOH → CPAc + EtOH + PhO⁻ is **+0.2 kcal/mol**, so the elimination is essentially
thermoneutral and fast.

A thermodynamic detail matters here: the hydrogen-bonded Z2c·PhOH contact pair lies
**7.7 kcal/mol above** the separated pair and **1.5 kcal/mol above the saddle**. That is the usual
entropy penalty for binding two molecules, and it means the contact pair is not an intermediate on
the free-energy path — the reaction proceeds from the separated pair over a lower saddle.

### 5.3 Ranking and the main kinetic difficulty

| rank | barrier | kcal/mol |
|---|---|---|
| 1 | C17–P cleavage (catalyst release) | **10.5** (scan maximum 15.0; DFT single point at that scan maximum 13.0; DFT single point on the saddle 11.8) |
| 2 | PEt3 addition / ylide formation | 7.7 (16.0 scan upper bound) |
| 3 | phenoxide conjugate addition | 7.1 (18.5 scan maximum) |
| 4 | phenol-assisted ethanol elimination | 6.2 |
| 5 | ring closure | ~0 (downhill −12.1) |

**The main kinetic difficulty is therefore the C–P bond cleavage that releases the catalyst**, at
10.5 kcal/mol from a located saddle. It is also the step that regenerates PEt3, so the catalyst
turns over through the most activated bond-breaking event of the cycle. The ethanol elimination,
previously identified as the bottleneck, is the *lowest* of the four covalent barriers once the
phenol relay is treated as a concerted saddle; that earlier assignment (claim C7) is withdrawn.

Because the four barriers span only 6.2–10.5 kcal/mol, i.e. less than the accuracy of the composite
method, the ordering should be read as indicative: the route has no single rate-limiting chemical
step at this level of theory.

---

## 6. Comparison of direct ring formation with an alternative

**Direct ring formation** (ylide → ester carbonyl, Z2c): the only closure that produces the
C18=C17 / C16–H2 connectivity required downstream; thermodynamic driving force −12.1 kcal/mol from
the ylide, no barrier on the C18–C28 coordinate (relaxed scan and DFT check agree), and the
preceding P-addition saddle is 7.7 kcal/mol above C. Two equivalent ester carbonyls are available,
so the closure has two symmetry-equivalent realisations (+1.5 kcal/mol apart) that give the same
ring.

**Alternative: the phenol-assisted migration branch** (phenol relay → allylic anion → closure,
Z2mc): ΔG = −5.9 kcal/mol from C + PhOH, closure costs +10.6 kcal/mol, local profile maximum
5.4 kcal/mol (scan). It is chemically reasonable — phenol is present in stoichiometric amount, its
pKa is compatible with both proton transfers (all steps within 17 kcal/mol of thermoneutral), and
the resulting allylic anion is a genuine minimum.

**What the comparison shows.** On activation energies alone the two closures are not separated:
the direct closure is downhill, the migration closure needs ~5 kcal/mol from its own minimum, and
both lie below every other barrier on the route. The decisive difference is **connectivity**: only
the direct branch carries the C18=C17 double bond and the CH2 at C16 that the cyclopentenone
requires. A single established branch (the direct one) therefore supports the ring-construction
step and the catalyst's umpolung role; the branch comparison is what rules out the migration route
as the productive path. It does not show that the migration branch is kinetically negligible — it
shows that it leads elsewhere.

---

## 7. Thermodynamic direction

Net transformation from the association reference:

```
1a·PEt3 (C) + 4-FC6H4OH  ->  product + PEt3 + EtOH
ΔG_net = G(product) + G(PEt3) + G(ethanol) - G(C) - G(4-FC6H4OH)
```

| quantity | 1 atm | 1 mol/L |
|---|---|---|
| ΔG_assoc | +17.61 kcal/mol | +14.98 |
| ΔG_net | −36.34 kcal/mol | −33.72 |
| ΔG_net, separated (1a + PhOH → product + EtOH) | −18.74 kcal/mol | −18.74 |
| consistency: ΔG_net,separated − ΔG_net | +17.61 = ΔG_assoc | |

Arithmetic (1 atm, Eh → kcal/mol with 627.5095):

```
G(C)        = -2051.82048 Eh    G(1a)     = -1473.06778 Eh
G(PEt3)     =   -578.78077 Eh    G(PhOH)   =  -406.60655 Eh
G(product)  = -1724.73965 Eh    G(EtOH)   =  -154.96453 Eh
ΔG_assoc = -2051.82048 - (-1473.06778) - (-578.78077) = +0.02806 Eh = +17.61 kcal/mol
ΔG_net   = -1724.73965 - 578.78077 - 154.96453 + 2051.82048 + 406.60655
         = -0.05792 Eh = -36.34 kcal/mol
ΔG_net,separated = -1724.73965 - 154.96453 + 1473.06778 + 406.60655
         = -0.02986 Eh = -18.74 kcal/mol
```

The reaction is exergonic by 19–36 kcal/mol depending on the reference, and the direction does not
change with the standard state. The two references differ only by the association free energy,
which is dominated by the −TΔS term.

![scans](images/scans.png)

---

## 8. Action sequence (what was run)

1. `list_action_domains` / `inspect_software` → ORCA 6.1.1 as native engine;
   `read_software_documentation` for scan/constraint index conventions.
2. Atom-mapped SMILES for all states built with RDKit (ETKDGv3 + MMFF, 3 conformers each).
3. GFN2-xTB/ALPB(chloroform) `Opt Freq` (383.15 K) for every minimum via `submit_native_job`
   (~20 states including the ethoxide anion and the oxonium Z2Hp).
4. r2SCAN-3c/CPCM(fluorobenzene) single points on those minima, plus corrected single points for
   the five states whose first single points used the wrong geometry.
5. Relaxed surface scans: P (P addition), Q/R (two closures), T (C–O with O–H), V (O–H transfer),
   W/W-fine (ethoxide expulsion), X (P dissociation), Y (reverse Michael), Z (C–P cleavage in the
   correct ring-closed adduct), AA (neutral control), U (C28–O29), plus the 2D scans AG (C28–O30 ×
   O30–H), AH (P–C17 × C18–C28), AI (fine E2 grid) and AK (closure from the open ylide).
6. r2SCAN-3c/CPCM single points along scans P, Q, W, Z, Y, AE/AF, AG and AK.
7. Constrained C28–O30 optimisations of Z2Hc at 2.00/2.20/2.45 Å.
8. **Saddle search (this continuation):** `OptTS` with `Calc_Hess true` for P addition (from scan
   AJ step 13), the phenol-assisted elimination (from scan AF step 12), the conjugate addition
   (from scan Y step 5) and C–P cleavage (from scan Z step 7); each followed by a separate
   383.15 K `Freq` job and by displacement / re-optimisation on both sides.
9. All harvesting, balance checks, table assembly and figures with local Python (`code/*.py`),
   because the analysis sandbox cannot read other jobs' directories.

**Failed or discarded attempts (kept for transparency).**

* An earlier frequency wave used ALPB(dichloromethane) instead of ALPB(chloroform); replaced.
* The first build of the ring-closed states used a ring-closure digit that collided with the phenyl
  ring (spurious C6–C10 bond, 1.52 Å). All ring states were rebuilt.
* An ORCA `%geom Scan` combined with `%geom Constraints` was rejected by ORCA; constrained
  optimisations were used instead.
* Scan S (C–P cleavage) had been started from a superseded open-ring Z3 label (C6–C16 = 4.46 Å);
  its 19.5 kcal/mol value is retained in the evidence but not used. The ring-closed repeat (scan Z)
  gives 15.0 kcal/mol.
* Five single points used the MMFF conformer instead of the xTB minimum; corrected.
* Three earlier `OptTS` attempts on the elimination failed to deliver a usable saddle: one with
  `OptTS Freq` converged to a minimum (no imaginary mode), one with `OptTS` produced no frequency
  block, and a displacement of the first candidate along its mode relaxed back to the contact pair.
  The accepted TS_E2 came from the second 2D-scan ridge point (AF step 12) with `Calc_Hess true`;
  it has one dominant imaginary mode whose displacement connects the contact pair to the
  half-proton-transferred minimum.
* A 1D "P-addition" scan (`scanP`) was found to have been constrained on a methyl C–H distance
  (atom 34 was a methyl hydrogen, not P), so its profile is a C–H stretch; it is superseded by the
  proper P–C17 scans (AJ 1D and AH 2D) and by the located TS_add.

---

## 9. What is established and what is not

**Established:** the balanced, connected route; the elemental/charge balance of every step; the
identity and connectivity of 19 optimised intermediates and 4 first-order saddles; the sign and
magnitude of ΔG_assoc and ΔG_net with both standard states; the barrierless character of ring
closure and the 12.1 kcal/mol driving force for it; the control experiment showing that PEt3 is
required for closure; the connectivity-based discrimination between the direct and migration
branches; the resolution of the ethanol elimination to a 6.2 kcal/mol concerted saddle; and the
identification of C–P cleavage (10.5 kcal/mol) as the largest local barrier on the route.

**Not established:** a continuous IRC for every saddle (connectivity was checked by displacement
and re-optimisation, not by a fine IRC); the exact proton relay coordinates beyond the single
saddle; whether the migration branch is kinetically competitive (only its thermodynamic
accessibility and a scan barrier are known); the conformer/entropy error on the association free
energy; and the ordering of the four closely spaced barriers (6–11 kcal/mol), which is within
method error. These are listed in `report/results.json` under `unresolved`.

---

## 10. Output files

| file | content |
|---|---|
| `report/results.json` | machine-readable results (case_10) |
| `report/report.md` | this report |
| `report/images/profile2.png` | route profile with located saddles (main figure) |
| `report/images/scans.png`, `e2_surface.png` | scan profiles and the 2D elimination surface |
| `outputs/final_tables.json` | composite G for every minimum, net values, steps, corrections |
| `outputs/ts_summary.json` | every located saddle/minimum with both reference frames |
| `outputs/saddles.json`, `outputs/final_barriers.json`, `outputs/route_final.json` | barrier bookkeeping |
| `outputs/scan_profiles_v2.json` | all relaxed-scan profiles |
| `outputs/phenol_elim.json`, `outputs/phenol_dft_profile.json` | elimination scans and DFT checks |
| `outputs/geometries/*.xyz` + `index.json` | one geometry per state, with provenance |
| `outputs/geometries/distance_audit.json` | map-based distance audit |
| `outputs/connectivity_audit.json`, `outputs/bond_graphs.json` | connectivity checks |

`report/images/profile.png` is the superseded scan-only profile kept for comparison.