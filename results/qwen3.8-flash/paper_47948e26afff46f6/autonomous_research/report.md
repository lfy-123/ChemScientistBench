# case_13 — N–C vs O–C local bond-formation competition, quinoxalin-2(1H)-one + methyl 2-diazo-2-phenylacetate (467 nm, CH2Cl2, rt, no photocatalyst)

## 1. Answer

**The local bond-formation competition favors the N-connected candidate P_N.**

Decision metric (explicit subtraction order: ΔΔG‡ = barrier_O − barrier_N, same common reference family, WB97X-D3BJ/def2-SVP/SMD(CH2Cl2), 298.15 K Gibbs):

| comparison | ΔΔG‡ (O − N), kcal/mol |
|---|---|
| first X–C **capture** contact (RC→ylide entrance) | **−1.96** (≈0.26 kcal encounter offset; both entrances within a few kcal, marginally easier for O, i.e. essentially degenerate/reversible) |
| **product-forming commitment** (delivery of the H to C* while the X–C bond is retained) | **+31.4** (O channel far higher → flux commits through N) |

Supporting computed quantities: the aza-ylide (N-bonded) is **10.0 kcal/mol G** below the oxo-ylide (O-bonded) (E: −10.3 SVP, −9.8 TZVP); the N-connected candidate product **P_N is 9.16 kcal/mol G below P_O**; the overall N-channel reaction from the common precursor (LA + singlet carbene) is **−63.8 kcal/mol G**. Triplet N-capture corridor rises +16.3 kcal/mol E without reaching a bonded minimum, and the carbene is a computed singlet ground state (EST(S−T) = −1.4 kcal/mol), so the singlet surface is the correct local arena.

This is a **local** statement (see §7): it does not model upstream diazo photolysis/N2 loss, spin-conversion networks, or populations/yield.

## 2. Model system: composition, proton placement, electronic state

- **Common precursor (reactive state)** = the *lactam N–H tautomer* of quinoxalin-2(1H)-one (**LA**, C8H6N2O, charge 0, multiplicity 1; SMILES `O=c1cnc2ccccc2[nH]1`) + the *bent closed-shell singlet carbene* (**CB_S**, C9H8O2C after formal N2 loss from B; charge 0, multiplicity 1; SMILES `COC(=O)[C]c1ccccc1`).
  - Proton placement: LA vs lactim LE, ΔG = (−492.94642853) − (−492.95835528) = **+0.01192675 Eh = +7.48 kcal/mol** → lactam (N–H) is the tautomer present; the H available for transfer sits on N1.
  - Electronic state: singlet bent CB_S E = −497.954981436938 (re-opt of the bent triplet geometry as restricted singlet, 0 imaginary freqs); triplet CB_T E = −497.952757690221. EST = −0.00222375 Eh = **−1.40 kcal/mol** (singlet ground state). The optimized linear singlet is a −201 cm⁻¹ bending saddle — the reactive singlet is bent.
- **Two matched encounter complexes** on that one precursor (36 atoms each, C14H12N2O3, charge 0, mult 1): **RC_N** — C* on the N1 p-lone-pair axis (N1⋯C* 3.61 Å), and **RC_O** — C* on the lactam carbonyl O1 π-lone-pair axis (O1⋯C* 3.40 Å). G offset: RC_O − RC_N = **+0.26 kcal/mol**; they are an almost perfectly matched common reference for the N vs O channels.
- Atom bookkeeping for all 36-atom complexes (0-based XYZ rows; ORCA indices): LA heavy 0–16 in mapped-SMILES order (O1 = 0, N1 = 10, H-on-N1 = 16), carbene appended 17–35 (C* = 21, ester single-bond O = 20).
- Channel species: **YL_N** (aza-ylide; N1–C* 1.44 Å covalent, H transferred to ester O20), **YL_O** (oxo-ylide; O1–C* 1.42 Å, H still on N1), candidate products **P_N**, **P_O** (connectivities as supplied in `data/molecules.json` — treated only as candidates).

## 3. Methods and workflow (all calculations are managed ORCA 6.1.1 native jobs; all parsing/bookkeeping is a managed analysis job)

- **Level:** `! WB97X-D3BJ def2-SVP TightSCF` + `Opt Freq` (minima), constrained relaxed scans `%geom Scan B i j = ... end`, `%cpcm smd true SMDsolvent "dichloromethane" end`, 298.15 K quasi-RRHO (cut-off 1 cm⁻¹), 1 atm; 1 Eh = 627.509 kcal/mol. Basis check: `def2-TZVP` single points on the SVP geometries of the 8 key matched states.
- **Stationary-point validation:** minima = 0 imaginary frequencies + bond/geometry assignment; TS regions = relaxed-scan ridges characterized by single-point frequency analysis (the initial unconstrained `OptTS` attempts left 6–10 imaginary frequencies — kept in `outputs/decks`/failed job dirs, replaced methodologically by scan ridges, which upper-bound the true barriers along the chosen coordinate). IRCs were not computed (listed in unresolved).
- **Job sequence (submission receipts in each `outputs/execution_jobs/<job>/request.json`):**
  1. *Stage 0 (managed RDKit/NumPy)*: structure/encounter construction — jobs `job_c51fd59c…`, `job_4ae77760…`/`job_5cbbd91a…` (geoms), `job_2a0e5577…` + `job_9b8aee0b…` (ORCA decks + scan anchors).
  2. *Stage 1 (16 Opt+Freq native jobs)*: LA, LE, B, CB_S(lin), CB_T, RC_N, RC_O, RC_Oe, YL_N, YL_O, P_N, P_O + 4 TS guesses (`outputs/decks/OPT_*.inp`; stdout logs of successes referenced in `results.json` ev_stage1_optfreq; final geometries consolidated in `outputs/final_geoms/`).
  3. *Stage 2 scans*: SC1 N-capture (3.60→1.60 Å, 9 pts), SC2 O-capture (3.40→2.95, 3 pts, ended in an ORCA PROPERTIES error — partial), SC3 O-ylide N1–H migration (8 pts), SC4 3-center N–H insertion release (6 pts), SC5 triplet N-capture (6 pts), CBS_fixed singlet re-opt (`outputs/decks2/`).
  4. *Stage 3*: SC2b O-capture continuation (2.95→1.60, 6 pts), SC6 aza-ylide O20-H→N1 return (8 pts), SC8 aza-ylide O20-H→C* forward (8 pts); frequency single points at ridges SC1-p7, SC2-p2/p3(SC2b), SC3-p3, SC4-p4, SC6-p4(=YL_N freq), SC8-p6 (`outputs/decks3/`, `outputs/decks4/`).
  5. *Stage 4*: 8 def2-TZVP single points (`outputs/decks5/`).
  6. *Bookkeeping*: managed analysis `code/06_parse_scans.py`, `code/08_finalize.py`, `code/10_metrics_final.py` → **`outputs/energy_table.json`** (job `job_81a6226577914f94b8aecf8925d95064`): raw Eh/H/G, imaginary-frequency lists, per-frame scan tables and every subtraction below, so each published number traces to one auditable computation.

## 4. N–C channel (singlet), with arithmetic

**Entrance (capture).** From RC_N (E −991.02818775, G −990.79358398), scan SC1: ridge at N1–C* 2.10 Å, single imag −286.68 cm⁻¹, E −991.02021015, G −990.78323031.
- ΔG‡_cap(N) = (−990.78323031 − (−990.79358398)) × 627.509 = 0.01035367 × 627.509 = **+6.50 kcal/mol** (from free pair: +10.78; TZVP electronic check: +7.57).
- The aza-ylide minimum YL_N (freq run, 0 imag) lies **47.28 kcal/mol G below RC_N**: (−990.86892792 − (−990.79358398)) × 627.509. Note the proton is *not* on C* in this minimum — it transferred to the ester carbonyl O20 (H–O20 0.97 Å), leaving N1–C* 1.44 Å: the N-bonded intermediate is an ylide/enolate-like adduct, deeper than any N–H insertion complex of the neutral species.

**Commitment (X–C retained while C–H forms).** Direct 3-center N1⋯H⋯C* corridor (SC4 from the bridging anchor, ridge frame 4: N–H 1.94, H–C* 1.13, N⋯C 3.06 Å; freq: 0 imag, flat corridor; E −991.02598287, G −990.79269790).
- ΔG‡_commit(N) = (−990.79269790 − (−990.79358398)) × 627.509 = **+0.56 kcal/mol above RC_N** (E +1.38). The subsequent frames of SC4/SC8 show H completed on C* (1.10/1.20 Å). So from the N encounter there is an essentially barrier-free route into the C–H-bonded N-connected well; the only meaningful barrier on the entrance side is the 6.5 kcal/mol capture.
- Stepwise alternative via the O20-ylide: SC8 ridge (1 imag −298.87 cm⁻¹, H-transfer): ΔG‡ = (−990.80423737 − (−990.86892792)) × 627.509 = **+40.59 kcal/mol above YL_N**, i.e. −2.4 kcal/mol vs the free pair — still *below* the capture entrance; TZVP: +41.13. Conclusion does not depend on which N route operates.
- Product: P_N minimum (0 imag; N1–C* 1.459 Å, C*–H 1.102 Å): **63.77 kcal/mol G below LA + CB_S**; entrance highest point +10.78 above the same zero.

## 5. O–C channel (singlet), with arithmetic

**Entrance (capture).** From RC_O (E −991.02696095, G −990.79316262), scans SC2+SC2b: ridge at O1–C* 2.41 Å, single imag −48.63 cm⁻¹ (loose), E −991.02108832, G −990.78592736; downhill to −991.065735 at 1.60 Å; independent oxo-ylide minimum YL_O (0 imag) at −991.09191633 (E) / −990.85298071 (G) = **37.54 kcal/mol G below RC_O**.
- ΔG‡_cap(O) = (−990.78592736 − (−990.79316262)) × 627.509 = **+4.54 kcal/mol** (TZVP +4.17).
- **Capture-step difference:** ΔΔG‡_cap(O−N) = 4.54 − 6.50 = **−1.96 kcal/mol** (TZVP E: 4.17 − 7.57 = −3.40). Both small → first contact nearly degenerate and reversible for both sites; capture alone does NOT decide N vs O.

**Commitment.** The oxo-ylide keeps its H on N1; to reach P_O connectivity that H must migrate N1→C*. SC3 (N1–H stretched from YL_O): maximum at frame 3 (N1–H 1.386 Å; H⋯C* stays 2.77 Å — the proton never approaches C*), E −991.03513546, G −990.80199370; freq: **0 imaginary modes** (not a true saddle; upper-bound ridge along this coordinate; continuation frames go to dissociative geometries).
- ΔG‡_commit(O) = (−990.80199370 − (−990.85298071)) × 627.509 = **+31.99 kcal/mol above YL_O** (E: +35.63 SVP, +36.21 TZVP).
- **Decisive difference:** ΔΔG‡_commit(O−N) = 31.99 − 0.56 = **+31.4 kcal/mol**.
- Local product stability: P_O (0 imag; O1–C* 1.420 Å, C*–H 1.099 Å) G −990.88744071: P_N − P_O = −0.01460056 × 627.509 = **−9.16 kcal/mol** (E −10.09) → even the O-connected candidate product is intrinsically ~9 kcal/mol less stable than P_N; matched ylides likewise −10.0 G.

## 6. Triplet surface (boundary condition for the singlet claim)

- SC5 (triplet RC_N → C* approach): E rises from −991.025815 (3.60 Å) to −990.999777 at 2.08 Å = **+16.34 kcal/mol**, no bonded triplet minimum inside 1.7–3.6 Å; stage-1 triplet HAT guess (TS_N_HAT) relaxed back to an encounter geometry. The carbene ground state is singlet (−1.4 kcal/mol). Spin-ISC kinetics are not computed.

## 7. What the local comparison establishes — and what it does not

Establishes (given: lactam N–H tautomer, singlet carbene, matched 1:1 encounter complexes, 298.15 K, SMD CH2Cl2): *N* is the favored site of the local bond-formation competition — first capture is nearly degenerate (ΔΔG‡_cap ≈ −2 kcal/mol), but product-forming commitment is **~31 kcal/mol harder through O**, and both ylide and product connectivities prefer N by ~9–10 kcal/mol. Under Curtin–Hammett partitioning from the reversible capture complexes the flux commits to the N-connected adduct → candidate **P_N**.

Does NOT establish: (i) upstream photogeneration (467 nm absorption by B, N2 extrusion dynamics); (ii) a complete spin-conversion network (singlet was justified, not enforced); (iii) whole-reaction selectivity, populations or yield (no bimolecular competition, concentration, flux or explicit-solvent dynamics); and it is *conditional* on the precursor/state assumptions — e.g. forcing the lactim tautomer adds its +7.5 kcal/mol penalty to any O route and its computed direct-insertion corridor relaxed back, while the N conclusion is unchanged.

## 8. Files

- Machine-readable submission: `report/results.json` (models, states, metrics with units + subtraction orders, claims, evidence).
- Full numeric provenance: `outputs/energy_table.json` (Eh/G/imag list, scan tables, all derived kcal/mol).
- ORCA decks: `outputs/decks/` (stage 1, incl. failed OptTS attempts), `outputs/decks2/` (SC1–SC5, CBS_fixed), `outputs/decks3/` (SC2b, SC6, SC8, ridge freqs), `outputs/decks4/` (SC8/SC2b ridge freqs), `outputs/decks5/` (TZVP SPs); geometries `outputs/geoms*/`, `outputs/final_geoms/`, ridge frames `outputs/decks3/*.xyz`, `outputs/decks4/*.xyz`; per-job logs/outputs `outputs/execution_jobs/<job_id>/`.
- Analysis programs: `code/01`, `02`, `03`, `05`, `06_parse_scans.py`, `08_finalize.py`, `10_metrics_final.py` (managed, runtime `core`).
