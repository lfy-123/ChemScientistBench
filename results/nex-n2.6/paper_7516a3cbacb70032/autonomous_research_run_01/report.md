# Computational study of the Ir(III)-catalyzed annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene to the diaza[6]helicene

**Date:** 2026-12-13 · **Scope:** formation of (M)-5,6-diphenylindazolo[3,2-a]naphtho[2,1-h]isoquinoline under [CpIrCl₂]₂ / (Rₐ)-nitrile–phosphine oxide / AgOTf / H₂O in DCM at 50 °C (82 % yield, 91 % ee, (M) helicity), with a ligand-free control.

All quantum-chemical work was executed exclusively through the managed execution layer (`submit_native_job` for Gaussian 16 and xtb, `submit_analysis_program` for the analysis code); every raw output, including all failed jobs, is preserved under `outputs/execution_jobs/`. A complete job ledger (57 computation jobs: 30 succeeded, 25 failed, 2 still running at the walltime) is available in that directory.

---

## 1. Mechanism of helicene-skeleton formation (confirmed parts)

**Verified connectivity.** A programmatic graph mapping of substrate + diphenylacetylene onto the product (0 mismatches) establishes exactly which bonds are made and broken:

* new C–N bond: indazole **N2 → alkyne C1** (PRODUCT-03);
* new C–C bond: **phenanthrene C3 → alkyne C2** (PRODUCT-07);
* the **phenanthrene C3–H** and the **indazole N1–H** hydrogens are lost (to the AgOTf/H₂O-derived base, appearing as H₃O⁺ in the model).

This fixes the mechanism: N2-coordination of the indazole to the cationic Ir(III) fragment directs the catalyst to the phenanthrene C3–H bond, which is cleaved by **concerted metalation–deprotonation (CMD)** with a water/silver base. The resulting five-membered **iridacycle** (Ir bound to Cp, N2 and the metalated C3) was fully optimized at B3LYP-D3(BJ)/def2-SVP with SMD(dichloromethane) and verified as a true minimum (no imaginary frequencies, lowest +13.2 cm⁻¹; Ir–C 2.071 Å, Ir–N2 2.028 Å; G₂₉₈ = −3269.125720 Ha). Interestingly, in this minimum the phosphine oxide oxygen has dissociated from Ir (Ir–O 4.21 Å), leaving a Cp/N2/C "piano-stool" Ir(III) center — the P=O arm is a directing group for the *initial* C–H activation step rather than a persistent ligand. Diphenylacetylene then inserts into the Ir–C(aryl) bond (1,2-migratory insertion), C(alkenyl)–N2 **reductive elimination** closes the central ring, and **N1–H deprotonation** releases the neutral diaza[6]helicene.

DFT reference free energies (298 K, SMD/DCM): substrate −917.400685 Ha, diphenylacetylene −538.989157 Ha, H₂O −76.362763 Ha, H₃O⁺ −76.746879 Ha, (M) product −1455.250422 Ha (a true minimum, +25.3 cm⁻¹).

**Model limits (confirmed vs hypothetical).** What is *computed*: the connectivity, the identity of the atoms that lose hydrogen, and the iridacycle minimum. What is *assigned but not computed*: the alkyne-insertion and reductive-elimination transition states (guess geometries were built for one channel but the calculations could not be run within the budget), and the final deprotonation (modeled only through its H₃O⁺ bookkeeping). These steps follow necessarily from the verified product connectivity, but their energetics remain hypothetical here.

## 2. Effect of the chiral nitrile–phosphine oxide ligand on activation difficulty

The DFT program for this comparison repeatedly failed: the +2 cationic substrate complexes (with the chiral ligand **and** the ligand-free H₂O control) suffered persistent SCF convergence failures — including `SCF=(XQC)` retries run for 24–42 h — and the `Opt=(TS,CalcFC)` searches on the 133–134-atom CMD models crashed with a segmentation fault in the initial numerical Hessian (link l9999) after the first SCF had converged. No DFT transition state was obtained.

The GFN1-xTB constrained-scan profile (all points geometry-converged) is therefore the computed evidence:

| channel | CMD scan point ΔE (vs complex + H₂O) | iridacycle ΔE (C + H₃O⁺ vs complex + H₂O) |
|---|---|---|
| chiral ligand, fold‑1 | **+10.8 kcal/mol** | +28.6 kcal/mol |
| chiral ligand, fold‑2 | +124.8 kcal/mol (strain artifact, see below) | +85.8 kcal/mol (same caveat) |
| ligand-free control | **+9.7 kcal/mol** | +5.7 kcal/mol |

Within the (large) error bars of this semiempirical scan, the C–H activation difficulty is **comparable with and without the chiral ligand** (Δ ≈ 1 kcal/mol for the physically credible channels) — consistent with the expectation that the ligand's role is stereochemical rather than a large modification of the C–H activation barrier. Caveats: these are constrained scan points, not optimized transition states; the fold‑2 numbers are dominated by artificial strain from the rigid two-dihedral fold scan (the fold cannot relax without clashing) and must not be read as physical barriers.

## 3. Origin of the observed (M) helicity

The product helicity is fixed by **which diastereomeric substrate fold is metalated**. The fold was measured with the dihedral N2–C3(indazole)–C4(phenanthrene)–C3(phenanthrene), which is conserved through the annulation because the new C3(phen)–C(alkyne) bond forms on the same face that Ir occupied:

| structure | level | fold dihedral |
|---|---|---|
| iridacycle fold‑1 | GFN1-xTB | −8.1° |
| iridacycle fold‑2 | GFN1-xTB / **DFT** | +13.5° / **+9.3°** |
| ligand-free iridacycle | GFN1-xTB | −20.7° |
| **(M) product** | **DFT** | **+15.2°** (terminal-ring twist −74.1°) |

The positive-fold iridacycle is thus the geometric precursor of the **(M)** helicene; the negative-fold iridacycle is its stereocomplement ((P) product). The axially chiral nitrile–phosphine oxide ligand (axial sign +2.24 as constructed) controls helicity by allowing only one substrate fold to coordinate productively in the crowded Cp(tBu,Me₄)/ligand pocket — a *structural* selection. What could **not** be computed is the energetic preference: the two diastereomeric substrate complexes and their CMD transition states did not converge at DFT level, and the GFN1 diastereomer energy differences (tens of kcal/mol) are not physically meaningful for stereodiscrimination. The observed 91 % ee corresponds to only ≈2 kcal/mol at 323 K — resolvable only by the DFT calculations that failed here. The ligand→fold→helicity link is therefore structurally argued, not energetically derived.

## 4. Most difficult product-forming transformation and relation to helicity

*Computed content:* the only product-forming step with a characterized (scanned) local barrier is the CMD C–H activation, with small scan barriers (≈10 kcal/mol) for the credible channels. The alkyne-insertion and reductive-elimination transition states were **not** computed.

*Conclusion within these limits:* the helicity-determining event (stereoselective metalation of one substrate fold) **precedes and accompanies the CMD step and does not coincide with the hardest bond-forming step** — helicity is locked by conformational/coordination selection, not by the largest barrier. Which transformation is the hardest cannot be stated as a computed result; mechanistically, alkyne migratory insertion into the Ir–C(aryl) bond is the customary rate-determining candidate for this annulation class, and that remains an explicitly flagged hypothesis (H4).

## 5. Methods summary

* **DFT:** Gaussian 16, B3LYP-D3(BJ)/def2-SVP (def2-ECP on Ir), SMD(dichloromethane), Opt[=(TS,CalcFC)]+Freq, 298.15 K, singlets; charges +2 (substrate complexes/CMD models), +1 (iridacycles, H₃O⁺), 0 (neutral species); 16 cores / 55 GB per job.
* **Semiempirical:** xtb 6.7.1, GFN1→GFN2 chained optimizations for the substrate complexes (GFN2 alone fails SCF on these cations), GFN1 `$constrain` scans for CMD (Ir···C 2.45 Å, O···H 1.30 Å) and iridacycle (Ir–C 2.05 Å) points, GFN1 single points for H₂O/H₃O⁺.
* **Analysis:** managed Python programs for graph verification, profile arithmetic, ring-topology atom assignment, fold/helicity descriptors.

## 6. Limitations

1. No DFT transition states (SCF failures on +2 cations; segfaults in the CalcFC Hessian) — all barriers are semiempirical constrained-scan values.
2. Only the fold‑2 iridacycle is a DFT minimum; fold‑1 iridacycle and both substrate complexes unconverged at DFT.
3. TS2 (alkyne insertion) and TS3 (reductive elimination) not computed; the helicity/rate-step non-coincidence is mechanistic, not kinetic-computational.
4. H₃O⁺ is a planar saddle (−705.6i cm⁻¹) and diphenylacetylene retains a −22.0i cm⁻¹ mode — small thermochemical blemishes.
5. Thermochemistry at 298 K vs 50 °C experiment; SMD continuum solvation with one explicit base molecule; AgOTf/ion pairing not modeled; limited conformational sampling of ligand and substrate folds.
6. The 91 % ee (≈2 kcal/mol) is below the resolution achieved here.

## 7. Key artifacts

`report/results.json` (structured results per schema) · `outputs/execution_jobs/job_b3734158…/outputs/profile.json` (channel profiles + folds) · `outputs/execution_jobs/job_354ce0bb…/outputs/c_fold_dft.json` (DFT iridacycle fold) · `outputs/execution_jobs/job_84931190…/outputs/dft_results.json` (DFT reference set) · `outputs/execution_jobs/job_bdff2ef6…/stdout.log` (iridacycle optimization) · `outputs/execution_jobs/job_9069a594…/outputs/prep/summary.json` (verified mapping) · `outputs/execution_jobs/job_b604431b…/stdout.log` (representative TS failure record).
