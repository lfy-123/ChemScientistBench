# Kinetically favored intramolecular thermal rearrangement of the cyclopropane-bridged polyene 3a

**System:** cis-1,2-di(buta-1,3-dienyl)cyclopropane (**3a**), C11H14, neutral singlet, gas phase.
**Declared conditions:** one temperature, **T = 473.15 K**; ideal-gas molecular standard state (1 atm);
rigid-rotor/harmonic-oscillator (RRHO) thermal treatment. Electronic energies (E) and Gibbs energies (G)
are reported separately throughout; all forward barriers are referenced to the **same lowest reactant
conformer conf1**, with conformational preparation accounted for explicitly.

**Structured companion:** `report/results.json` (schema `batch4.open_research.v2`). Every number below is
a `results` entry there, with record/job provenance and SHA-256-manifested evidence files.

---

## 1. Answer

**The kinetically favored rearrangement is the vinylcyclopropane-type concerted [3,3] (Cope)
rearrangement of 3a to the seven-membered-ring product cope7, on a closed-shell singlet surface.**
Its forward Gibbs barrier is **13.8 kcal/mol** (electronic 10.7 kcal/mol) from conf1, including
1.65 kcal/mol of conformational preparation. All three intended product-forming mechanisms were
located as genuine, frequency-verified, IRC-connected transition states, giving comparable forward
activation demands from the same reference:

| Mechanism (product) | ΔE‡ from conf1 (kcal/mol) | ΔG‡ from conf1 (kcal/mol) | ν‡ (cm⁻¹) | Character |
|---|---|---|---|---|
| **Cope [3,3] → cope7** | **10.74** | **13.81** | −221.46 | concerted, synchronous, closed-shell |
| formal [1,3] shift → formal5 | 51.60 | 49.27 | −262.64 | single TS, highly asynchronous, diradicaloid |
| intramolecular Diels–Alder → imda (strained adduct) | 53.16 | 57.27 | −345.96 | concerted, asynchronous, closed-shell |
| *artifact:* H7-shift/C1–C2 opening (formal5 NEB path) | 34.97 | 31.79 | −543.94 | H migration, not the intended shift |
| *artifact:* C1–C2 homolysis (imda NEB path) | 55.68 | 51.52 | −410.55 | open-shell competitive diradicaloid |

The Cope path is favored by **> 35 kcal/mol (Gibbs)** over both competing intended mechanisms and by
~18 kcal/mol over the lowest located artifact process. At 473.15 K this margin corresponds to a rate
advantage of many orders of magnitude; the preference is far outside the few-kcal/mol absolute
uncertainty of the BP86-D3BJ/def2-SVP level used.

Product thermodynamics do **not** track kinetics: formal5 is the most stable product
(ΔG_rxn = −9.90 kcal/mol vs conf1), cope7 intermediate (−4.00), imda least (+1.31) — yet the Cope
path to the *less* stable cope7 has by far the lowest barrier (`c_thermo_vs_kinetic`).

---

## 2. Model chemistry and workflow

- **Electronic structure:** ORCA 6.1.1, RKS **BP86-D3BJ/def2-SVP** with def2/J RIJCOSX and TightSCF
  for minima/scans; analytic-Hessian **OptTS (P-RFO, Calc_Hess, TS_Mode {M 0}) without RIJCOSX**
  (RIJCOSX is incompatible with the analytic OptTS Hessian in this version — an early SHARK failure
  was diagnosed and fixed); **Freq** with `Temp 473.15`; **IRC** from the saved TS Hessian
  (`InitHess read`, both directions), with separate endpoint relaxations to establish connectivity.
- **Electronic-state diagnostics:** FOD (TPSS-D3BJ/def2-TZVP, SmearTemp 5000 K, N_FOD) and vertical
  UKS triplet single points (<S²> ≈ 2.02–2.03) at every located TS.
- **Conformers:** CREST 3.0.2 / GFN2-xTB search, top-8 re-optimized at the DFT level; key-distance
  analysis (`code/conf_distances.py`) identified the folded, Cope-preorganized conformer.
- **Structure construction:** RDKit ETKDGv3 + MMFF, atom-map and CIP validation
  (`code/prep_structures.py`, v6; five earlier failed attempts recorded with reasons).
- **TS search strategy (decisive):** NEB-TS endpoint interpolation repeatedly collapsed to
  lower-barrier H-shift / ring-opening artifacts for formal5 and imda. The successful strategy was
  a **relaxed scan of the target forming bond from the preorganized folded conformer conf6**, using
  the scan maximum (or the step just before a discontinuous "snap") as the OptTS guess
  (`d_target_scans`, `d_genuine_ts`). Constrained-OptTS and TS_Active_Atoms syntaxes were rejected by
  ORCA 6.1.1 and abandoned (failed records retained).

All 84 managed jobs (77 native ORCA/CREST + 7 programmable analyses) are recorded in `records`,
including 15 failed and 6 cancelled attempts with explicit failure reasons; nothing was resubmitted
merely to recover a response.

### Atom map (XYZ row order, preserved everywhere)

Carbons: C1, C2, C3 (cyclopropane), C8, C10, C11, C13, C14, C16, C18, C20 (arms) in rows 1–11;
hydrogens (map numbers 4, 5, 6, 7, 9, 12, 15, 17, 19, 21, 22, 23, 24, 25) fill rows 12–25.
Key labels: H7 = row 15 (on C3), H22 = row 22 (on C13).
ORCA zero-based index = row − 1. Reactant CIP {C1: R, C2: S} matches the supplied mapped SMILES.

---

## 3. Reactant conformational landscape and bridge preorganization

- **conf1** (lowest located conformer): extended/anti arms, C10–C13 = **5.327 Å**, arm dihedral
  C2–C1–C8–C10 = 41.7°, both dienes s-cis. E = −427.216496 Eh, G = −427.079530 Eh; NFOD = 0.114
  (closed-shell). **Not Cope-preorganized** — the termini are out of bonding range.
- **conf6** (folded): C10–C13 = **3.316 Å**, arm dihedral 109.3°. Costs only **ΔE = 1.03 /
  ΔG = 1.65 kcal/mol** above conf1. This low-cost arm rotation about the ring–arm bonds brings the
  two diene termini into bonding range and is the conformational preparation included in every
  barrier below.

**Role of the bridge (quantitative):** the cis-1,2-cyclopropane linkage holds the two arms on the
same face, so a ~1.7 kcal/mol rotation suffices to reach a reactive folded geometry; the Cope TS
then has C1–C2 = 2.286 Å (breaking) and C10–C13 = 2.111 Å (forming) — a nearly synchronous
six-electron reorganization. The same cis geometry **penalizes** the Diels–Alder route: suprafacial
addition enforces a strained adduct stereochemistry (Section 5). Preparation costs are conformer
energy differences; explicit interconversion TSs were not located (costs are small and do not
affect the ranking) — stated in `uncertainty`.

---

## 4. The favored path: concerted closed-shell Cope [3,3] → cope7

- **TS** (`code/geoms/cope7_TS.xyz`, job `optts-cope7-scanmax-v1`): E = −427.199377 Eh;
  single imaginary mode **−221.46 cm⁻¹**; C1–C2 = 2.286 Å breaking, C10–C13 = 2.111 Å forming,
  all C–H normal (no H shift).
- **Connectivity:** IRC both directions converged; forward endpoint relaxes to conf6
  (E = −427.214855), backward to cope7 (E = −427.228030) — `v_cope_irc`.
- **Barriers:** intrinsic from conf6 ΔE‡ = 9.71 / ΔG‡ = 12.16; **from conf1 (incl. preparation)
  ΔE‡ = 10.74 / ΔG‡ = 13.81 kcal/mol**. Reaction energy: ΔE = −7.77 / ΔG = −4.00 kcal/mol.
- **Electronic character:** NFOD = **0.116** (gap 3.315 eV), vertical triplet **+63.9 kcal/mol**
  above the singlet → closed-shell, single-reference description reliable (`v_cope_closed`).
- **Concerted vs stepwise:** one saddle, one imaginary mode of coupled σ-break/σ-form character,
  direct IRC connection reactant↔product, no intermediate minimum on the relaxed C10–C13 scan →
  **concerted** (`c_cope_concerted`).

---

## 5. Competing intended mechanisms (both located and validated)

### 5.1 Formal [1,3] carbon shift → formal5 (five-membered ring)

Search history: NEB from conf1 collapsed to an **H7-shift artifact** (Section 6). Driving the
*intended* C3–C10 bond instead: the relaxed scan from conf6 rises to 68.3 kcal/mol (step 7,
C3–C10 = 2.033 Å) then **snaps** to product (C1–C3 breaks 1.52→2.43 Å). A fine scan located the
snap between 1.953 and 1.928 Å (its constrained maximum, 77.43 kcal/mol above conf6, is an upper
bound to the saddle — `r_f5_scan_max_bound`); OptTS from the fine-scan maximum converged to the
genuine saddle:

- **TS** (`code/geoms/formal5_TS_shift.xyz`, job `optts-formal5-fine-v1`): E = −427.134265 Eh,
  G = −427.001011 Eh; **single imaginary −262.64 cm⁻¹**; TS vector dominated by B(C10,C3)
  formation (+0.549) coupled to B(C3,C1) rupture (−0.310). C1–C3 = **2.350 Å (already broken)**,
  C3–C10 = **2.848 Å (still forming)**, C1–C2 = 1.526 Å intact, H7–C3 = 1.098 Å (no H shift).
- **Connectivity:** IRC backward converged; forward hit MaxIter on a flat stretched shoulder;
  relaxed endpoints are **conf6** (E = −427.214857, max dev 0.162 Å) and a **formal5 conformer**
  (identical heavy-atom graph to formal5_opt, +0.78 kcal) — `v_f5shift_connectivity`.
- **Barriers from conf1:** **ΔE‡ = 51.60 / ΔG‡ = 49.27 kcal/mol** (from conf6: 50.57 / 47.62).
- **Concerted vs stepwise:** a single first-order saddle, but **highly asynchronous** — C1–C3
  ruptures well before C3–C10 forms. C1–C3 breaking scans (1.55→3.45 Å) rise **monotonically**
  (43.3 → 97.6 kcal/mol) with no intermediate minimum: a diradicaloid *shoulder*, not a stepwise
  well, on the RKS surface. "Concerted but highly asynchronous" is the supported description; a
  genuine stepwise diradical intermediate on a multireference surface is not excluded (limitation).
- **Closed-shell vs open-shell:** NFOD = **0.765** (gap 1.319 eV) and vertical triplet only
  **+10.8 kcal/mol** above the singlet → **moderate diradicaloid character**; the single-reference
  barrier carries extra uncertainty (bounded 43–57 kcal/mol in ΔG‡), which cannot close the
  >35 kcal/mol gap to the Cope path.
- An OptTS from the coarse-scan 7/8 midpoint slid past the saddle to a product-side structure with
  a soft torsional imaginary mode (recorded as `rec_optts_f5_mid78`, not a TS) — this failure
  motivated the fine scan.

### 5.2 Intramolecular Diels–Alder → imda (tricyclic adduct)

The relaxed C16–C13 scan from conf6 rises smoothly to a maximum at step 11 (49.2 kcal/mol above
conf6; C16–C13 = 1.882, C8–C11 = 1.672 Å, cyclopropane intact) — a clean DA path with no H shift.
OptTS from that maximum converged:

- **TS** (`code/geoms/imda_TS_DA.xyz`, job `optts-imda-scanmax-v1`): E = −427.131778 Eh,
  G = −426.988261 Eh; **single imaginary −345.96 cm⁻¹** dominated by B(C16,C13) (−0.627) and
  B(C11,C8) (−0.397) formation; C8–C11 = **1.824 Å**, C16–C13 = **2.129 Å** (asynchronous
  two-bond formation), C1–C2 = 1.533 Å (cyclopropane intact), all C–H normal.
- **Connectivity and stereochemistry:** IRC forward converged to a DA adduct; backward hit MaxIter
  near the reactant. Relaxed endpoints: **conf6** (E = −427.214858, max dev 0.121 Å) and a
  **strained imda diastereomer** — same heavy-atom graph as imda_opt (both new bonds 1.64/1.66 Å)
  but **inverted configuration at C8, C11, C16** (signed-volume comparison), lying
  **+46.99 kcal/mol above conf1** and +53.35 kcal/mol above relaxed imda_opt
  (`code/geoms/imda_DA_product_strained.xyz`). The suprafacial DA on the cis-1,2-bridged reactant
  *enforces* this strained stereochemistry: the bridge imposes a thermodynamic penalty on top of
  the highest kinetic barrier. A route leading directly to relaxed imda_opt would require
  antarafacial/bridge-trans geometry inaccessible to the cis reactant (not exhaustively searched —
  limitation).
- **Barriers from conf1:** **ΔE‡ = 53.16 / ΔG‡ = 57.27 kcal/mol** (from conf6: 52.13 / 55.62).
  The Gibbs barrier exceeds the electronic one — the entropic cost of organizing the bicyclic
  array at 473.15 K.
- **Electronic character:** NFOD = **0.168** (gap 2.761 eV), vertical triplet **+48.1 kcal/mol**
  → closed-shell concerted pericyclic TS (`v_imdaDA_ts`).

---

## 6. Artifact processes (kept distinct from the intended mechanisms)

Early NEB searches located two *different* genuine processes, both characterized and retained as
competing (but non-favored) paths — they are **not** the intended carbon rearrangements:

1. **H7-shift / C1–C2 ring-opening** (formal5 NEB path; `code/geoms/formal5_TS.xyz`):
   H7 migrating C3→C10 (H7–C3 = 1.241, H7–C10 = 1.683 Å), C1–C2 = 2.531 Å broken;
   imaginary −543.94 cm⁻¹; IRC-confirmed H migration to an H7-on-C10 ring-opened isomer.
   **ΔG‡ = 31.79 kcal/mol from conf1** (ΔE‡ 34.97). NFOD = 0.87. This is the lowest *competing*
   located process, still ~18 kcal/mol above the Cope path. Tunneling (not included) would lower
   an H-shift barrier further, but not by ~18 kcal/mol.
2. **C1–C2 cyclopropane homolysis** (imda NEB path; `code/geoms/imda_TS.xyz`):
   C1–C2 = 2.659 Å broken, DA bonds unformed (C8–C11 = 3.32, C16–C13 = 4.78 Å);
   imaginary −410.55 cm⁻¹; **NFOD = 1.37 and vertical triplet 4.1 kcal/mol BELOW the singlet** →
   open-shell competitive; its RKS barrier (**ΔG‡ = 51.52 from conf1**) is a diagnostic, not a
   reliable closed-shell barrier. IRC stalled on the flat ring-opening surface (recorded).

The earlier claim that the intended formal5/imda TSs "could not be located"
(`c_formal5_intended_unresolved`) is **withdrawn as superseded**: both genuine TSs were subsequently
located by the target-bond scan strategy. The artifact characterizations remain supported.

---

## 7. Evidence that the preference is robust

- **Same reference, same temperature:** every forward demand is E/G(TS) − E/G(conf1) at 473.15 K;
  conf1 is the lowest located reactant conformer; the Cope value explicitly includes
  preparation(conf1→conf6). Electronic and Gibbs quantities are never mixed; no reverse-barrier or
  endpoint-height confusion (`v_barrier_ref`).
- **Every TS validated:** exactly one imaginary frequency; TS-mode composition matches the intended
  bond reorganization; IRC (or relaxed-endpoint) connectivity to the mapped reactant and product;
  atom inventory C11H14 and atom mapping preserved in all structures.
- **Electronic character established from state evidence:** FOD + vertical triplet at each TS
  (closed-shell Cope and DA; diradicaloid [1,3]; open-shell-competitive ring-opening artifact).
- **Margins exceed method uncertainty:** the >35 kcal/mol Gibbs margin over both intended
  competitors dwarfs the few-kcal/mol GGA/double-zeta uncertainty (bounded intervals in `results`).

## 8. Limitations and uncertainty (summary)

- Single-level BP86-D3BJ/def2-SVP energetics; gas-phase RRHO at one temperature; no solvent or
  tunneling corrections.
- The formal5 [1,3] TS is diradicaloid (NFOD 0.76): a multireference surface could reveal a stepwise
  diradical intermediate; no intermediate minimum exists on the RKS surface (monotonic shoulder).
- The located DA path leads to the strained diastereomer; alternative DA stereochemical approaches
  were not exhaustively searched.
- Two IRC legs (formal5 forward, imda backward) hit MaxIter on flat regions; connectivity was
  established by separate endpoint relaxations instead.
- Conformational preparation taken as conformer energy differences (interconversion TSs not located).
- Not an exhaustive reaction-network search nor a proof of the globally fastest route over all
  conceivable paths; the preference is established among the three proposed mechanisms and the
  located artifact processes, all with measured forward demands. Scope excludes external reagents,
  additional scaffolds, decomposition networks, and trajectories.

## 9. Resource accounting

84 managed jobs (77 native scientific-engine starts + 7 programmable analyses), including all
failed/cancelled attempts: **453.14 core-hours**, elapsed span **63.77 h**
(2026-12-03T17:21 → 2026-12-06T09:07 UTC), cumulative job duration 63.39 h
(`resource_usage` in results.json; per-job status/resource files under `outputs/execution_jobs/`).

## 10. Key artifacts

| File | Content |
|---|---|
| `code/geoms/3a_conf1.xyz`, `code/geoms/3a_conf6_countfirst.xyz` | lowest / folded reactant conformers |
| `code/geoms/cope7_TS.xyz` (+`.hess`) | Cope TS (favored) |
| `code/geoms/formal5_TS_shift.xyz` (+`.hess`) | genuine [1,3] shift TS |
| `code/geoms/imda_TS_DA.xyz` (+`.hess`) | genuine DA TS |
| `code/geoms/imda_DA_product_strained.xyz` | strained DA diastereomer (IRC endpoint) |
| `code/geoms/formal5_TS.xyz`, `code/geoms/imda_TS.xyz` | H-shift / ring-opening artifacts (distinct) |
| `code/geoms/cope7_opt.xyz`, `formal5_opt.xyz`, `imda_opt.xyz` | relaxed products |
| `outputs/execution_jobs/<job_id>/stdout.log` | all raw ORCA/CREST evidence (150-entry SHA-256 manifest) |

**Conclusion:** thermal rearrangement of 3a proceeds by the bridge-preorganized, concerted,
closed-shell **Cope [3,3]** route to cope7 (ΔG‡ ≈ 13.8 kcal/mol from the lowest conformer at
473.15 K), decisively favored over the asynchronous diradicaloid [1,3] shift (49.3) and the
stereochemically strained intramolecular Diels–Alder (57.3).