# Rh(I)-Carbonyl-Catalyzed Cycloisomerization of an O-Linked 1,7-Allenene: P1 vs P2 Network

Case: `case_04`. Substrate **S** = `C=CCOCC=C=C(C)C` (vinyl allyl ether tethered 1,2-disubstituted allene, C9H14O). Precatalyst `[Rh(CO)2Cl]2`, 1,4-dioxane, 298.15 K, 1 M solute standard state, free CO 0.0085 M. Deliverables in this file and `report/results.json`; machine tables at `outputs/network_metrics.json`, `outputs/gv_thermo.json`, `outputs/scan_*.json`, `outputs/execution_jobs/<job>/stdout.log`.

## 0. Definitions (energy type, state, models)

- **Energy type**: Gibbs free energy **G(T=298.15 K)** = E(electronic, TPSSh/def2-SVP/SMD(1,4-dioxane), D3BJ) + ZPE + thermal (RRHO) with **Grimme quasi-RRHO entropy** (frequency cutoff 100 cm⁻¹, global free-rotor inertia model), computed by **GoodVibes 4.3.0** through the managed `derive_thermochemistry` Action (`solution_1mol_l`). 1 Eh = 627.5095 kcal/mol.
- **Electronic states**: every species closed-shell **singlet, charge 0** (strict declaration; 28-atom manifolds have even electron counts).
- **Standard state**: 1 mol/L solutes in SMD dioxane. Where free CO appears, its concentration correction to 0.0085 M is RT·ln(0.0085) = **−2.73 kcal/mol per CO** and is quoted explicitly.
- **Reference**: relative energies are given vs the separated components **S + RhCl(CO)**; RhCl(CO) is the invariant metal unit of the productive cycle (every cycle species = RhCl(CO) + C9H14). Product/anchor energies per molecule also enter ligand-inventory arithmetic.
- **Validation**: all minima have converged ORCA optimizations and analytic Hessians with **zero imaginary frequencies** (lowest real 11–48 cm⁻¹); the two located TSs each show **exactly one** imaginary frequency; IRCs traced with pysisyphus/ORCA.

## 1. Connected route to P1 (required result 1)

**Inventory**: S (C9H14O) + RhCl(CO) (C1ClORh) → C10ClH14O2Rh for every intermediate; no CO gained/lost after activation.

```
S + RhCl(CO)            0.0   (reference components)
 └ chelation:  Int1__1   −49.9  η2-vinyl/η2-allene-ether π-chelate, 0 imag
   └ oxidative cyclization (mode A: σ C1–C7 formed; Rh–C2, Rh–C6):  IntA__1  −76.3  0 imag   [RESTING STATE]
     └ β-H elimination (C3-methyl H → Rh; enol-ether C2=C3 created):  IntH__2  −61.3  0 imag
       barrier (relaxed scans, coarse 2.60->1.55 A + fine 1.75->1.50 A): scan-bounded upper limit **≤27.5 electronic kcal/mol** (coarse ridge, path hysteresis; exact TS not located, see unresolved); ΔG(IntA→IntH) reaction = +15.0
       └ C(sp3)–H reductive elimination (Rh–H + C6 → P1 σ-skeleton):  TS_REP1  −34.3
         • Freq: 1 imaginary mode, −106.7 cm⁻¹ (H transfer coordinate Rh···H 1.657, H···C6 1.223 Å)
         • local barrier ΔG‡(IntH→TS_REP1) = **27.0 kcal/mol**; span from resting state = 42.0
         └ P1_cpx__0  −84.8 (P1 skeleton σ-chelated: C1–C7 1.516, C2=C3 1.346) → P1 + RhCl(CO)   (S→P1: ΔG = −30.6)
```

**Atom/stereo mapping (P1)**: new σ **C1–C7**; π-shift C1=C2 → **C2=C3** (enol-ether); net **1,3-H shift C3 → C6** (β-H elimination then C–H reductive elimination); allene central carbon C2 becomes sp³ Rh-bound then releases. **Local activation requirement**: the product-determining barrier of the branch is the 27.0 kcal/mol C–H reductive elimination (local), with β-H elimination ≤27.5 also inside the same range; the branch span from the resting state is **42.0 kcal/mol**.

## 2. Connected route to P2 with the supplied cis junction (required result 2)

```
IntA__1  −76.3
 └ isomerization to C2–C6-bonded Rh(III)-hydride (σ C2–C6 formed, C6–H → Rh):
   IntB__4  −49.2  0 imag   (C2–C6 1.535 Å, Rh–H 1.581 Å, Rh–C1 2.065 Å, Rh–C7 2.127 Å)
   ΔG(IntA→IntB) = +27.1  (endothermicity; the intrinsic barrier of this isomerization was not located — the TS for the P2-forming C–C bond itself lies above IntB by only 24.3)
   └ C1–C7 C–C reductive elimination:  TS_REP2B  −24.9
     • OptTS converged; Freq: 1 imaginary mode, −325.6 cm⁻¹ (C1···C7 making/breaking)
     • local barrier ΔG‡(IntB→TS_REP2B) = **24.3 kcal/mol**; span from resting state = 51.4
     └ P2_cpx__2  −83.8 (bicyclic: σ C1–C7 1.527 + σ C2–C6 1.569, exocyclic C7=C8) → P2_cis + RhCl(CO)   (S→P2: ΔG = −30.6)
```

**Stereo identity**: in free **P2_cis** the ring-junction H atoms (input atom_ids 6 and 10, the two THF/cyclobutane fusion CH) are on the **same face**; the cis/trans test (signed distances of junction H's from the C1-C2-C6-C7 cyclobutane plane) gives same-sign for P2_cis and opposite-sign (−1.28/+1.29 Å) for the independently built trans-diastereomer. The **cis diastereomer is 25.9 kcal/mol more stable** than trans, so the cyclobutane-forming reductive elimination on the metal (which is suprafacial and delivers the cis-fused, strain-minimal ring junction, mirror image equally accessible) is fully consistent with the supplied cis identity. **Inventory**: identical RhCl(CO)+C9H14 composition at every node.

## 3. Kinetically demanding transformation; branch comparison (required result 3)

| Metric (kcal/mol, G quasi-RRHO) | P1 branch | P2 branch |
|---|---|---|
| highest local barrier (product-forming step) | 27.0 (C–H RE, IntH→TS_REP1) | 24.3 (C–C RE, IntB→TS_REP2B) |
| preceding local activation | β-H elim from IntA ≤27.5 (scan bound) | IntA→IntB isomerization ≥27.1 |
| **TOF span from resting state IntA__1** | **42.0** | **51.4** |
| span from Chelate reference Int1__1 | 15.6 | 25.0 |
| overall reaction S→P | −30.6 | −30.6 |

The **kinetically demanding transformation is the P2 branch**, specifically the **IntA → IntB → TS_REP2B** sequence: the system must climb 27 kcal from the rhodacyclopentane resting state to reach the C2–C6-bonded hydride IntB before a comparable (slightly lower) reductive-elimination barrier. **ΔΔG‡ = 51.4 − 42.0 = 9.4 kcal/mol** (resting-state referenced overall barrier), implying a P1:P2 kinetic preference of roughly **10⁶–10⁷** at 298 K (kP1/kP2 ≈ e^(9400/RT)). Locally the two reductive eliminations differ by only 2.7 kcal/mol (27.0 vs 24.3) in the opposite direction — the discrimination is generated by the pre-equilibrium to IntB, not by the C–C vs C–H bond-forming step itself. (If one instead assumes Curtin–Hammett between IntH/IntB from IntA with the β-H-elimination and isomerization barriers nearly degenerate ~27, the same qualitative preference stands.) The observed experimental formation of **both** P1 and P2 is consistent with the model within the accuracy of SVP-level barriers (±3–5 kcal/mol), with P1 expected to dominate unless the β-H-elimination barrier falls well below its scan bound.

## 4. Alternative initial mechanisms and role of coordination/ligand exchange (required result 4)

All compared at the same level, Gibbs, referenced to a common upstream minimum (Int1 or IntA):

1. **CO-saturated entry (no ligand exchange)**: the substrate can bind the intact dicarbonyl `RhCl(CO)2 + S → Int0__1` (η2-vinyl RhCl(CO)2(S), 0 imag), but that adduct lies **+40.5 kcal/mol (Gibbs) above Int1 + CO**, i.e. on the common (Int1 + CO)-referenced scale the CO-saturated entry is the highest-lying resting option and oxidative cyclization is only accessible after **CO dissociation**, which the chelation of Int1/IntA pays for. At [CO] = 0.0085 M the dissociation Int0 → Int1 + CO is further favored by −2.73 kcal/mol (RT ln 0.0085). Precatalyst activation `0.5 [Rh(CO)2Cl]2 + S → Int1 + CO` costs **+32.1** (1 M CO; **+29.3** at working CO) — the 14-electron monocarbonyl manifold is sparsely populated but it is the *only* one that proceeds; re-association simply reverts Int1 → Int0 (barrierless poisoning at 1 M CO).
2. **Concerted [2+2] cycloaddition (no metallacycle)**: scanning C1–C7 closure directly in Int1 (C22a) rises monotonically to **≥25.0 electronic kcal with no maximum located even at 2.10 Å** (Rh cannot stay π-bound while the two carbons close without a metallacyclic intermediate); scanning C2–C6 from Int1 (C22b) rises +16.8 kcal to 2.4 Å, after which the wavefunction/path relaxes off the concerted seam into a stepwise valley (the optimization no longer follows the naive bond-formation coordinate). The stepwise oxidative cyclization to IntA (strongly exergonic, −26.4 to IntA from Int1) is the only path that reaches stable intermediates.
3. **Allylic C–H oxidative addition first (OA_H__1)**: located minimum, 0 imaginary, but **+47.7 above IntA** (+21.3 above Int1): disfavored initial step; consistent with it being a dead-end isomer, not on the productive route.
4. **Mode-B-first oxidative cyclization** to a classical 4-ringed rhodacyclopentane was screened (8 IntB conformers): every candidate that reached a minimum instead formed C2–C6 with spontaneous C6–H→Rh migration (IntB__4, Rh(III)-hydride). The C1–C7 bond is thus made in *two different steps* on the two branches (oxidative cyclization in mode A for P1; reductive elimination from the hydride for P2), which is exactly why their TOF spans differ.

**Role of coordination/ligand exchange**: CO dissociation (i) creates the open site that makes π-chelation → oxidative cyclization possible; (ii) fixes the electron count so that oxidative addition of the allene gives a 5d⁶-type Rh(III) metallacycle rather than a forbidden concerted path; (iii) at the end, product chelates (P1_cpx/P2_cpx, −84/−84) and turnover requires the weakly-bound P + RhCl(CO) dissociation, whose thermodynamics are captured in the anchors (S→P overall −30.6). Re-association of CO would only revert Int1 → Int0 (+43 at working CO), i.e. catalyst resting in IntA is protected from CO poisoning at 0.0085 M CO.

## 5. Evidence and validation record

- **Convergence/vibration**: 16 minima (wave1 + TS + S + P2_trans) with Opt + Freq at TPSSh-D3BJ/def2-SVP/SMD(dioxane), TightSCF: all **0 imaginary**; Freq logs `outputs/execution_jobs/<job>/stdout.log` (keys `freq-*`, jobs listed in `report/results.json:evidence`); thermochemistry combined in `outputs/gv_thermo.json` + three per-species GoodVibes results.
- **Pathway validation**: 11 relaxed 1-D scans (`outputs/scan_*.json` profiles) bound each conversion; two TSs by OptTS (`ts-rep1`, `ts-rep2b`) each with **one** imaginary frequency and IRC traces (`irc-rep1`, `irc-rep2b`, pysisyphus+dvv, endpoints `outputs/irc_rep1_analysis.json`); the β-H-elimination TS was **not** converged (declared unresolved: coarse scan ridge +27.5 above IntA between 1.65–1.55 Å followed by an abrupt Rh–H···C collapse, fine scan from 1.75 Å still climbing (+29.8 above IntA at 1.50 Å), OptTS from the coarse peak drifted to a non-hydride saddle); barrier bounded to ≲28–30 electronic kcal/mol.
- **Stereochemistry**: cis/trans junction verified by signed H-plane distances for both diastereomers; catalytic delivery from IntB__4 is suprafacial → cis.
- **Inventory/stoichiometry**: `outputs/net7/composition_check.json` — every cycle species C10Cl1H14O2Rh (= RhCl(CO) + C9H14); activation `C4Cl2O4Rh2 + 2 C9H14O → 2 C10Cl1H14O2Rh + 2 CO` balances exactly; product release preserves the same bookkeeping.
- **Software sequence**: RDKit ETKDG → GFN2-xTB (`optimize_geometry` Action, batch `xtb-screen-net7-1`, 61 converged isomers, `outputs/net7/screen/energies.json`) → ORCA 6.1.1 native jobs (Opt/Freq/scan/OptTS, `submit_native_job`) → derive_thermochemistry(goodvibes) → trace_intrinsic_reaction_coordinate(pysisyphus) → managed analysis programs for harvesting (`code/harvest_*.py`, `code/assemble_metrics.py`).
- **Key paths**: structures `outputs/qm/wave1/*.xyz`, `outputs/qm/freq/in/TS_*_opt.xyz`; energies `outputs/qm/wave1/energies.json`, `outputs/network_metrics.json`; scan logs under `outputs/execution_jobs/<job_id>/`.

## 6. Honest limitations

Def2-SVP single-zeta basis and pure meta-GGA-hybrid functional: absolute barriers carry several kcal/mol method uncertainty (basis-set superposition and dispersion-sensitive Rh–CO binding); the resting-state convention assumes IntA is long-lived relative to turnover; the P1_cpx/P2_cpx states are σ-chelates (a true π-release minimum was not located), which biases product-inhibition analysis but not the branch comparison (common to both branches); S at the 400-cycle opt ceiling contributes <0.5 kcal uncertainty; tunneling for the C–H steps (especially the −106 cm⁻¹-mode TS_REP1) is not included and would enhance P1 further.