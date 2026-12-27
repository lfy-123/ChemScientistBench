# Case 03 — Competition in methanol functionalization of a siloxy cyclopropene

## 1. System and conditions

Starting material **S** is the siloxy cyclopropene `C[Si](C)(OC1(C(F)F)C(c2ccccc2)=C1)c1ccccc1`
(C18H18F2OSi). The three candidate constitutional isomers (all C11H10F2O, neutral) are:

- **P1** `COC1(c2ccccc2)C(C(F)F)=C1` — OMe on the Ph-bearing ring carbon (Cb), double bond Ca(CHF2)=Cc(H).
- **P2** `COC1(C(F)F)C(c2ccccc2)=C1` — OMe on the CHF2-bearing ring carbon (Ca), double bond Cb(Ph)=Cc(H). This is direct substitution of the siloxy group.
- **P3** `COC1C(c2ccccc2)=C1C(F)F` — OMe on the CH ring carbon (Cc), double bond Cb(Ph)=Ca(CHF2).

Ring labels used throughout: **Ca** = carbon bearing OSiMe2Ph and CHF2 in S; **Cb** = carbon bearing Ph; **Cc** = CH.

Conditions (from `data/facts_and_conditions.json`): CH2Cl2 solvent, MeOH 3.0 equiv, TMSCl 5 mol %, room temperature (298.15 K adopted for comparison), acidic medium with **unspecified acid concentration / proton activity**. No experimental product ranking is supplied.

## 2. Methods

All computation was performed through managed native (ORCA 6.1.1, xTB, CREST) and programmable-analysis jobs; no unmanaged interpreter was used for scientific work.

| Model | Use | Key settings |
|---|---|---|
| r2SCAN-3c / CPCM(ch2cl2) | all minima, frequencies, relaxed scans, TS searches | TightOpt, Freq at 298.15 K, PAL8 |
| wB97X-D4/def2-TZVP, def2/J RIJCOSX / CPCM(ch2cl2) | single-point cross-checks on r2SCAN-3c geometries | TightSCF |
| GFN2-xTB / ALPB(ch2cl2), CREST | conformer searches for catA/catB and supporting species | charge +1, ewin 8 |
| quasi-RRHO (Grimme) + Boltzmann | thermochemistry / product Gibbs energies | cutoff 100 cm⁻¹, B_av = 1e-44 kg m², T = 298.15 K |

**Energy definitions.** *E* = electronic energy (r2SCAN-3c or wB97X-D4). *G* = Gibbs free energy at 298.15 K with quasi-RRHO vibrational entropy/enthalpy and ideal-gas translational/rotational entropy (ORCA 1 atm reference). Neutral-product *G* values are Boltzmann averages over conformers. Activation quantities are reported as electronic-energy differences (*E*); neutral-product stability as *G*. The two are kept separate. A 1 M standard-state correction (+1.89 kcal/mol per species) cancels for isomer comparisons.

**Common precursor reference for C–O formation:** catA⁺ + MeOH, E_ref = −700.302439 Eh, G_ref = −700.169793 Eh.

## 3. Mechanism and methanol-functionalization evidence

### 3.1 Acid generation and ionization

1. **Acid generation:** TMSCl + MeOH → TMSOMe + HCl. ΔG = +7.16 kcal/mol (slightly uphill as isolated species; driven in the real medium by speciation/solvation not modeled atomistically).
2. **Protonation of S:** S + MeOH2⁺ → SH⁺ + MeOH, ΔG = −2.38 kcal/mol. SH⁺ keeps the closed cyclopropene ring and an intact, elongated O–Si bond (1.809 Å) with the proton on the siloxy oxygen.
3. **Ionization:** SH⁺ → catA⁺ + PhMe2SiOH, ΔG = −11.66 kcal/mol. The bond that breaks is the **C(ring)–O** bond, releasing the silanol and leaving a cyclopropenium cation.

### 3.2 The cation is a CLOSED cyclopropenium, not a ring-opened allyl cation

This is the central structural finding. Both CREST conformer searches (catA and catB starting graphs) converge to a **closed three-membered ring**, and the r2SCAN-3c minimum confirms it:

- catA ring bonds: Ca–Cb 1.380, Cb–Cc 1.382, Ca–Cc 1.343 Å (all short, aromatic 2π cyclopropenium).
- Mulliken charges: Ca +0.172, Cb +0.335, Cc −0.037 → Cb (Ph terminus) most electrophilic.
- No ring-opened allyl conformer appears in either CREST ensemble.

An earlier working hypothesis of a delocalized ring-opened allyl cation was **not supported** by the computed structures and is abandoned. The three products arise from MeOH attack at the three ring carbons of the *closed* cyclopropenium, followed by deprotonation; the ring remains intact in every neutral product (verified cyclopropene bond pattern: one ~1.30 Å double bond + two ~1.48 Å single bonds).

### 3.3 C–O connectivity evidence per product

Neutral-product minima (r2SCAN-3c, 0 imaginary frequencies) confirm the OMe position:

- **P1**: OMe on Cb (Ph-bearing); ring C2 substituents = O + Ph-ipso.
- **P2**: OMe on Ca (CHF2-bearing); ring C2 substituents = O + CHF2.
- **P3**: OMe on Cc (CH); ring C2 substituents = O + H.

Charged formation-state character (stage1b O-protonated seeds, freely optimized):

- **P1H⁺**: the C–O bond **broke** during optimization (O–C 2.3–3.0 Å) and the ring became aromatic → this is a **catA⁺···MeOH ion–dipole complex**, not a covalent O-protonated P1.
- **P2H⁺**: bridged oxonium, O–Ca 1.672 Å, cyclopropene-like ring → bound minimum.
- **P3H⁺**: bridged oxonium, O–Cc 1.606 Å, cyclopropene-like ring → bound minimum.

## 4. Activation requirements per C–O connectivity

Relaxed approach scans (r2SCAN-3c/CPCM) were run on the correct branch for each channel: inward 1.9→1.45 Å and outward 1.9→3.0 Å (21 points each, branch connectivity verified at every frame). OptTS searches were seeded from the r = 1.8 Å frames.

| Channel | Attack site | High point of approach profile | E‡ vs catA⁺+MeOH (kcal/mol) | Character |
|---|---|---|---|---|
| P1 | Cb (Ph) | constrained r(C–O)=1.45 Å endpoint | **+5.37** | no bound covalent well; seed dissociates to ion–dipole complex; OptTS did not converge |
| P2 | Ca (CHF2) | constrained r(C–O)=1.45 Å endpoint | **−2.84** | no bound covalent well; seed dissociates to ion–dipole complex |
| P3 | Cc (H) | genuine TS_P3, r(O–Cc)=1.995 Å | **−4.39** | first-order saddle, 1 imaginary −120 cm⁻¹ (O–Cc stretch) |

**TS_P3 validation:** one imaginary frequency (−120.42 cm⁻¹); the imaginary normal mode is dominated by O–Cc stretch (projection −0.879); r(O–Cc)=1.995 Å lies between the ion–dipole complex (2.5 Å) and the bridged-oxonium adduct (1.611 Å), confirming it connects reactant complex and adduct on the Cc-attack coordinate.

**Caveats (reported honestly):** the P1/P2 values are *constrained-profile maxima*, not located first-order saddles. Free optimization of the covalent r=1.45 Å seeds for P1 and P2 dissociates to ion–dipole complexes, so no bound covalent O-protonated P1/P2 minimum was found on this coordinate. The P1 OptTS run was cancelled after 154 cycles in a flat region (max gradient ~8×10⁻⁴). The TS_P2 search converged to a structure whose imaginary mode is a MeOH libration (O–Ca stretch projection ≈ 0), i.e. **not** a C–O formation TS. These limitations are recorded in `unresolved`.

### 4.1 Required activation-energy differences (subtraction order explicit)

- **ΔE‡(P2 − P3) = E‡(P2) − E‡(P3) = +1.54 kcal/mol** → P3 channel has the lower activation.
- **ΔE‡(P2 − P1) = E‡(P2) − E‡(P1) = −8.21 kcal/mol** → P2 channel is lower than P1.

Ordering of approach activation: **P3 < P2 < P1** (P3 lowest genuine TS; P1 highest).

## 5. Neutral-product Gibbs energies and stability ordering

Boltzmann-averaged quasi-RRHO G at 298.15 K (r2SCAN-3c/CPCM):

| Product | G (Eh) | Conformer weights |
|---|---|---|
| P1 | −699.753111 | 0.41 / 0.41 / 0.18 |
| P2 | −699.766380 | 0.38 / 0.28 / 0.34 |
| P3 | −699.761556 | 0.32 / 0.35 / 0.34 |

**Stability order: P2 < P3 < P1 (P2 most stable).**

Required differences (G, neutral products only):

- **ΔG(P2 − P3) = −3.03 kcal/mol**
- **ΔG(P1 − P2) = +8.33 kcal/mol**
- **ΔG(P1 − P3) = +5.30 kcal/mol**

wB97X-D4/def2-TZVP single-point cross-check reproduces the order: ΔE(P2−P3) = −2.22, ΔE(P1−P2) = +6.69, ΔE(P1−P3) = +4.47 kcal/mol.

Overall neutral formation S + MeOH → Pᵢ + PhMe2SiOH: ΔG = +4.86 (P1), −3.47 (P2), −0.44 (P3) kcal/mol — P2 formation is the most exergonic.

## 6. Do formation preference and stability favor the same outcome?

**No.** The lowest genuine C–O formation TS is the **P3** channel (Cc attack), and the **P1** channel has the highest approach barrier, whereas the most stable neutral product is **P2**. Kinetic accessibility (P3 ≲ P2 ≪ P1) and thermodynamic stability (P2 < P3 < P1) therefore point to **different** outcomes.

**Redistribution direction supported by the energies:** toward **P2**, the thermodynamic sink, if reversible C–O ionization/re-attack pathways operate. The overall formation energies (P2 most exergonic) and the neutral stability order both favor P2 at equilibrium.

**What is NOT claimed:** no exchange/redistribution barrier between products was computed, and no time course, kinetic product ratio, or equilibrium population is predicted. The conclusion is strictly about the *direction* the computed energies support, distinguishing thermodynamics from uncomputed kinetics.

## 7. Provenance and validation

- All minima: optimization converged, normal termination, 0 imaginary frequencies (quasi-RRHO applied to low modes).
- TS_P3: converged, 1 imaginary frequency with verified O–Cc reaction mode and endpoint connectivity.
- Approach scans: branch connectivity (O nearest ring carbon, ring bond alternation, O–H intact) verified at every frame; combined inward+outward profiles span 1.45–3.0 Å.
- Failed/cancelled attempts retained: P1 OptTS (non-convergent), TS_P2 (libration mode, not formation TS), earlier wrong-branch xTB TS seeds (cancelled). These are documented rather than hidden.
- Native input/output paths, geometry files, settings and validation results for every calculation are in `report/results.json` (`evidence` array); all referenced IDs and files resolve.

## 8. Unresolved items

1. Acid concentration/proton activity unspecified; MeOH2⁺ adopted as proton-donor reference.
2. No bound covalent O-protonated P1/P2 minimum located on the scanned coordinate; P1/P2 activation values are constrained-profile maxima.
3. P1 OptTS did not converge; no verified P1 formation TS.
4. Product redistribution/exchange barriers not computed; direction toward P2 inferred from thermodynamics only.
5. Explicit solvent/counterion/speciation not modeled atomistically (implicit CPCM/ALPB used).
6. TS_P2 imaginary mode is a libration, not C–O formation; reported as such.
