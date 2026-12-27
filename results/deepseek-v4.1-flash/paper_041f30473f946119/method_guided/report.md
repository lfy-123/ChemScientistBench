# Molecular excited-state account of the delayed emission of BO-QAD and its four binary films

**Task** `paper_041f30473f946119` - research mode `paper_reproduction`.
All numbers below are calculated values unless explicitly labelled *observed (supplied)*.

---

## 1. Direct answer

The observations are explained by **one and the same excited-state motif acting at two length scales: a charge-transfer (CT) state in which the BO-QAD fused-diketone unit is the acceptor, paired with a triplet of the same CT character lying within a few hundredths of an electronvolt of it.**

**Isolated emitter (BO-QAD, C46H36BNO4, charge 0, singlet).**
BO-QAD has an intrinsic donor-acceptor architecture: a 29-heavy-atom B/O-carbazole ring system (atoms 0-24, 48-51) joined through the C24-C25 bond to a 23-heavy-atom fused-diketone acceptor (atoms 25-47). Its S1 is an **intramolecular** donor-to-acceptor CT state:

| quantity (PBE0/def2-SVP, r2SCAN-3c geometry, 0 K vertical, gas phase) | value |
|---|---|
| S1 vertical energy | **3.145 eV** (394.2 nm), f = 0.0132 |
| S1 dominant configuration / NTO weight | 177a -> 178a, w = 0.974, n = 0.996 |
| S1 hole / electron fragment populations | 97.6 % donor -> 2.1 % donor (i.e. 97.9 % acceptor) |
| S1 CT character index | **0.955** |
| Lowest triplet T1 | 2.651 eV, **local acceptor 3-pi-pi\*** (CT index 0.008) |
| Triplet of the *same CT character*, 3CT | 3.101 eV |
| **Delta-E(S1 - 3CT)** | **0.044 eV** (the RISC-relevant gap) |
| Delta-E(S1 - T1) | 0.494 eV (this is *not* the RISC gap) |

The 0.044 eV singlet-triplet gap between the two CT states is what allows reverse intersystem crossing and therefore delayed fluorescence. The 0.494 eV gap to the lowest (local) triplet is a different, much larger number and must not be quoted as the TADF gap. The near-degeneracy is stable to basis set (Delta-E(S1-3CT) = 0.013 eV at PBE0/def2-TZVP) and to the inter-ring twist (0.011 eV for the second converged conformer with a 42.03 deg rather than 23.26 deg donor-acceptor plane angle).

**Binary systems.** When a donor partner is stacked on the BO-QAD diketone unit, a **new intermolecular partner-to-BO-QAD CT state becomes S1**, at lower energy than the lowest excitation of either isolated component. This single state explains both the red shift/broadening (an intermolecular CT absorbs and emits below both components) and the persistence of delayed emission in all four films (its 3CT partner is again the lowest triplet):

| partner | S1 (PBE0) / eV | CT index | hole -> electron fragment % | f | Delta-E(S1-T1) / eV | *observed peak* / nm |
|---|---|---|---|---|---|---|
| m-MTDATA | **1.932** | 1.000 | 100 % partner -> 97.7 % BO-QAD acc. | 1.6e-5 | **0.000** | *671* |
| TAPC | **2.120** | 0.999 | 100 % -> 97.8 % | 1.8e-5 | **0.001** | *590* |
| DMAC-DPS | **2.482** | 0.999 | 99.9 % -> 97.7 % | 6.1e-4 | **0.001** | *552* |
| TCTA | **2.621** | 1.000 | 100 % -> 98.2 % | 5.9e-5 | **0.000** | *578* |

**Partner dependence.** Using the declared alignment convention
**D = E(BO-QAD acceptor-localised LUMO) - E(partner-localised HOMO)** within one pair SCF (an orbital-energy separation, *not* a driving force, Gibbs energy or barrier):

| partner | H_P (partner) / eV | L_A (BO-QAD acc.) / eV | **D / eV** | S1(CT) / eV | *observed peak / eV* |
|---|---|---|---|---|---|
| m-MTDATA | -4.666 | -2.402 | **+2.264** | 1.932 | *1.848* (671 nm) |
| TAPC | -4.978 | -2.403 | **+2.575** | 2.120 | *2.101* (590 nm) |
| TCTA | -5.463 | -2.451 | **+3.012** | 2.621 | *2.145* (578 nm) |
| DMAC-DPS | -5.471 | -2.432 | **+3.039** | 2.482 | *2.246* (552 nm) |

The order of **D reproduces the observed redness order exactly** (m-MTDATA > TAPC > TCTA > DMAC-DPS), because essentially the whole spread of D comes from the partner occupied level (0.805 eV range) while the BO-QAD acceptor level stays within 0.05 eV. Pearson correlations: r(D, S1_CT) = **0.9732**, r(D, observed) = **0.9239**, r(S1_CT, observed) = 0.8229; fitted slope of S1_CT on D = 0.8313, mean offset S1_CT - observed = **+0.204 eV** (max +0.476 eV, TCTA).

**What transfers across the series and what does not.** That an intermolecular CT state forms, that it is the lowest singlet and that its 3CT partner is the lowest triplet *does* transfer to all four partners. Two features do **not** transfer: (i) the calculated response is roughly twice too steep (computed slope 0.831 vs observed 0.420; computed spread 0.689 eV vs observed 0.398 eV); (ii) the TCTA/DMAC-DPS sub-ordering is inverted, because their partner HOMOs differ by only 0.008 eV - below the resolution of the frontier-level comparison. Absolute CT energies are **strongly functional-dependent**: CAM-B3LYP raises S1 by 1.3-1.5 eV and opens Delta-E(S1-T1) to 0.45-0.79 eV on identical geometries, and for TCTA even moves the CT state above a local excitation.

---

## 2. Action sequence, software, methods and key parameters

All scientific computation ran as observable managed jobs (native ORCA jobs, or agent-authored analysis programs with declared inputs/outputs). No shell numerical work was performed.

| # | Step | Tool / job | Method and settings |
|---|---|---|---|
| 1 | Identities, conformers | analysis program `job_d9d2c882a72941f69e290423138b1842` | RDKit 2025.9.5, ETKDGv3 (seed 20261207, 24 requested, prune RMS 0.5 A), MMFF94, RMSD clustering 0.75 A; formula check against supplied identities |
| 2 | Ground-state minima | 6 native ORCA jobs (`job_dd246925...`, `job_82f10e33...`, `job_2a259637...`, `job_e30a7352...`, `job_ff406420...`, `job_0e602380...`) | ORCA 6.1.1, **r2SCAN-3c**, `Opt TightOpt`, gas phase, charge 0 / multiplicity 1 |
| 3 | Monomer excited states | 8 native ORCA jobs (`job_62422771...`, `job_648408c2...`, `job_c26a9c69...`, `job_83390a58...`, `job_e1004fc7...`, `job_9b94250f...`, `job_b6bc0764...`, `job_ffebb434...`) | TDA-DFT on the r2SCAN-3c minima; singlets **and** triplets in one job (`Triplets true`), 10 roots each, `ETol/RTol 1e-6`, `DoNTO true`; PBE0/def2-SVP RIJCOSX def2/J (all), PBE0/def2-TZVP (BO-QAD), CAM-B3LYP/def2-SVP (BO-QAD), PBE0/def2-SVP (BO-QAD conf1) |
| 4 | Association models | analysis program `job_f31c520ada5b440691f0dc15c430afa9` | one declared 1:1 motif (section 3); ORCA fragment labels 1 = BO-QAD donor, 2 = BO-QAD diketone acceptor, 3 = partner |
| 5 | Pair excited states | 4 native ORCA jobs (`job_9c72a8c1...`, `job_9a50c2c3...`, `job_aba78fd5...`, `job_86a4d094...`) | PBE0/def2-SVP TDA, 6 singlet + 6 triplet roots, NTOs, Loewdin fragment populations per MO/state |
| 6 | Range-separated sensitivity | 4 native ORCA jobs (`job_dd24503b...`, `job_8d616171...`, `job_1cdfdd83...`, `job_b3402835...`) | CAM-B3LYP/def2-SVP on the identical pair geometries (m-MTDATA with 10 roots) |
| 7 | Separation scan | 3 native ORCA jobs (`job_04f104c4...`, `job_dc63b4b8...`, `job_e87fee5b...`) | m-MTDATA partner rigidly shifted +1.0/+2.0/+3.0 A along the BO-QAD acceptor normal, PBE0/def2-SVP |
| 8 | Consolidated analysis | analysis program `job_7f4e10882a404b7da16517a085cc789e` | parse printed ORCA text only; fragment-resolved state assignment, alignment series, correlations |

**Calculation of record.** ORCA 6.1.1 `PBE0 def2-SVP def2/J RIJCOSX TightSCF SlowConv DefGrid3`, TDA, gas phase, charge 0, multiplicity 1, **0 K vertical electronic energies** (no thermal correction, no solvent, no environment). Sensitivity: PBE0/def2-TZVP and CAM-B3LYP/def2-SVP. Conversion 1 Ha = 27.211386 eV; observed peaks converted with 1239.841984 nm-eV. Energies from different methods are never subtracted from one another.

**Excited states are not relaxed.** Every S1, T1 and 3CT number is a vertical excitation at a ground-state minimum and is neither an absorption nor an emission maximum; this is deliberate because the task concerns the state ordering, not peak reproduction.

---

## 3. Association model (why one model for four partners)

`data/inputs/system.json` states explicitly that a 1:1 film mass ratio does not define a unique molecular-pair geometry. We therefore declare **one** geometric motif and apply it identically:

- the partner's amine-bearing aromatic ring system is placed **face-to-face and parallel** on the BO-QAD **fused-diketone acceptor** plane - the fragment that accepts in the monomer CT state and that carries about 97.8 % of the pair LUMO;
- the partner is displaced along the acceptor-plane normal by bisection until the **shortest intermolecular heavy-atom contact = 3.40 A** (sum of van der Waals radii);
- among **72 in-plane rotations** (5 deg steps) the placement with the most heavy-atom contacts < 4.5 A is retained;
- ORCA fragment labels are written into every XYZ so Loewdin fragment populations quantify hole/electron localisation directly.

Resulting models: DMAC-DPS 171 atoms, delta-z = 5.399 A, rotation 240 deg; TCTA 182 atoms, delta-z = 7.712 A, 240 deg; TAPC 182 atoms, delta-z = 6.279 A, 140 deg; m-MTDATA 197 atoms, delta-z = 6.397 A, 260 deg; achieved minimum heavy-atom contact exactly 3.40 A in all four. This is a *model of the motif*, not a predicted film structure.

---

## 4. Important intermediate results

### 4.1 BO-QAD geometry (r2SCAN-3c, both converged)
| | conf0 | conf1 |
|---|---|---|
| inter-ring plane angle / deg | 23.26 | 42.03 |
| donor-acceptor centroid distance / A | 7.424 | 7.575 |
| linkage dihedral C48-C24-C25-C46 / deg | +44.81 | -43.80 |

Two genuine torsional minima of the same connectivity; both give the same state picture (S1 3.145 vs 3.154 eV).

### 4.2 Isolated partners (PBE0/def2-SVP, same settings)
| partner | S1 / eV | T1 / eV | Delta-E(S1-T1) / eV | HOMO / eV | LUMO / eV |
|---|---|---|---|---|---|
| DMAC-DPS | 2.934 | 2.921 | 0.013 | -5.574 | -1.877 |
| TCTA | 3.674 | 3.112 | 0.562 | -5.525 | -1.094 |
| TAPC | 3.843 | 3.229 | 0.614 | -5.064 | -0.458 |
| m-MTDATA | 3.307 | 2.842 | 0.465 | -4.722 | -0.718 |

Every observed film peak (1.848-2.246 eV) lies **0.69-1.30 eV below the lowest vertical excitation of either component** - an energy gap that dilution, rigidity or polarity acting on a *local* emitter cannot create. This alone rules out the passive-host reading (H4).

### 4.3 Pair CT states - NTO and fragment evidence
For m-MTDATA: S1 = 386a -> 387a with NTO occupation **n = 0.99990**, i.e. a genuine single-configuration intermolecular charge transfer; hole = [0.0, 0.0, 100.0] %, electron = [2.3, 97.7, 0.1] % on (BO-QAD donor, BO-QAD acceptor, partner). Same pattern for all partners (NTO n = 0.9993-0.9998). In every pair the same-character CT triplet is the **lowest** triplet, and its energy equals S1 to <= 0.001 eV - the 1CT/3CT degeneracy that sustains RISC.

The pairs' *brightest* singlets are a separate, higher manifold (e.g. 3.051 eV for m-MTDATA with hole 100 % partner / electron 83.6 % donor - a partner-centred pi-pi*), so the emitting CT state is dark (f about 1e-5 to 1e-4). This is the expected TADF pattern: weak CT absorption fed by a bright local state, emission from the CT state.

### 4.4 Alignment consistency check without forming the pair
Using separate monomer SCFs at the same level, E(BO-QAD LUMO) - E(partner HOMO) = 2.310, 2.652, 3.113, 3.162 eV for m-MTDATA, TAPC, TCTA, DMAC-DPS. These agree with the pair values to within **0.046-0.123 eV**, so the convention is transferable and the pair binding itself contributes little to D.

### 4.5 Separation scan (m-MTDATA, +0 to +3 A)
S1 = 1.932 -> 1.968 -> 1.996 -> **2.019 eV** (total change +0.087 eV); D = 2.264 -> 2.270 -> 2.275 -> **2.278 eV** (+0.014 eV); CT index 1.0 and Delta-E(S1-T1) = 0.000 at every point. The reported partner ordering is therefore not an artefact of the chosen 3.40 A contact, within this rigid weakly-coupled model.

### 4.6 Functional dependence (identical geometries)
| | PBE0/def2-SVP | CAM-B3LYP/def2-SVP |
|---|---|---|
| S1 range / eV | 1.932-2.621 | 3.386-3.720 |
| mean offset to observed peaks / eV | **+0.204** | **+1.478** (max 1.575) |
| Delta-E(S1-T1) range / eV | 0.000-0.001 | 0.450-0.789 |
| D range / eV | 2.264-3.039 (same order) | 4.300-5.175 (same order) |
| TCTA S1 | CT (index 1.000) | **local** (index 0.013, f = 0.164) |

The CT **assignment and ordering** survive; the **absolute energies and gaps** do not. PBE0 lands within 0.02-0.48 eV of the observed peaks, which we treat as a consistency check, not a validation.

---

## 5. Arithmetic actually used

- Observed peaks -> energies: 1239.841984 / 552 = **2.2461 eV**; /578 = **2.1451**; /590 = **2.1014**; /671 = **1.8478**.
- D values: m-MTDATA -2.402 - (-4.666) = **+2.264**; TAPC -2.403 - (-4.978) = **+2.575**; TCTA -2.451 - (-5.463) = **+3.012**; DMAC-DPS -2.432 - (-5.471) = **+3.039 eV**.
- Delta-E(S1-3CT) for BO-QAD = 3.145 - 3.101 = **0.044 eV**; Delta-E(S1-T1) = 3.145 - 2.651 = **0.494 eV**.
- Offsets S1_CT - observed: m-MTDATA 1.932 - 1.848 = +0.084; TAPC 2.120 - 2.101 = +0.019; DMAC-DPS 2.482 - 2.246 = +0.236; TCTA 2.621 - 2.145 = +0.476; mean = **+0.204 eV**.
- Separation scan: 2.019 - 1.932 = **+0.087 eV**; 2.278 - 2.264 = **+0.014 eV**.
- Spreads: D 3.039 - 2.264 = 0.775 eV; S1_CT 2.621 - 1.932 = 0.689 eV; observed 2.246 - 1.848 = 0.398 eV.
- CT character index = 0.5 * sum_frag |hole% - electron%| / 100. For BO-QAD S1: 0.5 * (|97.6-2.1| + |2.4-97.9|)/100 = 0.5 * (95.5 + 95.5)/100 = **0.955**.

No thermodynamic quantity (Delta-G, driving force, barrier) is constructed anywhere, and no energies from PBE0 and CAM-B3LYP are combined.

---

## 6. Output paths

- Analysis products: `outputs/analysis/excited_state_analysis.json` (complete state/fragment/orbital data for all 16 calculations), `outputs/analysis/alignment_series.csv`.
- Manifests: `outputs/structures/structure_manifest.json`, `outputs/pairs/pair_manifest.json`, `outputs/decks/deck_manifest.json`, `outputs/decks_excited/excited_deck_manifest.json`, `outputs/decks_pairs/pair_deck_manifest.json`, `outputs/decks_pairs_cam/cam_pair_deck_manifest.json`, `outputs/decks_scan/scan_manifest.json`.
- ORCA logs (`outputs/orca_results/`): `OPT_*` (6), `BOQAD_conf0_PBE0_SVP`, `BOQAD_conf0_PBE0_TZVP`, `BOQAD_conf0_CAMB3LYP_SVP`, `BOQAD_conf1_PBE0_SVP`, partner monomers (4), `PAIR_*_PBE0_SVP` (4), `PAIR_*_CAMB3LYP_SVP` (4), `SCAN_m_MTDATA_sep{1,2,3}.0A`.
- Geometries: `outputs/optimized/`, `outputs/pairs/`, `outputs/scan_xyz/`.
- Programs: `code/build_structures.py`, `code/make_monomer_opt_decks.py`, `code/make_excited_decks.py`, `code/build_pairs.py`, `code/make_pair_decks.py`, `code/make_separation_scan.py`, `code/analyze_final.py`.
- Structured submission: `report/results.json`.

---

## 7. Failed or incomplete work (stated explicitly)

1. **First pair construction** (`job_4e105362...`, `pairs-build-v1`) failed: a rigid 3.40 A plane separation gave a 1.63 A heavy-atom clash for DMAC-DPS. Replaced by per-rotation bisection along the acceptor normal (`job_f31c520ada5b440691f0dc15c430afa9`). No result depends on the failed attempt.
2. **First analysis program** (`job_4e003668...`, `analysis-states-v1`) failed with a `KeyError` on the observed-peak lookup (a partner label key mismatch). Rewritten and rerun as `analysis-states-v2`; superseded by `analysis-final-v1`.
3. **Not attempted / not obtained:** no excited-state geometry relaxation, no solvent or solid-state dielectric model, no mCP matrix (explicitly not required by the task), no rate constants, no spectra, no device or morphology modelling, no wavefunction benchmark of the CT energies. The TCTA/DMAC-DPS sub-ordering remains unresolved.

---

## 8. Uncertainties and how firm each claim is

| Claim | Status |
|---|---|
| BO-QAD S1 is intramolecular CT with a 3CT 0.044 eV below it | firm at PBE0 (SVP and TZVP) and across two conformers; **functional-dependent** (CAM-B3LYP makes S1 local) |
| An intermolecular partner-to-BO-QAD CT state is S1 in all four pairs | firm at PBE0 (NTO n about 0.9999, fragment populations unambiguous); character retained at CAM-B3LYP for 3/4 partners |
| The 1CT-3CT gap is <= 0.001 eV so delayed emission survives | firm as a *vertical* result; relaxation will change the number, not the near-degeneracy |
| D ordering reproduces the observed redness order | firm (exact rank match, r = 0.924) |
| D quantitatively predicts the peak energies | **not claimed** - slope roughly 2x too steep, offsets up to 0.48 eV |
| TCTA vs DMAC-DPS ordering | **unresolved** - partner HOMOs differ by 0.008 eV |
| Absolute CT energies / gaps / wavelengths | **method-dependent by 1.3-1.6 eV**; always quote the functional |

The single most important modelling caveat is that a 0 K vertical gas-phase CT excitation is compared with a 298 K film emission maximum from a distribution of geometries; the systematic positive offset and the over-steep response are both in the direction expected from neglected relaxation and dielectric screening, which is why the *ordering* argument is made and the *absolute energies* are not.
