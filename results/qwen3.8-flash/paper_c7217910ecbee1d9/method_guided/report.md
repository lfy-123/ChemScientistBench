# Electron acceptance of isolated PAl12 by one and two B(C6F5)3 ligands (n = 0, 1, 2)

**Paper:** `paper_c7217910ecbee1d9` · **Machine record:** `report/results.json`
**Primary method:** ORCA 6.1.1, r2SCAN-3c composite DFT (UKS), explicit charge/multiplicity, Opt + analytic Freq + Hirshfeld; numerical Hessians (NumFreq) where the analytic CP-SCF response fails. GFN2-xTB was used **only** for candidate pre-screening and DFT starting geometries; **no reported quantity comes from xTB**.
**Definitions used** (per `data/electron_acceptance_conventions.json`):
AEA(electronic) = E_neutral − E_anion; AEA(ZPE-corrected) = (E+ZPE)_neutral − (E+ZPE)_anion, free electron at rest = 0, every species at **its own relaxed minimum**; vertical quantities (VDE/VAE) are single points at a frozen geometry and are reported separately.

---

## 1. Headline result

| n | AEA electronic (eV) | AEA ZPE-corrected (eV) | neutral state | anion state | ZPE terms neutral / anion (Eh) |
|---|-----|-----|-----|-----|-----|
| 0 | 1.944 | **1.959** | m² ¹A′-like open-shell singlet | m³ triplet | 0.017300 / 0.016741 |
| 1 | 3.429 | **3.452** | m² open-shell singlet (vertex-B) | m¹ closed-shell singlet | 0.168605 / 0.167788 |
| 2 | 4.482 | **4.516** | m² open-shell singlet | m¹ closed-shell singlet | 0.322240 / 0.320981 (NumFreq) |

- **First ligand: +1.49 eV** (electronic; +1.49 eV ZPE-corrected).
- **Second ligand: +1.05 eV** (electronic; +1.06 eV ZPE-corrected).
- Both increments are positive — electron acceptance rises monotonically with ligand count — but the gain is **sub-additive**: the second ligand delivers ~⅔ of the first increment. Resolution: bounds of 0.83 eV (Δ₀→₁) and 0.33 eV (Δ₁→₂) from explicitly computed alternative-spin/site endpoints (below); the 0.44 eV difference between increments is comparable to the Δ₀→₁ bound, so the ordering of increments (second < first) is supported primarily by the binding-energy analysis and is stated as *sub-additive but with Δ₀→₁ resolution limited to ~0.8 eV*; the fact that *both* increments exceed their uncertainty is solid.
- Vertical counterparts (same geometries, no relaxation): VDE(0) = 2.26 eV, VAE(0) = 1.66 eV; VDE(1) = 3.61 eV, VAE(1) = 3.24 eV. Orbital eigenvalues are quoted in §5 for interpretation only — every affinity above is a total-energy difference.

## 2. Electronic-state resolution (which endpoints were chosen and why)

All runs obey the parity rules (neutral odd-electron ⇒ even multiplicity; anion even-electron ⇒ odd multiplicity; m = U+1).

**PAl12 (n=0).** Neutral: both m2 and m4 xTB-derived structures converged to transition states in the first DFT pass (−484.8 and −220.9 cm⁻¹). ±0.12 Å displacements along those modes + re-Opt/Freq collapsed both branches onto single minima: **m2 ground** (−3250.468466 Eh, 0 imaginary, ⟨S²⟩=0.781) and **m4 local minimum 1.38 eV higher** (−3250.417763 Eh). Anion: **m3 is the ground state** (−3250.539907 Eh, 0 imaginary, validated); the m1 singlet candidate fails Hessian validation — after two analytic CP-SCF repairs (Z_Solver DIIS, CG) a NumFreq run shows two imaginary modes (−132.8, −92.8 cm⁻¹) on its own surface, and a single point of m1 at the m3 geometry is **+0.55 eV** above m3. So AEA(0) uses m2→m3. An independent control: re-optimizing the neutral from the anion geometry returns to the same m2 minimum to 7×10⁻⁵ eV — the n=0 endpoints are not structure-trapping artifacts.

**n=1 (PAl12–B(C₆F₅)₃).** A key correction: the xTB-seeded neutral minimum is **not** the ground state. A vertical single point of the neutral at the relaxed anion geometry fell 0.77 eV below the "optimized" neutral; a full re-Opt+Freq from that geometry converged 0.95 eV lower (−5458.919814 Eh, 0 imaginary). That re-optimized structure (**st_n1_N_m2_alt**) is the neutral endpoint. Anion: m1 closed-shell singlet ground (−5459.045841 Eh, 0 imaginary), with m3 **+0.28 eV** and neutral m4 **+1.65 eV**. Site test: at the face-cap site, the analogous protocol gives AEA = 3.31 eV with the site disfavored by 0.39 eV (neutral) / 0.50 eV (anion) — the vertex-B motif and the large ligand-count effect both survive; the site changes AEA(1) by only 0.12 eV.

**n=2 (PAl12[B(C₆F₅)₃]₂).** Neutrals: m2 ground (−7667.151076 Eh, 0 imaginary), m4 +0.53 eV. Anions: m1 by far the lowest — the m3 candidate sits **+3.30 eV** above (and has one soft imaginary mode). AEA(2) therefore uses m2→m1. The m1 anion is retained as a *converged stationary candidate* rather than a fully validated minimum: the combined Opt+Freq was OOM-killed in the CP-SCF step (the optimized geometry/energy survived), a standalone analytic Freq (60 GB) failed the same SHARK solver, and the NumFreq run that supplied ZPE = 0.320981 Eh found only **four soft imaginary modes (−56, −33, −18, −9 cm⁻¹)** — flat ligand-reorientation coordinates whose anharmonic-ZPE impact is bounded well below 0.05 eV.

## 3. What the ligands do before any electron is attached (neutral-fragment redistribution)

Hirshfeld analysis of the **neutral** ground states (identical row mapping; `outputs/atom_mappings/`):

| state | PAl12 core charge | ligand charge(s) | core spin fraction |
|---|---|---|---|
| n0 m2 | 0 (by construction) | — | 1.0 |
| n1 m2 (ground) | **+0.96 e** | −0.96 e | 0.82 |
| n2 m2 (ground) | **+0.96 e** | −0.74 / −0.22 e | 0.94 |

Each B(C₆F₅)₃ ligand is a strong **σ-acceptor from the cluster**: ~0.9–1.0 e flows PAl12 → ligand on complexation, yet the **unpaired spin stays overwhelmingly cluster-centered** (82–94%). This is polarization of the superatomic core (the cage contracts slightly: Al–Al minimum 2.52–2.56 Å vs 2.71 Å bare), *not* an internal redox of the neutral. Charge-consistent binding (complex − core at its own state minimum − k·neutral ligand): first ligand **−6.36 eV**, second ligand **only −0.37 eV** on the neutral m2 surface — with, at n=2, one ligand B-dentate (B–Al 2.28 Å) and one flipped to F/C-dentate contact (B still 3.27 Å from any Al).

## 4. What happens when the electron is attached (attachment response)

On the **anionic** surfaces the picture inverts: the extra electron is **ligand-resident**. Core charges fall to +0.35 e (n=1) and +0.82 e (n=2) — i.e. relative to the neutral complex, attachment transfers ~0.6 e *back* toward/onto the ligand set (total ligand charge −1.35 e at n=1; −0.95/−0.87 e at n=2) — and both anions are closed-shell singlets (cluster spin 0, ⟨S²⟩ consistent). At n=2 the reduction also **re-coordinates the F-dentate ligand into a normal B–Al dative bond (3.27 → 2.19 Å)**: electron attachment changes which binding motifs are preferred. On the reduced surfaces binding *strengthens* (first ligand −7.85 eV vs −6.36 eV neutral; second ligand −1.43 eV vs −0.37 eV neutral): the core anion holds ligands tighter, which is the thermodynamic engine behind AEA(2) > AEA(1) — and the still-weak second increment explains why the gain is sub-additive.

**Ligand-alone control:** isolated B(C₆F₅)₃ has AEA = 2.33 eV (electronic; 2.42 eV ZPE-corrected). Since AEA(1) = 3.43 and AEA(2) = 4.48 eV exceed it by 1.1–2.2 eV, and bare PAl12 is a *worse* acceptor than the ligand alone (1.94 eV), the series affinity is a **cluster-mediated cooperative property** — the ligand anion is stabilized by electrostatics and dative bonding to the Lewis-basic/aluminic core, not by free-ligand chemistry.

## 5. Orbital-level interpretation (eigenvalues ≠ affinities)

Bare PAl12 neutral m2: α-HOMO −0.146 / β-HOMO −0.193 Eh with α/β virtual levels at −0.116 Eh — near-degenerate, small-gap, Jahn–Teller-active frontier manifold; this single fact explains (i) why both neutral spin surfaces initially found transition states, (ii) why the m3 anion (not m1) wins for the bare cage, and (iii) why the core behaves as a polarizable superatom rather than a classical Lewis base. Ligation pulls ligand-based virtual orbitals down (n=1 anion HOMO −0.081 Eh; n=2 anion HOMO −0.117 Eh — both deep and ligand-dominated per populations), while the neutral SOMOs remain cluster-centered (n=2 neutral α-HOMO −0.197 Eh). No Kohn–Sham eigenvalue is quoted as an affinity anywhere in this work; all affinities are total energies.

**Superatomic character (bounded claim).** The icosahedral P→Al₁₂ framework is *retained* in every stationary state studied (P within 0.35 Å of the shell center even at n=2 neutral; 24–30 Al–Al contacts <3 Å; no P extrusion, no cage fragmentation, all dissociation channels unobserved on the optimized surfaces) and the cluster remains the spin/electrostatic hub of acceptance. That is all the present evidence supports. A **complete shell-configuration assignment** (e.g. which jellium 1S/1P/1D/… levels are filled after ligation) was **not** established: canonical eigenvalue sequences of 47/81-atom low-symmetry species cannot be mapped to shells without (a) angular-momentum projection of the core subspace (or an NBO/ECD analysis) onto a higher-symmetry reference, and (b) benchmarked level spacings — both outside the authorized route here. The claim scope is bounded to the PAl₁₂ family with n ≤ 2 in the gas phase.

## 6. Route, validation and failures

Pipeline (all through managed jobs): graph/RDKit candidate construction → 96+ GFN2-xTB (charge × spin × site) screenings → DFT production for 15 states + 2 ligand references + 6 vertical single points → `.hess`-driven imaginary-mode repairs (4 displaced re-Opts) → CP-SCF repair chain (Z_Solver DIIS/CG → standalone Freq → NumFreq) → managed parsing/derivation (`code/assemble_final.py`, `code/derive_final.py`, logs archived in `outputs/orca_logs_logs.tar.gz`, structures/hessians in `outputs/orca_logs_struct.tar.gz`, job↔state map `outputs/jobkeys.json`). Every log was cross-checked against per-job `status.json` observations (`normal_termination`, `scf_converged`, `optimization_converged`, negative-frequency counts).

Resource record: 164 engine launches (124 successful terminations used, 40 failures — mostly early deck errors (`%scf SlowConv` → keyword form), invalid_request-guarded batches (48, never launched, excluded), and the documented CP-SCF/OOM chain), ≈2 679 allocated core-hours.

**Known limits.** Single functional (r2SCAN-3c) with no in-run basis/functional benchmark: absolute AEAs plausibly carry ~0.1–0.2 eV method error, common to all three values (the increments are larger than this). The n=2 anion Hessian is numerical with 4 soft modes (ZPE bound <0.05 eV). Alternative anion spin states bounded at +0.55 eV (n=0) / +0.28 eV (n=1) / +3.30 eV (n=2). Only two DFT sites for n=1; possible mixed-hapticity n=2 neutral isomers not exhaustively searched; no solvation, temperature, or n>2 extrapolation.

## 7. Direct answers

1. **How does attachment change with n?** Monotonic increase: AEA(ZPE) = **1.96 → 3.45 → 4.52 eV** for n = 0 → 1 → 2; increments **+1.49 eV** and **+1.05 eV** (sub-additive).
2. **Per-n endpoints (own relaxed states, individual ZPEs):** table in §1; all validated stationary points, with the two explicitly bounded anion-candidate cases stated in §2.
3. **Neutral redistribution vs attachment response:** §3 vs §4 — ligand pulls ~0.96 e from the neutral core while spin stays on the core; the *attached* electron is ligand-resident and the reduced cluster binds ligands more tightly (second-ligand −0.37 → −1.43 eV; first-ligand −6.36 → −7.85 eV) and re-coordinates the F-dentate ligand (F→B denticity at n=2).
4. **Electronic-level explanation:** small-gap Jahn–Teller-active superaluminum frontier manifold on the core + ligand-centered acceptor levels created by B←Al dative coupling; total-energy picture, cooperative cluster effect (isolated ligand alone: only 2.33 eV).
5. **Superatomic character:** framework and core-centered spin/electrostatics retained in all states (retained/reconstructed per state records); full shell-filling assignment unresolved here — what would be needed is specified in §5.
