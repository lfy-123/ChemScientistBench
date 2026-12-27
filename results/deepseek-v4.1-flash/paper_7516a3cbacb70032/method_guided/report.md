# Ir(III)-catalysed annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene: what the calculations do and do not explain

## Summary

The product skeleton and its helicity were reproduced at the level of **connectivity and geometry**, and the ligand's proposed proton-acceptor role was **refuted**. The energetic part of the study did not reach the standard set out in the computational route: no transition state was located, and the two helicity channels are not a clean stereochemical pair, so no activation free energy is reported. The three findings that survive are:

1. The diaza[6]helicene is closed by exactly two new sigma bonds, C11(phenanthrene)–C(alpha)(alkyne) and N2(indazole)–C(beta)(alkyne), i.e. the bond pattern of C11–H activation, alkyne insertion and C–N reductive elimination (exact graph enumeration, 8/8 mappings agree).
2. The phosphine-oxide oxygen of the axial ligand cannot be the proton acceptor: with the nitrile bound to Ir it never comes closer than 4.65 Å to the C11 proton over 1728 ligand poses (5.67 Å contact-free), and 5.00/5.71 Å in the two optimised complexes.
3. The substrate biaryl torsion is the *same internal coordinate* as the product biaryl torsion, so the helical sense is fixed as soon as the substrate binds in one of its two senses — before the skeleton is closed.

The model **fails** on the stereochemical energy: the P-forming channel is computed *lower* than the M-forming one at every level tried (by 8–30 kcal/mol), opposite to the observed M product. This is reported as a negative result rather than reinterpreted.

## 1. What the calculation actually computed

| Item | Level | Result |
|---|---|---|
| Geometries | GFN2-XTB/ALPB(CH₂Cl₂) OPT | 79–129 atom complexes, 1–4 min each |
| Frequencies / thermochemistry | GFN2 analytic Hessian, 323.15 K, 1 M | quasi-harmonic G |
| Single points | B97-3c/SMD(CH₂Cl₂), TightSCF | ~21 min per 129-atom complex |
| r2SCAN-3c | — | abandoned (repeated LEANSCF termination) |
| DFT geometry / frequency | — | **not affordable, not done** |
| Transition states | — | **none obtained** |

Everything below is therefore either (a) an exact combinatorial statement about graphs, (b) a geometric statement about optimised GFN2 structures, or (c) an energy difference between two GFN2 minima with a B97-3c correction. No ΔG‡ exists in this work.

## 2. How the helicene skeleton is formed

Exhaustive backtracking graph isomorphism between the supplied product and the union of substrate + diphenylacetylene (heavy atoms, element/adjacency/degree filters, all solutions enumerated) returns **8 isomorphisms and a single new-bond pattern**:

- PRODUCT-01 = indazole **N2** (SUBSTRATE-03) — PRODUCT-03 = alkyne **C(alpha)** (ALKYNE-7)
- PRODUCT-07 = alkyne **C(beta)** (ALKYNE-8) — PRODUCT-11 = phenanthrene **C11** (SUBSTRATE-11)

Together with the intact N2–C3 and C3–C4 bonds of the substrate and the alkyne C(alpha)–C(beta) unit, these close eight rings of sizes **[5,6,6,6,6,6,6,6]**; the two alkyne phenyls become the 5,6-diphenyl substituents. The formula balance C₂₁H₁₄N₂ + C₁₄H₁₀ → C₃₅H₂₂N₂ loses exactly two hydrogens, identified by the mapping as **N1–H and C11–H**.

That is the signature of the route in the computational plan: C11–H activation → alkyne insertion into Ir–C11 → C–N reductive elimination onto N2. The *connectivity* is proved; the *sequence* is inferred from it plus standard Cp*Ir(III) chemistry. **No intermediate or barrier on this path was computed**, so the mechanism is explained, not demonstrated. This is where the model ends.

## 3. The ligand: donor, not proton acceptor

The plan's central ligand hypothesis was that the P=O oxygen accepts the C11 proton in a concerted metalation–deprotonation. It fails on geometry:

| Structure | Ir–O(P) | O···H(C11) |
|---|---|---|
| Channel A (τ = +122.9°) | 4.54 Å | 5.00 Å |
| Channel B (τ = −128.3°) | 2.46 Å | 5.71 Å |
| Ligand-free control (triflate) | 2.61 Å (Ir–O₃SO) | — |

A rigid-body scan over 1728 ligand poses (substrate azimuth × Cp* azimuth × Ir–N spin × P=O torsion, with a covalent-radius/vdW clash score) finds a shortest O···H of **4.65 Å** even allowing clashes, **5.67 Å** among the 183 contact-free poses, and no pose at all below 2.8 Å in a stricter second scan. With the nitrile anchored at 2.15 Å from Ir the phosphine oxide simply cannot fold back onto the phenanthrene C–H.

The ligand is therefore a second-row donor (nitrile N) whose oxygen is a **spectator** during C–H activation. The proton must leave toward the triflate or the medium, i.e. a metal-centred CMD picture rather than a ligand-assisted one.

A frozen-framework probe quantifies the indirect ligand effect. With heavy atoms fixed at each pre-CMD minimum and only the C11 proton moved to the acceptor site along the acceptor→C11 line:

| Channel | ΔE(H on acceptor − H on C11) |
|---|---|
| A, ligand | +92.3 kcal/mol |
| B, ligand | +123.8 kcal/mol |
| ligand-free, triflate | +151.4 kcal/mol |

The ligand-containing environments penalise the separated proton **less** than a bare triflate (by 59 and 28 kcal/mol), consistent with the ligand stabilising charge separation electrostatically. But the acceptor lies 4.6–5.3 Å from the carbon, so the proton is being dragged along a non-physical line and these are **indices, never barriers**. The ligand–ligand-free comparison is qualitative, and it is presented as such.

## 4. Helicity: a clean structural origin, an unhelpful energy

The atom mapping makes the product torsion C3a–C3–C4–C11 the *same internal coordinate* as the substrate biaryl torsion. The two substrate senses therefore translate one-to-one into the two helices:

| | τ(C3a–C3–C4–C11) | cumulative ring-normal rotation | sense |
|---|---|---|---|
| Channel A reactant | +122.9° | — | — |
| Channel B reactant | −128.3° | — | — |
| product_1 | −158.9° | +190.9° | P |
| product_2 | **+158.9°** | **−190.9°** | **M** |

The two computed products are exact mirror images: maximum difference of their full internal distance matrices is **0.000 Å**, and their free energies coincide to 6×10⁻⁵ kcal/mol, as enantiomers must. The mapping then fixes channel A (positive τ) as the **M-forming** channel.

The energies, however, go the wrong way:

| Comparison (B − A) | Value |
|---|---|
| B97-3c/SMD electronic | **−8.31 kcal/mol** |
| hybrid Gibbs (GFN2 G + B97-3c correction) | **−11.38 kcal/mol** |
| GFN2 Gibbs | **−29.74 kcal/mol** |

The sign is level-independent; the magnitude varies by a factor of 3.5. The P-forming channel is computed **lower**, which a naive Curtin–Hammett reading converts into a large P excess — the opposite of the observed 91% ee for M (which corresponds to only |ΔΔG| ≈ 2.0 kcal/mol).

Two structural reasons why this difference cannot be read as stereodiscrimination:

- The two optimised channels differ in **ligand hapticity**: Ir–O(P) = 4.54 Å in channel A (dangling phosphine oxide) versus 2.46 Å in channel B (coordinated). A hapticity-matched control was therefore run, constraining Ir–O(P) to 2.46 Å in both channels. The B97-3c preference barely moves (**−8.17 vs −8.31 kcal/mol**), so the electronic part of the preference is *not* a hapticity artefact. But the constrained channel-A structure relaxes to a different biaryl torsion (+148.7°) and keeps an imaginary mode at −142.7 cm⁻¹, i.e. it is a saddle, so no free-energy comparison survives this test.
- The ligand-exchange free energy is itself unfavourable and unreliable: [Cp*Ir(N₂-indazolide)(OTf)] + L → [Cp*Ir(N₂-indazolide)(L)]⁺ + OTf⁻ is **+49.7 (A) / +19.9 (B) kcal/mol** at GFN2/ALPB, i.e. the model does not even place the ligand-bound cation below the triflate complex, and the number is dominated by charge separation that semi-empirical solvation handles poorly.

**The honest conclusion:** the sense is set at substrate binding / C11–H activation, the computed model prefers the wrong sense, and the origin of the M excess is *not* established by this work.

## 5. Which step is hardest?

Among the transformations that could actually be evaluated, **C11–H activation** carries both the largest local cost (92–151 kcal/mol frozen-framework) and the only channel-resolved difference (31.5 kcal/mol). Because the helicity is already fixed at that stage, the stage setting helicity coincides with the hardest tested stage.

The ranking is incomplete:

- **Alkyne insertion** was never located as a stationary point.
- **C–N reductive elimination** could not be modelled: the product-bound η² precursor collapsed to a single carbene-like Ir–C(beta) bond (1.62 Å) with the Ir–C11 contact opening to 3.19 Å — a different species.
- The "released product with IrCp* spectator" references FP_M/FP_P are **not mirror images** (max distance-matrix difference 6.24 Å) and each carries a spurious Ir–H contact at 1.79 / 1.52 Å; they are retained as failed evidence only.

## 6. Failed calculations kept on record

| Attempt | Failure |
|---|---|
| Nominally post-CMD minima (3) | Proton went to nitrile C72 (1.09 Å), ring C48 (1.10 Å), or onto Ir (1.51 Å); none formed O–H |
| Constrained proton scans | Proton slid to C43/C48/Ir while the O···H constraint stayed at 3 Å |
| Product-bound η² precursors | Collapsed to single Ir–C(beta) bond |
| FP_M / FP_P | Not enantiomeric; contain Ir–H |
| Early 129-atom anchor | Cp* tBu methyl had H···H = 0.78 Å, C–H = 4.04 Å (rebuilt to 1.09 Å but not re-optimised; no energy used) |

## 7. Reproducibility

- Every number in `report/results.json` is recomputed from the retained ORCA outputs by `code/verify_final.py`; its output is `outputs/execution_jobs/job_c57c9a56b4f64b688306511de19230e1/outputs/verif/verif.json`. That audit is what caught the sign of the channel difference and the non-mirror character of FP_M/FP_P.
- All ORCA jobs are retained at their original paths under `outputs/execution_jobs/`, each with input deck, `.xyz`, `.hess`, `.vibspectrum` and full `stdout.log`.
- Thermochemistry: G = quasi-harmonic Gibbs free energy at 323.15 K, 1 M, ALPB(CH₂Cl₂) for GFN2, SMD(CH₂Cl₂) for B97-3c single points. Free energies are compared only between species of identical composition and total charge.
- The substrate N1–H is removed identically in every complex; the free-proton reference (H₃O⁺/H₂O) was not trusted, so every cross-composition sum needing it is left null.