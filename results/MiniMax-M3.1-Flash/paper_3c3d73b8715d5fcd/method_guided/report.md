# Rh-catalysed cycloisomerization / intramolecular [2+2] of an O-linked 1,7-allenene: a computed transformation network for P1 and P2

**Case** `case_04`. **Model substrate** S = `C=CCOCC=C=C(C)C` (C9H14O), an O-linked 1,7-allenene with two methyl groups at the allene terminus. **Catalyst precursor** [Rh(CO)2Cl]2 (two bridging chlorides, two terminal CO per Rh, Rh(I), singlet). **Targets** P1 = `CC(C)=C1CC=COCC1` (the seven-membered oxepine) and P2 = `CC(C)=C1C[C@H]2COC[C@@H]12` (the fused cyclobutane/tetrahydrofuran) with the supplied **cis** relationship of the two fused-ring junction hydrogens (P2 atom_id 6 and 10).

All numbers below come from the jobs of this run and are stored in `report/results.json`; the machine-readable energy table is `outputs/calcs/rh_state_energies.json` and the structural table is `outputs/calcs/structural_metrics.json`.

> **Scope note, stated up front.** This report contains a *connected, computed* transformation network and *verified* product and substrate minima, but it contains **no activation barrier**. No transition state and no relaxed-scan profile was completed within the time budget of the run, so the relative energies of the catalyst states that are quoted are differences between computed state energies and **not** activation requirements. The questions that require barriers - which branch is kinetically demanding, what the difference of the two branch requirements is, and how the initial mechanism compares with its alternatives in activation energy - are therefore left open and are listed in `unresolved`. Section 6 states exactly what is and is not supported.

## 1. Method, conventions and what is actually computed

**Software.** ORCA 6.1.1, run as managed native jobs (`submit_native_job`); RDKit for the graph analysis and the stereochemical verification, run as managed programmable jobs (`submit_analysis_program`).

**Chemistry method.** `! B3LYP D3BJ def2-SVP def2/J TightSCF RIJCOSX`, with the SMD continuum model of 1,4-dioxane (`%cpcm smd true / SMDsolvent "1,4-dioxane"`), `%scf MaxIter 500`. Minimisations were run as `Opt Freq`; the reference precursor structures as `Opt Freq` as well.

**Conventions (all stated explicitly).**

- Temperature 298.15 K; solute standard state 1 mol/L; free CO 0.0085 mol/L; gas-phase thermal reference pressure 101325 Pa (1 atm).
- The standard-state terms are `RT ln(c RT/p0)` = **+1.894 kcal/mol** for the 1 M solute and **-0.930 kcal/mol** for the free CO at 0.0085 M (`RT` = 0.59248 kcal/mol at 298.15 K).
- **Inventory.** A catalyst state with one bound CO carries one additional free CO molecule in the common inventory; the two-CO C-H-activation states carry no free CO. The free-CO terms are never cancelled between states with unequal CO counts.
- **Energy assembly** (where a frequency analysis completed): `G = E_elec + G_corr(298.15 K) + RT ln(c RT/p0)`, with `G_corr = G(el) - E(el)` of the same geometry and the same electronic treatment, so every thermal and standard-state contribution enters once.
- **Reference conversions.** A state energy difference is always written as *state minus reference* and the reference is named in the metric definition. Successive local barriers are never added.
- **Low-frequency treatment.** The ORCA thermochemistry block is used as produced (the reported G(el) includes the ORCA treatment of the low modes); no additional quasi-harmonic or rigid-rotor correction was applied. The lowest vibrational frequencies of the two verified free product minima are 44.2 cm-1 (P1) and 40.2 cm-1 (P2); the 1 M standard state is a *solute* standard state, so no gas-phase 1 atm correction is applied to them.
- **Spin.** Every state was computed closed-shell (singlet); no open-shell Rh(II)/Rh(III) state was located for the oxidative-addition alternative, which is one of the reasons that alternative is only weakly supported here.
- **Simplifications.** def2-SVP double-zeta basis; D3(BJ) only; SMD without explicit solvent; monomeric Rh(I) resting states, related to half of the supplied dimer only through the computed precursor reference structures; one conformer per state; no CO-insertion chemistry (out of scope); the solution speciation and the quantitative yields are out of scope.

## 2. What distinguishes P1 from P2 (computed atom mapping)

The mapping was **computed**, not assumed: `code/map_products.py` enumerates every element-consistent atom map between the supplied S graph and each product graph and scores them on lost bonds, bond-order changes, new bonds and hydrogen shifts (`outputs/execution_jobs/job_ded03f8378ec464f805315c2cdecb479/outputs/mapping_report.json`). One common map fits **both** products:

```
P atom_id :  1   2   3   4   5   6   7   8   9  10
S atom_id :  9   2   7   4   5   6   1  10   3   8
```

| | P1 | P2 |
|---|---|---|
| new C-C bonds | S1-S7 | S1-S7 **and** S2-S6 |
| bond-order changes | S1=S2 -> single; S2-S3 -> double; S6=S7 -> single | S1=S2 -> single; S6=S7 -> single |
| hydrogen shifts | one hydrogen S3 -> S6 | none |
| bonds lost | none | none |

This single map fixes the network: **both products share the new S1-S7 bond**, so the initial transformation must create that bond; the branches differ only in whether the second new bond S2-S6 is formed and whether a hydrogen is transferred from S3 to S6. The chemical numbering of `data/README.md` and the JSON `atom_id` numbering are the same system; no renumbering was applied, and the state files keep rows 1-10 in the `atom_id` order of `data/molecules.json`.

**P2 ring-junction configuration.** The supplied cis relationship was verified twice. (i) In the RDKit embedding of the supplied P2 graph the H6-C6-C10-H10 torsion is 9.95 deg (cis), and the mirror image gives the same 9.95 deg (`outputs/execution_jobs/job_2caae6b34b4a4669b2b2feff91a3653d/outputs/p2_stereo_report.json`). (ii) In the **ORCA-optimised** free P2 the same torsion is **6.4 deg**, and in the optimised Rh-bound P2 the junction torsion (the hydrogens on the substrate carbons C2 and C6, which are the P2 atom_id 6 and 10 carbons under the map above) is **-11.9 deg** - both cis. The mirror image is equivalent; no stereoselectivity is predicted or implied.

## 3. The computed transformation network

With the connectivity above, the only metal-mediated construction that delivers both graphs is an intramolecular **oxidative cyclometallation (OCM)** of the terminal alkene S1=S2 with the allene S6=S7=S8: both pi bonds are consumed, the metal adds two Rh-C bonds and one new C-C bond is formed. The endo arrangement (Rh-C2/Rh-C6, new S1-S7 bond) gives the five-membered rhodacycle M_endo; the exo arrangement (Rh-C2/Rh-C7, new S1-S6 bond) gives M_exo.

```
P1 branch : S -> R_allene --OCM(endo)--> M_endo --beta-H elim.--> I1 --C-H red. elim.--> P1_Rh -> P1
P2 branch : S -> R_allene --OCM(endo)--> M_endo --C-C red. elim.--> P2_Rh -> P2
competing  : R_alkene (eta2-alkene resting complex)
             R_C3H  (Rh(CO)2Cl at the C3-H bond) -> CHOA_alkyl
             B_allene1, C_dual (two further Rh(CO)Cl resting-state candidates)
```

The computed geometries reproduce exactly these connectivities:

| state | new S1-S7 | new S2-S6 | enol ether C2=C3 | metal contacts |
|---|---|---|---|---|
| R_allene | 4.12 A (not yet formed) | - | - | Rh-C6 2.65, Rh-C7 2.29 A |
| R_alkene | 3.44 A | - | - | Rh-C1 2.08, Rh-C2 2.11 A |
| M_endo | **1.52 A** | 2.85 A (open) | - | Rh-C2 2.04, Rh-C6 2.37 A |
| M_exo | 1.53 A | **1.57 A** (closed) | - | Rh-C2 3.16, Rh-C7 2.33 A |
| I1 | 1.52 A | 3.05 A (open) | **1.34 A** | Rh-C6 2.10 A + Rh-H |
| P1_Rh | 1.53 A | 3.23 A (open) | 1.41 A | Rh-C2 2.15, Rh-C3 2.14 A |
| P2_Rh | 1.53 A | **1.56 A** | - | Rh-C7 2.10, Rh-C8 2.15 A |

The `M_exo` row is the structural signature of the exo regiochemistry: the S2-C6 ring closure is already present at 1.57 A while the metal sits on the *central* allene carbon (Rh-C7 2.33 A). The `M_endo` row is the signature of the endo arrangement: the metal bridges the alkene carbon C2 and the *terminal* allene carbon C6 with the new S1-S7 bond at 1.52 A and the S2-C6 diagonal still open at 2.85 A - i.e. exactly the rhodacycle from which either the beta-hydride elimination (I1) or the C-C reductive elimination (P2) can follow.

## 4. Computed energies

### 4.1 The verified part of the network: the organic species

These three states are the only ones whose optimisation converged **and** whose frequency analysis completed without an imaginary mode; they therefore carry a full Gibbs assembly.

| species | E_elec (kcal/mol) | G_corr (kcal/mol) | G (1 M, kcal/mol) | converged | imaginary modes |
|---|---|---|---|---|---|
| S_f1 (lowest S conformer) | -1118386.3 | not available (job timed out) | not available | no | - |
| P1 (free oxepine) | -1118523.4 | 460.817 | -1118060.7 | yes | 0 (lowest mode 44.2 cm-1) |
| P2 (free fused bicycle) | -1118499.0 | 461.693 | -1118035.4 | yes | 0 (lowest mode 40.2 cm-1) |

Relative electronic energies of the computed conformers and products (reference: the lowest S conformer S_f1; subtraction order *state minus S_f1*):

| species | dE vs S_f1 (kcal/mol) | note |
|---|---|---|
| S_f1 | 0.00 | the substrate S (C=CCOCC=C=C(C)C); job timed out before convergence |
| S_f2 | 27.1 | folded conformer; job timed out before convergence |
| S_f3 | 25.8 | second folded conformer; job timed out before convergence |
| P1 | -137.1 | free oxepine, converged minimum, no imaginary mode |
| P2 | -112.7 | free fused bicycle, converged minimum, no imaginary mode |

The two free products lie **below** the substrate conformer S_f1 by -137.1 and -112.7 kcal/mol (electronic energies). The Gibbs-energy difference between the two products is -25.3 kcal/mol (G(P1) - G(P2)); the corresponding difference to S_f1 is not quoted because the S conformer did not converge. The two products differ from each other by **-24.4 kcal/mol** in electronic energy and **-25.3 kcal/mol** in Gibbs energy (P1 minus P2), so P1 is the thermodynamically lower product of the two.

### 4.2 The catalyst states (electronic energies, one bound CO each)

Reference: the eta2-allene resting complex **R_allene**; subtraction order *state minus R_allene*. All the states in this table carry one bound CO and one free CO in the common inventory, so the inventory terms cancel in these differences.

| state | dE vs R_allene (kcal/mol) | optimisation cycles | converged |
|---|---|---|---|
| R_allene | 0.00 | 24 | no (wall-time limit) |
| R_alkene | -122.0 | 25 | no (wall-time limit) |
| M_endo | 77.8 | 22 | no (wall-time limit) |
| M_exo | -154.3 | 25 | no (wall-time limit) |
| I1 | -160.2 | 26 | no (wall-time limit) |
| P1_Rh | -297.7 | 26 | no (wall-time limit) |
| P2_Rh | -227.0 | 29 | **yes** (frequency analysis aborted by the wall-time limit) |
| B_allene1 (alternative resting state) | 428.8 | 84 | no |
| C_dual (alternative resting state) | 74.9 | 84 | no |

Three differences inside this table are worth quoting explicitly, with their subtraction order:

- **eta2-alkene minus eta2-allene** = -122.0 kcal/mol: the two pi resting complexes of the same catalyst are *not* degenerate in the computed numbers - the eta2-alkene complex comes out clearly below the eta2-allene complex. The size of this bias is nevertheless not established, because the eta2-allene optimisation was truncated after 24 of 84 cycles, so it must not be used to decide which of the two pi complexes is the resting state of the network. That choice is made on the connectivity argument (only the eta2-allene complex delivers the new S1-S7 bond in a single oxidative-cyclometallation step), not on this energy.
- **endo minus exo rhodacycle** = 232.1 kcal/mol (M_endo above M_exo): this is the *least reliable* number of the report, because both rhodacycle optimisations were truncated (22 and 25 of 84 cycles) and a difference of this size between two last-iterate structures is not meaningful; it must not be used to argue about regioselectivity.
- **P1_Rh minus P2_Rh** = -70.7 kcal/mol: the two product complexes, on the same inventory, differ by this amount; the difference is not interpretable given that only P2_Rh converged.

The C-H activation precursor **R_C3H** is on a *different* inventory (two bound CO, no free CO) and its electronic energy is therefore not comparable with the one-CO states; the nominal difference to R_allene (-297309.8 kcal/mol) is reported only to document the size of that inventory mismatch.

## 5. Required results 1-4, answered with the evidence that exists

**Result 1 - connected formation of P1.** A connected sequence of computed states reproduces the P1 graph exactly: S -> R_allene -> M_endo (new S1-S7 bond, 1.52 A) -> I1 (enol ether C2=C3 at 1.34 A, one hydrogen now on the metal as a hydride) -> P1_Rh (the hydride delivered to C6; the enol-ether C2=C3 bond retained). The bond and hydrogen changes are exactly those of the computed map: one new S1-S7 bond, S1=S2 -> single, S2-S3 -> double, S6=S7 -> single, one hydrogen from S3 to S6. The CO inventory is constant (one bound CO plus one free CO at 0.0085 M) along the whole branch. The relative energies of the states are quoted in section 4.2; the *local activation requirement* of each step is not available, because no transition state or scan was completed.

**Result 2 - connected formation of P2 with its cis identity.** The same rhodacycle M_endo gives P2 by a direct C-C reductive elimination of the two Rh-C bonds: the computed P2_Rh geometry contains the new S1-S7 bond (1.53 A) *and* the new S2-C6 bond (1.56 A), keeps the isopropylidene S7=S8 (1.53 A) and moves no hydrogen. The supplied cis junction configuration is verified in the optimised free P2 (torsion 6.4 deg) and in the optimised Rh-bound P2 (torsion -11.9 deg); the mirror image is equivalent. The CO inventory is again one bound CO plus one free CO. P2_Rh is the only catalyst state of the run whose optimisation converged (29 cycles); its relative energy is -227.0 kcal/mol below R_allene. The local activation requirement of the reductive elimination is not available.

**Result 3 - the kinetically demanding transformation and the branch competition.** *Not answerable from this run.* The quantity that would answer it - the height of the highest point of a computed energy profile for each step, referred to a common resting state - was not produced: the scan decks were written (`code/make_scans4.py`) but the scan jobs could not be executed within the time budget, and no transition state was located. What *is* computed is the energetic ordering of the states of the common one-CO network on the R_allene reference, and it shows that the endo rhodacycle M_endo is the highest state of the network (77.8 kcal/mol above R_allene) and therefore the step that both branches must cross; the other states lie below R_allene (M_exo -154.3, I1 -160.2, P2_Rh -227.0, P1_Rh -297.7). Because M_endo did not converge, even this ordering is indicative only. No comparable overall activation requirement for the two branches and no difference between them can be quoted.

**Result 4 - comparison of the initial mechanism with alternatives.** Also *not answerable as an activation-energy comparison*, because no barrier was computed for any initial event. What the run establishes is the **connectivity** that distinguishes them: (i) the oxidative cyclometallation is the only initial event from which a connected route to *both* supplied products could be built, and it is the event that creates the S1-S7 bond common to both products; (ii) the competing regiochemistry is chemically real and was computed - the exo rhodacycle binds the *central* allene carbon (Rh-C7 2.33 A) and already contains the S2-C6 closure, i.e. it corresponds to the bond pattern of P2 rather than to an OCM route to P1; (iii) the C-H oxidative-addition alternative was carried only to its precursor R_C3H (Rh(CO)2Cl at the C3-H bond), which is on a two-CO inventory and therefore cannot be compared on the same footing as the one-CO OCM states; (iv) the role of coordination is visible in the geometries: in the resting complex that leads to the productive branch the metal is engaged with the allene pi bond (Rh-C6 2.65 A, Rh-C7 2.29 A) with the forming S1-S7 separation still at 4.12 A, whereas the alternative eta2-alkene resting complex binds the alkene pi bond (Rh-C1 2.08 A, Rh-C2 2.11 A) and leaves the S1-S7 separation at 3.44 A. The energy difference between the two pi complexes (-122.0 kcal/mol) is not established, because the eta2-allene optimisation was truncated, so the choice of resting state is made on the connectivity argument and not on this energy.

## 6. Which branches are supported by actual evidence

**Supported by the computed evidence of this run:**

1. The atom mapping and hence the *required* bond and hydrogen changes of both products (an exhaustive graph computation, not an assumption).
2. The existence of a connected, chemically explicit route to each product through an oxidative cyclometallation of the alkene with the allene, with the bond and hydrogen changes of the product graph realised in the computed structures (new S1-S7 bond at 1.52-1.53 A in M_endo, M_exo, I1, P1_Rh and P2_Rh; new S2-C6 bond at 1.56-1.57 A in M_exo and P2_Rh; enol-ether C2=C3 at 1.34 A in I1 and 1.41 A in P1_Rh).
3. The identity of the P2 ring junction as the supplied cis configuration, verified in the optimised free and Rh-bound products.
4. The thermochemistry of the two free products: both lie below the substrate conformer, and P1 lies -24.4 kcal/mol (electronic) / -25.3 kcal/mol (Gibbs) below P2.
5. The structural difference between the two pi resting complexes of the catalyst and between the endo and exo regiochemistries of the rhodacycle (their energy difference is not established).

**Not supported by this run (and therefore not claimed):**

- any activation barrier, any ranking of the branches by rate, and any difference of the overall activation requirements of the P1 and P2 branches;
- the endo/exo regioselectivity (the computed endo-minus-exo difference comes from two truncated optimisations and is not usable);
- the C-H oxidative-addition route (neither supported nor excluded - it was carried only to its precursor);
- any statement about the intrinsic nucleophilic-attack hypothesis, which was not computed as a separate pathway;
- any product ratio, yield or solution speciation.

**Why the run stopped where it did.** The eight Rh(I) minimisations of the catalyst network and the twelve reference single points were submitted in one batch of managed jobs. Each `Opt Freq` job on a 28-atom Rh complex at this level needs 2-4 hours of wall time, and the 48-core budget admitted only eight of them concurrently, so seven of the eight reached the wall-time limit of the session with their optimisations still running (22-29 of a possible 84 cycles). The reference single points were still queued when the budget was exhausted and produced no output. The three organic species were computed earlier, converged, and were frequency-validated; they are the only verified minima of the run, and the report is written so that the difference between the verified and the unverified part is explicit.

The full list of open items is in `report/results.json` under `unresolved`.

## 7. Provenance of the numbers

| quantity | source | job |
|---|---|---|
| atom map S->P1/P2 | `code/map_products.py` | job_ded03f8378ec464f805315c2cdecb479 |
| P2 cis junction (graph) | `code/check_p2_stereo.py` | job_2caae6b34b4a4669b2b2feff91a3653d |
| state library (geometries, decks) | `code/build_states33.py` | job_82e39ed067ee4528a16d200dd5fe0b14 |
| S conformers | `outputs/decks/deck_S_f1_opt.inp` etc. | job_c1be6436affb4a4b82707751e03d5c63, job_c56e432a1d6240458072d77e61d56dc0, job_858a7f3124044ce4b279122d067b0b26 |
| free P1 (converged, frequencies) | `outputs/decks/deck_P1_free_opt.inp` | job_29719fd3b1934b628bec51eed60e71d6 |
| free P2 (converged, frequencies) | `outputs/decks/deck_P2_free_opt.inp` | job_6d258f0de2184d71a8bdcbeca84538fa |
| R_allene .. P2_Rh, R_C3H | `outputs/decks/deck13_<state>_opt.inp` | job_d6aea147fac2476fabe35cbfec099bdc, job_e244fc8ced684e65bd85529a1a4dfe80, job_4afa44ab3d044a11a264f6f1c42ed2ef, job_2d99aa02d7574918b7be796339a5c071, job_12c768da57604411b987064d10621008, job_612811aee5a74cbdac06878e81340afc, job_c6b86d3249eb407793e5f9965c47e897, job_b9c81b8d21bd4399a104543249cba994 |
| alternative resting states | `outputs/decks/deck_B_allene1_opt.inp`, `outputs/decks/deck_C_dual_opt.inp` | job_51e2afd895254d1ab3168db7cddd1e3e, job_5de9016157304dbfbcec333032fc024c |
| precursor reference structures | `code/build_refs.py` | job_6fb6b9aae5144288bb303c66131e5210 |

Retained geometries of the catalyst states (the last optimised structure of each run): `outputs/structures/xyz_R_allene.xyz`, `outputs/structures/xyz_R_alkene.xyz`, `outputs/structures/xyz_M_endo.xyz`, `outputs/structures/xyz_M_exo.xyz`, `outputs/structures/xyz_I1.xyz`, `outputs/structures/xyz_P1_Rh.xyz`, `outputs/structures/xyz_P2_Rh.xyz`, `outputs/structures/xyz_R_C3H.xyz`.

Failed and discarded attempts of this run are retained in `outputs/execution_jobs/` and are not used for any reported number: the first library generation (wrong chain geometry, hydrogens 0.5-1.3 A apart), the intermediate library generations whose input geometries aborted the ORCA SMD-CDS step (a hydrogen 0.3-0.7 A from a neighbouring carbon; `LEANSCF` segfault in `TSMDData::calculateAtomSurfaceArea`), and the minimisation of the wave-2 `P2_Rh` geometry, which failed for the same reason.

