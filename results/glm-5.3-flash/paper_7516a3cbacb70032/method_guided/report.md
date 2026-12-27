# Ir(III)-Catalyzed Annulation of 3-(Phenanthren-4-yl)-1H-indazole with Diphenylacetylene: Computed Mechanistic and Stereochemical Analysis

**Paper reproduction run** `paper_7516a3cbacb70032`, executed 2026-12-04.
Report date: 2026-12-04.

---

## 1. Direct answers to the task

**Q1 — How does the annulation form the diaza[6]helicene skeleton, and why is the product-forming chemistry feasible?**

The supplied product graph fixes the connectivity exactly (graph diff, `research/connectivity_analysis.md`): the product contains the substrate (23 atoms) plus the whole diphenylacetylene (14 atoms), with **exactly two new bonds**: C(alkyne)–C(metalated phenanthrene carbon) and C(alkyne)–N1(indazole). The indazole five-ring N1–C7a–C3a–C3–N2 is retained; N2 stays two-coordinate. The metalation site is the **phenanthrene carbon ortho to the biaryl bond (SUBSTRATE-11)** — indazole C3 already carries the biaryl substituent and has no C–H. The product has **no N–H**, so the substrate must deliver **two protons** (the metalated aryl C–H and the indazole N1–H) to the acceptor inventory (triflate/water), which balances with the AgOTf/H₂O/DCM medium.

Feasibility: GFN2-xTB constrained mapping of the C–H activation coordinate in the ligand-bound cation ion pair `[CpIr(L-N)(substrate)]⁺ · OTf⁻` (charge +1) shows a **barrier top at d(C–H) ≈ 1.5 Å** followed by descent to a **C-bound iridacycle + HOTf ion-pair well** (Ir–C 2.046 Å, O–H 1.194 Å). The first product-forming step therefore has a computable closed path: reactant-side constrained point → local maximum → C-bound product well. The insertion and reductive-elimination steps were not computed; they are required by the connectivity and are stated as inference, not calculation.

**Where the model ends**: the computed C–H activation is a constrained-path maximum, not a frequency-validated saddle; insertion/reductive elimination and catalyst regeneration are outside the computed scope.

**Q2 — Ligand effect on activation difficulty (with comparable activation free energies).**

Two comparable model branches at the same method (GFN2-xTB, ALPB CH₂Cl₂, charge +1, singlet), same coordinates, same composition parity:

| branch | composition | profile of constrained C–H transfer | local activation proxy |
|---|---|---|---|
| **ligand-bound** | `[CpIr(L-N)(substrate)]⁺ · OTf⁻` (138 atoms) | 0.00 (1.10) → +29.06 (1.30) → **+44.54 (1.50, top)** → +30.85 (1.80, well) → +42.38 (1.90) kcal/mol | **44.5 kcal/mol** (top located) |
| **ligand-free control** | `[CpIr(OTf)(substrate)]⁺`, Ir-bound OTf as base (80 atoms) | 0.00 (1.10) → +6.94 → +15.20 → +25.79 → +38.66 → +51.03 → +60.87 → +93.86 (1.80) → **+118.05 (1.90)** kcal/mol, monotonic, no well | **≥ 118 kcal/mol** (no top located) |

The chiral ligand's computed effect is **indirect, through ion pairing**: with the bulky neutral ligand occupying one Ir coordination site, the base triflate acts from the **outer sphere**, and proton transfer closes to a product well. In the ligand-free cation the triflate is **Ir-bound (inner sphere)** and the same coordinate is monotonically endothermic — the ligand-free CMD route is kinetically blocked on this coordinate. The direct-participation hypothesis (P=O oxygen as internal base) was tested and **rejected as unrealizable in a rigid assembly** (best O···H = 4.78 Å over a full ligand torsional sweep; see `research/assembly_status.md`).

These are within-branch proxies (electronic energies, no thermal corrections, no frequency-validated saddle); their comparison is the defensible computed statement.

**Q3 — Origin of the observed M helicity.**

**Not resolved by this run.** Four independent constructions of the second (P-forming) substrate arrangement with the same axial ligand enantiomer produced either an identical model (caught by a centroid-shift check: 0.000 Å) or clashes with the un-optimized rigid ligand conformation (0.31–0.59 Å contacts). A validated ΔΔG‡(M vs P) would require a pocket-optimized ligand conformation (binaphthyl-torsion/CREST search) first; reporting a two-channel number from the rigid assembly would reflect the arbitrary starting conformation, not the catalytic pocket — so it is reported as **null with explanation** rather than fabricated. What is computed: the viable CMD channel occurs **only in the ligand-bound cation**, so the chiral ligand is bound during the helicity-setting stage and its pocket is positioned to differentiate the two substrate faces.

**Q4 — Most difficult tested product-forming transformation; relation to helicity setting.**

Among the tested transformations (C–H activation in the two model branches), the most difficult is the **ligand-free inner-sphere-OTf C–H activation** (no barrier top; ≥ 118 kcal/mol at d(C–H) = 1.90 Å). The ligand-bound CMD (44.5 kcal/mol proxy) is the only branch that closes to product. The helicity-setting stage (substrate bound in the chiral pocket) **coincides with the ligand-bound CMD stage** — but whether CMD or a later step is overall rate-limiting was not determined, since insertion/reductive elimination were not computed.

---

## 2. Action sequence, software, methods, parameters

1. **Structure building** (managed RDKit/NumPy analysis jobs): fragments from `data/identities.json`; ETKDGv3 (seed 11/7) + MMFF94; ligand axial sign verified as u·(v×w) = +2.234 after mirroring to the required enantiomer.
2. **Connectivity analysis** (NetworkX in managed jobs): cycle basis, degree sequences, bond diff.
3. **Ir-assembly construction** (managed NumPy job `code/build_cmd_models.py`): piano-stool CpIr (Cp centroid +2.0 Å on z; legs at φ = 90°/210°/330°), Kabsch alignment of the ligand nitrile N (Ir–N 2.0 Å) and substrate metalation C (Ir–C 2.2 Å), torsional sweep for ligand orientation, clash screening by minimum interatomic distance.
4. **xTB calculations** (native jobs, xTB 6.7.1): `xtb <model>.xyz --gfn 2 --opt vtight --chrg 1 --uhf 0 --alpb ch2cl2 --input <constraints.inp> --norestart`; constraints via `$constrain` blocks (force constant 2.0) on d(C–H) and d(H–O). 1-based atom indices: ligand-branch C=105, H=125, OTf-O=131; control C=55, H=75, OTf-O=37.
5. **Saddle attempt**: predefined Action `locate_transition_state` (pysisyphus, rsprfo) — correctly rejected at preflight for a wrong charge, which triggered the charge audit.
6. **Final analysis** (managed job `code/final_numbers.py`): all numbers assembled with definitions into `outputs/final_numbers.json`.

Electronic state policy: strict. Final ligand-branch scans: charge **+1**, multiplicity 1, 653−1 = 652 electrons (even). An early charge-0 (odd-electron, 653 e⁻) scan series was discarded after electron counting and validator feedback.

---

## 3. Key intermediate results

- **Resting state** of the ligand-bound ion pair (unconstrained, charge +1): −223.458949 Eh = `[CpIr(L-N)(substrate-N)(OTf-O)]⁺` with OTf coordinated (Ir–O 2.21/2.32 Å), substrate N-bound, C–H intact 1.08 Å (`outputs/xtb_preopt/R_ligotf_A_chrg1_opt.xyz`).
- **Constrained TS-proxy geometry** (d(C–H) 1.35, d(H–O) 1.30, Ir–C 2.10 targets): converged with C–H 1.72 Å, H···O 1.30 Å, Ir–C 2.09 Å (`outputs/xtb_preopt/TS_ligotf_A_constr.xyz`).
- **Product-side well** (d(C–H) 1.80): Ir–C 2.046 Å, O–H 1.194 Å — C-bound iridacycle + HOTf (`outputs/xtb_scan/v2_scan10_ligotf_A.xyz`).
- **Control profile**: monotonic to +118 kcal/mol at d(C–H) 1.90 with no descent (`outputs/xtb_scan/scan11_otf_A.xyz`).

Stoichiometric expressions used for the local activation proxies (within-branch, identical composition and charge on both sides):

```
ΔE‡_ligand  = E(constrained, dCH=1.50) − E(constrained, dCH=1.10)
            = (−223.257755 − (−223.328728)) Eh × 627.509 = +44.54 kcal/mol
ΔE‡_control = E(constrained, dCH=1.90) − E(constrained, dCH=1.10)
            = (−131.773205 − (−131.961331)) Eh × 627.509 = +118.05 kcal/mol
```

Both sides of each difference contain the same atoms (cation + substrate + triflate, charge +1); no cross-inventory subtraction is used.

---

## 4. Output files

| file | content |
|---|---|
| `outputs/final_numbers.json` | all computed numbers with definitions |
| `outputs/structures/*.xyz` | built fragments and assemblies |
| `outputs/xtb_preopt/` | unconstrained minima, constrained TS proxies, all constraint input decks |
| `outputs/xtb_scan/` | all optimized scan geometries (`v2_*` = corrected charge +1 ligand branch) |
| `research/*.md` | connectivity analysis, atom maps, scan profiles, charge correction, helicity outcome |
| `outputs/execution_jobs/job_*/` | native job records (stdout logs with TOTAL ENERGY lines, request.json, hashes) |
| `report/results.json` | structured submission (hypotheses, investigations, evidence, conclusions) |

---

## 5. Uncertainty and honest limitations

1. **No frequency-validated saddle.** Local activation energies are constrained-path maxima at GFN2-xTB; an IRC/frequency validation was attempted (Action `locate_transition_state`) but blocked by the strict electronic-state preflight, which in turn exposed the charge error; after the correction the run budget was spent on the corrected scans. Absolute barrier heights at GFN2 with forced assemblies overestimate barriers and are not quantitatively transferable to the 50 °C experiment.
2. **No quasi-harmonic free energies.** No Hessian was computed at scan points; quoted values are electronic energies, not free energies.
3. **M/P helicity discrimination not computed** — the rigid ligand conformation is not a validated pocket; attempts to build the second channel clash. Reported as null, not fitted to the known 91% ee / M outcome.
4. **P=O internal-base CMD rejected for rigid assemblies**; a flexible-ligand test was out of scope.
5. **Insertion and reductive elimination not computed**; connectivity requirements only.
6. **Coordination-isomer ambiguity**: the unconstrained resting state (OTf-bound) differs from the constrained scan family, so the barrier relative to the dominant resting state is not established.

## 6. Resource use

50 managed jobs total: 16 programmable analysis jobs (structure building, graph analysis, clash checks, scan analysis) and 34 native xTB jobs (optimizations and constrained scans, 4 cores / 8 GiB each). Total wall-clock of the research session ≈ 2.2 h of computation and inference.

## 7. Protocol assessment

All computations were run through managed Chemistry MCP layers (programmable analysis jobs and native xTB jobs with retained logs and hashes); no unmanaged interpreter invocation was used for scientific calculations.
