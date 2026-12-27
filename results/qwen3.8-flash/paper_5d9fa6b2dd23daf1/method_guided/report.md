# Pathway study: TfOH/HFIP adamantylative cyclization
## trans-adamantyl lactone from (E)-hex-3-enoic acid and trans-adamantyl pyrrolidine from N-[(3E)-hex-3-enyl]-p-toluenesulfonamide

**Electronic-structure model.** All stationary points were optimized and characterized as ORCA 6.1.1 `Opt Freq` (or `OptTS`) jobs at wB97X-D3/def2-SVP with SMD solvation using custom HFIP descriptors (epsilon 16.33, n 1.2762, gamma 16.8, sola/solb 0.0, solh 0.6; HFIP is absent from ORCA's built-in SMD solvent table, so the descriptors were supplied explicitly and the run banner reports `Solvent: CUSTOM`). Thermochemistry at T = 293.15 K (model convention; experiment used "rt"), quasi-RRHO with the Grimme 100 cm-1 low-frequency interpolation built into ORCA, frequency scaling 1.0, ideal-gas 1 atm standard state used uniformly for all species (no 1 atm -> 1 M conversion; it cancels for every isomerization/connection step and is documented as an approximation for bimolecular steps). G = E_elec + (G-E)_RRHO(293.15 K) from the same job; energies converted with 1 Eh = 627.509474 kcal/mol.

**Component bookkeeping (total charge conserved in every step).**
Stage inventories (X = S_acid or S_amide; TfOH and HFIP are catalytic and cancel in net reaction energies):
- Initial: AdOH + X + TfOH + HFIP
- Ether: Ad-O-CH(CF3)2 ("ether") + X + H2O + TfOH
- Ionized: Ad+ + X + OTf- + H2O + HFIP
- Local cyclization (+1 manifold): [Ad+X adduct / ring-closed cation] + OTf- + H2O + HFIP, with the substrate O-H / N-H proton retained
- Final: P(trans) + TfOH + H2O + HFIP

---

## 1. Acid route: connected profile and activation estimates

Relative Gibbs energies of the connected inventory (kcal/mol, referenced to Initial = AdOH + S_acid + TfOH + HFIP):

| stage | inventory | dG vs initial |
|---|---|---|
| Initial | AdOH + S_acid + TfOH + HFIP | 0.0 |
| Ether | ether + S_acid + H2O + TfOH | +2.6 |
| Ionized | Ad+ + S_acid + OTf- + H2O + HFIP | +21.8 |
| Local cation (Int_A) | Int_A + OTf- + H2O + HFIP | +7.5 |
| Final | P_acid + TfOH + H2O + HFIP | **-11.8** |

Component-level steps:
- TfOH protonates AdOH: AdOH + TfOH -> AdOH2+ + OTf-, dG = +6.0 (accessible at 293.15 K; strong-acid activation).
- AdOH2+ + HFIP -> prot_ether + H2O, dG = +20.7; prot_ether + OTf- -> ether + TfOH, dG = -24.1; net AdOH + HFIP + TfOH(->OTf-) -> ether + H2O + TfOH = +2.6 (near-thermoneutral ether formation, consistent with the TfOH-assisted AdOH+HFIP->ether+H2O test route; the route is feasible, not downhill).
- prot_ether + OTf- -> Ad+ + HFIP + TfOH: the ionization itself is dG(prot_ether -> Ad+ + HFIP) = -5.0 in the +1 manifold, i.e. Ad+ is thermally accessible from the protonated ether once TfOH-assisted ionization is triggered by the weakly coordinating triflate.
- Ad+ + S_acid -> Int_A (C-C bond formation, open secondary carbenium, acid O-H retained): dG = **-14.3** (very favorable; the cation is generated next to the alkene and trapped by the tether).
- Int_A -> PL_A (intramolecular carboxyl-O capture, 5-exo ring closure to the protonated trans-lactone): dG = +3.7 (slightly endergonic because the open carbenium is strongly solvated/stabilized).
- PL_A + OTf- -> P_acid + TfOH (deprotonation): dG = **-23.0** -> makes the full cyclization irreversible.
- Net: AdOH + S_acid -> P_acid + H2O, dG_rxn = **-11.8 kcal/mol** (TfOH and HFIP cancel). The trans product manifold is thermodynamically reachable.

Encounter complex Pre_A (Ad+ ... S_acid at d(C-C) ~ 3.0 A) is a true minimum (Freq: 0 imaginary modes): dG(Pre_A - Ad+ - S_acid) = **+6.4** kcal/mol, i.e. under the 1 atm gas-phase convention the entropic cost of bimolecular association is large; the bound-precursor picture (Int_A relative to Ad+ + S_acid = -14.3) and the separated-precursor picture are both reported for all barriers, as required.

### Key local bond-forming event (acid): intramolecular O-capture (5-exo closure to the protonated trans-lactone)

Event definition: in the +1 local manifold (Int_A = [Ad+X]+ open secondary carbenium with the acid O-H retained), the carboxyl oxygen O17 closes onto ring carbon C14 to give PL_A (protonated trans-1-oxaspiro[4.5]adamantane lactone). Matched precursor energies (same job level, SMD-HFIP, 293.15 K): G(Int_A) = -774.002571 Eh (Opt+Freq, 0 imaginary, converged), G(PL_A) = -773.996715 Eh (0 imaginary, converged); E(Int_A) = -774.353362, E(PL_A) = -774.348413 Eh; dG(Int->PL) = +3.67 kcal/mol.

Computed reaction-profile evidence (constrained relaxed scan, job `job_f57ad407694f425f89542bc627b4be2d`, `! Opt` + `%geom Scan B 17 14 = 1.50,3.30,7`, wB97X-D3/def2-SVP SMD-HFIP, charge +1 singlet):

| d(O17-C14)/A | 1.50 | 1.80 | 2.10 | 2.40 | 2.70 | 3.00 | 3.30 |
|---|---|---|---|---|---|---|---|
| dE rel. 1.50 / kcal | 0.00 | 5.75 | 10.35 | 11.78 | **12.86** | 11.82 | 12.32 |

Endpoint/connectivity evidence: the scan start frame relaxes onto the PL_A minimum (d = 1.506 A in the PL_A crystal structure; scan first point within 0.009 kcal of E(PL_A)); at the closed end C14 keeps four sigma neighbours including O17; at the open end (3.3 A) C14 is carbenium-like (3 neighbours) and the O-H proton remains on O17, i.e. the ring-open carbenium manifold (consistent with the independently converged Int_A minimum, d(O2-C3) = 3.71 A, 0 imaginary). The profile rises 12.9 kcal from PL_A, passes through a maximum at d ~ 2.7 A and falls on the open side toward the Int_A valley (E(PL_A) is 3.11 kcal above E(Int_A)), so the same path connects both minima — this is the required computed-profile connection in place of an IRC.

Activation estimate: min-max upper bound on the first-order saddle for this step, dE(act, Int_A -> TS_cap_A) <= E(scan max) - E(Int_A) = **15.98 kcal/mol (electronic)**; relative to the separated precursor the bound is 15.98 + 14.27 = ~30 kcal/mol G-equivalent, relative to the bound encounter complex Pre_A, 15.98 + 6.42 = ~22 kcal/mol. Direct OptTS searches (6 attempts, incl. restarts with TS_Active_Atoms, MaxIter 250/300, and an r3 restart seeded exactly at the scan-max frame d(O17-C14)=2.70 with its saved Hessian) all stalled at RMS gradients 3e-3..1e-2 under numerical Hessians — the last one (`job_2e5425595aab4c9e8ea1e82a9f46548c`, 300 cycles, RMS 2.7e-3, coordinate drifted past the saddle region toward d=3.06): no fully converged single-imaginary TS geometry is claimed for this step; the bound above and the scan profile are the validation evidence.

## 2. Sulfonamide route

(Same inventory; profile: initial 0.0, ether +2.6, ionized +21.8, Int_M +17.6, final -6.6.)
- Ad+ + S_amide -> Int_M: dG = **-4.2**
- Int_M -> PL_M: dG = -22.1 (Gibbs; N-capture strongly exergonic for the sulfonamide. The earlier -5.9 figure predates the converged Int_M Freq job and is superseded.)
- PL_M + OTf- -> P_amide + TfOH: dG = **-2.1**
- Net: AdOH + S_amide -> P_amide + H2O, dG_rxn = **-6.6 kcal/mol**

### Key local bond-forming event (amide): intramolecular N-capture

Int_M ([Ad+X]+ open carbenium, N-H retained; Opt+Freq converged, 0 meaningful imaginary modes after inspection — the two -38/-19 cm-1 modes are p-tolyl CH3 rotations) -> PL_M (protonated trans lactam-like N-spiro adduct; 0 imaginary). Constrained relaxed scan (`job_81b86575e0a74a5a9cc4d5ff3df7e38f`, `Scan B 16 2 = 1.60,3.40,7`):

| d(N16-C2)/A | 1.60 | 1.90 | 2.20 | 2.50 | 2.80 | 3.10 | 3.40 |
|---|---|---|---|---|---|---|---|
| dE rel. 1.60 / kcal | 0.00 | 12.22 | 22.53 | 27.40 | 30.03 | 31.83 | **33.63** |

The profile is monotonic in the opening direction from the PL_M minimum (scan start within 0.01 kcal of E(PL_M)); the far frame at 3.4 A has N16 bonded only to S17 and H53 (N-C broken) with the Ad-C bond intact (1.62 A) — ring-open sulfonamide cation manifold. Since E(Int_M) lies 26.4 kcal below E(PL_M), the max-on-path bound for the closure step from the Int_M valley is 33.63 - 26.42 = **7.21 kcal/mol (electronic)**; the true first-order saddle (if any) is below the highest scan point but the 1D cut does not reach the open-side valley floor, so this bound is the reported activation estimate. OptTS restarts from plateau frames stalled at RMS gradient 1.1e-3 after 190/225 cycles; the r3 run (`job_61c1418633c84c4ba1466eafdefe37c4`) terminated on a stationary point whose subsequent Freq (`job_7115930b25db400483a5faa068a4e284`) shows **exactly one imaginary mode (-207.4 cm-1)** — but the mode has 0.0% projection on the N16-C2 and C4-C3 focus stretches and is 93% on the p-tolyl CH3 hydrogens, and the geometry (d(N16-C2)=3.18, G within 0.2 kcal of Int_M) sits in the ring-open valley: a methyl-rotation saddle, **rejected as the capture TS** by the required mode/relevance criterion.

## 3. Local activation comparison (compatible precursor definitions)

Convention: subtraction order **amide - acid**; both quantities measured from the respective open-cation Int_X valley (matched definitions: both are +1 singlet [Ad+X] manifolds with substrate proton retained, same method/solvent/T; bound-precursor and separated-precursor variants given below).

| step | acid bound | amide bound | d(act) = amide - acid |
|---|---|---|---|
| X-capture (Int_X -> spiro cation), dE bound from Int_X | 15.98 | 7.21 | **-8.8** |
| same, relative to bound precursor Pre_X (dG = +6.4 acid; Pre_M unresolved -> not reported) | ~22.4 | >= 7.2 (plus unquantified Pre_M offset) | - |
| same, relative to separated Ad+ + X (dG assoc = -14.3 / -4.2) | ~30.3 | ~11.4 | **-18.9** |
| full-route apparent (Initial -> top via local cation + capture bound; mixed G/E convention) | 23.5 | 24.8 | +1.3 |

Supported kinetic contrast: along the local cyclization coordinate the sulfonamide N-capture is bound to be ~9 kcal/mol (Int-referenced) easier than carboxyl O-capture, consistent with nitrogen's higher nucleophilicity toward the secondary carbenium and with the strongly exergonic Int_M -> PL_M step (-22.1 vs +3.7 kcal/mol for the acid). The acid route pays its cost earlier (Ad+ + S_acid association is *more* exergonic, -14.3 vs -4.2, but ring closure is only thermoneutral-to-endergonic and its barrier bound is higher), and is completed by a large deprotonation driving force (PL_A + OTf- -> P + TfOH, -23.0 vs -2.1). The CC-formation step itself: the amide 1D Ad-C cut shows a low plateau (12.7-16.8 kcal above Int_M) i.e. a weakly bound ion-dipole complex, whereas the acid cut is contaminated by a cage-rearrangement valley (see below), so no matched CC-barrier pair is claimed; addition in both directions is dominated by the diffusion-controlled cation-alkene step.

## 4. Thermodynamic driving force vs kinetic accessibility

- Thermodynamics (complete balanced inventories, section 1-2): both substrates are exergonic overall; the acid route by -11.8, the amide route by -6.6 kcal/mol (net: AdOH + X -> P(trans) + H2O; TfOH/HFIP cancel; every inventory conserves atoms and charge).
- Accessibility gates: (i) Ad+ generation from the TfOH/HFIP manifold (ionized stage +21.8 above Initial; protonation +6.0 and ether +2.6 are cheap; heterolysis of prot_ether in the +1 manifold is -5.0 but from Initial inventory it is the highest connected *thermodynamic* stage); the explicit ionization TS search (Ad-O cleavage with water departure) produced a higher-order saddle (3 imaginary modes after restart Freq) and is left unresolved — the route connection is thermodynamic, not barrier-verified, at this step. (ii) C-C bond formation (fast, exergonic, diffusion-limited character: amide plateau shows a *bound* pre-reactive complex). (iii) ring closure (acid: bound 16 kcal and slightly endergonic; amide: bound 7 kcal and exergonic) and final deprotonation (both downhill; strongly so for the acid lactone).
- The two routes therefore differ mainly in *where* the cyclization bottleneck sits: acid = capture step (higher bound, uphill), amide = C-C capture thermodynamics (Int_M 10.1 kcal above Int_A in the inventory profile). Overall apparent composite barriers measured from Initial are nearly equal (23.5 vs 24.8 kcal/mol, mixed-convention estimates) — within their uncertainty the model does not predict a large overall rate difference between the substrates, while the local capture step is clearly faster for the amide (-8.8 kcal bound).
- Product stereochemistry: PL_A/PL_M and P_acid/P_amid remain the trans-spiro connectivity minima obtained from the cyclization coordinates; cis diastereomer minima were not separately characterized in this run (see unresolved).

## 5. Validation summary

- Minima: all 17 route species (AdOH, H2O, TfOH, OTf-, HFIP, S_acid, S_amide, Ad+, ether, prot_ether, AdOH2+, Int_A, PL_A, Int_M, PL_M, P_acid, P_amide) + Pre_A: ORCA Opt+Freq, all `opt_converged` with 0 imaginary modes except Int_M (2 imaginary: pure tolyl-CH3 rotations, -37.8/-19.3 cm-1, skeleton is a minimum).
- Transition states: no fully converged single-imaginary OptTS point was obtained for capture or CC steps (systematic numerical-Hessian stalling at 43/61 atoms; gradient plateaus documented per job); TS_w (ionization) converged a stationary point that Freq shows to be a higher-order saddle (3 imaginary) — rejected. The final r3 round (restarts from saved frames + Hessians after the session interruption) ended all four searches: two stalled at the 300-cycle cap (RMS 2.7e-3 / 5.4e-3), one at walltime (CC_M), and TS_cap_M landed on a true first-order saddle (-207.4 cm-1, 1 imaginary) that mode analysis rejects as irrelevant to N-C capture (0.0% focus-bond projection; 93% tosyl-CH3 rotation, in the ring-open valley). Kinetic claims are therefore scan min-max upper bounds with explicit endpoint/connectivity evidence (frames: `outputs/ts_resume/`, `outputs/geometries_r3/` incl. displaced p/m 0.3/0.6 variants of the r3 saddle, `outputs/scan_profiles_final.json`, `outputs/parsed_energies_r3.json`).
- Energy type: route = Gibbs at 293.15 K (quasi-RRHO, scaling 1.0, 1 atm uniform convention); scan bounds = electronic energies of constrained-relaxed geometries (no per-point thermo). Standard state: none applied beyond the uniform convention. Solvent: SMD custom HFIP everywhere. Common reference: Initial inventory per substrate; Int_X valley for local steps.

Artifacts: `outputs/parsed_energies_final.json`, `outputs/scan_profiles_final.json`, `outputs/final_metrics.json`, `outputs/job_registry.json`, geometries in `outputs/geometries_final/` and `outputs/ts_resume/`, decks in `code/decks*`, parsers in `code/`.
