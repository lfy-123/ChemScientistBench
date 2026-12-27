# case_04 — [Rh(CO)2Cl]2-catalysed cycloisomerization / [2+2] of the O-tethered 1,7-allenene S

S = `C=CCOCC=C=C(C)C`. Atoms are labelled C1=C2–C3–O4–C5–C6=C7=C8(C9)(C10), with H13 on C3. All structures use this numbering (0-based geometry index = label − 1 for heavy atoms; H13 = index 13).

- **P1** = `CC(C)=C1CC=COCC1`: new C1–C7 bond, and H13 moves from C3 to C6.
- **P2** = `CC(C)=C1C[C@H]2COC[C@@H]12`: new C1–C7 and C2–C6 bonds; the junction H atoms on S‑C2 and S‑C6 (P2 atom_ids 6 and 10) are cis.

## 1. Direct answer

All values are ΔG at 298.15 K, 1 M standard state, [CO] = 0.0085 M, in kcal/mol relative to **R = ½[Rh(CO)2Cl]2 + S**. They are given as M06/def2‑TZVP//B3LYP‑D3(BJ)/def2‑SVP (main level), with B3LYP‑D3(BJ)/def2‑SVP in brackets.

| Quantity | M06 | [B3LYP] |
|---|---|---|
| **Rate-limiting step (both products)** | first C–C oxidative cyclization (OC) | |
| Best TS: C1–C7 ("bridged") OC on CO‑depleted RhCl(CO), **TS_OCbr** | 39.3 | [38.9] |
| Local barrier of TS_OCbr, from IRC‑connected bis‑π complex A1_bispi | 28.5 | [26.5] |
| Barrier vs most stable Rh–substrate adduct A2_allprox (RhCl(CO)2(η²‑allene)) | 35.2 | [35.1] |
| **P1 overall barrier** (energetic span; TDI = R, TDTS = TS_OCbr) | **39.3** | [38.9] |
| **P2 overall barrier** (lowest P2 route) | **41.2** | [43.0] |
| Lowest P2 route | bridged OC → C2–C6 RE (TDI = MC_bridged_CO2, TDTS = TS_RE_bridged) | fused C2–C6 OC on RhCl(CO)2 (TDI = R) |
| **ΔΔG‡ (P2 − P1)** | **+1.9** | [+4.1] |
| Reaction ΔG, S → P1 / S → P2 | −25.7 / −25.1 | [−28.5 / −25.0] |

Main conclusions:

- **P1 is kinetically preferred.** The P1 route runs: CO loss from RhCl(CO)2(allene) → C1–C7 oxidative cyclization to a bridged η³‑allyl rhodacycle → β‑H elimination of C3–H13 → C6–H13 reductive elimination. This transfers H13 from C3 to C6.
- **P2 retains the cis junction.** It can form from the same bridged metallacycle by C(sp³)–C(sp³) reductive elimination at C2–C6 on RhCl(CO). Alternatively, it can form by fused C2–C6 OC followed by C1–C7 RE on RhCl(CO)2. The two levels of theory disagree on which P2 route is lower.
- **Initiation alternatives.** C–H activation is ruled out: the LLHT TS is at 67.0 [65.1], and the allylic C–H oxidative-addition intermediate already sits at 37.7 [32.2]. The fused C2–C6 OC is 10.0 [8.8] above the bridged C1–C7 OC.
- **CO‑retaining vs CO‑dissociated.** Keeping both CO ligands raises the bridged OC TS by 14.0 [11.2].
- **Role of ligand exchange.** CO loss (+6.8 [+8.5] at 0.0085 M CO) opens the second coordination site needed for oxidative cyclization. CO re‑uptake after cyclization strongly accelerates C1–C7 RE in the fused manifold (TS lowered by 19.5 [22.0]). It also produces an off‑cycle reservoir, MC_bridged_CO2 (−2.4 [−9.5]), from which C2–C6 RE is blocked unless CO is lost again.

## 2. Methods

**Electronic structure: optimizations and frequencies**
- Gaussian 16 C.01, B3LYP‑D3(BJ)/def2‑SVP (def2 ECP on Rh), SMD(1,4‑dioxane), Int=UltraFine; neutral singlets throughout.
- Minima: `Opt Freq`.
- TSs: `Opt=(TS,CalcFC,NoEigenTest,RecalcFC=10) Freq`.
- Scans: `Opt=(ModRedundant,Loose)`.
- IRCs: `IRC=(RCFC,StepSize=5–8)` from the TS checkpoint, using LQA for restarts.
- IRC endpoints were re‑optimized where needed.
- Inputs are in `code/g16/*.com`; logs are in `outputs/g16logs/*.log`.

**Single points**
- M06/def2‑TZVP, EmpiricalDispersion=GD3, SMD(1,4‑dioxane), on the B3LYP geometries.
- Inputs: `code/sp/m06tz/*.com`; logs: `outputs/splogs/m06tz/*.log`.

**Thermochemistry**
- GoodVibes 4.3.0 at 298.15 K with `--conc 1.0` (1 M standard state for every solute).
- Quasi-RRHO: Grimme entropy (100 cm⁻¹) and Head‑Gordon enthalpy (100 cm⁻¹); unscaled frequencies.
- Outputs: `outputs/goodvibes_final.json` and `.dat`.
- G(M06) = qh‑G(B3LYP) − E(B3LYP) + E(M06).
- Free CO is corrected to 0.0085 M by adding RT ln(0.0085) = −2.825 kcal/mol.

**Inventory and reference**
- Every state contains exactly Rh + Cl + 2 CO + S. For example:
  - "TS_OCbr+CO" = [RhCl(CO)(S)]‡ + free CO.
  - "P1+1/2DIMER" = P1 + ½[Rh(CO)2Cl]2.
- R = ½ DIMER + S is set to 0.
- The table, route and energetic-span analysis are produced by `code/energy_table.py`, using `code/energy/states_v2.json` and `code/energy/paths.json`, as managed job job_3780363619384f09a507fe7f1ba82520. The output is `outputs/energy_table_v2.json`.
- Local barrier = G(TS) − G(nearest preceding minimum on the route).
- Span barrier = G(TS) − min G of all states preceding it on the route.
- Overall barrier = the largest span barrier on the route; its TS and preceding state define the TDTS and TDI.

**Mapping and stereochemistry**
- `code/stereo_check.py` (managed analysis) reports C–C bonds (< 1.75 Å), H counts and the H12–C2–C6–H17 dihedral.
- Outputs: `outputs/stereo_check.json` and `outputs/stereo_check_irc.json`.

**Conformers**
- Only S, P1 and P2 were conformer‑searched; the lowest conformers are S_c1, P1_c4 and P2_c1.
- Rh species are single structures plus Cl/CO ligand‑swap isomers.

### Worked arithmetic: TS_OCbr, M06 level (Eh)

G_M06 = qhG − E_B3LYP + E_M06 for each species:

| Species | Arithmetic | G_M06 (Eh) |
|---|---|---|
| DIMER | −1594.571474 + 1594.566691 − 1595.077721 | −1595.082504 |
| S | −426.077539 + 426.247973 − 426.360286 | −426.189852 |
| TS_OCbr_dft | −1110.065037 + 1110.241429 − 1110.533139 | −1110.356747 |
| CO | −113.231783 + 113.220793 − 113.296299 − 0.004502 (0.0085 M correction) | −113.311792 |

- G(R) = ½(−1595.082504) + (−426.189852) = −1223.731104 Eh.
- G(TS_OCbr + CO) = −1223.668539 Eh.
- ΔG = 0.062565 Eh × 627.5095 = **39.26 kcal/mol**.

## 3. Results

### 3.1 Relative free energies (kcal/mol vs R)

Full table: `outputs/energy_table_v2.json`.

| State (inventory) | M06 | B3LYP |
|---|---|---|
| R = ½ dimer + S | 0.0 | 0.0 |
| A2_allprox, RhCl(CO)2(η²‑C6=C7) | 4.0 | 3.8 |
| A2_ene, RhCl(CO)2(η²‑C1=C2) | 7.8 | 8.8 |
| A1_bispi + CO, RhCl(CO)(η²‑C1=C2, η²‑C6=C7) | 10.8 | 12.4 |
| A1_prox + CO, RhCl(CO)(κO, η²‑C6=C7) | 16.3 | 13.2 |
| **TS_OCbr + CO** (C1–C7 OC, −443 cm⁻¹) | **39.3** | **38.9** |
| TS_OCbr_iso + CO (Cl/CO swapped) | 42.9 | 39.8 |
| TS_OCbr_CO2 (C1–C7 OC on RhCl(CO)2, −403 cm⁻¹) | 53.3 | 50.1 |
| TS_OCbr_Ochel + CO (O‑chelated isomer) | 64.0 | 60.9 |
| MC_br_eta3 + CO, bridged Rh(III) η³‑allyl (IRC product) | 10.6 | 10.0 |
| MC_bridged + CO, O‑chelated σ,σ bridged rhodacycle | 13.8 | 5.7 |
| MC_bridged_CO2 | −2.4 | −9.5 |
| HRh_bridged + CO, H–Rh(η³‑allyl) after β‑H | 9.6 | 3.2 |
| TS_CHRE_bridged + CO (C6–H RE, −685 cm⁻¹) | 13.0 | 11.6 |
| P1·RhCl(CO)2 | −17.4 | −18.9 |
| P1 + ½ dimer | −25.7 | −28.5 |
| TS_RE_bridged + CO (C2–C6 RE, −387 cm⁻¹) | 38.8 | 40.2 |
| P2·RhCl(CO) + CO | 3.2 | 4.4 |
| TS_OC_fused + CO / _iso + CO (C2–C6 OC) | 50.7 / 49.3 | 47.7 / 50.8 |
| TS_OC_fused_CO2 (C2–C6 OC on RhCl(CO)2) | 50.8 | 43.0 |
| MC_fused_iso + CO / MC_fused + CO | 8.0 / 9.3 | 2.8 / 3.8 |
| MC_fused_CO2 | 5.0 | −3.5 |
| TS_RE_fused + CO (C1–C7 RE, RhCl(CO)) | 43.6 | 47.6 |
| TS_RE_fused_CO2 (C1–C7 RE, RhCl(CO)2) | 24.1 | 25.6 |
| P2·RhCl(CO)2 (IRC product) / best P2 complex | −14.7 / −17.6 | −14.4 / −16.6 |
| P2 + ½ dimer | −25.1 | −25.0 |
| HRh_allyl + CO (allylic C3–H OA product) | 37.7 | 32.2 |
| TS_LLHT C3‑H→C6 + CO (−1108 cm⁻¹) | 67.0 | 65.1 |
| Rh_allyl_vinyl + CO | 39.6 | 36.1 |

### 3.2 Connected routes and local barriers (M06 [B3LYP], kcal/mol)

**P1 — CO‑dissociative bridged OC** (`P1_bridgedOC_CO_dissociative`)

- R (0) → A2_allprox (4.0) → −CO → A1_bispi+CO (10.8)
- → **TS_OCbr** (39.3; local 28.5 [26.5]; IRC → A1_bispi and → bridged η³‑allyl metallacycle)
- → MC_br_eta3 (10.6) ⇄ +CO MC_bridged_CO2 (−2.4, off‑cycle)
- → MC_bridged (13.8)
- → β‑H elimination (TS not located; Rh–H scan maximum is +19.4 kcal/mol in E above MC_bridged)
- → HRh_bridged (9.6)
- → **TS_CHRE_bridged** (13.0; local 3.4 [8.4]; IRC both directions → hydride and P1 σ‑CH complex)
- → P1·RhCl(CO)2 (−17.4) → P1 + ½ dimer (−25.7)

Overall barrier: **39.3 [38.9]**, TDTS = TS_OCbr, TDI = R.

The `P1_bridgedOC_CO_retaining` variant (TS_OCbr_CO2) has an overall barrier of 53.3 [50.1].

**P2 — route (a), bridged OC then C2–C6 RE** (`P2_bridgedOC_C2C6_RE`)

- Same as P1 up to MC_bridged
- → **TS_RE_bridged** (38.8 [40.2]; local 25.0 [34.5] from MC_bridged+CO; IRC → MC_bridged side and → P2 skeleton with C2–C6 1.605 Å, H12–C2–C6–H17 = +1.2°, cis)
- → P2·RhCl(CO) (3.2) → P2·RhCl(CO)2 (−17.6) → P2 + ½ dimer (−25.1)

Overall barrier: **41.2** at M06, with TDI = MC_bridged_CO2 because CO must dissociate again. At B3LYP it is 49.7, because MC_bridged_CO2 is much deeper at that level.

**P2 — route (b), fused OC with 2 CO** (`P2_fusedOC_CO_retaining`)

- R → A2_allprox
- → **TS_OC_fused_CO2** (50.8 [43.0]; IRC forward → cis‑fused rhodacycle, dihedral −13.5°)
- → MC_fused_CO2 (5.0 [−3.5])
- → **TS_RE_fused_CO2** (24.1 [25.6]; local 19.1 [29.1]; IRC both directions, cis retained)
- → P2·RhCl(CO)2 (−14.7) → P2 + ½ dimer

Overall barrier: 50.8 **[43.0]**.

**Other P2 variants**
- CO‑dissociative fused OC (TS_OC_fused 50.7 [47.7]) followed by CO uptake and TS_RE_fused_CO2: overall 50.7 [47.7].
- Fully CO‑free (TS_RE_fused 43.6 [47.6]): overall 50.7 [47.7].

**Lowest P2 overall barrier** = 41.2 at M06 (route a) and 43.0 at B3LYP (route b). Therefore **ΔΔG‡ (P2 − P1) = 41.16 − 39.26 = +1.9 kcal/mol at M06, and 43.02 − 38.88 = +4.1 kcal/mol at B3LYP.**

**Stereochemistry.** Every P2‑forming structure keeps the junction H atoms cis: P2_c1 −2.5°, TS_RE_fused_CO2 −5.4°, MC_fused_CO2 −38.3° (five‑ring puckering), and IRC endpoints −4.9° and +1.2°. The C2/C6 sense signs match in pairs, so the enantiomer series stays consistent along each route (the mirror image is allowed).

**Atom mapping.** P1_c4 has the bonds C1–C7, C2=C3 and C6H2; P2_c1 has the bonds C1–C7 and C2–C6 (`outputs/stereo_check.json`).

### 3.3 Initiation alternatives and ligand exchange

| Comparison | M06 | B3LYP |
|---|---|---|
| Fused (C2–C6) − bridged (C1–C7) OC TS, both RhCl(CO) | +10.0 | +8.8 |
| CO‑retaining − CO‑free bridged OC TS | +14.0 | +11.2 |
| CO loss A2_allprox → A1_bispi + CO (0.0085 M) | +6.8 | +8.5 |
| CO uptake MC_br_eta3 + CO → MC_bridged_CO2 | −12.9 | −19.5 |
| CO uptake effect on fused C1–C7 RE TS (RhCl(CO) − RhCl(CO)2) | +19.5 | +22.0 |
| LLHT TS (C3–H → C6) vs R | 67.0 | 65.1 |
| Allylic C3–H oxidative-addition intermediate vs R | 37.7 | 32.2 |

Supporting scans:
- The LLHT scan from A1_prox rises monotonically to 46.6 kcal/mol (E) without a maximum (`outputs/g16logs/SCAN_LLHT_A1.log`).
- The C2–C6 RE scan from MC_bridged_CO2 rises above 56 kcal/mol (E) (`outputs/g16logs/SCAN_REbrCO2_C2C6_partial.log`).

Interpretation:
- Oxidative cyclization needs both π bonds (C1=C2 and the C6=C7 allene bond) on a 14‑e RhCl(CO) fragment. Ligand exchange (CO → second alkene) is therefore a prerequisite, and the low CO concentration makes it cheap.
- The Rh(III) metallacycles are stabilised by re‑binding CO. This accelerates C1–C7 reductive elimination in the fused manifold, but it traps the bridged manifold in MC_bridged_CO2. That trap raises the span of the bridged C2–C6 RE route to P2 at both levels, and it is the main reason P2 is less favourable than P1.

## 4. Validation summary

**Frequencies.** All minima have 0 imaginary frequencies. All TSs used have exactly 1 imaginary frequency with the expected displacement (C1/C7 for OC; H13 for C–H RE; C2/C6 for C2–C6 RE). Details are in the `evidence` validation fields of results.json.
- MC_br_ircend initially had a −43 cm⁻¹ mode; it was re‑optimized with CalcFC to MC_br_ircend2 (0 imaginary frequencies).
- TS_RE_av was discarded because its imaginary mode is a methyl rotation.
- TS_fOCbr_A1 was discarded because its imaginary mode is an H16 motion.

**IRCs.**
- IRC_OCbr plus IRC_OCbr_rev: A1_bispi ↔ bridged η³‑allyl rhodacycle.
- IRC_CHRE_bridged plus IRC_CHRE_rev: H–Rh allyl ↔ P1 σ‑CH complex.
- IRC_RE_bridged: bridged MC ↔ P2.
- IRC_RE_fused, IRC_RE_fused_CO2, IRC_OC_fused: all traced in both directions.
- IRC_OC_fused_CO2 and IRC_fOCbr_A2 are forward‑only or partial (corrector failures).

## 5. Unresolved points and limitations

- The β‑H elimination TS was not located. A relaxed scan bounds it at about +19 kcal/mol (E) above MC_bridged, which is below TS_OCbr.
- The allylic C–H oxidative-addition TS did not converge.
- The two levels disagree on the lowest P2 route. ΔΔG‡ = 1.9 kcal/mol at M06 is within typical DFT error; the qualitative preference for P1 holds at both levels.
- Absolute barriers of about 39 kcal/mol are high. Likely contributors are the 1 M dimer reference, the limited conformer sampling of Rh species, and the functional.
- Product complexes (−17 to −19) were not treated as resting states. Doing so would raise both spans equally.
- Dinuclear pathways and solvent‑bound species were not explored.

## 6. Files

**Results and analysis outputs**
- `report/results.json` — structured results.
- `outputs/energy_table_v2.json` — energies, route analysis and spans.
- `outputs/goodvibes_final.json` and `outputs/goodvibes_final.dat` — thermochemistry.
- `outputs/stereo_check*.json` — mapping and stereochemistry checks.

**Geometries**
- `outputs/final_geoms/*.xyz` — final geometries.
- `outputs/irc_geoms/*.xyz` — IRC endpoints.
- `outputs/scan_geoms/` — scan geometries.

**Gaussian inputs and logs**
- Inputs: `code/g16/`, `code/sp/m06tz/`.
- Logs: `outputs/g16logs/`, `outputs/splogs/m06tz/`.

**Analysis scripts** (run as managed jobs)
- `code/g16_parse.py`, `code/g16_path.py`, `code/energy_table.py`, `code/stereo_check.py`, `code/make_results.py`.
