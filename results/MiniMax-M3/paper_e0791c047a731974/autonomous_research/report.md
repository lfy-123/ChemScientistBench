# Molecular electronic evidence for the IR780 / Cy1 / Cy2 sensitization contrast and their triplet-energy compatibility with rubrene

**Paper id:** `paper_e0791c047a731974`
**Research question:** *What molecular electronic evidence explains the sensitization contrast of IR780, Cy1 and Cy2, and what does it establish about their triplet-energy compatibility with rubrene?*
**Submission record:** `report/results.json` (machine-readable companion to this report; both files describe the same results, values and limitations)

---

## 1. Direct answer

**The contrast is not an energy-gap effect.** All three sensitizers share one dominant HOMO→LUMO polymethine S1 and almost the same vertical S1–T1 separation at their own S0 minima, and the highest-yield sensitizer (Cy2, 23 %) has the *smallest* gap while the lowest-yield one (IR780, 7 %) has the largest. **What differs is whether the heavy atom is part of the excited state**: in the repaired ring-closed Cy2 selenopyrylium cation the two selenium atoms carry 0.1821 (S0 geometry) / 0.1990 (relaxed T1) combined Mulliken spin, i.e. 7.7 % of the total |spin|, against 0.0018 for Cy1's two pendant iodines (0.06 %) and 0.0010 for IR780's chlorine (0.03 %) — even though Cy1 carries *two* iodines and IR780 carries *none*.

**Triplet-energy compatibility with rubrene, under matched definitions (wB97X-D3/def2-SVP/CPCM(chloroform), UKS relaxed minima, electronic energies only):**

| Quantity | IR780 | Cy1 | Cy2 | rubrene |
|---|---|---|---|---|
| Electronic adiabatic T1 gap (eV) | **0.9341** | **1.0000** | **1.0790** | **1.0498** |
| Signed donor−rubrene margin ΔE_T (eV) | **−0.1157** | **−0.0498** | **+0.0292** | — |
| Margin range over 8 matched conventions (eV) | −0.359 … −0.027 (0/8 positive) | −0.396 … +0.028 (1/8 positive) | −0.315 … +0.047 (3/8 positive) | — |
| Verdict | **resolved**: energetically incompatible | **conditionally compatible only** | **conditionally compatible only** | acceptor reference |

Only IR780's margin is *resolved*: it is negative in all eight matched conventions, so IR780's triplet lies below rubrene's and triplet transfer to rubrene is endergonic. Cy1 and Cy2 both **change sign** across the conventions, so they establish only *near-degeneracy* with the rubrene triplet — not a resolved compatibility, and certainly not a resolved energetic advantage.

**Two corrections are essential to this answer.** (i) The spin-orbit evidence does **not** order the intersystem-crossing channels in the same way as the triplet yields: the T1–S0 element is 2.82 cm⁻¹ (IR780) > 1.31 cm⁻¹ (Cy2) > 0.49 cm⁻¹ (Cy1), so IR780 carries the largest coupling in the channels that actually carry ISC while having the lowest yield; the Cy2 maximum of 81.8 cm⁻¹ is a **T2–S5** element, not an ISC channel. (ii) The first Cy2 protocol started from a structure whose selenopyrylium ring was already open; every quantity derived from that dissociated cation (adiabatic gap 1.5425 eV, margin +0.4927 eV, largest SOC element 728.26 cm⁻¹, ground-state SOC stabilisation −24.15 cm⁻¹, Se spin 0.5859) describes a structure **4.056 eV** above the repaired cation and **is withdrawn**.

**What this does not establish:** no intersystem-crossing rate, triplet-transfer rate or upconversion efficiency was computed, and the electronic evidence does not by itself establish the observed 7 % / 9 % / 23 % triplet yields or the ~557 nm emission.

---

## 2. Action sequence, software backend, chemistry model and key parameters

### 2.1 Managed execution

All scientific work was performed as **observable managed jobs** of the Chemistry MCP toolbox; no unmanaged interpreter was used for any numerical fitting, statistics, parsing or plotting.

| Layer | Mechanism | Used for |
|---|---|---|
| Native software | `submit_native_job` (software_id `orca`, `xtb`) with explicitly authored ORCA/xTB decks staged into each job directory | every quantum-chemical calculation |
| Programmable analysis | `submit_analysis_program`, runtime `core` (`JobContext`), program authored under `code/`, declared named inputs and outputs | structure building, log parsing, cross-consistency analysis, submission-record assembly |
| Action layer | `execute_action` / `submit_action_batch_async` with explicit `backend_id` | inspected for capability, but not needed once the native deck route was chosen (ORCA 6.1.1 needs deck-level control for `DOSOC`, `followiroot` and ECP handling) |

**Chain of managed jobs** (all identifiers are real job ids under `outputs/execution_jobs/<job_id>/`):

1. **Stage A — structures.** `code/build_structures.py` rebuilt each atom-indexed identity graph with explicit hydrogens, verified atom count, element per atom id and the full bond list against `data/*_identity.json` (0 graph problems), embedded the mapped SMILES with stereochemistry preserved (ETKDGv3, `enforceChirality=True`, seeds 20261209/20261207/20261211, UFF ranking) and re-verified every E/Z bond on the embedded geometry (`stereo_all_match = true`; 3, 3, 4 and 0 stereo bonds for IR780, Cy1, Cy2 and rubrene).
2. **Stage B — pre-optimisation.** GFN2-xTB 6.7.1 (`--gfn 2 --opt --chrg 1 --uhf 0 --alpb chloroform --acc 1.0 --iterations 500`; rubrene `--chrg 0`) removed embedding strain.
3. **Stage C — DFT.** ORCA 6.1.1: S0 minimisations, UKS T1 minimisations, spin-adapted TD-DFT ES-optimisations, vertical TD-DFT at the S0 minima, B3LYP-D3BJ and WB97M-D3BJ repeats, def2-TZVP single points, DOSOC spin-orbit runs and all-electron SOC repeats with the legacy Ahrlichs basis sets.
4. **Stage D/E — geometry repair (see §6).** `code/rebuild_cy2_ringclosed.py` rebuilt the ring-closed Cy2 cation; the whole Cy2 block was recomputed on it.
5. **Stage F — analysis.** `code/analyze_states_v2.py` parsed 80 native ORCA logs into `analysis.json` plus 25 CSV tables (job `job_600886780fad4fdf922a20f301626e1a`, submission key `analyze-states-v15`, `missing_inputs == []`).
6. **Stage G — submission record.** `code/build_results_v2.py` (this run's job) assembles `report/results.json` from a staged, digest-verified bundle of every artefact it hashes.

### 2.2 Chemistry model and parameters

| Item | Setting |
|---|---|
| Electronic-structure code | ORCA 6.1.1 (native software layer) |
| Pre-optimisation | xtb 6.7.1, GFN2-xTB, ALPB chloroform |
| Primary functional / basis | wB97X-D3 (D3, zero damping) / def2-SVP; sensitivity: def2-TZVP, B3LYP-D3BJ, WB97M-D3BJ |
| Solvent | implicit CPCM chloroform (ε = 4.8030, n = 1.4459) for **every** reported energy |
| Basis / auxiliary | RIJCOSX with def2/J |
| Excited states | TD-DFT with CIS/TDA, `nroots 5`, `triplets true`, `irootlist 1`, `trootlist 1,2`; `DoNTO true`, `NTOStates 5`, `upop true` |
| Adiabatic relaxation | `Opt`, `%geom MaxIter 200`, `Trust 0.15`; UKS triplet (`* xyzfile <q> 3`), or spin-adapted ES-optimisation (`iroot 1`, `irootmult triplet`, `followiroot true`) |
| Spin-orbit | ORCA `DOSOC TRUE` quasi-degenerate perturbation module; all-electron heavy atoms via the legacy Ahrlichs `old-SVP`/`old-TZVP` (H–I) sets; def2-TZVP for selenium |
| Spin populations | `UNO` on the UKS triplet density; atomic spin populations sum to 2.0000000 in every reported calculation |
| SCF / resources | `TightSCF`, `%scf MaxIter 300`, `%pal nprocs 2–8`, `%maxcore 1500–3000`; max 2 CPU cores and 8 GiB in the final closeout job |
| **Temperature** | **no temperature was used or is applicable**: every reported number is a 0 K electronic energy of a single relaxed conformer. No thermal, entropic, zero-point or vibrational-averaging correction was applied, and no finite-temperature sampling was performed. |
| Energy reference | all gaps referenced to the electronic S0 energy **of the same molecule at the same geometry**, and for the adiabatic gaps to the electronic S0 energy at that molecule's **own** relaxed S0 minimum |

### 2.3 Molecular identity, geometry, charge and state per result

| Molecule | Formula | Charge | S0 state | T1 state | Primary geometry |
|---|---|---|---|---|---|
| IR780 | C36H44ClN2+ | +1 | singlet, closed shell | triplet, multiplicity 3 | repaired/relaxed S0 and T1 minima (ring-irrelevant; no closure defect) |
| Cy1 | C34H38ClI2N2+ | +1 | singlet, closed shell | triplet, multiplicity 3 | relaxed S0 and T1 minima |
| Cy2 | C27H29N2O2Se2+ | +1 | singlet, closed shell | triplet, multiplicity 3 | **ring-closed** selenopyrylium cation (Se34–C12–C13–N21–C18 ring intact) |
| rubrene | C42H28 | 0 | singlet, closed shell | triplet, multiplicity 3 | relaxed S0 and T1 minima |

All four are complete molecules **without counterions**, exactly as the identity files specify. Counterions, aggregation, concentration effects, quenching and intermolecular coupling are **not** represented; these are isolated-molecule calculations in a continuum, not models of the 10 μM sensitizer / 1.5 mM rubrene argon-saturated chloroform mixtures.

---

## 3. Results

### 3.1 Required result 1 — state-resolved vertical energy diagram at each S0 minimum

Vertical (Franck–Condon) excitation energies from TD-DFT at the molecule's own relaxed S0 minimum, referenced to the electronic S0 energy at that same geometry. These are **not** relaxed triplet gaps and **not** zero-point/thermal-corrected.

**wB97X-D3/def2-SVP/CPCM(chloroform), eV:**

| Molecule | S1 | T1 | T2 | S1−T1 | T2−S1 | Character of S1 / T1 / T2 (dominant CIS transition, amplitude) |
|---|---|---|---|---|---|---|
| IR780 | 2.116 | 1.142 | 2.463 | 0.974 | 0.347 | 144a→145a (0.909) / 144a→145a (0.885) / 143a→145a (0.505) |
| Cy1 | 2.107 | 1.105 | 2.509 | 1.002 | 0.402 | 160a→161a (0.915) / 160a→161a (0.917) / 159a→161a (0.401) |
| Cy2 | 2.032 | 1.186 | 2.448 | 0.846 | 0.416 | 143a→144a (0.914) / 143a→144a (0.910) / 142a→144a (0.405) |
| rubrene | 2.913 | 1.501 | 2.727 | 1.412 | −0.186 | 139a→140a (0.943) / 139a→140a (0.895) / 137a→140a (0.338) |

**def2-TZVP at the same geometries, eV:** IR780 2.091 / 1.139 / 2.456 (S1−T1 = 0.952); Cy1 2.083 / 1.105 / 2.500 (0.978); Cy2 2.016 / 1.196 / 2.434 (0.820); rubrene 2.840 / 1.495 / 2.716 (1.345).

**Identification of the states.** For every molecule, S1 and T1 are the *same* singly-excited polymethine HOMO→LUMO configuration (S1 and T1 share the dominant transition for IR780, Cy1 and Cy2); T2 is a second π→π* configuration (one orbital lower in the HOMO manifold: 143a→145a, 159a→161a, 142a→144a for IR780/Cy1/Cy2) at ≈0.35–0.42 eV above S1 in the three sensitizers. In rubrene, whose T1 lies *below* its S1 (S1−T1 = +1.412 eV and T2−S1 = −0.186 eV), the ordering is S1 < T2 < T1 in excitation energy — a different state ordering than in any sensitizer. NTO occupations of S1 are 0.930 / 0.922 / 0.924 / 0.947 for IR780 / Cy1 / Cy2 / rubrene, confirming a single dominant transition in each case.

**Distinction from experimental absorption maxima.** The computed S1 energies (2.03–2.91 eV, i.e. 586 / 588 / 610 nm for IR780 / Cy1 / Cy2 and 426 nm for rubrene) do **not** reproduce the experimental absorption maxima of these polymethines, which lie at longer wavelength. The inference below therefore uses **only** the state orderings and the state *separations*, never the absolute S1 energy.

**Uncertainty (basis-set sensitivity).** The def2-SVP → def2-TZVP shift of each quantity: IR780 S1 0.025 eV, T1 0.003 eV, T2 0.007 eV, S1−T1 0.022 eV; Cy1 0.024 / 0.000 / 0.009 / 0.024 eV; Cy2 0.016 / 0.010 / 0.014 / 0.026 eV; rubrene 0.073 / 0.006 / 0.011 / 0.067 eV.

### 3.2 Required result 2 — electronic adiabatic T1 gap

Definition: **E_T(X) = E(T1 at X's own relaxed T1 minimum) − E(X's own relaxed S0 minimum)**, both *electronic* energies in the same treatment (wB97X-D3/def2-SVP/CPCM(chloroform), UKS multiplicity-3 triplet reference). **No zero-point or thermal correction is applied**; this is reported separately from §3.1 and from any vibrational correction.

| Molecule | E(S0) / Eh | E(T1) / Eh | gap / Eh | **gap / eV** | def2-TZVP SP / eV | ES-optimised / eV |
|---|---|---|---|---|---|---|
| IR780 | −1966.2982841559 | −1966.2639570233 | 0.0343271327 | **0.9341** | 0.9399 | 1.0256 |
| Cy1 | −2482.0944961328 | −2482.0577461935 | 0.0367499393 | **1.0000** | 1.0022 | 1.0804 |
| Cy2 | −6107.4469396895 | −6107.4072872986 | 0.0396523909 | **1.0790** | 1.0915 | 1.1170 |
| rubrene | −1615.7804062198 | −1615.7418275873 | 0.0385786326 | **1.0498** | 1.0672 | 1.1571 |

All four UKS minimisations converged; the sum of atomic spin populations is 2.0000000 in every relaxed T1 calculation and ⟨S²⟩ is 2.027–2.028, i.e. the expected small spin contamination of an unrestricted reference. All four **spin-adapted ES-optimisations converged as well** (including the repaired ring-closed Cy2 cation, job `job_80cbc6f6bbef42eca07f8468594a3368`). Spin-adapted minus unrestricted at the same T1 geometry: +0.087 eV (IR780), +0.077 eV (Cy1), +0.050 eV (Cy2), +0.109 eV (rubrene).

**Convention range** (not a statistical error bound): 0.9341–1.0256 eV (IR780), 1.0000–1.0804 eV (Cy1), 1.0522–1.1307 eV (Cy2), 1.0053–1.1622 eV (rubrene) across the six matched adiabatic conventions.

### 3.3 Required result 3 — the molecular explanation of the contrast, and its reach

**(a) Gap suppression is rejected.** The three vertical S1–T1 separations differ by at most 0.16 eV (0.974 / 1.002 / 0.846 eV) while the reported yields differ by a factor of 3.3, and the ordering is *inverted*: the highest-yield sensitizer has the smallest gap, the lowest-yield one the largest. The vertical diagram therefore cannot order the three sensitizers.

**(b) Atomic identity is not enough; participation is what differs.** Mulliken spin populations (dimensionless, sum = 2.0) on the relaxed T1 minima:

| Molecule | heavy atom | spin on atom | combined | % of total \|spin\| |
|---|---|---|---|---|
| Cy2 (ring-closed) | Se34 (formally +1 ring atom) | 0.11203 | 0.1990 (with Se35: 0.08692) | **7.7 %** (Se34 alone 4.3 %) |
| Cy1 | I59 / I60 (pendant on aromatic C) | 0.000987 / 0.000804 | 0.0018 | **0.06 %** |
| IR780 | Cl7 | 0.000956 | 0.0010 | **0.03 %** |

Cy1 carries **two iodines** and IR780 **none**, yet their heavy atoms carry two to three orders of magnitude less triplet spin than the two selenium atoms of Cy2. The discriminator is therefore **whether the heavy atom is part of the excited state**, not which heavy atom is present. (For orientation, the two nitrogens of each sensitizer carry 0.14–0.20 each at the relaxed T1, i.e. 5.4–7.1 % of the total |spin| each, so the polyaza-polymethine backbone carries most of the triplet spin in every case; what separates the sensitizers is the *heavy* atom's share — 7.7 % combined for the two Se atoms of Cy2 against 0.06 % for the two I of Cy1 and 0.03 % for the Cl of IR780.)

**(c) The spin-orbit response follows the participation ordering — but only for the ground-state stabilisation and the maximum element, not for the ISC channels.** ORCA `DOSOC` matrix elements ⟨T|H_SO|S⟩, all-electron heavy atoms:

| Quantity | IR780 | Cy1 | Cy2 (ring-closed) |
|---|---|---|---|
| largest element (double-zeta) | 8.89 cm⁻¹ (T2–S5) | 1.85 cm⁻¹ (T5–S0) | **81.76 cm⁻¹ (T2–S5)** |
| largest element (triple-zeta) | (identical) | 78.99 cm⁻¹ (T5–S5) | **85.96 cm⁻¹ (T2–S4)** |
| ground-state SOC stabilisation | −0.002 cm⁻¹ | −0.0003 cm⁻¹ | **−0.0116 cm⁻¹** (both bases) |
| **T1–S0 element** | **2.82** | 0.49 | **1.31** (1.26 at TZVP) |
| **T1–S1 element** | **0.55** | 0.06 | **0.12** |

The ordering of the *maximum* elements and of the ground-state stabilisation is Se ≫ Cl > I, exactly the participation ordering. But the **channels that actually carry intersystem crossing order IR780 > Cy2 > Cy1** — IR780 has the largest T1–S0 and T1–S1 elements while having the *lowest* triplet yield. The spin-orbit evidence therefore supports the participation story only for the ground-state stabilisation and the overall maximum; it does **not** order the ISC channels and does **not** reproduce the yield ordering.

**Reach of each relationship (what each does and does not establish):**

| Relationship | Established | Not established |
|---|---|---|
| Vertical S1–T1 gap vs. yield | the gap does **not** discriminate the three sensitizers | any energetic gap-suppression mechanism; the gap does not explain the contrast |
| Heavy-atom participation vs. yield | selenium in Cy2 participates in the triplet an order of magnitude more strongly than iodine in Cy1 or chlorine in IR780, and this is the only heavy-element difference that separates the sensitizers | that participation *causes* the 23 % / 9 % / 7 % yields — no ISC rate was computed |
| SOC maximum vs. participation | the Se-containing cation has the largest maximum element and the largest ground-state SOC stabilisation | that the ISC channels are ordered the same way (they are not); that any matrix element is a rate |
| Margin vs. transfer energetics | IR780 is energetically incompatible with triplet transfer to rubrene (8/8 conventions) | a transfer rate, a transfer efficiency, or the solution mechanism |

### 3.4 Required result 4 — signed donor−rubrene adiabatic triplet margin

**Expression (stoichiometry-free energy difference, matched definitions):**

```
ΔE_T(sensitizer)  =  E_T(sensitizer)  −  E_T(rubrene)

E_T(X) = E(T1 at X's own relaxed T1 minimum) − E(X's own relaxed S0 minimum)
```

All four energies are **electronic** energies of **their own molecule** in the same treatment (wB97X-D3/def2-SVP/CPCM(chloroform), UKS triplet). Absolute total energies of different molecules are never subtracted; only the two *within-molecule* gaps are. Sign convention: **ΔE_T > 0** ⇒ the donor triplet lies *above* rubrene's, so transfer is exergonic; **ΔE_T < 0** ⇒ the donor triplet lies *below* rubrene's, so transfer is endergonic.

**Arithmetic (primary convention, eV):**

```
IR780 :   0.934089 − 1.049778 = −0.115689
Cy1   :   1.000017 − 1.049778 = −0.049761
Cy2   :   1.078997 − 1.049778 = +0.029218
```

**The three margins compared, over eight matched conventions** (four adiabatic relaxation protocols, the spin-adapted TD-DFT protocol at the UKS T1 geometry, def2-TZVP single points, and two vertical conventions):

| Convention | IR780 | Cy1 | Cy2 |
|---|---|---|---|
| wB97X-D3/def2-SVP, UKS T1 (primary) | −0.1157 | −0.0498 | **+0.0292** |
| wB97X-D3/def2-SVP, spin-adapted TD-DFT ES-opt T1 | −0.1315 | −0.0766 | −0.0401 |
| B3LYP-D3BJ/def2-SVP, UKS T1 | **−0.0270** | **+0.0281** | **+0.0469** |
| WB97M-D3BJ/def2-SVP, UKS T1 | −0.1663 | −0.1102 | −0.0316 |
| wB97X-D3/def2-SVP, spin-adapted TD-DFT T1 at the UKS T1 geometry | −0.1379 | −0.0825 | −0.0304 |
| wB97X-D3/def2-TZVP, UKS T1 at the def2-SVP minima | −0.1272 | −0.0649 | +0.0243 |
| vertical TD-DFT, def2-SVP | −0.3590 | −0.3960 | −0.3150 |
| vertical TD-DFT, def2-TZVP | −0.3560 | −0.3900 | −0.2990 |
| **range / sign count** | **−0.359 … −0.027, 0/8 positive** | **−0.396 … +0.028, 1/8 positive** | **−0.315 … +0.047, 3/8 positive** |

**Sensitivity to the energy convention.** The convention matters as much as the method: switching from the primary UKS relaxation to B3LYP-D3BJ flips the sign of the Cy1 margin and nearly doubles the Cy2 margin; switching to WB97M-D3BJ flips the Cy2 margin back to negative; switching to the vertical conventions inflates all three margins by ~0.25–0.35 eV (because a vertical excitation energy at the S0 minimum is not a relaxed gap) and makes all three look incompatible. The margins are therefore **not** convention-independent for Cy1 and Cy2.

**The donor and acceptor errors do not cancel.** Each margin is a difference of two *independently computed* gaps (one per molecule). A systematic error in the sensitizer's gap and one in rubrene's gap have independent signs and magnitudes; the quoted range is a **convention range, not a total error bound**. No coupled-cluster or multireference benchmark of the adiabatic gaps was computed for any molecule, so the absolute gap values carry an untested method error that the convention range does not cover.

**Which margins are resolved, which only conditionally compatible:**

* **IR780 — resolved.** Negative in all eight conventions (−0.359 to −0.027 eV). Its triplet lies below rubrene's by at least 0.027 eV in every treatment tried, so triplet transfer IR780 → rubrene is energetically unfavourable in all of them. This is the one firm energetic statement of the study.
* **Cy1 — conditionally compatible only.** Seven of eight conventions negative, one positive (+0.0281 eV under B3LYP-D3BJ); range −0.396 … +0.028 eV. The margin changes sign, so it is **not resolved**; the best reading is "Cy1's triplet is close to rubrene's and the sign is not determined by this treatment".
* **Cy2 — conditionally compatible only.** Three of eight conventions positive, five negative; range −0.315 … +0.047 eV; the four relaxation protocols alone give +0.0292, −0.0401, +0.0469 and −0.0316 eV. The Cy2 triplet (1.0790 eV) and the rubrene triplet (1.0498 eV) are **near-degenerate within the accuracy of this treatment** — neither resolved as favourable nor resolved as unfavourable.

**What the comparison can establish about transfer in solution.** It establishes the *relative position of two computed triplet levels* under matched definitions. It establishes that IR780 is energetically incompatible with rubrene triplet uptake while Cy1 and Cy2 are, at best, conditionally compatible. It does **not** establish a transfer rate, a transfer efficiency, a spin-selection-rule verdict, a concentration effect, or the mechanism of the ~557 nm emission; and because the three sensitizers are not an atom-substitution series (Cy1 and Cy2 differ in the whole molecular framework), the margin comparison cannot be transferred from one sensitizer to another as if they were analogues.

---

## 4. Important intermediate tool results

* **Structure audit (Stage A).** Graph atom count, element per atom id and the full bond list matched all four identity files (0 graph problems); `stereo_all_match = true` for all four embedded geometries.
* **Convergence.** All four S0 minimisations, all four UKS T1 minimisations, all four spin-adapted ES-optimisations, all 16 additional functional-sensitivity minimisations (8 S0 + 8 T1) and all 8 def2-TZVP single points converged.
* **Spin bookkeeping.** Atomic spin populations sum to 2.0000000 in all eight UKS single points; ⟨S²⟩ = 2.027–2.028 at the relaxed T1 minima (2.007–2.160 across all reported triplet calculations).
* **Spin-orbit applicability pilots.** CH3Cl (all-electron Cl) |T1–S1| = 243.1 cm⁻¹; (CH3)2Se (all-electron Se) |T1–S2| = 786.5 cm⁻¹; all-electron CH3I with `old-SVP` |T1–S1| = 1549.1 cm⁻¹ with a ground-state SOC stabilisation of −90.9 cm⁻¹ — the implementation reproduces a strong iodine response. The negative controls failed exactly as documented: CH3I/def2-SVP aborts with *"Spin-orbit coupling not yet implemented with ECPs"*; cc-pVTZ and ZORA-def2-TZVP have no basis functions for iodine in this installation.
* **Ring-closure audit.** Every Cy2 structure was classified ring-closed or ring-open (`cy2_ring_closure_audit.csv`). The ring-closed cation has Se34–C12 = 1.880 Å, C18–Se34 = 1.883 Å and Se34–C13 = 2.713 Å (the Se34–C13 contact is a genuine non-bonded separation); the withdrawn ring-open cation has C18–Se34 = 3.907 Å at S0 and 3.421 Å at T1.
* **Parser completeness.** The final analysis run parsed all 80 declared ORCA logs with `missing_inputs == []` and wrote 25 result tables plus `analysis.json`.
* **Resource accounting.** 151 managed jobs were started (125 success, 25 failed, 1 cancelled); total reported wall time 540 883.3 s and 891.37 allocated core-hours, summed from the per-job `status.json` records.

---

## 5. Paths to the relevant output files

All paths are workspace-relative and are preserved in place; nothing was duplicated into a submission-only directory.

**Inputs (public):** `data/problem_context.json`, `data/IR780_identity.json`, `data/Cy1_identity.json`, `data/Cy2_identity.json`, `data/rubrene_identity.json`.

**Analysis code:** `code/build_structures.py` (Stage A), `code/rebuild_cy2_ringclosed.py` (Cy2 repair), `code/analyze_states_v2.py` (Stage F, final analysis), `code/build_results_v2.py` (Stage G, submission-record assembly), `code/extract_artifact_paths.py` (artefact inventory).

**Structures:** `code/orca/ir780_s0.xyz`, `code/orca/ir780_t1.xyz`, `code/orca/cy1_s0.xyz`, `code/orca/cy1_t1.xyz`, `code/orca/cy2_rc_s0.xyz`, `code/orca/cy2_rc_t1.xyz`, `code/orca/cy2_rc_xtbtmpl.xyz`, `code/orca/rubrene_s0.xyz`, `code/orca/rubrene_t1.xyz`; embedded and xTB-pre-optimised forms in `outputs/structures/` and `outputs/structures/xtb_opt/`.

**Native decks (exact inputs):** `code/orca/vert_tddf_{ir780,cy1,rc_s0_cy2,rubrene}.inp`, `code/orca/vert_tddf_tzvp_*.inp`, `code/orca/opt_s0_v2_*.inp` and `code/orca/opt_s0_rc_cy2.inp`, `code/orca/opt_t1_{ir780,cy1,rc_cy2,rubrene}_uks.inp`, `code/orca/opt_t1_{ir780,cy1,td_rc_cy2,rubrene}_td.inp`, `code/orca/opt_s0_b3lyp_*.inp`, `code/orca/opt_t1_b3lyp_*.inp`, `code/orca/opt_s0_wb97m_*.inp`, `code/orca/opt_t1_wb97m_*.inp`, `code/orca/sp_tzvp_*.inp`, `code/orca/sp_t1geom_*.inp`, `code/orca/soc_*.inp` (including `soc_ae_svp_rc_s0_cy2.inp`, `soc_ae_svp_cy1.inp`, `soc_ae_tzvp_cy1.inp`, `soc_tzvp_rc_s0_cy2.inp`).

**Native outputs (ORCA stdout logs, one per job):** under `outputs/execution_jobs/<job_id>/stdout.log`, e.g. vertical SVP `job_663aadb2488e47bd8cde3af848747bc3` (IR780), `job_f19f41822d3f416e9acbe0a3e676cfbc` (Cy1), `job_3d5751f79f1f40539c732bcf4b772970` (Cy2), `job_1fd27e45902045e794c05c7b07a44a58` (rubrene); vertical TZVP `job_be81f79564ca4c26bb8cd32dce835d6a`, `job_61bd53b8424a4a8e810e842f2f2c5851`, `job_38d535209fd34ea8a84d429c233577b5`, `job_67165aa7b02a4aa2807d6d8832e9832c`; S0 minima `job_51fb7b802fb44cb28da5401590fbcaa9`, `job_ab805fd4ba3d440faa03ee91f4ad22f3`, `job_d321d8d55c404cfba80d4a6cc590c78c`, `job_14cb9833524447f7aeaadffc34903a66`; UKS T1 minima `job_fbe168cf20ac468db5d4c6698b65bf66`, `job_4caf4639d4bb4e86bbd0a58aee7bcbad`, `job_9adfa151d8a5451f81e900cc5d4f35d6`, `job_7c89b96cad834a3496140309a74270eb`; ES-optimised T1 `job_b6793a64a5fb4f19a4082e3e7e6f285f`, `job_c8b63ea0839a474baff372cf2e6685b7`, `job_80cbc6f6bbef42eca07f8468594a3368`, `job_b4b6708e4dd44d3891321e78fb5b855f`; all-electron SOC `job_96d6965e6a164c98b4bf7ee5880aacbb` (IR780), `job_75c497f580884199808432120ede5b74` (Cy1), `job_9fe937fd68ff43ea884ccf7140348650` (Cy2 ring-closed), `job_4416aeff8e2c40eb9d4affda59bded39` (Cy1 TZVP), `job_295a70d422c1402faa11c3617f31d980` (Cy2 TZVP); pilots `job_624c9a8716774896bb427473c3ee7050` (CH3Cl), `job_51a8999ab5164e8c83162cbebeef2625` ((CH3)2Se), `job_9716fed39f4b458ab4ef2107e5d3a1df` (CH3I); withdrawn ring-open Cy2 `job_6f23f48c8978455f81de8cc6e8c7fef5`, `job_1687040b419d484e80ca2cdc6cbdbd1c`, `job_6ce373e3940a4ed4a017678994f21264`.

**Analysis payload and tables** (job `job_600886780fad4fdf922a20f301626e1a`): `outputs/execution_jobs/job_600886780fad4fdf922a20f301626e1a/outputs/analysis/analysis.json` and `.../outputs/analysis/tables/` — `energy_diagram.csv`, `vertical_state_gaps.csv`, `state_excitation_characters.csv`, `s1_nto_summary.csv`, `computed_absorption_spectrum.csv`, `adiabatic_t1_gaps.csv`, `adiabatic_t1_gaps_tzvp.csv`, `t1_geometry_crosscheck.csv`, `donor_acceptance_margins.csv`, `donor_acceptance_margins_all_conventions.csv`, `donor_acceptance_margin_summary.csv`, `donor_acceptance_margin_detail.csv`, `donor_acceptance_margins_td_t1geom.csv`, `donor_acceptance_margins_tzvp.csv`, `margin_sensitivity.csv`, `vertical_margins.csv`, `element_participation.csv`, `heavy_atom_participation.csv`, `atom_spin_populations.csv`, `soc_summary.csv`, `soc_matrix_elements.csv`, `soc_state_energies.csv`, `cy2_ring_closure_audit.csv`, `cy2_ring_closure_soc_comparison.csv`, `cy2_legacy_ringopen_quantities.csv`. The superseded analysis payload of the withdrawn ring-open stage is kept at `outputs/execution_jobs/job_59d680ed24594e7d8364838cc441503c/outputs/analysis/analysis.json` so that the correction is auditable.

**Cy2 geometry audit:** `outputs/execution_jobs/job_ced0e5cdea7445dcabacb699e261a7e7/outputs/analysis/cy2_geometry_audit.json`.

**Submission record:** `report/results.json` (this report's companion), built by the managed job `job_3b52df5597ce4a24aa25f9f12f9e5087` (submission key `build-results-v2o`); the staged, digest-verified input bundle is `outputs/workspace_bundle.tar` with `outputs/workspace_bundle_manifest.json`. All 162 artifact digests recorded in `results.json` were re-verified against the workspace files after the final build.

---

## 6. Corrections, withdrawn results and failure handling

**The Cy2 ring-dissociation — the single most important correction.** The first embedded Cy2 structure placed the formally +1 Se34 inside its five-membered ring with an impossible Se34–C13 contact, and **every** DFT optimisation from it opened the ring. All quantities derived from that dissociated cation are withdrawn and are retained only in a dedicated table (`cy2_legacy_ringopen_quantities.csv`) so the correction is auditable:

| Withdrawn quantity (ring-open cation) | Value | Primary value (ring-closed cation) |
|---|---|---|
| electronic adiabatic T1 gap (wB97X-D3/def2-SVP) | 1.5425 eV | **1.0790 eV** |
| electronic adiabatic T1 gap (WB97M-D3BJ) | 1.6742 eV | 1.1307 eV |
| donor−rubrene margin (primary convention) | +0.4927 eV | **+0.0292 eV** (sign-unstable) |
| largest spin-orbit element | 728.26 cm⁻¹ (T2–S0) | 81.76 cm⁻¹ (T2–S5) |
| ground-state SOC stabilisation | −24.15 cm⁻¹ | −0.0116 cm⁻¹ |
| Se spin population | 0.5859 | 0.11203 (Se34 at T1) |
| S0 energy relative to the repaired cation | 4.056 eV above | reference |

The repair transferred relaxed Se/N ring internal coordinates onto the untouched C12/C13/N21/C18 frame; the rebuilt structure passes the bond-length and contact audit (0 flagged bonds, minimum non-bonded contact 2.179 Å) and an unconstrained GFN2-xTB/ALPB optimisation keeps the ring closed (Se–C 1.880/1.894 Å, Se34–C13 2.721 Å). The DFT S0 and T1 minimisations of the repaired cation both converged with the ring closed, and the ring-closure audit confirms which structures are closed and which are the withdrawn ones. IR780, Cy1 and rubrene were unaffected (their identity graphs contain no such closure defect).

**Other failed and replaced steps** (25 managed jobs ended with a non-zero exit code and one was cancelled; full list in `report/results.json` → `failure_report`; none of these numbers enters any conclusion):

* The first structure build failed on the RDKit parse of the mapped SMILES and was rerun successfully.
* The B3LYP-D3BJ minimisations failed with exit code 4 because the native wB97X-D3/B3LYP-D3BJ implementations in this ORCA build do not provide the third XC derivative needed for the excited-state gradient; they were rerun with the LibXC implementation of the same functional.
* Four spin-orbit pilot failures are themselves the applicability evidence (ECP refusal; no iodine basis in cc-pVTZ or ZORA-def2-TZVP; modern Ahrlichs SVP stops at Kr).
* One (CH3)2Se pilot failed on a mis-staged XYZ (8 atoms declared instead of 9); the corrected file succeeded.
* Three analysis-program runs failed on parser defects (a spin-orbit matrix-element regex IndexError, a regex that did not match the ORCA eigenvalue format, and an incorrect mapping of ORCA's continuous state numbering onto physical labels) and were replaced by successive corrected versions up to `analyze-states-v15`.
* The pilot Cy2 S0 optimisation was cancelled in favour of the full protocol.
* The first ORCA deck for the ring-closed B3LYP S0 minimisation used the keyword form `B3LYP-D3BJ`, which this ORCA build does not recognise, and was replaced by the working form `B3LYP` with `D3BJ` as a separate keyword.
* The ES-optimisation of the **ring-open** cation hit the `%geom MaxIter 200` limit (final gradient norm 0.0041 Eh/bohr). It belongs to the withdrawn structure and contributes no number. The corresponding **ring-closed** ES-optimisation **did** converge and is the one reported here.

---

## 7. Limitations and unresolved questions

**Model limitations**

1. All results are **isolated-molecule electronic energies in an implicit chloroform continuum**; they are not measurements of the 10 μM sensitizer / 1.5 mM rubrene argon-saturated chloroform mixtures and contain no aggregation, concentration, quenching or intermolecular coupling. The experiments excite at 830 nm; the calculations do not model that excitation.
2. The adiabatic T1 gaps are **electronic energies only**. No zero-point, thermal, entropic or vibrational-averaging correction was applied, so they are not directly comparable with experimental adiabatic or 0 K gaps.
3. Only **one relaxed conformer per molecule** was carried through; the conformational dependence of the relaxed T1 energy is not sampled. The repaired Cy2 cation is a single rebuilt structure with **no conformer search**; it is not proven to be the global minimum.
4. The computed vertical S1 energies (2.03–2.91 eV, i.e. 426–610 nm) do **not** reproduce the experimental absorption maxima of these polymethines, which lie at longer wavelength. Only state orderings and state separations are used in the inference.
5. The three sensitizers are **not** an atom-substitution series (Cy1 and Cy2 differ in the whole molecular framework), so the differences reported cannot be attributed to the heavy atom alone.
6. Mulliken spin populations and UPOP charges are **basis- and method-dependent partitioning devices**, used as participation measures and not as spin-density integrals.
7. The spin-orbit numbers come from ORCA's **DOSOC quasi-degenerate perturbation module**, which is not a two-component relativistic Hamiltonian and refuses to run with ECPs. The all-electron iodine numbers use the legacy Ahrlichs `old-SVP`/`old-TZVP` sets, which are not the modern Karlsruhe sets; the Cy1 def2-SVP block remains ECP-limited and is reported only as a diagnostic.
8. The largest spin-orbit element is **not** an ISC rate: it depends on which roots are coupled, on their energy separations and on nonadiabatic dynamics, none of which were computed. The Cy1 triple-zeta maximum of 78.99 cm⁻¹ and the Cy2 maxima of 81.76 / 85.96 cm⁻¹ both lie between high-lying roots and **not** in an ISC channel.

**Inference limitations**

9. The donor and acceptor adiabatic gaps are computed **independently**, so their errors do **not** cancel. The quoted convention ranges are ranges over matched conventions, **not** statistical error bounds and not total error bounds.
10. The **IR780 margin is the only resolved one** (negative in 8/8 conventions). The Cy1 and Cy2 margins change sign across conventions and establish only **near-degeneracy** with the rubrene triplet.
11. The **spin-orbit channels do not order the yields**: IR780 has the largest T1–S0 (2.82 cm⁻¹) and T1–S1 (0.55 cm⁻¹) elements and the lowest yield. The participation story is therefore supported by the spin populations and the ground-state SOC stabilisation, but the ISC-channel coupling does not corroborate the yield ordering.
12. The supplied triplet yields (7 % / 9 % / 23 %) are **model-derived experimental summaries without raw spectra or fit covariance**. They are used as observations to explain; they are not reproduced, refitted or predicted here, and no kinetic refit is possible from the supplied data.

**Unresolved questions**

1. **The causal link to the yields is not established.** No ISC rate, transfer rate or upconversion efficiency was computed, and the electronic differences are consistent with, but do not prove, the observed 23 % / 9 % / 7 % ordering.
2. **The absolute gap values carry an untested method error** that the convention range does not cover: no coupled-cluster or multireference benchmark was computed for any molecule, and the B3LYP-D3BJ vs. wB97X-D3 spread alone is 0.05–0.09 eV per molecule.
3. **The ~557 nm emission of the rubrene mixtures is not explained** by these calculations. The margin analysis addresses the energetic feasibility of triplet transfer only; the emission mechanism, the aggregation state of rubrene in solution and the concentration dependence are outside the computed model.
4. **The ISC channels are not ordered by the spin-orbit evidence**, so a relativistic treatment (two-component or a proper Douglas–Kroll/SOC mean-field on the singlet–triplet manifold) is needed before the spin-orbit evidence can be used causally.

**What would tighten each point:** a coupled-cluster or DMR benchmark of the adiabatic gaps; a conformer and vibrational average of the gaps and of the spin populations; a relativistic spin-orbit treatment; and — outside the present scope — an ISC rate calculation and a solution-phase transfer-rate calculation.

---

## 8. Conclusion

The molecular electronic evidence that separates the three sensitizers is **heavy-atom participation in the relevant excited state, not heavy-atom identity and not the S1–T1 gap**. Cy2's ring-closed selenopyrylium cation carries 7.7 % of the triplet spin on its two selenium atoms, against 0.06 % on Cy1's two iodines and 0.03 % on IR780's chlorine; the all-electron spin-orbit response and the ground-state SOC stabilisation follow the same ordering (81.8 cm⁻¹ / −0.0116 cm⁻¹ versus 8.9 / −0.002 and 1.8 / −0.0003 cm⁻¹). The vertical S1–T1 gap does not discriminate the sensitizers at all (0.974 / 1.002 / 0.846 eV) and is rejected as the explanation.

On the matched donor−rubrene adiabatic triplet margin, **IR780 is resolved and incompatible** (−0.1157 eV, negative in all eight conventions), while **Cy1 (−0.0498 eV) and Cy2 (+0.0292 eV) are only conditionally compatible** — their signs change across conventions and they establish near-degeneracy with the rubrene triplet, not a resolved transfer advantage. The overall assessment is therefore **partial**: the electronic evidence identifies *where* the sensitizers differ and establishes one firm energetic exclusion (IR780), but it does not compute an ISC rate and does not by itself establish the observed triplet yields or the ~557 nm emission.

**Companion record:** `report/results.json` — 8 objects, 14 methods, 4 hypotheses, 9 decisions, 16 calculation records, 36 quantities, 5 claims, 162 artifacts, 13 limitations, plus a failure report. Both files describe the same results and limitations.
