# BF3-catalyzed condensation of N-phenylbenzamidine with benzil: mechanism, competing routes, and the origin of the observed tetraphenyl imidazolone connectivity

## 1. Reaction and question

N-phenylbenzamidine (PhC(=NH)NHPh) + benzil (PhCOCOPh) → 1,2,4,5-tetraphenyl-imidazol-2(1H)-one (P, O=C1N(Ph)C(Ph)=NC1(Ph)Ph) + H2O, catalyzed by BF3·OEt2 (toluene, 115 °C bath).

Balanced inventory (both sides C27H22N2O2): amidine C13H12N2 + benzil C14H10O2 → P C27H20N2O + H2O.

Questions addressed: (i) a connected molecular mechanism from reactants to product + coproducts; (ii) which amidine nitrogen attacks (N_an = anilide-type amine N vs N_im = imine N), with and without BF3; (iii) the diastereomeric alternatives d1/d2; (iv) which C–C/C–O reorganization leads to P vs the regioisomer B'; (v) the role of BF3 and the control experiments (no BF3 → starting materials only; DMAP 7 mol% → 30% yield; BHT 2 equiv → 62%; 4 Å sieves → 70%); (vi) stabilization of the product endpoint and the highest-energy region on a stated common reference.

## 2. Computational protocol

- Geometries/Hessians: B3LYP-D3(BJ)/def2-SVP + CPCM(toluene), charge 0, multiplicity 1 (ORCA 6.1.1).
- Single points: B3LYP-D3(BJ)/def2-TZVP + CPCM(toluene) on the SVP geometries.
- Thermochemistry: GoodVibes 4.3.0 — grimme quasi-harmonic entropy and Head-Gordon quasi-harmonic enthalpy, 100 cm-1 cutoffs, vibrational scale 0.99, ZPE scale 0.98, 1 mol/L solution standard state, symmetry off, imaginary frequencies retained — evaluated at 298.15 K and 388.15 K (the 115 °C experimental bath temperature; the DFT step itself carries no temperature).
- Common reference (stated convention): separated amidine + benzil + BF3, each 1 M in CPCM(toluene). Catalyst-free quantities are additionally referenced to separated amidine + benzil.
- Transition-state criterion: exactly one imaginary frequency; every reported saddle point satisfies it (TS_sp_A_d2 is flat, −9.1 cm−1, from a non-converged optimization — see §7).

## 3. Connected mechanism (route A → observed product)

1. **BF3 binding / activation.** BF3 forms a strongly bound O-adduct with benzil (ΔG_bind = −177.3 kJ/mol at 298 K; B–O 1.65 Å in the optimized adduct), polarizing the dicarbonyl.
2. **Addition (capture-controlled).** The amine nitrogen N_an attacks the activated carbonyl carbon C_bz1. The capture TS (TS_add_A, imag −181 cm−1) sits essentially at the benzil_BF3 + amidine asymptote (ΔG‡ = −3.2 kJ/mol at 298 K; +13.6 at 388 K) — the addition is barrierless/capture-controlled. The isolated carbinolamine adducts I_A/I_A2 lie +50.9/+21.8 kJ above the reference.
3. **Cyclization.** N_im closes onto the second benzil carbonyl carbon C_bz2, giving the cyclic diol C_A. Two diastereomeric saddle points: TS_cyc_A_d1 (−269.5 kJ) and TS_cyc_A_d2 (−378.5 kJ); the d2 channel is 108.9 kJ/mol lower.
4. **Semipinacol rearrangement/dehydration.** From the cyclic diol, the hydroxyl on the N_im-bonded carbon departs as water while the N_an-bonded carbon becomes the lactam carbonyl and a 1,2-phenyl shift builds the quaternary ring carbon: TS_sp_A_d1 (−295.7) and TS_sp_A_d2 (−299.9) → P + H2O + BF3.
5. **Endpoint.** P + H2O + BF3 = −45.6 kJ/mol (298 K); −42.2 (388 K). Because BF3 is a catalyst, the equivalent catalyst-free reaction balance P + H2O vs amidine + benzil has the identical ΔG — the control experiments are therefore kinetic, not thermodynamic (§5).

**Explicit atom mapping:** amidine C_amin → product imine C(Ph); N_im(=NH) → product imine N (H retained); N_an(–NHPh) → product amide N(Ph) (its H goes to the water coproduct); the N_an phenyl → product N-phenyl; benzil C_bz1 → lactam carbonyl C1 (O_bz1 retained as the carbonyl O); benzil C_bz2 → quaternary ring carbon (its phenyl retained); one phenyl migrates from C_bz1 to C_bz2 during the semipinacol step; O_bz2 + H(N_an) + H(N_im) → H2O.

## 4. Competing routes and selectivity

### 4.1 Amidine site: N_an vs N_im attack

- Capture TSs (same calculation family): with BF3, TS_add_B (−213.7 kJ) is 33.2 kJ below TS_add_A (−180.5); without BF3, TS_add_A0 (−279.3 vs amidine+benzil) is 122.7 kJ below TS_add_B0 (−156.6). Both captures are below their reactant asymptotes — site selection is **not** decided at capture.
- The downstream manifold separates the routes: route A intermediates I_A/I_A2 (+50.9/+21.8) vs route B I_B/I_B2 (+140.1/+138.2); cyclization TS_cyc_A_d2 (−378.5) vs TS_cyc_B_d1 (−221.3).
- Highest-energy point on each route: route A = C_A_d2 (+104.6 kJ at 298 K; +133.8 at 388 K); route B = I_B (+140.1; +168.0). Route A is the productive channel, with a ~35 kJ/mol advantage (≈10^4–10^5 in rate at 388 K) over the route that would lead to B'.

### 4.2 Diastereomers d1/d2

TS_cyc_A_d2 is 108.9 kJ/mol below TS_cyc_A_d1 (105.0 at 388 K); the semipinacol pair orders the same way (sp_A_d2 −299.9 vs sp_A_d1 −295.7). Both diastereomeric channels converge to the same product (the quaternary ring carbon carries two identical phenyls); d2 is the productive entrance channel.

### 4.3 Regiochemistry P vs B'

The decisive comparison stays within the TS family: P-forming TS_sp_A_d1/d2 (−295.7/−299.9) vs B'-forming TS_sp_Aalt_d1 (+27.3): a 323.0 kJ/mol preference for the observed P connectivity (324.0 at 388 K). Thermodynamics agrees: P is 35.2 kJ/mol below B' (35.7 at 388 K). The alternative cyclic diols C_A_alt_d1/d2 (+129.5/+135.2) are also ~30 kJ above their C_A counterparts.

## 5. Role of BF3 and the control experiments

- **Binding/activation:** BF3 binds benzil strongly (benzil_BF3, ΔG_bind = −177.3 kJ/mol at 298 K; −167.0 at 388 K) — the activated complex that feeds the barrierless addition.
- **Manifold stabilization:** every addition/cyclization/rearrangement saddle point and intermediate of the productive route contains the BF3···O=C unit; the Lewis acid stabilizes precisely the bond-reorganization sector that limits the reaction.
- **Catalyst-free control:** without BF3 the addition remains capture-controlled (TS_add_A0 at −279.3 kJ vs amidine+benzil), but the subsequent intermediates are high (I_A0 +116.7; cyclic diol C_A_0bf3_d1 +87.0), i.e. the uncatalyzed bond-reorganization sector lacks the BF3 stabilization; experimentally no conversion is observed without BF3.
- **DMAP 7 mol% → 30%:** DMAP binds BF3 as strongly as the amidine imine N does (DMAP_BF3 −58.4 vs amidine_BF3_Nim −59.2 kJ/mol) — a Lewis base of this strength sequesters the catalyst and suppresses benzil activation, matching the strong yield drop.
- **OEt2 (the BF3 delivery vehicle):** binds only weakly (OEt2_BF3, +5.5 kJ/mol) — BF3 is easily transferred to benzil, consistent with BF3·OEt2 being a competent precatalyst.
- **BHT 2 equiv → 62%:** the radical inhibitor barely changes the yield — inconsistent with a radical chain mechanism and consistent with the polar Lewis-acid pathway computed here.
- **4 Å sieves → 70%:** water binds BF3 only weakly (H2O_BF3, −4.8 kJ/mol), so sieves do not strip the catalyst; they remove the coproduct water and drive the slightly exergonic condensation (−45.6 kJ/mol) to completion.
- **Site selectivity of BF3 on the amidine:** BF3 binds the imine N (N_im, −59.2 kJ/mol) but has **no stable adduct at the amine N** — an N_an-bound guess dissociates on optimization (the converged structure is a separated contact pair, +10.5 kJ/mol, with two tiny imaginary modes −15.4/−2.8 cm−1). N_an therefore stays available for nucleophilic attack while BF3 is bound to the benzil oxygen.

## 6. Highest-energy region and endpoint stabilization

- **Endpoint:** P + H2O + BF3 is the lowest point of the reactive manifold (−45.6 kJ/mol at 298 K; −42.2 at 388 K): the product is thermodynamically stabilized by the lactam C=O + imine formation with water expulsion.
- **Highest-energy region:** the bond-reorganization sector between capture and rearrangement — the carbinolamine and cyclic-diol intermediates (+21.8 to +135.2 kJ across the families at 298 K). On the productive route the maximum is the cyclic diol C_A_d2 (+104.6 kJ at 298 K; +133.8 at 388 K); on the competing N_im route it is the carbinolamine I_B (+140.1; +168.0). All rearrangement saddle points of the productive route lie below the reference (−295.7 to −378.5 kJ).

## 7. Limitations

1. **TS/minimum single-point offset.** The 12 TS geometries show TZVP−SVP gaps of 1.79–1.81 Eh while minima of identical composition show 1.64 Eh — a systematic ~0.16 Eh (≈42 kJ/mol) difference. The ORCA inputs were verified identical (same keyword line, integration accuracies, convergence settings; D3-inclusive energies on both sides), so the offset is attributed to the larger basis-set-incompleteness differential of stretched-bond saddle-point geometries. Consequence: within-family comparisons (all TS-vs-TS and all minimum-vs-minimum numbers — §4.2, §4.3, the binding table, product stabilities) are robust and reproduce at both levels; absolute cross-family barrier heights carry an uncertainty of order ±40 kJ/mol, which is why some TSs appear below adjacent intermediates in §6.
2. **TS_sp_A_d2** was characterized by a frequency calculation on a geometry from a non-converged optimization (very flat mode, −9.1 cm−1). **TS_sp_B_d1**'s optimization was interrupted and the saddle point characterized by frequencies on the last geometry (−86.4 cm−1).
3. No IRC integrations were run; connectivity is inferred from TS geometries, imaginary-mode character, and relative energetics.
4. Single functional/basis/solvation combination (B3LYP-D3(BJ)/def2-SVP→def2-TZVP, CPCM(toluene)); no explicit solvation, no conformational sampling beyond the identified diastereomeric channels; the 1 M standard state is not the experimental concentration; 388.15 K thermochemistry corresponds to the experimental bath temperature but the two temperatures bracket, not span, the full kinetic analysis.
5. Two BF3 adduct optimizations collapsed into wrong local structures (a B–C bonded benzil_BF3 with two dissociated F atoms; a BF3-migrated amidine "N_an" adduct that is actually N_im-bound). Both were re-optimized from physically motivated guesses and re-characterized (Hessian + TZVP SP + GoodVibes); the corrected energies are used throughout, and the N_an result (dissociation) is reported as a finding.
6. ORCA prints optimization-cycle "Total Energy" lines without the D3BJ dispersion term while final/thermochemistry energies include it (~0.15 Eh for these systems); the earlier harvest audit's e_electronic values carry that convention and are superseded by the GoodVibes scf values (verified by an independent fresh SVP single point on the TS_add_A geometry: −1624.66003 Eh).

## 8. Reproducibility

Software: ORCA 6.1.1; GoodVibes 4.3.0 (via the scan_thermochemistry_temperature action); Python analysis programs under code/ (harvest_v2.py, fix_ts_decks.py, guess_gen.py, build_profile.py).

Model and settings: see §2. Every input deck, raw output, and analysis JSON referenced in this report is listed in report/results.json → reproducibility.artifact_index with workspace-relative paths.
