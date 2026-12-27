# case_07 — Computational explanation of α/β product preference in the dippf/Pd-catalyzed Heck arylation of 1,2-dihydronaphthalene

## 1. Question and scope

Two condition sets arylate 1,2-dihydronaphthalene (S) with 1-tert-butyl-4-iodobenzene (ArI): a β-selective benchmark (Pd(OAc)₂/dippf/KOPh/n-Bu₄NI, β/α = 45:1, 91 %) and an α-selective comparison (Pd(dba)₂/dippf/DABCO, α/β = 7:1, ~60 %). The task is to explain the selectivity from computed access/binding thermodynamics and competing C–C-forming insertion energetics in candidate coordination environments, with styrene as a matched model-olefin control. This deliverable reports (i) matched ΔG_access for 12 catalyst/olefin pairs, (ii) two validated C–C-forming insertion saddles on the cationic model (cyclic-olefin α at ΔG‡ = +12.8 kcal/mol; styrene β at +23.6; cross-substrate contrast 10.8 kcal/mol), and (iii) as negative results, the complementary-regiochemistry saddle searches (cyclic-olefin β, styrene α) that all slid to olefin dissociation, so per-condition ΔΔG‡ remains unresolved.

Following `computational_route.md`, the tested candidate states are:

- neutral `(dippf)Pd(Ar)I` vs mono-oxidized `(dippf(O))Pd(Ar)I` for olefin access (route-authorized reduced aryl: phenyl replaces para-tert-butylphenyl, applied consistently everywhere);
- cationic `(dippf)Pd(Ar)+` and neutral phenoxide-containing `(dippf(O))Pd(Ar)(OPh)` for competing insertion;
- styrene on the matched cationic model and on the neutral mono-oxide/iodide environments.

All bound states are constructed by opening one phosphine donor arm while retaining the full ligand inventory (the route-documented hemilabile construction). All geometries are GFN1-xTB (xtb 6.7.1) optimized, all states closed-shell singlets (Pd(II) d⁸ + Fe(II) ferrocene), temperature 373.15 K matching the nominal heating condition, gas-phase standard state as implemented in xTB thermochemistry.

## 2. Model construction and electronic-state policy

Closed catalysts (v13): the GFN1-optimized `(dippf)Pd(Ph)` frame (job `case07_v13_catA`) is a genuine open-arm structure — one P bound at 2.30 Å, the second P dissociated at ~5.6 Å, weak Cp···Pd contacts (2.2–2.5 Å) retained. All other closed states (catB–catH) were built by ligand exchange at Pd on this relaxed frame and independently re-optimized. Unconstrained optimization of the neutral Ar/I states leaves iodide as a separated ion pair (Pd···I 4.4–5.9 Å); this is a computed result of the model, reported as such rather than imposed. The mono-oxide states carry a P=O (1.48–1.57 Å) at the free phosphorus. Charges: neutral models chrg 0; cationic models chrg +1; phenoxide anion chrg −1 as a free molecule.

Olefin-bound states (v14): each olefin (free-molecule GFN1 minima) was placed η² on the optimized closed frame with the C=C midpoint at 2.05 Å from Pd along the vacant coordination direction (clash-scored orientation search), then refined by constrained GFN1 optimization (both Pd–C(olefin) distances restrained at 2.16 Å, force constant 0.5 Hartree/Bohr²) and finally single-pointed without restraints. An unconstrained re-optimization + Hessian was run for every bound state; where the olefin stays genuinely η²-bound (midpoint ≤ 2.6 Å) those minima are used as a cross-check, and where it slides to weak/dissociated geometries this is reported explicitly. Every free re-optimization Hessians' imaginary-mode count is recorded in the thermo summaries.

Insertion saddles (v15): because the v14 η² complexes place the olefin trans to the aryl–Pd axis (every TS search from them slid to dissociation), cis-oriented pre-complexes were built — olefin η² on Pd on the same side as the aryl with the reacting alkene carbon pre-positioned 2.4–2.6 Å from the ipso carbon — relaxed under forming-bond restraints into the insertion valley, and used as seeds for pysisyphus rs-PRFO/RS-IRFO saddle optimizations (xtb GFN1 gradients, `hessian_init: xtb`). Each accepted saddle was validated by an independent GFN1 Hessian (exactly one imaginary mode; displacement projected on the forming C–C bond). All Gibbs energies use the same 373.15 K GFN1 thermo protocol as the access thermodynamics.

Energy assembly: `ΔG_access = G_bound − G_closed − G_free(olefin)` with `G_bound = E_SP(constrained η² geometry) + Gcorr(free Hessian, same composition)`, `G_closed = Gtot(optimized closed frame)`, `G_free olefin = Gtot(free olefin Hessian)`. All terms at 373.15 K, 1 atm ideal-gas standard state, same electronic treatment (GFN1) throughout; no differently-charged profiles are ever subtracted.

## 3. Computed results

### 3.1 Olefin access thermodynamics (kcal/mol; uniform constrained-refinement protocol)

| closed reference | olefin | ΔG_access | notes |
|---|---|---|---|
| catA `(dippf)Pd(Ph)` (I ion-paired) | S | −2.95 | free re-opt slides to ~3 Å (weak) |
| catA | styrene | −2.75 | free re-opt dissociates |
| catB `(dippfO)Pd(Ph)` (I ion-paired) | S | −45.9 (free re-opt: −70.7) | free Hessian has 1 low imaginary mode |
| catB | styrene | −27.4 (free re-opt: −28.3) | free re-opt stays η²-bound, 0 imag |
| catE cationic `(dippf)Pd(Ph)+` | S | +10.8 | olefin must displace a Cp contact |
| catE | styrene | +10.8 | same |
| catF cationic `(dippfO)Pd(Ph)+` | S | +3.2 (free re-opt: +2.0) | stays η²-bound |
| catF | styrene | +5.1 (free re-opt: −8.7) | stays η²-bound |
| catG `(dippfO)Pd(Ph)(OPh)` | S | +33.2 | phenoxide dissociated in bound state |
| catG | styrene | −6.9 | spontaneous C–C formation during free re-opt |
| catH `(dippf)Pd(Ph)(OPh)` | S | +33.6 | incipient C–C formation (ipso-C 2.5 Å) |
| catH | styrene | +29.7 | both P arms open in bound state |

**Matched contrasts.** Mono-oxide vs diphosphine on the identical neutral Ar/I inventory: **−42.9 kcal/mol for the cyclic olefin** and −24.7 kcal/mol for styrene — switching one P donor to P=O removes the access bottleneck that the neutral diphosphine shows (whose free η² complexes are only ~3 kcal/mol bound and slide to dissociation on unconstrained refinement). Styrene vs cyclic olefin on matched references: +0.20 (catA), +1.93 (catF), +18.5 (catB, dominated by the quasi-insertion character of catB_S) — **access thermodynamics alone do not discriminate the two substrates**; the discriminating quantity must be conditional insertion, as the route anticipates.

### 3.2 Validated C–C-forming insertion saddles (cationic `(dippf)Pd(Ph)+` model)

After cis-oriented pre-complex construction (olefin η² on Pd cis to the aryl with the reacting alkene carbon pre-positioned near the ipso carbon, then restrained relaxation to the insertion valley), two genuine C–C-forming saddles were located and validated (pysisyphus rs-PRFO/RS-IRFO, xtb GFN1 gradients, GFN1 Hessian with **exactly one imaginary mode** whose displacement projects on the forming ipso-C/alkene-C bond of both atoms):

| saddle | regiochemistry | forming bond (Å) | Pd–C(olefin) (Å) | imag mode (cm⁻¹) | ΔG‡ vs (closed + free olefin) | ΔG‡ vs η²-bound state |
|---|---|---|---|---|---|---|
| cyclic olefin (S) | **α** (aryl → benzylic alkene C) | 1.96 | 3.3–3.4 (olefin slipped) | −501 | **+12.8** | +1.9 |
| styrene | **β** (aryl → terminal alkene C) | 2.33 | 2.1–2.3 (η² retained, three-center) | −350 | **+23.6** | +12.8 |

On this GFN1 model the cyclic olefin's accessible C–C-forming saddle lies **10.8 kcal/mol below** styrene's. The two saddles differ structurally: the styrene saddle is a classical three-center migratory-insertion TS with the alkene still η²-coordinated, while the cyclic-olefin α saddle forms the C–C bond from a slipped alkene (essentially aryl addition); both are first-order saddles on the C–C coordinate.

**Correction to the earlier v14 scan interpretation.** The four relaxed scans previously reported as "ipso-C forming-bond scans" actually constrained **Pd-to-olefin-carbon distances** (xcontrol indices 53,60/53,61 with 1-based 53 = Pd): along those trajectories the aryl ipso-C stays 4.3–4.8 Å from the alkene. The earlier "α below β at C–C 2.20 Å" statement is retracted; the four profiles are relabeled as Pd–olefin compression costs without regiochemical meaning (`pdcost_*` metrics).

### 3.3 Complementary-regiochemistry searches: documented failures (negative results)

The complementary saddles — cyclic-olefin **β** (aryl → non-benzylic alkene C) and styrene **α** (aryl → benzylic alkene C) — resisted eight independent search strategies and are reported as unresolved:

1. 180°-flipped-olefin guesses built from the validated saddles (pysisyphus rs-PRFO/rs-IRFO): both slid to olefin-dissociated stationary points (ipso-C 3.3–5.0 Å, Pd–C up to 6.0 Å).
2. Concerted aryl-transfer 2-constraint scans (breaking the α C–C while forming the β C–C, fc 0.5): the S scan reached the transfer region (ipso-C60 2.28/2.89 Å) but TS re-optimization from every frame fell back to dissociation or to the α product; the styrene scan pulled the complex apart (Pd–C 6–8 Å).
3. Earlier v14 searches from trans-oriented η² states (4 strategies): all slid to olefin dissociation (documented in the first deliverable).

Only one regiochemistry saddle per substrate exists on the tested GFN1 coordinates, so per-condition ΔG‡α/β pairs and ΔΔG‡ are not computable from these calculations; the pysisyphus `hessian_init: calc` parse bug (Fortran-concatenated negatives in the native `hessian` file) remains documented (`hessian_init: xtb` used throughout the successful runs).

## 4. Relation to the experimental conditions

- **β-selective condition set (KOPh, n-Bu₄NI):** the computed mono-oxide/ionizable-ligand environments are exactly those in which olefin capture and C–C formation are thermodynamically accessible — ΔG_access ≈ −28 to −71 kcal/mol on catB (vs −3 on neutral dippf), and two of the freely refined bound states of phenoxide-bearing models spontaneously form the aryl–alkene C–C bond (catG_sty: 1.50 Å ipso–C bonds to both alkene carbons; catH_S: incipient 2.5 Å contact). This supports the route hypothesis that donor-arm opening plus an oxidized/ionizable ligand environment is the productive capture-and-insert channel; it does not establish solution speciation.
- **α-selective comparison (DABCO, no iodide/phenoxide):** the cationic diphosphine model shows endergonic olefin access (+10.8). On insertion, the validated saddles give: the cyclic olefin's α saddle at +12.8 kcal/mol above the separated reference (nearly thermoneutral relative to its η²-bound state, +1.9), and styrene's β saddle at +23.6 (+12.8 above its bound state). The cross-substrate contrast is 10.8 kcal/mol, but because only one regiochemistry saddle per substrate was located, **ΔΔG‡ per condition cannot be quantitatively established** and is reported as unresolved with all attempted evidence.

## 5. Approximations and limitations

1. GFN1-xTB throughout; the route's DFT refinement (G = E_refined + Gcorr) could not be executed because GFN2-xTB SCF failed on every metal-complex input and the ORCA route was not exercised to completion; the GFN0 parameter file and GFN-FF topology were unavailable in this environment.
2. Reduced aryl (phenyl) used identically in every matched comparison; the full tert-butylphenyl identity is preserved in the interpretation.
3. Iodide is ion-paired rather than coordinated in the neutral closed references.
4. Bound-state energies combine an SP at the restrained η² geometry with Gcorr from the freely re-optimized Hessian; states with n_imag = 1 in their free Hessian (catB_S, catE_S, catE_sty) are flagged.
5. Phenoxide dissociates in the refined catG_S bound state; no phenoxide-vs-cationic matched insertion contrast is claimed.
6. The v14 scan profiles are Pd–olefin compression coordinates (see §3.2 correction), not C–C forming-bond scans; the v15 saddles are validated first-order saddle points, but endpoint identity rests on displacement character plus relaxed scans (C–C 1.79–2.41 Å monotonic through the saddle region), not full IRC integration.
7. Complementary-regiochemistry saddles (cyclic-olefin β, styrene α) are unresolved after eight search strategies (§3.3); per-condition ΔG‡α/β and ΔΔG‡ therefore remain negative results.
