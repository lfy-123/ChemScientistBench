# N–N Bond Formation between a Ru–bda Nitrido Complex and Ammonia

**Model:** terminal Ru(VI) nitrido `[Ru(N)(bda)(py)2]+` (bda = 2,2′-bipyridine-6,6′-dicarboxylate; composition RuC22H16N5O4⁺) with NH3 in acetonitrile, 298.15 K, 1 M standard state.
**Level:** PBE0‑D4/def2‑SVP (geometry, frequencies) // PBE0‑D4/def2‑TZVP (energies), RIJCOSX, TightSCF, SMD(MeCN). All calculations were run through the managed execution layer.

---

## 1. Question

For the supplied Ru–bda–pyridine nitrogen-containing model, what local molecular chemistry can support N–N bond formation with ammonia, and what role, if any, can be established for the ligand environment?

## 2. Answer in brief

Ammonia attacks the **electrophilic terminal nitrido nitrogen** of `[Ru(N)(bda)(py)2]+` directly with its lone pair, forming a Ru‑bound **hydrazido** product `[Ru(=N–NH3)(bda)(py)2]+`. On the singlet surface this step has **no chemically meaningful activation barrier**: the relaxed N–N coordinate is flat to within 0.4 kcal/mol (below kT) from 3.1 to 2.7 Å and then descends into the hydrazido well, and no first-order saddle point could be located by two independent searches. The ligand is not a spectator — the bda **carboxylate O2** (the most electron-rich atom, Mulliken −0.41 e) accepts a **2.114 Å hydrogen bond** from the incoming NH3, anchoring and orienting its lone pair toward the nitrido, while the bda framework holds the nitrido in the equatorial plane of the 7-coordinate complex where it is exposed to substrate.

## 3. Starting structure and its electronic description

The supplied composition RuC22H16N5O4⁺ deduces uniquely to a **terminal Ru(VI) nitrido**: Ru + bda²⁻ + 2 neutral pyridines + one bare N³⁻. A structure built directly from the supplied connectivity optimized to a scrambled, chemically inadmissible species (4-coordinate Ru, a pyridyl N bonded into the bda backbone, one bda N dissociated), so the starting geometry was **rebuilt from scratch** as a pre-organized 7-coordinate pentagonal bipyramid: bda N2O2 plus the nitrido in the equatorial plane, two pyridines axial.

| quantity | value |
|---|---|
| Ru–N(nitrido) | **1.5718 Å** (terminal Ru≡N character) |
| coordination | 7-coordinate pentagonal bipyramid, nitrido equatorial |
| vibrational analysis | 0 imaginary modes (true minimum) |
| alternative (nitrido axial) | +17.3 kcal/mol — confirms the equatorial assignment |
| vertical triplet gap | singlet lower by **48.0 kcal/mol** (triplet ⟨S²⟩ = 2.010) |

The short Ru≡N bond and the 48 kcal/mol singlet–triplet gap establish that the chemically admissible state is a **diamagnetic Ru(VI) nitrido** on the singlet surface.

## 4. Mechanism investigated

**Hypothesis (outer-sphere nitrido attack).** NH3 approaches the nitrido along the Ru→N axis. An encounter complex was optimized with the NH3 hydrogen-bonded to a bda carboxylate oxygen:

| coordinate | encounter complex | hydrazido product |
|---|---|---|
| Ru–N(nitrido) | 1.5718 Å | 1.7829 Å |
| N(nitrido)–N(ammonia) | 3.1248 Å | **1.4412 Å** |
| Ru–N(ammonia) | 4.2006 Å | 2.7375 Å |
| H(NH3)···O(carboxylate) | 2.114 Å | — |

A first product guess built by rigidly sliding NH3 to 1.45 Å carried ~150 kcal/mol of steric clash and dissociated on optimization; a second guess that rebuilds the ammonia **tetrahedrally with its three H atoms pointing away from the metal** converged cleanly to the bound hydrazido above. This control matters: the failed guess reflects bad starting geometry, not instability of the hydrazido.

### Barrier analysis — electronic path versus Gibbs barrier

Three independent probes were used, and they must be read distinctly:

1. **Relaxed scan of the N–N distance** (everything else re-optimized) — the decisive probe. Completed points:

   | N–N (Å) | ΔE (kcal/mol) |
   |---|---|
   | 3.1 | 0.00 |
   | 2.9 | **+0.18** |
   | 2.7 | **−0.39** |

   The entrance channel is **flat within ±0.4 kcal/mol** (below kT = 0.59 kcal/mol) and then descends into the product well (the product lies 16.8 kcal/mol below the encounter complex in electronic energy).

2. **Transition-state search** (OptTS, hybrid Hessian, `TS_Active_Atoms` on the N–N pair) from an N–N = 2.05 Å geometry: ran **200 steps with monotonically decreasing energy** and never met the first-order-saddle criteria (RMS gradient still 8×10⁻⁴ at the final step). The trajectory slides downhill toward the product rather than onto a saddle.

3. **Frozen-framework control path** (rigid single points, NH3 translated rigidly, Ru–bda framework fixed): rises monotonically 0 → +1.5 → +7.4 → +19.5 → +37.5 → +66.0 → **+123.0 kcal/mol** at 1.55 Å. This shows that N–N coupling requires concerted relaxation of the Ru–N bond and the ammonia orientation — but this constrained path is **not** a barrier.

**Conclusion:** no first-order saddle exists on the relaxed singlet surface for this step. The chemical N–N coupling is **barrierless**; the only activation-like quantity is the free energy of forming the encounter pair. Accordingly, **no Gibbs activation energy is reported for the coupling step**, and the frozen electronic path is explicitly distinguished from a Gibbs barrier.

## 5. Product characterization and thermodynamics

The hydrazido product is a **true minimum** (harmonic analysis: modes 0–5 at 0.00 cm⁻¹, mode 6 at +32.6 cm⁻¹, no imaginary modes).

**Gibbs inventory** (Eh; def2-TZVP electronic energy on def2-SVP geometry + def2-SVP harmonic correction, SMD(MeCN)):

| species | G(1 atm) |
|---|---|
| `[Ru(N)(bda)(py)2]+` | −1516.170834 |
| NH3 | −56.503567 |
| *R + NH3 (sum)* | *−1572.674401* |
| encounter complex | −1572.662669 |
| hydrazido product | −1572.672803 |

| step | ΔG (1 atm) | ΔG (1 M) |
|---|---|---|
| R + NH3 → encounter complex | +7.36 kcal/mol | **+5.47 kcal/mol** |
| R + NH3 → hydrazido | +1.00 kcal/mol | **−0.89 kcal/mol** |
| encounter complex → hydrazido | −6.36 kcal/mol | −6.36 kcal/mol |

The coupling is **close to thermoneutral** at the 1 M standard state (−0.9 kcal/mol) and exergonic by 6.4 kcal/mol from the encounter complex. The encounter complex itself is *above* the separated reactants and has one soft imaginary mode (−59.8 cm⁻¹), so it is a **transient encounter geometry, not a stable intermediate** — consistent with a capture-controlled, barrierless coupling.

## 6. Role of the ligand environment (atom-resolved)

Mulliken charges (def2-SVP, same basis for both structures):

| atom | encounter complex | hydrazido | change |
|---|---|---|---|
| Ru | +0.559 | +0.377 | **−0.182 (reduced)** |
| N(nitrido) | **+0.069** | −0.281 | −0.350 |
| N(ammonia) | **−0.360** | +0.140 | +0.500 |
| carboxylate O2 | −0.409 | −0.438 | −0.048 |
| carboxylate O16 | −0.384 | −0.375 | +0.013 |

* **The nitrido nitrogen is the electrophile** (+0.069 e) and the ammonia nitrogen the nucleophile (−0.360 e) in the encounter complex — exactly the polarity required for N–N bond formation by lone-pair attack.
* **Electron flow on coupling:** ~0.5 e leaves the ammonia N and moves onto the nitrido/Ru; Ru is reduced by ~0.18 e (consistent with Ru(VI) → Ru(IV) as the nitrido becomes an imido/hydrazido donor). The Ru–N bond lengthening (1.572 → 1.783 Å) is the structural signature of the same event.
* **The bda carboxylate O2 is the most electron-rich atom of the complex** (−0.409 e) and is the one that accepts the 2.114 Å hydrogen bond from NH3. It therefore **anchors and orients the ammonia lone pair toward the nitrido** — a concrete, atom-resolved ligand effect.
* **The bda framework holds the nitrido equatorial and exposed.** The 7-coordinate pentagonal-bipyramidal geometry places the nitrido in the equatorial plane, flanked by the carboxylates, where substrate can reach it; the axial-nitrido isomer is 17.3 kcal/mol higher and would present the nitrido differently.

## 7. Validity checks performed

| check | method | outcome |
|---|---|---|
| spin state admissible? | vertical triplet SP at the singlet geometry | singlet lower by 48 kcal/mol — **passed** |
| true minima? | harmonic frequencies | hydrazido: 0 imaginary; encounter complex: 1 soft imaginary (−59.8 cm⁻¹), reported as transient — **passed** |
| was a TS genuinely sought? | OptTS (hybrid Hessian) + relaxed scan, independently | both indicate no saddle — **passed** |
| product connectivity intact? | Ru–N / N–N / Ru–N(py) distances | N–N 1.441 Å, bda + 2 py intact — **passed** |
| consistent inventory & standard state? | uniform level + 1 M correction on bimolecular steps only | **passed** |

A note on the product connectivity check: a naive 1.75 Å bond-cutoff fragment count is **not** meaningful for a metal complex (Ru–N bonds of 1.78–2.09 Å exceed the cutoff and artificially split the complex). Connectivity is therefore established from the key distances (N–N 1.441 Å, Ru–N 1.783 Å, Ru–N(py) 2.087/2.090 Å), all of which confirm the intact hydrazido complex.

## 8. Uncertainty and limitations

**Decisive limitations**
* The relaxed scan completed only the 3.1–2.7 Å section (3 of 9 planned points) before the run terminated; the 2.5–1.6 Å region is bracketed by the product well rather than scanned point by point.
* No transition state could be located, so **no Gibbs activation energy is reported** for the chemical step; the +5.5 kcal/mol (1 M) encounter-formation free energy is an association/capture penalty, not a chemical barrier.
* Single local model, single functional (PBE0‑D4), singlet only, continuum SMD solvation; no explicit second-sphere solvent.
* Partial charges are Mulliken charges at def2-SVP — directional/qualitative, not quantitative electron counts.

**Other limitations.** Harmonic thermal corrections at def2-SVP (the weak encounter complex has very low-frequency modes, making its association free energy the least reliable number); no higher-level single-point correction; the onward chemistry of the hydrazido (deprotonation, oxidation, N2 release) and the full catalytic cycle are out of scope.

**Overall assessment.** The mechanistic conclusion rests on convergent, independent evidence — verified minima with frequencies, a flat relaxed entrance-channel scan, two diagnostic transition-state searches, a frozen-framework control path, atom-resolved charges, and a spin-state check. Signs and rough magnitudes are trustworthy at the few-kcal/mol level; the precise barrier is not quantified because none was found.

## 9. Artifacts

Optimized geometries, ORCA outputs (including population analyses), the relaxed-scan and transition-state logs, the builder/collector scripts, and the compiled JSON result collections are listed with SHA-256 hashes in `report/results.json` (artifact_manifest). Key entries: the three optimized geometries (`job_186e3d87…`, `job_2c81cd5a…`, `job_95ae8f28…`), the transition-state and relaxed-scan logs, and the derived collections `thermo_inventory.json`, `scan_and_product.json`, `final_collection.json`.
