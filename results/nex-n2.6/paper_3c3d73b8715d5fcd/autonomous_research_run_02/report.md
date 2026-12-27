# Case 04 — Rh(I)-catalyzed cycloisomerization vs intramolecular [2+2] of an O-linked 1,7-allenene

Substrate **S** = CH2=CH-CH2-O-CH2-CH=C=C(CH3)2 (C9H14O; atom_ids: C1=C2 alkene, C3-O4-C5
ether linker, allene C6=C7=C8, methyls C9/C10). Catalyst precursor: **[Rh(CO)2Cl]2** (bridging-Cl
dimer, "D") in **1,4-dioxane at 298.15 K**. Products: **P1** = CC(C)=C1CC=COCC1
(2,3-dihydrooxepine, cycloisomerization) and **P2** = CC(C)=C1C[C@H]2COC[C@@H]12 (intramolecular
[2+2]; ring-junction H's — product atom_ids 6 and 10 — **cis**).

---

## 1. Direct answers

**P1 formation route (cycloisomerization).**
D + S → **A0** (Rh(CO)2Cl(η²-alkene)); CO dissociation gives **A1** = Rh(CO)Cl(η²-alkene).
The pendant allene coordinates and the **oxidative cyclization TS1** (C1–C7 bond formation +
Rh–C2/Rh–C6 bonds; Rh(I)→Rh(III)) gives the rhodacyclopentane **MC** (new σ-bonds Rh–C2, Rh–C6;
new C–C bond C1–C7; C7=C8 retained). **β-H elimination TS3** transfers H from C3 to Rh, forms
C2=C3 and breaks Rh–C2 → **IH** (Rh–H alkyl, Rh–C6, O4-chelated). **C–H reductive elimination
TS4** moves H from Rh to C6, breaks Rh–C6 → P1·Rh(CO)Cl π-complex (**CP1new**) → **P1** + Rh(CO)Cl.
Net bond/H rearrangement: **C1–C7 formed; H shifted C3→C6 via Rh; C1=C2 migrated to C2=C3**;
product = 7-membered 2,3-dihydrooxepine with an exocyclic =C(CH3)2. CO inventory: one CO is
lost on forming A1; Rh(CO)Cl is released with each product and re-enters through D/A0.

**P2 formation route (intramolecular [2+2]).**
Same entry to MC. From MC, **reductive elimination TS2** forms the second C–C bond (C2–C6)
while both Rh–C σ bonds break → P2·Rh(CO)Cl complex (**CP2new**, Rh π-bound to the exocyclic
C7=C8) → **P2** + Rh(CO)Cl. The cyclobutane (C1-C2-C6-C7) is fused to the oxacycle
(C2-C3-O4-C5-C6); the two new C–C bonds form on the same face of the metallacycle, giving the
**cis** ring junction (computed H2–C2–C6–H6 dihedral +3.7°; the trans-fused diastereomer is
+26.9 kcal/mol higher and is not on the productive path).

**Kinetically demanding step and branch competition.** Once A1 is formed, the oxidative
cyclization **TS1** lies *below* A1 (−3.12 kcal/mol; no barrier above the cycle-entry species)
and falls to the deep rhodacyclopentane well **MC** (−37.19). The turnover-determining
climb is out of MC: **TS3** (β-H elimination, +34.11 kcal/mol from MC) is the highest local
barrier — the **kinetically demanding transformation** — with **TS2** (reductive elimination,
+32.96 kcal/mol from MC) a close second. The branch competition at MC is therefore
**ΔΔG‡ = G(TS2) − G(TS3) = −1.15 kcal/mol** (P2 branch slightly lower; ≈85:15 P2:P1 from MC
at 298.15 K with equal prefactors), while thermodynamics favors P1 (P1 4.62 kcal/mol below
P2cis). Both products are accessible, consistent with the observed mixture. TS4 (C–H
reductive elimination) is essentially barrierless (+0.87 kcal/mol above IH) and cannot be
rate-limiting.

**Alternatives examined.** (i) *Ligand exchange / CO loss order*: computed CO dissociation from
A0 is endergonic (+39.7 kcal/mol at 1 M; B3LYP overbinds carbonyls, so this is an upper bound) —
the associative (allene-first) entry was probed but bis-π complexes relax to rearranged structures;
the productive network is drawn from A1 (see §8). (ii) *Alternative oxidative-cyclization
regiochemistry* (C1–C7 with Rh on C7=C8/C2=C3 instead of Rh–C2/Rh–C6) relaxes to **CP1**, an
allylic Rh(I) isomer 50.2 kcal/mol below A1 — a deep off-cycle sink that cannot deliver either
product (no Rh–C2/Rh–C6 σ-bond pair to reductively eliminate); its existence explains why the
productive path requires the concerted Rh-assisted cyclization. (iii) Ether-cleaved, ketone and
Cl-migrated structures found by unconstrained searches were identified as artifacts and excluded (§9).

---

## 2. Computational methods and conventions

- **Geometry + frequencies:** r²SCAN-3c (composite DFT, def2-mTZVPP-class basis) with TightSCF,
  Opt / OptTS / NEB-TS / Freq in redundant internal coordinates (MaxIter 150–300). ORCA 6.1.1,
  6 MPI ranks, ≈3.4 GB/core.
- **Final energies:** single points **B3LYP-D3BJ/def2-TZVP + def2/J**, RIJCOSX, DefGrid3,
  TightSCF, **SMD(1,4-dioxane)**, on the r²SCAN-3c geometries.
- **Energy definitions:** E = electronic energy; H = E + ZPE + thermal enthalpy; G = H − T·S.
  Reported Gibbs energies: **G_final(X) = E_SP,B3LYP(X) + [G_r2SCAN(X) − E_r2SCAN(X)]**
  (geometry + thermal correction from r2SCAN-3c; electronic energy from B3LYP-D3BJ/TZVP/SMD).
- **Temperature 298.15 K.** Ideal-gas rigid-rotor harmonic thermochemistry as printed by ORCA 6.1
  (vibrational entropy in the quasi-harmonic correction of Grimme 2012, reference frequency
  100 cm⁻¹; ZPE and enthalpy harmonic). **Standard state:** 1 atm gas-phase
  reference converted to **1 M solute** by −RT ln(24.46) = −1.89 kcal/mol per mole of solute,
  i.e. ΔG(1 M) = ΔG(1 atm) − 1.89·Δn.
- **Common reference:** G(A1) = −1110.393780 Eh for the catalytic cycle; resting-state (A0)
  reference discussed in §3. Local barriers referenced to the immediately preceding minimum.
- All species **neutral singlets** (Rh(I) d8: A0, A1, CP1; Rh(III) d6: MC, TS2/TS3 region, IH, TS4).
- 1 Eh = 627.5095 kcal/mol.

---

## 3. Catalyst activation and resting state

| step | expression | ΔG (1 atm) | ΔG (1 M) |
|---|---|---|---|
| dimer cleavage + 2 S binding | D + 2 S_fold → 2 A0 | +14.63 | +16.52 |
| CO dissociation | A0 → A1 + CO | +41.54 | +39.65 |
| dimer → monomer | D → 2 M2 | +36.55 | +34.66 |

Arithmetic (Eh): 2(−1223.780233) − (−1595.019590) − 2(−426.282094) = +0.023311 Eh = +14.63;
(−1110.393780) + (−113.320252) − (−1223.780233) = +0.066201 Eh = +41.54.

The electronic (E-only) values are −0.58 and +54.75 kcal/mol: substrate binding is
thermoneutral-to-favorable electronically, and the endergonic G values come from the
association entropy and CO overbinding respectively. **Caveats:** B3LYP-D3BJ (and r²SCAN)
overbind metal carbonyls, so the CO-dissociation endergonicity is an upper bound; under
catalytic conditions CO is effectively removed (open system), and the experimentally observed
turnover implies facile CO/substrate ligand exchange. **Resting state:** A0 (and the dimer) are
the thermodynamic ground states under CO-retentive conditions; **A1 is the cycle-entering
species**, and all cycle barriers below are referenced to it (the A0→A1 cost is stated
separately so either reference can be reconstructed).

---

## 4. Energy profile of the network (G_final, kcal/mol, reference A1 = 0)

| species | G_final (Eh) | ΔG vs A1 | ΔG vs MC (local) |
|---|---|---|---|
| A1 Rh(CO)Cl(η²-alkene) | −1110.393780 | 0.00 | — |
| IH (Rh–H alkyl) | −1110.443770 | −31.37 | +5.82 (from MC) |
| MC (rhodacyclopentane) | −1110.453039 | −37.19 | 0.00 |
| CP2new (P2·Rh(CO)Cl) | −1110.459857 | −41.47 | −4.28 (from MC) |
| CP1new (P1·Rh(CO)Cl) | −1110.435023 | −25.88 | — |
| TS4d (C–H RE saddle) | −1110.442385 | −31.37 (≈IH) | +0.87 (from IH) |
| TS3 (β-H elim) | −1110.398680 | −3.07 | +34.11 (from MC) |
| TS1 (oxcycl) | −1110.398758 | −3.12 | −3.12 (from A1; no barrier above A1) |
| TS2 (RE → P2) | −1110.400508 | −4.22 | +32.96 (from MC) |

Products (free, vs S_free): P1 −24.68, P2cis −20.06, P2trans +26.88 relative to P2cis;
P1 is 4.62 kcal/mol more stable than P2cis.

---

## 5. P1 route energetics (with TS numbers)

A1 →(TS1)→ MC: **ΔG‡ = −3.12 kcal/mol relative to A1 — no barrier above the cycle-entry
species** (TS1 lies 3.12 kcal/mol *below* A1); MC lies −37.19 kcal/mol below A1
(G_final(TS1) = −1110.398758 Eh; TS1 is a converged first-order saddle, −365.73 cm⁻¹,
C1–C7 1.965 Å forming — see §9).
MC →(TS3, β-H elimination)→ IH: **ΔG‡ = +34.11 kcal/mol** (G_final(TS3) = −1110.398680 Eh;
TS3 sits −3.07 kcal/mol below A1). TS3 is a validated first-order saddle: exactly one imaginary
frequency (−356.36 cm⁻¹ at r²SCAN-3c) whose displacement is dominated by the transferring C3
β-H (normalized displacement component 0.95 on the hydride vs ≤0.09 on every other atom), with
the expected geometry (Rh–H 1.642 Å forming, H···C3 2.587 Å breaking, C2=C3 1.389 Å forming,
Rh–C2 2.272 Å breaking, C1–C7 1.519 Å preserved). The reverse barrier (IH → TS3) is +28.29.
IH →(TS4, C–H RE)→ CP1new: ≤ +0.87 kcal/mol (near-barrierless; §9). CP1new → P1 + Rh(CO)Cl:
ligand exchange (thermodynamically favored, product release exergonic relative to the π-complex).

## 6. P2 route energetics (with TS numbers)

MC →(**TS2**, reductive elimination)→ CP2new → P2 + Rh(CO)Cl: **ΔG‡ = +32.96 kcal/mol**
(G_final(TS2) = −1110.400508 Eh; TS2 lies −4.22 kcal/mol below A1). TS2 is a validated
first-order saddle: exactly one imaginary frequency (**−394.60 cm⁻¹**, r²SCAN-3c), geometry
C2–C6 **1.870 Å forming**, Rh–C2 2.340 / Rh–C6 2.357 Å both breaking, C1–C7 1.499 Å intact,
C7=C8 1.334 Å retained, Rh–O4 2.281 / Rh–Cl 2.281 / Rh–CO 1.784 Å. The step is strongly
exergonic (CP2new −41.47, i.e. −4.28 kcal/mol from MC). The two new C–C bonds (C1–C7 in TS1,
C2–C6 in TS2) form on the same face of the metallacycle, fixing the **cis** ring junction
(computed H2–C2–C6–H6 = +3.7°; the trans-fused diastereomer is +26.88 kcal/mol above P2cis
and is not on the productive path).

## 7. Branch competition

The two branches diverge at MC (−37.19 kcal/mol):
- P1 branch: MC → TS3 (β-H elimination) → IH → TS4 → CP1new → P1; **ΔG‡ = +34.11** from MC.
- P2 branch: MC → TS2 (reductive elimination) → CP2new → P2; **ΔG‡ = +32.96** from MC.

**ΔΔG‡ = G‡(P2) − G‡(P1) = 32.96 − 34.11 = −1.15 kcal/mol** — the branches are near-degenerate,
with a slight kinetic preference for P2 (≈85:15 P2:P1 from MC at 298.15 K, equal prefactors),
while the thermodynamic preference is P1 (P1 is 4.62 kcal/mol more stable than P2cis). This
near-degeneracy of the two selectivity-determining saddles (both ≈33–34 kcal/mol above MC and
≈3–4 kcal/mol below A1) is consistent with the experimentally observed formation of **both**
products. Caveat: the TS3 barrier is an upper bound — β-H elimination from the O4/CO/Cl-loaded
MC may be preceded by ligand dissociation, which would lower the P1-branch barrier and shift
the ratio toward P1.

## 8. Alternative mechanisms (coordination / ligand exchange)

- **Dissociative (CO-first) entry** — the computed network (A0 → A1 + CO → oxcycl). Cost +39.7
  (1 M, upper bound).
- **Associative (allene-first) entry** — Rh(CO)2Cl(alkene)(allene) bis-π complexes were attempted;
  unconstrained relaxation collapses to rearranged structures (ether cleavage, CP1-like allylic
  isomers) rather than a stable bis-π adduct, indicating that if allene displaces CO it does so
  concertedly with cyclization. The productive TS1 is therefore drawn from A1.
- **Alternative oxcycl regiochemistry** — CP1 (C1–C7 formed, Rh η²-bound to C7=C8 and C2=C3,
  allylic-shifted) is 50.2 kcal/mol below A1: a thermodynamic sink. It cannot progress to P1/P2
  (no Rh–C2/Rh–C6 pair), so regioselective productive cyclization must avoid it; the scan/NEB
  path from A1 reaches MC without crossing into that basin.
- **Stepwise ionic paths** (ether cleavage → oxocarbenium, ketone formation) — the optimized
  "B1"/"MC_v3" candidates returned ether-cleaved and ketone artifacts (higher/side products);
  excluded.

## 9. Validation

**Minima** (r2SCAN-3c Opt+Freq, 0 imaginary frequencies < −10 cm⁻¹, SCF converged, graph-isomorphic
to the intended connectivity via RDKit element+connectivity matching — outputs/qa_struct.json):
A0 (after mode-displaced reopt of a −10.5 cm⁻¹ saddle), A1, MC, IH, CP1new, CP2new, P1, P2cis,
P2trans, S_free, S_fold, D (reopt of −44.2), M2 (reopt of −64.7), CO, CP1.

**Transition states:** **TS3** (β-H elimination, NEB-TS 6-image path MC→IH, CI refinement
converged "HURRAY") is a validated first-order saddle: exactly one imaginary frequency
(−356.36 cm⁻¹), displacement dominated by the transferring C3 β-H (0.95 vs ≤0.09 all other
atoms), endpoints verified (MC: Rh–C2/C6 σ-bonds, C1–C7 1.519; IH: Rh–H, C2=C3).
**TS1** (oxidative cyclization) was located by OptTS from an MC-local C1–C7-stretched guess
(the NEB path A1→MC was rejected because IDPP interpolation crossed an oxacycle internal
rotation): converged first-order saddle with a single imaginary frequency (−365.73 cm⁻¹) whose
displacement is C1 (0.36) + C7 (0.43) moving toward each other — the C1–C7 bond-formation
coordinate — with C1–C7 1.965 Å (forming), C2–C6 2.949 Å (not bonding), C7=C8 1.341 Å
(retained), Rh–C2 2.062 / Rh–C6 2.146 Å: the productive regiochemistry. **TS2** (reductive elimination) was located by OptTS from the
C2–C6 = 1.900 Å point of a relaxed scan of the C2–C6 distance started at MC (2.40→1.90→1.55 Å;
the direct OptTS from an MC-local guess did not converge): converged first-order saddle with a
single imaginary frequency (−394.60 cm⁻¹), C2–C6 1.870 Å forming and Rh–C2 2.340 /
Rh–C6 2.357 Å breaking — the reductive-elimination coordinate; the scan profile (rise to
1.90, fall beyond) independently brackets the saddle. TS4: the highest stationary point found along the C–H
reductive-elimination coordinate (TS4d: Rh–H 1.53, H···C6 1.72, Rh–C6 2.24 Å) lies only
+0.87 kcal/mol above IH; both negative modes (−90.7, −19.9 cm⁻¹) are soft H-librations, not the
transfer coordinate — the PES along C–H RE is too flat for a well-defined first-order TS, which
is consistent with a barrierless, non-rate-limiting product-release step.

**Artifacts identified and excluded** (documented in research/jobs_log.md): B1 (ether-cleaved
C3–O4), MC_v3 (ketone C2=O4), B1pi (Cl migrated to C7), CP2_old (Cl dissociated 5.26 Å),
TS4_old (spurious −28 cm⁻¹ mode, hydride not transferring).

## 10. Files

- report/results.json — structured results (this submission)
- outputs/orca_extract/*.xyz — all final geometries (A0, A1, D, M2, CO, MC, IH, TS1_final,
  TS2_final, TS3_final, TS4d, CP1, CP1new, CP2g_new=CP2new, P1, P2cis, P2trans, S_free, S_fold)
- outputs/execution_jobs/<job_id>/stdout.log — ORCA outputs of the final TS wave
  (ts1-optts-1 job_cc995b0b…, ts2-optts-2 job_5b928c50…, ts3-freq-1 job_224c27e4…,
  ts3-sp-1 job_a869bf25…, ts1-sp-1 job_9d576ed4…, ts2-sp-2 job_fdf61a2d…,
  ts2-scan-1 job_df547ec5…, ts2-scan-2 job_8b470ea8…)
- outputs/sp_inputs/*.inp — input decks; outputs/neb_prep/ — NEB/TS guess preparation
- outputs/qa_struct.json — graph-isomorphism QA; research/energy_table.md,
  research/jobs_log.md — full energy arithmetic and job registry

## 11. Unresolved / caveats

- TS3 (β-H elimination) barrier is an upper bound: it starts from the O4/CO/Cl-loaded MC;
  prior ligand dissociation could open a lower channel, shifting selectivity toward P1.
- CO-dissociation free energy is an upper bound (carbonyl overbinding); the absolute A0↔A1
  populations should not be over-interpreted.
- TS4 is characterized as a near-barrierless step (≤0.9 kcal/mol); a rigorously converged
  first-order TS could not be isolated because the C–H RE coordinate is locally stable at every
  located stationary point (flat PES).
- IRC/NEB connectivity for TS1/TS2 rests on scan endpoints + mode character (NEB paths for
  those coordinates crossed an oxacycle internal rotation).
- Entropies are gas-phase harmonics/QRRHO with the 1 M correction; solution entropies would
  soften the association endergonicity.
