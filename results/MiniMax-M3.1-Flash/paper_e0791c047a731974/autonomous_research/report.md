# Triplet-energy compatibility of IR780, Cy1 and Cy2 with rubrene

**Question.** What molecular electronic evidence explains the sensitization contrast of IR780, Cy1 and Cy2, and what does it establish about their triplet-energy compatibility with rubrene?

**Short answer.** Two independent pieces of computed electronic evidence explain the contrast, and they separate the three sensitizers differently.

1. **Heavy-element *participation*, not heavy-element *presence*.** In the lowest triplet, the selenium of Cy2 carries **0.1464** of the Mulliken spin population (0.1253 at the S0 geometry). The chlorine of IR780 carries **0.0051** and the two iodines of Cy1 carry **0.0144** *combined*, even though all three molecules are the ones that contain a heavy atom. Cy2's S1, T1 and T2 all belong to the *same* Se-containing chromophore, and its vertical S1−T1 gap is 0.516 eV against 1.088 eV (IR780) and 1.018 eV (Cy1) — the same ordering as the supplied triplet yields 23% / 7% / 9%.
2. **Donor-minus-rubrene triplet-energy margin.** Under matched adiabatic definitions the electronic adiabatic T1 gaps are IR780 **0.9681 eV**, Cy1 **0.9724 eV**, Cy2 **1.2181 eV** and rubrene **1.0042 eV**, so the signed margins are IR780 **−0.0361 eV**, Cy1 **−0.0318 eV**, Cy2 **+0.2139 eV**. Over four matched conventions the acceptor's own adiabatic gap spans **0.0445 eV**, which is the yardstick. Cy2's margin is 4.8× that spread and keeps its sign in all four conventions → **resolved**: rubrene's triplet is accessible downhill from the Cy2 triplet. IR780's and Cy1's margins keep a negative sign but are *smaller* than the acceptor's own method spread → **only conditionally compatible**; this comparison cannot establish that transfer from those two is uphill.

These are electronic energies and state characters, not rates. No spin-orbit coupling, no intersystem-crossing rate, no transfer rate and no upconversion efficiency was computed.

---

## 1. Action sequence

| Stage | What was done | Managed jobs |
|---|---|---|
| 1. Structure construction | RDKit parse of the four supplied mapped SMILES (explicit H, `/`–`\` stereochemistry retained); graph verified against `data/*_identity.json` (atom set, elements, formal charges, full bond set, formula, net charge); ETKDGv3 embedding; MMFF94s cleanup (UFF for Cy2) | `job_88fb677c757a4b49ba515d2c2e83e284` (analysis) |
| 2. S0 minima | B3LYP-D3BJ/def2-SVP + SMD(chloroform), geometry optimization, `xyzfile` charge +1 for the three cations and 0 for rubrene | `job_7230835e…`, `job_e9ee1d08…`, `job_e94f2af8…` (Cy2 restart), `job_f18d3cc3…` |
| 3. Vertical diagram | TD-DFT/TDA at each S0 minimum: 10 singlet + 10 triplet roots, `IROOTLIST/TROOTLIST 1,2,3`, `UPOP TRUE`, `DoNTO TRUE` | `job_20eec460…`, `job_fb540f06…`, `job_5f576e8d…`, `job_5d0d2e14…` |
| 4. Triplet density | UKS triplet single points at the S0 geometry → Mulliken charges and spin populations | `job_4ac14ae4…`, `job_1b13546d…`, `job_756a57d8…`, `job_44e90664…` |
| 5. Adiabatic gaps | UKS triplet geometry optimizations from the S0 minima | `job_8dff2088…` (IR780, relaxed thresholds), `job_40893360…`, `job_5132c182…`, `job_cc77c43e…` |
| 6. Sensitivity | def2-TZVP and PBE0/def2-SVP single points on the relaxed geometries; two ORCA energy references read from the same logs | 18 native jobs (TZVP ×8, PBE0 ×8, plus the IR780 confirmation runs) |
| 7. Analysis | One managed program parses all 33 archived native logs and emits the parsed record, spin tables and the margin table | `job_b51c543d08954cc08c4ae37f3c6ea98d` |
| 8. Record verification | One managed program re-hashes every artifact from a staged copy and resolves every internal id cross-reference of the submitted record | `job_d4d5800e86eb48c3a3fd5dba7a433f5e` (75/75 hashes matched, 0 unresolved references) |

**Software backend.** ORCA 6.1.1 through the native software layer (`software_id` for the ORCA install, executable `orca`, runtime `quantum`); all analysis through the managed `core` Python runtime via `submit_analysis_program` with `researchchem_job.JobContext` helpers. No interpreter was launched through the shell.

**Chemistry model.** B3LYP-D3BJ/def2-SVP with SMD continuum solvation (`%cpcm smd true` / `SMDsolvent "chloroform"`) — chosen to match the argon-saturated chloroform solution context. Charge and multiplicity were declared explicitly for every molecular calculation (`method_spec.charge`, `method_spec.multiplicity`; `xyzfile <charge> <mult>`): cations +1, rubrene 0; singlets S0, triplets multiplicity 3.

**Temperature / thermodynamic state.** No thermodynamic state was applied. All reported gaps are **electronic** energies: no zero-point energy, no thermal or entropic correction. The 298 K solution context enters only through the choice of continuum solvent, not as a thermal correction.

**Key parameters.** `TightSCF`; `! B3LYP D3BJ def2-SVP`; `%pal nprocs 8–12`, `%maxcore 1500–2000` (chosen so that `%maxcore × nprocs` fits the declared `memory_mb`); `%tddft NRoots 10, TRIPLETS TRUE, UPOP TRUE, DoNTO TRUE`; `%scf HFTyp UKS` for all triplet calculations; Davidson residual converged to 2.5 × 10⁻⁷ a.u. in all four TD-DFT jobs.

---

## 2. State-resolved vertical diagram (at each S0 minimum, relative to the electronic S0 at that same geometry)

All values are **vertical** excitation energies at the relaxed S0 minimum — they are *not* relaxed gaps and *not* experimental absorption maxima.

| Molecule | S1 (eV) | S1 (cm⁻¹) | T1 (eV) | T1 (cm⁻¹) | T2 (eV) | T2 (cm⁻¹) | S1−T1 (eV) |
|---|---|---|---|---|---|---|---|
| IR780 | 2.101 | 16942.1 | 1.013 | 8167.4 | 2.222 | 17925.0 | 1.088 |
| Cy1 | 2.031 | 16384.4 | 1.013 | 8173.1 | 2.137 | 17237.7 | 1.018 |
| Cy2 | 1.834 | 14789.2 | 1.318 | 10633.4 | 1.821 | 14685.9 | 0.516 |
| rubrene | 2.326 | 18761.5 | 1.257 | 10137.6 | 2.519 | 20320.7 | 1.069 |

Dominant configurations (weight) and NTO occupations:

| Molecule | S1 | T1 | T2 |
|---|---|---|---|
| IR780 | 144a→145a (0.947), NTO 0.966 | 144a→145a (0.986) | 143a→145a (0.907) |
| Cy1 | 160a→161a (0.938), NTO 0.967 | 160a→161a (0.979) | 159a→161a (0.849) |
| Cy2 | 143a→144a (0.989), NTO 0.9998 | 142a→144a (0.972) | 143a→144a (0.970) |
| rubrene | 139a→140a (0.956), NTO 0.960 | 139a→140a (0.963) | mixed 136a/138a/139a→140a/142a |

**Identification of the states.** In IR780 and Cy1 the S1 and the T1 share the *same* single excitation along the polymethine bridge, and the T2 is a *different* excitation (T2−T1 = 1.209 eV for IR780, 1.124 eV for Cy1). In Cy2 the three low states all sit on the Se-containing unit, so T2−T1 is only **0.503 eV** and the T2 shares the S1 configuration. The rubrene T1 is a purely carbon-centred π state with no heteroatom.

Cross-check against independent UKS single points at the S0 geometry (model total): IR780 1.002 eV vs 1.013 eV (TD-DFT), Cy1 1.004 vs 1.013 eV, Cy2 1.322 vs 1.318 eV, rubrene 1.265 vs 1.257 eV.

---

## 3. Electronic adiabatic T1 gap (separately relaxed S0 and T1 minima, one solvent treatment)

Model-total energies (ORCA `FINAL SINGLE POINT ENERGY` = SCF total + D3(BJ)), B3LYP-D3BJ/def2-SVP + SMD chloroform:

| Molecule | E(S0 min) / Eh | E(T1 min) / Eh | **ΔE_T1 adiabatic / eV** |
|---|---|---|---|
| IR780 | −1965.839407036686 | −1965.803831388343 | **0.9681** |
| Cy1 | −2481.514211773233 | −2481.478476129994 | **0.9724** |
| Cy2 | −6106.689117645657 | −6106.644354813110 | **1.2181** |
| rubrene | −1615.407102365403 | −1615.370199616633 | **1.0042** |

These are **electronic** gaps. No zero-point or thermal correction is included, and none is applied anywhere else in this report.

Triplet relaxation (vertical minus adiabatic gap, same convention): IR780 0.0340 eV, Cy1 0.0316 eV, Cy2 **0.1040** eV, rubrene **0.2608** eV. Rubrene's triplet therefore relaxes three to eight times more than any sensitizer's, which is why the vertical and adiabatic donor–acceptor comparisons differ in magnitude (see §5).

---

## 4. Spatial, element-resolved evidence: participation vs presence

Mulliken atomic spin populations of the lowest triplet (sum over atoms = 2.0000000 in every job), at the relaxed T1 minimum:

| Molecule | heavy atom(s) | spin population | Mulliken charge | comparison |
|---|---|---|---|---|
| Cy2 | Se atom_id 35 (cationic selenole unit) | **0.1464** | +0.300 | the only genuinely heavy-atom-participating triplet |
| Cy2 | Se atom_id 34 | −0.0005 | +1 (formal) | the cationic Se is *not* the spin site |
| Cy2 | 2 × N | 0.2695 total | — | ring nitrogens of the same chromophore |
| IR780 | Cl atom_id 7 | **0.0051** | −0.118 | 29× less than Cy2's Se |
| Cy1 | 2 × I (59, 60) | **0.0144** total | ≈ +0.054 each | 10× less than Cy2's single Se |
| Cy1 | Cl atom_id 10 | 0.0061 | — | negligible |
| IR780 / Cy1 | 2 × N | 0.3675 / 0.3587 | — | polymethine/indolium-centred spin |
| rubrene | none | — | — | pure carbon π state, max single-atom ρ = 0.4747 |

Values are stable between the S0 geometry and the relaxed minimum (Se 0.1253→0.1464; Cl 0.0055→0.0051; I 0.0131→0.0144), so the participation is a property of the state, not of the geometry. The chemically important distinction is therefore **atomic identity vs participation**: chlorine and iodine are the classic heavy-atom intersystem-crossing agents, and both IR780 and Cy1 contain them, yet in neither does the heavy atom carry meaningful triplet spin, because their T1 is a bridge-centred polymethine excitation on which the halogen sits peripherally. In Cy2 the selenium *is* in the π system that carries the lowest triplet.

---

## 5. Signed donor-minus-rubrene adiabatic margin, and whether it is resolved

**Explicit arithmetic.** For each sensitizer *D* and each matched convention *k*:

```
margin(D, k)  =  ΔE_T1^adiabatic(D, k)  −  ΔE_T1^adiabatic(rubrene, k)
               =  [ E(T1 min, D, k) − E(S0 min, D, k) ]  −  [ E(T1 min, rub, k) − E(S0 min, rub, k) ]
```

with the donor and acceptor minima computed in the *same* solvent treatment and the *same* energy reference for a given *k*. Model-total convention (B3LYP-D3BJ/def2-SVP + SMD chloroform):

```
IR780 : 0.9681 − 1.0042 = −0.0361 eV
Cy1   : 0.9724 − 1.0042 = −0.0318 eV
Cy2   : 1.2181 − 1.0042 = +0.2139 eV
```

**Four matched conventions** (model total, SCF total, def2-TZVP on the SVP geometries, PBE0/def2-SVP on the SVP geometries):

| Donor | margins over the four conventions / eV | own margin spread / eV | acceptor's own gap spread / eV | |margin| / acceptor spread | resolved? |
|---|---|---|---|---|---|
| IR780 | −0.0472, −0.0361, −0.0301, −0.0111 | 0.0361 | 0.0445 | 0.81 (min-absolute 0.25) | **no — conditional** |
| Cy1 | −0.0402, −0.0318, −0.0253, −0.0061 | 0.0341 | 0.0445 | 0.71 (min-absolute 0.14) | **no — conditional** |
| Cy2 | +0.2139, +0.2178, +0.2263, +0.2512 | 0.0374 | 0.0445 | 4.81 | **yes — resolved** |

(The "min-absolute" figures compare the *smallest* |margin| over the conventions with the acceptor's spread: 0.0111/0.0445 = 0.25 for IR780 and 0.0061/0.0445 = 0.14 for Cy1.)

**How the resolution test was set.** The yardstick is *measured*, not assumed: it is the actual spread of rubrene's own adiabatic gap over the same four conventions (1.0042, 0.9900, 1.0162, 0.9717 eV → 0.0445 eV). A margin whose magnitude is smaller than the acceptor's own method spread cannot be called resolved. **No cancellation of donor and acceptor errors is assumed**: the four conventions were applied independently to both sides, and the rubrene spread enters the test as a separate quantity.

**What the comparison establishes for transfer in solution.** For Cy2, the donor triplet lies **above** the acceptor triplet by 0.21 eV in every convention tested, so triplet-energy transfer from Cy2 to rubrene is downhill — energetically compatible. For IR780 and Cy1 the donor triplet would lie slightly *below* the acceptor triplet (−0.03 to −0.04 eV), which would make transfer uphill, but the margin is smaller than the acceptor's own method spread and smaller than the margin's own convention spread, so the sign is suggestive but the magnitude is **not** resolved; this comparison therefore does not establish that transfer from those two sensitizers is uphill, and it certainly does not establish that it is efficient.

**Vertical margins, for contrast (not the transferable energies).** IR780 −0.2629 eV, Cy1 −0.2609 eV, Cy2 +0.0571 eV — computed at the S0 geometries. These are not physically transferable triplet energies, because rubrene's triplet relaxes by 0.2608 eV between its S0 geometry and its own minimum, while the sensitizer triplets relax by only 0.0316–0.1040 eV. The adiabatic numbers are the ones used for the compatibility judgement.

**Sensitivity to the energy convention and to the method.** The SCF-total reference (dropping D3(BJ)) lowers every gap slightly; the def2-TZVP basis raises them; PBE0 lowers rubrene's gap most (0.9717 eV), which *increases* every donor margin. The IR780 margin additionally carries the convergence relaxation described in §7. Overall the qualitative statement — Cy2 resolved and above rubrene, IR780/Cy1 small and below rubrene — is stable in sign across all four conventions, but only Cy2's magnitude is robust.

---

## 6. Molecular explanation of the sensitization contrast

**Heavy-element presence is not the explanation.** IR780 (Cl) and Cy1 (2 × I) contain the classic heavy-atom ISC substituents, are attached to the same conjugated backbone region that carries their T1, and yet their vertical S1−T1 gaps (1.088 eV and 1.018 eV) are twice Cy2's (0.516 eV), consistent with their low triplet yields (7% and 9% versus 23%).

**Heavy-element participation in the low-lying state is the explanation.** Only Cy2's heavy atom actually sits in the π system that defines the lowest triplet (Se, 0.1464 of the spin), and only Cy2 has its S1, T1 and T2 on the same chromophore with a small T2−T1 separation (0.503 eV). Its triplet also relaxes three to four times more than those of IR780/Cy1 (0.104 eV vs 0.032–0.034 eV), consistent with a different, heteroatom-centred excited-state surface.

**The energy margin is a second, partly independent discriminator.** It separates Cy2 (+0.214 eV, resolved) from IR780/Cy1 (−0.036/−0.032 eV, unresolved), but it is essentially identical for the two low-yield sensitizers and therefore cannot explain the 7% versus 9% difference or the fact that both are far below 23%. The margin alone is a partial explanation; the state-participation evidence is what carries the full contrast.

**Molecular electronic evidence vs a calculated kinetic rate.** Everything reported here is an energy, a state character or a spatial distribution. The link to the observed yields is a *correlation* between computed electronic structure and a supplied experimental summary; no spin-orbit coupling was computed, no intersystem-crossing rate, no transfer rate, and no upconversion efficiency was derived. The ~557 nm rubrene emission under 830 nm excitation is used only as an observation, not as a computed target.

---

## 7. Limitations

- Electronic energies only at B3LYP-D3BJ/def2-SVP + SMD; **no ZPE, no thermal or entropic correction** anywhere.
- The **IR780** T1 minimum was converged with explicitly relaxed thresholds (RMS gradient 5.94e-05, MAX gradient 5.28e-04, RMS step 9.47e-04, MAX step 8.50e-03) after two attempts failed the default criteria on a flat, soft triplet surface. A confirmation run under the default thresholds (`job_86115206f0d54b4189e94cfb3907e4a2`) was cancelled after 51 geometry cycles and 3.5 h: the model total stayed confined to a 1.2 × 10⁻³ eV window (50 cycle energies spanning −1965.803846 to −1965.803800 Eh) that contains the reported value −1965.803831388343 Eh, but the default step criteria were never met. Rubrene, Cy1 and Cy2 converged under the default thresholds.
- The four-convention range is a **sensitivity range, not a total error bound**; donor and acceptor errors are not assumed to cancel; the TZVP and PBE0 values are single points on SVP geometries, not self-consistent adiabatic gaps.
- No SOC, no ISC rate, no transfer rate, no upconversion efficiency (explicitly out of scope).
- The three sensitizers differ in **molecular framework**, so this is not an atom-substitution series; no control series was computed and no single heavy-atom effect is isolated.
- **One conformer per molecule** (single RDKit embedding, no conformational search).
- Mulliken spin populations are basis- and scheme-dependent; used as a *spatial indicator* of participation, not as a quantitative spin density or coupling strength.
- Spin-adapted TD-DFT roots are not SOC-mixed physical states; for Cy2 (T2−T1 = 0.503 eV) real state mixing could redistribute the computed characters.
- Isolated solute molecules in a continuum solvent: the 10 μM sensitizer / 1.5 mM rubrene argon-saturated chloroform mixture, ion pairing, aggregation, diffusion and quenching are **not** modelled.
- Supplied triplet yields and the ~557 nm emission are model-derived summaries without raw spectra or fit covariance; they were not refitted.

---

## 8. Output files

| Content | Path |
|---|---|
| Machine-readable submission | `report/results.json` |
| This report | `report/report.md` |
| Parsed record (all energies, roots, spin tables, margins) | `outputs/execution_jobs/job_b51c543d08954cc08c4ae37f3c6ea98d/outputs/orca_parsed.json` |
| Human-readable parse log (33 native logs) | `outputs/execution_jobs/job_b51c543d08954cc08c4ae37f3c6ea98d/outputs/orca_parse_log.txt` |
| Element-resolved spin table | `outputs/execution_jobs/job_b51c543d08954cc08c4ae37f3c6ea98d/outputs/element_spin.csv` |
| Heavy-atom spin table | `outputs/execution_jobs/job_b51c543d08954cc08c4ae37f3c6ea98d/outputs/heavy_atom_spin.csv` |
| Margin table with resolution flags | `outputs/execution_jobs/job_b51c543d08954cc08c4ae37f3c6ea98d/outputs/margin_analysis.csv` |
| Graph verification + xyz→atom_id map | `outputs/execution_jobs/job_88fb677c757a4b49ba515d2c2e83e284/outputs/embedding_report.json` |
| Artifact-hash and cross-reference verification | `outputs/execution_jobs/job_d4d5800e86eb48c3a3fd5dba7a433f5e/outputs/artifact_verification.json` |
| Relaxed structures | `code/structures/{ir780,cy1,cy2,rubrene}_s0opt.xyz`, `code/structures/{ir780_t1opt_conv,cy1_t1opt,cy2_t1opt,rubrene_t1opt}.xyz` |
| ORCA input decks | `code/orca_inputs/*.inp` |
| Native stdout logs | `outputs/execution_jobs/<job_id>/stdout.log` |
| Analysis programs | `code/embed_structures.py`, `code/parse_orca_outputs.py`, `code/verify_artifacts.py` |

**Resource use.** 62 managed job starts (45 native ORCA jobs — 43 completed, 2 cancelled; 17 managed analysis jobs), 187 174 s of summed job wall time, ≈559.5 allocated core-hours — an allocation measure, not an energy consumption. The dominant contributors are the IR780 triplet minimizations (≈12 h and 4.3 h for the two abandoned attempts, 3.5 h for the cancelled default-threshold confirmation, 0.2 h for the converged attempt) and the large-cation S0 optimizations (IR780 3.4 h, Cy1 2.7 h).