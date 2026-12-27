# Case 08 — Ni(OTf)₂/(S,S)-tBu-PyBOX catalyzed [3+2]-type cycloaddition of benzothiazole (A) + acyl-imidazole bicyclobutane (B) → cycloadduct P in CHCl₃

**Method of record:** B3LYP-D3BJ/def2-SVP, CPCM(chloroform), ORCA 6.1.1 managed native jobs; GFN2-xTB/ALPB(chloroform) (xTB 6.7.1) for geometry staging and screening only. Thermochemistry: 298.15 K, 1 atm, RRHO. All computed numbers below carry the job id of the managed run that produced them; failed and unfinished runs are listed with their job ids as evidence of scope limits, and are **not** used to support conclusions.

**Bottom line.** The binding mode, the bond reorganization producing the supplied connectivity, and the metal-free energy surface are computed and validated. The **enantiodetermining catalyst-bound transition states were not completed** (walltime and electronic-state instability), so **ΔG‡_R, ΔG‡_S and ΔΔG‡ = ΔG‡_S − ΔG‡_R are undetermined**, and the experimental 92.5:7.5 er (|ΔΔG‡| = 1.49 kcal/mol at 298.15 K) is neither reproduced nor refuted by these calculations. The predicted absolute configuration at the product saturated CH (mapped atom 27) is therefore reported as **unresolved**, with the full analysis of why and what would fix it.

---

## 1. Catalyst binding and activation of the bicyclobutane (BCB)

**Resting state.** [Ni(L)(OTf)₂] (L = (S,S)-tert-butyl-PyBOX, CIP 5S,17S verified from the mapped SMILES; 68 atoms, charge 0). Single-point spin comparison at a common geometry (jobs `job_343a7c45…` singlet / `job_c200b525…` triplet): triplet lower by **9.25 kcal/mol** (−4477.311252 vs −4477.296513 Eₕ), ⟨S²⟩ = 2.088–2.094 → open-shell triplet Ni(II) (d⁸) adopted for every Ni-bound species; wave-2 relaxed triplet single points give the same ordering for the 100-atom BCB complex C_ON (4.79 kcal/mol) and the 114-atom ladder reference INT_C0 (11.32 kcal/mol).

**BCB binding.** The acyl-imidazole B chelates through the carbonyl oxygen **and** the imidazole nitrogen: [Ni(L)(B-kO,kN-imidazole)(OTf-in)]⁺[OTf-out] ("C_ON", charge 0 overall, **two triflates per Ni in every compared state** — one inner-sphere, one outer-sphere; 100 atoms). Singlet/triplet single points: −5163.892425/−5163.900054 Eₕ (`job_3f334457…`, `job_6a7c3a4e…`). At GFN2 the relaxed triplet C_ON geometry **spontaneously opens the strained cyclopropane**: d(C9–C11) grows 1.54 → 1.93 Å in the loose optimization (`batch_0244d960…`, geometry retained in `outputs/triplet_xtb/C_ON.xyz`) — i.e. Ni(II) carbonyl activation makes C–C cleavage coupled to nucleophilic attack barrierless at the screening level, consistent with the Donohoe-type Ni/BCB manifold.

**Simplifications declared.** Implicit CPCM only (no explicit CHCl₃); counterion kept inner/outer-sphere but not separated to infinity; no BSSE; one representative ligand conformer per species. GFN2 diastereomer energy differences were *demonstrated to be artifacts* (17–100 kcal/mol gaps between mirror-related assemblies, e.g. `job_8e7d03d5`/`job_f13294d9`) and were used **only** for geometry staging.

## 2. Ring opening / closure bond reorganization giving the supplied P connectivity

Sequence established from converged DFT geometries (all singlets for the metal-free organic skeleton; Ni-bound analogues section 4):

1. N7 (benzothiazole N, activated/positioned by the complex) attacks BCB **C11** while **C9–C11 breaks** → ring-opened **benzothiazolium–enolate/carbanion zwitterion** (N7⁺; C9⁻ α to the Ni-coordinated enolate).
2. The C9 carbanion then closes onto benzothiazole **C2 (mapped atom 27)** → the supplied product skeleton; this last C–C bond formation **creates the stereocenter**.

Validation of connectivity at DFT level: relaxed open zwitterions `ZDFT_R`/`ZDFT_S` (`job_61696a4c…`, `job_7a4c2626…`) keep **d(N7–C11) = 1.47–1.50 Å** (new σ-bond), no C9–C11 bond, and hold C9 **2.56–2.57 Å** from C27 in a contact pair; constraining that pair to 1.55 Å regenerates exactly the supplied P bond table (`outputs/cip_final.json`, `job_96a7d52f…`: d(C9–C27) = 1.546 Å in both optimized products, P–C9/C27 bond present). Electronic driving force: **G(P) − G(Z) = −75.8 (R) / −75.9 (S) kcal/mol** (−79.3/−79.2 Eₕ-only) — closure of the 1,3-zwitterion is strongly exergonic, as expected for carbanion + thiazolium → C–C.

## 3. Metal-free surface: mirror-degenerate, and not enantioselectivity-relevant

13-point relaxed C9···C27 scans (3.40 → 1.50 Å, B 8 26 constraint, ORCA `Opt`) of both free zwitterion faces (`job_373fca4a…` R, `job_54412965…` S; verbatim arrays in `outputs/scan_free_profile.json`):

* Profiles agree at **every** grid point to ≤ 0.14 kcal (0.069 kcal max on the act profile) — the free R/S surfaces are numerically mirror images, as physics requires. There is **no intrinsic facial bias** of the substrate pair.
* The unconstrained Z geometries are contact-pair stationary points with **one small imaginary mode each** (−25.3 / −16.9 cm⁻¹, the C9···C27 libration; `job_19848d19…`, `job_12396865…`), i.e. conformer-stationary, not strict minima — recorded as an explicit uncertainty (≥0.2 kcal/mol per face) rather than hidden.
* Free product enantiomers: ΔG(P_R − P_S) = **−0.158 kcal/mol** (ΔE = −0.045) — degenerate within protocol noise (`job_6daf337e…`, `job_11e36c1e…`, 0 imaginary frequencies each). ΔG(Z_R − Z_S) = −0.248 kcal/mol.

Conclusion: **all enantioselection must come from the diastereomeric Ni-bound surfaces**, and the metal-free closure (43.9 kcal/mol constrained rise from the 2.6 Å minimum to 1.82 Å before the profile falls into the bonded well) is not a competent background pathway.

## 4. The enantiodetermining step: what was attempted and why it is unresolved

**Absolute-configuration pipeline verified first** (so that any TS gap would be interpretable): direct 3D CIP on the DFT-optimized geometries (`job_96a7d52f…` + builder16 check `job_99599b39…`): `outputs/Pa.xyz` → **C27 = R**, `outputs/Pb.xyz` → **C27 = S**; `ZDFT_R` collapses to R, `ZDFT_S` to S. SMILES tags and file names were never trusted.

**Ni-bound diastereomer ladder (triplet, charge 0, 2 OTf, 114 atoms).** Wave-1 optimizations started from rigid fragment assemblies; post-mortem: those guesses contain 0.3–0.8 Å non-bonded contacts, and the runs either drifted to unphysical electronic states — `job_f43a8ef0…` (INT2_R) reached ⟨S²⟩ = **4.39** vs 2.44–3.00 on the matched S side, energies 2600 kcal apart, cancelled — or to a C–H-activation structure (wave-2 NI2OTF, `job_6c27e4a7…`, converged but wrong isomer, −4482.828640 Eₕ). Wave-2 restarted from GFN2-relaxed, clash-free geometries (`outputs/PC_*_xtb.xyz`, gnorm < 0.01):

* matched triplet product complexes PC_R/PC_S: `job_f1ff257c…` stopped by walltime after 51 SCF cycles (last E = −5968.8934 Eₕ, final frame still d(C9–C27) = 1.55 Å, 6-coordinate Ni); `job_595ec2e6…` stopped after 40 cycles (−5968.9502 Eₕ, Ni sphere sparse/suspect). **Both unconverged → the 0.06 Eₕ (35 kcal) apparent gap is gradient noise, not chemistry, and is not quoted.**
* C9→C27 closure scans on both PC surfaces (`job_013abc34…`, `job_da6f8b12…`): walltime timeout, **0 completed frames**; entrance/complex variants C_ON, C_O, P_COMPLEX, PRC_4, PRC_5 all timed out unconverged (`job_594a664d…`, `job_7183c6e5…`, `job_5b010902…`, `job_61e8f56b…`, `job_57bc3df7…`); C_N failed in the SCF gradient (`job_0591fa80…`).
* No saddle on any Ni-bound surface has the required **one relevant imaginary mode**, and no IRC/displaced-endpoint connectivity check was possible, because no TS optimization ever completed.

**Result.** ΔG‡_R and ΔG‡_S (route convention: ΔΔG‡ = ΔG‡_S − ΔG‡_R; k_R/k_S = exp(ΔΔG‡/RT)) are **not computed**. The favored absolute configuration at C27 **cannot be predicted** from completed data; the sign of the facial preference of (S,S)-tBu-PyBOX Ni(II) remains an open question here. The experimental 92.5:7.5 er corresponds to ΔΔG‡ = 1.49 kcal/mol at 298.15 K; our computed metal-free reference (|ΔΔG| ≤ 0.16 kcal, and the numerically degenerate R/S free scans, ≤ 0.07 kcal) brackets what a converged diastereomeric TS gap *should* look like against, but no such gap was obtained. Within our uncertainty bounds, computation is **silent** on the er: it neither reproduces 92.5:7.5 nor contradicts it. The partial PC numbers above are reported strictly as failure evidence.

## 5. Physical origin — what the completed data *does* establish

1. **Binding-mode origin of activation:** kO(enolate-ready)+kN(imidazole) chelation puts the Ni(II) Lewis acid inductively on the C9–C11 bond; GFN2-relaxed C_ON opens C9–C11 to 1.93 Å without a barrier at that level — the ring strain release plus Ni–enolate stabilization pays for C–C cleavage (P lies 76 kcal/mol below Z at DFT).
2. **Stereocenter-determining event:** the C9–C27 closure (attack of the Ni-bound enolate carbon onto the benzothiazolium C2 face). Free faces are degenerate (section 3), so selectivity is purely the (S,S)-ligand pocket discriminating the two diastereomeric closure trajectories — the geometry framework for that discrimination (matched triplet PC_R/PC_S) was built and shown structurally sound (0.47 Å minimum pair pre-DFT, C27-CIP R/S inherited from DFT-validated products) but its DFT surface could not be converged in the budget.
3. **A 1.49 kcal/mol selectivity is at the edge of this protocol's reach:** our own metal-free enantiomer-pair residuals (0.16–0.25 kcal from identical-protocol noise plus the shallow-imaginary-mode uncertainty) show that sub-0.5 kcal resolution requires matched conformer/ensemble treatments and converged stationary points on both Ni surfaces; the failed runs quantify the missing piece.

## 6. Honest limitations & unresolved items (mirrors results.json `unresolved`)

* **No validated Ni-bound TS**: PC_R/PC_S opts, both PC closure scans, C_ON/C_O/P_COMPLEX/PRC_4/PRC_5 wave-2 opts all ended at the 96 h walltime unconverged; C_N failed; INT2_R spin-collapse (⟨S²⟩=4.39) and INT6/GFN2 SCF failures (`job_9ddcce0c`, `job_5a27b5e0` destroyed the zwitterion graph; INT6 GFN2 "self-consistent charge iterator did not converge") are documented failure modes.
* Six early cancelled-job directories became unreadable (result_index_error diagnostics for `job_a7f72e54…`, `job_80b81141…`, `job_a6a3b455…`, `job_7ec734f9…`, `job_07ef2a0c…`, `job_037e8bcc…`); their intended wave-1 replacements are exactly the wave-2 runs above, which also failed to converge.
* Entrance-step attack/opening barrier not quantified at DFT; binding-mode ranking (kO,kN vs kO vs kN) held at GFN2-qualitative level only.
* Single conformer per face; no Boltzmann ensembles; RRHO without quasi-RRHO; CPCM-only solvent; one ligand conformer.
* What would resolve it: frequency-stable triplet ladder from the retained converged geometries with (i) stability-checked U-B3LYP (⟨S²⟩ control ≤ 2.1±0.1 enforced mid-optimization), (ii) tight grid/DEF2-TZVP(-f) for the final TS pair, (iii) displaced-mode TS search seeded from the PC scan's 2.5–2.0 Å frames once available, and (iv) IRC confirmation of the C9–C27 forming coordinate.

## 7. Key numbers (all: B3LYP-D3BJ/def2-SVP/CPCM(CHCl₃), 298.15 K, 1 atm; per-file job ids)

| quantity | value | job |
|---|---|---|
| E[Ni(L)(OTf)₂] T − S single point | −9.25 kcal/mol (T lower) | job_343a7c45 / job_c200b525 |
| ΔG‡(Ni-bound R or S) | **not determined** | job_f1ff257c, job_595ec2e6, job_013abc34, job_da6f8b12 (timeouts) |
| ΔΔG‡ required for 92.5:7.5 | 1.49 kcal/mol | (data sheet) |
| ΔG(P_R) − ΔG(P_S) free | −0.158 kcal/mol | job_6daf337e / job_11e36c1e |
| ΔG(Z_R) − ΔG(Z_S) free | −0.248 kcal/mol | job_19848d19 / job_12396865 |
| max free-scan R−S deviation | 0.069 kcal/mol (13 pts) | job_373fca4a / job_54412965 |
| ΔG closure P−Z (free) | −75.8 / −75.9 kcal/mol | as above + job_40cd2120 / job_b6826c44, job_61696a4c / job_7a4c2626 |
| C27 CIP of Pa / Pb (3D-verified) | R / S | job_96a7d52f |

Complete provenance: `outputs/ENERGIES.md` (per-job ledger), `outputs/scan_free_profile.json`, deck directories `outputs/orca/*`, xyz inputs `outputs/PC_*_xtb.xyz`, `outputs/ZDFT_*.xyz`, `outputs/Pa.xyz`, `outputs/Pb.xyz`, `outputs/triplet_xtb/*`. Structured deliverable: `report/results.json`.
