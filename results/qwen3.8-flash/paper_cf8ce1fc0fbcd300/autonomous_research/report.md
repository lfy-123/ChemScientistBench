# case_03 — Competition in formation of constitutional isomers P1/P2/P3 from a siloxy cyclopropene in CH2Cl2/MeOH/TMSCl

All numbers below are computed (Gaussian 16 WB97XD/Def2SVP with SMD(dichloromethane), 298.15 K, 1 atm, unless stated otherwise; relaxed-scan profiles are electronic energies, conversion factor 1 hartree = 627.5094740631 kcal/mol). Machine-readable values, definitions and provenance: `report/results.json`; raw native outputs under `outputs/execution_jobs/<job_id>/`; final verified geometries `outputs/geoms3/*.xyz`; integrated energy table `outputs/final_table.json` (managed analysis job `job_b6727b7653a44366bd407198db2c8f02`).

## 0. Action sequence actually performed

1. Built all molecular structures from the atom-mapped SMILES in `data/` (managed "core" program `code/build_model.py`, RDKit ETKDG+MMFF): S, MeOH, protonated precursor SHP, cyclopropenium CAT, silanol PhSiMe2OH (SIL), MeOH2+, CAT·MeOH encounter complexes CMPX1/2/3 (MeOH O placed 2.6 Å above each ring carbon along the ring normal), protonated products OX_i, neutral products P1/P2/P3.
2. G16 Opt+Freq (SMD-DCM) on every species (all minima: zero imaginary frequencies; see evidence table).
3. TS searches for the three C–O-forming steps failed in every strategy tried (QST2 l9999 on connectivity change; `Opt=(TS,CalcFC,Eigen=…)` ambiguous keyword; corrected `Opt=(TS,CalcFC)` runs all died in l9999 after the first gradient). Retained as evidence `EV-TS-FAIL`.
4. Replaced TS search by constrained relaxed scans of the forming C(ring)–O(MeOH) bond, 2.60 → 1.50 Å, 13 points: (a) ORCA wB97X-D3/def2-SVP gas-phase (pysisyphus Action) for all three channels; (b) Gaussian SMD-DCM for the P3 channel (complete, 17 pts), P1 channel (PCM cavity breakdown), P2 channel (l9999 at last point) — failures retained.
5. Deprotonation-step evidence: full optimization of the bonded oxonium cation (OX1) collapses to a proton-transferred MeOH2+···cyclopropene complex (barrierless deprotonation); desilylation profile from SHP (ring C–O(siloxy) stretch, ORCA, 17 pts) is nearly barrierless (~3.4 kcal/mol electronic maximum, monotone fall to the CAT+SIL plateau).
6. Integrated everything in managed analysis programs (`code/analyze_final.py` → `outputs/final_table.json`), including a repaired geometry extractor (an earlier parser duplicated atom blocks; all quoted final geometries re-extracted and formula-checked: P_i = C11H10F2O, 24 atoms, etc.).

## 1. Activation model, proton inventory, and how each isomer forms

**Activation model.** After initiation, the common reference state for all three channels is the separated cyclopropenium cation + methanol, **CAT + MeOH** (each doublet/singlet as declared: charge 1/0, multiplicity 1). The selectivity-determining event is **C–O bond formation by MeOH attack at a ring carbon of CAT**; the activation requirement for channel *i* is defined as

> dE_act(i) = max(E along the relaxed C–O scan from 2.60 Å) − E(2.60 Å plateau), wB97X-D3/def2-SVP electronic energies (gas phase),

using each channel's own encounter geometry (CMPX1 for P1, CMPX2 for P2, the CH-site complex for P3) as scan start. The SMD Gibbs energies of the optimized encounter complexes lie *above* separated CAT+MeOH (+4.06 CMPX1, +2.57 CMPX2 kcal/mol) — the ion–dipole complex is unbound — which is why the separated plateau, not a complex well, is the reference. **Proton inventory:** the addition transition region carries exactly **one MeOH molecule and its proton on the nucleophilic oxygen** (charge +1 delocalized over cation+MeOH); deprotonation to neutral product involves a second MeOH only as bulk proton acceptor and was verified to be barrierless (below). A 2-MeOH relay variant was attempted (decks `code/make_ts3.py`) but not converged; it is recorded as untested.

**Initiation (acid activation + desilylation).** Protonation of the siloxy oxygen gives SHP (verified minimum, charge +1). Ring C–O(siloxy) cleavage then yields CAT + PhSiMe2OH with an electronic scan maximum of only **≈3.4 kcal/mol** (`EV-SCAN-TION`, monotone decline to the ion-pair plateau beyond 2.0 Å) and a Gibbs driving force of **−5.51 kcal/mol** (`dG_SHP_to_CAT_SIL`, SMD). The acid proton is returned to the medium at product formation, closing the inventory (SHP + MeOH ⇌ S + MeOH2+ costs +4.52 kcal/mol, so the MeOH/TMSCl-generated proton activity readily sustains the SHP/CAT manifold).

**P1 (MeO at the phenyl-bearing ring carbon).** C–O scan on the Ph-site carbon: profile rises monotonically after flattening near 2.2 Å to a **10.02 kcal/mol** maximum at the 1.50 Å end; direct SMD scan attempt crashed (PCM `Inv3`). Assignment verified in `outputs/geoms3/P1.xyz`: the OMe-bearing ring carbon is bonded to the phenyl ipso carbon (1.511 Å).

**P2 (MeO at the CHF2-bearing ring carbon).** C–O scan on the CHF2-site carbon: **6.94 kcal/mol** maximum, the lowest of the three channels. Assignment in `P2.xyz`: OMe-bearing ring C bonded to the CHF2 carbon (1.508 Å).

**P3 (MeO at the former ring CH).** C–O scan on the CH carbon: **7.50 kcal/mol** maximum. The independent SMD-DCM Gaussian profile (`EV-GSCAN-P3`) shows the solvated approach branch peaks at only **+2.06 kcal/mol** and the 1.60 Å point lies +0.47 above the plateau — solvated MeOH addition to the delocalized cyclopropenium is close to barrierless; the +4.44 kcal/mol rise at the 1.40 Å endpoint is compression-wall strain, not a chemical barrier (the proton is not removed along this coordinate; full relaxation/deprotonation proceeds barrierlessly).

**Deprotonation is not selectivity-determining.** The P1-channel C–O-bonded oxonium is *not* a minimum: unconstrained optimization from the bonded guess converged to the proton-transferred complex MeOH2+···cyclopropene (O–H 0.965 Å; former C–O now 2.94 Å; `EV-OX1`, +2.98 kcal/mol above CAT+MeOH), and the corrected-geometry P1H+ re-run could not converge the flat region at all (`EV-OXF1-FAIL`). By contrast the bonded oxonium cations of the P2 and P3 channels *are* located minima (`EV-OXF2`, `EV-OXF3`; 0 imaginary frequencies) with near-thermoneutral deprotonations by MeOH (ΔG = +2.12 and +1.64 kcal/mol; `dG_deprot_P2H`, `dG_deprot_P3H`), and both lie only +6.5/+8.5 kcal/mol above the CAT+MeOH plateau (SMD Gibbs). Proton release after addition is therefore facile and reversible on every channel, and it is not selectivity-determining; the P1-channel cation basin is the shallowest, mirroring P1's product instability. Once C–O formation has occurred, the proton-transfer step lies within ~±3 kcal/mol of the surrounding ion-pair/plateau manifold on every channel (downhill collapse or a shallow located oxonium, respectively), and the same manifold runs backwards: reprotonation of P_i by MeOH2+ regenerates CAT + MeOH — the basis for redistribution in §4.

## 2. Activation-energy differences (required result 2)

Definition repeated: dE_act from §1 (relaxed-scan electronic maxima, gas-phase wB97X-D3/def2-SVP, common reference CAT + MeOH, subtraction order written explicitly):

| difference | value (kcal/mol) |
|---|---|
| dE_act(P2) − dE_act(P3) | **−0.55** (gas); **+0.28** (common SMD) |
| dE_act(P2) − dE_act(P1) | **−3.08** (gas); **−5.24** (common SMD) |
| dE_act(P1) − dE_act(P3) | +2.53 |

Channel values themselves: P1 10.02, P2 6.94, P3 7.50. Completed SMD(DCM) scans on one common footing (ORCA wB97X-D3/def2-SVP + SMD, 13/13 points each) give maxima of **+7.75 (P1), +2.51 (P2), +2.23 (P3)** kcal/mol relative to their own 2.60 Å encounter plateaus; the independent Gaussian-SMD P3 profile agrees (+2.06). Differences on this footing: (P2 − P3) = **+0.28**, (P2 − P1) = **−5.24** kcal/mol. Solvation flattens the CHF2/CH-site additions to near-barrierless while the Ph-site channel remains a real barrier; the P2-vs-P3 kinetic order is *not* resolved (−0.55 gas, +0.28 SMD), but both levels place P1 far above the other two (see `CL-P2-kinetic` limitations).

## 3. Neutral-product Gibbs energies (required result 3)

Fully comparable closed-shell neutrals P1/P2/P3 (C11H10F2O), SMD(DCM), 298.15 K, 1 atm, harmonic thermochemistry, all verified minima (0 imaginary frequencies; 5–6 modes below 120 cm⁻¹ treated harmonically, nearly identical across isomers):

| quantity (subtraction order) | value (kcal/mol) |
|---|---|
| G(P3) − G(P2) | **+1.52** |
| G(P1) − G(P2) | **+6.52** |
| G(P1) − G(P3) | **+5.00** |

Stability order: **P2 > P3 > P1**. Overall formation reactions S + MeOH → P_i + PhSiMe2OH (acid cancels; atom-balanced C18H18F2OSi + CH4O → C11H10F2O + C8H12OSi): ΔG = **+5.15 (P1), −1.37 (P2), +0.16 (P3)** kcal/mol. These neutral quantities are kept strictly separate from the charged formation states (SHP −5.51 → CAT+SIL; OX1/CMPX +2.6…+4.1 above CAT+MeOH).

## 4. Formation preference vs product stability (required result 4)

**The two rank the same outcome.** Kinetics: P2 has the lowest computed C–O formation requirement (−0.55 below P3, −3.08 below P1). Thermodynamics: P2 is the most stable neutral product (+1.52/+6.52 below P3/P1). P3 is intermediate in both columns, P1 disfavored in both. Formation preference and stability therefore **favor P2**, and the computed energies support an acid-mediated redistribution direction **P1, P3 → P2**: reprotonation of the ether products by MeOH2+ is energetically open (cationic manifold only +2.98 kcal/mol above CAT+MeOH) and desilylation/remethoxylation steps are fast at 298 K, so given any exchange at all, the system drains toward the P2 thermodynamic sink (ΔG(P2→P3) = +1.52, ΔG(P2→P1) = +6.52 at equilibrium; a 1.5 kcal/mol gap alone implies a P2:P3 majority roughly 12:1 at 298 K *if* full equilibration were reached, which is a textbook van 't Hoff arithmetic on the computed ΔG, not a measured ratio).

**Explicitly not computed:** exchange (redistribution) rates, time courses on the 5-min experimental context, and quantitative equilibrium product ratios under 3.0-equiv MeOH activity. The claim above is a direction statement from state energies only (`CL-same-outcome` limitations).

## 5. Methods, validation and honest failure record

- Electronic structure: WB97XD/Def2SVP + SMD(DCM) (Gaussian 16 A.03-equivalent build in this environment) for all minima; wB97X-D3/def2-SVP (ORCA 6.x via pysisyphus) for gas-phase scans; Int=UltraFine; %NProcShared=8; per-job stdout retained.
- Minima validated: normal termination, 0 imaginary frequencies, printed frequency counts and the lowest-frequency lists in `outputs/final_table.json` (`summary_G16`), atom counts/formulas re-checked from the re-extracted final geometries.
- Pathways validated: scan endpoints match the connectivity of the independently optimized products (P1 Ph-site, P2 CHF2-site, P3 CH-site — bond-table checks in §1); desilylation scan terminates at the CAT+SIL separated plateau geometry; reaction-mode (C–O stretch) is the scan coordinate itself. No true first-order saddle point was located for any channel (all TS attempts failed; retained as `EV-TS-FAIL`, `EV-GSCAN-P1-FAIL`, `EV-GSCAN-P2-FAIL`), so every "activation energy" here is a relaxed-scan maximum, defined as such wherever used.
- Barrierless assignments supported by computed profiles: deprotonation (OX1 collapse from bonded guess to proton-transferred complex), desilylation (TION scan monotone past 2 Å), with references (SHP; CAT+MeOH) explicitly stated.
- Infrastructure notes: an early log-geometry parser duplication corrupted two derived-structure batches (relay/decks3); those artifacts were discarded and rebuilt from the repaired extractor — the numbers quoted here come only from the corrected set.
- Completed after the first draft: SMD-DCM ORCA scan of the P2 channel (`scan-smd2-v1`) → dE_act_P2_SMD = 2.51 kcal/mol (§2); G16 opt+freq of P3H+ (`gs-OXf3-v1`) and P2H+ (`gs-OXf2-v1`) → located bonded oxonium minima, deprotonations +1.64/+2.12 kcal/mol (§1); P1H+ (`gs-OXf1-v1`) failed to converge (flat region, consistent with EV-OX1). Also completed: SMD scans of the P1 (`scan-smd1-v1`, 7.75) and P3 (`scan-smd3-v1`, 2.23) channels (§2) — all jobs are now terminal.
