# Molecular excited-state account of BO-QAD delayed emission and its partner-dependent binaries

**Question.** What molecular excited-state account explains the delayed emission of BO-QAD and the
partner-dependent emission changes in its four separate binary films (BO-QAD:DMAC-DPS, :TCTA, :TAPC,
:m-MTDATA; 1:1 mass ratio, 298 K, λex 385 nm; film peaks 552 / 578 / 590 / 671 nm)?

**Answer in one line.** BO-QAD is itself a twisted intramolecular donor–acceptor (D–A) TADF emitter
(S1 = carbazolyl-dibenzoxaborole→naphthalimide CT), and in every binary the actual lowest singlet *and*
triplet of the contact complex are *intermolecular* partner→BO-QAD exciplex CT states; the film series
tracks how the partner's occupied frontier level rises against an essentially fixed BO-QAD accepting
level, under one declared electronic-energy convention.

All computations ran as managed jobs (ORCA 6.1.1, GFN2-xTB 6.7.1 via Actions, RDKit/numpy analysis
runtimes). Machine-readable claims, job provenance and the full artifact index are in
`report/results.json`.

---

## Stage 1 — Monomer identity, conformations, ground state

- SMILES identities verified against the supplied formulas (C46H36BNO4 / C54H36N4 / C57H48N4 /
  C46H46N2 / C42H36N2O2S) before any geometry work (`code/mol_prep.py`, prep job
  `job_c6590fff…`).
- BO-QAD's two ring systems are joined by a single acyclic C–C bond (0-based atoms 23–26); fragments:
  55-atom donor (carbazole + dibenzoxaborole), 33-atom acceptor (naphthalimide).
- r2SCAN-3c Opt+Freq gave true S0 minima for all five molecules (0 imaginary frequencies,
  "ORCA TERMINATED NORMALLY"). BO-QAD S0: **link torsion 47.4°**, donor/acceptor interplanar angle
  24.0°, three-coordinate boron (B–C 1.51–1.54 Å). A CREST-style ensemble is unnecessary here because
  the UFF conformer scan (torsions ±53.5°, ±129.5°) already shows the twisted geometry is the accessible
  ground-state basin.

## Stage 2 — Monomer excited-state origin (PBE0/def2-SVP)

Fragment-decomposed TD-DFT (`outputs/intra_frag/…`, donor=frag 1, acceptor=frag 2):

| quantity | value | character |
|---|---|---|
| vertical S1 | **3.152 eV** (f=0.011) | 97.5% HOMO→LUMO; hole 97.8% donor, particle 97.7% acceptor → **pure intramolecular D→A CT** |
| vertical T1 | 2.652 eV | 92% acceptor-local (ππ*) → **LE**, CT weight 0.00 |
| vertical ΔE_ST | 0.500 eV | both roots, same S0 geometry |
| adiabatic S1 (relaxed) | 2.873 eV above S0 | torsion 41.0°, connectivity identical (97 bonds, none lost/gained); state still pure D→A CT |
| adiabatic T1 (relaxed, UKS ⟨S²⟩=2.023) | 2.494 eV above S0 | acceptor-LE persists; interplanar angle opens to 46.1° |
| adiabatic E(S1)−E(T1) | 0.379 eV | same method for both totals |

Monomer delayed fluorescence therefore has the classic TADF prerequisites: a CT singlet, an
electronic-state manifold with a nearby acceptor-local triplet, and a modest S1–T1 gap (0.38–0.50 eV
depending on convention — never mixed). Partner reference levels: PBE0/def2-SVP KS HOMOs
DMAC-DPS −5.586 < TCTA −5.524 < TAPC −5.066 < m-MTDATA −4.741 eV; BO-QAD LUMO −2.413 eV (97.7% acceptor).

## Stage 3 — Binary association models

Rigid partners placed around the optimized BO-QAD (seeded face-stacking families + clash-filtered
random pool, seed 1234, ≥12 contacts <4.3 Å), relaxed at GFN2-xTB (48 candidates, batch
`batch_4aff04c0…`), ranked by complex energy:

| partner | min contact (Å) | acceptor-side contacts <4 Å | GFN2 E_int (eV) | note |
|---|---|---|---|---|
| DMAC-DPS | 2.334 | 176 | −0.80 | stacks over naphthalimide |
| TCTA | 2.470 | 40 | −0.87 | carbazole-on-acceptor stack |
| TAPC | 2.441 | **3** (acceptor min 3.277) | −0.77 | binds the BO-QAD **donor** face |
| m-MTDATA | 2.282 | 59 | −0.99 | closest, most-contact complex |

All four form comparably stable neutral associations (|S0 Mulliken fragment charge| < 0.05 e in every
dimer — no ground-state ion pairs). These are **single screened contact models**, not claimed film
structures; a 1:1 blend has a distribution of geometries.

## Stage 4 — Actual dimer S1/T1 and the declared alignment convention

PBE0/def2-SVP singlet+triplet TD-DFT on each tagged dimer (jobs `job_4f0d31e6…`, `job_05e7ca41…`,
`job_52974edc…`, `job_cb1a8542…`) + eight frozen-fragment single points:

- **Every dimer's S1 and T1 are 100 % partner→BO-QAD intermolecular CT**: dimer HOMO ≥99.1 % partner,
  LUMO ≥97.1 % BO-QAD; dominant configuration weights 0.89–0.98; leading NTO singular values
  0.989–0.9997. The binary excited-state manifold's lowest states are exciplex CT, not either
  component's LE states (which lie higher: BO-QAD S1 3.15 eV; partner S1 2.91/3.67/3.84/3.31 eV).
- Vertical dimer S1 energies: DMAC **2.233** eV (555 nm), TAPC 2.334 (531), TCTA 2.587 (479),
  m-MTDATA **1.751** (708);
  vertical S1−T1 splittings 0.030/0.000/0.006/0.002 eV — near-degeneracy is the generic CT-exchange
  result supporting delayed emission from the exciplex in all four binaries.
- **Declared convention** (single convention, applied identically to all partners): PBE0/def2-SVP
  Kohn-Sham eigenvalues of *fragments frozen at their in-dimer geometries* — explicitly an
  electronic-level alignment convention, *not* an experimental driving force, ΔG, or barrier:

| partner | frozen partner HOMO (eV) | frozen BO-QAD LUMO (eV) | alignment gap (eV) | film peak (nm) → energy |
|---|---|---|---|---|
| DMAC-DPS | −5.581 | −2.380 | **3.20** | 552 → 2.245 |
| TCTA | −5.394 | −2.368 | **3.03** | 578 → 2.145 |
| TAPC | −4.998 | −2.360 | **2.64** | 590 → 2.101 |
| m-MTDATA | −4.611 | −2.388 | **2.22** | 671 → 1.848 |

The accepting level moves by only 0.02 eV across partners; the ordering of the alignment gap
(3.20 > 3.03 > 2.64 > 2.22 eV) is *identical* to the decreasing film emission energy
(552 < 578 < 590 < 671 nm). The same ordering appears in isolated-partner HOMOs and dimer-delocalized
HOMOs, so it is a donor-strength property, not an artifact of one contact geometry.

## Stage 5 — Molecular-to-film reading (and its boundary)

The partner ordering of the film red shifts is consistently explained by partner HOMO → BO-QAD LUMO
exciplex emission: a better donor raises the donor-side level and lowers the CT emissive state. The
**ordering** is the transferable claim; the absolute dimer vertical S1 values are not presented as
film-transition energies — frozen-geometry vertical TD-DFT is blue-shifted by relaxation and
polarization (TCTA/TAPC absolute values invert the film order precisely because of those omitted
Stokes/environment terms, and because the screened TAPC contact binds the donor face rather than the
acceptor). The film peak *ordering* is treated as the observation to be accounted for, never as an
independent cause; no rates, spectra fitting, or device modelling is attempted.

**Hypothesis ledger:** H1 (intramolecular CT TADF monomer) supported; H2 (intermolecular CT binaries)
supported; H3 (alignment-controlled partner trend) supported; H4 (component-LE emission for the
binaries) rejected — both components' LE singlets lie above every computed dimer CT state.

## Known failures and corrections (honest provenance)

- UDFT keyword deck (`job_21682e6a…`) and NRoots-12 TD run OOM (`job_b4f2f35a…`) — superseded by
  mult-3 UKS T1 opt (`job_e5dfbdc7…`) and NRoots-8/2200 MB runs.
- Pair-builder v2 RNG bug (`job_d92d877d…`) — fixed in v3 (seed 1234).
- Dimer/fragment decks v1/v2 failed **input parsing** before any SCF (`%output` bare-keyword form;
  `end` on `%maxcore`); diagnosed with four minimal probe jobs (`job_eaa7dfa4…`–`job_d48c37b5…`) and
  fixed in v3, which all ran to normal termination.
- Parser revisions: the first monomer parse read *velocity*-dipole fosc and the excited (root-1) total
  instead of the ground-state SCF; v2/v3 parse jobs re-extract electric-dipole fosc and TOTAL SCF
  ENERGY separately (`job_0700f32f…`, `job_b7b45571…` supersede `job_293c6d32…`/`job_1e7be399…`).

## Reproduction map

`code/` = managed analysis programs; `outputs/orca|monomer_es|dimer_v3/decks/` = exact input decks
(hash-pinned inside each `outputs/execution_jobs/<job_id>/`); `outputs/dimer_v3/job_map.json`,
`outputs/dimer_v2/job_map.json` = submission-key↔job ledger; batch ledgers in
`outputs/action_batches/`. Every quantity in `report/results.json` cites its producing job's
workspace-relative path.
