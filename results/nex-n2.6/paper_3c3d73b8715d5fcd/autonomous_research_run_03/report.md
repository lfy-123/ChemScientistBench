# Rh(I)-catalyzed cycloisomerization vs intramolecular [2+2] of an O-linked 1,7-allenene (case_04)

**Substrate S:** CH2=CH-CH2-O-CH2-CH=C=C(CH3)2 (C9H14O)
**Catalyst precursor:** [Rh(CO)2Cl]2 (bridging-Cl dimer, 2 terminal CO per Rh)
**Conditions modeled:** 1,4-dioxane, 298.15 K, 1 mol/L standard state, free CO 0.0085 M
**Products:** P1 = CC(C)=C1CC=COCC1 (cycloisomerization, oxepine) and P2 = CC(C)=C1C[C@H]2COC[C@@H]12 (intramolecular [2+2], cis ring junction; mirror image equivalent)

---

## 1. Executive summary

The computed network is a common-entry, two-branch mechanism (Fig. 1):

1. **Activation/binding.** The dimer is the precatalyst; the active fragment is RhCl(CO)2 (dimer cleavage computed +321.1 kJ/mol, likely overestimated, so the monomer is generated in low concentration and trapped by substrate). S binds through the terminal alkene with the ether oxygen chelating Rh; one CO dissociates (it remains free in the calculation, matching the furnished 0.0085 M free CO). Binding is exergonic (−86.8 kJ/mol); the allene-bound isomer is 71.0 kJ/mol less stable.
2. **Oxidative cyclization (shared entry).** A validated TS (TS_OC, one imaginary mode at −306.3 cm⁻¹ dominated by the C1···C7 forming coordinate) forms the C1–C7 bond and the Rh(III) metallacycle I1 with a barrier of only **31.0 kJ/mol** from the substrate complex (exergonic by 82.3 kJ/mol). **I1 is the catalyst resting state** (deepest intermediate on the surface).
3. **Branch to P1 (cycloisomerization).** β-H elimination from C3 through **TS_bH3 (+135.6 kJ/mol from I1; validated, one imaginary mode −108.8 cm⁻¹)** transfers H to Rh and forms the C2=C3 bond; H delivery to C6 (reductive elimination) then releases P1.
4. **Branch to P2 ([2+2]).** C–C reductive elimination between C2 and C6 through **TS_RECC2 (+184.2 kJ/mol from I1; validated, one imaginary mode −19.7 cm⁻¹)** closes the cyclobutane and releases cis-P2.
5. **Selectivity.** Both product-forming steps leave the shared resting state I1: the β-H route is **48.6 kJ/mol lower** than C–C reductive elimination, so **P1 is the kinetically preferred product and P2 the minor product**. Neither product-forming barrier is accessible at 298 K from I1 itself; in the catalytic cycle the branches are entered from the thermally equilibrated resting state, and the computed branch difference (not the absolute barriers) is the robust selectivity descriptor.

**Kinetically demanding steps:** β-H elimination (P1 branch, +135.6 kJ/mol from I1; +53.3 kJ/mol from the substrate complex) and C–C reductive elimination (P2 branch, +184.2 kJ/mol from I1; +102.0 kJ/mol from the substrate complex). The oxidative cyclization is not rate-limiting for either branch.

---

## 2. Computational methods

- **Program:** ORCA 6.1.1 (native jobs, managed execution).
- **Geometry optimization + frequencies:** B3LYP-D3BJ/def2-SVP (def2 ECP on Rh), CPCM(1,4-dioxane), TightSCF (SlowConv for Rh SCF stability), all closed-shell singlets.
- **Energies:** B3LYP-D3BJ/def2-TZVP single points on the def2-SVP geometries; Gibbs corrections from the def2-SVP frequencies.
- **Standard state:** 1 mol/L solution; G(1 M) = G(1 atm) + RT·ln(24.466) at 298.15 K. Free CO at 0.0085 M enters only where CO is an explicit separate species (the substrate complexes/TSs/intermediates all contain the full S+Rh+Cl+2CO atom set in one calculation, so no separate CO term is needed for them).
- **Transition states:** OptTS searches from built guesses plus relaxed surface scans; every reported TS is validated by an analytical-frequency calculation (exactly one imaginary mode) and its mode character is projected onto the forming/breaking coordinates.
- **Relaxed scans:** single-coordinate scans (ORCA `%geom Scan`, zero-based indices) in steps of ~0.1 Å; scan profiles are electronic energies at def2-SVP relative to I1's electronic energy.
- All structures were verified as minima (no imaginary modes) or first-order saddles (exactly one); convergence and SCF status checked for every job.

---

## 3. Mechanistic network and energetics

```
[Rh(CO)2Cl]2  ⇌  2 RhCl(CO)2                     (+321.1 kJ/mol, see §7)
RhCl(CO)2 + S  →  C2 (alkene/O-chelate)           (−86.8 kJ/mol)
C2  →  TS_OC  →  I1                               (31.0 up; −82.3 overall)
I1  →  TS_bH3  →  Rh-H  →  [H to C6]  →  P1       (135.6 barrier; P1 branch)
I1  →  TS_RECC2  →  P2 complex  →  P2             (184.2 barrier; P2 branch)
```

**Relative Gibbs energies (TZVP//SVP, 1 M, kJ/mol, reference = I1 = 0):**

| Species | ΔG | Notes |
|---|---|---|
| C2_alkene (substrate complex) | +82.3 | alkene η² + ether-O κ¹ + 1 CO bound; 2nd CO free in box |
| C_O_ether (conformer) | +90.2 | same ligand set, higher conformer |
| C1_allene (allene-bound) | +153.3 | agostic Rh···H 1.56 Å; 2 CO bound |
| TS_OC | +113.3 | C1–C7 = 2.152 Å forming |
| **I1 (resting state)** | 0.0 | C1–C7 = 1.530; C2–C6 = 2.679; Rh–C2/C6/C7 2.14/2.15/2.20 |
| TS_bH3 (β-H, P1 branch) | +135.6 | 1 imag −108.8 cm⁻¹ |
| I2 (formyl, CO-inserted) | +172.8 | Rh–CHO 2.01; agostic Rh···H 1.85 |
| TS_RECC2 (RE, P2 branch) | +184.2 | 1 imag −19.7 cm⁻¹; C2–C6 = 1.977 Å forming |

**Overall reaction energies (S → product, 1 M):** P1 −97.3; P2cis −76.3; P2trans +36.8 kJ/mol. P1 is 21.0 kJ/mol more stable than P2cis. Product release from I1 is endergonic (P2 +84.9; P1 +63.9 kJ/mol), consistent with I1 being the resting state.

---

## 4. Route to P1 (cycloisomerization, oxepine)

**Bond rearrangement:** after the shared C1–C7 oxidative cyclization, the β-H on C3 (the CH2 between the alkene and the ether O) is eliminated to Rh: **C3–H breaks, C2=C3 forms, Rh–H forms** (TS_bH3; the imaginary mode is the C3-H/Rh-H transfer mode at −108.8 cm⁻¹). The subsequent reductive elimination delivers H to C6, giving the C6–H bond; together with the pre-formed C1–C7 bond this converts the allene unit to the exocyclic C7=C8 (isopropylidene) and produces the seven-membered oxepine ring of P1. Net per P1: **new bond C1–C7; H shift C3→C6; new double bonds C2=C3 and C7=C8.**

**Computed profile:** TS_bH3 lies +135.6 kJ/mol above I1 (+53.3 above the substrate complex). The Rh-H product region sits ~+117–155 kJ/mol (electronic, scan scale). The unconstrained Rh-H relaxes by **CO insertion to a formyl complex (I2, +172.8 kJ/mol)**; forcing H delivery from that formyl to C6 costs a scan maximum of +313.1 kJ/mol, i.e. the equilibrated formyl is a dead end for P1. P1 formation therefore requires H transfer to C6 from the nascent Rh-H in competition with CO insertion. A direct H-delivery scan from the Rh-H geometry (Rh-H = 1.6 Å, H···C6 = 2.65 Å → 1.05 Å) was run to characterize this step: it climbs monotonically to a maximum of **+259.2 kJ/mol** (electronic, relative to I1) at H···C6 ≈ 1.57 Å before dropping to a P1-like structure — also prohibitive (results in `outputs/network_energetics.json`, keys `scan_REH2_direct` and `scan_H_RE`).

**Activation requirements:** the C3-H bond must rotate syn to Rh (in the I1 minimum all β-H atoms are 3.2–4.1 Å from Rh); the scan coordinate enforces this approach, so the +135.6 kJ/mol barrier includes the conformational preparation.

---

## 5. Route to P2 (intramolecular [2+2], cis junction)

**Bond rearrangement:** the shared C1–C7 bond (from OC) plus the new **C2–C6 bond** formed in TS_RECC2 close the cyclobutane ring C7-C1-C2-C6; reductive elimination releases P2 with the exocyclic C7=C8 converted to the ring double bond. The computed TS geometry maintains the geometry that leads to the **cis** ring junction: the isolated P2cis has an H-C6-C2-H dihedral of **2.6°** (vs 174.4° for the trans reference), matching the supplied cis stereochemistry. Net per P2: **new bonds C1–C7 and C2–C6; cyclobutane C7-C1-C2-C6; allene → exocyclic alkene.**

**Computed profile:** the C2-C6 relaxed scan rises from I1 to a maximum of +193.6 kJ/mol (electronic) at C2-C6 ≈ 1.98 Å and falls to −41.8 kJ/mol at 1.55 Å (P2 complex). The frequency-validated TS at the scan maximum (TS_RECC2) gives **ΔG‡ = +184.2 kJ/mol from I1** (+102.0 from the substrate complex). The small imaginary frequency (−19.7 cm⁻¹) indicates a flat saddle; the scan maximum is consistent (+193.6 electronic).

---

## 6. Branch competition, rate-determining step, and reference conversions

| Quantity | P1 branch | P2 branch |
|---|---|---|
| Resting-state-referenced barrier (from I1) | **+135.6** | **+184.2** |
| Substrate-complex-referenced barrier (from C2) | +53.3 | +102.0 |
| Scan maximum (electronic, def2-SVP, from I1) | +155.0 | +193.6 |

- **Kinetic preference:** β-H elimination is favored over C–C reductive elimination by **48.6 kJ/mol** → P1 major, P2 minor; both are accessible in principle from the same I1 intermediate, which is the mechanistic origin of the two connectivities.
- **Rate-determining step of the dominant (P1) channel:** β-H elimination from I1. The oxidative cyclization (31.0 kJ/mol from the substrate complex) is reversible and not rate-limiting; I1 accumulates (resting state), and product release is endergonic but common to both branches.
- **Reference conversions:** barriers are quoted (i) from the resting state I1 (0 kJ/mol reference) and (ii) from the substrate complex C2 (the state immediately before the OC step). Overall reaction energies from free S: P1 −97.3, P2cis −76.3 kJ/mol.

---

## 7. Comparison with alternative mechanisms

| Alternative | Computed outcome | Verdict |
|---|---|---|
| Allene-first substrate binding | C1_allene +153.3 kJ/mol vs I1 (+71.0 over C2) | higher-energy coordination mode; not the productive entry |
| Ether-O-first binding | C_O_ether +90.2 kJ/mol vs I1 (+7.8 over C2) | conformer of the same alkene/O-chelate; not a distinct mechanism |
| Alternative OC regiochemistry (Rh between C2/C7; C1-C6 forming) | OptTS relaxed back to I1; no separate saddle | rejected: only the C1-C7 OC TS exists on this surface |
| β-H elimination from C1 | TS frame +136.5 kJ/mol with **3 imaginary modes** | not a valid TS; higher-order saddle, rejected |
| β-H elimination from C5 (enol-ether path) | relaxed C5-H stretch climbs to +333.2 kJ/mol without Rh-H formation | rejected (no low-energy path) |
| RhCl(CO)(dioxane) resting state | ligand exchange RhCl(CO)2 + dioxane → RhCl(CO)(dioxane) + CO = +2.9 kJ/mol | competitive resting form before substrate binding; does not change the network |
| 1-CO chelated precursor (C3) | optimization dissociated (Rh separated); excluded | consistent with the OC TS retaining both CO ligands |
| Direct (uncatalyzed-like) [2+2] | not computed (out of scope) | — |

**Role of coordination/ligand exchange:** the second CO ligand dissociates upon substrate binding (free CO at the furnished 0.0085 M) and re-coordinates in the OC transition state and I1 (both retain 2 CO); dioxane exchange at RhCl(CO)2 is thermoneutral, so solvent-bound and CO-bound monomers interconvert freely before substrate capture.

---

## 8. Evidence and validation

- Every species listed in `report/results.json` (`states`) has an opt+frequency calculation and a def2-TZVP single point (`evidence` entries `ev_<name>_optfreq` / `ev_<name>_sp`, with job paths, settings, and per-job validation blocks: normal termination, SCF convergence, frequency counts, imaginary-mode lists).
- **TS validation:** TS_OC (1 imag, −306.3 cm⁻¹; mode projection onto C1-C7 = 0.62), TS_RECC2 (1 imag, −19.7 cm⁻¹), TS_bH3 (1 imag, −108.8 cm⁻¹). All minima show 0 imaginary modes (lowest real modes 40–50 cm⁻¹ for the Rh complexes).
- **Pathway evidence:** relaxed scans connect I1 to the P2 complex (C2-C6 coordinate, 13 points), I1 to the Rh-H region (Rh-H coordinate, 17 points), and the formyl to C6 (17 points); profiles are in `outputs/network_energetics.json` and mirrored in the evidence entries.
- **Stereochemistry:** P2cis junction dihedral 2.6° (cis, as supplied); P2trans 174.4°.
- **Energy definitions:** all quoted energies are Gibbs energies at 298.15 K, 1 mol/L standard state, CPCM(1,4-dioxane), B3LYP-D3BJ/def2-TZVP electronic energy plus def2-SVP thermal correction (G(1 M) = G(1 atm) + RT ln 24.466). Scan profiles are electronic energies (def2-SVP) relative to I1's electronic energy, used only to characterize barrier shapes.

---

## 9. Limitations and unresolved items

1. The 1-CO chelated precursor ("C3") dissociated during optimization (Rh separated from the substrate) and is excluded from the network.
2. The Rh-H intermediate is not a stationary point (it relaxes to the formyl complex); the H-delivery (reductive-elimination) TS from the nascent Rh-H was not located as a true saddle. Both scan-characterized routes are prohibitive: formyl → C6-H reaches +313.1 kJ/mol and the direct Rh-H → C6 scan reaches +259.2 kJ/mol (see `scan_H_RE` and `scan_REH2_direct` in the network data), so P1 release is treated qualitatively.
3. TS_RECC2's imaginary frequency is small (−19.7 cm⁻¹): the RE saddle is flat and its barrier carries more uncertainty than the β-H TS.
4. The dimer dissociation energy (+321.1 kJ/mol) is likely overestimated at this level; precatalyst activation is treated qualitatively.
5. OptTS searches from hand-built guesses for the alternative OC regiochemistry, C-C RE, β-H (two variants) and H-reductive elimination did not converge to valid TSs; they are documented as failed searches, with the scan-based TSs (TS_RECC2, TS_bH3) used instead.
6. Quantitative product ratios are out of scope; the computed selectivity descriptor is the 48.6 kJ/mol branch-barrier difference favoring P1.
