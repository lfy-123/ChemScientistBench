# Case 10: PEt3-promoted alkyne–diester cyclization with 4-fluorophenol

## Scope and evidence boundary

This report distinguishes (i) atom-mapped, balanced reaction connectivity, (ii) optimized molecular minima, (iii) constrained-profile evidence for two cyclization branches, and (iv) complete catalytic mechanism. The calculations support (i)–(iii), but not a fully connected catalytic cycle. **No transition-state structure or common-reference activation free energy has been validated.** Consequently, no elementary step is assigned as rate determining and no barrierless step is claimed.

The supplied experimental conditions are 0.1 mmol substrate, 0.1 mmol 4-fluorophenol, 20 mol% PEt3, 1 mL fluorobenzene, 383.15 K and 12 h. These observations are kept separate from the new calculations below.

## Atom mapping and balanced net reaction

The corrected atom-map analysis is `EV_ID` (native identity output `outputs/execution_jobs/job_e5c9060d16b4408ebbd1003fdbc8e33c/outputs/identity_summary_corrected_v4.json`). It gives

\[
\mathrm{C_{25}H_{25}NO_6 + C_6H_5FO \rightarrow C_{29}H_{24}FNO_6 + C_2H_6O},
\]

with PEt3 unchanged. Each noncatalyst side has formula total C31H30FNO7. The new sigma bonds are substrate C18–C4 (the five-membered ring) and substrate C17–phenol O1 (aryl ether). The cleaved bonds are substrate C4–O3 and phenol O1–H. Substrate C4=O5 becomes the product ketone; substrate C28/C29/O30/C31/C32 remains the ethyl ester. Substrate C1/C2/O3 and the phenolic hydrogen form ethanol. Product C17 corresponds to substrate C17 and product C26 to substrate C18.

## Molecular models and software

* Identity and Lewis-structure construction: RDKit 2025.09.5, ETKDG/MMFF seeds. These are connectivity hypotheses, not proof of mechanism.
* Exploration: xTB 6.7.1, GFN2-xTB, singlet states with explicitly assigned total charges. Native scans used 100 optimization cycles and a constrained C18–C4 distance from 3.6 to 1.5 Å (11 optimized points).
* Solvent exploration: native `--cosmo 5.42`, a numerical-dielectric COSMO calculation. The native log labels this `Solvation model: COSMO`, `Dielectric constant 5.4200`, and prints a nonzero `Gsolv`. It is **not** a specifically parameterized fluorobenzene model. Its printed solvent density, solvent mass and 298.15 K solvent-model settings are not the experimental thermal conditions. GoodVibes thermal contributions were separately evaluated at 383.15 K. GoodVibes's xTB parser labels the logs `gas phase`; that parser label does not erase the explicit native COSMO contribution.
* DFT sensitivity: ORCA 6.1.1, B3LYP/def2-SVP/D3BJ/CPCM(fluorobenzene), and r2SCAN-3c/CPCM(fluorobenzene). Optimizations used the recorded Loose or Tight thresholds. CPCM(fluorobenzene) is a parameterization distinct from the numerical-epsilon xTB approximation.
* Thermal analysis: GoodVibes 4.3.0 at 383.15 K, unscaled frequencies/ZPE, Head–Gordon quasi-harmonic enthalpy and Truhlar quasi-harmonic entropy with 100 cm−1 cutoffs, no extra symmetry correction. Absolute G values therefore include approximate single-minimum rigid-rotor/harmonic contributions with low-frequency treatment; they are not conformer-ensemble or explicit-solvent free energies.
* Path searches: pysisyphus 1.0.0/RS-P-RFO and xTB Hessians. Process success alone was never treated as TS validation.

## Neutral association reference and its geometry

The selected initial state is a neutral 1:1 substrate–PEt3 noncovalent association, with separate 4-fluorophenol. Candidate association geometries were generated near nitroaryl, cinnamyl and alkyne-edge regions and relaxed with GFN2-xTB; some crude seeds had short contacts and were not used as evidence. The selected nitroaryl-associated conformer is the lowest among the limited candidates retained, **not an exhaustively demonstrated global minimum**.

The primary optimized structure is `S_ASSOC_XTB` (`outputs/execution_jobs/job_a595d7e7ea9b41e1b4c603e9ed16603b/xtbopt.xyz`). GFN2-xTB/ddCOSMO tight optimization and the subsequent numerical Hessian completed normally. The Hessian has no significant imaginary modes; lowest retained vibrations are 10.41, 14.72, 16.60, 20.47, 26.10 and 28.83 cm−1. The earlier gas-phase minimum also had only ~0.02i cm−1 numerical artifacts.

At the ddCOSMO geometry:

| distance | Å |
|---|---:|
| P–C17 | 5.3218 |
| P–C18 | 4.3591 |
| P–C16 | 6.5825 |
| C17–C18 | 1.2053 |
| C18–C4 | 3.5366 |
| P–substrate C22 | 3.3382 |
| P–substrate C21 | 3.3642 |

Thus the selected association has phosphine close to the nitroaryl ring and far from covalent P–C17 bond formation. C17–C18 remains a short alkyne bond and C18–C4 is not yet formed. This is a physically reasonable neutral association reference, but a different low-energy association/conformer could change its entropy and the net free energy by several kcal mol−1.

## Proposed activation sequence: supported connectivity versus unproven cycle

The atom-mapped phosphine-assisted working hypothesis is

1. **I1:** PEt3 P attacks substrate C17, producing a P+–C17/C18− vinyl-phosphonium zwitterion and a C17=C18 double bond.
2. **I2:** C18 bonds to ester carbon C4, closing the ring and converting C4=O5 into tetrahedral C4–O5−.
3. **I3+ + EtO−:** C4–O3 cleavage restores the ketone and expels substrate-derived ethoxide, leaving vinyl phosphonium I3+.
4. **Proton/phenoxide exchange:** ArOH + EtO− → ArO− + EtOH balances the hydrogen and ethanol coproduct.
5. **I4:** phenoxide O1 bonds to C17, giving the zwitterionic enolate/phosphonium structure.
6. **Release:** proton transfer to C18 and P–C17 cleavage gives product and regenerated PEt3.

I1, I2, I3+ and I4 are in `S_I1`, `S_I2`, `S_I3`, `S_I4`. GFN2 optimizations and frequency analyses found no significant imaginary modes for I1, I2, I4 or I3+; I1/I2/I4 show only ~0.02i cm−1 projection artifacts. I2 is 2.624 kcal mol−1 below I1 electronically at gas-phase GFN2-xTB. These stationary structures show that the Lewis assignments are geometrically feasible, **not that consecutive steps are connected by TSs**. Proton-transfer ordering in steps 4 and 6 and catalyst release remain hypotheses.

The direct alternative activates the alkyne with phenol first: D1 is an oxonium/vinyl-carbanion, D2 its cyclic alkoxide; ethanol formation and product release would then be required. D1 and D2 are distinct, atom-mapped alternatives, not catalyst-bound structures. Their optimized energies and local profiles do not rank full pathways.

## Cyclization branch profiles

The first comparisons were gas-phase GFN2-xTB constrained relaxed **electronic-energy** profiles. Relative to each branch's first constrained point, the phosphine-assisted C18–C4 contraction rose monotonically by 40.892 kcal mol−1 at its last (most constrained) point; direct phenol-first contraction rose by 48.349 kcal mol−1. These were local scans with different component inventories, not a common-reference kinetic comparison or TS barriers.

Repeating both with the same GFN2-xTB/ddCOSMO(5.42) Hamiltonian substantially changed the assisted branch:

| quantity (relative to first scan point) | PEt3-assisted | direct phenol-first |
|---|---:|---:|
| maximum profile electronic-energy rise / kcal mol−1 | 1.719 | 48.250 |
| final minus first / kcal mol−1 | −11.889 | +48.250 |
| maximum point | C18–C4 = 2.551 Å | C18–C4 = 1.520 Å |

Assisted ddCOSMO relative energies at 3.599, 3.390, 3.182, 2.971, 2.761, 2.551, 2.339, 2.127, 1.915, 1.705 and 1.507 Å were 0.000, −0.097, 0.840, −0.538, 0.451, 1.719, −0.070, −1.989, −6.196, −11.649 and −11.889 kcal mol−1. Direct values were 0.000, −2.302, −1.958, −0.503, 2.206, 6.371, 10.684, 17.349, 25.651, 35.194 and 48.250 kcal mol−1. This is useful evidence for strong **method and solvation-model sensitivity** of the assisted coordinate. It is not a barrierless assignment: constraints, relaxation/hysteresis, unequal branch inventories and missing TS/free-energy references preclude that conclusion.

The small 1.719 kcal mol−1 maximum is a constrained electronic-energy feature only, and must not be quoted as an activation barrier. The much larger gas-assisted terminal rise further demonstrates why the gas scan cannot be interpreted as the catalytic free-energy surface.

## Transition-state and connectivity checks

All investigated TS candidates were rejected:

* PEt3-addition candidate: no meaningful imaginary reaction mode; IRC failed.
* Initial assisted-cyclization candidate reoptimized to a stationary structure with no significant imaginary frequency.
* Direct-cyclization candidate: only ~0.02i cm−1 numerical modes.
* Nucleophile-addition candidate: no significant imaginary mode; IRC rejected the imaginary-mode criterion.
* Bond-directed RS-P-RFO searches (`EV_TS_ASSIST`, `EV_TS_DIRECT`) exhausted 120 cycles without force convergence. The assisted final structure had five imaginary frequencies (−383.62, −194.62, −160.27, −74.45, −48.56 cm−1); direct had seven (−117.89, −81.88, −57.78, −24.33, −21.98, −20.82, −10.84 cm−1). Neither is a converged first-order saddle or a validated connection.

Accordingly, PEt3 addition, cyclization, phenoxide addition and PEt3 release have no validated TS barriers here. The profiles indicate that contraction and medium choice strongly affect local strain, but **the main kinetic difficulty cannot be localized to a specific elementary step from the available evidence**.

## Thermodynamic conventions and arithmetic

The required initial inventory is one associated `substrate·PEt3` plus separate phenol. The final inventory is **separated** product + regenerated PEt3 + ethanol. For each independently treated ideal-gas component,

\[
G^{1\mathrm{atm}} = G^{1M}+RT\ln(RTc^\circ/P^\circ),
\]

with \(R=0.0820573661\) L atm mol−1 K−1, \(c^\circ=1\) mol L−1 and \(P^\circ=1\) atm. At 383.15 K the per-component shift is **2.625366 kcal mol−1**. Association has \(\Delta n=-1\), so its 1 atm ΔG is the 1M value plus 2.625366. Net conversion from association has \(\Delta n=+1\), so its 1 atm ΔG is the 1M value minus 2.625366. Electronic energy and enthalpy do not receive this translational-standard-state shift. The numerical COSMO energy itself uses its own built-in solvation convention; GoodVibes separately changes the thermal concentration/pressure contribution. This mixed treatment is a model limitation, not a claim of a rigorously unique experimental standard state.

All species in the primary table are fully optimized GFN2-xTB/ddCOSMO(5.42) structures with matching numerical Hessians and **no imaginary frequencies**. The substrate's first tight Hessian had a −18.21 cm−1 artifact, so it was reoptimized with `--ohess verytight`; the replacement has no imaginary modes and lowest vibrations 12.21, 14.96 and 16.60 cm−1. It is the structure used below.

### Primary GFN2-xTB/ddCOSMO values at 383.15 K

Hartree units; E is the SCF+COSMO total energy, H is Head–Gordon QH enthalpy, G is quasi-harmonic Gibbs energy at the indicated thermal standard state.

| species | E | H | G (1M) | G (1 atm) |
|---|---:|---:|---:|---:|
| association | −116.507872990 | −115.814091887 | −115.986501293 | −115.990685080 |
| substrate | −93.487267588 | −93.004452419 | −93.137251822 | −93.141435609 |
| PEt3 | −23.009685146 | −22.798239615 | −22.860305035 | −22.864488822 |
| phenol | −24.189871130 | −24.085405389 | −24.134568000 | −24.138751787 |
| product | −106.314795409 | −105.812644760 | −105.950795322 | −105.954979109 |
| ethanol | −11.398560588 | −11.313153268 | −11.351075393 | −11.355259179 |

Association differences use \(X_\mathrm{assoc}-X_\mathrm{substrate}-X_\mathrm{PEt3}\). Net differences use \(X_\mathrm{product}+X_\mathrm{PEt3}+X_\mathrm{ethanol}-X_\mathrm{assoc}-X_\mathrm{phenol}\).

| quantity | 1M / kcal mol−1 | 1 atm / kcal mol−1 |
|---|---:|---:|
| association ΔE | −6.853 | −6.853 |
| association ΔH_QH | −7.154 | −7.154 |
| association ΔG_QH | **+6.937** | **+9.563** |
| net ΔE | −15.874 | −15.874 |
| net ΔH_QH | −15.399 | −15.399 |
| net ΔG_QH | **−25.795** | **−28.420** |

As a check, the separated-substrate net value \(\Delta G^\circ(P+EtOH-S-ArOH)\) is −18.857 kcal mol−1 at 1M, and −18.857 − 6.937 = −25.795 kcal mol−1. The associated reference therefore makes the net conversion more favorable than the same separated-substrate convention by 6.937 kcal mol−1. This is the thermodynamic direction within the declared model, **not a yield prediction**.

A consistent gas-phase GFN2-xTB sensitivity set (same GoodVibes treatment) gives association ΔG(1M) = +6.298 and net ΔG(1M) = −24.134 kcal mol−1. The negative net direction is retained, while its magnitude shifts by 1.661 kcal mol−1.

## Electronic-method sensitivity

The following are **electronic-energy only** comparisons, not replacements for the primary frequency-validated GFN2/ddCOSMO thermochemistry. Association geometries converged at B3LYP (Loose) and r2SCAN-3c (Loose). Conformers and geometry levels differ. The subsequently recovered B3LYP analytic Hessian (`job_3338ee38d4aa475fbd9ee568aad560aa`) terminated normally on the exact converged association geometry, but contains two small imaginary modes at −16.75 and −7.85 cm−1 followed by real modes at 9.07, 15.51 and 18.13 cm−1. These occur among the soft modes of the association; without further reoptimization/mode analysis they are not proven to be mere numerical noise. Thus the B3LYP structure is not a rigorously validated zero-imaginary minimum, although the completed Hessian rules out the severe multi-imaginary character of the earlier rejected structure. The matching r2SCAN-3c numerical Hessian (`job_c52beb678eb64bb2aedb29c82b9b893a`) also completed normally on its exact converged association geometry, but gives ten imaginary modes: −189.78, −136.95, −112.86, −74.18, −54.49, −39.83, −25.81, −22.13, −16.07 and −10.53 cm−1. It is therefore a **nonminimum**, not a validated r2SCAN minimum. These Hessians reveal substantial low-frequency/conformational flatness and optimization-threshold sensitivity; neither DFT association is promoted to a free-energy reference.

| model | association ΔE | net ΔE from association | net ΔE from separated substrate |
|---|---:|---:|---:|
| B3LYP/def2-SVP/D3BJ/CPCM(fluorobenzene) | −6.237 | −15.741 | −21.978 |
| r2SCAN-3c/CPCM(fluorobenzene) | −3.937 | −21.477 | −25.414 |

All values are kcal mol−1. These electronic differences are all favorable toward product, but they do not establish net Gibbs energies at the DFT levels. A previously obtained B3LYP association had 13 imaginary modes and was excluded as a minimum reference. The converged Loose B3LYP continuation is distinct from that nonminimum.

## Limitations and unresolved findings

1. The complete catalytic mechanism is not validated. No sequence is connected by IRC or equivalent endpoint evidence.
2. No validated TS, activation free energy, common-reference branch ranking, rate-determining step or barrierless elementary step is established.
3. The ddCOSMO epsilon value approximates fluorobenzene's dielectric response only; the native solvent model is not parameterized fluorobenzene, and its own printed solvent-state defaults are not the reaction conditions.
4. The selected association is a limited-conformer minimum. Conformer-ensemble entropy, explicit solvent, counterion pairing and proton shuttling are not included.
5. Quasi-harmonic low-frequency corrections are model dependent, especially for the 10–30 cm−1 association modes. A few kcal mol−1 uncertainty should be expected; this does not change the qualitative net direction in the tested GFN2 models.
6. DFT electronic sensitivity is not DFT free-energy endpoint evidence. Both association Hessians completed: B3LYP has two small unresolved imaginary modes (−16.75 and −7.85 cm−1), while r2SCAN has ten (down to −189.78 cm−1) and is explicitly rejected as a minimum. Earlier nonminimum and failed/unconverged calculations were not promoted to validated endpoints.
7. Direct and assisted profiles have different components and activation states; their absolute profile energies are not directly comparable. Only local, within-profile trends are meaningful.
8. The calculations do not assign a configuration at the product's quaternary stereocenter; the supplied data specify none. The E-cinnamyl connectivity is retained.

## Retained evidence map

Machine-readable evidence records, settings, geometry paths, metric values and job/output provenance are in `report/results.json`. In particular:

* `EV_ID`: corrected atom mapping and balance.
* `EV_ROUTE`: mapped Lewis-connectivity models.
* `EV_ASSOC_OPT`, `EV_ASSOC_FREQ`, `EV_ASSOC_GV`: association optimization, Hessian and thermochemistry.
* `EV_ENDPOINT_FREQS`, `EV_ENDPOINT_GV`: matching endpoint Hessians and 1M/1 atm GoodVibes results.
* `EV_THERMO`: final arithmetic and association-geometry analysis (`outputs/execution_jobs/job_5e9ff0e270174ac6829594272262c838/outputs/final_thermo_analysis_v3.json`).
* `EV_GAS_SCANS`, `EV_SOLVENT_SCANS`: local profile evidence.
* `EV_TS_ASSIST`, `EV_TS_DIRECT`: unconverged, multi-imaginary TS-search outputs retained as negative evidence.
* `EV_DFT_B3`, `EV_DFT_R2`: endpoint DFT geometry/energy sensitivity. `EV_DFT_B3_FREQ` and `EV_DFT_R2_FREQ` are the recovered complete association Hessians; the former has two small unresolved imaginary modes and the latter is a ten-imaginary nonminimum. Failed and imaginary-mode association attempts remain described rather than hidden.

The main conclusion is therefore deliberately bounded: a balanced PEt3-assisted route is atom-mapped and its proposed intermediates are computationally reasonable minima; ddCOSMO strongly stabilizes assisted ring closure relative to the corresponding gas profile; direct activation remains locally high-energy in the tested scans; and the required association-referenced net transformation is exergonic by **−25.795 kcal mol−1 (1M)** or **−28.420 kcal mol−1 (1 atm)** at 383.15 K within the primary quasi-harmonic GFN2-xTB/ddCOSMO model. None of these observations establishes a complete catalytic cycle or a kinetic rate law.
