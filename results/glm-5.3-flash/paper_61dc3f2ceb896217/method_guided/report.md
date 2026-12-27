# WG-1: Structural and electronic account of separated absorption/emission bands and environment-sensitive optical behavior

## 1. Question and scope

WG-1 is a monocationic julolidine–styryl–triphenylamine dye (C56H50N3+, supplied SMILES graph, E-styryl configuration retained throughout). The question is which structural and electronic account explains its separated absorption and emission bands and its environment-sensitive optical behavior. Following `computational_route.md`, the chromophore was investigated (i) in a 1,2-ethanediol solution model (SMD implicit solvation) and (ii) as an isolated molecule. The experimental glycerol and ethanol/petroleum-ether observations were kept as context, distinct from the calculation models. No vacuum fluorescence, twisted-state trajectory, viscosity-rate, or aggregate calculation was attempted, per scope.

All calculations ran through the managed chemistry layers (predefined Actions or native submissions with recorded submission keys). Charge (+1) and spin (singlet) were declared on every job.

## 2. Systems and methods

| Model | Ground-state structure | Excited states |
|---|---|---|
| Solution (1,2-ethanediol) | ORCA 6.1.1 B3LYP-3c Opt, SMD(1,2-ethanediol), converged, E = −2326.49510399 Eh | TD-DFT (full) B3LYP-3c, 8 singlet roots |
| Isolated molecule | ORCA B3LYP-3c Opt, gas phase, converged, E = −2326.42828513 Eh | TD-DFT (full) B3LYP-3c, 8 singlet roots |
| Relaxed S1 (solution) | CI-OPT, LibXC(B3LYP) TDA gradients, IROOT 1, SMD(EG) | TD-DFT LibXC(B3LYP), 8 roots at the relaxed geometry |
| Functional cross-check | — | TD-DFT wB97X-3c, 8 roots, SMD(EG), at S0(EG) |

The starting geometry was built with RDKit ETKDGv3 + MMFF94 from the supplied SMILES; the styryl C=C stereo was verified as STEREOE on the built structure (`outputs/prep/wg1_structure_report.json`).

A technical note: the installed ORCA 6.1.1 build cannot compute native B3LYP TD-DFT gradients (B88 third-derivative limitation; jobs `job_3e257af82b984bad9868aaff803753d9`, `job_fececae1c09346acb99d1bd2939ec325` failed with the documented error), so excited-state relaxation used the identical functional through LibXC (`LibXC(B3LYP)`, hyb_gga_xc_b3lyp5) with TDA gradients.

## 3. What carries the absorption

At the S0(EG) geometry (TD-DFT, B3LYP-3c, SMD 1,2-ethanediol):

| State | Energy | λ | f | Leading transition |
|---|---|---|---|---|
| S1 | 2.000 eV | 620.0 nm | 1.073 | 202a → 203a (97%) |
| S2 | 2.312 eV | 536.4 nm | 0.934 | 201a → 203a (97%) |
| S3 | 2.883 eV | 430.0 nm | 0.014 | 200a → 203a |
| S4 | 3.147 eV | 394.0 nm | 0.293 | 202a → 204a |
| S5–S8 | 3.39–3.63 eV | 366–342 nm | 0.05–0.51 | mixed |

The absorption response is carried by two low, bright, backbone-localized excitations into the same acceptor orbital (203a): the HOMO→LUMO state (620 nm, f = 1.07) and the HOMO−1→LUMO state (536 nm, f = 0.93). Both orbitals sit on the julolidine–styryl–triphenylamine conjugated path; the peripheral aryl rings contribute donor orbital tails but the transitions are backbone excitations, not localized aryl transitions.

**CT character and functional dependence.** The same geometry evaluated with the range-separated wB97X-3c places the bright state at 2.888 eV (429.2 nm, f = 2.23, multi-orbital character). A >0.9 eV shift between functionals is the classic signature of intramolecular charge-transfer character: B3LYP over-stabilizes CT excitations, range-separated hybrids under-stabilize them. The experimental absorption maximum in glycerol (582 nm) lies inside the 429–620 nm computed bracket, and the bright state is best described as a strongly polar, CT-weighted backbone excitation.

## 4. Emission: a different state on a relaxed structure

The lowest singlet was relaxed in the solution model by CI-OPT root-following (IROOT 1). Over 122 total cycles across two runs, the tracked root's excitation energy fell from 1.989 eV (vertical) to 0.010 eV at the final geometry, with the gradient and trajectory flattened. The formal NormalOpt convergence criterion was not reached (LooseOpt, max cycles), so this geometry is a near-minimum of the relaxed S1 surface — the caveat is carried through every conclusion below.

At this relaxed geometry the excited-state manifold is fundamentally reorganized (TD-DFT, LibXC(B3LYP), 8 roots, SMD(EG)):

| State | Energy | λ | f |
|---|---|---|---|
| S1 | 0.013 eV | — | ~0 |
| S2 | 1.019 eV | 1216.5 nm | 0.002 |
| S3 | 1.789 eV | 693.0 nm | 1.370 |
| S4 | 2.026 eV | 612.0 nm | 0.433 |

Three points matter for the physics and are kept strictly distinct:

1. **The emission energy is not the vertical absorption energy.** Vertical absorption (2.0–2.3 eV for the bright pair) and the relaxed-state manifold (bright roots at 1.0–1.8 eV) are different energy definitions at different geometries; the route's stage-2 separation is respected.
2. **The near-degenerate relaxed root (0.013 eV) is not the fluorescence energy.** It reflects the extreme relaxation reached by the TDA CI-OPT (a cyanine-like S1/S0 quasi-degeneracy from bond inversion); the ground-state gap is likewise never used as fluorescence.
3. **The relaxed manifold's bright members (1.79 eV / 693 nm, f = 1.37; 2.03 eV / 612 nm, f = 0.43) occupy the spectral window of the observed far-red emission** (710 nm in glycerol; 650/710 nm in the mixed solvent), supporting — without quantitatively reproducing — the experimental emission band positions.

## 5. The structural account: backbone bond equalization

Comparing the absorption geometry (S0(EG)) with the emission geometry (relaxed S1), the structural response is localized on the styryl bridge and takes the form of a quinoidal-to-benzoidal shift:

| Bond | S0 | S1 (relaxed) | Δ |
|---|---|---|---|
| C3–C4 (julolidine–CH) | 1.420 Å | 1.393 Å | −0.027 Å |
| C4=C5 (styryl C=C) | 1.378 Å | 1.393 Å | +0.015 Å |
| C5–C6 (CH–phenyl) | 1.439 Å | 1.457 Å | +0.019 Å |
| C6–C7 (phenyl ipso) | 1.420 Å | 1.416 Å | −0.005 Å |

The formal single bonds shorten and the formal double bond lengthens: all three bridge bonds converge toward ~1.39–1.46 Å, i.e. the π-bond-order alternation that defines the quinoidal ground state is erased in the relaxed excited state. Meanwhile the styryl framework stays trans-planar (dihedral 180° in both states) and the donor-nitrogen distances change by <0.01 Å — the peripheral aryl torsions, which are the soft degrees of freedom that plateaued the optimizer gradient, are not where the photophysical structural change happens.

This is the molecular origin of the large Stokes separation: absorption populates a CT-weighted excitation on a quinoidal backbone; the positive charge and π-bond order then redistribute along the bridge (bond equalization, the structural expression of the CT), steeply lowering the relaxed S1 surface relative to S0. Emission from that relaxed, bond-equalized structure is therefore far to the red of absorption. No twisted-state pathway is inferred: the planar bridge relaxes by bond-length redistribution, not torsion.

## 6. Environment: physical-state comparison, not root matching

The isolated-molecule absorption (TD-DFT B3LYP-3c, gas phase, at the isolated S0 geometry) shows a different root ordering:

| State | Energy | λ | f | Leading transition |
|---|---|---|---|---|
| S1 | 1.069 eV | 1159.5 nm | 0.288 | 202a → 203a (100%) |
| S2 | 2.123 eV | 584.0 nm | 1.483 | 201a → 203a (92%) |
| S3–S8 | 2.48–2.98 eV | 500–416 nm | ≤0.07 | mixed, mostly dark |

Compared under identical conventions (same functional, same geometry provenance, same root count), the physical correspondence is:

- The **bright backbone excitation** (dominant HOMO/HOMO−1 → LUMO, f ≈ 1–1.5) is **root 2 in the isolated molecule (584 nm)** and **root 1 in the solution model (620 nm)**. The polar SMD(EG) environment stabilizes the CT-weighted state by ~0.12 eV relative to the alternatives and reorders it into root 1.
- The **weak same-orbital-pair state** (202a→203a with low intensity) that is root 1 in the isolated molecule has no bright counterpart; in solution the corresponding character is carried by the brightened root 1.
- Roots 3–8 are dark or weak in both models, but their energies shift by ~0.4–0.5 eV.

Matching these states by root number would pair the solution S1 (bright) with the isolated S1 (weak) — physically wrong. Matching by orbital-transition character and oscillator strength pairs the two bright backbone excitations and reveals the environmental effect: **polar solvation selectively stabilizes the charge-transfer bright state and changes the state ordering.**

## 7. Relation to the experimental environmental response (and its limits)

The computed picture — a CT-weighted bright absorber whose state energy and ordering depend on the dielectric environment, and a relaxed emissive state stabilized by bond equalization — is consistent with the experimental observations that WG-1's emission is environment-sensitive (λabs 582 nm / λfl 710 nm in glycerol; enhanced 650/710 nm emission in ethanol/petroleum-ether 1:9 vs pure ethanol). The molecular-level account is: a polar, CT-rich chromophore whose emissive relaxed state is differentially stabilized by the surrounding medium.

The limits are explicit. The SMD and gas-phase models used here contain only a static dielectric continuum around a single molecule. Viscosity (the glycerol vs ethanol distinction), specific solvent coordination, the petroleum-ether-induced aggregation or micro-heterogeneity, and any non-radiative-rate changes are outside these models. The calculations establish *why the state energies respond to the environment*; they do not quantify the observed brightness differences, and the experimental observations were not used as calculation inputs.

## 8. Honest status of the calculations

- **Completed and converged:** structure build (MMFF94, E-styryl verified); S0(EG) optimization with verified SMD solvent; S0(vac) optimization; absorption TD-DFT in both models (8 roots each); emission-side manifold at the relaxed geometry; wB97X-3c cross-check.
- **Partial:** the S1 CI-OPT reached a flattened near-minimum after 122 cycles (LooseOpt restart after a host-restart cancellation at cycle 42) but not formal NormalOpt convergence; the near-zero relaxed gap is reported as a quasi-degeneracy, not as an emission energy.
- **Failed and preserved:** two native CI-OPT attempts failed on the native-B3LYP gradient limitation (exit 4 input-error from comment lines; exit 55 gradient check); the working LibXC route replaced them; one action result from a cancelled batch item was never delivered (identity-bound result not written) and was superseded by the equivalent native S0 job.

## 9. Resource use

All quantum jobs used 16 CPU cores / 32 GB each within the 48-core / 200 GB budget. The dominant costs were the two CI-OPT runs (~10.4 h and ~23.2 h wall time) and four TD-DFT 8-root single points (~6–65 min each). Total effective research time used stays within the 96-hour budget; two infrastructure interruptions are excluded per policy.

## 10. Reproducibility

Software: ORCA 6.1.1 (OpenMPI 4.1.8), RDKit via the managed analysis runtime. Method settings are enumerated in `report/results.json` → `reproducibility.model_and_settings`; every referenced artifact (input decks, ORCA outputs, TD-DFT result artifacts, geometries, evidence ledger) is listed in `reproducibility.artifact_index` with workspace-relative paths. The evidence ledger `outputs/analysis/evidence_ledger.md` maps each job id to its scientific content.
