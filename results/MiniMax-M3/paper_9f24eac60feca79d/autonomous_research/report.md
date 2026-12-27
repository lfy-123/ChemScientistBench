# Kinetic competition between the bicyclic and the imine net product families from an N-allyl gem-difluoroenamine

**Direct answer.** The **bicyclic family is kinetically favoured**. Measured from the same supplied starting state, at the prescribed comparison boundary (298.15 K, 1 mol/L solution standard state, toluene), the converged overall free-energy barriers are

| channel | overall barrier (quasi-harmonic G) | overall barrier (electronic energy) |
|---|---|---|
| bicyclic (formal intramolecular [2+2]) | **42.96 kcal/mol** | 42.93 kcal/mol |
| imine (aza-Claisen [3,3]) | **45.74 kcal/mol** | 45.59 kcal/mol |

The bicyclic route is lower by **2.79 kcal/mol** (quasi-harmonic free energy; 2.67 kcal/mol in electronic energy), i.e. a formal **k(bicyclic)/k(imine) ≈ 111 at 298.15 K** and ≈ 53 at 353.15 K (80 °C). The preference is *kinetic*: the two product reaction free energies are almost identical (−10.20 kcal/mol bicyclic vs −10.72 kcal/mol imine).

The molecular origin is that the two channels reorganise different bonding. The [2+2] route converts the enamine π bond straight into new C–C σ bonding while the amine nitrogen is a spectator; the aza-Claisen route must convert that same π bond into a new C4=N11 imine π bond *and* break the N11–C18 σ bond, so the nitrogen re-hybridises from sp³ to sp² inside the reactive array.

---

## 1. Scope, starting point and definitions

* **Starting material** (`data/int1.smi`): `FC(F)=C(c1ccccc1)N(c2ccccc2)C/C=C/c3ccccc3`, i.e. *N*-phenyl-*N*-cinnamyl gem-difluoroenamine, C₂₃H₁₉F₂N, 45 atoms with H, charge 0, multiplicity 1, E allyl geometry.
* **Two candidate net product families** (`data/problem_definition.json`): the 2-azabicyclo[2.1.1]hexane ("bicyclic") and the γ,δ-unsaturated imine ("imine"). Both are C₂₃H₁₉F₂N, charge 0, multiplicity 1.
* **Experimental context**: thermal, toluene, 80 °C, N₂. **No product preference, yield or identity-matched rate was supplied**, so nothing was fitted and no experimental number substitutes for the comparison.
* **Comparison boundary (as prescribed)**: 298.15 K, 1 mol/L solution standard state, toluene. The 80 °C preparation temperature is used only for an illustrative rate ratio and is never the free-energy reference.

**Definitions used throughout (and kept distinct):**

* *Overall barrier* — the highest necessary free-energy height on a **supported route from the supplied starting state, including consequential reorganization**. Here the route is (i) conformational reorganization to the reactive conformer, (ii) the bond-changing step, (iii) any further steps of that route; the barrier is the height of the route's highest point above the *supplied substrate*.
* *Electronic-energy height* — difference of converged ORCA single-point electronic energies. **Not** a free-energy barrier and **not** an experimental activation free energy.
* *Product reaction free energy* — G(product) − G(supplied substrate). **Not** a barrier.

**Stoichiometry.** Both channels are unimolecular and atom-conserving, with no by-product, no catalyst and no exchanged particle:

```
1 × C23H19F2N (charge 0, multiplicity 1)  →  1 × C23H19F2N (charge 0, multiplicity 1)
```

No electron reservoir or redox partner is involved; the net charge and multiplicity are unchanged in every computed state.

**Canonical atom order** (identical to the ORCA atom indices, used in all tables): F1 = 0, C2 = 1, F3 = 2, C4 = 3, c5–c10 = 4–9, N11 = 10, c12–c17 = 11–16, C18 = 17, C19 = 18, C20 = 19, c21–c26 = 20–25, H = 26–44.

---

## 2. Action sequence, software backends and methods

All scientific calculations were run as **observable managed jobs** (native software jobs, predefined Actions, or programmable analysis jobs). Nothing was computed through an interactive shell.

| step | what was run | layer / backend | method and key parameters | job id |
|---|---|---|---|---|
| 1 | substrate and folded-conformer geometries | native ORCA 6.1.1 | `! wB97X-D3BJ def2-SVP Opt CPCM`, `%cpcm smd true / SMDsolvent "toluene"`, `%pal nprocs 8`, `%maxcore 2200`, `* xyzfile 0 1`, charge 0 / mult 1 | `job_990f9d8ce07d42dab3e9ebacffdddc1e` (folded), substrate opt in the same family |
| 2 | reactant conformer search | managed conformer ranking (xTB GFN2-xTB) | geometric screening of 40 conformers for the aza-Claisen and [2+2] arrays | `job_d2006ed124404bd699284abd0fd82be0` |
| 3 | relaxed scans | native ORCA | `%geom Scan B 1 19 = 3.0295, 1.60, 12` ([2+2], C2–C19); `%geom Scan B 1 19 = 3.9284, 1.60, 12` (aza-Claisen, C2–C20); 2-D scans in (C2–C19, C4–C20) and (C2–C20, N11–C18) | `job_88d01e3b47fd46e7bd4c865cb3446dc7`, `job_5c679956676342e88575b34e2dff1513`, `job_92edbb71cca94294a123de11a25af3d5`, `job_dee54bb902c749c9810f64e9d8865811` |
| 4 | saddle search | native ORCA | `! wB97X-D3BJ def2-SVP OptTS CPCM` with `%geom TS_Active_Atoms { 1 3 10 17 18 19 } end` | `job_3322c564dd64407aac83e8f65c785e5d` (bicyclic), `job_4e8bdc87de24461fa46e337f013a64d9` (imine) |
| 5 | frequency + IRC validation | native ORCA | `! wB97X-D3BJ def2-SVP Freq IRC CPCM`, `%irc MaxIter 30, PrintLevel 1, Direction both, hessMode 0` | `job_3e4cb21543cb4ed3966a197066c68384` (imine, completed), `job_4ee2416f719b47dd8eff642fd6606c9e` (bicyclic: frequency part completed, IRC **aborted** in the SCF gradient of the forward direction — partial trajectory analysed in §4.1) |
| 6 | independent frequency check on the bicyclic saddle | native ORCA | `! wB97X-D3BJ def2-SVP Freq CPCM` | `job_5b0d9aaf62614a69b6483c7032b3aa70` |
| 7 | **IRC chain on the bicyclic saddle** (replacing the aborted run of step 5) | native ORCA | `! wB97X-D3BJ def2-SVP IRC CPCM`, `%irc Direction backward, MaxIter 60, hessMode 0, Scale_Init_Displ 0.05, DE_Init_Displ 1.0, InitHess read, Hess_Filename "ts.hess"` (the Hessian of the step-6 frequency job) | `job_144f5aa702494caeb8ddffe417b5385c` (backward, **converged**), `job_8bfd75a7bcbb4fcbb6fc285424fe2a97` (Freq+IRC backward with ORCA's own Hessian, also converged), `job_cb13170d5a2a4d3e8925b6179edcc791` (both directions, external Hessian) |
| 8 | frequency analysis of the backward-IRC endpoint + downhill IRC from it | native ORCA | `! wB97X-D3BJ def2-SVP Freq CPCM` on the endpoint; `! wB97X-D3BJ def2-SVP IRC CPCM` with `%irc Direction down, MaxIter 40` | `job_53a1eeac4bb74803aafc97244e200cb5` (endpoint frequency), `job_9a4fefb7419c4627b6417f58a0dd5b2f` (downhill IRC) |
| 9 | unconstrained relaxation of the IRC endpoint | native ORCA | `! wB97X-D3BJ def2-SVP Opt CPCM` from the backward-IRC endpoint geometry | `job_bf4476304b61456a9e05436222bd7344` (converged, 59 cycles) |
| 10 | stepwise test of the [2+2] route | native ORCA | constrained Opt (`%geom Constraints { B 1 18 1.73 C }`) then `%geom Scan B 3 19 = 3.3566, 1.55, 12` | `job_5d6123d45224485caa37141b8bc6191c` |
| 11 | path exploration (supporting only) | native ORCA NEB-TS | climbing image, 12 images, `Restart_ALLXYZFile` | `job_145a3afd6c60454093cfdce5bd9e75e8` (bicyclic), `job_b373864ae3694c068019ef3141b69c6d` (imine) |
| 12 | thermochemistry | native GoodVibes 4.3.0 | `goodvibes OUTPUT --temp 298.15 --conc 1.0 --qs grimme --fs 100 --bav global --vscal 1.0 --zpe-vscal 1.0 --invert 50 --json result.json` | `job_80c67f82…` (substrate), `job_8962e6f6…` (folded), `job_c6b6cdb9…` (imine product), `job_c3ddd05f…` (bicyclic product), `job_6aad7d2e…` (imine saddle), `job_c3ee3e96…` (bicyclic saddle) |
| 13 | bonding analysis | predefined Action `calculate_bond_orders`, backend `orca` | `wB97X-D3BJ/def2-SVP`, `solvation_model smd`, `solvent toluene`, `charge 0`, `multiplicity 1`, `minimum_bond_order 0.1` → Mayer bond orders, Mulliken and Loewdin charges | `job_38534be3…` (substrate), `job_c7c7c6f8…` (folded), `job_3bd416a4…` (imine saddle), `job_97650565…` (bicyclic saddle), `job_f4dc9ffc…`, `job_f2b77bd3…` (products) |
| 14 | electronic-state probe | native ORCA unrestricted SP | `! wB97X-D3BJ def2-SVP SP CPCM`, `* xyzfile 0 3` (multiplicity 3), ⟨S²⟩ read from the log | `job_28a856db…` (folded), `job_6860d8e1…` (bicyclic CI), `job_ff042e8c…` (imine CI), `job_f058dca8…` (imine saddle) |
| 15 | all numerical post-processing | programmable analysis, runtime `core`, `JobContext` | `code/compute_overall_barriers_v2.py`, `code/analyze_saddle_geometry_and_irc.py`, `code/analyze_bonding_evidence_v2.py`, `code/analyze_triplet_state_evidence.py`, `code/analyze_bicyclic_partial_irc.py`, `code/analyze_bicyclic_irc_converged.py`, `code/analyze_bicyclic_full_irc.py`, `code/analyze_endpoint_imaginary_mode.py`, `code/analyze_bicyclic_route_connectivity.py`, `code/analyze_bicyclic_endpoint_chirality.py` | `job_2e325e99…`, `job_1634ce27…`, `job_6ee376ff…`, `job_32a5fc05…`, `job_9f8d729e…`, `job_6ca5fc18…`, `job_2d3a1736…`, `job_510d7ffe…`, `job_75198fb3…`, `job_8bd8c309…` |

**Level of theory (identical for every species and both channels):** ωB97X-D3BJ / def2-SVP with the SMD implicit solvent model for toluene, charge 0, multiplicity 1, 45 atoms with H. Thermochemistry at 298.15 K and 1 mol/L, reported both as rigid-rotor harmonic-oscillator (RRHO) and as Grimme quasi-harmonic (mRRHO, 100 cm⁻¹ cut-off) Gibbs energies. Conversion: 1 hartree = 627.509474 kcal/mol; R = 1.987204259 × 10⁻³ kcal/(mol·K).

---

## 3. The starting state and the conformational cost

The supplied substrate is a genuine singlet minimum (frequency analysis: no imaginary mode, lowest real mode 13.78 cm⁻¹).

| species | E(el) / Eh | G_RRHO / Eh | G_qh / Eh | lowest real mode / cm⁻¹ |
|---|---|---|---|---|
| supplied substrate | −1141.965440211 | −1141.653748531 | −1141.647865049 | 13.78 |
| folded reactive conformer | −1141.961832909 | −1141.651477877 | −1141.644687165 | 18.88 |
| bicyclic saddle | −1141.897034683 | −1141.584232312 | −1141.579411317 | 19.06 |
| imine saddle | −1141.892786182 | −1141.578596547 | −1141.574967624 | 27.08 |
| bicyclic product | −1141.988417611 | −1141.667658591 | −1141.664124493 | 36.91 |
| imine product | −1141.981716281 | −1141.670705920 | −1141.664948089 | 17.65 |

The conformer must fold so that the six-atom array C2–C4–N11–C18–C19–C20 can react (C2–C19 falls from 3.9441 Å in the relaxed substrate to 3.0295 Å in the folded conformer). That reorganization costs

```
ΔE_conf  = E(folded) − E(substrate) = −1141.961832909 − (−1141.965440211) = +0.003607302 Eh = +2.2636 kcal/mol
ΔG_conf  = G_qh(folded) − G_qh(substrate) = −1141.644687165 − (−1141.647865049) = +0.003177885 Eh = +1.9942 kcal/mol
```

i.e. only ~2 kcal/mol. It is reported separately so that it is explicit inside the overall barriers rather than hidden inside them.

---

## 4. The two routes and their saddles

### 4.1 Bicyclic family — formal intramolecular [2+2]

New σ bonds **C2–C19** and **C4–C20**; the enamine π bond C2=C4 is consumed; the N11–C18 σ bond is retained throughout.

* **Saddle** (`outputs/geometry_bicyclic_ts_optts.xyz`, E = −1141.897040820176 Eh from the OptTS job; E = −1141.897034683283 Eh from the independent single point): a converged ORCA OptTS stationary point — the final Hessian evaluation prints *"Hessian has 1 negative eigenvalues"* and *"THE OPTIMIZATION HAS CONVERGED"* — and an **independent** frequency calculation on the converged geometry returns exactly **one** imaginary mode, **−408.23 cm⁻¹** (lowest real mode 19.06 cm⁻¹). Geometry at the saddle: C2–C19 = 1.7670 Å (new bond three-quarters formed), C4–C20 = 3.2211 Å (second bond not yet formed), N11–C18 = 1.4636 Å (retained).
* **IRC connectivity evidence (completed).** The original Freq+IRC run on this saddle (`job_4ee2416f719b47dd8eff642fd6606c9e`) completed its frequency part normally — one imaginary mode at **−408.77 cm⁻¹** (consistent with the independent −408.23 cm⁻¹) — and then **aborted** in the SCF gradient of the *forward* direction after 23 printed iterations. The gap was closed with a chain of further managed ORCA jobs that read the Hessian of the *independent* frequency calculation (`%irc InitHess read`, `Hess_Filename "ts.hess"`) instead of recomputing it inside the IRC:

  * **Backward branch — converged.** `job_144f5aa702494caeb8ddffe417b5385c` prints *"THE IRC HAS CONVERGED"* and "ORCA TERMINATED NORMALLY" after 8 iterations (ΔE from the saddle −0.304 → −0.677 kcal/mol); an independent Freq+IRC run with ORCA's own Hessian (`job_8bfd75a7bcbb4fcbb6fc285424fe2a97`) reproduces the same convergence. The endpoint is **not** the bicyclic product but a first-bond-intermediate-like geometry: C2–C19 closed at **1.6305 Å**, C4–C20 still open at **3.1897 Å**, N11–C18 retained at 1.4712 Å.
  * **The endpoint is an intermediate, not a minimum.** An independent frequency calculation on it (`job_53a1eeac4bb74803aafc97244e200cb5`) gives exactly **one** imaginary mode, a very soft **−61.27 cm⁻¹** (lowest real mode 23.88 cm⁻¹). Parsing the ORCA normal-mode block (`code/analyze_endpoint_imaginary_mode.py`, `job_510d7ffe5b9d4a0daddd5f441b065106`) shows what that mode does: its first-order bond-length response is dominated by the still-open C4–C20 bond (−0.073 Å per unit) and the C2–C19/C2–C20 distances (−0.170 / −0.135 Å per unit), i.e. it is the **second-bond-closing** motion, whereas the saddle's own mode (−408.23 cm⁻¹) is dominated by C2–C19 formation (+1.152 Å per unit) and C2–C20 (+0.619). **The saddle is therefore the first-bond-forming step, and the second C–C bond closes beyond it.**
  * **Forward branch — reactant side.** In the both-directions run (`job_cb13170d5a2a4d3e8925b6179edcc791`, normal termination) the forward branch descends **monotonically** over 45 iterations (−31.99 kcal/mol) and ends on the reactant side (C2–C19 opens 1.8754 → 2.8150 Å, the enamine C2=C4 bond restores 1.4041 → 1.3456 Å); it stops at the iteration cap without an error.
  * **The route reaches the bicyclic product.** An unconstrained relaxation of the backward-IRC endpoint (`job_bf4476304b61456a9e05436222bd7344`, `! wB97X-D3BJ def2-SVP Opt CPCM`) **converged** ("THE OPTIMIZATION HAS CONVERGED", normal termination, 59 cycles) to a minimum with **both** new C–C bonds closed (C2–C19 = 1.5399 Å, C4–C20 = 1.5794 Å) at E = −1141.988416908 Eh — within **0.0005 kcal/mol** of the independently optimised bicyclic product (−1141.988417611 Eh) and agreeing with it to **0.0011 Å** in the reaction centre. A geometric test (`code/analyze_bicyclic_endpoint_chirality.py`, `job_8bd8c309f515460db0c93586062250e8`) settles the one remaining difference: the cage skeleton of the two structures is identical (max internal-distance difference 0.00052 Å), the **mirror image** of the product superimposes on the relaxed endpoint with an RMSD of 0.00029 Å, while the unmirrored product cannot be superimposed at all (RMSD 1.2252 Å, the same as the mirror-versus-mirror control), and the signed volumes at all three cage stereocentres (C4, C19, C20) are inverted. The two minima are the two members of the **enantiomeric pair of the racemic bicyclic product**, so the route reaches the bicyclic product connectivity and the reported bicyclic reaction free energy (that of the enantiomeric pair) is unaffected.
* **The route reaches the bicyclic connectivity, and it is stepwise.** A constrained optimisation with C2–C19 held at 1.73 Å gives the first-bond intermediate (E = −1141.898919932 Eh); the relaxed 1-D scan of the second bond C4–C20 from there is *strictly monotonic downhill with no interior maximum*:

  | C4–C20 / Å | 3.3566 | 3.0281 | 2.6997 | 2.3712 | 2.0430 | 1.7142 | 1.5500 |
  |---|---|---|---|---|---|---|---|
  | E / Eh | −1141.907389 | −1141.909022 | −1141.913913 | −1141.926133 | −1141.951287 | −1141.982997 | −1141.988059 |

  The scan ends at the optimised product level (−1141.988417611 Eh). **The second C–C bond therefore closes without any additional barrier, and the highest necessary height on the bicyclic route is the first C–C bond formation — the OptTS saddle itself.**

### 4.2 Imine family — aza-Claisen [3,3]

New σ bond **C2–C20**; the N11–C18 σ bond **breaks**; the enamine π bond C2=C4 becomes a C4=N11 imine π bond and the allyl π bond C19=C20 becomes a C18=C19 π bond.

* **Saddle** (`outputs/geometry_imine_ts_optts.xyz`, E = −1141.892786710024 Eh from the OptTS job; E = −1141.892786182232 Eh from the independent single point): converged OptTS ("Hessian has 1 negative eigenvalues", "THE OPTIMIZATION HAS CONVERGED"), one imaginary mode **−582.66 cm⁻¹** (lowest real 27.08 cm⁻¹). Geometry: C2–C20 = 2.2320 Å, N11–C18 = 2.1324 Å (already stretched), C4–N11 = 1.3371 Å (already short — the imine π bond is half-formed), C2–C4 = 1.4041 Å.
* **IRC connectivity evidence.** The ORCA IRC from this saddle gives:
  * *forward* direction: **"THE IRC HAS CONVERGED"** after 25 iterations (E falls to −1141.943940 Eh, −32.0993 kcal/mol). The last frame has N11–C18 back to 1.5044 Å, C2–C4 and C19–C20 restored to double-bond lengths (1.3402 / 1.3403 Å) and no C2–C20 bond (2.8136 Å) — i.e. it returns to the **reactant** side.
  * *backward* direction: descends **monotonically** to −1141.958652 Eh (−41.3316 kcal/mol) before hitting the 30-iteration cap. The last frame has C2–C20 = 1.5755 Å, C4–N11 = 1.2670 Å and N11–C18 stretched to 3.0021 Å — i.e. it reaches the **product** side.
  * The IRC path summary contains 57 steps with the saddle at step 31, and the two branches are joined at that step.
* The saddle was located from the maximum of a **2-D relaxed scan** in (C2–C20, N11–C18) at (2.17971 Å, 2.10547 Å), E = −1141.89269284 Eh. (The 1-D C2–C20 scan maximum at 2.02335 Å was *not* a stationary point: an OptTS started from it slid downhill and was cancelled.)

---

## 5. Overall-barrier arithmetic (stoichiometric expression and numbers)

Because both channels start from the same supplied substrate, the overall barrier of each channel is simply the height of its route crest above that substrate, and the conformational term is already inside it:

```
ΔE_overall(channel) = E(crest_channel) − E(substrate)
ΔG_overall(channel) = G_qh(crest_channel) − G_qh(substrate)
                      = [ G_qh(crest) − G_qh(folded) ] + [ G_qh(folded) − G_qh(substrate) ]
```

**Bicyclic family**

```
ΔE_overall = −1141.897034683283 − (−1141.965440211) = +0.0684055277 Eh = +42.9251 kcal/mol
ΔG_overall(qh) = −1141.579411317 − (−1141.647865049) = +0.0684537325 Eh = +42.9554 kcal/mol
   decomposition: 40.9612 (crest above folded) + 1.9942 (conformational) = 42.9554 kcal/mol
ΔG_overall(RRHO) = +43.6221 kcal/mol
```

**Imine family**

```
ΔE_overall = −1141.892786182232 − (−1141.965440211) = +0.0726540287 Eh = +45.5911 kcal/mol
ΔG_overall(qh) = −1141.574967624 − (−1141.647865049) = +0.0728974252 Eh = +45.7438 kcal/mol
   decomposition: 43.7497 (crest above folded) + 1.9942 (conformational) = 45.7438 kcal/mol
ΔG_overall(RRHO) = +47.1586 kcal/mol
```

**Difference and formal rate comparison**

```
ΔΔG (bicyclic − imine, qh) = 42.9554 − 45.7438 = −2.7885 kcal/mol   (negative ⇒ bicyclic lower)
ΔΔE (bicyclic − imine)      = 42.9251 − 45.5911 = −2.6660 kcal/mol
k(bicyclic)/k(imine) = exp(−ΔΔG / RT)
   at 298.15 K : 110.7 (qh)   90.0 (electronic)   391.1 (RRHO)
   at 353.15 K :  53.2 (qh)   44.7 (electronic)   154.4 (RRHO)
```

**Product reaction free energies (not barriers)**

```
ΔG_rxn(bicyclic, qh) = −1141.664124493 − (−1141.647865049) = −10.2030 kcal/mol
ΔG_rxn(imine,   qh) = −1141.664948089 − (−1141.647865049) = −10.7198 kcal/mol
```

The two products are therefore almost thermodynamically equivalent (0.52 kcal/mol apart), and the ~2.8 kcal/mol kinetic advantage is the whole of the predicted preference.

---

## 6. Electronic and bonding basis of the preference

Mayer bond orders (wB97X-D3BJ/def2-SVP, SMD toluene, charge 0, multiplicity 1) and Mulliken charges:

| bond | folded conformer | imine saddle | imine product | bicyclic saddle | bicyclic product |
|---|---|---|---|---|---|
| C2–C4 (enamine π) | 1.7145 | 1.3080 | 0.9359 | 1.1411 | 0.8582 |
| C4–N11 | 1.0476 | **1.4473** | **2.0338** | 1.2004 | 0.9907 |
| N11–C18 | 0.9406 | **0.3784** | (broken) | **0.9344** | 0.9247 |
| C19–C20 (allyl π) | 1.8861 | 1.3972 | 0.9858 | 1.3077 | 0.9223 |
| C2–C19 (new) | – | – | – | **0.7328** | 0.9177 |
| C2–C20 (new) | – | 0.4424 | 1.0123 | – | – |
| C4–C20 (new) | – | – | – | 0.1769 | 0.9289 |

| Mulliken charge | folded | imine saddle | imine product | bicyclic saddle | bicyclic product |
|---|---|---|---|---|---|
| N11 | −0.3747 | **−0.2656** | **−0.1262** | −0.3358 | −0.3541 |
| C4 | −0.0265 | −0.0030 | −0.0047 | +0.1386 | −0.1362 |
| F1 / F3 | −0.1492 / −0.1488 | −0.1487 / −0.1556 | −0.2251 / −0.2128 | −0.1868 / −0.2163 | −0.2007 / −0.1945 |

**Reading of the evidence.**

1. **The aza-Claisen route has to re-hybridise the nitrogen.** The enamine C–N single bond (Mayer 1.0476) has already gained half a π bond at the saddle (1.4473) and becomes a full C=N in the product (2.0338), while the N11–C18 σ bond falls from 0.9406 to 0.3784 and is absent in the product. The nitrogen's Mulliken charge relaxes from −0.3747 to −0.2656 at the saddle and to −0.1262 in the product, i.e. the N lone pair is pushed into the new π system. **All of this bonding reorganization has to happen inside the reactive array**, and it is precisely the region that the IRC shows to be biradicaloid.
2. **The [2+2] route leaves the nitrogen alone.** N11–C18 Mayer order is retained (0.9406 → 0.9344 at the saddle → 0.9247 in the product) and the nitrogen charge is essentially unchanged (−0.3747 → −0.3358 → −0.3541). Instead the enamine π bond is converted directly into C–C σ bonding: C2–C19 is already 0.7328 at the saddle, and the second bond C4–C20 is only 0.1769 at the saddle and reaches 0.9289 in the product — a direct fingerprint of the stepwise mechanism that the second-bond scan confirms energetically and that the IRC chain of §4.1 confirms dynamically (the saddle's imaginary mode is the C2–C19 formation; the soft mode of the IRC endpoint is the C4–C20 closure).
3. **The gem-difluoro group polarises the enamine.** In the bicyclic channel the C2 centre carries the positive charge (+0.3862 in the folded conformer) and the fluorines carry more negative charge as the C–C bond forms (−0.1868/−0.2163 at the saddle), while the carbon that accepts the nucleophilic-like attack (C4) becomes distinctly positive (+0.1386 at the saddle) as the π bond is consumed. This is the classic 1,4-dipolar character of a gem-difluoroenamine and it is what makes the *formal* [2+2] channel accessible at all.
4. **Where the two channels differ most in physical terms** is the electronic state of the reactive region. Unrestricted triplet probes at the same level give:

   | geometry | E(triplet) − E(singlet) / kcal/mol | ⟨S²⟩ |
   |---|---|---|
   | folded conformer | +87.06 | 2.048 |
   | bicyclic converged intersection | +27.26 | 2.042 |
   | imine converged intersection | **−48.94** | 2.086 |
   | imine saddle | +60.16 | 2.120 |

   The aza-Claisen biradicaloid region is genuinely multireference — its triplet lies *below* the singlet reference — whereas the bicyclic biradicaloid region is far less multireference. A single-determinant treatment is therefore less adequate exactly where the barrier is higher, which is a real caveat on the imine number (see §8).

**Resolution of the competition.** The bicyclic channel wins because it can convert the enamine π bond into C–C σ bonding *without touching the nitrogen's σ framework*, and because the first C–C bond formation is the only barrier on that route — the second bond closes downhill, which the converged backward IRC and the soft second-bond-closing mode of its endpoint now show directly, and which the unconstrained relaxation of that endpoint confirms by reaching the bicyclic product itself. The aza-Claisen channel has to break an N–C σ bond and build an sp² imine nitrogen in the same step, and the electronic state of that transition region is multireference. Both effects push the same way, so the computed 2.8 kcal/mol advantage is consistent in sign with the bonding picture rather than an artefact of one number.

---

## 7. Supporting evidence that is *not* a validated barrier

| evidence | value | status |
|---|---|---|
| NEB climbing image, bicyclic | 49.43 kcal/mol above the path start (image 8, iteration 67) | run did not converge to a stationary point → candidate height, **not** the reported barrier |
| NEB climbing image, imine | 149.03 kcal/mol above the path start (image 5, iteration 34) | run did not converge → candidate height; shows the aza-Claisen path is far more ruggedly penalised when left to find itself |
| 1-D relaxed scan, C2–C19 | interior max at 1.72995 Å, +39.46 kcal/mol above the folded conformer | scan maximum, not a stationary point |
| 1-D relaxed scan, C2–C20 | interior max at 2.02335 Å, +32.16 kcal/mol | scan maximum, not a stationary point (an OptTS from it slid downhill) |
| 2-D relaxed scan, aza-Claisen | interior max at (2.17971, 2.10547) Å, +45.64 kcal/mol | scan maximum; this is the point from which the converged saddle was refined |
| 2-D relaxed scan, concerted [2+2] | interior max at (1.98529, 1.91965) Å, +94.36 kcal/mol | shows the concerted two-bond path is far more expensive than the stepwise one (+39.5 kcal/mol) |

An earlier pass of this study reported overall barriers of 51.70 and 151.29 kcal/mol from these NEB climbing images. Those numbers came from climbing images that never converged and have been **superseded** by the converged-saddle numbers in §5.

---

## 8. Limits of the extrapolation to experimental selectivity or yields

1. **The margin is modest.** 2.7–3.5 kcal/mol depending on the thermochemical treatment (electronic / quasi-harmonic / RRHO). The sign is consistent across all three, but the margin is of the same order as the method-dependent spread, so it should be read as a consistent ordering rather than a large factor.
2. **Single-reference theory where it matters most.** The imine converged intersection has a triplet 48.94 kcal/mol below its singlet reference (⟨S²⟩ = 2.086). The reported imine barrier is therefore a single-determinant estimate of a biradicaloid region; a CASSCF/CASPT2 or spin-flip treatment could move it in either direction. The bicyclic intersection is much less multireference (triplet +27.26 kcal/mol).
3. **The bicyclic saddle now has a converged IRC, but the product-side connection is indirect.** The backward branch converges onto a *first-bond intermediate* rather than the product, so the product side is established by (i) the unconstrained relaxation of that intermediate, which reaches the bicyclic product (agreement 0.0011 Å in the reaction centre, 0.00044 kcal/mol in energy, the only difference being the handedness of the three cage stereocentres — the two structures are the enantiomers of the racemic product) and (ii) the strictly monotone second-bond scan. The product-side branch is therefore **not** itself an IRC path from the saddle to the product minimum; the imine saddle likewise has a completed IRC only in the forward direction, its backward branch descending monotonically to the iteration cap without reaching a minimum.
4. **Level of theory.** ωB97X-D3BJ/def2-SVP with a continuum model of toluene: no explicit solvent, a double-zeta basis, no multireference treatment. Several kcal/mol of systematic error in the *absolute* barriers is plausible; the comparison is more robust than either absolute number.
5. **Incomplete sampling.** One folded conformer and one saddle per channel were examined. Alternative reactive conformers, the endo/exo arrangements of the bicyclic product and the E/Z variants of the imine were not computed, so a lower saddle for either family cannot be formally excluded.
6. **No stereochemistry predicted.** The supplied product families carry no stereochemical descriptors; the computed products are single isomers of unspecified configuration, so no diastereomeric selectivity is claimed.
7. **Rate ratios are formal.** They assume a common pre-exponential factor and that the computed saddles are rate-determining. They are *not* a selectivity or a yield.
8. **No experimental anchor.** Because no identity-matched product preference, yield or rate was supplied, nothing was fitted and no experimental number substitutes for the comparison. The result is a calculation-based prediction of which family is kinetically favoured.

---

## 9. Where the evidence lives

**Report:** `report/results.json` (machine-readable result set) and `report/report.md` (this file).

**Analysis programs** (`code/`): `compute_overall_barriers_v2.py`, `analyze_saddle_geometry_and_irc.py`, `analyze_bonding_evidence_v2.py`, `analyze_triplet_state_evidence.py`, `analyze_bicyclic_partial_irc.py`, `analyze_bicyclic_irc_converged.py`, `analyze_bicyclic_full_irc.py`, `analyze_endpoint_imaginary_mode.py`, `analyze_bicyclic_route_connectivity.py`, `analyze_bicyclic_endpoint_chirality.py`, `final_cross_check.py` — all executed as managed programmable jobs in runtime `core` with `JobContext`.

**Key managed-job outputs**

| content | path |
|---|---|
| barrier arithmetic (all reported numbers) | `outputs/execution_jobs/job_2e325e99b01b44d1bd0d4045d856ca1d/outputs/overall_barrier_arithmetic.json` |
| barrier summary table | `outputs/execution_jobs/job_2e325e99b01b44d1bd0d4045d856ca1d/outputs/overall_barrier_summary_csv.csv` |
| saddle / IRC geometry and torsions | `outputs/execution_jobs/job_1634ce27627b491abc1914f94e218040/outputs/saddle_geometry_and_irc_endpoints.json`, `…/saddle_geometry_csv.csv` |
| Mayer bond orders and charges | `outputs/execution_jobs/job_6ee376ff049e48c09d0ef9eeb29e91bf/outputs/bonding_evidence_v2.json`, `…/mayer_bond_orders_v2.csv`, `…/atomic_charges_v2.csv` |
| open-shell comparison | `outputs/execution_jobs/job_32a5fc05be344f70b4de3b59134aa750/outputs/triplet_state_evidence.json`, `…/triplet_state_comparison_csv.csv` |
| independent verification of every headline number | `outputs/execution_jobs/job_42c20e9195be4cd7a74618b8d785d449/outputs/final_cross_check.json`, `…/final_cross_check_csv.csv` |
| partial forward IRC of the bicyclic saddle (aborted run, 24 frames) | `outputs/execution_jobs/job_9f8d729e54404166991280d17d5723e5/outputs/bicyclic_partial_irc.json`, `…/bicyclic_partial_irc_csv.csv` |
| **converged backward IRC of the bicyclic saddle** | `outputs/execution_jobs/job_6ca5fc189ee546a2b47484862532dcf2/outputs/bicyclic_irc_converged.json`, `…/bicyclic_irc_converged_csv.csv` |
| **both-direction IRC of the bicyclic saddle** | `outputs/execution_jobs/job_2d3a1736a90b44ab9123de83b73c3f13/outputs/bicyclic_full_irc.json`, `…/bicyclic_full_irc_csv.csv` |
| **imaginary-mode bond-length response (endpoint and saddle)** | `outputs/execution_jobs/job_510d7ffe5b9d4a0daddd5f441b065106/outputs/endpoint_imaginary_mode.json`, `…/endpoint_imaginary_mode_csv.csv` |
| **full connectivity chain saddle → endpoint → product** | `outputs/execution_jobs/job_75198fb3084f4ac4bcb3b3acf85e00d7/outputs/bicyclic_route_connectivity.json`, `…/bicyclic_route_connectivity_csv.csv` |
| **endpoint-vs-product geometric and stereochemical comparison** | `outputs/execution_jobs/job_8bd8c309f515460db0c93586062250e8/outputs/bicyclic_endpoint_chirality.json`, `…/bicyclic_endpoint_chirality_csv.csv` |

**Verification of the reported numbers.** A separate managed program (`code/final_cross_check.py`, job `job_42c20e9195be4cd7a74618b8d785d449`) recomputes all eleven headline quantities in `report/results.json` directly from the six primary GoodVibes `result.json` files, the two converged-saddle ORCA logs and the second-bond ORCA scan log, and compares them with the submitted values to a 10⁻⁶ relative tolerance; the program exits with a non-zero status if any value disagrees, so a failed check cannot pass silently. **All eleven agree** (largest absolute difference 6.5 × 10⁻⁶ kcal/mol, on the second-bond descent), and the second-bond scan is confirmed strictly monotone. The verification was **rerun against the final, extended result set** (job `job_c4b179c021364091b5889ae9cf7ba79d`) after the bicyclic connectivity records, results, limitation, key-step validation, methods and research log were added: all eleven quantities still agree and the second-bond profile is still strictly monotone, so none of the reported numbers changed. The verification is recorded in `report/results.json` → `records[rec_final_cross_check]` and `results[res_verified_report_numbers]`.

**Geometries** (`outputs/`): `geometry_substrate_optimized.xyz`, `geometry_folded_dft_optimized.xyz`, `geometry_imine_ts_optts.xyz`, `geometry_bicyclic_ts_optts.xyz`, `geometry_imine_optimized.xyz`, `geometry_bicyclic_optimized.xyz`, `geometry_bicyclic_from_irc_endpoint.xyz` (the bicyclic product reached by relaxing the backward-IRC endpoint; the enantiomer of `geometry_bicyclic_optimized.xyz`), `geometry_imine_scan_max.xyz`, `geometry_bicyclic_scan1d_folded_max.xyz`, `geometry_bicyclic_ci_current.xyz`, `geometry_imine_ci_im5.xyz`.

**Native calculation inputs and outputs** (retained under `outputs/execution_jobs/<job_id>/`): the ORCA input decks (`input.inp`), stdout logs (`stdout.log`), Hessians (`input.hess`), IRC trajectories (`input_IRC_F_trj.xyz`, `input_IRC_B_trj.xyz`), the GoodVibes `result.json` and `GoodVibes_output.dat`, and the `calculate_bond_orders` ORCA outputs (`outputs/calculate_bond_orders/orca/*/job.out`) for every job listed in §2.

**Failed / abandoned attempts**, retained rather than hidden: the cancelled imine OptTS from the 1-D scan maximum (`job_4f5bf2fe…`), the cancelled bicyclic NEB restart (`job_14a3d2bc…`), the two non-converged NEB runs, the aborted bicyclic Freq+IRC run (`job_4ee2416f719b47dd8eff642fd6606c9e`, ORCA "error termination in SCF gradient" during the forward IRC — its partial trajectory is reported in §4.1, and its failure was worked around by the IRC chain of §2 step 7, which reads the Hessian of the independent frequency job instead of recomputing it), eight `invalid_request` Action submissions, four failed conformer-ranking jobs, two ORCA constraint-syntax probes, and one GoodVibes run on a still-running ORCA log. Details in `report/results.json` → `records[rec_failed_and_cancelled]`.
