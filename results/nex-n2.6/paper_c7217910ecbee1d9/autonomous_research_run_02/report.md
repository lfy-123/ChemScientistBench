# Electron acceptance of PAl12 upon attachment of one and two B(C6F5)3 ligands

**Paper:** paper_c7217910ecbee1d9
**Date:** 2026-12-11
**Systems:** PAl12 (n=0, 13 atoms), PAl12BC18F15 (n=1, 47 atoms), PAl12B2C36F30 (n=2, 81 atoms), isolated gas phase, neutral and one-electron-reduced states.

## 1. Question

How does attaching one or two B(C6F5)3 ligands change electron acceptance by isolated gas-phase PAl12, and what electronic effects account for the changes across n = 0, 1, 2?

## 2. Computational protocol

| Step | Level | Purpose |
|---|---|---|
| Site screening | GFN2-xTB | Rank eta1-vertex / edge / face / F-down binding motifs for both charge states |
| Structures + ZPE | PBE0-D3BJ/def2-SVP (RIJCOSX, def2/J, TightSCF), Opt + analytic Freq | Relaxed minima, zero-point energies, spin-state ordering, minimum verification |
| Production energies | PBE0-D3BJ/def2-TZVPD (RIJCOSX, **def2/J** auxiliary, TightSCF) single points | Electronic energies for AEA/VEA, Mulliken populations, orbital energies |

The adiabatic electron affinity is

AEA(n) = [E_TZVPD(neutral min) + ZPE_SVP(neutral)] − [E_TZVPD(anion min) + ZPE_SVP(anion)],

with a free electron at rest as zero. Vertical electron affinities (VEA) place the anion at the neutral geometry. All raw logs were parsed deterministically into `outputs/orca_parsed.json`.

### Infrastructure findings that shaped the protocol

* **AutoAux linear dependence.** def2-TZVPD/AutoAux single points abort at startup for the 81-atom species ("SHARK is not equipped to deal with" auxiliary linear dependencies). PCD trimming of the auxiliary (automatic, 10⁻⁵ and 10⁻² thresholds) did not clear the check. The built-in **def2/J** auxiliary converges for every species and was used for all production points.
* **NoRI is impractical for n=2** (3165 basis functions); for n=0, NoRI and AutoAux agree with def2/J to ≤0.001 eV on the anion energy, and the n=2 anion agrees with a def2/JK auxiliary to 0.015 eV — the auxiliary/RI choice is not a limiting factor.
* **The icosahedral PAl12⁻ singlet is a Jahn–Teller saddle** (−50.5 cm⁻¹ mode). Mode-following lowered it by 0.022 eV to a true minimum with P off-center by 0.176 Å.
* **The bare anion ground state is a triplet.** A triplet optimization from that geometry converged to an icosahedral minimum (P centered, 0 imaginary modes, ZPE 0.01672 Eh) lying 0.209 eV (SVP) / 0.178 eV (TZVPD) below the singlet. All n=0 anion energetics therefore use the triplet; the singlet is reported as a low-lying excited state.

## 3. Results

### 3.1 Electron affinities (primary: def2-TZVPD(def2/J)//def2-SVP + SVP ZPE)

| n | AEA / eV | VEA / eV | AEA (def2-SVP based) / eV |
|---|---|---|---|
| 0 | **1.866** | 1.590 | 1.967 |
| 1 | **3.188** | 2.890 | 3.179 |
| 2 | **4.013** | 3.670 | 3.929 |

Increments: **AEA(1) − AEA(0) = +1.322 eV**, **AEA(2) − AEA(1) = +0.825 eV** (SVP-based: +1.212, +0.750 eV). Both steps are positive and resolved far beyond their uncertainties (≤0.12 eV). Auxiliary/RI variations move AEA(n=0) by ≤0.001 eV and the n=2 anion energy by 0.015 eV.

### 3.2 Where the added electron goes (Mulliken, def2-TZVPD)

| Species | core charge | ligand charge(s) |
|---|---|---|
| PAl12 (neutral) | −0.000 | — |
| PAl12⁻ (triplet) | −1.000 | — |
| PAl12L (neutral) | +0.119 | −0.119 |
| PAl12L⁻ | −0.236 | −0.764 |
| PAl12L₂ (neutral) | +0.815 | −0.411 / −0.404 |
| PAl12L₂⁻ | +0.859 | −0.906 / −0.954 |

The bare anion keeps the extra electron on the cluster (core −1, spin 2.0 on the core). With one ligand, 65 % of the added density is transferred to B(C6F5)3; with two ligands essentially all of it (the core charge is unchanged within 0.05 e). Unpaired-spin densities tell the same story: 100 % core (n=0 neutral), 89 % core / 11 % ligand (n=1 neutral), 47 % core / 53 % ligands (n=2 neutral hole).

### 3.3 Bonding signature

Reduction contracts the shortest B–Al contact from 2.392 → 2.202 Å (n=1) and 2.459/2.460 → 2.253/2.253 Å (n=2), and the electronic ligand binding grows from −1.91 eV (n=1 neutral) to −3.33 eV (n=1 anion) and from −3.31 eV (n=2 neutral, both ligands) to −5.49 eV (n=2 anion) at the def2-SVP level (no BSSE). The ligands are Z-type acceptors: reduction strengthens the B←Al dative interaction.

### 3.4 Superatom (shell) interpretation

PAl12 has 41 valence electrons (1S²1P⁶1D¹⁰2S²1F¹⁴2P¹). Each B(C6F5)3 withdraws roughly one electron:

* n=0 neutral (2P¹): open shell, Jahn–Teller active (the icosahedron is a saddle) → distorted doublet minimum.
* n=0 anion (2P²): Hund-rule **triplet** ground state, icosahedral; the paired (singlet) state must distort to compete and ends up 0.178 eV higher.
* n=1 neutral (40 e): closed shell — clean minimum, largest neutral gap of the bare/mono series (2.30 eV).
* n=1 anion (41 e): open shell; the extra electron is ligand-centered.
* n=2 neutral (39 e): one hole in 2P, shared between core and ligands.
* n=2 anion (40 e): **closed shell** — largest frontier gap of the series (2.50 eV) and the largest electron affinity (4.01 eV).

Orbital gaps are reported as descriptors; the electron affinities above are total-energy observables and are the quantitative answer.

## 4. Conclusion

Ligation turns PAl12 from a modest 1.87 eV electron acceptor into a 3.19 eV (one ligand) and 4.01 eV (two ligands) acceptor. The first ligand contributes the larger increment (+1.32 eV) because it both withdraws charge and provides the dominant acceptor orbital; the second ligand adds a further +0.83 eV by providing an equivalent acceptor site while the added density is shared between the two ligands. The effect is not a simple electrostatic polarization: the anionic charge is physically transferred onto the fluorophenyl/boron framework, with corresponding strengthening of the B–Al dative bonds.

## 5. Uncertainties and scope limits

* Absolute values carry the PBE0-D3BJ/def2-TZVPD//def2-SVP method error; the spread against def2-SVP-based values is 0.10 / 0.01 / 0.08 eV for n = 0/1/2.
* No BSSE, anharmonicity, spin–orbit or finite-temperature corrections; single-determinant DFT only (no post-DFT benchmark).
* A broken-symmetry open-shell singlet for PAl12⁻ was not computed (RKS singlet vs UKS triplet comparison only).
* Only vertex-bound ligand motifs were carried to production level (xTB screening showed these to be preferred for the anions).
* Three xTB crashes, one frequency out-of-memory run and the AutoAux startup aborts for n=2 were resolved by reruns/alternative settings; no composition was dropped from the study.

## 6. Artifacts

* `outputs/orca_parsed.json` — consolidated energies/ZPEs/modes/orbitals/Mulliken data and the AEA analysis.
* `outputs/structures/` — the seven validated geometries (six ground states + the singlet excited state of PAl12⁻) and the atom mapping.
* `outputs/execution_jobs/…` — all ORCA/xTB input decks and raw logs (job IDs in `outputs/orca_registry.json` and `outputs/research_log.md`).
