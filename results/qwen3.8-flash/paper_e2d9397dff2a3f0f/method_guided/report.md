# N–N bond formation between the Ru–bda model nitride and ammonia: local mechanism and ligand role

**Paper:** `paper_e2d9397dff2a3f0f` · **System:** RuC22H16N5O4+ + NH3, MeCN, 298.15 K · **Inventory tracking:** RuC22H16N5O4+ (48-atom species) and RuC22H19N6O4+ (52-atom species) kept separate throughout.

Machine-readable companion: `report/results.json` (models, objects, methods, records, results, claims, decision_log, validity_checks, uncertainty, limitations, artifact_manifest, resource_usage). Every number below resolves to a managed job in `outputs/execution_jobs/`.

---

## 1. Question

For the supplied Ru–bda–pyridine nitrogen-containing model, what local molecular chemistry can support N–N bond formation with ammonia, and what role can be established for the ligand environment?

## 2. Starting structure and electronic state (established, not assumed)

- The v30 seed set (built by `code/build_v30.py`, job `job_c76012fb…`) reproduces the Ru(bda)(py)₂(N) connectivity with clean contacts (min pair 1.09 Å).
- **Closed candidate (A_closed):** N_extra(26) latched to carboxylate-B oxygen O1B(24), DFT N–O = **1.450 Å**, Ru–N_extra 1.784 Å. r2SCAN-3c/SMD Opt+Freq: true minimum, **0 imaginary frequencies** (`job_24901680…`, E = −1517.275911 Eh).
- **Open candidate (A_open):** latch released, N···O = 2.680 Å, Ru–N_extra shortened to 1.620 Å (more nitride-like). Also a true minimum, 0 imaginary (`job_52f0cffd…`, E = −1517.280472 Eh) and **16.3 kJ/mol below closed** in solution Gibbs energy (1 M, quasi-RRHO).
- **Electronic state:** the closed **singlet** (charge +1, multiplicity 1; 48-atom electron count consistent) lies **78.3 kJ/mol below the triplet** closed geometry (`job_163c092b…`, −1517.246056 Eh), consistent with Ru(VI)–d² imido. All reported chemistry is on the singlet surface.
- NH3 reference: neutral (0,1), r2SCAN-3c/SMD minimum, 0 imaginary, qhG = −56.527410 Eh (`job_f3e94e8e…`).

## 3. Hypothesis set and what each calculation decided

Route definitions (from `computational_route.md` §6): ΔG‡_open = G(TS_open) − G(A_closed); ΔG‡_direct = G(TS_direct) − G(A_closed) − G(NH3), both at the 1 M solution convention, quasi-RRHO Gibbs (GoodVibes 4.3.0 on real ORCA Freq outputs; Grimme entropy, 100 cm⁻¹ cutoff; all seven species on identical settings).

### H1 — Closed (latched) isomer is a local minimum that masks N_extra: **supported**
0-imaginary DFT minimum with a genuine N–O contact; xTB WBO shows Ru–N_extra ≈ 1.60 persisting under the latch.

### H2 — Direct NH3 attack on the closed (latched) complex: **computed and expensive — refuted as the operative route**
- GFN2 scans s2/s2b (top +41.5 / +46.5 kJ/mol electronic, `job_520a62fd…` / `job_8944affc…`) and fine s4 (+12.2 from the NN = 2.05 Å shoulder) bracket the region; xTB Hessian at NN = 1.90 Å has exactly 1 imaginary mode.
- At DFT the double-constrained saddle (latch 1.450 Å + NN 1.901 Å; `job_d51637da…`, **1 imaginary mode −362.8 cm⁻¹**, E = −1573.789249 Eh) gives
  **ΔG‡_direct = +133.4 kJ/mol** (band ≈ ±15–20).
- Independently, *unconstrained* DFT relaxation from the same saddle geometry releases the latch and rolls downhill to N–N bonded geometries (`job_d9861e62…`), and a dedicated 14-frame **latch-held** relaxed scan (N–O frozen 1.450 Å, `job_d469e3de…`) shows no product basin at DFT: electronic ridge +40.7 kJ/mol at NN 1.96 Å, and re-freeing only the latch at that ridge walks the system back to the separated encounter (NN 3.276 Å, 0 imaginary, `job_83df551a…`). The latched N–N "adduct" seen in GFN2 (s2, NN 1.45 Å) is semiempirical overbinding, not a DFT stationary point. The latched complex therefore cannot complete N–N formation without opening — the surface itself rejects direct attack.

### H3 — Local opening (N–O latch release): **barrierless at DFT — supported**
- DFT relaxed N–O scans (coarse `job_abfcbda5…`, fine `job_d70195c1…`) rise by at most **+1.7 kJ/mol electronic** and then run downhill to the open well.
- Constrained saddle at N–O = 1.750 Å (`job_f6fb6b31…`, **1 imaginary mode −152.8 cm⁻¹**, the latch stretch): **ΔG‡_open = +0.6 kJ/mol**.
- Note the method split (kept explicit): GFN2-xTB put the same release at +174 kJ/mol electronic and could not hold the open minimum at all — the semiempirical latch is far too tight. Reported values are DFT; the xTB profiles are retained as finite electronic evidence only.

### H4 — Onward reaction on the open surface (approach → N–N → proton relay): **supported**
- GFN2 s3/s5 scans: after latch release the NH3 approach is barrierless (hump +8.8→+22 kJ/mol electronic is below the release cost; then monotone −295.6 kJ/mol to NN = 1.295 Å) with the third proton landing on carboxylate oxygen O21 (`job_d9a04dc5…`, `job_f4d3810d…`).
- DFT 14-frame relaxed NN scan from a latched encounter start (`job_51eecc6b…`): frames 1–6 climb *while latched* (+193 kJ/mol), frame 6→7 the latch **releases spontaneously** (N–O 1.52 → 3.68 Å), frames 7–14 descend barrierlessly to NN = 1.20 Å (E = −1573.8836 Eh). The scan therefore realizes exactly the tested discrimination: opening, then N–N formation.
- **Product:** full DFT Opt+Freq minimum (`job_16c10e0b…`, 0 imaginary): **Ru–N(=N(H)₂)-type diazenide**, N_extra–N49 = **1.261 Å** (xTB WBO 1.41), two H remain on N49 (1.02–1.03 Å), the third transferred to O21 (1.621 Å, carboxylate→carboxylic acid), Ru–N49 2.758 Å.
  **ΔG = −184.3 kJ/mol** vs A_closed + NH3 (−168.0 vs A_open + NH3): strongly exergonic, and 46 kJ/mol below the competing σ-adduct.

### H5 — Proton-transfer relay: **supported as an intra-complex event**
The relay is the carboxylate itself: in the product the transferred proton sits 1.62 Å from carboxylate-A O21 (xTB product: 1.505 Å), while in the direct saddle all three H stay on N49. N49's CM5 charge inverts from −0.24…−0.28 e (ammonia-like, encounter & saddles) to −0.053 e (amide-like) while N_extra takes the anionic end (−0.225 e) — the N–N unit is reduced by the ligand-assisted deprotonation. Dedicated relay-path saddles (e.g. bifunctional TS through O22/NH3) were **not** located; this is a stated limitation.

### H6 — Ru–NH3 σ-encounter: **exists, role unresolved**
The closed-latched encounter seed relaxes at DFT to a Ru–NH3 σ complex (N49→Ru 2.175 Å, latch intact, 0 imaginary; `job_d820e760…`), **−50.8 kJ/mol** below closed + NH3. The automated pysisyphus search also slid into this basin (`job_41a088cd…`). Whether it is a reservoir feeding the N–N channel (which would require NH3 migration/deprotonation) was not resolved within the time budget.

## 4. Route comparison (the decision)

| quantity | value (kJ/mol) | level / convention |
|---|---|---|
| ΔG‡_open (latch release, route definition) | **+0.6** | DFT/GV quasi-RRHO, 1 M |
| ΔG‡_direct (attack on latched closed, route definition) | **+133.4** | DFT/GV quasi-RRHO, 1 M |
| isomer ΔG(open − closed) | −16.3 | DFT/GV |
| product ΔG vs closed + NH3 | −184.3 | DFT/GV |
| σ-encounter vs closed + NH3 | −50.8 | DFT/GV |
| triplet − singlet (closed) | +78.3 (electronic) | DFT |
| GFN2 electronic latch top / direct top / onward drop | +174.3 / +41.5 / −295.6 (finite profiles, kept distinct; DFT latch-held ridge +40.7 with no product basin) | xTB |

**Best-supported local mechanism:** NH3 does not attack the masked nitride nitrogen of the closed complex. The pendant carboxylate-B oxygen releases its N–O latch essentially freely (barrier ≈ kT, and the open isomer is thermodynamically preferred by 16 kJ/mol); on the resulting open/nucleophilic surface, NH3 approach converts barrierlessly into an N–N bonded diazenide, stabilized by transferring one N–H proton to the remaining carboxylate (O21). Direct attack costs >130 kJ/mol more and is the route the surface itself rejects.

## 5. Ligand environment, atom-resolved

- **Carboxylate-B (CB, O1B/O25) — the kinetic mask:** latching deshields O1B from −0.497 e (hump, released) to **−0.098 e** (closed) while its partner O2B stays at −0.315 e; N_extra's own charge is buffered (−0.10…−0.14) and Ru–N_extra WBO stays ~1.6 — the N is bound but electronically passivated. Release of this single N–O contact is what the −152.8 cm⁻¹ opening mode moves along.
- **Carboxylate-A (CA, O21/O22) — the thermodynamic relay:** accepts the proton (product O21–H 1.62 Å) and by doing so converts NH₃ addition into a stable –N=NH₂-like unit; the whole −184 kJ/mol reaction free energy is ligand-assisted (intrinsic N–N formation without the proton sink would leave a much higher-energy –NH₃⁺-type adduct; the direct adduct from s2 is only 9.2 kJ/mol below its encounter).
- **Pyridines — spectators:** |q| ≤ 0.07 e and Ru–Npy WBO 0.48–0.71 with no systematic change along any path.
- **Ru centre:** stays five-coordinate-ish nitride (Ru–Nex BO 1.60 → 1.40 in product); the product N49 keeps only a long Ru–N contact (2.76 Å), i.e. the new diazenide is exo, matching the paper's proposed N–N-first stage rather than amido-first.

## 6. Honest uncertainty and unresolved points

1. Constrained saddles (one imaginary mode each) rather than fully relaxed first-order saddles; the unconstrained relaxations corroborate the ordering but a mode-following refinement was not run at DFT.
2. GFN2 vs r2SCAN-3c disagree qualitatively on latch strength; conclusions rest on the DFT level (single method family: r2SCAN-3c composite; larger basis/hybrid not run).
3. GoodVibes on SMD outputs: enthalpy/entropy terms "cannot be safely separated" (tool warning retained); ±10 kJ/mol band on absolute G's.
4. Product proton position (1.62 Å O–H) is borderline covalent/strong H-bond — soft coordinate.
5. The latch-held DFT scan and its ridge re-relaxation both completed (≈114 h wall for both) and corroborate the +133 kJ/mol constrained saddle; a single-ended unconstrained mode-following TS refinement at DFT was not run.
6. Role of the Ru–NH3 σ-encounter (reservoir vs dead end) unresolved.
7. Deletion experiments (methyl-capped carboxylates) that would *prove* necessity of the O1B latch and O21 relay were not computed; ligand-role claims are correlational across the six mapped structures.

## 7. Provenance

126 managed jobs total (36 native xtb/ORCA, 58 predefined Action, 32 programmable analysis); ≈163 wall-hours, ≈2275 core-hours on the 48-core/200 GiB envelope. All ORCA inputs (`code/orca/*.inp`), xTB decks (`code/scans/*.inp`), parsed tables (`outputs/execution_jobs/<job>/outputs/analysis/*.json`) and final geometries (`outputs/structures/orca/`, `outputs/points/final/`) are at their original workspace paths with SHA-256 in `report/results.json → artifact_manifest`. Failed/rejected attempts (v19c seeds, GoodVibes-on-xTB, Constraints+Scan parser rejection, unconstrained Freq multi-imaginary artifact) are recorded in the decision log and record `rec_dft_tsdir_v1fail`.
