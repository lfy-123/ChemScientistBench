# Ir–Ir bonding in the neutral singlet Hap model Ir₂(Hap)₄

**Question.** What structural and electronic features account for the short Ir–Ir contact in the supplied dimer, and how do the metal–ligand environment and relative arrangement of its coordination units constrain that account?

**System studied.** The complete neutral singlet Hap model Ir₂(Hap)₄ (C₂₄H₂₀Ir₂N₄O₄, 54 atoms) exactly as defined in `data/Hap_core_identity.json`, in the gas phase. The experimental Egan dimer (Ir–Ir = 2.5584(4) Å, reported diamagnetic) is used only as an observation to be interpreted; the Hap model omits the Egan straps and tert-butyl substituents.

**Level of theory.** ORCA 6.1.1, PBE0-D4/def2-SVP with the def2-ECP for Ir (28-electron core, scalar relativistic), RIJCOSX; charge 0, multiplicity 1 throughout. Critic2 1.2.1081 for QTAIM, GoodVibes 4.3.0 for thermochemistry (298.15 K, gas phase, 1 atm). Every electronic-structure quantity below comes from a managed job; raw outputs are preserved under `outputs/`.

---

## 1. Answer

In this model the short Ir–Ir contact is a **stack-stabilized, non-classical interaction between two closed-shell Ir(N,O)₂ coordination units**, and the *relative orientation* of those units is what makes the contact possible. The interaction is net attractive but is assembled from large opposing contributions rather than from one bonding orbital; it is charge-transfer/electrostatic in dominant character, opposed by a very large Pauli repulsion, and it is not a classical two-centre metal–metal bond.

### 1.1 Structure and stationary character

The lowest-energy stationary point found in a finite orientation search is the **stacked/offset** arrangement `P0_T3_t090`:

| Quantity | Value |
|---|---|
| d(Ir–Ir) | **2.5107 Å** (adopted); 2.5104 Å for the lowest member `P0_T4_t000` |
| Ir–Ir axis vs. the four chelate planes | 6.0°, 174.0°, 174.0°, 6.0° (axis ⟂ to two of them) |
| angle between the two coordination-unit planes | 35.2° |
| Ir–N | 1.9300–1.9338 Å |
| Ir–O | 2.0055–2.0169 Å |
| N–Ir–O chelate angle | 79.04–79.27° |
| aryl C–O / C–N | 1.2938–1.3024 Å / 1.3460–1.3551 Å |
| Löwdin charge on each Ir | −0.0568 e |
| analytic Hessian | 0 imaginary perturbations; lowest real mode 8.85 cm⁻¹ |

The metal–ligand environment is therefore a compact, planar N,O-chelate environment: each Ir is four-coordinate, held by two bidentate iminoxolene-type N,O donors, with near-neutral metals in a strongly covalent, delocalized donor environment. The near-zero Löwdin charge is consistent with the task's instruction not to impose a localized oxidation partition, and it does not support a formal Ir oxidation label.

The 8.85 cm⁻¹ mode is very soft — the stacked arrangement can librate almost freely about the Ir–Ir axis — so the structure is a genuine stationary point but only shallowly confined along that coordinate. **No global minimum is claimed**: 18 rigid candidates were screened with xTB GFN2 and six orientations were optimized with DFT (Section 4).

The calculated 2.5107 Å is 0.048 Å shorter than the experimental 2.5584(4) Å. Given the truncated model and the single DFT level, this is a consistency check, not a reproduction of the experimental value.

### 1.2 Net metal–metal bonding account

ETS-NOCV decomposition of the Ir(Hap)₂ | Ir(Hap)₂ interaction at the adopted geometry (fragment 1 = Ir1 + Hap1 + Hap2 + H51/H52; fragment 2 = Ir2 + Hap3 + Hap4 + H53/H54; both fragments doublets because the fragment electron count including the def2-ECP cores is odd):

| Term | kcal/mol | Role |
|---|---|---|
| Electrostatic | **−67.93** | supports the contact |
| Pauli | **+321.81** | strongly opposes it |
| Orbital | **−147.30** | supports it |
| ΔE⁰(XC) (second order) | **−132.32** | supports it |
| Dispersion | **−18.35** | supports it (secondary) |
| **Bond Energy** | **−44.09** | net attraction |

The terms sum exactly to the printed bond energy (−44.09 = −67.93 + 321.81 − 147.30 − 132.32 − 18.35). This is a *net* attraction built from very large opposing pieces, not the work of a single bonding term.

Within the NOCV channels the leading pair (eigenvalue −0.9476 e) contributes **DE = −53.31 kcal/mol** but with **DT = −147.53** and **DV = +94.22 kcal/mol**: the large positive charge-flow term means this dominant channel is largely an electrostatic/charge-transfer channel, not shared-electron bonding. The strongest genuinely covalent single channel is the fourth (−10.64 kcal/mol, DV = −3.97 kcal/mol). Summing over channels, DE = −73.65, DT = −363.75, DV = +290.10 kcal/mol. ORCA itself warns that "at least one of the NOCV eigenvalues is too large", so the individual channel numbers are indicative.

**Spatial evidence that both metals and the ligands participate** (per-MO Mulliken populations, ORCA `Print[ P_AtPopMO_M ] 1`):

| Orientation | HOMO | metal share of HOMO | LUMO | metal share of LUMO | K–S gap |
|---|---|---|---|---|---|
| stacked (adopted) | MO128, −5.4071 eV | **12.2 %** (6.1 % per Ir) | MO129, −3.1728 eV | **24.4 %** (12.2 % per Ir) | 2.234 eV |
| eclipsed | MO128, −5.1456 eV | **63.4 %** | MO129, −3.3848 eV | 23.0 % | 1.761 eV |
| side-on | MO128, −5.3187 eV | 25.4 % | MO129, −4.5241 eV | 29.0 % | 0.795 eV |

In the adopted structure the frontier occupied orbital is ligand-dominated (87.8 % ligand) while the frontier empty orbital is a metal–donor combination (24.4 % on the two Ir, 36.5 % on the O/N donor atoms of the two fragments). The three lowest virtual orbitals of the adopted structure carry 24.4 %, 34.7 % and 63.6 % metal population. (Mulliken partitions are scheme dependent and ORCA prints only above 0.1 %, so all percentages are lower bounds.)

**QTAIM** (Critic2 on the SCF PBE0-D4/def2-SVP density exported from ORCA as wfx with ECP core densities) finds exactly **one Ir1–Ir2 bond critical point** in the adopted structure, among 68 bond critical points: ρ = 0.0924 e Å⁻³, ∇²ρ = +0.1214 a.u., path length 2.5416 Å, **path angle 156.9°**. A positive Laplacian with a markedly bent path is the signature of a diffuse shared interaction rather than a compact two-centre metal–metal bond.

**Electronic character.** The adopted structure is a closed-shell singlet: the SCF is stable (ORCA `STAB`: "The stability analysis shows that the wavefunction is stable", stability eigenvalues 0.00488, 0.00554, 0.02376 Eh, all positive); the broken-symmetry solution lies 0.0046 kcal/mol *above* the closed-shell RKS solution and ORCA's HDvV analysis reports a numerically degenerate (not finite) coupling; the triplet at the same geometry lies 15.76 kcal/mol (+0.683 eV) higher. This is consistent with the reported diamagnetism of the experimental dimer. Only one alternative spin state and one broken-symmetry solution were computed, so no ordering over spin states is claimed.

### 1.3 Orientation test

Three orientations were optimized independently at the same level and treated with the *same* fragment partition and the same analyses:

| Orientation | unit-plane angle | d(Ir–Ir) / Å | rel. E / kcal mol⁻¹ | ETS-NOCV bond E | 1st NOCV DE | Ir–Ir QTAIM path | Mayer Ir–Ir |
|---|---|---|---|---|---|---|---|
| stacked (`T3_t090`) | 35.2° | 2.5107 | 0.008 | −44.09 | −53.31 | **yes**, ρ = 0.0924 | 0.713 |
| eclipsed (`T3_t000`) | 179.8° | 2.6535 | +11.80 | −32.97 | −36.49 | **no** | 0.566 |
| side-on (`T0_t000`) | 180.0° | 4.4397 | +49.93 | +6.34 (repulsive) | +5.86 (destabilizing) | **no** | none |

(A fourth, partially opened orientation `T2_t000`, in which one chelate detaches from its metal, lies +91.31 kcal/mol higher with d(Ir–Ir) = 3.1779 Å; it is a consistency check on the trend, not a competing minimum.)

Three things change together and consistently: the distance, the net interaction energy, and the topological Ir–Ir link. The Mayer index moves 0.713 → 0.566 → absent, and the Kohn–Sham gap 2.234 → 1.761 → 0.795 eV. Crucially, the **orbital term stays stabilizing in the eclipsed case (−97.76 kcal/mol)**, so the orientation dependence is *not* simply the switching on and off of orbital interaction — it is the balance of the whole account that changes.

All three structures are independently optimized stationary points of their own basins. No connecting path or transition state between them was computed, and the test is a finite three-point comparison, not an orientational surface.

### 1.4 Relation to the experimental observation

What the model *does* support: a short Ir–Ir contact is intrinsic to a **stacked** arrangement of iminoxolene-supported Ir(N,O)₂ units, and it disappears (d = 4.44 Å, repulsive interaction, no topological bond path) when the units cannot stack. The calculated value of 2.51 Å is close to the observed 2.5584(4) Å, and the closed-shell singlet character is consistent with the reported diamagnetism.

What the model *does not* support: an experimental bond order, or a quantitative reproduction of the experimental distance. The Hap model omits the straps and tert-butyl substituents that plausibly govern the real inter-unit arrangement, so the 0.048 Å offset is not meaningful as agreement or disagreement, and the calculated absence of an Ir–Ir bond path in the eclipsed geometry says that the *topological* link is orientation-specific, not that no interaction exists there. The experimental observation is a distance and a diamagnetism report, not a bond order.

---

## 2. Objects, states and calculations

Four molecular objects and one experimental reference object are used, all built from `data/Hap_core_identity.json` without changing composition, connectivity or charge; atom numbering follows the identity file (Ir1 = atom 1, Ir2 = atom 2; Hap1 O3/N4, Hap2 O15/N16, Hap3 O27/N28, Hap4 O39/N40; N–H at 51–54). All are neutral (charge 0) singlets; the experimental Egan dimer is the one object that was not calculated.

| Record | What was done | Level / software | Outcome |
|---|---|---|---|
| `rec_xtb_screen` | screen 18 rigid candidate geometries | xTB 6.7.1 GFN2 tight opt | completed (16/18 converged) |
| `rec_pbe0_opt_set` | optimize six orientations | ORCA 6.1.1 PBE0-D4/def2-SVP TightOpt | completed (all 6 converged) |
| `rec_hessian` | analytic Hessian of the adopted structure | ORCA 6.1.1 | completed (0 imaginary) |
| `rec_pbe0_sp` | RKS single point: energies, gap, Mayer, Löwdin | ORCA 6.1.1 | completed |
| `rec_bs_probe` | broken-symmetry singlet (FlipSpin 1, FinalMs 0) | ORCA 6.1.1 | completed |
| `rec_triplet_probe` | triplet (UHF, multiplicity 3), same geometry | ORCA 6.1.1 | completed |
| `rec_stab_probe` | SCF stability analysis | ORCA 6.1.1 `STAB` | completed (stable) |
| `rec_eda_af` | ETS-NOCV, adopted geometry (AF fragment coupling) | ORCA 6.1.1 `EDA` | completed |
| `rec_eda_t3t000` | ETS-NOCV, eclipsed | ORCA 6.1.1 `EDA` | completed |
| `rec_eda_t0t000` | ETS-NOCV, side-on | ORCA 6.1.1 `EDA` | completed |
| `rec_qtaim_set` | QTAIM on three SCF densities | Critic2 1.2.1081 on ORCA wfx | completed |
| `rec_mopop_set` | per-MO Mulliken populations on three geometries | ORCA 6.1.1 | completed |
| `rec_thermo` | thermochemistry at 298.15 K | GoodVibes 4.3.0 on the ORCA Hessian | completed |
| `rec_eda_frag_fix` | establish the correct EDA fragment partition/spin | ORCA 6.1.1 | completed (after repair) |
| `rec_qtaim_action_fail` | typed QTAIM/density actions | toolbox typed actions | **failed** (superseded) |

### Thermochemical quantities (reported separately from the electronic ones)

Standard state: isolated molecule, gas phase, 1 atm; 298.15 K; rrHO entropy model with a 100 cm⁻¹ cut-off; molecular mass 812.89 amu, point group C₁.

| Quantity | Value |
|---|---|
| ZPE | 0.40971348 Eh (257.1 kcal mol⁻¹) |
| H(298.15 K) | −1652.31492752 Eh |
| S(298.15 K) | 3.00020614 × 10⁻⁴ Eh K⁻¹ |
| G(298.15 K) | −1652.40437866 Eh |

These are harmonic thermal corrections on the adopted structure only, and the very soft 8.85 cm⁻¹ mode makes the entropy correction approximate.

---

## 3. Key intermediate results and where they live

| Content | Path |
|---|---|
| Optimized structures (6) | `outputs/structures/orca_pbe0/P0_*.xyz` |
| Structural comparison table | `outputs/orca_pbe0_structure_table.json`, `.csv` |
| Coordination-unit orientation descriptors | `outputs/orientation_descriptors.json` |
| xTB orientation screen (16 converged) | `outputs/xtb_screen_table.json`, `.csv` |
| 18 rigid candidate geometries | `outputs/hap_candidate_geometries.json` |
| Summary of all 14 ORCA runs (energies, gaps, Mayer, Löwdin, ETS-NOCV, BS coupling, STAB) | `outputs/orca_output_summary.json`, `.csv` |
| Raw ORCA outputs | `outputs/orca_logs/*.out` (EDA ×4, sp, bs, triplet, stab, hessian, opt ×6, MO-pop ×3) |
| QTAIM summary (3 orientations) | `outputs/qtaim_summary.json` |
| Raw Critic2 logs | `outputs/critic2_qtaim_p0_*.log` |
| Per-MO Mulliken summary (3 orientations) | `outputs/mo_population_summary.json` |
| Thermochemistry | `outputs/thermochemistry/thermochemistry_T3_t090.json` |
| Native input decks | `code/native/eda/*.inp`, `code/native/mo/*.inp`, `code/native/critic2*/*.cri` |
| Analysis programs | `code/analyze_*.py`, `code/build_hap_candidates.py`, `code/make_eda_decks.py`, `code/make_mo_pop_decks.py`, `code/make_results_json.py` |
| Managed-job directories (all 79) | `outputs/execution_jobs/job_*/` |

---

## 4. Method, decisions and honest limits

**Decision path.** (i) The identity file supplies connectivity only, so 18 rigid candidate geometries were generated programmatically and screened with xTB GFN2 (two optimizations diverged and were excluded). (ii) Six orientations were then optimized at one common DFT level; the three stacked structures lie within 0.07 kcal mol⁻¹ of each other, which does not resolve them, so `P0_T3_t090` was adopted as the working structure and `T3_t000` and `T0_t000` were kept as the matched comparison cases. (iii) The EDA fragment partition had to be repaired twice: the fragment electron count including the def2-ECP cores is odd, so closed-shell fragments are impossible, and an early deck also mis-assigned the N–H hydrogens; the corrected partition (each Ir with its own two Hap units and their N–H hydrogens) with doublet fragments ran successfully and gave fragment spin populations of 1.0. (iv) The typed QTAIM actions failed (see below) and were replaced by a native Critic2 run on an ORCA wfx export, which carries the ECP core density.

**Failed attempts (none contributed a reported value).** Five early EDA decks and two fragment-misassignment decks aborted with ORCA "multiplicity (1) is odd and number of electrons (129) is odd -> impossible"; the typed QTAIM action failed three times (custom `seed_strategy` rejected; `smoothrho`/`tricubic` interpolations incompatible with "REFERENCE 1; field is not allocated"), the cube density export was rejected ("only density_source=mdci supports output_format=cube"), and one native Critic2 deck used an unsupported `DENSITY 1` command; three analysis programs failed (candidate builder exit 1; two ORCA-log parsers raised an IndexError while storing Löwdin charges) and were corrected in new versions; the analytic Hessian first exceeded the 16384 MB memory limit and succeeded with 49152 MB; two xTB optimizations diverged with "|grad| > 500". Full details are in `report/results.json` → `failure_report`, with job directories preserved.

**Limitations.** The Hap model is a truncation of the Egan ligand, so the calculated inter-unit arrangement is not forced by the real substituents. All electronic results come from one level of theory (PBE0-D4/def2-SVP, def2-ECP for Ir) with no spin-orbit coupling and no multireference treatment. The orientation test is finite (18 screened, 6 optimized, 3 analysed in depth) and is not a surface. The ETS-NOCV decomposition depends on the fragment partition and level and its channel eigenvalues are large; QTAIM describes a Kohn–Sham density and a critical point is not a bond order; Mulliken populations are partition dependent and truncated at 0.1 %. Only one alternative spin state was computed, which is a consistency check rather than an ordering. The thermochemical quantities are approximate harmonic corrections. No experimental bond order was derived.

**Resources.** 84 managed jobs were started in this run (66 succeeded, 16 failed and 2 were rejected before execution); summed job wall time ≈ 44 380 s and ≈ 69.85 core-hours of sampled CPU time. The 26 electronic-structure jobs dominate the wall time; the rest are candidate-construction, parsing, diagnostic and report-assembly jobs. Per-job records are in `outputs/execution_jobs/job_*/status.json`.

---

## 5. Conclusions and what remains open

1. A supported stationary structure exists: the stacked/offset arrangement at d(Ir–Ir) = 2.5107 Å with a zero-imaginary Hessian — *not* a global minimum.
2. The contact is a net attraction (−44.09 kcal mol⁻¹) whose stabilization is dominated by charge-transfer/electrostatic and second-order terms and opposed by a +321.81 kcal mol⁻¹ Pauli term, with no dominant classical shared-electron metal–metal bond orbital.
3. The relative orientation of the coordination units controls that account: distance, net interaction, leading NOCV channel, topological Ir–Ir link and scalar index all change systematically, and the orbital term remains stabilizing in the eclipsed case.
4. The model supports the qualitative inference that a short, non-classical Ir–Ir contact is intrinsic to a stacked arrangement of iminoxolene-supported Ir(N,O)₂ units; it does not reproduce the experimental distance quantitatively and does not establish a bond order. The corresponding structured claims are `cl_experimental_relation` (the stacking requirement, supported) and `cl_model_boundary` (the limit of what the truncated model can establish, supported); the claim that the structure is a global minimum is recorded as withdrawn rather than asserted.

**Still open.** Whether the Egan straps and tert-butyl substituents enforce the stacked geometry or impose a different inter-unit arrangement; whether explicit spin–orbit coupling or a multireference description changes the closed-shell picture; how the interaction energy varies continuously between the stacked and eclipsed arrangements along a connecting path; and whether the frontier-orbital assignment survives a partition-independent analysis.

*Structured result with resolved identifiers, quantities, claims, artifacts and provenance: `report/results.json` (contract `open-research.batch5.v2`).*