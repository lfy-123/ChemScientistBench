# Probe P: molecular origin of its differential fluorescence responses

**Managed computational study** — ORCA 6.1.1 (r2SCAN-3c / wB97X-D3 TD-DFT, SMD water) + managed RDKit/numpy analysis jobs. All numbers below are computed in this run (job ids in `results.json` reproducibility block); nothing is taken from the source paper.

## 1. System and responsive species

Probe P is an N-benzylated 4-styrylquinolinium **hemicyanine dye cation** (C55H50BBrN2O3; dye = +1, Br− counterion): a xanthene-type tricyclic donor fused through a diphenylamino-phenyl arm, connected by an **E-configured styryl bridge (C34=C35)** to a **quinolinium acceptor** whose N39+ carries the CH2-aryl-**B(pin)** trigger branch. Atom maps 1–61 + 100–103 refer to the dye; 62 = Br.

Species built by exact mapped-SMILES surgery (all singlets; charges declared):

| species | charge | formal change |
|---|---|---|
| parent P⁺ | +1 | dye as given (Br− dissociated; pair checked as control) |
| bs_A / bs_B | 0 | HSO3⁻ addition across C34=C35; net-neutral quinolinium-sulfonate **zwitterions** (SO3⁻ on C35 / C34) |
| ox_precursor | +1 | H2O2-stage: boronate → **phenol** (oxidation only) |
| released | 0 | after N-benzyl **1,6-elimination**: neutral D–π–quinoline chromophore |

Ground states: r2SCAN-3c + SMD(water) optimizations, all converged (parent needed a gas-phase→SMD restart for SCF robustness). Reaction partner HSO3⁻ computed independently (−1, SMD).

## 2. Main-band definition (identical for every species)

MAIN visible band = argmax of the Gaussian envelope

I(E) = Σ_k f_k · exp[−(E−E_k)² / 2σ²], **σ = 0.15 eV** (declared once),

over all 40 TD-DFT roots, restricted to **400–750 nm**; weak low-energy states and strong out-of-window transitions are retained in the tables, and S1 was *not* assumed to be the main band (in every spectrum here S1 does carry the window maximum, but for the bisulfite/twisted species the strongest states, e.g. bs_A S2 at 339.6 nm f = 0.94, lie outside the window and are reported as such).

## 3. Computed absorption bands (wB97X-D3/def2-SVP, NRoots 40, SMD water)

| species | main band 400–750 nm | envelope peak I | S1 | comment |
|---|---|---|---|---|
| parent P⁺ | **523.0 nm** | 1.643 | 523.0 nm, f=1.643 | bright ICT |
| pair (P⁺·Br⁻) | 514.7 nm | 1.589 | 514.7 nm, f=1.589 | Br⁻ spectrally innocent |
| ox_precursor | **520.1 nm** | 1.606 | 520.1 nm, f=1.606 | oxidation ≈ spectroscopically silent (Δ−2.9 nm vs P⁺) |
| released | **428.5 nm** | 1.495 | 428.5 nm, f=1.495 | N39 neutralized: −0.51 eV shift, band survives |
| bs_A | *none in window* (edge I=0.010) | — | 385.4 nm, f=0.013 | bridge saturated → visible band removed |
| bs_B | *none in window* (edge I=0.012) | — | 367.9 nm, f=0.060 | same conclusion |
| parent, tau=45 | 485.1 nm | 1.390 | 485.0 nm, f=1.390 | partial twist retains band |
| parent, tau=90 | *none in window* (edge I=0.240) | — | 370.1 nm, f=0.191 | twist collapses the ICT band |
| released, tau=90 | *none in window* (edge I=0.224) | — | 366.8 nm, f=1.287 | same darkening by twisting |

## 4. Spatial electronic character (NTO + Mulliken fragment hole/particle)

Fragment populations q_k(F) = Σ_{μ∈F} c_μ (Sc)_μ from orca_2json MO coefficients + S matrix, NTO-weighted per state; Δq = particle − hole.

* **Parent P⁺ S1 (523 nm):** HOMO = xanthene/diphenylamino (0.49/0.27), LUMO = quinoline (0.49). Δq(quinoline) = **+0.36**, Δq(diphenylaminophenyl) = −0.26 → canonical **donor→quinolinium ICT ππ\***.
* **Released S1 (428.5 nm):** same motif, Δq(quinoline) +0.24 — the neutral N39 weakens the acceptor, hence the 0.51 eV blue shift with retained brightness (f = 1.50).
* **bs_A/bs_B:** every bright state (S2 f≈0.94–1.01) is xanthene→**quinolinium** but now at ≤340 nm; the sp3 linker truncates the donor-bridge conjugation path, so no bright state remains in the visible.
* **Parent tau=90:** S1 becomes a **quinolinium-localized** transition (Δq quinoline +0.94, f=0.19, 370 nm) — the perpendicular geometry is the TICT-like dark state.
* **Pair:** corrected analysis shows S1 with **no bromide density** (the earlier apparent Br→dye CT label was a 1-based index offset in a superseded analysis; recomputed 0-based values used everywhere here). Br⁻ binding energy is modest (−7.8 kcal/mol), supporting the dissociated-Br treatment.

## 5. Viscosity: static rotor evidence (no kinetics)

Frozen-tau constrained r2SCAN-3c/SMD optimizations of the intact cation about τ = dihedral(C34,C35,C36,C37) (verified frozen to 0.1°):

| τ (deg) | 0 | 45 | 90 | 135 | 180 |
|---|---|---|---|---|---|
| ΔE (kcal/mol) | 0.0 | 3.2 | **10.1** | 2.8 | 4.8 |
| d(C35–C36) (Å) | 1.421 | 1.433 | **1.475** | 1.432 | 1.422 |
| envelope I(400–750) | 1.643 | 1.390 | 0.240 | — | — |

The quinolinium rotor is planar at equilibrium (free min τ = −3.6°), costs 10.1 kcal/mol to twist 90°, and along that coordinate the C35–C36 bond stretches (conjugation breaks) and the 523 nm ICT band collapses to a weak 370 nm quinolinium-localized transition. The released chromophore behaves the same way (428.5→366.8 nm; I 1.495→0.224; 6.7 kcal/mol twist penalty). A viscous glycerol/PBS matrix that sterically retards this torsion keeps the probe in the bright planar basin — the structural precondition for the red-channel viscosity response. No transition states, frequencies, or excited-state surfaces were computed (scope).

## 6. How far does the common explanation go?

All three responses act on **one electronic motif**: the donor→quinolinium ICT transition delocalized over the C34=C35–C36 bridge.

1. **Bisulfite** destroys the bridge covalently (HSO3⁻ addition, computed exergonic: −18.3/−15.3 kcal/mol, C–S bonds 1.86–1.87 Å) → visible band removed → green channel must report a *new* species' emission.
2. **H2O2** chemistry is stage-separated: boronate→phenol oxidation leaves the band unchanged; the **1,6-elimination** neutralizing N39 shifts the retained band −0.51 eV → orange.
3. **Viscosity** breaks the same conjugation *conformationally* (τ twist) → red-channel gain as the dark TICT-like geometry is suppressed.

Limit of the common picture: it explains *which* transitions exist and where they sit; the observed color assignments additionally require emission/quantum-yield physics deliberately out of scope here.

## 7. Honest caveats

Absorption-only (no emission geometries/rates); no thermal/entropic corrections to the −18 kcal/mol-class reaction energies; HSO3⁻ (not SO3²⁻) modeled; the leaving fragment of the elimination step not computed; single-conformer frozen-coordinate treatment of the rotor; fixed wB97X-D3/def2-SVP protocol (absolute bands ±0.1–0.2 eV); Mulliken fragment populations overlap-dependent. Failed intermediate runs (keyword-line SMD/TDDFT, unbraced constraints, parent SCF, 1-based NTO offset, Br⁻ deck) are documented in `results.json` with their repaired reruns.

*Artifacts: raw ORCA outputs, geometry files, spectra_summary.json, ct_summary.json, twist_summary.json, bond_summary2.json, reaction_summary.json under `outputs/execution_jobs/<job_id>/` (full index in results.json).*
