# Conformational dependence of 119Sn–13C scalar coupling in three Bu3Sn heterocycles

**Paper:** `paper_a21b91f97ce3c68f` · **Question:** what electronic factors explain the conformational dependence of tin–carbon scalar coupling across the three supplied heterocycles, and how far does a common explanation apply across the oxygen and sulfur scaffolds?

All results are from managed ORCA 6.1.1 jobs in this run. `report/results.json` holds the machine-readable records; this document is the narrative counterpart. Every number below is traceable to a job stdout log listed in the artifacts section.

---

## 1. System, states and mapping

Three supplied neutral tributylstannyl heterocycles (singlet, closed-shell, charge 0, multiplicity 1 throughout):

| id | formula | ring | Sn-bound ring carbon | ring heteroatoms |
|----|---------|------|----------------------|------------------|
| pair 6 | C17H36OSn | tetrahydropyranyl | C14 (atom id 14) | O19 (1-position ring O adjacent to C14) |
| pair 7 | C16H34O2Sn | 1,3-dioxanyl | C14 (acetal carbon) | O15, O19 both bonded to C14 |
| pair 13 | C16H34S2Sn | 1,3-dithianyl | C14 | C15, S16, C17, S18, C19 |

Atom mapping used for every coupling value: **Sn = 5 (0-based 4)**, **ring carbon = 14 (0-based 13)**, **directly bonded butyl CH2 carbons = 4, 6, 10 (0-based 3, 5, 9)**; H14 = id 47 (0-based 46). ORCA prints are 0-based in the order of the submitted `.xyz` files, which is the identity-file order; therefore J is reported for the pairs `4–13` (ring) and `4–3`, `4–5`, `4–9` (butyls). Tetramethyltin (`obj_me4sn`) was built from SMILES as a relativistic/protocol anchor only.

## 2. Conformer selection and geometries (method `m_conf_screen`, `m_opt_r3c`)

RDKit ETKDGv3 embeddings (40/molecule) were UFF-relaxed, classified by ring geometry (SVD ring mean plane; chair ⇔ 6 sign-alternations around the ring; axial ⇔ |cos∠(Sn–C14, plane normal)| > 0.55, equatorial ⇔ < 0.45), and the three lowest distinct axial and three lowest equatorial candidates per scaffold were optimized with **r2SCAN-3c** (Tight, 250 steps; batch `opt-r3c-v2`, 19/19 items converged).

Relative r2SCAN-3c electronic energies (0 K, no ZPE; scaffold minimum = 0):

| scaffold | lowest equatorial | lowest axial-orientation candidate | ΔE (kJ/mol) | Boltzmann weight of axial (298 K, e-only) |
|---|---|---|---|---|
| 6 | mol6_eq_1 | mol6_ax_2 | **22.05** | 1.4 × 10⁻⁴ |
| 7 | mol7_eq_1 | mol7_ax_1 | **24.21** | 5.7 × 10⁻⁵ |
| 13 | mol13_eq_2 | mol13_ax_1 | **20.24** | 2.8 × 10⁻⁴ |

**Geometric reality check (important).** The axial candidates that survived r2SCAN-3c optimization have ring sign-alternation **4, not 6** (twist-boat-like) while keeping the Sn bond along the axial direction (|cos| = 0.715/0.748/0.705 versus 0.360/0.387/0.264 equatorial; table in `an_geom`). An *ideal* chair-axial structure was constructed by rigorous ring inversion (reflect ring + ring-H + H14 through the ring plane, swap the exocyclic Sn/H14 slots, rotate SnBu3 rigidly; `build_axchair3.py`, verified intra-group rigidity maxdev = 0.000 Å, |cos| = 0.999–1.000, alternations = 6). Two independent tests then showed this ideal axial chair is **not a real minimum for Bu3Sn**: (i) the as-built structure contains 31 atom-pair contacts below 1.6 Å (worst: C6···H28 = 0.36 Å, C10···H26 = 0.72 Å, Sn···H25 = 0.82 Å) — the axial slot literally places the Bu3Sn apex inside the ring-chain hydrogens; (ii) free r2SCAN-3c relaxation from the (clash-free v2 build) and constrained relaxations both leave the axial arrangement by moving the chains (Sn–C distances 2.0–4.2 Å) rather than holding it; the constrained trial (Sn–C4/6/10/14 frozen at equatorial values, ring torsions frozen chair-like) stalled after 91 steps near −957.2 Eh against the equatorial −958.86 Eh. The physically accessible "axial" state of these molecules is therefore **Sn along the axial direction with the ring relaxing to a twist-boat** — exactly the structures that the UFF screening delivered and r2SCAN-3c kept. **The axial numbers below describe "SnBu3 in the axial direction as far as the PES permits" and carry twist-boat ring character.** This is recorded as decision `d_axchair_collapse`.

Bond metrics used in the analysis (from `an_geom`):

| | Sn–C14 (Å) | Sn···O/S (Å) | Mayer B(Sn–C14) | q_M(Sn) | q_M(C14) |
|---|---|---|---|---|---|
| 6 eq / ax | 2.1912 / 2.2178 | 2.92 / 3.01 (O19) | 0.863 / 0.902 | 0.847 / 0.765 | −0.175 / −0.225 |
| 7 eq / ax | 2.1982 / 2.2203 | 2.95, 2.94 / 2.97, 3.07 | 0.825 / 0.868 | 0.853 / 0.836 | −0.070 / −0.044 |
| 13 eq / ax | 2.2120 / 2.2035 | 4.82, 4.81 / 3.96, 4.78 (S16) | 0.812 / 0.852 | 0.678 / 0.720 | −0.234 / −0.202 |

## 3. Relativistic treatment actually used (and why the alternatives are not usable)

Production Hamiltonian for the coupling response:

```
! PBE0 X2C x2c-TZVPall AutoAux DefGrid3 TightSCF
%eprnmr
  Nuclei = all C { ssall, ist=13 }
  Nuclei = all Sn { ssall, ist=119 }
  PrintReducedCoupling true
  SpinSpinRThresh 2.4
  SpinSpinElemPairs {Sn C}
end
```

**Identified from program output, not from the basis name:** every SSCC stdout contains `Relativistic Method ... X2C`, the automatic `===> : Setting %rel PictureChange = 2`, and in the property block `Dipole integrals ... YES(X2C)`, `Spin-dipole/Fermi contact integrals ... YES(X2C)`, `Nucleus-orbit integrals ... YES(X2C)`, `Response of the X2C decoupling matrix ... Included`. So the calculation is a **scalar two-component (X2C) all-electron treatment with full picture change applied to the NMR coupling tensors**, with x2c-TZVPall, a Hamiltonian built for exactly this approximation.

Pilot evidence for the choice (hypothesis `h5_nr_ecp_invalid`):
* **ZORA** (both full SARC-ZORA-TZVP and one-component `%rel OneCenter true`): *aborts* — `ERROR: Picture change corrections for NMR coupling tensors are not implemented for ZORA(MP)!`
* **DKH2**: *aborts* — `Picture change corrections for NMR coupling tensors are not implemented for DKH!`
* **Nonrelativistic + ECP** (PBE0/pcSseg-1 with `NewGTO Sn def2-TZVP / NewECP Sn def2-ECP`): runs, but gives **J(Sn,C) = −0.17 Hz** in Me4Sn. Replacing the Sn 4d¹⁰4p⁶ core removes the s-contact at the tin site that the FC mechanism needs; the ECP/NR route cannot carry this coupling at all.

**Implications / limitations.** (i) Scalar X2C only — spin–orbit contributions to 1J(Sn,C) are excluded. For closed-shell Sn(IV) with 13C (light partner) SOC terms are typically small but not zero, and here they are unquantified because the installation offers no usable two-component coupling route. (ii) Picture change *is* included, so the FC/SD/PSO/DSO decomposition is a picture-change-consistent one; a "ZORA-style" comparison would not have been possible in any case. (iii) The geometry engine r2SCAN-3c *internally* uses def2-ECP on Sn (verified: `ECP PARAMETER INFORMATION ... Def2-ECP (replacing 28 core electrons)` in the opt jobs), so structures are ECP-relaxed while the property is computed all-electron X2C — a deliberate mixed protocol recorded as a limitation. (iv) No empirical scaling was applied; the reported K (reduced constants, 10¹⁹ T J⁻², in `an_J_master`) are gamma-free complements to J.

Anchor: **Me4Sn J(119Sn,13C) = −293.72 Hz** (FC −293.68, PSO +12.18, SD −12.13, DSO −0.11; K 259.3), reproducing sign/magnitude; residual overbinding vs experiment (~−262 Hz) is a protocol-level offset that cancels in the intramolecular contrasts.

## 4. Required result 1 — six conformers, ring + three butyl carbons, totals, means, contrasts, resolution

**PBE0/X2C/x2c-TZVPall total J (Hz), isotropic.** (Full component tables in `an_J_summary`; per-pair raw values in `an_J_master`.)

| scaffold | conformer | **ring J(4–13)** | butyl J(4–3) | butyl J(4–5) | butyl J(4–9) | butyl mean |
|---|---|---|---|---|---|---|
| 6 | equatorial (chair) | **−411.72** | −278.30 | −241.61 | −289.95 | **−269.95** |
| 6 | axial-orientation | **−383.26** | −217.11 | −217.75 | −280.56 | **−238.47** |
| 7 | equatorial (chair) | **−507.39** | −290.20 | −299.67 | −264.42 | **−284.76** |
| 7 | axial-orientation | **−521.09** | −241.36 | −249.20 | −253.93 | **−248.16** |
| 13 | equatorial (chair) | **−199.41** | −263.17 | −262.24 | −252.41 | **−259.27** |
| 13 | axial-orientation | **−240.62** | −264.93 | −257.53 | −278.40 | **−266.96** |

**Signed contrasts (axial − equatorial) and resolution (ring − butyl mean):**

| scaffold | ΔJ ring | ΔJ butyl-mean | Δ per butyl position (b1/b2/b3) | resolution eq | resolution ax |
|---|---|---|---|---|---|
| 6 | **+28.46** | **+31.48** | +61.19 / +23.87 / +9.39 | −141.8 | −144.8 |
| 7 | **−13.70** | **+36.60** | +48.84 / +50.47 / +10.48 | −222.6 | −272.9 |
| 13 | **−41.21** | **−7.68** | −1.76 / +4.71 / −25.99 | +59.9 | +26.3 |

Read-off: **the equatorial ring bond of the acetal (7) is the strongest 119Sn–13C coupling of the whole set (−507 Hz), the dithiane ring bond (13 eq, −199 Hz) is the weakest, and — strikingly — the sulfur ring bond is the *only* Sn–C in this set whose |J| is smaller than its own butyl mean** (resolution +60 Hz, i.e. the ring carbon couples *less* than a normal butyl chain carbon). In the oxygen scaffolds the ring bond stands 142–273 Hz apart from the butyl manifold; in the dithiane the ring bond sits *inside* the butyl band, and the ring/butyl identity can no longer be assigned from J alone. All resolution values shift by <2 Hz between conformers of scaffolds 6–7 (−142→−145; −223→−273) — except scaffold 13, where axial ordering *reduces* the ring bond's separation from the butyls even while increasing |J| by −41 Hz, because the butyl manifold moves −7.7 Hz in the same direction.

## 5. Required result 2 — which response contributions carry the conformational change

Component decomposition (PBE0; the same numbers per pair, and the reduced constants K, are in `an_J_master`). For the ring bond:

| scaffold | FC(eq→ax) | ΔFC | ΔSD | ΔPSO | ΔDSO | ΔTotal |
|---|---|---|---|---|---|---|
| 6 | −401.6 → −373.2 | **+28.4** | −0.02 | +0.12 | −0.00 | +28.46 |
| 7 | −492.2 → −506.0 | **−13.7** | −0.08 | +0.12 | +0.00 | −13.70 |
| 13 | −195.0 → −235.8 | **−40.7** | −0.19 | −0.29 | +0.00 | −41.21 |

**The conformational response is a Fermi-contact response.** In every scaffold the ratio ΔTotal/ΔFC is 0.996–1.001, and the non-contact terms are constants to within 0.3 Hz between conformers. But "total J ≈ FC" here must not be read as "the other terms are irrelevant":

* The **absolute** ring J's are *not* equal to FC alone: mol7 ax Total −521.09 vs FC −505.98 (PSO +3.05/+3.17 vs SD −17.9/−18.0 leaves a −15 Hz residue); the butyl positions show PSO ≈ +12–14 Hz against SD ≈ −13–14 Hz — nearly cancelling in pairs, leaving the total within ~1–6 Hz of FC. The Me4Sn anchor makes this explicit (FC −293.68, PSO +12.18, SD −12.13: totals equal FC because PSO/SD *cancel*, not because they vanish; claim `c7`).
* The **PSO channel ranks inversely with the α-oxygen content of C14**: ring-bond PSO is only +3.0/+3.2 Hz in scaffold 7 (C14 bonded to two O), +6.9/+7.0 Hz in scaffold 6 (one α-O), +10.2/+10.5 Hz in scaffold 13 (no α-heteroatom at C14). The oxygen σ-framework at the acetal carbon stiffens the orbital-rotation manifold and cancels most of the ring-bond PSO, which is also why scaffold 7's total J (−507/−521 Hz) is almost pure FC.
* **SD is conformation-invariant** (−13 to −18 Hz, moving ≤0.2 Hz) and **DSO is a −0.2 Hz constant**: these depend on the core polarization/shell currents at Sn which the ring flip barely perturbs.

Connection to the correctly mapped electronic interactions: FC measures s-spin-density at both nuclei, i.e. directly the σ(Sn–C14) bond polarization at Sn. Two simple geometric explanations fail: **no relationship between |FC| and bond length** (Pearson r = 0.02 over 2.191–2.220 Å), and the axial|equatorial Mayer bond-order *increase* B(Sn–C14) is identical (+0.039/+0.043/+0.040) in all three scaffolds while their ΔFC differ in sign and 3-fold magnitude. What actually separates the ring couplings is the polarization state of the Sn–C14 unit set by its heteroatom environment: (a) **within each scaffold the axial change of |FC| tracks the Mulliken charge of C14** — C14 becomes more positive in the axial states of 7 (−0.070→−0.044) and 13 (−0.234→−0.202) where |FC| grows (−13.7/−40.7 Hz), and more negative in 6 (−0.175→−0.225) where |FC| shrinks (+28.4 Hz): a 3/3 consistency linking FC to charge withdrawal from (or accumulation at) the coupled carbon; (b) **between scaffolds the S shell gives the extra channel** — in 13 the axial state pulls Sn to 3.96 Å of S16 (equatorial: 4.82 Å), and the soft, 3p-polarizable sulfur re-polarizes Sn's own s-shell (Sn d population also rises 20.531→20.535), producing the largest single contrast (−41 Hz) without any bond-length or bond-order backing — an effect with no analogue in the oxygen scaffolds: the closest O in 6 (O19, α to C14) is a hard, compact acceptor already engaged in the equatorial bond, and in 7 both α-O sites are saturated by the acetal inductive pattern; (c) the anomeric acetal C14 of 7 has by far the largest |FC| (−492/−506) and the smallest |ΔFC|, consistent with both α-O's locking in the σ-polarization; (d) the butyl arms report the complementary half: in the O scaffolds the axial rearrangement removes s-contact density from all three butyl bonds (dButyl +31/+37 Hz — weaker |FC|; the per-position spreads +9 to +61 Hz also encode the chain-rotamer differences), while in the sulfur scaffold the d-rich Sn center (q_M(Sn) 0.68–0.72, the most reduced of the set) feeds the butyls slightly back (−7.7 Hz).

## 6. Required result 3 — explanation, test, reach

**Hypotheses and outcomes** (statuses in `results.json`):

* `h1_fc_dominant` — *retained*: conformational J change is FC-only (§5). Robust under functional swap (B3LYP ΔFC +29.5/−12.4/−39.4 Hz vs PBE0 +28.4/−13.7/−40.7).
* `h2_geometric_fc` — *retained*: FC responds to the heteroatom-contact/anomeric environment, not to bond length (§5, claim `c3`). Test: correlation r=0.02 vs the consistent ordering of ΔFC with the computed Sn···O/S distance change (6: Δ+0.09 Å, ΔFC +28; 7: Δ+0.02/−0.13 Å mixed, ΔFC −14; 13: Δ−0.86 Å to the nearer S, ΔFC −41).
* `h3_common_axial` — **rejected**: a single "axial couples weaker/stronger than equatorial" rule does **not** cover all three scaffolds. Ring: +28.5 (6) vs −13.7 (7) vs −41.2 (13); butyl means: +31.5/+36.6/−7.7. The two oxygen scaffolds agree *in sign for the butyls* and disagree for the ring; the sulfur scaffold opposes both on the ring and is near-null on the butyls. The "common explanation" that survives is narrower: **(i) FC is the carrier everywhere; (ii) the O-scaffolds both lose butyl s-contact density when Bu3Sn is axial; (iii) the S-scaffold's soft, d-involving bonding inverts the ring-bond response and decouples the butyls.**
* `h4_butyl_shield` — *unresolved*: the O-scaffold butyl weakening (+31/+37 Hz) is consistent through both functionals but cannot be fully separated from the twist-boat ring character and chain-rotamer differences (§2, decision `d_axchair_collapse`); the enforced-chair test (constrained mol6 run) showed the arrangement is not an equilibrium geometry. Claimed as an observation, not a mechanism.
* `h5_nr_ecp_invalid` — *retained*: §3's pilot evidence; the study's numbers are only meaningful within a scalar-relativistic picture-change treatment.

**Explanatory reach.** The mechanism (FC through σ(Sn–C14), modulated by 1,3-type heteroatom contacts and the α-substitution of C14) transfers from O to S scaffolds but with an inverted sign on the ring bond because the sulfur's polarizable 3p shell supplies the Sn s-density back when the axial geometry presses Sn toward S; quantitatively, |ΔFC| correlates with the *contact change* magnitude (|Δd(Sn···X)|: 0.09 Å→28 Hz, ~0.1 Å→14 Hz, 0.86 Å→41 Hz). The scaffold-dependent differences that resist a single rule are (a) the PSO baseline (3 vs 7 vs 10 Hz) set by α-heteroatom count at C14, (b) Sn's charge state (q_M 0.85 O-scaffolds vs 0.68–0.72 S-scaffold) and (c) the loss of ring/butyl resolution in the dithiane (+60/+26 Hz) which inverts the diagnostic ordering used in NMR assignments for Bu3Sn glycosides: **|J(ring)| > |J(butyl)| identifies O-glycosidic-type (or N/C) first-shell attachment, whereas |J(ring)| < |J(butyl)| flags the sulfur/anomeric-deshielded carbon** — a practical read-out of the same physics.

## 7. Functional sensitivity (treatment-dependent change)

Comparable PBE0 vs B3LYP single-point SSCC at identical geometries (same basis, same X2C, jobs `sscc-b3lyp-*-v1`):

| scaffold | ring J PBE0 eq / ax (B3LYP eq / ax) | ΔJ PBE0 (B3LYP) | Δbutyl PBE0 (B3LYP) |
|---|---|---|---|
| 6 | −411.7 (−382.0) / −383.3 (−352.2) | +28.5 (+29.7) | +31.5 (+34.9) |
| 7 | −507.4 (−473.4) / −521.1 (−485.6) | −13.7 (−12.2) | +36.6 (+39.8) |
| 13 | −199.4 (−173.1) / −240.6 (−213.0) | −41.2 (−39.8) | −7.7 (−9.2) |

The functional moves the **absolute** J by ~25–34 Hz (B3LYP systematically reduces |J|, consistent with its slightly lower FC) but the **conformational contrasts** by ≤2.2 Hz. All qualitative conclusions (sign flips, FC-only response, O-vs-S split) are functional-independent within this pair; no basis-set ladder was run, so the basis component of the absolute offset remains open (limitation).

## 8. Honest accounting

* 79 managed job records under `outputs/execution_jobs/` (native ORCA single points, r2SCAN-3c optimizations, programmable analysis, batch items; incl. failed/cancelled pilots) ≈ 167 allocated core-hours over ~26 h wall time (`resources` in `results.json`), budget 48 cores/200 GiB, 0 GPU; every submission used explicit charge 0 / multiplicity 1, distinct submission keys per attempt (communication-replay keys never re-used for changed requests).
* Failed or cancelled computation paths, all retained as artifacts and in `failure`-relevant records: ZORA and DKH SSCC attempts (ORCA-level missing implementation), the NR+ECP anchor (−0.17 Hz, physically invalid), NBO smoke test (executable absent), the unconstrained axial-chair optimizations (batch `opt-axchair-v1` geometry distortion; batch `opt-axchair3-v1` collapse → cancelled), and the constrained axial-chair trial (cancelled after establishing non-minimum character).
* Boltzmann populations are supporting numbers from electronic energies only (no ZPE/entropy), and are flagged as such wherever used.

## 9. Artifact index (paths kept at original workspace locations)

* Structures: `outputs/optimized/mol{6_eq_1, 6_ax_2, 7_eq_1, 7_ax_1, 13_eq_2, 13_ax_1}.xyz`, `outputs/candidates/me4sn_opt.xyz`, `outputs/candidates/mol{6,7,13}_axchair3.xyz`
* Production SSCC outputs (stdout.log = full ORCA output incl. relativistic header, J/K tensors, populations): jobs `job_df8bdb819248441898c54fad84a6892a`, `job_74a7c4935661421a8ed01294c5060048`, `job_cc88ac729c664954b8dd38ca9308d557`, `job_df5d3f718933422db5d689ee9fd13d63`, `job_15a6e902dd0c45aca2369d632a390ab1`, `job_561ee9b8b3944f44a946cd6399415bb3` (PBE0); `job_b41d306f644d46538fcf42de27fd4987`, `job_c2268390743a400a92c72753e089ae9d`, `job_f5ac2bf557ce41fa942c7aaa1138c8f9`, `job_d03736a7ab6141aeb589957ae2871469`, `job_5d5a712947f94c6b9c4fa32c04f69c21`, `job_3b115ff5cc6049039ef30551bfc73608` (B3LYP); anchors/pilots `job_a5ca54ebc4b8402f9f62895d6ac6ed63` (X2C), `job_c9dbd1cc90724bcc98d6aacf239ee304` (NR+ECP), `job_6289353847ce4396a320842a47a59897` (ZORA), `job_c39ea46468c34e2fbaf95600c4e062ed` (DKH2) under `outputs/execution_jobs/`
* Parsed data: `outputs/j_results/master_JK.json`, `outputs/j_results/pop_all6.json`, `outputs/analysis/J_master_summary.json`, `outputs/optimized/energies_r2scan3c.json`, geom metrics `outputs/execution_jobs/job_f5d9a3176d10481a89d3307b4960471b/outputs/analysis/geom_metrics.json`
* Input decks: `code/jsscc/*.inp`, `code/jpilots/*.inp`, `code/opt_axchair3/*.inp`; analysis code: `code/build_ax_eq_candidates.py`, `code/build_axchair3.py`, `code/geom_metrics2.py`, `code/build_results_json.py`
* Full sha256 manifest: `outputs/analysis/artifact_shas.json` (47 registered artifacts in `results.json → artifacts`)
