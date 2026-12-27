# Kinetically Favored Intramolecular Rearrangement of cis-1,2-bis(buta-1,3-dienyl)cyclopropane (3a)

**Paper:** paper_a3892396b1843698 · **Schema:** batch4.open_research.v2 · **Date:** 2026-12-10
**Thermodynamic state used throughout:** gas phase, 298.15 K, 1 atm standard state.

## 1. Research question

Which intramolecular thermal rearrangement is kinetically favored for the supplied
cyclopropane-bridged polyene cis-1,2-bis(buta-1,3-dienyl)cyclopropane (**3a**, C11H14,
atom-mapped SMILES in `data/systems.json`), and what molecular mechanism explains that
preference?

## 2. Answer in brief

The favored pathway is the **divinylcyclopropane-type Cope ([3,3]-sigmatropic) rearrangement**
to the cyclohexa-1,4-diene product **P_A** (new bond C10–C13, ring bond C1–C2 broken):

| pathway | bond changes (map ids) | ΔG‡ (SVP) | ΔE‡ (TZVP) | ΔE‡ (DLPNO-CCSD(T)/TZVPP) |
|---|---|---|---|---|
| **A — Cope [3,3]** | break C1–C2, form C10–C13 | **23.88** | 21.86 | **24.57** |
| C — VCP-type formal [1,3] | break C1–C3, form C3–C10 | 64.65 | 64.84 | 64.87 |
| B — [1,5]-C shift | break C1–C3, form C3–C16 | 100.62 | 100.14 | 102.24 |

All values in kcal/mol, referenced to the lowest reactant conformer **r0** (the Cope-ready
folded conformer r5 lies only +0.74 kcal/mol above r0, so conformational preparation is included
in the reference). The ranking is identical at all three levels of theory: the Cope route is
favored by **>41 kcal/mol** over the VCP-type route and **>77 kcal/mol** over the [1,5]-shift.

**Mechanism.** The Cope TS is **concerted and closed-shell**:

* Unrestricted broken-symmetry single points (guess=mix) at the Cope TS collapse exactly to the
  restricted solution: E(U) = E(R) = −427.013107312 Eh, **⟨S²⟩ = 0.000**.
* A pure C1–C2 ring-opening scan (U-wB97X-D, 1.53 → 3.03 Å) rises **monotonically** by
  84.8 kcal/mol with **⟨S²⟩ = 0.000 at all 16 points** — no ring-opened diradical intermediate
  and no plateau exists on this coordinate.
* NBO at the Cope TS shows the forming C10–C13 bond orbital already present (occupancy 1.589 e)
  while the breaking C1–C2 bond orbital has disappeared from the Lewis structure — the two bonds
  reorganize simultaneously, as expected for a 6-electron aromatic-like [3,3] transition state.

By contrast, the VCP-type TS has genuine **diradical character**: the broken-symmetry solution is
4.16 kcal/mol below the restricted one with **⟨S²⟩ = 0.631**, and the forming C3–C10 bond is
still non-Lewis in NBO (breaking C1–C3 occupancy 1.658 e) — the signature of the stepwise
vinylcyclopropane rearrangement. The [1,5]-shift TS is also closed-shell (⟨S²⟩ = 0.000) but its
barrier is prohibitive.

All three products are exergonic (ΔG: P_A −8.60, P_C −14.25, P_B −19.19 kcal/mol; CCSD(T)
electronic: −12.5, −18.3, −21.7 kcal/mol), so 3a is under **kinetic control**: it produces P_A
even though P_B is the thermodynamic sink.

## 3. System, atom mapping and stereochemistry

The reactant is defined by the atom-mapped SMILES in `data/systems.json` (25 atoms: C1,C2
stereogenic ring carbons; C3 = ring CH2; arms C8=C10–C14=C16 and C11=C13–C18=C20; explicit H
map ids 4–7, 9, 12, 15, 17, 19, 21–25). Both stereocenters are retained (C1 = R, C2 = S; meso
cis arrangement). 3D structures were built with RDKit (ETKDG + MMFF) preserving map ids, and the
products were constructed from mapped product SMILES with the reactant H map ids re-attached, so
every distance reported below is tracked by the **same atom ids** in reactant, TS and product.

The map-consistent bond reorganizations are:

* **Cope (P_A):** C1–C2 breaks (1.532 → 2.115 → 2.583 Å along r0 → TS → P_A) while C10–C13
  forms (5.309 → 2.330 → 1.553 Å).
* **VCP (P_C):** C1–C3 breaks (1.505 → 2.244 → 2.378 Å) while C3–C10 forms (3.797 → 2.661 → 1.547 Å).
* **[1,5]-shift (P_B):** C1–C3 breaks (1.505 → 2.142 Å at TS) while C3–C16 forms (5.426 → 2.251 Å at TS).

## 4. Computational strategy

1. **Conformer search:** CREST/GFN2-xTB on the MMFF geometry → ranked ensemble; five distinct
   low-lying conformers refined at wB97X-D/def2-SVP (opt+freq).
2. **Pathway scans:** relaxed scans (opt=modredundant) along each forming bond from the
   matched folded conformer (r5 for Cope, r1 for VCP, r2 for [1,5]).
3. **TS locations:** opt=(ts,calcfc,noeigentest)+freq from the scan maxima; each TS verified to
   have exactly one imaginary frequency (−364.4, −479.0, −457.8 cm⁻¹ for A, C, B).
4. **Refinement:** wB97X-D/def2-TZVP+NBO single points (energies + bond occupancies) and
   DLPNO-CCSD(T)/def2-TZVPP (ORCA 6.1.1) single points on the def2-SVP geometries.
5. **Open-shell tests:** U-wB97X-D/def2-SVP guess=mix single points at every TS, plus an
   unrestricted C1–C2 stretch scan from r0 (diradical diagnostic).
6. **Connectivity:** IRC (calcfc) from each TS; relaxed scans as continuous reactant→product paths.

All calculations ran as managed native jobs (Gaussian 16 C.01, ORCA 6.1.1, xTB/CREST); all
parsing/consolidation ran as managed Python analysis programs (`code/*.py`), consolidated in
`outputs/final/final_analysis.json`.

## 5. Conformational landscape (free energies vs r0, kcal/mol)

| conformer | rel. G | character |
|---|---|---|
| r0 | 0.00 | global minimum; both dienes s-trans; C10···C13 = 5.31 Å |
| r1 | +0.18 | arm-to-CH2 folded (VCP-ready); C3···C10 = 3.12 Å |
| r5 | +0.74 | **Cope-ready**: arms cis-eclipsed, C10···C13 = 3.47 Å, ring C1–C2 pre-stretched to 1.546 Å |
| r4 | +1.28 | folded |
| r2 | +2.38 | s-cis diene ([1,5]-ready) |

In r0 the two ring H atoms (H4, H5) sit on the same face (z = −1.24 for both) and both arms on
the opposite face (z = +0.25) — the cis-eclipsed arrangement. Folding to r5 costs only +0.74
kcal/mol and already elongates the ring C1–C2 bond (1.532 → 1.546 Å): the cyclopropane bridge
**preorganizes** the two diene termini for the [3,3] reorganization at almost no energetic price.

## 6. Transition states and barrier evidence

* **TS_A (Cope):** C1–C2 = 2.115 Å (breaking), C10–C13 = 2.330 Å (forming), ring base intact
  (C1–C3 = C2–C3 = 1.498 Å). One imaginary frequency (−364.4 cm⁻¹) dominated by the
  simultaneous C1–C2 break / C10–C13 form.
* **TS_C (VCP):** C1–C3 = 2.244 Å (breaking), C3–C10 = 2.661 Å (forming), one imaginary
  frequency (−479.0 cm⁻¹). IRC runs completed in both directions (25 points each), descending
  monotonically toward r1 (reverse) and P_C (forward).
* **TS_B ([1,5]):** C1–C3 = 2.142 Å (breaking), C3–C16 = 2.251 Å (forming), one imaginary
  frequency (−457.8 cm⁻¹).

The relaxed scans connect each reactant conformer continuously over its TS region into the
product basin (e.g. scan A: r5 → +21.5 kcal/mol at d(C10–C13) = 2.27 Å → −7.6 kcal/mol at
1.71 Å, i.e. into the P_A basin), which is the primary connectivity evidence.

## 7. Electronic character: concerted vs stepwise, closed-shell vs open-shell

| test | Cope TS | VCP TS | [1,5] TS |
|---|---|---|---|
| E(U-wB97XD) / Eh | −427.013107 | −426.947483 | −426.886987 |
| E(R-wB97XD) / Eh | −427.013107 | −426.940855 | −426.886987 |
| stabilization of U vs R | 0.000 | **4.16 kcal/mol** | 0.000 |
| ⟨S²⟩ | 0.000 | **0.631** | 0.000 |

* Cope TS: no broken-symmetry solution exists → closed-shell; NBO shows simultaneous
  reorganization (C1–C2 BD absent, C10–C13 BD = 1.589 e) → **concerted [3,3]**.
* VCP TS: broken-symmetry solution 4.16 kcal/mol lower with ⟨S²⟩ = 0.631 and the forming bond
  still absent from the NBO Lewis structure → **diradical (stepwise) character**, as expected for
  the thermally stepwise vinylcyclopropane rearrangement.
* Diradical scan: stretching C1–C2 alone to 3.03 Å costs +84.8 kcal/mol with ⟨S²⟩ = 0 at every
  point and no plateau — ring opening alone does not produce a diradical intermediate, which is
  why the stepwise route cannot compete with the concerted Cope route on this system.

## 8. Role of the cyclopropane bridge

The bridge does three quantifiable things:

1. **It fixes the arms cis-eclipsed.** In the reactive conformer r5 the two diene termini that
   must couple (C10 and C13) are held 3.47 Å apart (5.31 Å in the extended global minimum) at a
   cost of only +0.74 kcal/mol — a preorganized near-ideal geometry for a [3,3] TS.
2. **It is the breaking bond.** The TS C1–C2 distance (2.115 Å) shows the cyclopropane bond
   itself is the σ-bond that donates into the 6-electron reorganization; the strain released by
   opening the ring (ring-opened products are 8.6–19.2 kcal/mol exergonic) helps drive the TS.
3. **It selects the stereochemical outcome.** Because the arms are cis on the ring, only the
   C10···C13 coupling is geometrically accessible at low cost; the competing VCP/[1,5] routes
   require breaking a different ring bond (C1–C3) from conformers that are either higher in free
   energy for that motion or pay a much larger electronic penalty (diradical TS at 64.7 kcal/mol;
   forbidden-topology [1,5] at 100.6 kcal/mol).

## 9. Validity checks performed

* TS validity: exactly one imaginary frequency at each TS; zero at all minima. **Passed.**
* Ranking robustness: identical ordering at def2-SVP, def2-TZVP and DLPNO-CCSD(T)/def2-TZVPP.
  **Passed.**
* Open-shell assignment: genuine unrestricted attempts (guess=mix) at every TS + unrestricted
  stretch scan. **Passed.**
* Reference consistency: all barriers vs the lowest conformer r0 at the same level/state.
  **Passed.**
* Atom mapping: distances tracked by map id across reactant/TS/product. **Passed.**
* Single thermodynamic state (298.15 K, 1 atm, gas phase) for all free energies. **Passed.**

## 10. Uncertainties and limitations

* Barriers rest on one dispersion-corrected hybrid functional (wB97X-D) with harmonic
  thermochemistry; the three-level spread for the Cope barrier is 21.6–24.6 kcal/mol — small
  compared with the 41 kcal/mol margin over the VCP route.
* The Cope-pathway IRC calculations could not be completed: Gaussian's Bulirsch–Stoer corrector
  failed to converge at stepsizes 15, 8 and 4 (documented as failed records). Connectivity rests
  on the relaxed scans, the monotonic partial IRC descents (the reverse run reached within
  0.1 kcal/mol of the r5 energy) and the TS geometries.
* The [1,5]-shift IRCs failed on the very steep path; that pathway is kinetically irrelevant.
* DLPNO-CCSD(T) at the VCP TS used a restricted reference even though U-DFT shows diradical
  character; the true VCP barrier may be slightly lower (≈4 kcal/mol), which does not affect the
  ranking.
* Gas phase only; conformer sampling limited to the CREST ensemble (5 DFT-refined conformers).
* The installed Gaussian build does not print Wiberg bond-index matrices with pop=nbo; NBO
  bond-orbital occupancies are used as the bond-order descriptor instead (the Wiberg claim is
  recorded as withdrawn in `results.json`).

## 11. Resource usage

80 scientific engine starts (Gaussian/ORCA/xTB/CREST native jobs, including failed and
superseded attempts) and 29 managed analysis executions; 132.7 core-hours; 180.8 h summed
per-job wall time (jobs ran concurrently within the 48-core / 204800 MB budget). Full accounting
in `report/results.json` → `resource_usage`.

## 12. Key artifacts

* `report/results.json` — full structured record (55 calculation records, 16 quantitative
  results, 8 claims, decision log, validity checks, manifest with sha256).
* `outputs/final/final_analysis.json` — consolidated barriers, occupancies, spin diagnostics,
  IRC profiles.
* `outputs/final/stationary_points.xyz` — all 12 optimized geometries in mapped atom order.
* Raw logs for every calculation are retained under `outputs/execution_jobs/job_*/stdout.log`
  (hashed in the artifact manifest).
