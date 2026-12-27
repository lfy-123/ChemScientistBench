# Short Ir–Ir contact in a neutral di-iridium amidophenolate dimer: what the model supports

**Paper id:** `paper_e31cc7bc7b21b610`
**Model:** neutral singlet Ir₂(Hap)₄, C₂₄H₂₀Ir₂N₄O₄, 54 atoms, gas phase

## 1. Answer

The short Ir–Ir contact in the model is **not a single metal–metal bond**. It is supported by three things acting together:

1. **One occupied in-phase σ combination.** At the relaxed minimum, orbital 104 (−8.99 eV, r2SCAN-3c) is a clean d(z²)–d(z²) combination with fragment cross term +2.20, 0.34 d electrons on each Ir, and a Loewdin d–σ term of +0.99. It is the only occupied orbital with large σ metal–metal character; everything else in the d manifold is π/δ or out of phase.
2. **Ligand participation.** The largest single block of the occupied fragment partition is metal(A) → ligand(B): +1.44 (Loewdin) at the minimum, positive at every geometry studied. The chelates are not spectators; they carry the interaction between the units.
3. **Nothing low-lying opposes it in the occupied set.** The nearest empty metal-based orbital is the σ* at −3.41 eV (d–σ −0.59), well above the HOMO at −4.97 eV, with the empty π* pair at −3.58 eV. Occupation of these would weaken the contact, but in the closed-shell ground state they are empty.

The environment constrains this account in two specific ways. The four N,O chelates **fold each Ir 0.19 Å out of its donor plane** away from the partner, so the metal orbital that points at the other metal is the one the chelate does not use. And the ligand envelope **pins the relative orientation**: the eclipsed C₂h arrangement is a constrained saddle, 10.3 kcal mol⁻¹ (ΔE) / 11.1 kcal mol⁻¹ (ΔG, 298.15 K) above the staggered minimum, and an unconstrained relaxation started from the eclipsed geometry rotates the units by 90° back to the staggered structure.

Against the experimental Egan observation (Ir–Ir 2.5584(4) Å, diamagnetic) the model supports the **qualitative** inference that a short unsupported contact with staggered coordination units is reasonable for a diamagnetic di-iridium unit, and that an eclipsed arrangement would be strongly disfavoured. It does not transfer the distance (computed 2.4999 Å at r2SCAN-3c, 2.4847 Å at PBE0, i.e. 0.06–0.07 Å shorter) and it cannot assign oxidation states or a unique bond order.

## 2. What was actually run

All numbers below come from managed ORCA 6.1.1 jobs. Nothing was fitted or estimated.

| Stage | System | Method | Outcome |
|---|---|---|---|
| Build | 6 idealised starts, twist 0–90°, Ir–Ir 3.60–2.75 Å | geometry from supplied connectivity | all Ir–O 2.020 Å, Ir–N 1.985 Å |
| Optimise | staggered start | r2SCAN-3c Opt, 16 cores | converged, minimum |
| Optimise | 45° start | r2SCAN-3c Opt | converged to the same minimum |
| Optimise | eclipsed start (twist 0°) | r2SCAN-3c Opt | **rotated to twist +90°, same minimum** |
| Constrain | eclipsed, O–Ir–Ir–O = 0° | r2SCAN-3c Opt | C₂h stationary point, 2.6545 Å |
| Frequencies | minimum | r2SCAN-3c Freq | 162 modes, **no imaginary** |
| Frequencies | C₂h point | r2SCAN-3c Freq + MORead | **two imaginary modes**, −39.70, −30.40 cm⁻¹ |
| Stability | minimum / C₂h | STABPerform (RKS) | **+0.0255 Eh / −0.00276 Eh** |
| Twist series | 2.55 Å, twist 0/−45/−90° | constrained Opt | +11.65 / +3.22 / 0.00 kcal mol⁻¹ |
| Distance series | 2.35/2.65/2.80 Å, twist free | constrained Opt | +4.17 / +2.64 / +8.70 kcal mol⁻¹ |
| Orbital analysis | 15 wavefunctions | Loewdin + Mulliken fragment/shell/d-channel decomposition | see §3 |
| Hybrid cross-check | minimum, eclipsed, C₂h | PBE0-D4/def2-TZVP SP | ordering reproduced |
| Hybrid geometry | from r2SCAN-3c minimum | PBE0-D4 Opt + Freq | 2.4847 Å, no imaginary modes |

**Provenance.** Every ORCA run was a managed job (native `submit_native_job` or the predefined `calculate_energy` action); every derived number came from a managed `submit_analysis_program` job reading the ORCA outputs. Submission keys and job ids are recoverable from `outputs/execution_jobs/`; the analysis programs are hashed in `results.json`.

**Temperature and standard state.** All thermal quantities are at 298.15 K and 1 atm, ideal gas, ORCA quasi-RRHO (Grimme) on unscaled harmonic frequencies. Electronic and thermal quantities are reported separately.

## 3. The electronic account, orbital by orbital

Fragment definition: A = Ir1 + its two chelates, B = Ir2 + its two chelates. For each MO the interfragment cross term is evaluated in two metrics; occupied sums are weighted by occupancy 2, empty sums count each empty orbital once. Channels use z along the Ir–Ir axis (z² → σ, xz/yz → π, xy/x²−y² → δ).

At the S4-like minimum (Ir–Ir 2.4999 Å, gap 1.39 eV):

| Quantity (occupied, Loewdin) | Value |
|---|---|
| Fragment A–B total | **+1.94** |
| Metal–metal | +0.88 |
| Metal(A) → ligand(B) | **+1.44** |
| Ligand(A)–ligand(B) | +0.26 |
| d–σ | +1.29 |
| d–π | −1.57 |
| d–δ | +0.14 |

The four blocks close exactly on the fragment total (<3 × 10⁻¹⁴ per orbital), so the partition is internally consistent. Occupied π is **out of phase** in the Loewdin metric, and the δ sum is small: the metal–metal part of the interaction is σ-dominated with a negative π admixture.

The individual orbitals say the same thing more sharply:

- **σ donor:** MO 104, −8.99 eV, d–σ +0.99, fragment +2.20, 0.34 d e⁻ per Ir.
- **σ acceptor (empty):** MO 131, −3.41 eV, d–σ −0.59, fragment −0.80 — the partner of MO 104, and empty.
- **π out of phase:** MO 117, −6.97 eV, d–π −0.80; MO 128 (the HOMO), −4.97 eV, d–π −0.22.
- **π in phase:** MO 127, −4.97 eV, d–π +0.62.
- **δ:** MO 122, −6.02 eV, d–δ +0.84; MO 124, −5.79 eV, d–δ −0.86.

So the occupied manifold contains in-phase σ and π combinations, out-of-phase π partners, and a δ pair — and the empty manifold starts with σ* then π*. That is the full "net" account: one strong σ bond, partially cancelled by occupied π antibonding character, plus ligand-mediated donation, with the antibonding partners unoccupied. It is worth noting that the HOMO itself is the out-of-phase π combination, so the frontier orbital is not the bonding one; the bonding σ lies 4 eV deeper.

**Metric caveat, stated because it matters.** The Loewdin metal–metal total (+0.88) and the Mulliken one (−0.18) differ in sign, because Loewdin terms are not invariant under intra-atomic d mixing. The σ statement survives in both metrics (Loewdin +1.29, Mulliken +0.03, and the single dominant orbital is +0.99 in both). The π and total metal–metal statements do not; only their orbital-resolved description (which partners exist and whether they are occupied) is claimed.

## 4. Does the relative orientation matter? Yes — as a saddle, not a conformer

| Structure | Ir–Ir / Å | Twist / ° | Gap / eV | ΔE / kcal mol⁻¹ |
|---|---|---|---|---|
| S4 minimum (r2SCAN-3c) | 2.4999 | −89.9 | 1.39 | 0.00 |
| staggered, fixed 2.55 Å | 2.5500 | −90.0 | 1.37 | +0.33 |
| 45°, fixed 2.55 Å | 2.5500 | −45.0 | — | +3.22 |
| eclipsed, fixed 2.55 Å | 2.5500 | 0.0 | 0.14 | +11.65 |
| C₂h constrained | 2.6545 | 0.0 | 0.30 | +10.34 |

The C₂h point is **not** a stable conformer:

- two imaginary frequencies, −39.70 and −30.40 cm⁻¹, the latter 86 % twist by projection of the mass-weighted eigenvector onto the twist coordinate;
- the RKS wavefunction is unstable (lowest stability eigenvalue −0.00276 Eh, versus +0.0255 Eh at the minimum);
- an unconstrained optimisation from the eclipsed geometry walks 90° to the staggered minimum.

Thermochemistry at 298.15 K, matched protocols: ΔH = **+9.06**, ΔG = **+11.05** kcal mol⁻¹ (ΔZPE −0.39, −TΔS +1.99). The electronic ΔE is +10.34.

The twist coordinate is extremely soft: k = 0.00127 kcal mol⁻¹ deg⁻², so a 10° distortion costs only about 0.06 kcal mol⁻¹ (E = ½kθ²). The orientation is therefore fixed by a small energy difference, which is exactly why it must be established by a stationary-point analysis rather than by a single-point scan.

**Structural origin of the preference.** Eclipsing stacks the facing aryl rings (centroids 3.90 Å, interplanar 16.6°) and brings donor atoms together (O···O 2.98 Å, N···N 3.20 Å). Staggering removes the ring overlap (centroids 7.10 Å) but introduces short C–H···H–C (2.54 Å) and Ir···H–C (2.68 Å) contacts. The two arrangements differ in both steric and electronic terms at once (the gap collapses from 1.39 to 0.30 eV), and no decomposition separates them — so this is recorded as an unresolved attribution, not a steric claim.

## 5. Relation to the experimental Egan dimer

The model reproduces the **kind** of structure observed and not the number:

- computed Ir–Ir 2.4999 Å (r2SCAN-3c) / 2.4847 Å (PBE0) versus experimental 2.5584(4) Å, i.e. 0.06–0.07 Å short;
- staggered coordination units, consistent with a diamagnetic closed-shell ground state with a large gap (1.39 eV r2SCAN-3c, 2.43 eV PBE0);
- an eclipsed arrangement is 10–11 kcal mol⁻¹ higher and is a saddle.

What the model **does not** support: a quantitative distance, a formal oxidation-state partition (Mulliken Ir charges 0.72 / 0.55, four equivalent ligands, ~7.0 d electrons per Ir — a delocalized picture), a unique bond order (Mayer index 1.13 at the minimum, 0.93 at the PBE0 minimum), or any statement about SOC, optical spectra or the strap-enforced A,C stereoisomer. The Hap model omits the Egan straps and substituents; those could shift the distance in either direction.

## 6. Limits of this study

- Meta-GGA (r2SCAN-3c) and hybrid (PBE0) DFT with def2 ECPs; no scalar-relativistic or spin–orbit treatment beyond the ECP.
- Population analyses are metric dependent; only statements holding qualitatively in both metrics are claimed as supported.
- Two SCF solutions exist at the eclipsed geometry (small-gap and large-gap, differing by 30–40 kcal mol⁻¹). The saddle character refers to the MORead solution; the alternative was not stability-analysed.
- Thermal quantities exist only at the r2SCAN-3c level; the PBE0 frequency was computed at the minimum alone.
- No EDA/NBO/correlated-wavefunction decomposition, so no steric/electronic separation and no unique bond order.
- The orientational comparison samples four twists at one distance and three distances at free twist — not a complete surface, and no twist transition state.
- Only the neutral singlet was studied, as the task requires; the model establishes no ordering over spin states.

## 7. Files

Primary results: `report/results.json`.
Machine-readable analysis outputs (all hashed in `results.json`):

- `outputs/execution_jobs/job_5d666dfe4d9c422dab34ef70e0ea5ec5/outputs/hap_mo_analysis_final.json` — fragment/channel decomposition, 15 wavefunctions
- `outputs/execution_jobs/job_12ae487dcc8645beb4ee3902fc64b8b8/outputs/hap_mode_analysis.json` — imaginary-mode characterisation
- `outputs/execution_jobs/job_09c92c5490e84653a5f41cc212f2adee/outputs/hap_geometry_metrics_final.json` — structural metrics
- `outputs/execution_jobs/job_179c5a751f244bd1b4b0aebb75c733f2/outputs/hap_energy_summary.json` — energies and thermochemistry
- `outputs/execution_jobs/job_50060efc62fe4bd6aa624c7ab73c9c28/outputs/hap_curvature.json` — stiffness along stretch and twist

ORCA inputs are in `code/geom/`; the analysis programs are `code/analyze_mos.py`, `code/analyze_modes.py`, `code/geom_metrics.py`, `code/energy_summary.py`, `code/curvature.py`.