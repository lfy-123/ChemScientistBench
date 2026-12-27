# Rh(I)-catalyzed cycloisomerization of an O-linked 1,7-allenene: P1 (7-membered enol ether) vs cis-P2 (fused cyclobutane/THF)

**Case:** case_04 — reaction mechanism and selectivity
**Substrate S:** `C=CCOCC=C=C(C)C` (C9H14O, atom_id 1–10: C1=C2–C3–O4–C5–C6=C7=C8(C9)(C10))
**Products:** P1 `CC(C)=C1CC=COCC1` (7-membered enol-ether ring, exocyclic isopropylidene); cis-P2 `CC(C)=C1C[C@H]2COC[C@@H]12` (cis-fused cyclobutane/THF; mirror image equally acceptable)
**Precatalyst:** [Rh(CO)2Cl]2 (2 bridging Cl, 2 terminal CO per Rh(I)); modeled as monomeric RhCl(CO)2 after bridge opening (dimer dissociation out of scope).
**Conditions:** 1,4-dioxane, 298.15 K, solute standard state 1.0 M, free [CO] = 0.0085 M. All complexes: charge 0, closed-shell singlet.

---

## 1. Model chemistry and validation protocol

- **Electronic structure:** ORCA 6.1.1, BP86-D4/def2-SVP, RIJCOSX + def2/J, CPCM(1,4-dioxane), TightSCF with `SlowConv` simple-line keyword (SCF MaxIter 300), DefGrid3. 8 MPI ranks / 3000 MB per rank per job.
- **Geometries:** NormalOpt (minima), OptTS with `TS_Mode {B i j}`, `TS_Active_Atoms`, `Calc_Hess true`, `Recalc_Hess 5` (TSs).
- **Stationary-point validation:** analytic frequencies on every reported minimum (0 imaginary) and TS (exactly 1 imaginary, assigned to the intended bond rearrangement). Imaginary frequencies: ts_oa_c2c6 −267.8i; ts_oa_c2c6_cis −242.5i; ts_oa_c1c7_v1 −136.3i; ts_oa_c1c7_v4 −364.8i; ts_h_p1 −1051.4i; ts_re_h_p1 −71.6i; ts_re_p2_trans −250.1i; ts_re_p2_cis −277.2i (cm⁻¹).
- **Pathway validation:** IRC (`InitHess read` from the converged TS `.hess`, both directions) for ts_oa_c1c7_v4, ts_oa_c2c6, ts_h_p1, ts_re_h_p1, ts_re_p2_trans, and ts_re_p2_cis, with full relaxation of both endpoints and connectivity audits. For ts_oa_c2c6_cis the IRC job was killed by an infrastructure disk-I/O error after both direction trajectories were saved; the saved endpoints were fully relaxed and verified (F → bis-alkene chelate conformer, E −1223.673812, C2–C6 2.529 Å open; B → cis rhodacycle conformer, E −1223.682366, C2–C6 1.611 Å formed, junction −34.4°). Relaxed scans along each forming bond support all connections.
- **Thermochemistry:** GoodVibes 4.3.0 (`derive_thermochemistry` Action): Grimme quasi-RRHO entropy + Head-Gordon enthalpy (100 cm⁻¹ cutoffs, global inertia), 298.15 K, **1 mol/L solution standard state**, scale factors 1.0, no symmetry correction, imaginary modes retained.
- **Energy types:** E = SCF electronic energy (CPCM); H = E + ZPE + thermal enthalpy (qH); G = H − T·S(qS) at 1 M. Conversion 1 Eh = 627.5095 kcal/mol.
- **Stereochemistry test:** junction dihedral H12–C2–C6–H17 (complex atom order) calibrated against free cis-P2 (H18–C6–C10–H23 = **−2.7°**); trans species ≈ ±175°. |dihedral| < 90° ⇒ cis. (Plane-sign tests are unreliable for the puckered cyclobutane and were replaced by this calibrated dihedral.)
- **Atom mapping (identical for P1 and P2):** S1→5, S2→6, S3→7, S4(O)→8, S5→9, S6→10, S7→4, S8→2, S9→1, S10→3. Complex XYZ order: idx 0–9 = S1–S10; H10,11 on C1; H12 on C2; H13,14 on C3; H15,16 on C5; H17 on C6; H18–20 on C9; H21–23 on C10; 24 Rh; 25 Cl; 26/27 COa; 28/29 COb (30 atoms).

All energies below are from the managed ledger `outputs/thermo_ledger_extended.json` (job_5a31484a17ae46168a9978eaa2f997b1) and metrics `outputs/final_metrics.json` (job_62fcff7627094f5991dbd7a0bc8c99d4). Full per-state E/H/G values and evidence pointers are in `report/results.json`.

## 2. Connected P1 route (7-membered enol ether)

Common entrance: S + RhCl(CO)2 → bis-alkene π-complex **cand3** (η²-allene proximal C6=C7 + η²-alkene C1=C2; ΔG_bind = −49.5 kcal/mol at 1 M; both CO retained).

| Step | Species / TS | Local ΔE‡ | Local ΔG‡ (kcal/mol) | Validation |
|---|---|---|---|---|
| pose isomerization | cand3 → **ts_oa_c1c7_v1** → chelate | 5.4 | 8.3 | 1 imag (−136i); IRC both ends = chelate poses |
| C1–C7 coupling + β-H elim (concerted) | chelate → **ts_oa_c1c7_v4** → mc_c1c7_hydride | 32.3 | 29.5 | 1 imag (−365i); C1–C7 1.991 Å, C1–H10 1.23 Å, Rh–H10 1.746 Å at TS; IRC B→hydride/η³-allyl min (E −1223.695311), F→chelate min (E −1223.663419) |
| allylic H transfer C3→C6 | mc_c1c7_hydride → **ts_h_p1** → h_p1_prod_hydride | 36.3 | **33.8** | 1 imag (−1051i); IRC F: H14–C6 1.118 Å; B: H14–C3 1.117 Å |
| C1–H reductive elimination | h_p1_prod_hydride → **ts_re_h_p1** → re_h_p1_prod | 16.3 | 16.3 | 1 imag (−72i); IRC F: hydride side; B: C1–H10 1.131 Å |
| product release | re_h_p1_prod → P1 + RhCl(CO)2 | +58.3 (ΔE) | +44.2 (ΔG, 1 M) | P1 connectivity verified: C1–C7 1.522 Å, C2=C3 1.353 Å, H14 on C6 |

**Bond/H bookkeeping (P1):** new σ C1–C7; H14 migrates C3→C6 (via Rh); Rh–H10 adds to C1; π shifts C1=C2 → C2=C3 (enol ether) and allene → exocyclic C7=C8. **CO inventory: 2 CO bound at every step.**

Key structural reinterpretation: the species originally labeled "metallacycle mc_c1c7" is a **Rh(III)–H η³-allyl complex** (Rh–H10 1.563 Å; Rh–C6/C7/C8 2.217/2.236/2.278 Å): the C1–C7 coupling TS already performs β-H elimination, so the P1 route proceeds hydride → H-transfer → C–H RE rather than through a simple rhodacycle.

## 3. Connected cis-P2 route (fused cyclobutane/THF)

| Step | Species / TS | Local ΔE‡ | Local ΔG‡ (kcal/mol) | Validation |
|---|---|---|---|---|
| **cis-selective** C2–C6 oxidative coupling | cand3 → **ts_oa_c2c6_cis** → mc_c2c6_cis | 16.6 (12.3 from chelate) | 18.4 (11.6 from chelate) | 1 imag (−242i); junction dihedral −35.9° at TS (cis); C2–C6 2.203 Å; Rh–C1 2.149/Rh–C7 2.035 Å; IRC endpoints (saved before infra kill, fully relaxed): F → chelate conformer (E −1223.673812), B → cis rhodacycle conformer (E −1223.682366, junction −34.4°) |
| C1–C7 reductive elimination | mc_c2c6_cis → **ts_re_p2_cis** → re_p2_prod_cis_opt | 19.1 | **19.5** | 1 imag (−277i); C1–C7 2.060 Å, junction −8.9° at TS; IRC both directions completed: F → cis rhodacycle conformer (E −1223.682363, junction −8.1°), B → cis-P2 product complex (E −1223.712126, junction −7.8°, rings closed); relaxed scan max 2.094 Å consistent |
| product release | re_p2_prod_cis_opt → cis-P2 + RhCl(CO)2 | +58.3 (ΔE) | +44.2 (ΔG, 1 M) | product complex junction **+0.5°** (cis ref −2.7°); cyclobutane (C1-C2-C6-C7) and THF rings closed; H inventory unchanged |

**cis identity:** mc_c2c6_cis junction −39.5° (cis), **6.5 kcal/mol more stable** than the trans rhodacycle; cis product complex **24.1 kcal/mol below** trans product complex. The cis-fused rhodacycle and product were constructed by branch reflection at C6 (inverting the forming stereocenter) and fully relaxed; the cis-selective OA TS then connects the π-complex directly to the cis rhodacycle, so the cis-P2 branch is connected **without any post-hoc stereochemical correction**.

**Bond bookkeeping (P2):** two new σ bonds C2–C6 and C1–C7; allene central carbon C7 becomes the exocyclic alkene carbon (C7=C8 1.396 Å in the complex); **no H migration**. CO inventory: 2 CO throughout.

**Trans alternative (wrong product):** ts_oa_c2c6 (junction −173.8° at TS; IRC B endpoint −179.9°) → mc_c2c6_trans → ts_re_p2_trans (−250i, IRC-verified) → trans product complex (junction −175.4°). This branch gives the trans-fused diastereomer, not the target.

## 4. Kinetics: demanding steps, resting state, and branch comparison

- **Kinetically demanding LOCAL steps:** P1 = allylic H transfer **ts_h_p1** (ΔG‡ 33.8); cis-P2 = C1–C7 reductive elimination **ts_re_p2_cis** (ΔG‡ 19.5).
- **Resting state (1 M):** **re_h_p1_prod** (P1 product π-complex, G = −1223.536682 Eh), the lowest-G bound intermediate; product release is endergonic (+44.2 kcal/mol at 1 M) because the 16e RhCl(CO)2 fragment binds the exocyclic alkene strongly (η²-C7=C8, both CO retained).
- **Resting-state-referenced (energetic-span) barriers:**
  - P1: G(ts_oa_c1c7_v4) − G(re_h_p1_prod) = **62.4 kcal/mol** (highest global P1 point is the coupling/β-H TS, not ts_h_p1).
  - cis-P2: G(ts_oa_c2c6_cis) − G(re_h_p1_prod) = **44.5 kcal/mol** (ts_re_p2_cis lies only 5.3 kcal/mol lower).
  - **Difference: 17.9 kcal/mol favoring cis-P2** (ΔE version: 67.7 vs 47.8, diff 19.9). The trans-P2 branch span is 56.7 kcal/mol.
- **Reference conversions (explicit):** local barriers use each step's immediately preceding minimum; resting-state barriers use the single common lowest-G intermediate. The branch difference equals the highest-TS G difference and is therefore **independent of the resting-state choice**; at experimental dilution product release is less endergonic and the operative resting state may shift, but the 17.9 kcal/mol kinetic preference is unchanged.
- **Thermodynamics:** S→P1 ΔG = −31.4, S→P2 ΔG = −29.0 kcal/mol; **P1 is 2.4 kcal/mol more stable**. The model thus predicts kinetic preference for cis-P2 with thermodynamic preference for P1 — consistent with a kinetically controlled cycloisomerization whose selectivity is set at the oxidative-coupling stage.

## 5. Alternatives and the role of coordination/ligand exchange

1. **Wrong-bond C1–C6 reductive elimination** from the rhodacycle: relaxed-scan barrier ≈ **77.8 kcal/mol (E)** above the cis rhodacycle (72.1 above trans) — prohibitive; the scan endpoint relaxes to a strained off-path Rh(III) metallacycle (E −1223.688999).
2. **Regio-alternative C1–C6 oxidative closure** from the chelate: scan barrier ≈ **51.2 kcal/mol (E)** vs 12.3 for the productive cis C2–C6 OA — excluded.
3. **cis vs trans oxidative coupling:** the cis-selective OA TS is **4.9 kcal/mol (G) below** the trans-selective OA TS; combined with the 6.5 kcal/mol more stable cis rhodacycle and the 11 kcal/mol lower trans-RE span penalty, cis selectivity is established at OA and reinforced at RE.
4. **CO dissociation / ligand-exchange alternatives:** Rh–CO stretch scans from cand3/cand4 rise monotonically (~**+33 kcal/mol at 3.5 Å**) with **no dissociated minimum** — endpoint relaxation recombines both CO (Rh–CO 1.909/1.933 Å). The low free [CO] = 0.0085 M shifts any CO-releasing step by only RT ln(0.0085) = **−2.8 kcal/mol**, far from compensating. Hence the productive network retains **2 CO per Rh** at every step; no CO-loss pathway is competitive. Alkene/allene **pose exchange** (η²-allene ⇌ η²-alkene chelate) is facile (ΔG‡ 8.3) and gates which coupling geometry is accessible: the chelate pose enables both branches, and the substrate conformation at the OA TS (which face of C6 attacks C2) determines cis vs trans.
5. **CO-insertion carbonylation products** are explicitly out of scope per the task.

## 6. Ligand/CO inventory and electronic-state consistency

Every computed intermediate/TS: Rh + Cl + 2 CO + intact C9H14O (30 atoms, charge 0, singlet). Rh cycles Rh(I) (π-complexes) → Rh(III) (hydride/η³-allyl, rhodacycles) → Rh(I) (product complexes). The dimer supplies 2 RhCl(CO)2 units on Cl-bridge opening; its dissociation free energy was **not** computed (speciation out of scope), so all absolute barriers are referenced to the monomer. Free CO is a spectator at 0.0085 M; no productive step exchanges free CO, so no concentration correction applies to the reported barriers.

## 7. Limitations and unresolved items

- BP86/def2-SVP (GGA, double-zeta): absolute barriers carry several-kcal/mol uncertainty; no hybrid/triple-zeta refinement. Branch **differences** are more reliable.
- Implicit CPCM solvent; no explicit dioxane coordination; quasi-RRHO low-frequency treatment.
- The cis OA TS IRC job (job_b69eeb40ab4a45d59952cec517980c08) was killed by an infrastructure disk-I/O error after both direction trajectories were saved; pathway validation was completed by full relaxation and structural verification of the saved endpoints (chelate conformer F, cis rhodacycle conformer B), not by a rerun. The cis RE TS IRC (job_02b832777fc6496ab6477580cb0aee10) completed normally with both endpoints relaxed and verified.
- Dimer bridge-opening energetics and full solution speciation not computed; resting-state assignment evaluated at 1 M standard state only.
- Conformer space sampled by targeted scans and branch-reflection constructions, not exhaustively.
- An early non-stationary Hessian batch (`batch_053b3952590f4c6b8acf6f7306300c10`) was invalidated and **excluded** from all evidence; every reported frequency comes from a converged stationary-point job. Infrastructure episodes (disk-full LEANSCF crashes) were recovered by resubmitting from last saved geometries with new submission keys and the SlowConv simple-line keyword; no scientific parameters were changed.

## 8. Evidence index (managed jobs)

Full machine-readable evidence (native input decks, stdout logs, geometry files, settings, validation) is in `report/results.json` (`evidence` array, 46 entries). Key jobs:

- Ledger: job_5a31484a17ae46168a9978eaa2f997b1 → `outputs/thermo_ledger_extended.json`
- Metrics: job_62fcff7627094f5991dbd7a0bc8c99d4 → `outputs/final_metrics.json`
- cis RE TS opt/freq: job_040d933ceba647c6babbf497d942943b / job_9962059f9b2f47b485f516daf4aea658; GV job_598294b243fe4df4b9d05a33cdf77a66
- cis OA TS opt/freq: job_31da1e03deca43e69aac5de357126af4 / job_de1ad27ff8e840138c87a55a9a140fb0; GV job_797410adf1e646e4bc967e92774e6538
- cis product complex opt/freq: job_811badac69654ac5bd348353a276d83f / job_04ef623d6fca46d29a5527962113b57d; GV job_547ae816a4214b54853bae59a5189721
- chelate freq: job_c50ff9c23b8547278523dd1219ffdeeb; GV job_95b1aa8a713745969d49d8060c1aef99
- Geometry/stereo audits: job_23db28faa8974125b3ecda40a1c29bdc, job_fa7603b2a68e46cd9156d64431a3a5e0, job_555b422b18704fb4a101a3a7ba2b4410, job_52a2b2131c4846be83da59933b9fc9fc, job_244f7705aab24bb1a04156f1534d37cf, job_d47fb27bf6774f68b63c31325c621159
- IRCs: job_1940904bdd634c26aaddfc100b9dba3c (OA C1-C7 v4), job_b685e86eab6548f696bedc0828360cf8 (OA C2-C6 trans), job_72c6ed4222d440ed82ead63514756e23 (H-transfer), job_03181fa3d2ca49dfafcbf7910408947d (C-H RE), job_01ad1245036c4f468bd9e9c3dd1767bf (trans RE), job_02b832777fc6496ab6477580cb0aee10 (cis RE, endpoints relaxed in job_c968afb2157d477da18000ec9a2aece2 / job_c4692b20d6354ae7923b600393569fa4), job_b69eeb40ab4a45d59952cec517980c08 (cis OA, infra-killed; saved endpoints relaxed in job_5608b6f1a04e4d29b63e22e0cd31e4bd / job_1fb9ac8f9fb34984884ad52c697aefcd)
- Scans: job_f725ca1425144eab8d77355659ee13f7 (cis RE), job_c8fa9fe44b8e46bda1c5c8c502ff91f4 (trans RE), job_6148cc12e5f04bf59ce74f26620c6d92 (H-transfer), job_4d1b1c9e4e3845849046f9d67479b1fe (C-H RE), job_1d60cb3af0a4438b98e5290a012f319b (wrong-bond RE), job_d35c28baa949461ab4ff99885a91bbb5 (C1-C6 OA), job_fcd1bd167fcd4e8682a450c57db313ad (CO dissociation)
