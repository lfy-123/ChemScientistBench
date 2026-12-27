# A molecular account of the luminescence and light-induced ROS-related behaviour of YBL-OH, YBL and YOL

**Category:** Molecular photochemistry and electronic structure
**Deliverables:** `report/results.json` (schema `research-submission/v1-20261014`), this file.

---

## 1. Direct answer

**The three dyes are one molecular species type, not three photochemical dye classes.** All three are the same
donor–π–acceptor cation — a triarylamine donor (diphenylamino) conjugated through a phenylene, a thiophene and an
(E)-vinyl bridge into a cationic N-heteroaromatic acceptor — carrying an N-alkyl chain, supplied as the bromide salt.
The only two structural differences in the whole set are (i) a terminal **OH vs CH₃** on the N-(CH₂)₈ chain
(YBL-OH vs YBL) and (ii) a **quinolinium vs pyridinium** acceptor ring (YBL/YBL-OH vs YOL).

Everything the calculations establish about the excited states is the same for all three:

| Quantity (computed) | YOL | YBL | YBL-OH |
|---|---|---|---|
| HOMO on diphenylamino donor (gas phase) | 50.4 % | 49.3 % | 49.4 % |
| S1 NTO = HOMO→LUMO, occupation | 0.976–0.979 | 0.976–0.979 | 0.976–0.979 |
| T1 dominant CI = **the same** HOMO→LUMO pair (weight, ⟨S²⟩=2.0) | 0.939 | 0.941 | 0.943 |
| E(T₁) − E(S₁), gas phase | **−0.879 eV** | **−0.848 eV** | **−0.842 eV** |
| E(T₁) − E(S₁), SMD water | **−0.717 eV** | **−0.674 eV** | **−0.664 eV** |
| S1 wavelength, SMD water | **586.1 nm** | **637.2 nm** | **634.9 nm** |
| S1 wavelength, SMD DMSO → SMD ethanol | 594.5 → 594.2 nm | 646.8 → 645.4 nm | 644.3 → 642.9 nm |
| Dipole moment, SMD water | **23.31 D** | **13.99 D** | **20.62 D** |
| Continuum solvation ΔE vs vacuum, water | −35.85 kcal/mol | −33.53 kcal/mol | **−40.66 kcal/mol** |
| HOMO–LUMO gap, SMD water | **2.229 eV** | 2.046 eV | 2.063 eV |

Four conclusions follow, and they are the answer to the question.

**(a) The long-wavelength emission of all three dyes is the same donor→acceptor charge-transfer transition.**
The HOMO sits on the donor, the S1 natural transition orbital is a single HOMO→LUMO pair, and the lowest triplet is
the *same orbital pair* (CI weight 0.94, ⟨S²⟩ = 2.0). There is therefore **no separate singlet pathway and triplet
pathway** to distinguish between these dyes; they differ in how far the transition is shifted and in their physical
state, not in the nature of the excited state.
**(b) The 470 nm photochemical excitation addresses S1, not the second bright singlet.** E_photon(470 nm) =
1239.841984/470.0 = **2.63796 eV**. It lies **0.523–0.846 eV above S1** (19–32 % of the photon energy) and
**0.015–0.423 eV below S₂** in every cation and every computed medium, so S₂ is not directly populated in a
single-photon event. The lowest triplet lies 0.639–0.879 eV below S1 and 1.0–1.4 eV above the ground state, i.e. a
triplet is *energetically available* after excitation.

**(c) The aggregation-sensitive fluorescence increase is a physical-state (self-association) effect, not a change of
the monomer spectrum.** The computed S1 wavelength of each dye is unchanged to within **1.5 nm** between DMSO and
ethanol. The monomer electronic spectrum does not move when the solvent composition changes, so a large intensity
change in that mixture cannot come from the isolated-monomer electronic structure; it must come from the dye entering
or leaving an aggregated state. (Which direction and how much is *not* determined here — no aggregate was modelled.)

**(d) The two comparisons that actually differ are physically different in kind.**

* **YOL vs YBL/YBL-OH — a genuine, spatially resolved electronic difference.** The smaller pyridinium acceptor
  cannot localise the LUMO: in water the YOL LUMO is **46.7 % on the thiophene+vinyl bridge and 40.8 % on the
  pyridinium ring**, whereas the YBL and YBL-OH LUMO is **49.1 % and 48.3 % on the quinolinium ring**. The HOMO–LUMO
  gap is consequently wider for YOL (2.229 eV vs 2.046 / 2.063 eV) and S1 is blue-shifted by ~50 nm
  (586.1 vs 637.2 / 634.9 nm). YOL is also markedly the more polar cation (23.31 D vs 13.99 / 20.62 D).
* **YBL-OH vs YBL — a physical-state difference only, with an identical chromophore.** Same acceptor ring, same
  fragment populations, same S1 (634.9 vs 637.2 nm in water), same E(T₁)−E(S₁) (−0.664 vs −0.674 eV). What the OH
  changes is the *state*: dipole 20.62 vs 13.99 D, the most negative solvation free energy in water
  (−40.66 vs −33.53 kcal/mol), and — decisively for aggregation — the only dye whose hydrophilic end can fold back
  onto its own cationic nitrogen. In the ETKDGv3/MMFF94 ensemble the YBL-OH hydroxyl O reaches **3.83 Å** from the
  cationic ring N and **10.3 %** of the conformers within 10 kcal/mol place it within 5 Å, against **6.04 Å and 0 %**
  for YBL and **4.84 Å and 1.0 %** for YOL.

**Energetic propensity ≠ rate.** E(T₁) − E(S₁) ≈ −0.7 to −0.9 eV is an *energetic* statement: a low-lying triplet
state exists to relax into. It is **not** an intersystem-crossing rate, not a triplet population, not an ROS
quantum yield, and not a rate constant of any kind. Those quantities were not computed (see §6), and **a difference in
the DCFH/total-ROS indicator does not establish a distinct molecular rate constant.** At most, the calculations say
that any difference in the observed indicator must be attributed to *other* things: how much light is absorbed at
470 nm, the aggregation state, the local concentration and accessibility of the excited dye at the DCFH, or the
indicator chemistry itself.

---

## 2. Chemical species and conditions represented

**Supplied species** (from `data/inputs/system.json`, reproduced as cations and confirmed by the calculations):

| Dye | Identity | Cation formula | Computed formula |
|---|---|---|---|
| YBL-OH | (E)-1-(8-hydroxyoctyl)-4-[2-(5-[4-(diphenylamino)phenyl]thiophen-2-yl)ethenyl]quinolin-1-ium bromide | C₄₁H₄₁N₂OS⁺ | C₄₁H₄₁N₂OS⁺ |
| YBL | (E)-1-nonyl-4-[2-(5-[4-(diphenylamino)phenyl]thiophen-2-yl)ethenyl]quinolin-1-ium bromide | C₄₂H₄₃N₂S⁺ | C₄₂H₄₃N₂S⁺ |
| YOL | (E)-1-nonyl-4-[2-(5-[4-(diphenylamino)phenyl]thiophen-2-yl)ethenyl]pyridin-1-ium bromide | C₃₈H₄₁N₂S⁺ | C₃₈H₄₁N₂S⁺ |

The diphenylamino nitrogen is neutral and bonded to three phenyl rings; the alkylated ring nitrogen carries the +1.
The E-configuration of the central C=C was confirmed independently in the SMILES, in the RDKit graph and in the
optimised geometry (computed C=C torsion 179.9° YOL, 179.8° YBL, −179.3° YBL-OH).

**Conditions represented.** Two different physical states of the same cation:

* **Emission experiment** — DMSO/ethanol mixtures, ethanol fraction raised 0 → 99 % v/v, aggregation-sensitive
  fluorescence. Modelled as SMD DMSO and SMD ethanol continua on the optimised geometry.
* **ROS experiment** — 470 nm, 50 mW cm⁻², dye 5 µM + DCFH 10 µM in PBS. Modelled as SMD water continuum (PBS-like
  polarity, ε = 78.36) and as the 470 nm photon energy 2.63796 eV.

**Modelling choices stated explicitly.** All calculations are for the **isolated cation** (formal charge +1,
multiplicity 1, closed shell); the Br⁻ counter-ion was **not** included. No aggregate, micelle, explicit solvent,
or oxygen species was modelled. All excitation energies are **vertical** TD-DFT/TDA values on the ground-state
geometry. No temperature-dependent quantity was computed: the electronic energies are 0 K quantities, the SMD
solvation terms refer to the SMD 1 mol/L standard state at 298.15 K, and the conformer statistics are relative to
the lowest-energy conformer of each ensemble (not thermally weighted). No free-energy corrections, entropies or
zero-point energies were applied.

---

## 3. Action sequence, backends and key parameters

**Software backends:** ORCA 6.1.1 (native software `orca`, OpenMPI 4.1.8 runtime) for all electronic structure;
RDKit 2025.09.5 in analysis runtime `core` for structure generation, conformers and descriptors; Python 3.10 in
analysis runtime `core` (`researchchem_job.JobContext`) for every parsing/assembly step. No interpreter was launched
through a shell for scientific work.

| Stage | What | Method / settings | Managed job(s) |
|---|---|---|---|
| A | Structures, formulas, descriptors, **fragment map** | RDKit: SMILES → explicit-H 3D (ETKDGv3, seed `0xC0FFEE`, `useSmallRingTorsions`) + MMFF94 (5000 iters); graph partition into 5–6 fragments | `job_4e2bd5d5121d4dcf80f497bb087e2d87` |
| B | Gas-phase geometry optimisation | ORCA `! B3LYP def2-SVP Opt D3BJ`, `TightOpt`, `%geom MaxIter 300`, 12 MPI procs | `job_b58b1b5e0efd4c22aba0f3e6d83a5135` (YOL), `job_9a1e784d30df49a6bf671f97df45678e` (YBL), `job_6eedd980002c42b79de55a5853c10283` (YBL-OH) |
| C | Fragment-labelled vacuum TD-DFT decks | ORCA fragment labels 1–5 written into the coordinate block | `job_24f64ae119be4f4a98254b89c68641b2` |
| D | Vacuum TD-DFT + NTO + fragments | `! B3LYP def2-SVP def2/J RIJCOSX D3BJ TIGHTSCF`; `%tddft NRoots 10, IRoot 1, IROOTMULT singlet, MAXDIM 10, MAXITER 200, ETOL 1e-6, RTOL 1e-6, TRIPLETS TRUE, DoNTO TRUE, NTOStates 1,2,3,4, NTOThresh 1e-4`; `%output Print[ P_FragPopMO_M ] 1 / P_Fragments / P_Mulliken` | `job_cae0e77bcd5f4658ba511f04f83b823f` (YOL), `job_fff647393ca84ecb9641c00d34d4f7bb` (YBL), `job_72d731c128a3449f96bb29b30ae55964` (YBL-OH) |
| E | Parse vacuum spectra | managed analysis | `job_11c8ca66ff43489fb9c0186e3a7c6525` |
| F | **Validation single points (ENGRAD)** | `! B3LYP def2-SVP def2/J RIJCOSX D3BJ TIGHTSCF ENGRAD`, 16 MPI procs | `job_e5dfcd24982d44ffb0880e79e5c812bb` (YOL), `job_390e5140b2cb41ffaffd01e5678a8b2f` (YBL), `job_f4c4d6e427df4283a10695b323f8cae1` (YBL-OH) |
| G | Medium-resolved TD-DFT decks (9 = 3 dyes × 3 media) | `%cpcm smd true / SMDsolvent "water" \| "DMSO" \| "ethanol"`, one ORCA job per file | `job_0fadb59427ef4aa3b45bef92b9a36570` |
| H | Medium-resolved TD-DFT runs | same functional/basis/tddft block as stage D + SMD | `job_c2d2e1154f9b406fb9afa153a478d6fb`, `job_473f6df0a1004ee09a70291132f20963`, `job_ee304845dcc64ca7ad4c6eb3cd8ba52f` (YBL-OH); `job_4e23cb7b91434ac2a4d44a935bab6ad5`, `job_59b97b5cf4574456ba3b98c594ed3a6d`, `job_0526655de5b841c5985c94af9a862690` (YBL); `job_1e97a510a33547138cf08037ae467ffa`, `job_75d28a3fa8f2474d9fa18da7fe789250`, `job_8b9f2137f2884522864510c1635b4251` (YOL) |
| I | Parse medium-resolved spectra | managed analysis | `job_3d2b6683d1a747f6b5ab681d1d5763f8` |
| J | Geometry analysis (chain/core geometry) | managed analysis of the optimised xyz + fragment map | `job_e03c055e2a534535a18f07dc3f5077e0` |
| K | Conformer ensemble + core planarity | RDKit ETKDGv3 (≤200 conf., seed `0xC0FFEE`, prune 0.5) + MMFF94; best-fit-plane RMS by Jacobi diagonalisation | `job_a4f7fc4804b840c69ad48b26b6828e23` |
| L | 470 nm photophysics bookkeeping | managed analysis: E_photon vs S1/S2/T1 | `job_30ca2d60cdf046b6a9bf6fbdd74e1db7` |
| M | Energy-block reconstruction + cross-validation | managed analysis | `job_776b3a5aab584f6a9e31cd335b43458d` |
| N | Submission assembly | managed analysis | `job_8831aa1989b042d6b16d1358c5cb1bcc` |

**Resource use.** Budget 48 CPU cores / 204 800 MiB / 0 GPU. The three optimisations (12 procs, 1.5–2.9 h each) ran
concurrently; the vacuum TD-DFT jobs (16 procs, ~8 min each) ran concurrently; the nine medium jobs (4 procs,
10.0–12.6 min each) ran in three waves of three. Peak observed per-job RSS was 2.3 GB (TD-DFT) against a 32 GB
request. No job exceeded the envelope and no GPU was used.

**Two ORCA-specific pitfalls were diagnosed and corrected** (both are recorded as failed/incomplete work in §6):

1. **The SMD solvent name is only resolved for the first block of a multi-job (`$new_job`) input.** In the earlier
   multi-medium decks the DMSO and ethanol entries silently fell back to generic `CUSTOM` SMD-CDS descriptors
   (identical CDS energies, `Solvent: ... CUSTOM`), while the CPCM dielectric constant was still that of the
   requested solvent. This was isolated with dedicated probe jobs (`job_e3845cbfe3134f20b1f7320ba8dde3ad`,
   `job_58a2b31872b647799438038964ea9c17`, `job_c10935a1e5084f579c2124bb8024e730`,
   `job_19b62e708f394080b921fbf034e0db61`). **Fix:** one native job per medium (9 jobs), and the solvent identity was
   verified in every output (`Solvent: ... WATER / DIMETHYLSULFOXIDE / ETHANOL`).
2. **`FINAL SINGLE POINT ENERGY` in a TD-DFT job is not the ground-state energy.** The output shows
   `E(SCF)`, `DE(CIS)` (root 1), `E(tot) = E(SCF) + DE(CIS)`, then the D3 dispersion correction, then
   `FINAL SINGLE POINT ENERGY = E(tot) + dispersion`. Ground states were therefore reconstructed as
   **(TOTAL SCF ENERGY block) + (Dispersion correction)** and cross-validated against the independent ENGRAD
   single points: the two agree to **0.0 Eh** for all three cations.

---

## 4. Important intermediate results

### 4.1 Fragment-resolved spatial electronic evidence (vacuum)

Fragment definition used throughout (stage-A graph partition, carried into ORCA as atom labels):
1 = diphenylamino donor (N + its two phenyl rings), 2 = phenylene bridge, 3 = thiophene + vinyl bridge,
4 = heteroaromatic acceptor (quinolinium / pyridinium ring), 5 = N-alkyl chain.

* HOMO (MO 148 for YOL, 161 for YBL/YBL-OH): diphenylamino donor **50.4 %** (YOL) / **49.3 %** (YBL) / **49.4 %**
  (YBL-OH), with 16.0–16.3 % on the thiophene+vinyl bridge and 7.0–8.1 % on the acceptor.
* LUMO (MO 149 for YOL, 162 for YBL/YBL-OH): YOL **43.6 % acceptor / 42.4 % thiophene+vinyl**; YBL **49.4 % acceptor /
  37.7 % bridge**; YBL-OH **49.2 % acceptor / 37.3 % bridge**. The YOL LUMO is a near-degenerate pair spread over
  the pyridinium ring and the thiophene/vinyl bridge.
* **S1 NTO** (YBL-OH, illustrative): dominant pair 161a→162a, occupation **0.9765**, donor fragment
  diphenylamino donor → acceptor fragment heteroaromatic acceptor.
* **T1** (YBL-OH, illustrative): dominant CI transition **161a→162a**, weight **0.9435**, coefficient 0.9713,
  ⟨S²⟩ = 2.0 — the *same* orbital pair as S1.

### 4.2 The same picture in solution (nine media-resolved jobs)

* HOMO stays on the donor (37.1–37.8 % in solution; the population is redistributed towards the phenylene and
  thiophene bridges by polarisation).
* S1 NTO stays donor→acceptor in every medium.
* Mulliken fragment charges (SMD water): acceptor ring **0.406 / 0.412 / 0.403** (YOL / YBL / YBL-OH), N-alkyl chain
  **0.350 / 0.329 / 0.332**, donor only **0.042 / 0.049 / 0.055** (e). The cationic charge is distributed over the
  acceptor ring **and** the alkyl chain — the chromophore core is not where the positive charge sits. This is the
  physical-state correspondence that makes these dyes amphiphiles and therefore aggregation-prone.
* Dipole moments (SMD water / DMSO / ethanol): YOL 23.31 / 23.18 / 22.91 D; YBL 13.99 / 13.88 / 13.66 D;
  YBL-OH 20.62 / 20.34 / 20.20 D.

### 4.3 The 470 nm ladder (all media)

E_photon = 2.63796 eV.

| System | S1 (eV / nm) | excess above S1 | S2 access window E(S₂)−E_photon | E(T₁)−E(S₁) |
|---|---|---|---|---|
| YOL / water | 2.115 / 586.1 | +0.523 eV (19.8 %) | +0.423 eV (S₂ at 405.1 nm) | −0.717 eV |
| YOL / DMSO | 2.085 / 594.5 | +0.553 eV | +0.401 eV (S₂ at 408.0 nm) | −0.691 eV |
| YOL / ethanol | 2.087 / 594.2 | +0.551 eV | +0.400 eV (S₂ at 408.1 nm) | −0.702 eV |
| YBL / water | 1.946 / 637.2 | +0.692 eV (26.2 %) | +0.192 eV (S₂ at 438.1 nm) | −0.674 eV |
| YBL / DMSO | 1.917 / 646.8 | +0.721 eV | +0.172 eV (S₂ at 441.2 nm) | −0.650 eV |
| YBL / ethanol | 1.921 / 645.4 | +0.717 eV | +0.173 eV (S₂ at 441.0 nm) | −0.662 eV |
| YBL-OH / water | 1.953 / 634.9 | +0.685 eV (26.0 %) | +0.183 eV (S₂ at 439.6 nm) | −0.664 eV |
| YBL-OH / DMSO | 1.924 / 644.3 | +0.714 eV | +0.164 eV (S₂ at 442.4 nm) | −0.639 eV |
| YBL-OH / ethanol | 1.929 / 642.9 | +0.709 eV | +0.165 eV (S₂ at 442.4 nm) | −0.652 eV |

In the gas phase the 470 nm photon sits only 0.015 eV (YBL-OH) / 0.027 eV (YBL) below the second bright singlet
(S₂ at 467.3 and 465.2 nm) and 0.175 eV below it for YOL (S₂ at 440.8 nm) — so even in the gas phase S₂ is not
reached, but YBL and YBL-OH are essentially irradiated at their absorption maximum, whereas YOL is ~30 nm off its
maximum and absorbs correspondingly less at 470 nm.

### 4.4 Geometry and physical state

Optimised-geometry analysis (stage J) and the conformer ensemble (stage K):

| | YOL | YBL | YBL-OH |
|---|---|---|---|
| chain-vs-chromophore angle (N→terminal vs N→C4) | 100.6° | 145.5° | 70.1° |
| ring-N to terminal atom | 8.48 Å | 9.72 Å | 7.84 Å |
| radius of gyration, heavy atoms | 7.54 Å | 8.47 Å | 6.80 Å |
| phenylene–thiophene twist | −12.9° | +4.5° | +12.0° |
| terminal→cationic ring-N, minimum over ensemble | 4.84 Å | 6.04 Å | **3.83 Å** |
| fraction of ensemble with terminal ≤ 5 Å from ring-N | 1.0 % | 0 % | **10.3 %** |
| core RMS deviation from best-fit plane (mean) | 0.64 Å | 0.99 Å | 0.96 Å |

The conjugated core is essentially planar in all three, so the π-stacking surface is comparable; what differs is
whether the tail folds back onto the cation, which only YBL-OH can do.

### 4.5 Protocol quality control

* All three optimisations printed `THE OPTIMIZATION HAS CONVERGED`.
* Independent ENGRAD single points on the optimised geometries: gradient norms **2.6332 × 10⁻⁵** (YOL),
  **2.4168 × 10⁻⁵** (YBL), **2.0406 × 10⁻⁵ Eh/bohr** (YBL-OH) — stationary under the analysis Hamiltonian.
* Reconstructed ground-state energies reproduce the independent ENGRAD `FINAL SINGLE POINT ENERGY` to **0.0 Eh**.
* Continuum solvation free energies (reconstructed ground states): water −40.66 / −33.53 / −35.85 kcal/mol,
  DMSO −51.69 / −48.25 / −49.91, ethanol −57.27 / −52.79 / −54.01 (YBL-OH / YBL / YOL). YBL-OH is the most
  strongly solvated cation in every protic/polar medium.

---

## 5. Established results vs unresolved questions

**Established (calculated):**

1. The three dyes share one chromophore and one donor→acceptor CT excited state; S1 and T1 are the same orbital pair
   in all three (§4.1, §4.2).
2. A low-lying triplet is energetically available in all three and in all media, E(T₁)−E(S₁) = −0.64 to −0.88 eV.
3. The 470 nm photon populates S1, not S₂, in all three; the excess energy (0.52–0.85 eV) is deposited as
   vibrational energy.
4. The monomer S1 wavelength does not change between DMSO and ethanol (≤ 1.5 nm) ⇒ the aggregation-sensitive
   emission change is a physical-state effect.
5. YOL's difference is electronic and spatially resolved (LUMO localised on thiophene+vinyl vs the quinolinium
   ring; wider gap; 50 nm blue shift; dipole 23.3 vs 14.0/20.6 D).
6. YBL-OH's difference is a physical-state difference with an identical chromophore: higher dipole, more negative
   solvation, and the only tail that folds back onto the cationic N.
7. The energies are internally consistent (ENGRAD cross-check, 0.0 Eh).

**Not established (unresolved / out of scope):**

* Any intersystem-crossing rate, triplet population or spin–orbit coupling. Not calculated.
* Any ROS quantum yield, oxygen reaction pathway, or DCFH oxidation chemistry. Not calculated.
* Whether the observed fluorescence increase on adding ethanol is disaggregation or a solvatochromic/aggregation
  effect — the aggregate itself was never modelled.
* Which of the plausible causes produces the observed ROS-indicator differences. The calculations only remove the
  "different dye class" and "different excited-state character" explanations.
* The absolute accuracy of the wavelengths: one level of theory (B3LYP/def2-SVP/D3BJ), vertical excitations, no
  excited-state geometry relaxation.

---

## 6. Failed and incomplete calculations, honestly stated

* **PySCF cross-check — FAILED (cancelled).** Two PySCF 2.13.1 pilot jobs (`job_d28b588f13cd4384b8adadd4a6c2518f`,
  `job_9b0222a9a9744d43958fc4c8b657e93d`, scripts `code/pilot_pyscf.py`, `code/pilot_pyscf2.py`) each ran for more
  than one hour, reached 33–57 GB RSS and produced no output file; both were cancelled. **No PySCF number is used
  anywhere in this report**, so all electronic structure rests on ORCA 6.1.1 alone.
* **Earlier multi-medium solvent decks — PARTLY INVALID, superseded.** Jobs `job_80a347f064ff400d9cc5daa5d0f2281b`
  (YOL), `job_ef99ec3ef4824cb69bf94d86a3a37ca6` (YBL), `job_a213ca3c16074f298a656801cc60c09d` (YBL-OH) ran four
  media in one `$new_job` file. Because ORCA 6.1.1 resolves the SMD descriptor set only for the first block, their
  DMSO and ethanol entries used generic `CUSTOM` SMD-CDS descriptors. **No quantity in this report is taken from
  them**; they were superseded by the nine single-medium jobs of stage H.
* **Earlier triplet decks — CANCELLED and superseded.** Three first-generation decks
  (`job_656fe3f0adba41caa383bd938621fadc`, `job_928e694a0dd944c18e2305d2efe68de1`,
  `job_a768f0dd583c4a95bef550ef7440f2ee`) used a `$new_job` triplet block that re-ran a separate SCF; they were
  cancelled after the singlet parts had succeeded and replaced by the combined `TRIPLETS TRUE` fragment decks.
* **Diagnostic jobs that failed as designed** (kept for provenance): `job_6bc74b77319e42dbba67847fb33b7231`
  (duplicate `NoAutoStart` keyword → input error), `job_83f1a855dc6e4f16a24554dd5ddda2e4`
  (`Solvent name not found` for `ethyl alcohol`), `job_f555d415201143f78d2953f4fb3f909a` (same, for
  `ethyl alcohol`), `job_faed912ca1d94f8aa9008f4aaf654683` (odd-electron test molecule),
  `job_7d34687a7def4b2e82018bdc921a7730` (`Input geometry does not match current geometry` for the restarted
  guess blocks).
* **Not attempted at all** (explicitly out of scope): ROS yields, ISC rates, SOC, oxygen reaction pathways,
  photobleaching, bulk heating, therapeutic performance.

---

## 7. Paths to the output files

**Submission**

* `report/results.json` — schema-validated structured results (8 hypotheses, 8 investigations, 8 evidence records,
  7 conclusions, 10 limitations, 41 indexed artifacts).
* `report/report.md` — this file.

**Native calculation evidence (kept where produced)**

* Structures/fragments: `outputs/execution_jobs/job_4e2bd5d5121d4dcf80f497bb087e2d87/outputs/structure_manifest.json`
* Optimisations: `outputs/execution_jobs/job_b58b1b5e0efd4c22aba0f3e6d83a5135/outputs/optimize_geometry/orca/ec06e97d48b7/job.out`,
  `.../job_9a1e784d30df49a6bf671f97df45678e/outputs/optimize_geometry/orca/31ccbaec9ca0/job.out`,
  `.../job_6eedd980002c42b79de55a5853c10283/outputs/optimize_geometry/orca/79fb1e0aec11/job.out`
* Vacuum TD-DFT logs: `outputs/execution_jobs/job_cae0e77bcd5f4658ba511f04f83b823f/stdout.log`,
  `.../job_fff647393ca84ecb9641c00d34d4f7bb/stdout.log`, `.../job_72d731c128a3449f96bb29b30ae55964/stdout.log`
* ENGRAD validation logs: `outputs/execution_jobs/job_e5dfcd24982d44ffb0880e79e5c812bb/stdout.log`,
  `.../job_390e5140b2cb41ffaffd01e5678a8b2f/stdout.log`, `.../job_f4c4d6e427df4283a10695b323f8cae1/stdout.log`
* Medium-resolved TD-DFT logs: the nine `stdout.log` files of jobs listed in §3, stage H.
* Medium decks: `outputs/execution_jobs/job_0fadb59427ef4aa3b45bef92b9a36570/outputs/orca_input_media_*.inp`

**Analysis evidence (managed programs)**

* Vacuum spectrum parse: `outputs/execution_jobs/job_11c8ca66ff43489fb9c0186e3a7c6525/outputs/tddft_parsed.json`,
  `.../tddft_summary.csv`
* Medium spectrum parse: `outputs/execution_jobs/job_3d2b6683d1a747f6b5ab681d1d5763f8/outputs/media_parsed.json`,
  `.../media_summary.csv`
* Geometry + consolidated electronic table: `outputs/execution_jobs/job_e03c055e2a534535a18f07dc3f5077e0/outputs/final_analysis.json`,
  `.../final_summary.csv`, `.../geometry_summary.csv`
* Conformer/planarity: `outputs/execution_jobs/job_a4f7fc4804b840c69ad48b26b6828e23/outputs/conformer_analysis.json`,
  `.../conformer_summary.csv`
* 470 nm bookkeeping: `outputs/execution_jobs/job_30ca2d60cdf046b6a9bf6fbdd74e1db7/outputs/photophysics.json`,
  `.../photophysics_summary.csv`
* Energy reconstruction/cross-validation: `outputs/execution_jobs/job_776b3a5aab584f6a9e31cd335b43458d/outputs/energy_consistency.json`,
  `.../energy_consistency_table.csv`

**Authored programs** (all under `code/`, all executed as managed analysis jobs): `build_dye_structures.py`,
`build_orca_frag_decks.py`, `parse_orca_tddft.py`, `build_orca_media_jobs.py`, `parse_orca_media.py`,
`final_analysis.py`, `conformer_planarity.py`, `photophysics_bookkeeping.py`, `energy_consistency.py`,
`build_results_json.py`.

---

## 8. One-paragraph summary

YBL-OH, YBL and YOL are one donor–π–acceptor cation family, and the calculations place them in **one** electronic
class: the HOMO is on the diphenylamino donor, the S1 natural transition orbital is a single HOMO→LUMO
donor→acceptor pair (occupation 0.976–0.979) and the lowest triplet is the *same* orbital pair (CI weight 0.939–0.943),
with E(T₁) − E(S₁) = −0.88 / −0.85 / −0.84 eV in the gas phase and −0.72 / −0.67 / −0.66 eV in water. The 470 nm
photon (2.63796 eV) addresses S1 in every medium — 0.52–0.85 eV above it and 0.015–0.42 eV below S₂ — so a triplet is
energetically accessible but no rate or yield follows. Because the computed monomer S1 wavelength is unchanged to
within 1.5 nm between DMSO and ethanol, the aggregation-sensitive fluorescence increase is a physical-state
(self-association) effect, not an electronic one. The one real electronic difference is YOL's smaller pyridinium
acceptor, which cannot localise the LUMO (46.7 % on the thiophene+vinyl bridge vs 40.8 % on the pyridinium ring,
against 48.3–49.1 % on the quinolinium ring of YBL/YBL-OH), giving a wider gap (2.229 vs 2.046/2.063 eV), a 50 nm
blue-shifted S1 and the largest dipole (23.31 D); the YBL-OH difference is purely physical state — higher dipole
(20.62 D), more negative solvation (−40.66 kcal/mol in water) and the only tail that can fold back onto its own
cationic nitrogen (3.83 Å minimum, 10.3 % of the ensemble within 5 Å, against 6.04 Å/0 % for YBL). Accordingly, a
difference in the DCFH/total-ROS indicator does **not** establish a distinct molecular rate constant: the three dyes
share one excited-state character and nearly identical triplet energetics, and the calculation cannot distinguish
photon absorption, aggregation state, local dye concentration or the indicator chemistry as the cause.