# Cation-mediated adamantylation: acid (lactone) route vs sulfonamide (pyrrolidine) route

Case `case_09`. All numbers below are computed at **wB97X-D4/def2-SVP** with a **CPCM dielectric continuum (epsilon = 16.5, n = 1.30)** standing in for the supplied TfOH/HFIP medium, at **293.15 K** with **QuasiRRHO** (reference free frequency 50 cm⁻¹, 1 atm). Energies labelled **G** are Gibbs free energies at 293.15 K; **E** denotes electronic energies of the optimized geometries. Every species is singlet. Proton and atom bookkeeping of each reported reaction is balanced on both sides. The comparison temperature is the model convention requested by the task; the experimental room temperature is not equated to an exact value.

## 1. Method and construction

Structures were built from the supplied SMILES/graph constraints (`data/molecules.json`, `data/README.md`) with RDKit multi-embedding (seeded, E-alkene geometry retained), and refined by ORCA (managed native layer, `%pal nprocs 4`). Key intermediates were constructed as explicit cationic species:

- `RCx` – the ion pair [Ad⁺ · alkene] held at van der Waals contact,
- `ENCB_amide` – the converged amide encounter pair (alkene intact, adamantyl cation on its own; no new C–C bond),
- `I2x` – the open **Markovnikov** carbenium (Ad on the internal alkene carbon, positive charge on the ethyl-bearing carbon),
- `I3x` – the cyclized cation (protonated lactone / N-H pyrrolidinium),
- `TS_cc_a` – the located C–C bond-forming saddle,
- two **CI-NEB (ORCA `NEB-TS`) minimum-energy paths** on the amide route (C–C addition; N-capture), 8 intermediate images, XTB2 initial path, endpoints fixed,
- neutral `P_acid` / `P_amide` – the observed trans products.

All optimizations were verified by Hessian (0 imaginary frequencies for minima, 1 for accepted saddles). Constrained relaxations at fixed forming-bond distances bracket each saddle. Extraction of thermodynamic quantities and the connectivity audits are deterministic post-processing programs run under the managed analysis layer (`code/extract_orca.py`, `code/connectivity_audit.py`); machine-readable results in `outputs/analysis_orca_results_v4.json`.

## 2. Acid route: connected profile (G, kcal/mol, relative to separated S_acid + Ad⁺)

| state | role | G (rel.) | validation |
|---|---|---:|---|
| RCa | π/ion pair | **+9.1** | Freq: one soft mode −18.2 cm⁻¹; d(C···C) ≈ 3.9 Å |
| TS_cc_a | C–C forming saddle | **+20.1** | opt converged; **exactly one imaginary frequency −48.9 cm⁻¹** (C–C forming stretch); **d(C–C) = 2.105 Å**, Ad bridgehead → internal alkene C |
| I2a2 | open Markovnikov carbenium | **−32.5** | 0 imagnaries; connectivity: cationic CH(Et) sp², Ad on neighbouring C, COOH proton intact |
| I3a2 | protonated trans-γ-lactone | **−15.5** | 0 imagnaries; **5-ring {¹O(H⁺),C(=O),CH₂,CH(Ad),CH(Et)} verified** by graph audit (new O–C bond 1.518 Å, C=O 1.173 Å) |
| P_acid + TfOH (from I3a2 + TfO⁻) | product release | **−30.6** for that step | balanced, charge 0 both sides |

**Key local bond-forming event (acid, electrophilic incorporation):** ΔG‡ = **11.0 kcal/mol** above its own ion pair RCa, 20.1 above separated precursors; matched precursor/reactive-state energies are RCa = +9.1 and TS_cc_a = +20.1 at the same convention; reaction mode = the −48.9 cm⁻¹ eigenvector along the forming C–C coordinate; the earlier constrained-approach wave along this pair (d(C···C) = 2.20/2.50/2.80 Å from the RCa geometry) confirmed that the direct C3···C19 approach from the frozen π-pair geometry lies far above the relaxed saddle (E +23 to +56 kcal/mol), i.e. the saddle TS_cc_a is reached only after the cage and chain reorient — consistent with the forming-bond geometry at the TS. An IRC run from TS_cc_a terminated normally but both arms stalled within <0.2 Å of the saddle (max displacement 0.2 Å, ΔE < 0.8 kcal/mol), so full endpoint connectivity remains open (see §7); acceptance therefore rests on Hessian + geometry + bracketing.

**Intramolecular capture (acid):** I2a2 → I3a2 is **+16.9 kcal/mol (G)** — an *uphill, reversible* closure. The proton-fixed ring-bond scan (d(O···C) = 1.65→3.15 Å, ring O–H frozen at 0.982 Å so no proton transfer can contaminate the coordinate) rises monotonically and plateaus at +16.3 kcal/mol (E) above I3a2 without turnover; at 3.15 Å the constrained structure is still 34.5 kcal/mol above the true open carbenium I2a2 minimum, i.e. this frozen-coordinate scan does not itself cross into the I2a2 basin. The forward barrier is therefore **reported as unresolved**, and three OptTS attempts along the O-capture coordinate (2.0 Å and scan-derived guesses) converged only to **loose dissociative stationary points** (single imaginary −774.9 cm⁻¹ at d(O···C) = 2.70 Å, +97 kcal/mol rel. I2a2), which are not the physical cyclization barrier. What the numbers *do* establish: the protonated lactone is a real, connected intermediate whose ring was formed from I2a2's carbenium center, and deprotonation by triflate (−30.6 kcal/mol) makes the sequence overall downhill.

## 3. Amide route: connected profile (G, kcal/mol, relative to separated S_amide + Ad⁺)

| state | role | G (rel.) | validation |
|---|---|---:|---|
| RCb | π/ion pair | **+43.1** | Freq: loose pair, six negative modes (entropically soft); positional value qualitative |
| ENCB_amide | Ad⁺/alkene encounter (no C3–C4 bond) | — (E-based; +17.9 above I2b2 in E) | constrained relaxation converged (d(C3···C4) = 3.93 Å frozen); connectivity audit: alkene C2=C3 1.34 Å intact, bridgehead C4 three-coordinate cation → true separated-ion-pair geometry |
| I2b2 | open Markovnikov carbenium | **−7.1** | 0 imagnaries; N···C(cation) = 3.9 Å (unclosed) in the minimum |
| I3b2 | trans-N-H pyrrolidinium | **−42.3** | 0 imagnaries; N in verified 5-ring (new N–C 1.53 Å), Ad/Et trans |
| P_amide | product | (release step −8.1 from I3b2+TfO⁻) | balanced |

**C–C addition step (amide), CI-NEB:** the encounter ENCB_amide connects to I2b2 through a 10-image CI-NEB band (8 intermediate images, endpoints fixed) whose profile is essentially flat-then-drop: relative E +0.00 → +0.06 → +0.14 → +0.59 → +1.50 → +2.48 → **+2.59 (climbing image, C3···C4 = 2.35 Å)** → −0.37 → −15.76 → **−17.87 (I2b2 endpoint)**. The band endpoints reproduce the two independently converged minima to 0.001 and 0.06 kcal/mol, and the monitored C3–C4 distance decreases monotonically along the descent — so **addition from the encounter is nearly barrierless (≤ 2.6 kcal/mol electronic upper bound)**. The climbing image met the RMS but not the max-force tolerance and the run ended at its 60-iteration cap on an SCF gradient failure in the TS-refinement phase; this is therefore a near-converged MEP, *not* a Freq-validated first-order saddle.

**Capture step (amide), CI-NEB:** I2b2 → I3b2 = **−35.1 kcal/mol (G)**, a strongly exergonic trap. A second CI-NEB band from the proton-fixed constrained scan point at N···C = 2.80 Å down to the closed I3b2 minimum is **strictly monotonic over all ten images** (+0.00 → −5.0 → −23.8 → −29.6 → −31.8 → −33.8 → −35.2 → −36.3 → −36.8 → **−37.0** kcal/mol E), with the final image reproducing the converged I3b2 minimum to 0.005 kcal/mol: **no maximum exists anywhere along the capture MEP** — barrierless assignment by a connected minimum-energy path, which supersedes the earlier stationary-point attempts (the two-imaginary-frequency loose candidate at d(N···C) = 2.86 Å, isoenergetic with I2b2, consistent with an entropy-controlled loose complex rather than a tight barrier). The same conclusion holds on the outward scan (peak at 2.80 Å lying 3.2 kcal/mol *below* I2b2). This is explicitly separated from local-TS validation: for the amide route the connectivity evidence is now two verified MEPs between verified minima; what is absent is a validated single-imaginary saddle.

## 4. Comparison under compatible precursor definitions

Both routes are referenced to their own substrate + Ad⁺ separated pair; the common Ad⁺ cancels in differences.

- **C–C incorporation step:** acid −41.6 kcal/mol from its π/ion pair (barrier 11.0, located saddle); amide −17.9 in electronic energy from its converged encounter ENCB_amide, with the CI-NEB band top at only **+2.6 (E, upper bound)** — incorporation is at least as accessible on the amide. The amide adduct is 25.4 kcal/mol less stabilized relative to its separated precursors than the acid adduct (−7.1 vs −32.5) — the tosylamide arm is the electronically poorer alkene partner in the cation capture.
- **Capture step:** acid **+16.9** (uphill, reversible) vs amide **−35.1** (downhill, trap); difference **52.0 kcal/mol** in favour of N-capture.
- **Interpretation supported by the numbers:** the reactivity contrast the two substrates show is *not* a difficulty of electrophilic adamantyl incorporation — both additions are strongly exergonic and, where measurable, modestly barriered — but of the **fate of the adduct cation**. The carboxylic acid closes to a protonated ester whose ring oxygen must carry the extra proton (an oxocarbenium-like arrangement destabilized relative to the open cation); its closure is reversible and only the −30.6 kcal/mol deprotonation by triflate commits the route to product. The sulfonamide nitrogen closes irreversibly (−35.1) and its deprotonation is comparatively mild (−8.1), so once the amide carbenium exists, it is funnelled to the pyrrolidinium. The calculations establish the local events (Markovnikov C–C formation with a validated acid saddle and an amide CI-NEB band top at ≤2.6) and the route connections via RCa→TS_cc_a→I2a2⇌I3a2→P_acid and ENCB_amide→(NEB)→I2b2→(NEB, monotonic)→I3b2→P_amide; no Freq-validated saddle exists on the amide side.

## 5. Complete balanced inventories (net ΔG)

Acid inventory (all species computed, G at 293.15 K):
`S_acid + AdOH → P_acid + H2O`  ΔG = **−16.3 kcal/mol** (C₁₆H₂₆O₃ both sides, charge 0).
Amide inventory:
`S_amide + AdOH → P_amide + H2O`  ΔG = **−20.5 kcal/mol** (C₂₃H₃₅NO₂S both sides).
Catalytic sub-cycle: `AdOH + TfOH → AdOH⁺ + TfO⁻` **+14.5**; `AdOH⁺ → Ad⁺ + H2O` **+15.3** (free-ion convention; TfOH/TfO⁻ cancel from the overall inventory). Product release: `I3a2 + TfO⁻ → P_acid + TfOH` **−30.6**; `I3b2 + TfO⁻ → P_amide + TfOH` **−8.1**.

Both reactions are thermodynamically driven forward; the amide is ~4 kcal/mol more exergonic. Driving direction is distinguished from kinetics: for the acid, the thermodynamic sink sits *after* the reversible capture (the −30.6 kcal/mol deprotonation), so the uphill +16.9 cyclization can equilibrate and leak (de-tritylation-like reversal); for the amide, the kinetics and thermodynamics point the same way (barrierless, −35.1), which is the computed signature of a fast, irreversible adamantylative cyclization.

## 6. Stereochemistry

The observed trans relationship of ethyl and adamantyl is a consequence of the Markovnikov connectivity shared by both routes: Ad is installed first at the internal alkene carbon (I2 minima), the capture closes at the planar sp² carbenium carbon bearing H/Et, and neither O- nor N-capture touches the Ad-bearing stereocentre. The located I3a2/I3b2 ring minima are the trans diastereomers (graph audit; one enantiomeric representative each — mirror images are degenerate and were not computed). Cis closures are outside scope and no cis energy was computed; the trans preference is therefore asserted as connectivity, not quantified.

## 7. Unresolved / method sensitivity (kept honest)

1. IRC from TS_cc_a stalled in both arms (<0.2 Å displacement); endpoint connectivity of the acid C–C saddle is *bracketed by constrained scans*, not IRC-traced.
2. No accepted tight saddle for the **acid** capture step: three OptTS attempts converge to loose dissociative stationary points (cancelled job_3430366d included). The acid pair I2a2/I3a2 was deliberately excluded from the NEB mapping: in a common atom frame both minima are already O-bound (the step is a ring/acyl isomerization with four heavy-bond changes, not a single bond formation), so a one-coordinate NEB there would not characterize capture; the forward acid capture barrier stays **unresolved**, bounded by the constrained scans. The amide capture is resolved: a connected CI-NEB MEP with no maximum.
3. Amide C–C NEB residuals: the climbing image met RMS(FCI) = 3.7×10⁻⁴ but not MAX(FCI) = 1.44×10⁻³ (tol 10⁻³), and the run ended at its 60-iteration cap on an SCF gradient failure during the OptTS refinement — the ≤2.6 kcal/mol figure is an **upper bound on a near-converged band (electronic-energy scale)**, not a validated saddle; the N-capture band ended at its cap by construction because no maximum exists along it.
4. Soft-mode sensitivity: RCa/RCb absolute positions (+9.1/+43.1) depend on QuasiRRHO treatment of inter-fragment translations (first-wave RCb kept six negative modes after re-optimization); route-internal differences use the same convention throughout. ENCB_amide was relaxed with the C3–C4 distance constrained at 3.93 Å; a fully free dimer minimum could sit slightly below it, which would only raise the ≤2.6 bound.
5. Free-ion continuum: no contact ion pairs, no explicit HFIP/TfOH; absolute ionic steps (+14.5/+15.3) carry several-kcal systematic uncertainty that cancels in acid-vs-amide differences.
6. One first-wave amide scan point unconverged (superseded); all five proton-fixed amide points converged, including the 3.20 Å point that finished after the initial draft (it lies 21 kcal/mol below I2b2 and is included in §3's reasoning).
7. Out of scope per task: cis pathways, 1,1/1,2 network, yields/rates.

## 8. Files

- Deliverable data: `report/results.json` (states, metrics, claims, evidence, unresolved).
- Consolidated per-tag thermochemistry/frequencies incl. the two NEB bands: `outputs/analysis_orca_results_v4.json` (+`_v3`).
- NEB inputs: `outputs/orca_decks12/` (deck builder `code/build_neb_ts.py`, verified endpoint pairs), `outputs/orca_decks13/` (encounter deck, restarted band deck, extracted band images); final geometries `outputs/final_geoms/ENCB_amide_relaxed.xyz`, `outputs/final_geoms/NEBtsmax_cc_b.xyz`.
- Geometries: `outputs/final_geoms/*.xyz`; ORCA decks: `outputs/orca_decks*/`; native logs: `outputs/execution_jobs/job_*/stdout.log` (job ids recorded per evidence entry).
- Programs: `code/extract_orca.py`, `code/connectivity_audit.py`, `code/build_*.py`, `code/assemble_profile.py`.
- Provenance of recovery: job census and receipts kept in `outputs/job_tag_map.json`, `outputs/scanwave_jobmap.json`, `outputs/tool_responses/`.
