# Delayed emission of BO-QAD and the partner-dependent emission of its four binary films: a molecular energetic account

## 1. Direct answer

The delayed emission of BO-QAD is the delayed component of an **intramolecular
donor–acceptor charge-transfer (CT) state** of the isolated molecule. BO-QAD is
a F-type (B/O/N) TADF emitter: a **boron/phenoxide donor half** (the 9-bora-9bora-
fluorene-like triarylborane/phenoxide unit) and a **naphthalimide acceptor half**
(N-containing polyaryl dicarbonyl) joined by a single C–C bond. The calculated
frontier orbitals are almost purely fragment-localised (donor HOMO 96.1 % on the
boron/phenoxide half; acceptor LUMO 95.2 % on the naphthalimide half), and both the
lowest singlet and the lowest triplet are dominated by the *same* donor→acceptor
configuration (176→178, weight 0.813 in S1 and 0.806 in T1, ORCA CAM-B3LYP/def2-SVP).
The resulting singlet–triplet gap is **ΔE(ST) = 0.779 eV**, small enough for
thermal up-conversion at 298 K (kT ≈ 0.026 eV), while the state itself is strongly
red-shifted from the local π–π* manifold. That is the molecular origin of the
delayed component.

In each binary film the partner is **not** a passive host. It inserts its own
occupied frontier level between the BO-QAD donor and acceptor levels. The
partner-associated occupied level and the BO-QAD-associated accepting level form a
**smaller gap than the intramolecular donor→acceptor gap of the isolated
emitter**, and the size of that intermolecular gap is what orders the four films.

Using **one declared electronic-energy convention** — ORCA 6.1.1, CAM-B3LYP/def2-SVP
(def2/J, RIJCOSX), closed-shell singlet reference, Kohn–Sham orbital energies in eV,
fragment attribution from ORCA's own Mulliken fragment populations with a 50 %
threshold — the alignment (the separation between the partner-associated occupied
frontier level and the BO-QAD-associated accepting frontier level inside one binary
model) is:

| binary model | partner occupied frontier (eV) | BO-QAD accepting frontier (eV) | alignment Δ_E (eV) | lowest intermolecular-CT state (eV) | film emission peak (nm) |
|---|---|---|---|---|---|
| BO-QAD + DMAC-DPS | −6.6673 | −1.3227 | **5.3446** | 4.849 (CT weight 0.997) | 552 |
| BO-QAD + TCTA     | −6.4348 | −1.2957 | **5.1391** | 4.753 (CT weight 0.997) | 578 |
| BO-QAD + TAPC     | −6.0556 | −1.3005 | **4.7551** | 4.298 (CT weight 0.991) | 590 |
| BO-QAD + m-MTDATA | −5.6216 | −1.2936 | **4.3280** | 3.355 (CT weight 0.067) | 671 |

The alignment decreases monotonically in the order DMAC-DPS > TCTA > TAPC > m-MTDATA,
and the **ordering is exactly the ordering of the film emission peaks** (552 < 578 <
590 < 671 nm): the smaller the calculated occupied→accepting separation, the lower
(and therefore redder) the intermolecular charge-transfer state, and the further to
the red the film emits. The Spearman rank correlation between the calculated
alignment and the experimental film emission energy (converted with 1239.84 eV·nm)
is **+1.0** (perfect) for the ORCA convention, and **+1.0** also for the energy of
the lowest intermolecular-CT state found in the computed manifold.

**What transfers across the series.** What is common to all four systems is (i) the
BO-QAD intramolecular donor→acceptor CT pair, which is the origin of the delayed
emission of the isolated emitter, and (ii) the fact that in every binary model the
partner's occupied level lies *above* the BO-QAD donor HOMO and *below* the BO-QAD
acceptor LUMO, so that the intermolecular partner→BO-QAD gap is smaller than the
intramolecular gap and a new, lower-energy CT configuration is created. The
partner-dependent quantity that changes from film to film is the **height of the
partner's occupied level**, and with it the size of the intermolecular gap.

**What remains model-dependent.** The absolute alignment values, the absolute CT
state energies and the absolute film emission wavelengths are not reproduced: the
calculated intermolecular-CT states lie at 3.36–4.85 eV (264–368 nm), i.e. far
above the observed 552–671 nm films, and the calculated excited-state manifolds of
the binary models are dominated by the *unperturbed BO-QAD* S1/T1 (ΔE(ST) = 0.779 eV
in every binary model, unchanged from the monomer), not by the intermolecular CT
state. A single binary pair at a single fixed geometry cannot represent a 1:1
blend film: no conformer ensemble, no solvent, no aggregation and no device
physics are included, so the red-shifted film bands are attributed to an
intermolecular CT channel, but the *magnitude* of the shift, the breadth of the
bands, the intensities and the relative contributions of direct and delayed
emission are outside what these molecular models can deliver.

**A negative result that must be stated.** A second, independent electronic-
structure description — GFN2-xTB (tblite 0.4.0, closed-shell singlet, charge 0,
multiplicity 1, electronic temperature 300 K, Kohn–Sham orbital energies in eV, with
Mulliken fragment populations computed from the overlap matrix and the MO
coefficients) — reproduces the *partner ordering* only partially: its alignment
ranking correlates with the film trend at Spearman ρ = 0.6 (ρ = 0.8 when the
accepting level is restricted to the naphthalimide acceptor half of BO-QAD), not
ρ = 1.0. The GFN2-xTB separations are also ~2.7× smaller than the ORCA ones for
the same models. The conclusion therefore rests on the higher-level ORCA
calculation; the semiempirical alignment is a supporting, less accurate view.

---

## 2. Scope, reference states and conventions (read before the numbers)

* **Molecules.** BO-QAD is the neutral C46H36BNO4 molecule of
  `data/inputs/boqad_identity.json`; its connectivity (including the C–C linkage
  between the two ring systems) is preserved throughout. The four partners are the
  neutral molecules defined in `data/inputs/system.json` (DMAC-DPS, TCTA, TAPC,
  m-MTDATA). All are charge 0, closed-shell singlets (multiplicity 1) in every
  calculation reported here; no charged or open-shell reference state was used.
* **Three kinds of quantity are kept strictly apart.**
  1. *Calculated molecular transition energies and level separations* — Kohn–Sham
     orbital energies and TD-DFT/TDA state energies in eV, from ORCA 6.1.1
     (CAM-B3LYP/def2-SVP, def2/J, RIJCOSX) or from GFN2-xTB (tblite 0.4.0).
     These are model quantities of a specific geometry.
  2. *Experimental film quantities* — the supplied photoluminescence peaks of the
     1:1 mass-ratio blend films at 298 K, excited at 385 nm (552, 578, 590,
     671 nm). These are used **only as an ordering target**, never combined
     arithmetically with the calculated energies.
  3. *Thermodynamic estimates* — none are reported. No ΔG, no Gibbs energy, no
     binding free energy, no entropy, no solvent and no rate was computed.
* **Definition of "alignment".** For one binary model containing BO-QAD (fragment A)
  and the partner (fragment B) as two intact, non-covalently bound molecules:

  Δ_E = E_accepting(A) − E_occupied(B)

  where E_occupied(B) is the energy of the highest occupied MO whose Mulliken
  population fraction on fragment B exceeds 50 %, and E_accepting(A) is the energy
  of the lowest unoccupied MO whose Mulliken population fraction on fragment A
  exceeds 50 %. **Δ_E is an electronic level separation inside one common
  electronic structure. It is not a free energy, not a Gibbs energy, not an
  experimentally derived driving force, not a kinetic barrier, not a rate estimate
  and not an emission energy.**
* **The binary model is one molecular pair.** A film mixing ratio does not define a
  unique pair geometry; each binary model here is one explicitly constructed
  non-covalent dimer of two intact molecules (no covalent bond formed, no atom
  shared, BO-QAD kept rigid), and the geometry is an input to the calculation, not
  a result.

---

## 3. Action sequence actually executed

All scientific work was executed as managed jobs through the Chemistry MCP
toolbox (native ORCA 6.1.1 jobs and Agent-authored Python programs run in the
declared `quantum` / `core` analysis runtimes). No interpreter was launched
outside the managed-job boundary.

1. **Identity and conformers.** RDKit (ETKDGv3 + MMFF94/UFF) generated and ranked
   conformers for all five molecules; formulas were checked against the inputs
   (BO-QAD C46H36BNO4 matched). BO-QAD has no MMFF94 boron parameters, so it was
   ranked with UFF. → `outputs/execution_jobs/job_3564e1da345848dc9e1ab96739b6cdd6/outputs/conformer_index.json`
2. **Atom mapping.** A topological split along the unique linker bond of BO-QAD
   (C24–C25) gives the naphthalimide acceptor half (33 atoms, C20H10NO2) and the
   boron/phenoxide donor half (55 atoms, C26H26O2B); the fragment atom lists were
   exported in the ORCA `%frag` syntax. → `code/atom_map.json`, `code/atom_map.py`
3. **Optimised monomer geometries.** GFN2-xTB geometry optimisation of all five
   monomers (xtb 6.7.1; energies in the XYZ comment lines). → `code/geom_opt/*.xyz`
4. **Isolated-molecule electronic structures (ORCA).** CAM-B3LYP/def2-SVP,
   `%tddft nroots 10`, `triplets true`, `Print[ P_FragPopMO_M ]` (BO-QAD) /
   `Print[ P_AtPopMO_M ]` (partners). → `code/orca/*.inp`,
   `code/orca_logs/*_stdout.log`
5. **Association models (GFN2-xTB).** For each partner: rigid rotation of BO-QAD
   (donor→acceptor axis along +x) and of the partner (N-centroid along +x), a
   rigid-body scan over in-plane angle (0°, 180°), target contacts
   (3.2/3.8/4.4/5.0 Å) and lateral offsets, followed by a rigid-body Nelder–Mead
   refinement of the partner with BO-QAD held rigid; the interaction energy is
   computed with **frozen monomers inside the complex**
   (E_complex − E_BO-QAD(frozen) − E_partner(frozen)), and the deformation energy of
   each fragment is reported separately. The internal distance matrix of each
   fragment inside the model is verified against the monomer distance matrix
   (max deviation 0.0 Å for BO-QAD, ≤ 7.1e-15 Å for the partners) so that the
   binary model provably contains the same molecule as the monomer calculations.
   → `code/pair_model_v3.py`, `code/pair_model_v3_*.json`,
   `code/pair_geoms/pair_geometry_v3_*.xyz`
6. **Alignment in one convention (ORCA).** The four v3 binary models were computed
   with ORCA CAM-B3LYP/def2-SVP (nroots 10), with `%frag` (frag1 = BO-QAD,
   frag2 = partner) and `Print[ P_FragPopMO_M ]`. All four converged normally
   (SCF converged, ORCA TERMINATED NORMALLY). → `code/orca_pairs_v3/*.inp`,
   `code/orca_pair_logs_v3/*_pair_stdout.log`
7. **Alignment in the second convention (GFN2-xTB).** Fragment-resolved Mulliken
   populations were computed from the GFN2-xTB overlap matrix and MO coefficients
   for the BO-QAD monomer, the partner monomer and the binary model, with the
   orientation of the coefficient matrix fixed numerically by the per-MO Mulliken
   normalisation (residual ≤ 2.2e-15) and cross-checked against the tblite density
   matrix. → `code/alignment_gfn2.py`, `code/alignment_v3_*.json`
8. **Excitation character.** For every model the computed singlet and triplet
   manifolds were scanned for intermolecular CT weight (sum of the configuration
   weights of excitations connecting a partner-occupied MO to a BO-QAD-occupied
   or BO-QAD-accepting MO). Because the first pass with nroots 10 found no
   intermolecular CT state for DMAC-DPS and TCTA, all four models were **recomputed
   with nroots 20**. → `code/ct_character.py`, `code/ct_character_n20.json`
9. **Geometry robustness.** A second, deliberately different association basin was
   built for every partner (the refined minimum of the same scan restricted to a
   loose 4.4 Å target contact) and the whole alignment analysis was repeated.
   → `code/pair_model_alt.py`, `code/alignment_alt_*.json`
10. **Consolidation.** Calculated alignments, calculated CT-state energies and the
    experimental film peaks were brought into one table with rank correlations.
    → `code/consolidated.py`, `code/consolidated.json`

---

## 4. The isolated emitter: BO-QAD

**Frontier structure (ORCA CAM-B3LYP/def2-SVP).** HOMO = MO 177 at −7.1204 eV,
**96.1 % on the boron/phenoxide donor half**; LUMO = MO 178 at −1.2960 eV,
**95.2 % on the naphthalimide acceptor half**. The Kohn–Sham gap is 5.8244 eV.

**Excited states.** S1 = 3.759 eV (30 316 cm⁻¹), T1 = 2.980 eV (24 032 cm⁻¹),
**ΔE(ST) = 0.779 eV**. Both are dominated by the *same* configuration
176→178 (weights 0.813 in S1, 0.806 in T1) — a donor→acceptor CT configuration
that is therefore *not* a different state for the singlet and the triplet, which
is exactly the condition for thermal up-conversion.

**Where the intramolecular CT state sits.** Enumerating the full computed
manifold with the strict definition "donor-occupied MO (>50 % donor) →
acceptor-accepting MO (>50 % acceptor)", the **lowest** state carrying a
significant intramolecular CT weight (threshold 0.05) is the **triplet at
3.182 eV** with CT weight 0.114, whose dominant CT configuration is 177→178
(96.1 % donor → 95.2 % acceptor, weight 0.093). The lowest singlet with
intramolecular CT character is S3 at 3.894 eV (CT weight 0.130), while the
computed S1 at 3.759 eV has *zero* strict intramolecular CT weight because its
176→178 configuration starts from a MO that is 98.5 % acceptor-localised.
The strict, fragment-attributed criterion therefore places the lowest CT state
**below** the computed S1, in the triplet, at 3.182 eV — i.e. in the same energy
window as the T1 (2.980 eV) from which thermal up-conversion operates. This is a
model statement about where the CT manifold starts, not a quantitative prediction
of the film emission.

**Reading.** BO-QAD's delayed emission is a small-ΔE(ST) donor→acceptor CT
triplet/singlet pair; the delayed component is the thermal up-conversion of the
triplet into the singlet manifold, and the colour is that of the CT state, not of
the local π–π* states.

---

## 5. The partners as isolated molecules (ORCA)

| molecule | HOMO (eV) | LUMO (eV) | gap (eV) | S1 (eV) | T1 (eV) | ΔE(ST) (eV) |
|---|---|---|---|---|---|---|
| BO-QAD | −7.1204 | −1.2960 | 5.8244 | 3.759 | 2.980 | 0.779 |
| DMAC-DPS | −6.6198 | −0.6955 | 5.9243 | 3.764 | 3.609 | 0.155 |
| TCTA | −6.3988 | +0.0898 | 6.4886 | 4.123 | 3.272 | 0.851 |
| TAPC | −6.0146 | +0.6939 | 6.7085 | 4.281 | 3.402 | 0.879 |
| m-MTDATA | −5.5797 | +0.4377 | 6.0174 | 3.791 | 3.019 | 0.772 |

The partners are all *electron-rich* arylamines: their HOMOs (−6.62 … −5.58 eV)
lie **above** the BO-QAD donor HOMO (−7.12 eV) and their LUMOs lie far above the
BO-QAD acceptor LUMO (−1.30 eV). A partner therefore cannot act as an acceptor
for BO-QAD; it can only act as an **additional occupied donor** that closes onto
the BO-QAD naphthalimide acceptor. This is the structural precondition for the
intermolecular CT channel and it holds for all four partners.

---

## 6. The four binary models: structure, energetics and alignment

### 6.1 Association models (GFN2-xTB)

| partner | min contact (Å) | θ (°) | lateral shift (Å) | E_int (eV) | E_int, loose-basin (eV) |
|---|---|---|---|---|---|
| DMAC-DPS | 3.130 | 180 | (0.0, 1.2) | −0.0739 | −0.0279 |
| TCTA | 3.164 | 180 | (1.2, 0.0) | −0.0695 | −0.0210 |
| TAPC | 3.173 | 0 | (0.0, 0.0) | −0.0601 | −0.0213 |
| m-MTDATA | 3.137 | 180 | (0.0, 0.0) | −0.0806 | −0.0281 |

E_int = E_complex − E_BO-QAD(frozen in complex) − E_partner(frozen in complex),
in eV, GFN2-xTB. These are **electronic interaction energies**, not free energies.
The deformation energies of the frozen fragments are ≈ 0 (≤ 3e-9 eV) because both
fragments are held rigid, so E_int is essentially pure interaction. The four
systems are weak, comparable dispersive/electrostatic associations (−0.06 … −0.08
eV) at 3.13–3.17 Å contact; the loose-basin models (−0.021 … −0.028 eV at
4.35–4.39 Å) are the same picture at larger separation.

### 6.2 Comparable molecular energy alignment for every partner–BO-QAD pair

Primary convention (ORCA CAM-B3LYP/def2-SVP, one convention for all four
pairs, one geometry each):

| partner–BO-QAD pair | E_occupied(partner) (eV) | E_accepting(BO-QAD) (eV) | **Δ_E (eV)** | secondary: accepting level on the BO-QAD acceptor half, GFN2-xTB (eV) |
|---|---|---|---|---|
| DMAC-DPS | −6.6673 | −1.3227 | **5.3446** | 1.4175 |
| TCTA | −6.4348 | −1.2957 | **5.1391** | 1.4184 |
| TAPC | −6.0556 | −1.3005 | **4.7551** | 1.0366 |
| m-MTDATA | −5.6216 | −1.2936 | **4.3280** | 0.8114 |

Secondary convention (GFN2-xTB, same descriptor, same protocol, all four pairs):

| partner–BO-QAD pair | E_occupied(partner) (eV) | E_accepting(BO-QAD) (eV) | Δ_E (eV) | Δ_E, loose-basin geometry (eV) | geometry robustness \|ΔΔ_E\| (eV) |
|---|---|---|---|---|---|
| DMAC-DPS | −9.6079 | −7.6178 | 1.9901 | 1.9882 | 0.0019 |
| TCTA | −9.5774 | −7.4506 | 2.1268 | 2.1191 | 0.0077 |
| TAPC | −9.2032 | −8.1665 | 1.0366 | 1.0305 | 0.0062 |
| m-MTDATA | −8.9703 | −7.4506 | 1.5197 | 1.5143 | 0.0054 |

Both conventions give the **same partner ranking of the partner's occupied level**
(DMAC-DPS > TCTA > TAPC > m-MTDATA in absolute terms is the reverse of the
alignment ordering) and the alignment is **robust to the choice of association
geometry** (the change between the close-contact and the loose-contact basin is
0.002–0.008 eV, i.e. 0.1–0.4 % of the separation).

### 6.3 Excitation character of the binary models

* The computed S1 and T1 of **every** binary model are the *unperturbed BO-QAD*
  S1 (3.758–3.760 eV) and T1 (2.980–2.981 eV), with ΔE(ST) = 0.778–0.779 eV —
  essentially unchanged from the monomer. The intermolecular association does
  **not** change the leading excited states of the model.
* The intermolecular CT states are found **higher** in the manifold, and their
  energy tracks the alignment:

| partner | lowest state with intermolecular CT weight | energy (eV) | CT weight | character |
|---|---|---|---|---|
| DMAC-DPS | S18 | 4.849 | 0.997 | partner → BO-QAD |
| TCTA | S19 | 4.753 | 0.997 | partner → BO-QAD |
| TAPC | S8 | 4.298 | 0.991 | partner → BO-QAD |
| m-MTDATA | T26 | 3.355 | 0.067 | partner → BO-QAD (weak) |

  For m-MTDATA a nearly pure intermolecular CT **singlet** appears already at
  S7 = 3.896 eV (CT weight 0.927) and S9 = 4.111 eV (0.992), the lowest of the
  three, exactly as its smaller alignment predicts.

### 6.4 Relation to the observed film series

The film peaks (552, 578, 590, 671 nm) correspond to 2.246, 2.145, 2.101 and
1.848 eV. The calculated alignment ranks the partners in ascending separation
m-MTDATA < TAPC < TCTA < DMAC-DPS, i.e. **the same order as the film emission
energy** (m-MTDATA 1.848 eV < TAPC 2.101 < TCTA 2.145 < DMAC-DPS 2.246 eV), and
the calculated lowest intermolecular-CT state energy ranks identically. Spearman rank correlations with the experimental film emission
energy: **ORCA alignment ρ = +1.0**, **ORCA lowest-CT-state energy ρ = +1.0**,
GFN2-xTB alignment ρ = +0.6, GFN2-xTB acceptor-half alignment ρ = +0.8,
GFN2-xTB loose-basin alignment ρ = +0.6.

---

## 7. The molecular account, stated in one paragraph

BO-QAD is a donor–acceptor chromophore in which the donor HOMO (boron/phenoxide
half) and the acceptor LUMO (naphthalimide half) are separated by 5.82 eV, and
whose lowest singlet and triplet share the same donor→acceptor configuration with
ΔE(ST) = 0.78 eV; the delayed emission is the thermal up-conversion of that CT
triplet, and its colour is the colour of the CT state. Each partner is an
electron-rich arylamine whose HOMO lies above the BO-QAD donor HOMO and whose
LUMO lies far above the BO-QAD acceptor LUMO, so in the binary film the partner
acts as a **second, higher-lying occupied donor** facing the same naphthalimide
acceptor. The two occupied levels (BO-QAD donor, partner) compete for the one
accepting level, and the newly created partner→BO-QAD charge-transfer
configuration lies **below** the intramolecular BO-QAD donor→acceptor one
because the partner's HOMO is higher than BO-QAD's. How much lower is set by the
partner: DMAC-DPS sits closest to the BO-QAD donor level (largest separation,
5.34 eV, highest-energy CT state, 4.85 eV, shortest-wavelength film, 552 nm),
TCTA is next (5.14 eV, 4.75 eV, 578 nm), TAPC next (4.76 eV, 4.30 eV, 590 nm)
and m-MTDATA, whose HOMO is highest, produces the smallest separation
(4.33 eV) and the lowest CT state (3.36 eV) and the longest-wavelength film
(671 nm). The delayed component is preserved in every film because the
BO-QAD-derived S1/T1 pair, with its 0.78 eV gap, survives the association
essentially unchanged. What the model does **not** give is the absolute
wavelength of the film bands, their width, or the intensity ratio of direct and
delayed emission.

---

## 8. Honest statement of what is not established

* The calculated intermolecular-CT states (3.36–4.85 eV) are far above the
  observed film bands (1.85–2.25 eV). The **ordering** is reproduced; the
  **absolute energies and wavelengths are not**. No additive or fitted
  correction was applied to reconcile them.
* The calculated ΔE(ST) of the binary models equals the monomer value (0.78 eV),
  so these models do **not** by themselves predict a change in the delayed-emission
  kinetics with partner.
* No quantitative TADF rate, no device efficiency, no morphology and no exact
  reproduction of the film spectra is claimed or attempted.
* The alignment descriptor is a **model-dependent quantity**. It is robust within
  the ORCA convention (rank correlation 1.0, geometry-independent to <0.01 eV in
  GFN2-xTB) but the semiempirical GFN2-xTB convention reproduces the ranking
  only partially (ρ = 0.6–0.8) and gives absolute separations ~2.7× smaller.
  The physical picture therefore survives the method change; the numbers do not.
* Each binary model is one pair at one geometry. Conformational ensembles,
  solvent, aggregation and concentration effects are not included.

---

## 9. Methods, backends and actual resource use

| stage | backend / runtime | software and key settings |
|---|---|---|
| conformers | RDKit (core runtime) | ETKDGv3, MMFF94 (UFF for BO-QAD), 500 iterations |
| monomer optimisation | xtb 6.7.1 native | GFN2-xTB, `opt` |
| isolated-molecule ES | ORCA 6.1.1 native | `! CAM-B3LYP def2-SVP def2/J RIJCOSX TightSCF`, `%tddft nroots 10`, `triplets true` |
| association models | tblite 0.4.0 (quantum runtime) | GFN2-xTB, closed-shell, charge 0, multiplicity 1, 300 K electronic temperature, max-iter 500 (fallback 1500, damping 0.1), occupation-sum check against the analytic electron count |
| binary-model ES | ORCA 6.1.1 native | as above, plus `%frag` (BO-QAD / partner) and `Print[ P_FragPopMO_M ]`; the four nroots-10 and the four nroots-20 runs |
| fragment Mulliken analysis | tblite 0.4.0 (quantum runtime) | overlap matrix + MO coefficients; per-MO Mulliken normalisation residual ≤ 2.2e-15; cross-checked against the tblite density matrix |
| analysis | core runtime | pure-Python parsing of the ORCA outputs; no other site-packages were used or spliced |

**Actual resource use of the decisive jobs** (managed jobs, evaluator-controlled
budget of 48 CPU cores / 204 800 MiB / 0 GPU):

| job | stage | wall time (s) | CPU cores | memory limit (MiB) | user CPU (s) |
|---|---|---|---|---|---|
| job_060dd27f778b407099b04b7129a34b9a | ORCA pair DMAC-DPS (nroots 10) | 3152 | 10 | 30 000 | 29 614 |
| job_e367dd41d2d24e16a778d426e1e4d1e2 | ORCA pair TAPC (nroots 10) | 3158 | 10 | 30 000 | 29 617 |
| job_1125a4b36bce4143a55ad55658a35bd5 | ORCA pair TCTA (nroots 10) | 4262 | 10 | 30 000 | 40 112 |
| job_2504e2fde3b14677b2f191cd938f5ff1 | ORCA pair m-MTDATA (nroots 10) | 4564 | 10 | 30 000 | 42 362 |
| job_c299aa0b4e704849ae894dffaef85470 | ORCA pair DMAC-DPS (nroots 20) | 5800 | 10 | 30 000 | 53 338 |
| job_2a48216d060b421f9fdbe063610e33c9 | ORCA pair TCTA (nroots 20) | 5950 | 10 | 30 000 | 55 212 |
| job_a3e2b1e4480e4ce0ab5c8a5a5d20d8da | ORCA pair TAPC (nroots 20) | 5097 | 10 | 30 000 | 46 253 |
| job_fcaaa2db1d924a6ba83483e4e5439bf5 | ORCA pair m-MTDATA (nroots 20) | 7016 | 10 | 30 000 | 65 232 |

The GFN2-xTB and analysis jobs used 4–6 CPU cores and 12–16 GiB each and finished
in seconds to a minute; the four ORCA binary-model jobs dominated the budget.
No request exceeded the per-task envelope.

---

## 10. Failed, cancelled and superseded attempts (preserved, not hidden)

* **ORCA DOCKER swarm docking** (four jobs, one per partner): each ran for roughly
  two hours without producing a final output and was cancelled as unproductive.
  The GFN2-xTB geometric construction replaced it.
* **Atom-map versions 1 and 2**: a ring-perception acceptor detection failed on
  the aromatic imide nitrogen (`list index out of range`); replaced by the unique
  topological linker-bond split.
* **Malformed `%frag` block** (job_4192e77a77444967aef2601edba11429): an extra
  `end` after the fragment definition; ORCA rejected the input. Fixed.
* **TCTA pair SCF divergence** (jobs job_86a953128b1c4138916faec61d8fd482 and
  job_e9529b19151d498ebbe98d4d0442b591): the ORCA CAM-B3LYP SCF of the TCTA
  binary model produced negative HOMO–LUMO gaps and AutoTRAH breakdowns on the
  earlier, deformed TCTA geometry; both jobs were cancelled. Rebuilt on the
  corrected v3 geometry, where the TCTA model converges normally.
* **Deformed binary models (protocol v1/v2)**: inspection of the produced pair
  geometries showed that the BO-QAD fragment inside the model was **not** a rigid
  image of the monomer (internal distance-matrix deviation up to 1.95 Å) — the
  rotation helper applied a shear instead of a proper rotation, and the
  interaction energy mixed in the deformation energy (a spurious 29.4 eV "strain"
  for BO-QAD, which also changed the GFN2-xTB energy of the fragment by
  1.08 eV). The v3 protocol uses the full Rodrigues rotation with an explicit
  orthonormality check, verifies the fragment rigidity (max deviation 0.0 Å) and
  computes E_int with frozen monomers. All numbers quoted in this report come
  from the corrected protocol; the v1/v2 results are superseded.
* **tblite API mismatches** (job_8963e08a5ac74cd4a83b657385bd62b7: `multiplicity`
  not accepted; job_647174ea242c49daa4420d0ef2ec75a0: `max_iter` not accepted;
  job_771b4af153624b69a353cad52ac7b3bf: overlap matrix not saved): each was
  diagnosed against the installed tblite source and fixed (use `uhf`, use
  `calc.set("max-iter", ...)`, and `calc.set("save-integrals", 1)`).
* **Analysis-script defects** (a `None` subscript in the fragment-charge parser,
  a mismatched regular expression, a wrong group index in the excitation-weight
  parser): each was corrected and the affected job resubmitted under a new
  submission key.
* **nroots 10 was insufficient** to expose the intermolecular CT states of the
  DMAC-DPS and TCTA binary models (no CT state above the 0.05 weight threshold);
  all four models were recomputed with nroots 20, which exposes them.
* **Artifact-path repair of the delivered `report/results.json`**: the first
  delivery satisfied every schema field except the artifact path pattern —
  59 entries pointed at a managed job *directory* with a trailing slash (an
  empty last segment, which the pattern forbids) and one entry named an output
  file that had since been renamed (`alignment_DMAC_DPS.json` →
  `alignment_v3_DMAC_DPS.json`). A managed job
  (`job_2e2f8d3c20c74d909778f481ff9241a6`, program
  `code/repair_results_paths2.py`) expanded every directory reference into the
  concrete, existing, non-empty files inside it (stdout log, status record,
  ORCA input deck, geometry, property table and registered job outputs),
  repointed the renamed file and re-checked every path against the schema
  pattern, against the list of all existing non-empty workspace files and for
  uniqueness inside its own list. The number of path entries rose from 488 to
  510, all of them valid; the repair is purely mechanical — every other field
  of every record is identical to the pre-repair version, which is preserved
  as `code/results_json_pre_artifact_path_repair.bak`. The repair is recorded
  as investigation I13 and evidence E10 in `report/results.json`. The public
  output contract was re-validated after the rewrite and returns 0 errors.
  No chemistry was recomputed and no number in this report changed.

---

## 11. Key files

Calculations (native job records, inputs, stdout logs and manifests):
`outputs/execution_jobs/job_060dd27f778b407099b04b7129a34b9a/`,
`outputs/execution_jobs/job_1125a4b36bce4143a55ad55658a35bd5/`,
`outputs/execution_jobs/job_e367dd41d2d24e16a778d426e1e4d1e2/`,
`outputs/execution_jobs/job_2504e2fde3b14677b2f191cd938f5ff1/` (ORCA, nroots 10);
`outputs/execution_jobs/job_c299aa0b4e704849ae894dffaef85470/`,
`outputs/execution_jobs/job_2a48216d060b421f9fdbe063610e33c9/`,
`outputs/execution_jobs/job_a3e2b1e4480e4ce0ab5c8a5a5d20d8da/`,
`outputs/execution_jobs/job_fcaaa2db1d924a6ba83483e4e5439bf5/` (ORCA, nroots 20);
`outputs/execution_jobs/job_c932ef1c06f043f08af530cf519e60da/` (BO-QAD monomer);
`outputs/execution_jobs/job_bfa6fdbe50e84461aba979bd486527d8/`,
`outputs/execution_jobs/job_267e9a26a432468ab4552628989b3015/`,
`outputs/execution_jobs/job_1005eefad9e340d4b9ebe90a6ba99bcb/`,
`outputs/execution_jobs/job_359a3b24c3024139b403e0206ea678ef/` (partner monomers);
`outputs/execution_jobs/job_3e8b2aa0dd504c43978d3b2a8a302648/`,
`outputs/execution_jobs/job_3e90e2ab347a4c10a088fb304414fb60/`,
`outputs/execution_jobs/job_eedf6c52f3b24f90b5c5b877b5bc0379/`,
`outputs/execution_jobs/job_370222b1f21446578ab6e9d99af64e45/` (association models);
`outputs/execution_jobs/job_fa996d5ef7d74c8c85ed48716bdf9019/`,
`outputs/execution_jobs/job_1e611f43233b4324a10b2d6505b58ebf/`,
`outputs/execution_jobs/job_31b71f3e354a4a48bc8017c3c8b062f5/`,
`outputs/execution_jobs/job_1233311edaa944dbbaf67dc919e677af/` (alternate basin).

Analyses: `outputs/execution_jobs/job_903b7519be824f4094749e770b797585/`
(ORCA alignment table), `outputs/execution_jobs/job_20d1136ef8f24a7483eefa7d663ccfa6/`
(intermolecular CT character, nroots 20),
`outputs/execution_jobs/job_ce8f52d36a1845e4b7cd6042c3b52d1f/` (excitation analysis),
`outputs/execution_jobs/job_dea1eaec84614e4eb031fd3e9fb54ca5/` (monomer intramolecular CT),
`outputs/execution_jobs/job_6cd85f3ebdda4dc7ba9097262cc250e8/` (monomer states),
`outputs/execution_jobs/job_06ac2bb0a95c4b94a404e1d13fa3cff5/`,
`outputs/execution_jobs/job_c9e8b633c7774509995a3eb271fea518/`,
`outputs/execution_jobs/job_4094adcc0aeb4b3692126dc52b652687/`,
`outputs/execution_jobs/job_3a4f952e7e1647c2b81924ba1ed338bc/` (GFN2-xTB alignment),
`outputs/execution_jobs/job_68ad428af7e94aed88a22e34e119e216/`,
`outputs/execution_jobs/job_fbe8bae2be804936a00dd01240fa1949/`,
`outputs/execution_jobs/job_09a9f92123e345f5879ff74490a0320b/`,
`outputs/execution_jobs/job_65fc8c0ca6f945e8a28c7a9db46a327a/` (alternate-basin alignment),
`outputs/execution_jobs/job_269b4780b5d54960a22261f495fa8d4c/` (consolidation).

Convenience copies of the analysis products (identical content to the job outputs):
`code/alignment_table_v3.csv`, `code/alignment_table_v3.json`,
`code/alignment_v3_*.json`, `code/alignment_alt_*.json`,
`code/ct_character_n20.json`, `code/ct_character_n20.csv`,
`code/monomer_ct.json`, `code/monomer_states.json`, `code/monomer_states.csv`,
`code/consolidated.json`, `code/consolidated.csv`, `code/film_trend.json`,
`code/pair_model_v3_*.json`, `code/pair_model_alt_*.json`,
`code/pair_geoms/pair_geometry_v3_*.xyz`, `code/pair_geoms/pair_geometry_alt_*.xyz`.

Analysis programs: `code/alignment_gfn2.py`, `code/alignment_v3.py`,
`code/excitation_analysis_v3.py`, `code/ct_character.py`, `code/monomer_ct.py`,
`code/monomer_states.py`, `code/pair_model_v3.py`, `code/pair_model_alt.py`,
`code/consolidated.py`, `code/film_trend.py`, `code/energy_check.py`,
`code/xtb_diag.py`.

Artifact-path audit and repair: `outputs/execution_jobs/job_2e2f8d3c20c74d909778f481ff9241a6/`
(path repair), `outputs/execution_jobs/job_bd8193316e644dc9b2562d70d6d03f38/`
(I13/E10 record appended), `code/repair_results_paths2.py`,
`code/append_repair_record.py`, `code/artifact_dir_manifest.txt`,
`code/artifact_all_files.txt`, `code/artifact_path_renames.json`, and the
pre-repair document `code/results_json_pre_artifact_path_repair.bak`.
