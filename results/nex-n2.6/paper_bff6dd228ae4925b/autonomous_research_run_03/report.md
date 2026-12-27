# Charge-Separation Destinations in Cages C_P and C_T

**Autonomous computational study — final report**

## Executive summary

Both cages **C_P = cis-[Pd2(P)2(F)2]4+** and **C_T = cis-[Pd2(T)2(F)2]4+** (F = 2,7-bis(pyridin-3-yl)-9H-fluoren-9-one, the common acceptor) accommodate the intact lantern topology with four-coordinate PdN4 nodes, but their donor walls are conformationally flexible: the compact "folded" lantern is **not** a minimum and relaxes to an **extended helical arrangement** (Pd···Pd ≈ 14.3–14.4 Å) with all eight Pd–N bonds intact.

The electronic structure is unambiguous: the donor ligands carry the HOMO/HOMO–1 (>99%), the fluorenone bridges carry the LUMO/LUMO+1 (>99%), and the first Pd-centered orbital lies far above (LUMO+32 in C_P, LUMO+39 in C_T). Photoinduced charge separation therefore terminates on **F**, and the thermodynamic balance is:

| Channel | C_P (MeCN) | C_T (DMSO) |
|---|---|---|
| **D*→F** (ligand-to-ligand PET) | **−0.707 eV** [−0.825, −0.651] | **−1.090 eV** [−1.100, −1.079] |
| **D*→Pd** (metal-centered) | **+2.14 to +11.68 eV** (best +3.53) | **+1.68 to +3.10 eV** (best +3.10) |

**Conclusion:** the ligand acceptor F is the only energetically plausible charge-separation destination in both cages. Metal-centered separation is endergonic under every computed reference — by at least 1.7 eV even under the most conservative estimate. These are thermodynamic statements; rates, branching fractions and lifetimes are outside scope.

---

## 1. Task and physical references

The question is which charge-separation destinations are energetically plausible when the donor ligand (P in C_P, T in C_T) is excited inside the intact +4 cage, and how robust the relative driving tendencies are to the supplied inputs and to model uncertainty.

The Rehm–Weller balance used throughout (all quantities in eV):

> **ΔG(D\*→A) = E_ox(D) − E_red(A) − E_00(D) − E_C**, with E_C = 0.04 eV.

Supplied experimental references (data/system.json):

* C_P: E_ox(P) = +0.47 V, E_red(F) = −1.60 V (MeCN); E_00(P) = 2.737 eV, envelope 2.681–2.855 eV
* C_T: E_ox(T) = +0.34 V, E_red(F) = −1.49 V (DMSO); E_00(T) = 2.880 eV, envelope 2.869–2.890 eV

For the **F channels** E_red is the supplied experimental value. For the **Pd channels** the task requires a *computed, explicitly justified* effective reduction reference, distinct from the F-associated experimental potential. I use the computed vertical state gap of the one-electron-reduced cage,

> **ΔE_state = E(+3, Pd-centered) − E(+3, F-centered)**, so that **E_red,Pd,eff = E_red,F(exp) − ΔE_state**

i.e. the experimental F-centered potential anchors the absolute scale and the computation supplies the ligand-to-metal correction. This is the cleanest definition because both states share the same geometry, solvation model and method, so the state gap is a well-posed comparison.

## 2. Computational methods

1. **Ligand building** — RDKit 2025.09.5: SMILES → 3D (ETKDG), MMFF94s optimization; formulas verified (P = C27H17N3S, T = C47H39N3O, F = C23H14N2O); each ligand carries exactly two pyridyl N donors. Explicit hydrogens throughout.
2. **Cage assembly** — rigid-body twist-scan placement of the four ligands around two Pd nodes (cis donor pairs), followed by a numpy de-clash pre-relaxation (bond + Pd–N + Pd···Pd restraints, repulsive walls).
3. **GFN2-xTB (xtb 6.7.1)** geometry optimizations with ALPB solvation (MeCN for C_P, DMSO for C_T): neutral +4 (singlet) and reduced +3 (doublet, `--uhf 1`).
4. **DFT single points** — ORCA 6.1.1, PBE0-D4/def2-SVP (def2-ECP on Pd automatically), SMD(acetonitrile)/SMD(DMSO), TightSCF; charge +4 singlet and charge +3 doublet (UKS).
5. **Orbital character** — `orca_2json` export (MO coefficients, overlap) and fragment-resolved Mulliken gross populations per MO (managed analysis program).
6. **Pd-centered state** — ORCA DeltaSCF from the F-centered +3 reference (MOINP), `AlphaConf 0,(0×j),1` placing the SOMO electron in the Pd-centered virtual (j = 31 for C_P); two protocols (FreezeAndRelease SOSCF; default MOM/IMOM).
7. **TDDFT cross-check** — TDA-TDDFT, PBE0-D4/def2-SVP, SMD, 40 roots, on the reduced-cage geometries.
8. **Thermodynamic assembly** — managed analysis program (`code/assemble_results.py`).

## 3. Structural accommodation

* All optimized cages (neutral and reduced, both cages) retain **8 intact Pd–N coordination bonds at 1.991–2.000 Å** — the lantern topology with four-coordinate PdN4 nodes is fully accommodated.
* The compact folded lantern (Pd···Pd ≈ 8.4 Å) used as the assembly starting point is **not a minimum**: the donor walls unfold and the optimized structure is an **extended helix** with Pd···Pd = 14.311 Å (C_P) and 14.387 Å (C_T), with ligand N···N spans of 13.3–15.3 Å. The cages are conformationally flexible rather than rigidly preorganized.
* **Reduction localizes on F, not on Pd:** on going from +4 to +3 the carbonyl bonds lengthen (C_T: 1.207/1.210 → 1.221/1.228 Å; C_P: 1.209 → 1.226 Å), the classic fluorenone ketyl marker, while the Pd–N bonds and Pd···Pd distance are essentially unchanged.

## 4. Ground-state electronic structure

Fragment-resolved Mulliken populations (PBE0-D4/def2-SVP/SMD):

* **C_P neutral:** HOMO and HOMO–1 are 99.9% donor-ligand (the two P walls, nearly degenerate); LUMO and LUMO+1 are F π* (86.9%/12.9% and 12.6%/87.2% on F1/F2). The lowest Pd-centered virtual is **MO 438 (LUMO+32), 93.4% Pd**, ≈ 3.4 eV above the LUMO.
* **Reduced references:** the SOMO of the +3 cage is F-centered (C_P: 89.1% F1 + 10.8% F2; C_T: 87.2% F1 + 12.7% F2). The lowest Pd-centered alpha virtual is **LUMO+31 in C_P (94.5% Pd)** and **LUMO+39 in C_T (85.0% Pd)**.
* The orbital gap SOMO → Pd virtual is **4.24 eV (C_P)** and **4.19 eV (C_T)**.

## 5. Thermodynamics of the four channels

### 5.1 Ligand acceptor (D*→F) — exergonic

* **C_P: ΔG = −0.707 eV** (range −0.825 to −0.651 eV over the E_00 envelope)
* **C_T: ΔG = −1.090 eV** (range −1.100 to −1.079 eV)

Both are clearly exergonic and the assignment is insensitive to the E_00 digitization envelopes.

### 5.2 Metal acceptor (D*→Pd) — endergonic under every reference

Three independent estimates of ΔE_state were obtained:

| Estimate | C_P | C_T |
|---|---|---|
| Orbital gap ε(Pd virt) − ε(SOMO) | 4.24 eV | 4.19 eV |
| TDDFT window floor (40 roots, all ligand-centered) | > 2.85 eV | > 2.77 eV |
| Fixed-occupation ΔSCF diabatic state (upper bound) | 12.39 eV | — |

The DeltaSCF state was verified to be genuinely Pd-centered (its SOMO is 67% Pd1 + 25% donor after relaxation), but its density did not fully converge (energy plateau stable to ~10⁻⁵ Eh over ~150 iterations; MaxDP ≈ 5×10⁻²), so **12.39 eV is an upper bound**. The MOM-based DeltaSCF oscillated and never converged; no C_T DeltaSCF was pursued given the marginal convergence and the robust conclusion.

Converting through E_red,Pd,eff = E_red,F(exp) − ΔE_state and propagating to ΔG(D*→Pd) = ΔE_state + ΔG(D*→F):

* **C_P:** ΔG(D*→Pd) = **+2.14 to +11.68 eV** (best estimate +3.53 eV); E_red,Pd,eff = **−5.84 V** vs Fc (range −4.45 to −13.99 V)
* **C_T:** ΔG(D*→Pd) = **+1.68 to +3.10 eV** (best estimate +3.10 eV); E_red,Pd,eff = **−5.68 V** vs Fc (range −4.26 to −5.68 V)

### 5.3 Robustness

Every available estimate of the state gap — one-electron orbital gaps, the 40-root TDDFT spectra (whose lowest 40 states are *all* ligand-centered, placing the Pd state above 2.8 eV), and the relaxed diabatic ΔSCF — agrees that the Pd-centered state lies several eV above the F-centered state. Consequently **D*→Pd is endergonic by at least ~1.7 eV under the most conservative reading and by ~3 eV under the best-estimate orbital gaps**, while D*→F is exergonic. The relative ranking (F ≫ Pd) is therefore robust to the supplied E_00 envelopes and to the residual model uncertainty in the state gap.

## 6. Limitations

* **No kinetics.** Rates, branching fractions, recombination lifetimes and assembly kinetics were not computed; all statements are thermodynamic/electronic-structure statements.
* **Analogue mismatch (supplied):** the optical P sample and C_P electrochemistry concern the N-hexyl analogue; the computational P is N-methyl.
* **Supplied approximations:** free-ligand E_00 values are applied to intact cages; two solvents are combined for C_P (MeCN optics/electrochemistry). E_00 envelopes are sensitivity ranges, not confidence intervals.
* **Vertical state gap** only; no adiabatic relaxation of the Pd-centered state (it is a high-lying saddle point that did not fully converge).
* **ΔSCF upper bound:** energy plateau stable but density criteria unmet; the MOM protocol failed.
* **TDDFT CT bias:** PBE0 TDDFT underestimates charge-transfer states, so the 40-root spectra give only a lower-bound floor for the Pd state.
* **Model level:** single-determinant DFT, double-zeta basis, SMD implicit solvation, no counterions or explicit solvent, no vibronic contributions to E_00.
* Mulliken populations are basis-dependent character indicators, not observables.

## 7. Reproducibility

Software: xtb 6.7.1; ORCA 6.1.1; RDKit 2025.09.5; numpy. Full details of the models, keywords and job provenance are in `report/results.json` (`reproducibility` block), including the input decks (`outputs/orca/*.inp`), the raw ORCA/xtb logs, the orbital-analysis JSONs and the assembled thermodynamics (`outputs/final_thermo.json`).
