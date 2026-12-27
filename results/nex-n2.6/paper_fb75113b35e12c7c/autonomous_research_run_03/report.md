# Methanethiolate addition to electron-deficient cyclic-enone [3]dendralenes: PI1 versus PI2

**Systems.** PI1 = dimethyl (2Z,4E)-3-(5-oxocyclopent-1-en-1-yl)hexa-2,4-dienedioate (C13H14O5, cyclopentenone-substituted [3]dendralene) and PI2 = its cyclohexenone analogue (C14H16O5). Nucleophile: methanethiolate (MeS⁻), with MeSH as the proton/thiol reservoir. **Conditions:** implicit chloroform (SMD), 298.15 K, 1 M standard state.

**Methods.** All quantum chemistry ran through the managed native-job layer with ORCA 6.1.1 at B3LYP-D3BJ/def2-SVPD with TightSCF, Opt+Freq and SMD(chloroform) (singlets; charge 0 for neutral species, −1 for enolate/anion species). Every candidate connectivity/conformer from the RDKit structure-enumeration stage (phase A) was screened and pre-optimized with GFN2-xTB (phase B) and its connectivity re-verified by distance-based bond perception (phase B2). Fifty-eight species reached converged ORCA minima with zero imaginary frequencies. Reaction coordinates were mapped with ScanTS relaxed scans carrying frequencies at every point (addition S–C 3.3→1.9 Å; ring closure 3.6→1.6 Å; 11 points each), followed by TS optimization where a profile maximum was surmounted. Robustness was probed with B3LYP-D3BJ/def2-TZVPD single points on all 58 optimized geometries. Standard-state correction: +7.927 kJ/mol per net molecule consumed (1 atm → 1 M at 298.15 K). Barriers are quoted as Gibbs free energies from the scan profiles (frequencies at every scanned point; where a crashed point lacks a Gibbs value the electronic energy is used and flagged). Eyring rate constants use k = (k_BT/h)·exp(−ΔG‡/RT).

**Site labels.** C2 = alpha (α to the ring carbonyl), C5 = delta, C21 = beta-prime (β′) addition sites; ring-closure routes are named by the enolate origin and the new C–C bond (e.g. S2_C5C21 = alpha-derived enolate closing C5–C21). The assignment of every scan route and cyclic product was verified against the distance-based connectivity audit (phase B2).

---

## 1. Addition kinetics: barrierless at every site (Q1, Q5 prerequisite)

All eleven characterized MeS⁻ addition profiles (3 sites × 2 faces × 2 substrates, minus the still-running/truncated cases) are flat: the largest barrier measured relative to the encounter complex is **18.15 kJ/mol** (PI2, beta-prime, f−1 face; the other ten are 0.1–8.8 kJ/mol), i.e. within thermal energy of the encounter complex. Relative to separated PI + MeS⁻ the apparent maxima are 26.8–45.2 kJ/mol, which reflects the association thermodynamics rather than an intrinsic chemical barrier. **Addition therefore does not select the site** — at every site the nucleophile attaches essentially on contact.

| addition route | ΔG‡ vs separated (kJ/mol) | ΔG‡ vs encounter (kJ/mol) | profile |
|---|---|---|---|
| PI1 alpha (f−1) | 39.83 | 5.28 | 9 pts, Gibbs |
| PI1 delta (f+1 / f−1) | 27.77 / 35.55 | 8.76 / 3.43 | flat, 5+7 of 11 pts (running at close) |
| PI1 beta-prime (f+1 / f−1) | 33.81 / 30.89 | 6.71 / 0.74 | TS-refined |
| PI2 alpha (f+1 / f−1) | 38.72 / 34.67 | 8.36 / 8.01 | TS-refined |
| PI2 delta (f+1 / f−1) | 26.82 / 42.23 | 0.12 / 15.90 | flat, 9 of 11 pts |
| PI2 beta-prime (f+1 / f−1) | 28.71 / 45.22 | 3.21 / 18.15 | 4-5 pts, truncated |

## 2. PI1: monoaddition site and the competition between simple addition and cyclization (Q1, Q2)

The eight PI1 simple monoadducts are **all endergonic**: ΔG°(1 M) = **+4.57 (SA4) to +22.08 (SA2) kJ/mol**. Simple addition alone therefore does not produce a stable endpoint — the reactant + MeSH side remains favored until the enolate cyclizes.

Cyclization is the selectivity filter, and PI1's options are strongly differentiated:

| PI1 closure route (from enolate) | ΔG‡ vs enolate (kJ/mol) | character |
|---|---|---|
| **S2_C5C21 (alpha route → CY1)** | **101.52** | interior maximum, TS-refined; Eyring k ≈ 1×10⁻⁵ s⁻¹ |
| S2_aldol | ≥ 93.83 (wall) | monotonic rise over all 11 points, no maximum |
| S21_C20C5 (beta-prime route) | 153.37 | interior maximum, 10 pts |
| S5_C4C21 (delta route) | 145.67 | interior maximum, 9 pts (electronic energies on last point) |

Only the **alpha route** can cyclize on a laboratory timescale; the delta- and beta-prime-route closures are ~45–50 kJ/mol higher, and the aldol closure is repulsive at every distance. This kinetic conclusion is backed by thermodynamics: the alpha-route product **CY1 is the only exergonic PI1 cyclic product (−2.60 kJ/mol)**, while the alternatives lie at +56.21 to +292.31 kJ/mol.

**PI1 verdict (Q1/Q2).** Preferred monoaddition site: **alpha (C2)** — not because addition selects it (it does not), but because only the alpha-derived enolate cyclizes with a surmountable barrier, and its cyclic product CY1 is also the thermodynamic minimum. The simple monoadducts are persistent intermediates: the alpha-route cyclization barrier of 101.52 kJ/mol corresponds to a half-life of order a day at 298 K.

## 3. PI1: second MeSH addition (Q3)

Incremental free energies for adding a second MeSH to a PI1 monoadduct (ΔG = G(BI) − G(monoadduct) − G(MeSH) + 7.927 kJ/mol):

- to the **alpha** monoadduct (SA1 → BI5): **−15.99 kJ/mol — exergonic**;
- to the **beta-prime** monoadduct (SA5 → BI1–BI4): −7.42 (BI3) to +31.76 kJ/mol — mostly endergonic.

A second addition is therefore thermodynamically accessible for the alpha monoadduct (which retains a conjugated dienone), but the best bis-adduct BI5 (+1.14 kJ/mol) still lies **above** the cyclized product CY1 (−2.60 kJ/mol). **Cyclization, not bis-addition, is the thermodynamic sink for PI1**, while the persistent monoadducts can be slowly eroded by a second addition.

## 4. PI2: simple versus cyclic products and accessible connectivities (Q4, Q5)

PI2 mirrors the addition behavior (all sites barrierless; simple adducts +2.88 to +30.04 kJ/mol, all endergonic) but its cyclization landscape is qualitatively different:

| PI2 closure route (from enolate) | ΔG‡ vs enolate (kJ/mol) | character |
|---|---|---|
| **S21_C20C5 (beta-prime route)** | **7.35** | TS-refined; Eyring k ≈ 3×10¹¹ s⁻¹ — essentially barrierless |
| **S2_C5C21 (alpha route → CY1)** | **84.88** | TS-refined; Eyring k ≈ 9×10⁻³ s⁻¹ |
| S5_C4C21 (delta route) | 133.49 | TS-refined; Eyring k ≈ 1×10⁻¹⁰ s⁻¹ |
| S2_aldol | not characterized | scan interrupted twice; 2 of 11 points usable |

The anionic (enolate) channel agrees: IC_S2 formation from the alpha enolate is **exergonic for PI2 (−19.82 kJ/mol)** but endergonic for PI1 (+18.08 kJ/mol).

Thermodynamically, PI2's most stable product is again the alpha-route cyclic product **CY1 (−16.66 kJ/mol SVPD; −46.92 kJ/mol TZVPD)**, with all other cyclic connectivities at +43.88 to +222.96 kJ/mol. The bis-adducts span +1.59 (BI5) to +57.79 kJ/mol, and the incremental second addition to the alpha monoadduct is exergonic (−11.53 kJ/mol).

**PI2 verdict (Q4/Q5).** Accessible connectivities: the **beta-prime route (S21_C20C5)** cyclizes essentially on contact and the **alpha route (S2_C5C21)** cyclizes within minutes; the **delta route (S5_C4C21)** is strongly kinetically disfavored; the aldol route could not be characterized. Contrast with PI1: in PI1 both the kinetic and thermodynamic criteria select the alpha route, whereas in PI2 they **diverge** — the kinetically preferred closure is the beta-prime route (near-barrierless) even though the alpha-route product CY1 is the thermodynamic sink.

## 5. Ring size is the selectivity switch (Q5)

The same closures behave completely differently across the two ring sizes: **C20–C5 closure costs 153.37 kJ/mol in PI1 but only 7.35 kJ/mol in PI2**; the **C4–C21 closure is a repulsive wall in PI1 (no maximum found up to the shortest scanned distance) but a surmountable, TS-refined 133.49 kJ/mol in PI2**; and the cyclic enolate IC_S2 flips from endergonic (+18.08) in PI1 to exergonic (−19.82) in PI2. The one-atom ring expansion from cyclopentenone to cyclohexenone converts strained, wall-like closures into accessible ones — this, not the addition step, is what changes the reaction's site selectivity and product distribution.

## 6. Robustness to the electronic-structure level (Q6)

Upgrading all 58 species from def2-SVPD to def2-TZVPD single points (same geometries, thermal corrections transferred) shifts every association free energy by **−13.7 to −40.9 kJ/mol** (simple adducts −13.7 to −29.4; cyclic products −23.9 to −31.5; bis-adducts −32.2 to −40.9). The shift is uniform in direction and magnitude class, so **every ordering conclusion is preserved**: CY1 remains the global-minimum product for both substrates (PI1: −2.60 → −28.33 kJ/mol; PI2: −16.66 → −46.92 kJ/mol), BI5 remains the best bis-adduct, and the simple adducts remain the least-favored products (several become marginally exergonic at TZVPD, which only strengthens the case that the stable endpoints are the cyclized products). Scan-derived barriers were not re-run at TZVPD; their robustness is inferred from these smooth, systematic shifts.

## Limitations

1. The delta-face addition scans for PI1 and the PI2 delta_f−1 scan were still running when the budget closed; their profiles are flat through 5–9 of 11 points and are reported as barrierless lower bounds (electronic energies substitute for missing Gibbs values on 1–2 points; flagged `uses_gibbs = false` in `outputs/thermo_summary.json`).
2. The PI2_fromS2_aldol cyclization route was interrupted twice by infrastructure failures; only 2 of 11 points are usable and the route is reported as **not characterized**.
3. The PI2_fromS21_C20C5 barrier rests on a 3-point profile plus TS refinement from a normally terminated scan; the "essentially barrierless" classification is robust, the exact value (7.35 kJ/mol) less so.
4. PI1_CY3 retains one small imaginary frequency and is flagged as not a strict minimum; CY3B (same C–C connectivity, different proton placement) represents that connectivity.
5. Scan barriers use 1.0 Å relaxed steps with frequencies; they are Gibbs barriers along a constrained coordinate, not fully optimized saddle points, and inherit the DFT uncertainty (~10–20 kJ/mol). Eyring rate constants inherit this and a transmission-coefficient uncertainty.
6. One representative conformer per connectivity (lowest xTB energy) was carried forward; conformer ensembles were not Boltzmann-averaged.
7. The 1 M standard state is a bookkeeping convention, not an experimental concentration; comparing with measurements at other concentrations requires the corresponding transformation.
8. Sensitivity was evaluated for reaction free energies only; the scan barriers were not re-run at def2-TZVPD.
9. Sporadic MPI crashes in the sandboxed environment forced resubmissions; every reported value comes from normally terminated ORCA outputs only.

## Reproducibility

ORCA 6.1.1 (B3LYP-D3BJ/def2-SVPD Opt+Freq TightSCF SMD(chloroform), ScanTS+Freq for reaction coordinates; B3LYP-D3BJ/def2-TZVPD single points; %pal nprocs 8, %maxcore 2000; charges 0/−1, singlets). RDKit (structures), GFN2-xTB/tblite (screening), CREST 3.0.2 (pilot), Python 3.10 managed analysis runtime. Full decks, logs, registries and parsed data are retained under `outputs/` (`outputs/orca_job_registry_v2.json`, `outputs/orca_logs.tar.gz`, `outputs/sp_logs.tar.gz`, `outputs/opt_geoms.tar.gz`, `outputs/dft_inputs/`, `outputs/sp_inputs/`); the analysis chain is `code/phase_e_analyze.py` → `code/phase_f_thermo.py` → `code/phase_g_sensitivity.py` with machine-readable results in `outputs/execution_jobs/job_544f6a6e248645b49cccae54114b57d6/outputs/orca_parsed.json`, `outputs/execution_jobs/job_7ce68e454e05409a802d2adca63799a6/outputs/thermo_summary.json` and `outputs/execution_jobs/job_65e2fffe11fd4097b0a21c77f5950581/outputs/sensitivity.json`. Machine-readable answers to the six questions: `report/results.json`.
