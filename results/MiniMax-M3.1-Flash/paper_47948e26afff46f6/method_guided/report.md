# Local N/O bond-formation competition in the quinoxalinone / diazo-ester reaction

**Case:** `case_13` — quinoxalin-2(1H)-one (A) + methyl 2-diazo-2-phenylacetate (B), 467 nm blue light, CH2Cl2, room temperature, air, no photocatalyst.

## 1. Answer

**The local bond-formation competition favours N-coupling, i.e. product `P_N`** (methyl 2-phenyl-2-(quinoxalin-1-yl)acetate), in which the aryl-ester carbon forms a bond to the quinoxalinone **N1**.

On the common local precursor reference the computed Gibbs barriers are

```
dG‡(N) = +24.66 kcal/mol        (d(N1–C) = 2.00 Å constrained state)
dG‡(O) = +36.83 kcal/mol        (d(O1–C) = 1.80 Å constrained state)
dΔG‡ = dG‡(O) − dG‡(N) = +12.17 kcal/mol
```

Subtraction order is declared explicitly: **dΔG‡(O − N)**. A **positive** value means the O channel has the *higher* barrier, i.e. the **N channel is favoured by ≈12.2 kcal/mol**.

The favourable direction is corroborated by three independent pieces of this run's evidence:

| Evidence | Result | Favours |
|---|---|---|
| Relaxed (constrained-optimisation) DFT profile, common reference | dΔG‡(O−N) = **+12.17 kcal/mol** | N |
| Independent xTB 6.7.1 relaxed scan, 13 orientation variants | dΔE(O−N) = **+0.67 kcal/mol** (N max 6.35, O max 7.01 kcal/mol) | N (near-degenerate) |
| Closed-shell product minima | G(P_N) − G(P_O) = **−10.22 kcal/mol** (def2-SVP/SMD); ΔE(TZVP) = **−12.72 kcal/mol** | N |

**Important qualification, stated up front:** the +12.17 kcal/mol difference is *dominated by the single 1.80 Å pair* (+16.31 kcal/mol). At matched forming distances of 2.0–4.0 Å the two channels lie within **−0.47 to +1.04 kcal/mol** of each other and are effectively degenerate. The site preference is therefore real but **modest and method-sensitive at the level of a few kcal/mol**, not a decisive 12 kcal/mol gap. The route's own guidance ("a constrained reactive configuration is an exploratory point unless stationarity and the relevant local connection support its activation interpretation") applies: these are *constrained* stationary points, **not located transition states**, so the quoted numbers are **upper bounds** on the true saddle-point barriers.

---

## 2. The local model and its assumptions

### 2.1 Composition and proton placement

Both channels start from **one common local precursor**: the neutral **triplet radical pair** formed from the supplied A and B by

* loss of the diazo **N₂** unit (B atom_ids 6 and 7), and
* transfer of the quinoxalinone **N1–H** hydrogen (A atom_id 11) to the **diazo-derived carbon** (B atom_id 5),

with that hydrogen **retained on the carbon fragment in both channels** (route §2 requirement; it is kept there in every structure computed here).

Composition: **C₁₇H₁₄N₂O₃**, **charge 0**, **multiplicity 3** (an N1-centred amidyl radical on the quinoxalinone fragment plus a carbon-centred radical on the ester fragment; total atomic spin 2.000002 in the UNO analysis of the pair).

The **upstream photochemical generation of this pair is an explicit model assumption, not a result.** No excited-state surface, no energy-transfer step, no N₂-extrusion transition state and no triplet→singlet spin-conversion network were computed.

### 2.2 Numbering: chemistry vs JSON atom IDs

Chemical positions (N1, C2, O1 of the quinoxalinone) and the JSON `atom_id`s of `data/molecules.json` are **separate systems**. The only numbering used in this report is the explicit 0-based global order of the assembled pair:

| Index | Atom | Index | Atom |
|---|---|---|---|
| 0 | **O1** (lactam carbonyl O) | 16 | CH₃ |
| 1 | C2 | 17 | ester O |
| 2 | C3 | 18 | ester C |
| 3 | N4 | 19 | ester O |
| 4 | C4a | 20 | **radical C** (diazo-derived) |
| 5–9 | C5…C8a | 21–26 | phenyl C |
| 10 | **N1** (lactam N) | 27–29 | CH₃ H |
| 11–15 | quinoxalinone H | **30** | **transferred H** (on radical C) |
| | | 31–35 | aromatic H |

Coupling atoms: **N1 = 10** (channel N), **O1 = 0** (channel O); bond-forming carbon = **20**. The mapping is preserved in `report/results.json` (`states[*].atom_mapping`).

### 2.3 Electronic state

Every molecular calculation declares charge and multiplicity. The 87 retained rigid-compression points were parsed individually: **87/87 are charge 0, multiplicity 3** (`m_electronic_state_check`). Both channels were therefore computed in the *same* declared neutral triplet electronic state, so the comparison is like-for-like. Spin contamination is modest: ⟨S²⟩ = 2.144 (free pair), 2.095 (highest N state), 2.069 (highest O state) against the ideal 2.000.

---

## 3. Methods

All calculations were run as **managed jobs** in the ResearchChemBench execution layer; nothing was computed by an unmanaged interpreter.

| Purpose | Software | Settings |
|---|---|---|
| Geometry optimisation | ORCA 6.1.1 | `! wB97X-D3BJ def2-SVP TightSCF Opt TightOpt SMD(dichloromethane)`; `%scf MaxIter 400`, `%geom MaxIter 250`; distance constraints `%geom Constraints { B 20 10 d C }` (N) and `{ B 20 0 d C }` (O), 0-based |
| Frequencies / thermochemistry | ORCA 6.1.1 | `! wB97X-D3BJ def2-SVP TightSCF Freq SMD(dichloromethane)` |
| Refined solution energy | ORCA 6.1.1 | `! wB97X-D3BJ def2-TZVP TightSCF SMD(dichloromethane)` on the def2-SVP geometry |
| Orbital localisation | ORCA 6.1.1 | `UNO` (QRO-based) + `P_UNO_AtPopMO_M`, `P_AtPopMO_M`, `P_SpinDensity` |
| Independent low-level check | xTB 6.7.1 (GFN2-xTB) | `xtb structure.xyz --opt --alpb ch2cl2 --input xcontrol`, `$scan distance: i,j,auto; 3.00, 1.40, 17` |

**Thermochemical convention (route §6), used identically for every state:**

```
G = E_refined,solution + Gcorr_geometry
Gcorr_geometry = G_geometry(298.15 K, 1 atm) − E_geometry
```

The def2-SVP Gibbs correction is transferred onto the def2-TZVP single point. Solvent is the SMD continuum model for **dichloromethane**; temperature **298.15 K**, pressure **1 atm**; standard-state corrections are those of the ORCA thermochemistry. 1 Hartree = 627.509474063 kcal/mol.

---

## 4. Sampling: how the two channels were compared

Three levels of sampling were used, in this order.

**(a) Rigid-compression scan — exploratory only.** The two optimised fragments were moved together along the forming-bond coordinate with **no internal relaxation**, over mutual azimuths 0/120/240° and forming distances 1.6–4.0 Å: **144 points sampled, 87 kept** after discarding points with a minimum interfragment contact below **1.70 Å** (the discarded points reach contacts of 0.38–1.6 Å, i.e. they are unphysical overlaps). These are single points: no frequencies exist for them, so **no Gibbs terms can be attached**.

**(b) Relaxed constrained-optimisation profiles — the comparison used for the answer.** For each channel the forming distance was constrained and *every other coordinate optimised*, then frequencies and a def2-TZVP single point were computed. 15 states (1 free reference + 7 N-channel + 7 O-channel). Because the constrained points are stationary only orthogonal to the constrained coordinate, they are **not** first-order saddle points, so their energies are **upper bounds on the true barrier**.

**(c) Independent xTB relaxed scan** over 13 orientation variants (17 points each).

---

## 5. Results

### 5.1 Rigid-compression electronic scan (exploratory; **not** the barrier)

Common reference = the lowest-energy rigid point, `nperp_az240_d035`, E = −991.036992708203 Eh:

```
N channel: dE_max = 202.96 kcal/mol  (at 1.80 Å)
O channel: dE_max =  51.95 kcal/mol  (at 1.80 Å)
dΔE(O − N) = −151.01 kcal/mol
```

This large negative number is **not** a prediction that O-coupling is faster. The fragments are rigid, so at 1.8 Å the N channel is paying a severe **steric compression** penalty (its minimum interfragment contact is exactly the 1.80 Å forming distance, with the N4···C22 and H12···C24 contacts at 1.82 Å), whereas the O channel can approach with an open geometry. This is precisely why the relaxed comparison is the physically meaningful one, and why the route asks for matched, relaxed geometries.

### 5.2 Relaxed constrained-optimisation channels (the answer)

Common reference = the free, unconstrained, optimised triplet pair (`free_triplet_pair`): E(TZVP) = −992.116980701 Eh, G = −991.883345637 Eh, G_corr = 0.233635063 Eh; converged, charge 0, multiplicity 3, one very soft imaginary mode (−21.23 cm⁻¹, the relative motion of the two fragments — kept as computed, sign not reversed).

All dG values below are **relative to that reference** on the common G convention.

| Channel | State | d(forming) Å | dE(TZVP) kcal/mol | **dG kcal/mol** | n imag | imag. freq cm⁻¹ | ⟨S²⟩ |
|---|---|---|---|---|---|---|---|
| N | `optN_nperp_az240_d018` | 1.80 | 20.994 | 20.518 | 1 | −14.57 | 2.041 |
| **N** | **`optN_nperp_az240_d020`** | **2.00** | **25.030** | **24.660** | 1 | −376.38 | 2.095 |
| N | `optN_nperp_az240_d023` | 2.30 | 12.580 | 11.566 | 0 | — | 2.126 |
| N | `optN_nperp_az240_d026` | 2.60 | 5.333 | 5.109 | 1 | −20.27 | 2.136 |
| N | `optN_nin_az120_d030` | 3.00 | 2.138 | 0.258 | 0 | — | 2.143 |
| N | `optN_nin_az120_d040` | 4.00 | 0.230 | −0.628 | 1 | −13.97 | 2.145 |
| O | `optO_o115p_az240_d016` | 1.60 | 24.713 | 22.826 | 0 | — | 2.048 |
| **O** | **`optO_o115p_az240_d018`** | **1.80** | **38.323** | **36.831** | 1 | −1436.59 | 2.069 |
| O | `optO_o115p_az240_d020` | 2.00 | 25.604 | 25.705 | 2 | −72.33, −22.52 | 2.122 |
| O | `optO_o115p_az240_d023` | 2.30 | 12.511 | 11.441 | 1 | −37.31 | 2.135 |
| O | `optO_o115p_az240_d026` | 2.60 | 5.607 | 4.694 | 1 | −27.91 | 2.140 |
| O | `optO_o115p_az240_d030` | 3.00 | 1.058 | −0.208 | 0 | — | 2.146 |
| O | `optO_o115p_az240_d035` | 3.50 | 3.301 | 1.702 | 0 | — | 2.143 |
| O | `optO_o115p_az240_d040` | 4.00 | 0.993 | −0.407 | 0 | — | 2.145 |

**Arithmetic:**

```
dG‡(N) = G(optN_nperp_az240_d020) − G(free_triplet_pair) = +24.6604 kcal/mol
dG‡(O) = G(optO_o115p_az240_d018) − G(free_triplet_pair) = +36.8309 kcal/mol
dΔG‡(O − N) = 36.8309 − 24.6604 = +12.1705 kcal/mol
```

(electronic version: 38.3228 − 25.0296 = **+13.2933 kcal/mol**)

**Matched-distance differences** (the sensitivity check):

| d(forming) Å | dG(N) | dG(O) | dΔG(O−N) kcal/mol |
|---|---|---|---|
| 1.80 | 20.518 | 36.831 | **+16.313** |
| 2.00 | 24.660 | 25.705 | +1.045 |
| 2.30 | 11.566 | 11.441 | −0.124 |
| 2.60 | 5.109 | 4.694 | −0.415 |
| 3.00 | 0.258 | −0.208 | −0.466 |
| 4.00 | −0.628 | −0.407 | +0.221 |

**Reading:** the preference for N comes essentially from the compressed 1.80 Å region, where the O channel must simultaneously open the lactam C2–O1 carbonyl bond. Beyond ≈2.3 Å the two channels are isoenergetic within a few tenths of a kcal/mol. The 1.60 Å O state (dG = +22.83 kcal/mol, 0 imaginary modes, C2–O1 already stretched to 1.338 Å) is *lower* than the 1.80 Å O state, so the O profile is not monotonic near the wall; the O channel maximum used here (1.80 Å) is therefore the highest point on the sampled O profile, and the O profile is evidently still being pushed by carbonyl opening.

### 5.3 Reaction modes: are these really bond-forming configurations?

For each state the imaginary mode(s) were extracted from the ORCA `NORMAL MODES` matrix and the mass-weighted Cartesian displacement was **projected onto the forming-bond unit vector**:

```
d(r_forming)/dq = (dq_C20 − dq_coupling) · û_forming
```

| State | mode | freq cm⁻¹ | forming bond | **d(r)/dq** | dominant atoms |
|---|---|---|---|---|---|
| `optN_nperp_az240_d020` (N max) | 6 | −376.38 | N1–C20 | **−1.143** | C20 (0.72), N1 (0.45), H30 (0.16) |
| `optO_o115p_az240_d018` (O max) | 6 | −1436.59 | O1–C20 | **+1.197** | C20 (0.68), O1 (0.55), C1 (0.27), H30 (0.22) |
| `optO_o115p_az240_d020` | 6, 7 | −72.33, −22.52 | O1–C20 | +0.010, +0.006 | torsional (not bond-forming) |
| `optN_nperp_az240_d018` | 6 | −14.57 | N1–C20 | +0.166 | torsional |

Both channel maxima are therefore genuine **bond-forming** configurations: |d(r)/dq| ≈ 1 means the mode is essentially pure N–C or O–C bond formation. The N-channel coordinate is **much softer** (−376 cm⁻¹) than the O-channel one (−1437 cm⁻¹): making a C–O bond to a carbonyl oxygen is intrinsically stiffer than making a C–N bond to an amide nitrogen.

### 5.4 Electronic explanation

UNO/QRO localisation of the isolated quinoxalinone amidyl radical (doublet) and of the assembled triplet pair:

| Quantity | fragment Q (doublet) | assembled pair (triplet) |
|---|---|---|
| UNO SOMO population on **N1** | **24.1 %** | — |
| UNO SOMO population on **O1** | **21.0 %** | — |
| Mulliken spin on **N1** | 0.351828 | 0.361689 |
| Mulliken spin on **O1** | 0.337557 | 0.338101 |
| Mulliken spin on radical C20 | — | 0.769130 |
| Σ atomic spin | 1.000001 | 2.000002 |

The unpaired electron is **shared** between N1 and O1 (an amidyl radical with a delocalised N/O SOMO), but **N1 carries the larger share** in both the fragment and the pair. Bond-length changes track this:

* N channel: C2–N1 lengthens only from **1.382 → 1.402 Å** while C2–O1 stays at 1.232 Å — the amide N can delocalise into the new bond without destroying a π bond.
* O channel: C2–O1 must lengthen from **1.229 → 1.262 Å** (and to 1.338 Å at the 1.60 Å state) — converting a carbonyl O into an ether O costs a full π bond, and this is exactly where the O profile becomes stiff (−1437 cm⁻¹).

This is the chemical origin of the computed ordering: **the N1 coupling costs less reorganisation of the lactam π system than the O1 coupling**, and the O channel's higher profile is dominated by carbonyl opening.

*Important:* orbital localisation and spin populations locate the unpaired electron; they do **not** by themselves determine the route. The deciding evidence is the barrier difference (§5.2) and the reaction-mode analysis (§5.3).

### 5.5 Independent check: xTB relaxed scan

GFN2-xTB relaxed scans, 13 orientation variants, each channel relative to its own separated radical pair:

| Channel | max above separated pair | at d | bonded minimum | binding |
|---|---|---|---|---|
| N | **6.346 kcal/mol** | 2.03 Å | 1.47 Å | −13.40 kcal/mol |
| O | **7.013 kcal/mol** | 1.94 Å | 1.41 Å | −7.73 kcal/mol |

dΔE(O − N) = **+0.667 kcal/mol** — same ordering, but essentially degenerate. The N channel also forms the stronger bonded minimum (−13.4 vs −7.7 kcal/mol). This independent method therefore supports the *direction* of the DFT result while confirming that the size of the gap is method-sensitive.

### 5.6 Product support

Both supplied candidate graphs were optimised as neutral closed-shell singlets and validated against `data/molecules.json`:

| | P_N | P_O |
|---|---|---|
| Optimisation converged | yes | yes |
| Imaginary modes | 0 | 0 |
| Charge / multiplicity | 0 / 1 | 0 / 1 |
| E(def2-SVP/SMD) Eh | −991.141385352310 | −991.122874011234 |
| G(def2-SVP/SMD) Eh | −990.90014330 | −990.88386125 |
| H(def2-SVP/SMD) Eh | −990.83762521 | −990.81985068 |
| ZPE Eh | 0.28515216 | 0.28412373 |
| E(def2-TZVP/SMD) Eh | −992.200724807625 | −992.180458874567 |
| SMD CDS (TZVP) Eh | −992.109539186 | −992.095019104 |
| Heavy atoms / heavy-skeleton edges | 22 / 24 | 22 / 24 |
| Matches supplied graph? | **yes (24/24 edges, 0 extra, 0 missing)** | **yes (24/24 edges, 0 extra, 0 missing)** |

Differences (subtraction order P_N − P_O):

```
ΔG(def2-SVP/SMD) = −0.01628205 Eh = −10.2171 kcal/mol   → P_N lower
ΔG(def2-TZVP)    = −11.3182 kcal/mol                     → P_N lower
ΔE(def2-TZVP)    = −0.02026593 Eh = −12.7171 kcal/mol   → P_N lower
```

So **P_N is both the kinetically preferred local connectivity and the lower closed-shell product minimum**. Note the two are separate statements: the product singlet and the precursor triplet are different electronic states, and the product-minimum energies are not part of the barrier argument.

### 5.7 Precursor energetics (declared for completeness)

The optimised free triplet pair lies **+5.85 kcal/mol above** the sum of the two separated optimised radical fragments in Gibbs energy (−10.12 kcal/mol in electronic energy): the contact pair is electronically bound but entropically disfavoured. A real solution population would therefore be dominated by free fragments; the entropic penalty is common to both channels and cancels in the common-reference comparison, but it is not modelled beyond that cancellation.

---

## 6. What this comparison establishes — and what it does not

**Establishes:** a *local* preference for N1 over O1 in the bond-forming step of the constructed neutral triplet radical pair, with an actual barrier difference computed on one common reference and one common thermochemical convention, and with the electronic origin traced to the amidyl SOMO distribution and to the different cost of opening the lactam π system.

**Does not establish:**

* the upstream photochemical generation (excitation at 467 nm, N₂ extrusion, H transfer) — assumed, not computed;
* the triplet → singlet spin conversion that yields the closed-shell products — no rate, no network;
* whole-reaction selectivity, product ratios, populations or yield;
* any competing connectivity beyond the two supplied candidates;
* a located transition state — the barriers are upper bounds from constrained stationary points;
* independence of the preference from the forming distance — at matched distances 2.0–4.0 Å the channels are within a few tenths of a kcal/mol.

---

## 7. Retained evidence

* **Managed analysis outputs (this run):**
  * `outputs/execution_jobs/job_8075a52b034845d5bb9ab4d6a9d1e40d/outputs/report_numbers_json` (+ `.csv`) — every number quoted above, re-derived from the retained native outputs by `code/assemble_report_numbers.py` (submission key `assemble-report-numbers-v2`).
  * `outputs/execution_jobs/job_29c76d0c1e55478eae88d57b1e0ac02a/outputs/reaction_modes_json` (+ `.csv`) — the reaction-mode projections from `code/analyze_reaction_modes.py` (key `analyze-reaction-modes-v3`).
  * `outputs/execution_jobs/job_7edcf8e07e8b4d1488a6993a6ffc336f/outputs/verification_json` — 28/28 consistency checks on `report/results.json` (identifier resolution, existence of every referenced native input/output/geometry path, and reproduction of every quoted value against the two analysis outputs above) by `code/verify_and_validate.py` (key `check-schema-and-verify-v3`).
  * `outputs/execution_jobs/job_7edcf8e07e8b4d1488a6993a6ffc336f/outputs/schema_check_json` — JSON-Schema validation of `report/results.json` against `submission_schema.json` (jsonschema Draft 2020-12): 0 errors.
* **Native ORCA / xTB job outputs** (each state's optimisation, frequency and def2-TZVP single point; the fragment optimisations and frequencies; the UNO analyses of fragment Q and of the pair; the product optimisations, frequencies and def2-TZVP single points; the 87-point rigid-compression scan; the 13 xTB relaxed scans) are referenced individually, with job ids, native input decks and native output paths, in the `evidence` array of `report/results.json`.
* **Retained geometries:** `code/analysis/staged_relaxed/*.xyz` (15 constrained/optimised states), `code/analysis/staged/product_pn.xyz`, `code/analysis/staged/product_po.xyz`, `code/inputs/frag_q_opt.xyz`, `code/inputs/frag_c_opt.xyz`.
* **Result document:** `report/results.json` (case_id `case_13`).

All numerical values in this report come from the managed jobs listed above; no value is quoted from memory or fitted to a target.

---

## 8. Unresolved findings (also recorded in `report/results.json`)

1. No first-order saddle point was located for either channel; the reported barriers are constrained-profile maxima and are upper bounds. A NEB-TS or eigenvector-following search between the free pair and each product was not run.
2. The difference is dominated by the 1.80 Å pair; at 2.0–4.0 Å the channels are degenerate within −0.47…+1.04 kcal/mol.
3. Only one orientation family per channel was carried to the relaxed level (`nperp_az240` for N, `o115p_az240` for O) plus two N orientations at 3.0/4.0 Å; the reported maxima may not be the lowest path in each channel.
4. Several states carry soft torsional imaginary modes (e.g. −13.97, −14.57, −20.27, −37.31, −27.91, −72.33 cm⁻¹); they were kept as computed, but the corresponding quasi-harmonic Gibbs corrections are approximate.
5. The free triplet pair is +5.85 kcal/mol above the separated fragments in Gibbs energy; solution populations were not modelled.
6. No excited-state, spin-conversion or intersystem-crossing calculation was performed.
7. Whole-reaction selectivity, ratios and yields were not investigated.
8. No QRO/NCI analysis of the interfragment contacts was performed.
