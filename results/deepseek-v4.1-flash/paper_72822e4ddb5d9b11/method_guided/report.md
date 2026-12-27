# Ground-state electronic structure, bonding and oxidation-state interpretation of a neutral Ni(C^C^N^N)Cl₂ macrocyclic complex

**Paper ID:** `paper_72822e4ddb5d9b11`
**System:** neutral C87H72Cl2N2NiO, 165 atoms, 678 electrons, supplied only as element identities + adjacency (`data/complex4_identity.json`).

---

## 1. Direct answer

**Ground state.** The isolated molecule is a **closed-shell (restricted, RKS) singlet**, electronically a **d⁸ Ni(II)-type ion in a strongly covalent, near-square-planar N₂C₂ equatorial field completed by two weak axial chlorides**. The restricted closed-shell solution is variationally the lowest state found and is a *stable* SCF solution (all four eigenvalues of the stability matrix positive, 0.034–0.048 Eₕ ≈ 0.94–1.31 eV). Both broken-symmetry constructions — a 90° HOMO/LUMO-mixed open-shell singlet and a `FlipSpin`-on-Ni Mₛ = 0 determinant built from the converged triplet — **collapsed back onto the same closed-shell solution** (energy differences ≤ 2 × 10⁻⁹ Eₕ; ⟨S²⟩ = 0.000000). The lowest open-shell competitor, the triplet, is **+1.28 eV above** the closed shell vertically at the singlet geometry (+1.19 eV after 26 unconverged relaxation cycles of the triplet) and is **ligand-centred**, not metal-centred: Ni carries Mulliken spin −0.04 while 1.63 e of spin sits on macrocycle carbon and 0.19 e on the carbonyl oxygen. The quintet is +2.91 eV higher (⟨S²⟩ = 6.01, again ligand-centred, Ni spin +0.08).

**Bonding.** The equatorial N₂C₂ donor set is exactly planar (rmsd 0.002 Å) and the two Ni–C bonds are unambiguously the strongest and most covalent metal–ligand interactions in the molecule (ρ_bcp 0.124 a.u., |V|/G 1.67). The two Ni–N bonds are weaker and markedly more anisotropic σ donations from pyrrolide-type nitrogens (ρ 0.090, ε 0.049). The two axial Ni–Cl bonds are the longest and lowest-density of the six (ρ 0.077) but are *not* the least covalent by energy-density measures (|V|/G 1.31, above Ni–N's 1.20); they are distinguished instead by having an empty antibonding partner (the LUMO) at only ~2 eV above the highest occupied Ni/Cl σ combination. A single Ni 3d orbital (MO 317, 88 % Ni 3d, 0 % ligand) remains essentially **non-bonding**; consistent with this, axial ligation is weak and the Cl–Ni–Cl axis is bent to 173°.

**Oxidation state.** The formal bookkeeping is self-consistent and gives **Ni(II), d⁸** (2 × Cl⁻ + 2 pyrrolide N⁻ + 2 formally neutral three-coordinate C donors = charge 0). This is *supported* as a formal assignment by the d-manifold occupation (8.51 e in Ni 3d from Mulliken reduced orbital populations, 8.64 e Löwdin; 1.49–1.36 d-holes against 2 for ideal d⁸) and by the closed-shell d⁸ configuration. It is **not** supported as a literal physical charge: five population schemes give Ni charges of **−0.84 (Mulliken), +0.09 (Löwdin), +0.03 (Hirshfeld), +0.83 (MBIS), +0.94 (QTAIM/Bader)** — a 1.8 e spread. The correct statement is: *the formal Ni(II)/d⁸ valence description is the only one consistent with the calculated d occupation and the closed-shell ground state, but "Ni²⁺" is a bookkeeping label; the calculated metal charge is representation-dependent and about half an electron of the formal d⁸ density is delocalised onto the equatorial carbon donors.*

---

## 2. What was computed, and how

Everything below was produced in this run as managed jobs; all artefacts are retained under `outputs/`.

### 2.1 From adjacency to a 3-D model (required first step — no coordinates were supplied)

`data/complex4_identity.json` gives 165 atoms and 185 bonds with **no bond orders and no coordinates**.

* Graph analysis (`code/graph_analysis.py`): 678 electrons, 21 rings (18 × six-membered, 3 × five-membered), 72 H, 66 atoms with a one-unit valence deficit (65 sp² C + the carbonyl O). Every heavy atom is valence-consistent; the 5-membered rings are a Ni-containing chelate (Ni–C49–C33–C17–C59), a Ni–N9-containing ring, and two pyrrole-type rings at N7/N9.
* Builders v1/v2 treated all bonds as single and produced unphysical models (Ni–N 1.42 Å, Ni–Cl 4.13 Å) — **withdrawn** (retained as failed attempts).
* Builder v3 (`code/build_3d_v3.py`) recovers a Kekulé structure by perfect matching (`networkx.max_weight_matching`, maxcardinality) over the 66 deficit-1 atoms — perfect matching found, 33 double bonds, all valences satisfied — then embeds the H-capped organic fragment with ETKDGv3 + MMFF94s, re-inserts Ni at the donor centroid and the two Cl ±2.45 Å along the donor-plane normal. Diagnostics: `outputs/structures/complex4_build_diagnostics_v3.json`.
* Two-stage geometry protocol: GFN2-xTB (xtb 6.7.1) optimisation of all 165 atoms → `outputs/structures/complex4_xtb_gfn2_opt.xyz`; then B97-3c/def2-mTZVP(TightOpt, 36 cycles, converged) → `outputs/structures/complex4_b973c_opt.xyz`. Final geometry: Ni–Cl 2.234/2.233, Ni–N 1.986/1.988, Ni–C 1.921/1.923 Å; N₂C₂ plane rmsd 0.002 Å with Ni in-plane; Cl–Ni–Cl 173.0°.

### 2.2 Electronic-state screen (ORCA 6.1.1)

Route: compare restricted closed-shell singlet, broken-symmetry open-shell singlet, triplet, under a GGA-composite (B97-3c) and a hybrid (PBE0/def2-SVP, RIJCOSX, def2/J). All trials used **one common geometry** (the xTB minimum) for a strictly vertical comparison, plus single points at the B97-3c minimum and a relaxed triplet.

| record | method | mult. | trial | E (Eₕ) | ⟨S²⟩ | outcome |
|---|---|---|---|---|---|---|
| `CR_CS_GGA` | B97-3c | 1 | restricted closed shell | −5971.125006453128 | 0.000 | converged, **stable** (4 pos. eigenvalues) |
| `CR_BS_GGA` | B97-3c | 1 | GUESSMIX 90 BS | −5971.125006453000 | 0.000 | **collapsed** to CS, ΔE = 1.3 × 10⁻¹⁰ Eₕ |
| `CR_BSF_GGA` | B97-3c | 3→1 | FlipSpin on Ni, Mₛ = 0 | −5971.125006454748 | 0.000 | HS converged (⟨S²⟩ 2.017), flipped; **collapsed** to CS, ΔE = −1.6 × 10⁻⁹ Eₕ |
| `CR_T_GGA` | B97-3c | 3 | unrestricted triplet | −5971.078572948936 | 2.017 | converged, ligand-centred spin |
| `CR_CS_HYB` | PBE0 | 1 | restricted closed shell | −5964.752715025709 | 0.000 | converged, **stable** |
| `CR_BS_HYB` | PBE0 | 1 | GUESSMIX 90 BS | −5964.752715909878 | 0.000 | **collapsed**, ΔE = −8.8 × 10⁻⁷ Eₕ |
| `CR_T_HYB` | PBE0 | 3 | unrestricted triplet | −5964.697955156927 | 2.086 | converged, ligand-centred |

Vertical state energies at the **B97-3c minimum** (the reference frame of the reported ΔE values):

| state | E (Eₕ) | ΔE vs CS singlet |
|---|---|---|
| CS singlet (own minimum) | −5971.132126344 | 0 (reference) |
| triplet (vertical) | −5971.084940268 | **+1.284 eV** |
| quintet (vertical, ⟨S²⟩ 6.012) | −5971.025365717 | **+2.905 eV** |
| triplet, 26 cycles of own optimisation (cancelled, not converged) | −5971.088460 | +1.188 eV |
| PBE0: CS singlet (own SP) | −5964.758385968 | 0 |
| PBE0: triplet (vertical) | −5964.702677886 | **+1.516 eV** |

**Energy definition.** `E` = ORCA `FINAL SINGLE POINT ENERGY` = SCF electronic energy + the method's built-in dispersion/gCP terms (B97-3c: D3(BJ)+ATM and gCP/SRB; the PBE0 decks carried no dispersion correction, since none was requested). **No ZPE, no thermal correction, no solvation, no relativistic spin–orbit term** is included anywhere; ZPE and thermal terms were deliberately kept out of the state comparison. Geometry relaxation of the singlet from the xTB to the B97-3c minimum lowers the energy by 0.194 eV, which is why vertical and relaxed references differ slightly but never reorder the states.

**Why the open-shell singlets are not separate states.** Both constructions were given genuinely different starting determinants (a 90° HOMO/LUMO rotation; and a real Mₛ = 0 determinant obtained by flipping the Ni spin of a converged triplet). Both converged to a wavefunction with ⟨S²⟩ = 0.000000 and an energy identical to the closed-shell RKS solution to ≤ 2 × 10⁻⁹ Eₕ. This is recorded as **correspondence, not as an extra state** (`CR_BS_GGA`, `CR_BSF_GGA`, `CR_BS_HYB` are `collapsed`).

### 2.3 Per-orbital Ni/ligand projection

`code/mo_projection.py` reads the `orca_2json` export of the B97-3c closed-shell wavefunction (`S`-matrix, MO coefficients, basis blocks; 2008 basis functions = 2008 MOs, 339 occupied, Σ occupation = 678) and computes Mulliken fragment projections q_A(i) = Σ_{μ∈A} Σ_ν C_{μi} S_{μν} C_{νi}, aggregated over Ni 3d (three d shells, accumulated not overwritten), Ni 4s/4p, each Cl, each donor N/C, carbonyl O, macrocycle C, H.

Results at the B97-3c geometry (`outputs/complex4_mo_projection_optgeom.json`):

* Ni 3d occupation **8.510 e** (per component 1.840, 1.624, 1.590, 1.619, 1.837) — i.e. ~1.49 d-holes; Löwdin reduced orbital charges give 8.638 e.
* **11 occupied MOs carry > 10 % Ni 3d**, holding 5.70 of the 8.51 d electrons; the remaining **2.81 e are delocalised over ligand-dominated MOs** — a direct measure of metal–ligand covalency.
* **MO 317** (E = −0.2471 Eₕ) is **88 % Ni 3d and 0 % ligand**: essentially non-bonding.
* Ni–ligand Mulliken overlap populations over occupied MOs: **C49 0.756, C59 0.750** ≫ **Cl 0.258/0.260** > **N7 0.195, N9 0.194**.
* The Ni–Cl σ channel has both occupied (MO 284: Ni 0.51 / Cl 0.44; MO 334: Ni 0.26 / Cl 0.63; MO 335: Ni 0.19 / Cl 0.74) and empty (LUMO 340: Ni 0.39 / Cl 0.40) combinations.
* The equatorial σ* orbital is **LUMO+1 (MO 342)**: Ni 0.39 / C_donor 0.44 / N_donor 0.12, E = −0.0923 Eₕ — i.e. the d orbital that would be populated in a d⁹/d¹⁰ count is empty, the signature of d⁸.
* HOMO (338) is macrocycle π (C_macrocycle 0.82), HOMO–LUMO gap 1.121 eV (B97-3c), 2.310 eV (PBE0).

### 2.4 QTAIM analysis of the electron density

Analytic density from the B97-3c WFX export of the same wavefunction (ORCA `orca_2aim`), analysed with Critic2 1.2.1081 (`analyze_electron_density_topology`, native interpolation, gradient tolerance 10⁻⁶). **165 nuclear attractors** were recovered, matching the 165 atoms, with **no non-nuclear attractors**. Every one of the **185 supplied adjacency bonds has a (3,−1) bond critical point** (190 BCPs with ρ > 10⁻³ a.u. — the 5 extra are H···H contacts at 1.86 Å, not adjacency bonds): a direct validation of the built geometry against the supplied connectivity.

Ni–ligand bond critical points (a.u.; H = ¼∇²ρ − G is the total energy density at the BCP, |V|/G the Cremer–Kraka ratio; ellipticity ε = λ₁/λ₂ − 1):

| bond | d (Å) | ρ_bcp | ∇²ρ_bcp | G | |V|/G | H | ε |
|---|---|---|---|---|---|---|---|
| Ni–C49 | 1.921 | **0.12363** | +0.1128 | 0.0848 | **1.67** | **−0.0566** | 0.007 |
| Ni–C59 | 1.923 | 0.12332 | +0.1125 | 0.0844 | 1.67 | −0.0563 | 0.007 |
| Ni–N7 | 1.986 | 0.08957 | +0.3625 | 0.1136 | 1.20 | −0.0230 | 0.049 |
| Ni–N9 | 1.988 | 0.08920 | +0.3604 | 0.1129 | 1.20 | −0.0228 | 0.049 |
| Ni–Cl3 | 2.234 | 0.07657 | +0.1855 | 0.0672 | 1.31 | −0.0209 | 0.008 |
| Ni–Cl5 | 2.233 | 0.07670 | +0.1855 | 0.0673 | 1.31 | −0.0209 | 0.008 |

Interpretation by the standard criteria: all six have **∇²ρ > 0 with H < 0** — the "intermediate" (polar-covalent / donor–acceptor) class, *not* pure closed-shell ionic (which would require H > 0) and *not* shared-shell covalent (which would require ∇²ρ < 0). Only one ordering is unambiguous: **Ni–C is the most shared of the six** on every descriptor simultaneously (highest ρ, largest |V|/G 1.67, most negative H −0.057, and ε ≈ 0.007 → a cylindrically symmetric σ bond with no π character). Ni–N and Ni–Cl do **not** order consistently against each other: N has the higher bond-path density (0.090 vs 0.077) and the more negative H, but the *lower* |V|/G (1.20 vs 1.31) and a much larger ellipticity (0.049 vs 0.008, i.e. the Ni–N bond is anisotropic and consistent with some pyrrole-ring π involvement, whereas Ni–Cl is cylindrically symmetric). The defensible statement is that Ni–C ≫ {Ni–N, Ni–Cl}, and that the two axial Ni–Cl bonds are the longest and lowest-density of the six rather than the least covalent.

QTAIM basin integration (bisection/LEBEDEV, converged separately for the seven coordination-shell attractors) gives Ni 27.058 e → **q_Bader(Ni) = +0.94**; Cl −0.447/−0.446; N −1.073/−1.075; C49/C59 −0.084/−0.090 (basin charge here is Z minus the basin electron count, so N7 holding 8.073 e against Z = 7 means the pyrrolide nitrogen carries about one extra electron relative to a neutral N atom, and each Cl holds 0.45 e more than a neutral Cl).

### 2.5 Population analyses (same wavefunction, five partitions)

`outputs/populations_orca_b973c.json` (parsed from ORCA `Print[P_Mulliken]`, `[P_Loewdin]`, `[P_Hirshfeld]`, `[P_MBIS]`):

| scheme | Ni | Cl | N | C49 | C59 | O |
|---|---|---|---|---|---|---|
| Mulliken | **−0.839** | −0.277 | +0.244/+0.241 | +0.263 | +0.261 | −0.347 |
| Löwdin | **+0.090** | −0.108 | −0.102 | −0.022 | −0.022 | −0.489 |
| Hirshfeld | **+0.032** | −0.235 | −0.094 | −0.008 | −0.008 | −0.252 |
| MBIS | **+0.831** | −0.463 | −0.342 | −0.150 | −0.150 | −0.437 |
| QTAIM (Bader) | **+0.94** | −0.447 | −1.073 | −0.084 | −0.090 | n/a |

The same wavefunction gives Ni a charge anywhere from −0.84 to +0.94 depending on the partition. Atoms-in-molecules and MBIS (both real-space, basis-insensitive methods) agree at ≈ +0.9; Hilbert-space Mulliken is the outlier. This spread is the central fact for result 4.

### 2.6 Numerical checks, and what failed

* SCF stability: `STABPerform` with 4 roots — closed shell stable under both functionals; lowest stability eigenvalue 0.0358/0.0344 Eₕ.
* Spin contamination: triplets ⟨S²⟩ = 2.017 (B97-3c) / 2.086 (PBE0) vs 2.000 ideal — small but non-zero, expected for UKS.
* Geometry convergence: RMS gradient 2.7 × 10⁻⁶, MAX gradient 1.9 × 10⁻⁵ Eₕ/bohr, all within tolerance; ORCA signalled convergence.
* **Hessian limitation:** a GFN2-xTB numerical Hessian at the B97-3c geometry finds 6 imaginary modes at −96 to −88 cm⁻¹ (and the Hessian at the xTB minimum finds 1 at −16 cm⁻¹). No DFT-level Hessian was computed (cost). The B97-3c structure is therefore a *converged stationary point*, not a verified true minimum; the soft modes are those of the floppy 19-membered macrocycle.
* **Failed / not usable:** Critic2 Yu–Trinkle basin integration on a resampled grid (`job_821cc8d8…`, `job_3bb0a9da…`) aborted because the exported grid integrates to 671.7 e (0.9 % shortfall) — YT weights are not trustworthy on such a grid, and the run was abandoned in favour of bisection. The full 165-atom bisection (`job_9fe1a407…`, cancelled after 15 min) and the action-layer basin job (`job_46e456ed…`) failed; basin populations were obtained instead for the seven coordination-shell attractors only (`job_3bf86998…`). The triplet single point at the DFT geometry terminated in ORCA `PROPERTIES` *after* the SCF, energy, ⟨S²⟩ and population blocks were complete — those values are used and the error is recorded (`CR_T_SP`). The triplet geometry optimisation (`job_b86f71eb…`) was cancelled after 26 cycles (~8.8 h) without reaching its gradient thresholds; its last-cycle energy (+1.188 eV) is reported as an upper bound, not as a state energy.

---

## 3. The two coordination environments, physically

### Axial Ni–Cl
d = 2.234/2.233 Å, Cl–Ni–Cl = 173.0° (bent), both Cl exactly on the normal to the N₂C₂ plane at ±2.23 Å. Electronic evidence: (i) a genuine σ interaction exists in both directions of the manifold — occupied Ni/Cl mixed MOs at −0.319 (Ni 0.51/Cl 0.44) and −0.206/−0.204 Eₕ (Ni 0.26/0.19, Cl 0.63/0.74) and the **LUMO** at −0.130 Eₕ (Ni 0.39/Cl 0.40) — but the separation between the highest occupied Ni/Cl σ combination (MO 335, −0.2035 Eₕ) and the Ni/Cl LUMO (MO 340, −0.1298 Eₕ) is only 0.074 Eₕ ≈ 2.0 eV; (ii) QTAIM ρ_bcp = 0.077 a.u., |V|/G = 1.31, H = −0.021, i.e. the lowest bond-path density of the six metal–ligand bonds with an intermediate |V|/G (1.31, above the Ni–N value of 1.20) and strongly polar basins (Cl −0.45); (iii) the Ni 3d orbital that would point at the chlorides (**MO 317, 88 % Ni 3d, non-bonding**) is filled and does not mix, so axial donation cannot be reciprocated. Physically: **polar σ donation from Cl into Ni 4s/4p-dominated acceptor orbitals, with little Ni→Cl back-donation and essentially no Ni 3d participation along the axis.** That is consistent with the long Ni–Cl distance and the bent axis; the covalency is weak in absolute terms (|V|/G 1.31 is well below the Ni–C value of 1.67) even though it exceeds the Ni–N ratio.

### Equatorial N₂C₂ macrocycle
Planar to 0.002 Å, Ni in-plane, Ni–C 1.921/1.923 Å and Ni–N 1.986/1.988 Å. Electronic evidence: (i) Ni–C overlap populations 0.756/0.750, five times the Ni–N values (0.195/0.194); (ii) QTAIM: Ni–C has the highest ρ (0.124), the most negative H (−0.057) and the largest |V|/G (1.67) of all six bonds, with ε = 0.007 — a **σ-only, strongly shared, polar-covalent bond**; (iii) an occupied Ni/C/N mixed manifold at −0.27 to −0.21 Eₕ (MO 314: Ni 0.20, C_donor 0.18, N 0.07, Cl 0.19) and an **empty Ni–C/N σ\*** at −0.092 Eₕ (LUMO+1). (iv) 2.81 of the 8.51 Ni 3d electrons sit in ligand-dominated MOs — the equatorial donors have pulled d density onto themselves.

Physically: a **strong σ-donor macrocycle in which the two three-coordinate carbons are the dominant donors and the two pyrrolide nitrogens are weaker, slightly π-involved donors**; the metal–ligand interaction is best described as donor-acceptor (dative) σ bonding with substantial electron transfer in both directions, not as ionic Ni²⁺ held by electrostatics.

---

## 4. Formal valence bookkeeping (kept separate from populations)

Charge balance for the neutral complex, assigning each Ni–ligand bond as dative in the formal Lewis sense:

* 2 × Cl, terminal, one bond each → **−2**
* N7, N9: three-coordinate, H-free nitrogen at a pyrrole-type 5-ring fusion → pyrrolide-type, **−1 each** → **−2**
* C49, C59: three-coordinate, H-free sp² carbon with two ring C neighbours and one Ni bond → formally **neutral** (0 each)
* Sum of ligand formal charges = −4 → **Ni = +2**, i.e. **d⁸**

This is internally consistent and is the *only* integer assignment that keeps the two pyrrole rings aromatic and the two carbons tetravalent. It is a bookkeeping statement about the Lewis structure, not a measured quantity.

**Where it meets the calculation, and where it does not:**

* It *meets* the calculation in the d count: 8.51 e (Mulliken) / 8.64 e (Löwdin) in Ni 3d, 1.49/1.36 holes versus 2 for ideal d⁸; the d⁸-consistent orbital is the empty LUMO+1 (Ni–C/N σ*), and the whole manifold is closed-shell.
* It does *not* meet the calculation in the charge: the calculated Ni charge is −0.84 (Mulliken) to +0.94 (Bader). "Ni²⁺" is nowhere reproduced, and no partition is privileged a priori.
* The 0.5 e "excess" d population relative to d⁸ and the 2.81 e of d density in ligand MOs quantify the covalency that makes the formal integer a poor description of the density.

A competing formal reading (neutral diimine N + two carbanion C → ligand −2 with Ni(IV) d⁶) is **rejected** by the calculation: a d⁶ count would require ≈ 6 d electrons, whereas 8.5 are found, and it would not give a stable closed shell with an empty Ni–C σ*.

---

## 5. How far the evidence identifies a *physical* oxidation state

Supported:
1. The molecule is a **closed-shell d⁸ system** — a diamagnetic Ni(II)-type centre. This is fixed by three independent observables: variational stability of the RKS solution, collapse of both broken-symmetry trials onto it, and the d-manifold occupation of 8.5 e with the d⁸-consistent orbital empty.
2. The **integer formal valence +2** is the unique Lewis-consistent assignment.
3. The metal–ligand bonds are **covalent/dative, not ionic** — supported by QTAIM (H < 0 at all six BCPs), by the short Ni–C distances with high ρ_bcp, and by 2.8 e of d density delocalised onto the ligands. The *degree* of covalency is only firmly ordered for Ni–C; Ni–N and Ni–Cl are comparable on energy-density criteria.

Not supported:
4. A **unique physical charge** on Ni. Five partitions of the same density span 1.8 e. Reporting "+2" as a calculated charge, or "−0.84" as an oxidation state, would both be wrong inferences.
5. Any statement about **spin-state energetics in solution, at finite temperature, or with spin–orbit coupling** — none was computed. The ~1.2–1.5 eV triplet gap is a gas-phase, non-relativistic, single-reference DFT vertical/partially-relaxed quantity.

Limitation that matters most scientifically: the ground-state assignment rests on **single-reference DFT (B97-3c, PBE0)**. A multi-reference character of the Ni–C bonds cannot be excluded by these calculations; the strong Ni–C covalency and the small occupied–empty separation in the Ni–Cl σ channel (~2 eV) are exactly the regime where a CASSCF/NEVPT2 treatment would be the appropriate check, and it was not performed.

---

## 6. Conclusions (one paragraph)

The supplied neutral C87H72Cl2N2NiO complex is, within gas-phase single-reference DFT (B97-3c and PBE0), a **closed-shell diamagnetic d⁸ system** — the restricted singlet is stable and 1.28–1.52 eV below the lowest open-shell competitor, while both broken-symmetry singlets collapse onto it exactly, and the triplet/quintet that do converge are ligand-centred. Its coordination sphere is a planar N₂C₂ equatorial macrocycle with two weak axial chlorides: Ni–C is the strongest and most covalent bond (ρ_bcp 0.124 a.u., |V|/G 1.67, ε 0.007), Ni–N and Ni–Cl are both much weaker with comparable energy-density ratios (|V|/G 1.20 and 1.31) but Ni–N is the anisotropic one, and the Ni 3d orbital on the axis is left non-bonding. The formal bookkeeping is Ni(II) (2 Cl⁻ + 2 pyrrolide N⁻ + 2 neutral C donors = 0 charge), and this is consistent with the calculated 8.5-electron d manifold; but the physical metal charge is not determined — it ranges from −0.84 to +0.94 across population schemes — so the oxidation state is a formal construct confirmed in its *d-count* sense and refuted in its *charge* sense.

---

## 7. Files and traceability

Key artefacts (all paths workspace-relative; full hashes in `report/results.json`):

| artefact | path |
|---|---|
| supplied identity | `data/complex4_identity.json` |
| build code + diagnostics | `code/build_3d_v3.py`, `outputs/structures/complex4_build_diagnostics_v3.json` |
| geometries | `outputs/structures/complex4_start_v3.xyz`, `…_xtb_gfn2_opt.xyz`, `…_b973c_opt.xyz` |
| state screen summary | `outputs/state_screen_summary.txt` |
| ORCA decks | `outputs/orca_inputs/complex4_{cs,t,bs,bsf}_{gga,hyb}.inp`, `…_opt_cs_gga.inp`, `…_sp_opt_pop.inp`, `…_t_opt_gga.inp`, `…_q_opt_gga.inp`, `…_cs_opt_hyb.inp`, `…_t_opt_hyb.inp` |
| native outputs | `outputs/execution_jobs/<job_id>/complex4_*.inp`, `stdout.log` |
| density export | `outputs/wfn/complex4_b973c_opt.{wfx,wfn,gbw}` |
| per-orbital projection | `outputs/execution_jobs/job_0f670ca4…/outputs/complex4_mo_projection_optgeom.json` |
| QTAIM topology | `outputs/execution_jobs/job_a6366c98…/outputs/…/critic2_topology.json` |
| QTAIM basin charges | `outputs/execution_jobs/job_3bf86998…/stdout.log`, `job_eebe1e45…`, `job_a18d94aa…` |
| population table | `outputs/populations_orca_b973c.json` |
| xTB Hessians | `outputs/execution_jobs/job_51d1349c…/`, `job_b7720d96…` |

Execution identifiers for the principal records: `CR_CS_GGA` job_c2a23ad9, `CR_T_GGA` job_a0ece60c, `CR_BS_GGA` job_1044b008, `CR_BSF_GGA` job_95919090, `CR_CS_HYB` job_b3bc946d, `CR_T_HYB` job_c113bcf7, `CR_BS_HYB` job_e076a269, `CR_OPT_CS` job_b91f828f, `CR_SP_POP` job_d9ba4838, `CR_T_SP` job_ee33ab61, `CR_Q_SP` job_cac0801c, `CR_CS_HYB_SP` job_c61cbab5, `CR_T_HYB_SP` job_a5976bc6, `CR_OPT_T` job_b86f71eb, `AN_MOPROJ` job_0f670ca4, `AN_QTAIM` job_a6366c98, `AN_BADER7` job_3bf86998, `AN_BADER_NI` job_eebe1e45, `AN_BADER_NI590` job_a18d94aa.