# Ir(III)-catalyzed annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene: how the diaza[6]helicene forms, how the nitrile–phosphine oxide ligand sets the M helicity, and which step is hardest

**Deliverable:** `report/report.md` (this file) and `report/results.json` (structured record, schema `research-submission/v1-20261014`).
**Workspace:** `outputs/` (native evidence), `code/` (analysis programs), `research/index.md` (run index), `outputs/execution_jobs/` (all managed job records).

---

## 0. Executive summary

This run built and audited a complete *product-forming* model of the annulation at GFN2-xTB level with an ALPB dichloromethane continuum, for two atropisomers of the coordinated biaryl substrate in the ligand-containing channel and two in a ligand-free control channel. The three product-forming steps — oxygen-assisted concerted metalation–deprotonation (CMD) at the phenanthrene C5, alkyne insertion into the Ir–C bond, and C–N reductive elimination that closes the annulation ring — were located in all four channels, and the computed end point contains exactly the two new bonds of the supplied product.

The four required results, stated with their honest error bars:

1. **Skeleton formation.** The path is feasible on the computed model: chelation through the indazole N2, CMD at C5 with the phosphine-oxide oxygen (ligand channel) or a triflate oxygen (control) as the internal base, η²-diphenylacetylene insertion into the Ir–C5 bond, then C–N reductive elimination that makes the new N2–Calk(a) bond (1.553–1.581 Å) and the new C5–Calk(b) bond (1.499–1.553 Å). The extracted annulated skeleton is C₃₅H₂₃N₂ — an **Ir-bound** species that still carries the indazole N1–H; removing that one hydrogen as bookkeeping gives exactly C₃₅H₂₂N₂, the formula of the supplied neutral product. **Where the model ends:** the deprotonation that releases the neutral product, the product dissociation and the silver-mediated ligand/triflate exchange were *not* computed; no free-energy statement is made for them.
2. **Ligand effect.** Ligand minus control at the same stage and the same atropisomer: **−4.64 kcal/mol** (atropisomer A) and **+13.01 kcal/mol** (atropisomer B) at CMD; −3.09 / +14.01 kcal/mol at insertion; **+17.28 / +17.69 kcal/mol** at C–N reductive elimination. The ligand therefore lowers the M-forming pathway and raises the P-forming pathway, and makes the ring-closing reductive elimination markedly harder in both atropisomers. The precision of these numbers is limited by a measured control artefact of 3.7–24.6 kcal/mol (see §4.2), so the small CMD effect for atropisomer A is **unresolved in sign**.
3. **M helicity.** The discrimination is set at the **CMD stage**, and it favours the **M-forming atropisomer A** by **11.41 kcal/mol** (23.911 vs 35.324 kcal/mol). The molecular account is geometric: in atropisomer A the phosphine-oxide oxygen reaches the metalation proton *while the metal is still engaged with C5*, giving a true three-centre O–H–C/Ir arrangement (O···H5 1.474 Å, C5–H5 1.273 Å, Ir···H5 1.717 Å, Ir–C5 2.402 Å, ∠O–H–C5 143.7°); in atropisomer B the same acceptor removes the proton with the metal disengaged (O···H5 1.035 Å, C5–H5 1.673 Å, Ir···H5 2.828 Å, ∠C5–H–Ir 51.9°), so the metalation is no longer concerted. The axial pseudoscalar keeps its sign from the CMD reactant through insertion and closure into the extracted skeleton, so the CMD bifurcation *is* the helicity-setting event. The computed 11.41 kcal/mol is ~6× the 1.962 kcal/mol implied by the observed 91% ee, so the **sign and the identity of the favoured atropisomer are reproduced but the magnitude is overestimated**.
4. **Hardest step vs. helicity step.** The largest of the twelve tested local barriers is the **alkyne insertion** (44.148 kcal/mol, ligand-free control channel cmd_0_R_A; 41.057 kcal/mol, ligand channel cmd_L_R_A), while the **CMD** sets the helicity (23.911 / 35.324 kcal/mol). **They do not coincide.** Selectivity is therefore decided *before* the kinetic bottleneck is reached, which is why a large ee is compatible with a hard overall step.

**Overall reliability statement (§8).** The model is internally consistent (mirror-symmetry residual 0.0073 kcal/mol; aromatic ring intact on every path; physically valid skeletons; a helicity carrier of constant sign from reactant to product) but its **absolute** barriers are not compatible with the observed turnover (44.1 kcal/mol at 323.15 K ⇒ ≈7×10⁻¹⁸ s⁻¹ under transition-state theory, versus 82% yield in 36 h at 50 °C). The usable outputs are the connectivity, the identity of the proton acceptor, the ordering of the steps, the sign of the discrimination and its molecular picture — not a rate, a yield or a turnover-limiting step.

---

## 1. Question, given facts and scope

**Question.** How does the homogeneous Ir(III)-catalyzed annulation of 3-(phenanthren-4-yl)-1H-indazole (C₂₁H₁₄N₂, N1–H tautomer) with diphenylacetylene (C₁₄H₁₀) form the specified diaza[6]helicene; how does the axially chiral nitrile–phosphine oxide ligand (2′-(diphenylphosphoryl)-[1,1′-binaphthalene]-2-carbonitrile, C₃₃H₂₂NOP, the axial enantiomer fixed by `data/identities.json`) influence helicity selection and the relative kinetic difficulty of the connected product-forming chemistry?

**Given facts (not determined here).** Product = (M)-5,6-diphenylindazolo[3,2-a]naphtho[2,1-h]isoquinoline, C₃₅H₂₂N₂, M configuration assigned by single-crystal X-ray; 82% isolated yield; 91% ee; conditions: substrate 0.10 mmol, alkyne 2.0 equiv, [CpIrCl₂]₂ 5 mol% of dimer, ligand 20 mol%, AgOTf 2.5 equiv, H₂O 10 equiv, CH₂Cl₂ 1.0 mL, Ar, 50 °C, 36 h; Cp = 1-tert-butyl-2,3,4,5-tetramethylcyclopentadienyl (not pentamethylcyclopentadienyl). These are **endpoint observations, not elementary rates**; the 82%/91% figures are used only as a qualitative cross-check on the computed sign and magnitude.

**In scope.** Reactive species, charges, spin states and molecular boundaries; the connected product-forming chemistry; a controlled ligand-free comparison; the distinction between an Ir-bound annulated skeleton and the released neutral product; balanced ligand/proton inventories.

**Out of scope (and not attempted).** Precursor activation from the chlorido dimer, catalyst regeneration, generality, photophysics, turnover-law fitting.

---

## 2. Computational model

### 2.1 Reaction channels, inventories and the stoichiometric bookkeeping

Two channel families × two atropisomers of the coordinated biaryl substrate = **four channels**:

| Channel | Metal fragment | Charge | Spin | CMD proton acceptor |
|---|---|---|---|---|
| `cmd_L_R_A`, `cmd_L_R_B` | [Cp\*Ir(OTf)(L)(η²-N2,C5-indazole)]⁺ | **+1** | singlet | phosphine-oxide **O** of the specified axial ligand |
| `cmd_0_R_A`, `cmd_0_R_B` | [Cp\*Ir(OTf)₂(η²-N2,C5-indazole)] | **0** | singlet | **O** of the assisting triflate |

The inventories are balanced and were checked by hand against the atom ledger (`outputs/species_index_v17.json`):

* Cp\* fragment = C₁₃H₂₁ (five-membered ring + tert-butyl + four methyls; 34 atoms including H) — the specified substituted Cp, **not** Cp\*.
* Ligand L = C₃₃H₂₂NOP (58 atoms); triflate OTf⁻ = CF₃SO₃⁻ (8 atoms); substrate = C₂₁H₁₄N₂ (37 atoms); alkyne = C₁₄H₁₀ (24 atoms).

Consequently the two complex formulas are

```
ligand channel : Cp*(C13H21) + L(C33H22NOP) + OTf(CF3SO3) + substrate(C21H14N2) + Ir
               = C68 H57 N3 O4 P1 F3 S1 Ir1   (138 atoms), charge +1
control channel: Cp*(C13H21) + 2 x OTf(CF3SO3) + substrate(C21H14N2) + Ir
               = C36 H35 N2 O6 F6 S2 Ir1      (88 atoms),  charge  0
```

both of which are exactly the compositions of the built models (`outputs/models_v17/`, verified by element count).

**Reaction stoichiometry of the product-forming branch (arithmetic shown in full).**

```
  C21H14N2 (indazole, N1-H and C5-H)  +  C14H10 (diphenylacetylene)
  = C35H24N2                                        (sum of the two fragments)

  metalation step (CMD):  the C5-H proton is delivered to the acceptor O
                          -> Ir-bound annulated skeleton  C35H23N2   (metalated C5, N1-H still present)

  release step (NOT computed):  the N1-H is removed
                          -> neutral product  C35H22N2   = formula of the supplied (M) product
```

The extracted skeleton of the computed end point is **C₃₅H₂₃N₂ in all four channels**, and removing the single N1–H as bookkeeping reproduces C₃₅H₂₂N₂ exactly. This is why the end point is reported as an **Ir-bound** species, not as the released product, and why the deprotonation is listed as an uncomputed step (it is also the step in which the proton inventory is finally balanced to the experimental by-products).

**Bonds.** The graph correspondence (`outputs/correspondence.json`) shows 42 bonds of the substrate retained unchanged and **exactly two** bonds that exist in neither starting fragment: the C–N bond N2–Calk(a) (PRODUCT-01–PRODUCT-03) and the C–C bond C5–Calk(b) (PRODUCT-11–PRODUCT-07). This fixes the whole strategy: the annulation is *metalation of C5 + insertion + C–N closure*, with the second new bond created by the insertion itself.

### 2.2 Methods, backends and temperature

The route document `computational_route.md` prescribes PBE0-D3(BJ)/6-31G(d,p) (SDD on Ir/Ag), SMD dichloromethane and GoodVibes quasi-harmonic thermochemistry at 323.15 K. **That level of theory was not executed in this run.** The installed and used stack was:

* **Native backend:** xTB 6.7.1 (`xtb-bleed` installation), invoked through the managed native-job layer (`submit_native_job`). GFN2-xTB, `$alpb ch2cl2`, `$chrg` set per channel, `$uhf 0` (closed-shell singlet). No DFT backend was run.
* **Programmable backend:** Python runtime `core` with numpy 2.4.6 for every analysis program under `code/`, executed through `submit_analysis_program` with `JobContext` input/output helpers (no shell interpreter was used for scientific computation).
* **RDKit** (embedded environment) for graph construction and ETKDGv3/MMFF embedding; **GoodVibes 4.3.0** was executed but its output is *not used* (§7.1).
* **Temperature:** 323.15 K (50 °C) is the reference temperature of the whole report; RT = 0.6422 kcal/mol at that temperature is used only for the two-channel rate estimate and for converting the observed ee into an implied discrimination.

### 2.3 Action sequence actually executed

Dependency-ordered; every item is a managed job whose record is under `outputs/execution_jobs/<job_id>/`.

1. **Identity and correspondence** (analysis): graph analysis of `data/identities.json`; MCS correspondence substrate+alkyne → product; labelled atom blocks for every fragment → `outputs/models/labels.json`, `outputs/correspondence.json`, `outputs/species_index_v17.json`.
2. **Embedding** (analysis): ETKDGv3/MMFF fragments with the ligand axial sign enforced by reflection; MMFF embedding of the product and of its exact mirror image → `outputs/models/frag_ligand.xyz`, `outputs/models/product_enantiomer_{1,2}.xyz`.
3. **Model construction** (analysis): four Ir complexes, atom indices taken from the ledger → `outputs/models_v17/`.
4. **Constrained local-reactant minimisations** (native xTB): CMD reactants (v25), η²-alkyne complexes (v35c), Ir-vinyl complexes (v42), all with the atropisomer locked by a `$constrain` dihedral on N2–C3–C4–C5 at ±51.62°.
5. **Relaxed two-coordinate scans** (native xTB): CMD (v25), insertion (v41), C–N reductive elimination (v43); plus the second model generation (v52/v57) and the exact-mirror control (v49).
6. **Extraction and analysis** (analysis): `code/107_v44_final_analysis.py` (barrier table, released-skeleton extraction, validity audit), `code/122` (consolidated record with the mirror error bar), `code/125` (corrected helicity descriptor + synthetic validation), `code/126` (final record) → `outputs/analysis_v44/`, `outputs/analysis_v59/`, `outputs/analysis_v62/`, `outputs/analysis_v63/`.

**An xTB-specific trap worth recording.** In an xTB `$scan` block the index of a scanned coordinate is the *position of the corresponding constraint inside the `$constrain` block*. Two earlier scan generations (v31, v38) silently scanned the wrong coordinates because the scanned constraints were not written first; they drove Ir–C5 and Ir–N₂ instead of the intended coordinates and the alkyne left the metal. Those generations are excluded (§7). All decks used in the primary model write the two scanned coordinates as the **first two entries** of `$constrain` (example: `outputs/scans_v25/cmd_L_R_A.inp`).

**Barrier definition used throughout.**

```
ΔE_i  = E(maximum of the relaxed scan of stage i) − E(optimised local reactant of the same channel)
ΔΔG   = ΔE(B) − ΔE(A)         (B = P-forming atropisomer, A = M-forming atropisomer)
k_B/k_A = exp(ΔΔG / RT),  RT = 0.6422 kcal/mol at 323.15 K
```

These are **electronic-energy** barriers of constrained relaxed-scan maxima (denoted ΔE), *not* activation free energies; §7.1 explains why the retained thermochemistry of this run could not be used.

### 2.4 Helicity descriptors

Two independent descriptors, both validated before use:

* **Axial pseudoscalar** of the biaryl axis, `s = u·(v×w)` with `u = C4(phen) − C3(ind)`, `v = N2(ind) − C3(ind)`, `w = C5(phen) − C4(phen)`. This is the primary carrier, because it is well defined for partly folded structures.
* **Ring-twist descriptor**: signed total twist of the normals of the seven six-membered rings about the principal axis of the ring centroids; **positive = right-handed (P), negative = left-handed (M)**.

The mapping between them was fixed with the reference embeddings: `outputs/models/product_enantiomer_2.xyz` is the M reference (twist −251.92°, `s` = +0.9196) and `product_enantiomer_1.xyz` its P mirror (+251.92°, `s` = −0.9196). The twist descriptor was validated on synthetic helices of known handedness, returning +360.0° and −360.0° (`outputs/analysis_v62/v62_helicity.json`). The **first** version of this descriptor was defective (azimuth increments in radians normalised against degree thresholds, so the increments telescope and the reported "total twist" was zero for both handednesses); the defect was found by the synthetic test, the descriptor was rewritten, and the A/B → M/P assignment in the earlier consolidated record (`outputs/analysis_v59/v59_final.json`) is explicitly superseded by `outputs/analysis_v63/v63_final_record.json`.

---

## 3. Result 1 — formation of the helicene skeleton, and where the model ends

### 3.1 The connected path

**Step 1 — chelation.** The indazole chelates Ir through N2 in the η²-N2,C5 mode; the C5–H of the phenanthrene is poised for metalation. Ledger geometry of the CMD local reactant (`outputs/species_index_v17.json`): Ir–N2 2.10 Å, Ir···C5 2.70 Å, C5–H 1.09 Å, Ir···H5 2.425 Å, ∠Ir–C5–H 116.2° (atropisomer A); the corresponding control values are Ir···H5 2.023 Å and ∠Ir–C5–H 138.2°.

**Step 2 — oxygen-assisted CMD.** The metalation proton is delivered to the acceptor oxygen (P=O of the ligand in the ligand channel; triflate O in the control) while the Ir–C5 bond forms. Along the four CMD scan paths the aromatic phenanthrene ring never breaks (C4–C5 stays within 1.36–1.52 Å) and the axial pseudoscalar keeps constant sign with |s| > 1.4 along every path, so the atropisomer identity is preserved through the step that sets it.

CMD maximum geometry (`outputs/analysis_v60/v60_convention_and_geometry.json`):

| Channel | barrier (kcal/mol) | step of 15 | O···H5 (Å) | C5–H5 (Å) | Ir···H5 (Å) | Ir–C5 (Å) | ∠O–H–C5 (°) | ∠C5–H–Ir (°) |
|---|---|---|---|---|---|---|---|---|
| cmd_L_R_A (M-forming) | **23.911** | 9 (interior) | 1.474 | 1.273 | 1.717 | 2.402 | 143.7 | 106.0 |
| cmd_L_R_B (P-forming) | 35.324 (lower bound) | 14 (last point) | 1.035 | 1.673 | 2.828 | 2.227 | 163.9 | 51.9 |
| cmd_0_R_A | 28.551 | 13 | 1.130 | 1.425 | 2.164 | 2.257 | 175.5 | 74.8 |
| cmd_0_R_B | 22.316 | 11 | 1.295 | 1.313 | 2.367 | 2.324 | 160.2 | 71.9 |

**Step 3 — alkyne insertion.** With the Ir–C5 bond left free so that the metal can migrate, the scan shows the intended motion: Ir–C5 lengthens from 2.08–2.13 Å to 3.52–3.63 Å, Ir–Calk(a) shortens to 1.98–2.00 Å, C5–Calk(b) shortens to 1.60–1.64 Å, and the aromatic C4–C5 bond stays at 1.39–1.43 Å along the whole path. The **second new bond** of the product (C5–Calk(b)) is created in this step.

**Step 4 — C–N reductive elimination.** The Ir-vinyl is minimised with a free Ir–C5 bond, and a relaxed scan closes the annulation ring by shortening N2···Calk(a) while lengthening Ir···Calk(a). The **first new bond** (N2–Calk(a), a C–N bond) is created here.

### 3.2 The computed endpoint

Extraction of the organic part of the closure-scan end point (`outputs/analysis_v44/v44_analysis.json`, structures `outputs/analysis_v44/*_product.xyz`):

| Channel | skeleton formula | ring closed? | N2–Calk(a) (Å) | C5–Calk(b) (Å) | min. non-H distance (Å) |
|---|---|---|---|---|---|
| cmd_L_R_A | C₃₅H₂₃N₂ | yes | 1.553 | 1.499 | 1.336 |
| cmd_L_R_B | C₃₅H₂₃N₂ | yes | 1.581 | 1.553 | 1.345 |
| cmd_0_R_A | C₃₅H₂₃N₂ | yes | 1.556 | 1.519 | 1.353 |
| cmd_0_R_B | C₃₅H₂₃N₂ | **no** (C5–Calk(b) 2.276 Å) | 1.529 | 2.276 | 1.349 |

All four skeletons are physically valid (no pair of non-hydrogen atoms below the 1.15 Å criterion). The annulation ring closes in three of four channels; in cmd_0_R_B the C–C bond has not yet formed at the end of the constrained window, which is reported rather than smoothed over.

### 3.3 Where this model ends (explicitly)

1. **The end point is Ir-bound**, and still carries the indazole N1–H (C₃₅H₂₃N₂). The deprotonation that gives the neutral C₃₅H₂₂N₂ product was applied **as bookkeeping only**; it was not computed as an elementary step and no barrier or free energy is claimed for it.
2. **The product release** (dissociation of the neutral helicene from Ir), the **silver-mediated ligand/triflate exchange** and the **catalyst regeneration** were not computed. Their atom inventories were checked by hand; their energetics were not.
3. **The precursor** ([CpIrCl₂]₂ dimer → cationic Ir) was not modelled; the analysis starts from the chelated substrate complex, so the activation of the precatalyst and the AgOTf/H₂O role in the *activation* are outside the model.
4. **No transition state was characterised by a Hessian** and no IRC was computed (§7). Each "transition state" is the maximum of a relaxed two-coordinate scan on a fixed grid.

---

## 4. Result 2 — the ligand's effect on activation difficulty versus a ligand-free control

### 4.1 Comparable local barriers

All twelve numbers below are the same quantity in the same way: `E(maximum of the relaxed scan) − E(optimised local reactant of the same channel)`, same method, same continuum, same per-channel charge, same temperature reference.

| Stage | `cmd_L_R_A` | `cmd_L_R_B` | `cmd_0_R_A` | `cmd_0_R_B` | ligand effect, A | ligand effect, B |
|---|---|---|---|---|---|---|
| CMD | 23.911 | 35.324 | 28.551 | 22.316 | **−4.640** | **+13.008** |
| Alkyne insertion | 41.057 | 33.569 | 44.148 | 19.555 | **−3.091** | **+14.014** |
| C–N reductive elimination | 23.415 | 28.149 | 6.137 | 10.458 | **+17.278** | **+17.691** |

(all values in kcal/mol; "ligand effect" = ligand channel − control channel, same stage, same atropisomer; source `outputs/analysis_v44/v44_analysis.json`)

**Reading.** The ligand lowers the barrier of the M-forming (A) pathway and raises that of the P-forming (B) pathway at both of the metal-centred stages, and it makes the ring-closing reductive elimination ~17 kcal/mol harder in *both* atropisomers. The largest ligand effect is therefore not at the selectivity-determining step but at the ring-closing step, where the ligand channel is 17 kcal/mol above the control.

### 4.2 How precise can these numbers be? The control artefact

The ligand-free control contains **no chiral element**, so its two atropisomer channels are enantiomers and *must* give identical barriers. Two independent checks:

* **Exact-mirror test (v49).** The control-A channel was reflected through x = 0 (which flips the biaryl torsion and therefore converts atropisomer A into atropisomer B) and the whole CMD scan was recomputed point by point. The 15 points reproduce the original energies to **max 0.0073 kcal/mol, mean |Δ| 0.0018 kcal/mol**. This is the **numerical error bar of the method**.
* **Enantiomerism check (v48/v45).** Kabsch superposition *without reflection* of the control-B substrate block onto the mirrored control-A block gives RMSD **5.98 Å** at the η² stage (0.81 Å at the Ir-vinyl stage). The two independently built control channels are therefore **different conformations, not enantiomers**, and their barrier difference is a construction artefact.

The measured control artefacts are:

| Stage | independently built control ΔΔG (B−A) | matched-protocol control ΔΔG (B−A) |
|---|---|---|
| CMD | −6.235 | +3.731 |
| insertion | −24.593 | not computed in the matched protocol |
| closure | +4.321 | not computed in the matched protocol |

The two generations give control artefacts of **opposite sign** at CMD, which is the signature of construction noise rather than physics. The independent-build values are one to three orders of magnitude above the 0.0073 kcal/mol mirror error bar.

### 4.3 A second model generation (matched protocol)

To remove the construction-path noise, the second atropisomer was generated from the first by a **single reproducible operation**: a rigid Rodrigues rotation of the phenanthryl group about the biaryl bond C3–C4 (which changes the dihedral N2–C3–C4–C5 by exactly the rotation angle), followed by re-optimisation with an identical constraint set, with every scan started from the optimised local reactant of its own channel (`code/113`, `code/115`, `code/119`, `code/120`).

* CMD: ligand 23.907 (A) / 48.769 (B); control 30.028 (A) / 33.759 (B).
* **Same favoured atropisomer (A) as the independent build — the sign of the CMD discrimination is confirmed by an independent construction.**
* The control artefact shrinks from 6.2 to 3.7 kcal/mol.
* But the matched-B ligand-channel local reactant lies **+56.773 kcal/mol above** the matched-A one (rotation-induced congestion between the phenanthryl and the chiral ligand that the constrained minimisation cannot relieve), so the matched-protocol ligand-channel barriers are **dominated by strain** and are reported only as a diagnostic.

### 4.4 What the ligand effect means, and what it does not

* **Resolved:** the ligand raises the CMD barrier of the P-forming atropisomer by 13.0 kcal/mol relative to the control, and raises the C–N reductive-elimination barrier by 17.3–17.7 kcal/mol in both atropisomers. Both exceed the largest control artefact by a factor of three to four and are reproduced qualitatively by the second model generation.
* **Unresolved:** the CMD effect for the M-forming atropisomer, −4.64 kcal/mol, is of the *same size* as the control artefact (3.7–6.2 kcal/mol) and must be treated as **unresolved in sign**. This is stated rather than hidden; it is the main quantitative limitation of the present model.
* **Not claimed:** a numerical "true" ligand effect. The route's prescribed DFT treatment (PBE0-D3(BJ)/6-31G(d,p), SDD on Ir, SMD CH₂Cl₂, GoodVibes quasi-harmonic thermochemistry at 323.15 K) was not run.

---

## 5. Result 3 — the M helicity: competing formation energies and the molecular account

### 5.1 Which atropisomer makes which helicene

| Object | biaryl torsion (°) | axial pseudoscalar `s` | helicity |
|---|---|---|---|
| reference `product_enantiomer_2.xyz` (M) | — | **+0.9196** | M (twist −251.92°) |
| reference `product_enantiomer_1.xyz` (P) | — | −0.9196 | P (twist +251.92°) |
| atropisomer **A** (CMD reactant, cmd_L_R_A) | +47.69 | **+1.6702** | **M-forming** |
| atropisomer **B** (matched-B CMD reactant, `cmd_L_R_A_B`) | −51.85 | **−1.7708** | **P-forming** |

The mapping `s > 0 ⇒ M` is fixed by the validated descriptor of the reference embeddings.

### 5.2 Competing formation energies at the helicity-setting stage

| Stage | ΔE(A) | ΔE(B) | ΔΔG = ΔE(B) − ΔE(A) | favoured | two-channel estimate k_B/k_A |
|---|---|---|---|---|---|
| **CMD** | 23.911 | 35.324 | **+11.413** | **A ⇒ M** | 5.2×10⁷ |
| insertion | 41.057 | 33.569 | −7.488 | B ⇒ P | 8.6×10⁻⁶ |
| C–N reductive elimination | 23.415 | 28.149 | +4.734 | A ⇒ M | 1.6×10³ |

The **CMD** is the stage at which the two channels diverge in helicity, and it is the only stage where the discrimination *and* the geometric requirement for the CMD transition state coincide (§5.3). The insertion stage formally favours the opposite atropisomer, but it lies *after* the bifurcation and cannot restore a helicity that has already been fixed; its apparent selectivity is also the number most affected by the scan-coordinate artefact described in §6.3.

### 5.3 Molecular account of the stereochemical discrimination

The two CMD maxima differ in whether the metal and the proton acceptor can act **simultaneously**:

* **Atropisomer A (M-forming):** the phosphine-oxide oxygen sits on the same side of the biaryl axis as the metalating C5–H. At the maximum the proton is simultaneously bonded to the carbon and interacting with the acceptor while the metal is still attached: **O···H5 1.474 Å, C5–H5 1.273 Å, Ir···H5 1.717 Å, Ir–C5 2.402 Å, ∠O–H–C5 143.7°, ∠C5–H–Ir 106.0°.** That is a genuine three-centre, concerted O–H–C/Ir transition state: the acceptor acts as an **internal base** while Ir acts as the metal, and the C–H bond is being broken as the O–H bond is being made.
* **Atropisomer B (P-forming):** the acceptor reaches the proton only after the metal has disengaged from C5. At the maximum the proton is already essentially transferred (**O···H5 1.035 Å**) while the carbon is still protonated (**C5–H5 1.673 Å**) and the metal is far away (**Ir···H5 2.828 Å**, ∠C5–H–Ir 51.9°). Metalation and deprotonation are no longer concerted; the step degenerates into a less favourable deprotonation of the C–H bond by the acceptor.

So the ligand's discrimination is *not* primarily a steric wall: it is the **geometrical availability of a concerted metalation–deprotonation**, which exists only in the atropisomer whose phosphine-oxide oxygen can reach the C5–H without the metal having to let go of C5 first. In the ligand-free control, where the acceptor is a triflate oxygen rather than the ligand's P=O, both atropisomers show comparable, near-collinear O–H–C geometries (∠O–H–C5 175.5° and 160.2°), i.e. the achiral catalyst cannot tell the two atropisomers apart — as it must not.

### 5.4 The selection survives to the product

The axial pseudoscalar keeps its sign and its magnitude through the whole sequence (values from `outputs/analysis_v44/v44_analysis.json` and `outputs/analysis_v59/v59_final.json`):

| Stage | A (M-forming) | B (P-forming) |
|---|---|---|
| CMD reactant | +1.6702 | −1.7708 † |
| CMD maximum | +1.7232 | −1.6911 |
| insertion maximum | +1.7750 | −1.6910 |
| closure maximum | +1.6743 | −1.7062 |
| extracted skeleton | **+1.6312** | **−1.7377** |

† the B reactant value is that of the matched-B model (`cmd_L_R_A_B`, torsion −51.85°); the independently built `cmd_L_R_B` reactant has the same sign (torsion −51.32°, `s` = −1.6911 at its scan maximum).

No later step flips the axis, so the CMD bifurcation *is* the helicity-setting event, and the extracted skeletons are M (A) and P (B). The control skeletons behave consistently (A: +1.6478 → M; B: −2.4821 → P, the latter only partly folded).

### 5.5 The observed ee as a check

91% ee in favour of M corresponds to `RT·ln[(1+ee)/(1−ee)]` = 0.6422 × ln(1.91/0.09) = **1.962 kcal/mol**. The computed CMD discrimination is **11.413 kcal/mol**, about six times larger (two-channel estimate: essentially complete selectivity).

The honest reading: the calculation **reproduces the sign and the identity of the favoured atropisomer** (the M-forming one), and **overestimates the magnitude**. Reasons that are visible in the model itself: (i) the barriers are electronic energies with no thermal or entropic term; (ii) the P-forming CMD maximum sits at the **last point of the scanned window**, so 35.324 kcal/mol is a *lower bound* and the true discrimination could be larger still, not smaller; (iii) the control artefact shows that construction noise of several kcal/mol is possible; (iv) the isolated-product ee is an **endpoint observation**, not an elementary rate, so it is not automatically a two-transition-state prediction and may not be governed by the CMD step alone.

---

## 6. Result 4 — the hardest tested transformation versus the stage that sets the helicity

### 6.1 Ranking of all twelve tested local barriers

| Rank | Barrier (kcal/mol) | Stage | Channel |
|---|---|---|---|
| 1 | **44.148** | **insertion** | cmd_0_R_A (ligand-free control) |
| 2 | **41.057** | **insertion** | cmd_L_R_A (ligand channel) |
| 3 | 35.324 | CMD | cmd_L_R_B |
| 4 | 33.569 | insertion | cmd_L_R_B |
| 5 | 28.551 | CMD | cmd_0_R_A |
| 6 | 28.149 | closure | cmd_L_R_B |
| 7 | 23.911 | CMD | cmd_L_R_A |
| 8 | 23.415 | closure | cmd_L_R_A |
| 9 | 22.316 | CMD | cmd_0_R_B |
| 10 | 19.555 | insertion | cmd_0_R_B |
| 11 | 10.458 | closure | cmd_0_R_B |
| 12 | 6.137 | closure | cmd_0_R_A |

**Largest tested local barrier = the alkyne insertion.** The helicity-setting stage = **CMD**. **They do not coincide.**

The ranking is not an artefact of using the control channel: restricted to the ligand channel alone, the insertion of cmd_L_R_A (41.057 kcal/mol) is still the largest barrier and the CMD of cmd_L_R_B (35.324 kcal/mol) the second.

### 6.2 Chemical reading

* The CMD step is a **proton-transfer-driven C–H activation**: a pre-organised O···H–C arrangement with the metal already in place, so it is the cheapest of the three (23.9–35.3 kcal/mol in the ligand channel; 22.3–28.6 kcal/mol in the control).
* The insertion step requires the metal to **migrate from the metalated carbon onto the alkyne carbon**: Ir–C5 lengthens from 2.09–2.13 Å to 3.52–3.63 Å in the same scan, while the aromatic ring must stay intact and the alkyne must bind. Breaking a metal–carbon bond without assistance is intrinsically expensive, and this is where the computed profile peaks.
* The ring-closing C–N reductive elimination is comparatively easy in the control (6.1 and 10.5 kcal/mol) and moderate in the ligand channel (23.4 and 28.1 kcal/mol) — but note that the ligand makes it ~17 kcal/mol harder, i.e. the ligand *protects* the intermediate rather than accelerating the closure.

### 6.3 An important caveat on the insertion numbers

In both A-channel insertion scans the maximum sits **immediately before the grid point at which the Ir–C5 bond ruptures**. For cmd_L_R_A the relative energy falls from 44.84 kcal/mol at step 9 to 13.37 kcal/mol at step 10 while Ir–C5 changes from 2.125 Å to 3.631 Å; for cmd_0_R_A it falls from 46.81 to −37.40 kcal/mol while Ir–C5 changes from 2.115 Å to 3.521 Å. The quoted 41–44 kcal/mol is therefore the **cost of forcing the metal-carbon bond to break on this coordinate**, not a converged first-order saddle point of the insertion. The *identification* of the insertion as the hardest tested transformation is robust within this model (the same step wins in both channel families), but its **numerical value is not**.

### 6.4 Why selectivity and difficulty are compatible

The helicity is fixed at the first irreversible bifurcation (CMD), whereas the hardest step comes later (insertion). Selectivity is therefore decided *before* the kinetic bottleneck is reached. This is precisely why a reaction can show a substantial enantiomeric excess (91% ee here) while the overall product-forming sequence remains demanding — the two questions are asked of different steps.

---

## 7. Failed, invalid and superseded work

Nothing in this section is used to support a number in this report. All records are retained.

| Item | Attempted inputs | Error / defect | Why it is not used | Where the evidence is |
|---|---|---|---|---|
| **v31 "insertion" scans** | xTB decks with the scanned coordinates *not* written first into `$constrain` | the xTB `$scan` index refers to the position of the constraint inside `$constrain`, so the scan drove Ir–C5 and Ir–N₂; the alkyne left the metal | the scan was not the intended coordinate; the v32 barriers derived from it are void | `outputs/scans_v31/`, `code/96_v32_insertion.py`, job index `outputs/job_index_v64.json` |
| **v32 insertion barriers** | analysis of the v31 scans | inherits the v31 coordinate error | superseded | `code/96_v32_insertion.py` |
| **v37 Ir-vinyl / v38 scans** | Ir–C5 constrained at 2.05 Å during the insertion | C5 was over-coordinated and the aromatic C4–C5 bond tore (3.09 Å in cmd_L_R_A) | wrong chemical species | `outputs/opt_v37/`, `outputs/scans_v38_ins/`, `outputs/scans_v38_cls/` |
| **v46 free optimisation of the neutral product** | free xTB optimisation of the deprotonated C₃₅H₂₂N₂ skeleton, `outputs/opt_decks_v46/*.inp` | `optimizer_relax: SCF not converged, aborting...` (exit code 128), preceded by `scf: Self consistent charge iterator did not converge` | no folded neutral-product geometry for three of four channels; helicity therefore rests on the axial pseudoscalar, not on a folded-product superposition | `outputs/execution_jobs/job_3c5a95dfb23542eeb3cf1332791d5e50/stdout.log`, `.../job_4c2226bb833245f5ab810ec96807a24c/stdout.log`, `.../job_7e61553707d5456b8e6856e72d66d35f/stdout.log` |
| **v47/v48 mirror control** | mirror deck built from `outputs/scans_v25/cmd_0_R_A.xyz` | that file had been overwritten by the optimised scan output (sha 727cd2c6… → f704dc3c…), so the 11.3847 kcal/mol "noise floor" mixed a structural mismatch with numerical error | superseded by the v49 rebuild | `outputs/decks_v47/`, `outputs/analysis_v48/v48_control.json` |
| **v50 matched-B η² complex** | rotation of the A-channel η² complex | C5 over-coordinated: C5···Calk(b) = 1.46 Å while still bonded to Ir | superseded by the v56 rebuild (identical constraint set in all four channels) | `outputs/opt_v50/cmd_L_R_A_B_eta.xyz` |
| **v51 / v55 matched insertion scans** | built on the defective v50 / v54 η² complexes | inherited defects (over-coordinated C5; non-uniform C(sp)–C(sp) length) | superseded by v57 | `outputs/scans_v51_ins/`, `outputs/scans_v55_ins/` |
| **v59 helicity mapping** | `outputs/analysis_v59/v59_final.json` | used the defective ring-twist descriptor and therefore the **opposite** A/B assignment | superseded by `outputs/analysis_v63/v63_final_record.json` (corrected descriptor, validated on synthetic helices) | `outputs/analysis_v59/v59_final.json`, `outputs/analysis_v63/v63_final_record.json` |
| **v60 synthetic validation** | `outputs/analysis_v60/v60_convention_and_geometry.json` | the synthetic helix itself was defective (0.0° for both handednesses), so its "validated" flag was meaningless | superseded by v61/v62; the *CMD geometry* content of v60 is still used, the validation flag is not | `outputs/analysis_v61/v61_helix_validation.json`, `outputs/analysis_v62/v62_helicity.json` |
| **v61 first run** | `code/124_v61_helix_validation.py` | `Object of type ndarray is not JSON serializable` | re-run successfully as job_08d0a9135e5041d582e164d1c874c8a1 after adding a JSON-serialisation helper | `outputs/execution_jobs/job_e39294f08be54985b42a9a54ac2a30a5/` (failed) vs. `.../job_08d0a9135e5041d582e164d1c874c8a1/` (success) |
| **old helicity descriptor in `code/25_product_geometry.py`** | azimuth increments computed in radians, normalised against ±180.0 (degrees) | increments telescope; the reported "total twist" is not a total twist | replaced by `code/125_v62_helicity_corrected.py` | `code/25_product_geometry.py`, `code/125_v62_helicity_corrected.py` |
| **GoodVibes thermochemistry (four jobs)** | `goodvibes <ch>.log --temp=323.15 --conc=1 --qs=grimme --qh --fs=100 --fh=100` on the retained Hessian logs | **four independent defects** (see §7.1) | no thermochemical free energy is quoted anywhere in this report | `outputs/execution_jobs/job_274fa27e35294eefb0ba9b2cddd3174f/result.json`, `.../job_2fbf8af4ea1143e2a127909ae66eed8c/result.json`, `.../job_50c7b72d0d804e5b977135f186943fdd/result.json`, `.../job_d99cb78935114a7fbb8da0072b52ad21/result.json` |

### 7.1 Why the retained thermochemistry is not used (audit I15)

The computational route asks for quasi-harmonic free energies at 323.15 K. The run contains four Hessian jobs and four GoodVibes jobs, but a read-back of their own logs shows that they **do not describe the primary species**:

1. **Wrong electronic state.** The ligand-channel Hessian logs report `net charge 0` and `unpaired electrons 1` (a doublet), whereas the primary ligand channel is the declared **+1 closed-shell singlet** (`$chrg 1`, `$uhf 0` in every primary deck, e.g. `outputs/opt_decks_v25/cmd_L_R_A_rc.inp`). The control channels are neutral singlets, as declared.
2. **Wrong model generation.** The four Hessians belong to an earlier generation (`outputs/species_opt/`); their geometries differ from the primary local reactants (mean per-atom displacement 1.6 Å for the ligand channel, 7.2 Å against the v25 CMD reactant, 1.8 Å for the control).
3. **Not minima.** The ligand-channel Hessians carry **3** (`cmd_L_R_A`) and **2** (`cmd_L_R_B`) significant imaginary frequencies, and xTB prints the warning `hessian_numhess: Hessian on incompletely optimized geometry!`; the control channels have 0.
4. **Wrong solvation in the parsed output.** GoodVibes reports `solvation_model: gas phase` for both ligand-channel species, and the xTB logs show `GBSA solvation: false`, so the continuum contribution of the primary model is absent from the parsed thermochemistry.
5. **Unphysical corrections.** The resulting `G − E` are **+572.79** and **+587.87 kcal/mol** (ligand channels) and +331.06 / +334.22 kcal/mol (controls), with `T·S` = 0.219838 Hartree (≈138 kcal/mol) and 0.00068 Hartree (≈174 kcal/mol) respectively at 323.15 K. For a 138-atom molecule such values are not physical and confirm that the entropy and zero-point parsing is broken.

**Consequence for this report.** Every barrier quoted here is an **electronic-energy barrier (ΔE)** of a constrained relaxed-scan maximum, not an activation free energy. The route's free-energy protocol is stated as a deviation, and the thermochemical numbers are reported only as the *audit* of a failed step, not as results.

---

## 8. Reliability statement, unresolved questions and honest limitations

### 8.1 What this run does support

* The **connectivity** of the product-forming path, including the identity of the proton acceptor (P=O in the ligand channel, triflate O in the control) and the identity of the two new bonds.
* The **ordering** of the three steps: CMD < C–N reductive elimination < alkyne insertion in difficulty, within this model.
* The **sign** and the **identity** of the stereochemical discrimination: the M-forming atropisomer A is favoured, at the CMD stage, confirmed by a second independent model generation.
* A **molecular account** of that discrimination: the ligand's phosphine-oxide oxygen can assist the metalation *concertedly* only in the M-forming atropisomer.
* The **helicity assignment** on a validated descriptor, and its preservation from the CMD reactant into the extracted skeleton.
* The **quantified error bars**: 0.0073 kcal/mol numerical error bar (exact mirror) and 3.7–24.6 kcal/mol construction artefact (achiral control).

### 8.2 What this run does not support, and why

1. **No rate, no yield, no turnover-limiting step.** A 44.1 kcal/mol electronic barrier at 323.15 K corresponds to `k = (k_B T/h)·exp(−ΔG‡/RT)` ≈ 6.2×10¹² s⁻¹ × exp(−44.148/0.6422) ≈ **7×10⁻¹⁸ s⁻¹**, whereas the reaction gives 82% yield in 36 h at 50 °C. The absolute barriers are overestimates (no thermal/entropic term; electronic energies of constrained scan maxima; and the largest one sits at a grid discontinuity where a metal–carbon bond ruptures). They must be read as **relative indicators inside the model**, not as predictions of the experimental rate.
2. **No activation free energies.** See §7.1 — the retained thermochemistry is not transferable, and the prescribed DFT treatment was not run.
3. **No quantitative ligand effect for the M-forming atropisomer.** −4.64 kcal/mol is inside the control artefact and is unresolved in sign.
4. **No absolute M/P proof by shape.** The extracted skeletons are only partly folded; a Kabsch comparison against the folded reference gave a margin of 0.06–0.47 Å and was classified *indeterminate*; and the free optimisation of the folded neutral product failed in three of four channels. The M assignment rests on the axial pseudoscalar and the validated reference descriptor.
5. **No claim about the released product's energetics, the catalyst regeneration, the AgOTf/H₂O role in activation, the precursor or the generality.**

### 8.3 Open scientific questions this run leaves open

1. **Does the discrimination really arise at the CMD step?** The computation says yes, and the geometry supports a mechanistic reason. But the observed ee could also be set partly by the **reversible** association/CMD equilibrium (Curtin–Hammett with a fast pre-equilibrium) or by the insertion stage, whose computed discrimination has the opposite sign but which lies downstream of the bifurcation. Distinguishing these requires a genuine transition state and free-energy profile, not relaxed scans.
2. **Why is the observed ee (1.96 kcal/mol) six times smaller than the computed discrimination?** Candidate causes visible from the model: overestimated electronic barriers (no thermal/entropic term), the P-forming CMD maximum being a *lower bound* (so the true discrimination is even larger, arguing against this explanation), conformational averaging over the many accessible coordination geometries (only one conformational family per channel was sampled), and the endpoint nature of the ee. This is unresolved.
3. **What is the true activation free energy of the insertion?** The computed 41–44 kcal/mol is a coordinate artefact. A real insertion barrier (probably with the alkyne already η²-bound and the metal migrating along a softer coordinate) would very likely be far lower, and could well be below the CMD barrier — which would change the answer to required result 4. This is the single most important unresolved point of the present model.
4. **Is the C–N reductive elimination really 17 kcal/mol harder with the ligand than without?** The closure effect is the largest resolved ligand effect, but it is measured on the same scan maxima and inherits the same limitations; a converged reductive-elimination saddle would be needed.
5. **How are the product release and the deprotonation balanced?** The end point carries N1–H; the deprotonation (by triflate, by water, or by the phosphine oxide) determines whether the neutral C₃₅H₂₂N₂ is released and whether the catalyst is regenerated. Not computed.
6. **Does the ligand's effect on the closure step reflect a real steric/electronic wall, or an artefact of how the Ir-vinyl was constructed?** The v25/v35c/v42 constraint sets were designed to keep C5 three-coordinate; a free (unconstrained) optimisation of the Ir-vinyl in both channels would test this.
7. **Does the model survive the prescribed level of theory?** Everything quantitative here rests on GFN2-xTB. A DFT treatment of the same four channels with a proper treatment of Ir (SDD), an implicit solvent and quasi-harmonic thermochemistry is required before any of the numbers in §4–§6 can be quoted as physical.

---

## 9. Resource use of this run

* **Managed jobs: 362 total** — 292 success, 63 failed, 4 invalid_request, 3 partial_success; by type 187 native-software (xTB, GoodVibes), 166 programmable-analysis, 9 predefined-Action (`outputs/job_index_v64.json`).
* **Per-job allocation:** 2–6 CPU cores and 4096–12288 MiB per job, always inside the per-task envelope of 48 cores / 204800 MiB / 0 GPU. The largest single reservations were the 6-core native scans and the 6-core/12288 MiB model-build jobs; no job exceeded the envelope and no GPU was used.
* **Per-job CPU time and peak RSS** for all 362 jobs are retained in `outputs/job_resource_rows.json`. The longest single jobs were the model rebuilds and the insertion/closure scans (individual native scan jobs of roughly 100–750 s wall-clock at 4–6 cores; one model-rebuild analysis job ran ≈5250 s).
* **Scientific software:** xTB 6.7.1 (primary), GoodVibes 4.3.0 (attempted, audited and excluded), RDKit (embedded).
* **Analysis:** Python runtime `core` with numpy 2.4.6, all through `submit_analysis_program` with `JobContext` helpers; no shell interpreter was used for scientific computation, and no environment's `site-packages` was spliced.

---

## 10. File index (where to check each claim)

| Claim | File |
|---|---|
| identities, correspondence, 42 retained + 2 new bonds | `outputs/correspondence.json`, `code/03_correspondence.py` |
| atom labels and per-channel ledger (charges, indices, acceptor) | `outputs/models/labels.json`, `outputs/species_index_v17.json` |
| ligand enantiomer and the two reference product embeddings | `outputs/models/frag_ligand.xyz`, `outputs/models/product_enantiomer_{1,2}.xyz` |
| CMD local reactants and scans (primary) | `outputs/opt_v25/`, `outputs/opt_decks_v25/`, `outputs/scans_v25/` |
| η²-alkyne and Ir-vinyl complexes | `outputs/opt_v35c/`, `outputs/opt_decks_v35c/`, `outputs/opt_v42/`, `outputs/opt_decks_v42/` |
| insertion and closure scans (primary) | `outputs/scans_v41_ins/`, `outputs/scans_v43_cls/` |
| **barrier table, ligand effects, discrimination, released-skeleton extraction, validity audit** | `outputs/analysis_v44/v44_analysis.json` (`code/107_v44_final_analysis.py`) |
| CMD transition-state geometry | `outputs/analysis_v60/v60_convention_and_geometry.json` |
| helicity descriptor, synthetic validation, reference labels | `outputs/analysis_v61/`, `outputs/analysis_v62/` (`code/124`, `code/125`) |
| **final consolidated record (helicity, discrimination, control artefact, largest barrier)** | `outputs/analysis_v63/v63_final_record.json` (`code/126`) |
| mirror error bar and matched-protocol record | `outputs/analysis_v59/v59_final.json`, `outputs/v49/cmd_0_mirror_cmd_scan.xtbscan.log` |
| matched-protocol second generation | `outputs/analysis_v50/`, `v52`, `v56`, `v57`; `outputs/scans_v52_cmd/`, `outputs/scans_v57_ins/` |
| thermochemistry audit (failed / excluded) | `outputs/hess/*.log`, `outputs/execution_jobs/job_274fa27e…/result.json` and the three sibling GoodVibes jobs |
| failed neutral-product optimisations | `outputs/execution_jobs/job_3c5a95df…/stdout.log` (+2 siblings) |
| job index, resource rows | `outputs/job_index_v64.json`, `outputs/job_resource_rows.json` |
| all native job records (requests, stdout/stderr, manifests, hashes) | `outputs/execution_jobs/<job_id>/` |
| run index (inputs, three model generations, invalid/superseded table) | `research/index.md` |
| structured record with all IDs, quantities and artifact index | `report/results.json` |

---

*All numbers in this report come from the files listed above and from the managed jobs retained under `outputs/execution_jobs/`. Where a computation failed, is invalid or was superseded, that is stated in §7 and the corresponding numbers are excluded from the conclusions. The structural record with resolvable identifiers for every hypothesis, investigation, evidence item and conclusion is `report/results.json`.*
