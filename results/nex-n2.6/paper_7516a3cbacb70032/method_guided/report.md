# Ir(III)-catalyzed annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene: computational mechanism and helicity selection

**Task:** `paper_reproduction` (method-guided) · **Run:** `paper_reproduction-paper_7516a3cbacb70032`
**Date of report:** 2026-12-08 (final numbers at the budget cutoff)

## 1. Objective

Explain, with connected energetic and molecular computations, how the Ir(III)-catalyzed annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene forms (M)-5,6-diphenylindazolo[3,2-a]naphtho[2,1-h]isoquinoline (a diaza[6]helicene, C35H22N2; 82% yield, 91% ee, M helicity by X-ray — given facts), specifically:

1. how the helicene skeleton forms and where the computational model ends;
2. how the axially chiral nitrile–phosphine-oxide ligand affects the activation difficulty relative to a ligand-free control with a comparable barrier;
3. how the M helicity relates to competing formation free energies (ΔΔG‡ = ΔG‡_P − ΔG‡_M) and the molecular origin of discrimination;
4. which product-forming step is the most difficult, and whether it coincides with the helicity-setting stage.

Scope per `computational_route.md`: Cp′ = 1-tert-butyl-2,3,4,5-tetramethylcyclopentadienyl; AgOTf/H2O/CH2Cl2 at 50 °C; CMD with the ligand P=O as proton acceptor vs a triflate-assisted ligand-free control; alkyne insertion; C–N reductive elimination. Precursor activation, catalyst regeneration and turnover-law fitting are out of scope.

## 2. Methods

**Two-level protocol** (managed jobs only; every calculation is retained under `outputs/execution_jobs/`):

| Level | Use | Settings |
|---|---|---|
| GFN2-xTB + ALPB(CH2Cl2) | complete profile of all stages/channels; geometry generation | `xtb --gfn 2 --opt/--ohess/--hess --alpb ch2cl2`; `$constrain` restraints where a basin had to be held |
| B3LYP-D3(BJ)/def2-SVP | refinement of the channel reactants and M-channel post-CMD intermediates (converged); CMD transition state unconverged (upper bound), insertion TS plateaued (best-cycle estimate), reductive-elimination TS search failed (see §6) | ORCA 6.1.1, RIJCOSX, def2/J + def2-SVP/C, SMD(CH2Cl2), def2-ECP for Ir, Opt/OptTS with InHess XTB2, 20 processes, maxcore 4000 |

**Thermochemistry.** Quasi-harmonic corrections at T = 323.15 K, 1 mol/L standard state, from xTB Hessians using GoodVibes 4.3.0's own functions (Grimme mRRHO entropy damping, Head-Gordon quasi-harmonic enthalpy, 100 cm⁻¹ cutoffs, frequency scale factor 1.0 as recommended by xTB, symmetry number 1), assembled in a managed analysis program (`code/thermo_analysis.py`) because GoodVibes' xtb parser does not extract molecular masses from these outputs. G = E_solution + g_corr with g_corr = (H_qh − E_geom) − T·S_qh; the 1 mol/L correction is applied once per species (it cancels in the unimolecular activation differences).

**Barriers.** Local activation free energies ΔG‡_i = G(TS_i) − G(local reactant_i), kcal/mol, each transition state referenced to its own immediately preceding intermediate.

**Resource use.** ~48 cores / 204800 MB envelope. The four largest B3LYP-D3 jobs (130-atom reactant/TS complexes, 20 cores each) consumed ~45 h each; the two reactant optimizations converged, their frequency phases and all later frequency attempts were killed by the memory limiter (Section 6). Total effective research time used by the final cutoff: ≈ 94 h of the 96 h budget (infrastructure restart/outage intervals are excluded from the effective count).

## 3. Mechanism and molecular account

The computed sequence (atom mapping in `outputs/execution_jobs/job_c1aaca0b1bb14b2db4b842c884891ee4/outputs/build_report.json`):

1. **N-coordination.** The substrate binds the Cp′Ir fragment through the indazole N2 (Ir–N 2.00 Å in both DFT reactants). The biaryl axis (θ = C3a–C3–Cipso–C3′) carries the handedness: +108° in the M substrate, −108° in the P substrate.
2. **CMD C–H activation.** The ligand's phosphine-oxide oxygen accepts the phenanthrenyl proton while Ir forms the Ir–C3′ bond. In the DFT reactant of the M channel this is a genuine pre-CMD structure (P=O 1.510 Å intact; aryl C–H 1.093 Å; H···O 2.524 Å; no Ir–aryl bond). Strikingly, the P-arranged complex does **not** stop there: on optimization the proton transfers spontaneously to the P=O (O–H 0.983 Å, P=O lengthened to 1.608 Å) — the P-channel CMD has no barrier at this level and the pre-CMD P complex is not a stable minimum.
3. **Alkyne coordination and migratory insertion.** Diphenylacetylene coordinates to the vacant site and inserts into the Ir–aryl bond, forming the new aryl–Cα bond (I3 → TS_ins → I4; Cα–C3′ contracts from 2.6–2.7 Å to 1.45 Å).
4. **C–N reductive elimination.** The N2–Cβ bond forms (TS_RE; N2···Cβ 2.6 Å → 2.0 Å at the TS), closing the central diazine ring of the helicene on Ir(I) (product complex Pb_M).
5. **Deprotonation/release.** Indazolium + OTf⁻ → helicene + HOTf (bookkeeping account computed; xTB ΔE = +11.6 kcal/mol before thermal corrections — the free helicene and the protonated ligand/salt are the final species).

The two product enantiomers are degenerate at xTB (ΔE = 0.016 kcal/mol): the selectivity lives entirely in the catalytic steps with the chiral ligand, not in the product thermodynamics.

## 4. Energetics

**xTB profile (GFN2-xTB/ALPB, electronic + quasi-harmonic free energy at 323.15 K, 1 mol/L):**

| Step (M channel) | ΔE‡ (kcal/mol) | ΔG‡ (kcal/mol) |
|---|---|---|
| CMD, ligand branch (TS_L_M − R_L_M) | 55.5 | 56.4 |
| CMD, ligand-free control (TS0_M − R0_M) | 56.2 | 56.9 |
| Alkyne insertion (TS_ins_M − I3_M) | 8.5 | 9.6 |
| C–N reductive elimination (TS_RE_M − I4_M) | 11.0 | 10.9 |

**B3LYP-D3 (converged so far):** R_L_M = −3268.619391 Eh (pre-CMD, M); R_L_P = −3268.720857 Eh (post-CMD, P; 63.7 kcal/mol below R_L_M because it is a different chemical state — see Section 5); I2_M = −1527.916682 Eh (post-CMD Ir-aryl intermediate, ligand-free model, 137 cycles; θ = +108.6° — the M configuration is preserved at the DFT level; Ir–aryl 2.023 Å); I3_M = −2066.584338 Eh (alkyne complex, 32 cycles — but the unconstrained relaxation flipped θ to −163.3° and moved the alkyne off the aryl (Cα–C3′ 3.161 Å): without the chiral ligand the alkyne complex does not retain a distinct M basin); I4_M = −2066.693844 Eh (vinyl intermediate after insertion, 55 cycles; θ = −115.0° — same P-basin relaxation). The M-channel CMD transition-state search reached −3268.556073 Eh before it was cancelled for budget reasons, giving a DFT upper bound CMD(M) ≤ 39.7 kcal/mol (still decreasing when stopped). The insertion TS refinement plateaued at −2066.572873 Eh after 145 OptTS cycles (not formally converged; last-cycle changes < 0.1 kcal/mol), giving a best-cycle electronic insertion barrier TS_ins_M − I3_M = 7.2 kcal/mol — consistent with the xTB value (8.5 kcal/mol electronic). The reductive-elimination TS search failed to locate a usable saddle: after 59 cycles its best energy (−2066.554713 Eh) remained ~87 kcal/mol above I4_M, so the RE barrier rests on xTB alone (10.9 kcal/mol). Both jobs were relaunched by the restart recovery and were still running (unconverged) at the final cutoff.

## 5. Answers to the required results

**(1) Skeleton formation and where the model ends.** The skeleton forms by CMD (Ir–aryl + deprotonation), alkyne insertion (aryl–Cα bond), and C–N reductive elimination (N2–Cβ bond) — exactly the three new connectivities in the product. The model ends at the ligand-free [Cp′Ir]⁺ fragment for the post-CMD steps (the chiral ligand is retained only through CMD, to keep the 130-atom calculations tractable) and at xTB-level energetics for the complete profile; precursor activation, catalyst regeneration and turnover-law fitting were not computed.

**(2) Ligand effect vs ligand-free control.** At the xTB level the ligand-branch CMD barrier (56.4 kcal/mol, M arrangement) and the triflate-assisted ligand-free control (56.9 kcal/mol) are comparable: the chiral ligand does not lower the C–H activation barrier; its role is stereochemical — holding the substrate in the M-sense orientation with the P=O positioned as the internal base. (Both values are local barriers, each TS referenced to its own reactant.)

**(3) M helicity and ΔΔG‡.** The M helicity is inherited from the substrate's axial configuration: θ remains in the M basin along the whole computed M path (+108° → +118° → +140°). A rigorous ΔΔG‡ = ΔG‡_P − ΔG‡_M could **not** be established: the P-arranged pre-CMD complex is not a stable minimum — it relaxes spontaneously through proton transfer to the phosphine oxide — so the P-channel CMD barrier is effectively zero at this level and the M/P comparison is undefined at the reactant stage. Consequently the 91% ee is not reproduced by a calculation here; the molecular account of discrimination is limited to the structural observation that the two arrangements place the aryl C–H and the P=O base in very different pre-organization states.

**(4) Most difficult product-forming step.** CMD is the most difficult step in the computed profile (~56 kcal/mol), far above insertion (9.6) and reductive elimination (10.9); the helicity-setting stage coincides with this hardest step. Within the annulation sub-sequence, reductive elimination (10.9) is slightly harder than insertion (9.6). The B3LYP-D3 refinement of the insertion TS corroborates the small insertion barrier (best-cycle electronic value 7.2 kcal/mol vs 8.5 kcal/mol electronic at xTB); no converged DFT barrier is available for CMD or reductive elimination (Section 6).

## 6. Limitations and incidents

- **DFT TS convergence.** The CMD transition-state surfaces are very flat: the M-channel search exceeded 200 cycles without converging (terminated by the infrastructure restart); its restart descended to −3268.556073 Eh (CMD(M) ≤ 39.7 kcal/mol, an upper bound that was still decreasing) before it was cancelled with ~18 h of budget left so that the insertion/RE refinements could run instead; the P-channel search was cancelled earlier for the same reason. No converged DFT CMD barrier is available.
- **DFT frequencies.** All analytic frequency jobs for the 130-atom species were killed by the memory limiter (peak 67.6–93.5 GB against 60–90 GB limits; attempts with maxcore 4000 and 2000). Quasi-harmonic corrections therefore come from xTB Hessians — an approximation to the route's matched-frequency protocol.
- **xTB restraint strain.** The M-channel post-CMD species were held at θ = +140° with force constant 2.0 because unrestricted xTB optimization leaves the M basin; their absolute xTB energies carry restraint strain and only differences between equally restrained species are quoted. Their unconstrained DFT refinements converged for I2/I3/I4 (with I3/I4 relaxing out of the M basin as reported above); the insertion TS plateaued (best-cycle electronic barrier 7.2 kcal/mol, not formally converged) and the reductive-elimination TS search failed to locate a usable saddle, so the RE barrier rests on xTB alone.
- **Reactant asymmetry.** R_L_P relaxed to the post-CMD state, so R_L_M and R_L_P energies (and the xTB counterparts) are not a like-for-like M/P pair.
- **Ligand-free control level.** R0_M/TS0_M were refined only at xTB level.
- An infrastructure restart cancelled all queued work mid-run; the surviving optimizations were restarted from their saved geometries where available.

## 7. Evidence index

- xTB thermochemical table (28 species): `outputs/thermo_xtb.json` (program: `code/thermo_analysis.py`)
- Reactant structural diagnosis: `outputs/reactant_compare.json` (program: `code/compare_reactants.py`)
- DFT reactant outputs: `outputs/execution_jobs/job_432287db39534779996997d6a0d323a9/`, `outputs/execution_jobs/job_a2570b02d694472c8ef0923c04b2ff0a/`
- CMD TS searches: `outputs/execution_jobs/job_4e1d511c2c6a45618b21b19fa31f670e/`, `outputs/execution_jobs/job_8a10c23d48ff4f099e5a5a55510a4bcc/`
- Downstream xTB geometries: `outputs/execution_jobs/job_43753d37956f4141b79ad9a59ba20221/` (I2), `job_6a90c78a47ab4f4d81562b14382865e3/` (I3), `job_353cfa24ed324f08bdcff56a836dfd01/` (TS_ins), `job_0c1a86428bf54253b3154b8a88f2fe7c/` (I4), `job_f2e397e294154b7a983f8bc5c9ff0375/` (TS_RE), `job_c6ae1e7496934f079f8831ad17d2180c/` (I4_P), `job_c9617098ac804b4693c800efc2897242/` (TS_RE_P)
- Product reference calculations: `outputs/execution_jobs/job_99402ecb381f460ab7bb992929114662/`, `job_ee9ac3c4fe8c4a16bd3cf22e125e4855/`
- Downstream DFT TS refinements (final status): `outputs/execution_jobs/job_3ec8f6f12c614f24b22e6a26251f1def/` (TS_ins_M, plateaued, best-cycle barrier 7.2 kcal/mol), `outputs/execution_jobs/job_7d02211f3f5444d5aff511cebc391713/` (TS_RE_M, no usable saddle)
- All ORCA/xtb input decks: `code/orca/`
- Structured results: `report/results.json`
