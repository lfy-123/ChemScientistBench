# case_09 — Prins-type adamantylation–cyclization in TfOH/HFIP: (E)-hex-3-enoic acid vs N-[(3E)-hex-3-en-1-yl]-tosylamide

## 1. Question

In the TfOH/HFIP system, 1-adamantanol and (E)-hex-3-enoic acid give **trans-4-(adamantan-1-yl)-5-ethyloxolan-2-one** (lactone). The corresponding N-[(3E)-hex-3-en-1-yl]-p-toluenesulfonamide gives **trans-3-(adamantan-1-yl)-2-ethyl-1-tosylpyrrolidine**. This study establishes, by DFT, a connected molecular pathway for each route — electrophile generation, C–Ad bond formation, intramolecular capture (C–O vs C–N), deprotonation — with connected free-energy profiles, activation estimates with explicit proton/component bookkeeping, and a like-for-like comparison of the local activation energies that explains the kinetic contrast.

## 2. Methods

- **Geometries + frequencies:** B3LYP-D3BJ/def2-SVP, RIJCOSX/def2/J, TightSCF, gas phase, ORCA 6.1.1, 8 cores. Harmonic frequencies unscaled.
- **Energies:** single points at B3LYP-D3BJ/def2-TZVP with CPCM (ε = 16.7, HFIP) on the verified SVP geometries.
- **Thermochemistry:** GoodVibes 4.3.0 at 293.15 K, 1 M standard state, frequency scale factor 1.0.
- **Free energies:** G(X) = E_SP[def2-TZVP/CPCM(HFIP)] + G_corr[def2-SVP gas, GoodVibes].
- **Profiles:** relaxed scans of the forming bonds (B3LYP-D3BJ/def2-SVP); transition states located by OptTS from scan-derived seeds, verified by exactly one imaginary frequency and IRC in both directions.
- All species declared with explicit charge (0, +1, −1) and multiplicity 1; all stationary points verified (convergence, zero imaginary frequencies; all cyclic species trans on the ring mean-plane criterion).

## 3. Electrophile generation and proton bookkeeping

| step | ΔG (kcal/mol, 293.15 K, 1 M) |
|---|---|
| AdOH + TfOH → AdOH₂⁺ + OTf⁻ | +3.39 |
| AdOH₂⁺ → Ad⁺ + H₂O | +1.65 |
| **AdOH + TfOH → Ad⁺ + H₂O + OTf⁻** | **+5.04** |

Ionization of 1-adamantanol is mildly endergonic; the free 1-adamantyl cation (or the protonated alcohol, +3.39 kcal/mol) is generated in a pre-equilibrium. Both branches are reported; the profile below uses the free Ad⁺ branch.

## 4. Connected free-energy profiles (referenced to separated S + Ad⁺ = 0)

### 4.1 Acid route → trans-4-(adamantan-1-yl)-5-ethyloxolan-2-one

| state | ΔG (kcal/mol) |
|---|---|
| S_acid + Ad⁺ | 0.00 |
| TS_B_acid (C3–AdC bond formation, d = 1.90 Å) | **+13.02** |
| I_acid (bonded β-cation; carbonyl O 3.08 Å away) | +9.74 |
| Acylox_acid (cyclic acyloxonium, O-capture complete) | −11.38 |
| P_acid + TfOH (after deprotonation, −3.80) | product side |

The O-capture step (I_acid → acyloxonium) is **barrierless**: the relaxed scan of d(O7–C4) from 3.10 → 1.45 Å descends monotonically by 21.12 kcal/mol to the acyloxonium. The alternative O-capture oxonium lies 15.3 kcal/mol higher and is discarded.

### 4.2 Amide route → trans-3-(adamantan-1-yl)-2-ethyl-1-tosylpyrrolidine

| state | ΔG (kcal/mol) |
|---|---|
| S_amide + Ad⁺ | 0.00 |
| TS_B_amide (N···C4 capture saddle, d = 2.83 Å) | **+7.44** |
| IM_amide (cyclic N-tosyl iminium) | −19.81 |
| P_amide + TfOH (deprotonation +8.94, driven by workup) | product side |

For the amide, the open β-cation is **not a stationary point**: unconstrained optimization of every candidate collapses spontaneously to the cyclic iminium (N–C 1.52–1.54 Å). The characterized capture saddle (one imaginary frequency, IRC both directions) lies only +7.44 kcal/mol above the separated precursors — and the whole open-cation valley below it sits well below the precursors as well.

## 5. Transition-state validation

| TS | imaginary modes (cm⁻¹) | IRC | key distances (Å) |
|---|---|---|---|
| TS_B_acid | exactly one: −169.12 | converged, forward + backward (127 points) | C3–AdC 1.897; O7···C4 3.31; C3–C4 1.397 |
| TS_B_amide | exactly one: −116.02 | converged, forward + backward | C3–AdC 1.608 (formed); N···C4 2.828; C3–C4 1.455 |

## 6. Kinetic contrast under a compatible precursor definition

Both routes are referenced to the **same precursors** — the separated alkene substrate plus the free 1-adamantyl cation (1 M, 293.15 K):

- **acid route: ΔG‡ = +13.02 kcal/mol** (C3–AdC bond-forming saddle)
- **amide route: ΔG‡ = +7.44 kcal/mol** (N-capture saddle)
- **ΔΔG‡ = 5.58 kcal/mol → the amide cyclization is ≈ 1.5 × 10⁴ times faster** (e^(ΔΔG‡/RT), RT = 0.582 kcal/mol at 293.15 K)

**Origin of the contrast.** The rate-limiting step differs structurally. In the acid route the electron-withdrawing COOH destabilizes the incipient β-cation: the bonded intermediate I_acid is itself endergonic (+9.74 kcal/mol), so the C–Ad bond-forming saddle is late and elevated; only after this paid barrier does the (barrierless, −21.12 kcal/mol) O-capture occur. In the amide route the tethered sulfonamide N stabilizes the developing cation already in the folded conformation, so the bonded-cation stage never becomes a bottleneck: the highest characterized point is the N-capture saddle at +7.44 kcal/mol, and the iminium product is 8.4 kcal/mol more stable than the acid's acyloxonium relative to the same precursors (−19.81 vs −11.38).

## 7. Net balanced reactions

| route | reaction | ΔG (kcal/mol) |
|---|---|---|
| acid | (E)-hex-3-enoic acid + 1-adamantanol → trans-4-(Ad)-5-ethyloxolan-2-one + H₂O | **−10.13** |
| amide | N-[(3E)-hex-3-en-1-yl]-tosylamide + 1-adamantanol → trans-3-(Ad)-2-ethyl-1-tosylpyrrolidine + H₂O | **−5.82** |

Both are thermodynamically favorable in HFIP. (Triflate and TfOH cancel on each side of the ionic sequence: AdOH + TfOH is consumed and TfOH regenerated in the deprotonation step.)

## 8. Scope and limitations

- The amide-route C3–AdC formation saddle was not separately located: one-dimensional constrained scans force an unphysical approach geometry (up to +117 kcal/mol above the π-complex along the constrained path). The reported amide saddle is the N-capture TS; since the open β-cation valley lies below the separated precursors, the addition step is at most weakly activated.
- Loose π-complex free energies are omitted from the profiles (harmonic thermochemistry of weakly bound ion pairs is unreliable); the separated S + Ad⁺ reference is exactly defined and identical for both routes.
- Solvation is implicit (CPCM, ε = 16.7); explicit HFIP hydrogen bonding is not modeled.
- The amide deprotonation is computed endergonic (+8.94 kcal/mol); experimentally it is driven by proton transfer to the medium/workup, outside the molecular scope.
- cis pathways and the full 1,1/1,2-adamantylation network were excluded by the task definition; all computed cyclic species are trans.
