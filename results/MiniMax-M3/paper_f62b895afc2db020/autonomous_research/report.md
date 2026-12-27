# Photo-redox skeletal rearrangement of methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate under thioxanthone / 395 nm / DMSO

**Case:** `case_12`
**Submission:** `report/results.json` (all metrics, claims, evidence IDs and file paths) and this report.
**All numbers quoted below are computed in this study** with ORCA 6.1.1 and the agent-authored extraction/audit programs listed in the `evidence` block of `results.json`. Supplied observations are marked **[supplied]**; everything else is **[computed]**.

---

## 0. Executive summary

| Question | Answer supported by the computations | Confidence |
|---|---|---|
| Which reactive state is accessible with a 395 nm photon? | The **relaxed TXO triplet** (adiabatic T1–S0 gap 3.1143 eV = 25118.5 cm⁻¹, i.e. 0.0245 eV below the 395 nm photon of 3.1388 eV). **No** vertical state of either TXO or the substrate is reachable: their vertical roots are 0.19–1.21 eV above the photon. | High for the energy comparison; the photophysical network itself is out of scope. |
| Which redox manifold is energetically open? | **Reductive** quenching of the TXO triplet by the substrate (S(+) + TXO(−)), exergonic by 7.0204 eV on the adiabatic reference; the oxidative channel is endergonic by 2.1292 eV. | Indicative (no excited-state-optimised ion pair computed). |
| What skeletal changes produce the bicycle? | Exactly **two** bond changes: break **C1–C2** + form **C2–C8** (ring expansion, giving the open 1,3-diradical I3) and form **C1–C7** (cyclopropane closure). Verified from computed bond lists in a common atom order. | High for the connectivity. |
| How expensive is the ring expansion? | A high-barrier step. Local C1–C2 opening alone: 21.82 kcal/mol max, but it returns an alkene, not the bicycle. Coupled scan: 29.59 kcal/mol, no cyclised minimum. NEB upper bounds: 128.45 kcal/mol (cis) and 124.72 kcal/mol (trans). | Moderate — no converged transition state was located. |
| Which relative configuration is favoured in formation? | **cis**, on a conditional, matched-coordinate comparison of the C1–C7 closure of the open diradical cation: the cis-face profile lies 7.32 kcal/mol below the trans-face profile at d(C1,C7) = 2.10 Å and 17.10 kcal/mol below at 1.50 Å; the cis profile rises only 3.27 kcal/mol over the whole coordinate versus 12.33 kcal/mol for trans. | Moderate — the located closure stationary point is **not** a validated bond-forming TS, and the trans TS was never located. |
| How does this relate to product stability? | Product stability also favours cis (E(trans) − E(cis) = +18.13 kcal/mol electronic; +19.61 kcal/mol Gibbs; +15.81 kcal/mol at M06-2X). But the **cis-forming precursor branch is 31.88 kcal/mol above** the trans-face open cation at matched geometry, so formation preference and precursor availability are different things. | High for the separation; the branch availability is the weak link. |

**Bottom line.** The computations support a thioxanthone-triplet-sensitised **photo-redox ring expansion** of the substrate radical cation: one-electron oxidation of the substrate by the excited sensitiser gives S(+), whose C1–C2 bond cleaves to an open 1,3-diradical cation I3 (the ring-expanded, C2–C8-bonded intermediate), and the two radical centres then close to the bicyclo[5.1.0]octane. On a matched, explicitly defined precursor (the open diradical cation), the **cis** relative configuration is the favoured one in product formation; this is a *conditional* formation statement and is reported separately from the (also cis-favouring) product stability. The decisive activation requirement of the sequence is the ring-expansion step, which no calculation in this study resolved into a converged barrier.

---

## 1. Models, conditions, conventions and energy definitions

### 1.1 Molecular models

| Model | Composition | Charge / multiplicity | Role |
|---|---|---|---|
| Substrate S | methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate, C₁₄H₁₆O₃, 37 atoms | 0/1 (S₀), 0/3 (T₁), +1/2 (S⁺), −1/2 (S⁻) | reaction substrate |
| Sensitiser TXO | thioxanthone (9H-thioxanthen-9-one), C₁₃H₈OS, 25 atoms | 0/1, 0/3, +1/2, −1/2 | photocatalyst (10 mol %) |
| Open intermediate I3 | ring-expanded 1,3-diradical, C₁₄H₁₆O₃ | +1/2 and 0/3 | local precursor for the selectivity question |
| Products | methyl 5-oxo-7-phenylbicyclo[5.1.0]octane-1-carboxylate, C₁₄H₁₆O₃ | 0/1 (cis and trans) | the two candidate configurations |

The substrate has no stereocentre at C1 (it bears CO₂Me and CH₂–C(Ph)=CH₂), consistent with the supplied statement that no enantiopure starting configuration is specified **[supplied PI1]**. The product carries two relative configurations; the supplied observation specifies connectivity only (99 % isolated yield) and gives neither relative nor absolute configuration **[supplied PI3]**.

**Component inventory:** substrate S, sensitiser TXO, DMSO as an SMD continuum. No explicit solvent molecules, no counterions, no additives are present in any calculation.

### 1.2 Conditions

* Solvent: **SMD continuum with DMSO** in every calculation.
* Method: **wB97X-D3/def2-SVP**, ORCA 6.1.1, `TightSCF`, 4 cores, `%maxcore 1500–2000 MB`. Cross-checks at **M06-2X/def2-SVP**.
* Temperature 298.15 K, pressure 1 atm, gas-phase standard state (no 1 M correction) — applied **only** to the two explicitly labelled Gibbs quantities.
* Low-frequency treatment: ORCA rigid-rotor/harmonic-oscillator approximation (QRRHO, 100 cm⁻¹ reference), **no low-frequency cut-off** — again only for the Gibbs quantities.

### 1.3 Common energy reference

Every energy difference in this report is a difference of ORCA **`FINAL SINGLE POINT ENERGY`** values (gas-phase **electronic energy**: no thermal, entropic or zero-point contribution) computed with the *same* wB97X-D3/def2-SVP/SMD(DMSO) model. The single exception is the M06-2X sensitivity set, computed as single points on the same wB97X-D3 geometries, and the two Gibbs values, which come from the ORCA thermochemistry blocks (298.15 K, 1 atm, RRHO without cut-off). Unit conversion factor: 627.5094740631 kcal mol⁻¹ per Hartree.

The **radical-cation surface (doublet) and the neutral-triplet surface are never compared with each other**; all cation quantities are compared within the cation set and all triplet quantities within the triplet set.

### 1.4 Conventions and atom mapping

`data/molecules.json` uses independent `atom_id` values per molecule, so an explicit map was needed. The verified S→P heavy-atom map (`code/reorder_xyz.py`) is:

```
1→1, 2→2, 3→3, 4→4, 5→5, 6→19, 7→12, 8→11, 9→13, 10→14, 11→15, 12→16,
13→17, 14→18, 15→6, 16→7, 17→8, 18→9, 19→10
```

Every geometry file cited below shares the **product heavy-atom order** (19 heavy atoms + 18 hydrogens = 37 atoms). The zero-based rows used in all tables are:

| Row | 2 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12–17 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Atom | ester carbonyl C | **C1** | C5 | C6 | C7 | **C2** | O(ketone) | **C8** | **C7 (bridgehead)** | aryl (ipso = 12) | C6 (cyclopropane CH₂) |

**cis/trans convention.** The face of the ester carbonyl carbon (row 2) and of the aryl ipso carbon (row 12) is measured with respect to the **C1–C6–C7 plane** (rows 4, 18, 11). Same sign ⇒ **cis**; opposite sign ⇒ **trans**; if |d(aryl ipso)| < 0.05 Å the label is reported as **ambiguous**. This is an internally consistent geometric definition, not a copy of any experimental nomenclature.

### 1.5 Energy-scale caveat (disclosed)

The ORCA **TD-DFT** `FINAL SINGLE POINT ENERGY` is printed on a different scale from the ground-state reference: the offsets are **+0.14171934 Eh** (TXO) and **+0.13868779 Eh** (substrate). Consequently, **no** TD-DFT absolute energy is combined with a ground-state absolute energy anywhere in this study; excitation energies are read only from the ORCA `STATE n:` blocks, and the offsets are reported as metrics (`m_tddft_scale_offset_txo`, `m_tddft_scale_offset_s`) purely for auditability.

---

## 2. Deliverable 1 — access to the reactive state under thioxanthone / 395 nm / DMSO

### 2.1 The photon

A 395 nm LED delivers **3.1388 eV = 25316.5 cm⁻¹** (E = 1239.841984 eV·nm / 395 nm). An earlier internal dataset used 3.211 eV / 25898.5 cm⁻¹, which corresponds to **386.1 nm**; that pair is superseded and is not used anywhere below.

### 2.2 Computed state energies

| State | Vertical (at the S₀ geometry) | Adiabatic (each state at its own minimum) |
|---|---|---|
| TXO S₁ | **4.088 eV** (32970.2 cm⁻¹) | — |
| TXO T₁ | **3.333 eV** (26885.8 cm⁻¹) | **3.1143 eV** (25118.5 cm⁻¹) |
| Substrate S₁ | **4.350 eV** (35082.3 cm⁻¹) | — |
| Substrate T₁ | **3.822 eV** (30823.2 cm⁻¹) | **2.4002 eV** (19358.9 cm⁻¹) |

*Vertical* = Franck–Condon excitation energy of the lowest root of that spin set at the fixed S₀ geometry, read from the ORCA TD-DFT `STATE n:` block (triplet root 1 is printed as state index 6 with ⟨S²⟩ = 2.0). *Adiabatic* = E(relaxed state) − E(relaxed S₀) from two independent optimisations.

### 2.3 Which states can a 395 nm photon reach?

Photon shortfall (E_photon − E_state, positive ⇒ inaccessible):

| State | Shortfall |
|---|---|
| TXO T₁ (vertical) | **+0.1942 eV** |
| TXO S₁ (vertical) | +0.9492 eV |
| Substrate S₁ (vertical) | +1.2112 eV |
| Substrate T₁ (vertical) | +0.6832 eV |

**Not one vertical state is directly accessible.** The only state the photon can reach is the **relaxed TXO T₁**: its adiabatic gap (3.1143 eV) lies **0.0245 eV below** the photon energy. The substrate T₁ is likewise accessible adiabatically (2.4002 eV).

### 2.4 Which channel from the TXO triplet is open?

| Channel | Definition | ΔE |
|---|---|---|
| Triplet energy transfer, adiabatic | E(S T₁) − E(TXO T₁) | **−0.7141 eV** (exergonic) |
| Triplet energy transfer, vertical | E(S T₁, vert) − E(TXO T₁, vert) | +0.4890 eV (endothermic) |
| Oxidative quenching, adiabatic | IP(TXO, ad) − E(TXO T₁, ad) − EA(S, vert) | **+2.1292 eV** (endergonic) |
| Oxidative quenching, vertical | IP(TXO, vert) − E(TXO T₁, vert) − EA(S, vert) | +2.0001 eV (endergonic) |
| Reductive quenching, adiabatic | EA(TXO, ad) − E(TXO T₁, ad) − IP(S, ad) | **−7.0204 eV** (exergonic) |

with TXO IP(adiabatic) = 6.1185 eV, IP(vertical) = 6.2081 eV, EA(adiabatic) = 2.2443 eV; substrate IP(adiabatic) = 6.1504 eV, EA(vertical) = 0.875 eV.

**Interpretation.** The vertical triplet-energy-transfer gap being endothermic while the adiabatic one is exergonic is the classic signature of a relaxation-assisted (downhill after geometry relaxation) energy transfer. On the redox side, the substrate is a very poor electron donor (IP 6.15 eV) but a reasonable acceptor (EA 0.875 eV), while TXO is a good electron acceptor (EA 2.244 eV) and a poor donor (IP 6.12 eV). The combination that is exergonic is **TXO(T₁) + S → TXO(−) + S(+)**: the substrate radical cation S(+) is the species that carries the skeletal rearrangement computed below. The alternative S(−)/TXO(+) manifold is disfavoured by ~2 eV on both references.

**Scope.** No intersystem-crossing rate, no lifetime, no quenching rate and no complete photophysical network was computed — the task places these outside scope. The claim above is strictly about *which computed state energies are compatible with a 395 nm photon* and *which charge-transfer channel has a favourable computed driving force*.

---

## 3. Deliverable 2 — bond formation, cleavage and ring expansion

### 3.1 The two skeletal changes (computed connectivity)

Bonds were assigned from interatomic distances of the retained optimised geometries (heavy–heavy < 1.95 Å, X–H < 1.35 Å) and ring cycles enumerated from the heavy-atom adjacency graph. All geometries share the product atom order, so bond changes are set differences.

| Comparison | Bonds formed | Bonds broken |
|---|---|---|
| S⁺ → P_cis | **C1–C7(bridgehead), C2–C8** | **C1–C2** |
| S⁺ → I3_cis⁺ | C2–C8 | C1–C2 |
| S⁺ → I3_trans⁺ | C2–C8 | C1–C2 |
| I3_cis⁺ → P_cis | C1–C7(bridgehead) | — |
| I3_trans⁺ → P_trans | C1–C7(bridgehead) | — |

Distances that make the assignment explicit:

| | S⁺ | I3_cis⁺ | I3_trans⁺ | TS | P_cis |
|---|---|---|---|---|---|
| d(C1–C2) | 1.5521 (bonded) | 3.2410 | 3.4848 | 3.4012 | 3.0974 |
| d(C2–C8) | 4.6685 (absent) | **1.5251 (bonded)** | 1.5648 | 1.5261 | 1.5147 |
| d(C1–C7) | 2.5281 | 2.1146 | 2.5313 | 1.8994 | **1.5424 (bonded)** |
| Rings containing skeleton atoms | 5-membered (C1–C5–C6–C7–C2) | 8-membered | 8-membered | 3- and 7-membered | 3- and 6-membered |

So the transformation is a **single bond swap in the ring-expansion step** (C1–C2 → C2–C8, converting the cyclopentanone into the expanded eight-membered ketone ring) followed by a **single bond-forming closure** (C1–C7, generating the fused cyclopropane). The optimised open intermediates I3 lie only **7.79 kcal/mol** (cis) and **5.77 kcal/mol** (trans) above the substrate radical cation S⁺ in electronic energy — i.e. the ring expansion is essentially thermoneutral but its *barrier* is large.

### 3.2 The ring expansion is the expensive step

**(a) Local C1–C2 opening scan** (relaxed scan `B 4 8 = 1.60, 3.00 Å`, 8 steps, from S⁺):

| constrained d(C1,C2) | 1.60 | 1.80 | 2.00 | 2.20 | 2.40 | 2.60 | 2.80 | 3.00 |
|---|---|---|---|---|---|---|---|---|
| ΔE vs first step (kcal/mol) | 0.00 | 8.85 | **21.82** | 20.95 | 21.51 | 21.27 | 20.87 | 20.83 |
| d(C2,C8) (Å) | 4.698 | 4.830 | 5.356 | 5.178 | 5.304 | 5.445 | 5.364 | **5.514** |

The maximum penalty is **21.82 kcal/mol** at 2.00 Å, followed by a flat penalised plateau (20.83–21.51 kcal/mol) for 2.2–3.0 Å. Crucially, in that plateau d(C2,C8) has grown to **5.51 Å**: opening C1–C2 alone returns an **alkene-like C7=C8 unit (1.34–1.39 Å) and never forms the C2–C8 bond**, so it does *not* deliver the bicyclic skeleton. Every step of this scan is cis-labelled.

**(b) Coupled ring-expansion scan** (`Simul_Scan`: C2–C8 4.60 → 1.55 Å while C1–C2 1.60 → 2.60 Å):

| (d(C1,C2), d(C2,C8)) | (1.60, 4.60) | (1.80, 3.99) | (2.00, 3.38) | (2.20, 2.77) | (2.40, 2.16) | (2.60, 1.55) |
|---|---|---|---|---|---|---|
| ΔE vs first step | 0.00 | 11.49 | 23.38 | 25.67 | **29.59** | 6.05 |

The profile rises monotonically to 29.59 kcal/mol and then **drops by 23.54 kcal/mol** in the final step, in which C2–C8 reaches a bonded 1.55 Å. The scanned subspace therefore contains **no cyclised minimum** — the structure at the last point relaxes away from the ring-expanded arrangement. The face label flips cis → ambiguous → trans along this scan.

**(c) NEB string calculations.** Both runs (S⁺ → I3_cis⁺ and S⁺ → I3_trans⁺) were stopped while the barrier was still monotonically decreasing, so their values are **upper bounds**:

| | last reported ORCA barrier | interpolated profile maximum |
|---|---|---|
| cis path | 0.20469683 Eh = **128.45 kcal/mol** | **145.24 kcal/mol** (path fraction 0.507) |
| trans path | 0.19875420 Eh = **124.72 kcal/mol** | **175.14 kcal/mol** (path fraction 0.605) |

The barrier histories are monotone decreasing right up to cancellation (cis: 0.30086 → 0.20470 Eh over the last 20 iterations; trans: 0.25991 → 0.19875 Eh), so the converged barriers can only be lower.

**Activation requirement.** Whichever description is used — a local bond opening (≈ 21.8 kcal/mol), a concerted two-coordinate scan (≈ 29.6 kcal/mol) or a string calculation (≥ 125 kcal/mol as an upper bound) — the C1–C2 → C2–C8 ring expansion is the demanding step of the sequence, and no calculation here resolved it into a converged transition state.

### 3.3 The closure step: a located stationary point that is *not* a bond-forming TS

One stationary point for the C1–C7 closure was located on the radical-cation surface (`OptTS Freq`, charge +1, multiplicity 2, 92 optimisation cycles, converged, ORCA printed the stationary-point phrase):

* E = **−845.158686474979 Eh**;
* one imaginary mode at **−133.73 cm⁻¹**; the lowest real mode is at 33.88 cm⁻¹;
* d(C1,C7) = 1.8994 Å (the product bond is 1.5424 Å);
* the IRC ran in both directions and converged (forward max|G| = 0.0400 Eh/Bohr over steps 10–16, backward max|G| = 0.0379 Eh/Bohr over steps 1–8, TS at step 9 with max|G| = 0.000040 Eh/Bohr; 16 path frames).

Energetically it lies **4.71 kcal/mol** above I3_cis⁺ and **6.73 kcal/mol** above I3_trans⁺.

**The reaction-mode analysis contradicts the transition-state assignment.** The last `NORMAL MODES` block of the log was parsed as a 111 × 111 matrix (3N for 37 atoms; validated against the printed 111 frequencies, and the log's last Cartesian geometry matches the retained structure to 0.0 Å). Displacing along the imaginary mode by ±0.02 Å and reading the internal coordinates back gives:

| Property of the imaginary mode (−133.73 cm⁻¹) | Value |
|---|---|
| Fraction of squared displacement on the ring CH₂ group (rows 5, 6, H22–H25) | **0.9827** |
| Fraction on the two bond-forming atoms C1 + C7 | **0.0006** |
| Antisymmetric response of d(C1,C7) | **0.00054 Å per 0.02 Å step** |
| Largest torsional response (C6–C7–C8–aryl_ipso) | 0.0394 ° per 0.02 Å step |
| Ratio bond response / torsion response | **0.0137** |
| Top displaced atoms | H22 0.535, H23 0.521, H25 0.444, H24 0.425, C5 0.154, C6 0.152 |

The lowest real mode (33.88 cm⁻¹) behaves the same way (C1–C7 response 0.00026 Å; 0.38 % on C1+C7). Consistently, the **IRC path never leaves d(C1,C7) = 1.8753–1.9346 Å** and never approaches the 1.5424 Å product bond; all 16 frames are cis-labelled with d(C1,C2) = 3.38–3.42 Å and d(C2,C8) = 1.5244–1.5279 Å, i.e. the path stays inside the *open* region.

**Conclusion.** The located point is a **cis-flavoured soft-mode saddle point on the closure coordinate, not a verified first-order bond-forming transition state**. The 4.71 / 6.73 kcal/mol figures are therefore **conditional energy differences along that coordinate**, and are labelled as such throughout.

### 3.4 Mulliken spin assignment of the intermediates

| Species | C1 (row 4) | C7 (row 11) | Σ atomic spin | Reading |
|---|---|---|---|---|
| I3_cis⁺ | +0.7082 | +0.1940 | 1.0 | C1-centred radical cation with partial spin on the partner C7 |
| I3_trans⁺ | +0.9095 | +0.0311 | 1.0 | more strongly localised on C1 |
| I3_cis (triplet) | +0.9022 | +0.8492 | 2.0 | genuine 1,3-diradical |
| I3_trans (triplet) | +0.9008 | +0.8517 | 2.0 | genuine 1,3-diradical |
| TS | +0.4911 | +0.2841 | 1.0 | spin partly collapsed towards C1 |

This is the electronic fingerprint of the proposed precursor: a 1,3-diradical in which the two radical centres are exactly the two atoms whose bond must be formed.

---

## 4. Deliverable 3 — cis/trans formation preference from a matched, explicitly defined precursor

### 4.1 Definition of the comparison

**Precursor (explicitly defined):** the open ring-expanded 1,3-diradical cation I3 — C1–C2 cleaved, C2–C8 formed, C1–C7 still open — on the **doublet radical-cation surface**, which is the surface populated by the energetically favoured reductive-quenching channel (§2.4). The neutral triplet analogue is examined as the alternative state.

**Comparison:** two *matched* relaxed closure profiles, one for the cis face and one for the trans face, each scanned over the **same six constrained values of d(C1,C7)** (2.10, 1.98, 1.86, 1.74, 1.62, 1.50 Å) with all other degrees of freedom relaxed. The face audit confirms the profiles are clean: **6/6 cis**, **6/6 trans**, **6/6 cis** and **6/6 trans** labels respectively for the cis-cation, trans-cation, cis-triplet and trans-triplet scans, with **zero ambiguous labels**.

### 4.2 Radical-cation surface (the state that carries the reaction)

| d(C1,C7) (Å) | 2.10 | 1.98 | 1.86 | 1.74 | 1.62 | 1.50 |
|---|---|---|---|---|---|---|
| E(cis) − E(first step), kcal/mol | 0.00 | 0.24 | 1.16 | 2.70 | **3.27** | 2.55 |
| E(trans) − E(first step), kcal/mol | 0.00 | 2.36 | 4.59 | 7.22 | 9.36 | **12.33** |
| **E(cis) − E(trans), kcal/mol** | **−7.32** | **−9.44** | **−10.76** | **−11.84** | **−13.41** | **−17.10** |

* The **cis-face profile is non-monotonic**: it rises to a maximum of **3.27 kcal/mol at 1.62 Å** and then *falls* by 0.75 kcal/mol to 1.50 Å.
* The **trans-face profile rises monotonically** to **12.33 kcal/mol**.
* At every matched coordinate the cis profile is lower, and the gap **widens** from 7.32 kcal/mol at the open end to 17.10 kcal/mol at the closed end.

### 4.3 Neutral triplet surface (alternative state)

| d(C1,C7) (Å) | 2.10 | 1.98 | 1.86 | 1.74 | 1.62 | 1.50 |
|---|---|---|---|---|---|---|
| E(cis) − E(first step), kcal/mol | 0.00 | 12.00 | 26.92 | **32.05** | 28.17 | 28.03 |
| E(trans) − E(first step), kcal/mol | 0.00 | 11.42 | 25.86 | 42.60 | 45.37 | **46.97** |
| **E(cis) − E(trans), kcal/mol** | +2.47 | +3.05 | +3.53 | **−8.09** | **−14.74** | **−16.47** |

The cis branch is lower **only in the contracted region** (≤ 1.74 Å); in the open region (≥ 1.86 Å) the trans triplet is lower by 2.5–3.5 kcal/mol. The sign of the difference therefore changes along the coordinate on the triplet surface.

### 4.4 Conditional formation comparison against the located stationary point

Referencing the single located stationary point (§3.3) gives **4.71 kcal/mol** above I3_cis⁺ and **6.73 kcal/mol** above I3_trans⁺; the trans-face closure TS was never located, so 6.73 kcal/mol is an **upper bound** on the trans-face closure requirement.

### 4.5 Prediction

> **For the open 1,3-diradical cation precursor I3, the cis relative configuration is predicted to be the favoured one in product formation.** The evidence is the matched, geometry-by-geometry comparison above: the cis-face closure profile is lower than the trans-face profile at every scanned coordinate on the radical-cation surface, by 7.3 → 17.1 kcal/mol, and by 8.1 → 16.5 kcal/mol in the contracted region of the triplet surface.

This is a **conditional** statement about the *closure step of a specified precursor on a specified surface*. It is **not** a statement about product stability (§5), **not** a statement about the whole reaction from S(+) (the ring-expansion barrier is untouched by the closure analysis), and **not** a photophysical explanation of why the precursor is populated in the first place.

---

## 5. Formation preference vs product stability — two different questions

### 5.1 Product stability favours cis

| Quantity | Value |
|---|---|
| E(P_trans) − E(P_cis), electronic energy | **+18.13 kcal/mol** |
| G(P_trans) − G(P_cis), 298.15 K, 1 atm, RRHO, no cut-off | **+19.61 kcal/mol** |
| E(P_trans) − E(P_cis), M06-2X/def2-SVP | **+15.81 kcal/mol** (recomputed from the retained single points: 15.8104) |

### 5.2 But the cis-forming precursor branch is not the accessible one

The two open cations differ by only **2.02 kcal/mol** (E(I3_cis⁺) − E(I3_trans⁺), wB97X-D3) or **1.29 kcal/mol** (M06-2X); the neutral triplets by 1.20 kcal/mol. However, when the cis face is imposed on the **trans-face** skeleton — i.e. the aryl group and its hydrogens mirrored through the C1–C6–C7 plane so that the trans-face bond lengths are kept — the resulting fixed-coordinate structure lies

* **+31.88 kcal/mol** above I3_trans⁺ (wB97X-D3), and
* **+31.51 kcal/mol** above I3_trans⁺ (M06-2X; recomputed from the retained single points: 31.5136),

i.e. essentially the same penalty. The neutral-triplet analogue of the same comparison gives **+9.84 kcal/mol** (aryl-reflected matched cis-face triplet − I3_trans triplet).

**So the cis-forming branch is the lower one only when the two branches are compared at matched internal geometry along the closure coordinate; it is *not* the thermodynamically accessible configuration of the open diradical.** This is the single most important qualification of the selectivity conclusion.

### 5.3 Thermal terms change the precursor ordering

G(I3_trans⁺) − G(I3_cis⁺) = **−1.51 kcal/mol** at 298.15 K / 1 atm, i.e. the electronic-energy ordering of the two open minima (cis 2.02 kcal/mol higher) is **reversed** once thermal and entropic terms are added. The precursor ordering itself is therefore not robust, and no population-weighted dr can be extracted.

### 5.4 How the two branches can interconvert

A relaxed dihedral scan of the aryl face about the C6–C7 bond of the open trans-face cation (`D 4 18 11 12 = 100.0, 210.0°`, 8 steps) gives:

| dihedral (°) | 100.0 | 115.7 | 131.4 | 147.1 | 162.9 | 178.6 | 194.3 | 210.0 |
|---|---|---|---|---|---|---|---|---|
| ΔE vs first step | 0.00 | −2.08 | −3.88 | −4.66 | −4.71 | **−4.72** | −4.07 | −3.09 |
| face label | trans | trans | trans | trans | trans | ambiguous | **cis** | cis |

The barrier to inverting the aryl face is only **4.72 kcal/mol**, and the face label flips from trans to cis between 178.571° and 194.286°. The precursor is therefore configurationally mobile: the cis-forming configuration is accessible from the trans-face precursor *at no more than ~5 kcal/mol of penalty*, which is exactly the size of the advantage the cis closure profile shows in the contracted region. This is why the preference is reported as qualitative and conditional rather than as a predicted dr.

---

## 6. Deliverable 4 — connecting the selectivity precursor and electronic state to the skeletal pathway, and reconciling contrary evidence

### 6.1 The connection

The chain is continuous and each link is computed:

1. **Photochemistry** — the 395 nm photon reaches the relaxed TXO triplet (adiabatic gap 3.1143 eV < 3.1388 eV) but no vertical state (§2).
2. **Redox** — TXO(T₁) + S → TXO(−) + S⁺ is exergonic by 7.0204 eV; the reverse (oxidative) channel is endergonic by 2.1292 eV. The reacting surface is therefore the **doublet radical cation**.
3. **Ring expansion** — S⁺ loses C1–C2 and gains C2–C8 (bond-list verified), giving the open 1,3-diradical cation I3 (d(C2,C8) = 1.5251 Å bonded; d(C1,C7) = 2.1146 Å open). I3 is only 7.79 kcal/mol above S⁺.
4. **Spin character** — I3⁺ is a C1-centred radical cation with partial C7 spin; the neutral analogue is a true 1,3-diradical (C1 +0.90, C7 +0.85).
5. **Closure** — the two radical centres are exactly the atoms whose bond must be formed; the located stationary point (d(C1,C7) = 1.8994 Å) has the spin partly collapsed towards C1 (C1 +0.4911, C7 +0.2841), i.e. a bonding-in-progress C1–C7 interaction — although the mode analysis shows this point does not actually deliver the closure.
6. **Selectivity** — the face of I3 is converted into the product face by this closure; the matched closure profiles of §4 favour cis.

### 6.2 Contrary and limiting evidence, reconciled

| Contrary result | Value | Reconciliation |
|---|---|---|
| Aryl-face inversion of the open cation | barrier **4.72 kcal/mol**, trans→cis flip between 178.571° and 194.286° | The precursor is mobile; the cis face is reachable from the trans precursor at low cost. This supports a *qualitative* cis preference but forbids a quantitative dr. |
| Earlier (stage-2) closure-scan family: two independent structures plus a matched third | **all 18 points trans-labelled**; cis−trans differences +0.33, +1.65, −2.61, −1.33, −0.17, +0.43 kcal/mol at 2.60, 2.38, 2.16, 1.94, 1.72, 1.50 Å | Those scans do not realise a cis face at all and the two branches **cross** within 2.61 kcal/mol. They were **superseded** by the explicitly face-matched profiles of §4, in which the face audit is 6/6 with zero ambiguous labels. Reported here as the strongest contrary evidence against a large cis bias. |
| Trans-face closure TS | never located: job_04df3b8c (111 cycles, E = −845.151110302232 Eh, 0 imaginary modes, **not converged**, no stationary-point phrase); job_60182e7b (E = −845.120993013716 Eh, ≥ 4 imaginary modes −769.13, −433.59, −265.11, −189.23 cm⁻¹) | The trans reference of §4.4 (6.73 kcal/mol) is an **upper bound**, so the true cis/trans difference in activation could be smaller than 2.02 kcal/mol. |
| Neutral-triplet closure OptTS runs | three converged soft-mode stationary points: −845.336516887860 (imag. −26.97), −845.336519906721 (imag. −24.64), −845.336270605581 (imag. −53.23) at d(C1,C7) = 2.50–2.56 Å | Not bond-forming TS; the triplet conclusion rests on the relaxed profiles, not on barriers. |
| C1–C2 opening scan | max 21.82 kcal/mol; the plateau returns an alkene (d(C2,C8) = 5.51 Å) | Opening C1–C2 alone is *not* the pathway to the bicycle; the C2–C8 bond must form in the same step. |
| Coupled ring-expansion scan | rises to 29.59 kcal/mol then drops 23.54 kcal/mol | No cyclised minimum in the scanned subspace; evidence against (not proof against) a concerted pathway. |
| Designed constrained scan (fixed C1–C2, scanned C2–C8) | never ran — ORCA 6.1 rejects a `Constraints` block inside `%geom` ("Error in [GEOM] block - Scan_Constraints - Line 10 (B)"), job_24161df0 exited 126 | One designed pathway remains untested; recorded as unresolved. |
| Gibbs energies of the open cations | G(trans) − G(cis) = −1.51 kcal/mol | Thermal terms reverse the precursor ordering; no population weighting is possible. |

**Net assessment.** The cis preference is supported by the matched conditional formation comparison and is *not* contradicted by the contrary evidence — but the contrary evidence (the 4.72 kcal/mol inversion barrier, the crossing earlier scan family, the missing trans TS, the reversed Gibbs ordering) sets the confidence at *qualitative*. A diastereomeric ratio or yield is not predicted, and the task explicitly excludes that.

### 6.3 Overall energetics of the computed pathway (electronic energy, wB97X-D3)

| Step | ΔE |
|---|---|
| S⁺ → I3_cis⁺ (ring expansion, minima) | **+7.79 kcal/mol** |
| I3_cis⁺ → closure stationary point | +4.71 kcal/mol |
| I3_cis⁺ → P_cis (closure, minima) | **−147.46 kcal/mol** |
| S⁺ → P_cis (overall) | **−139.67 kcal/mol** |
| S(S₀) → P_cis (neutral overall) | **+2.16 kcal/mol** (thermoneutral) |

The neutral overall reaction is essentially thermoneutral, consistent with the supplied 99 % isolated yield at room temperature.

---

## 7. Method sensitivity and near-degenerate results

* **Functional.** The two functional families agree on every sign that the conclusion depends on: product stability (18.13 → 15.81 kcal/mol, cis more stable), the matched cis-face penalty (31.88 → 31.51 kcal/mol), the open-cation ordering (2.02 → 1.29 kcal/mol) and the closure profiles. Only the magnitudes shift, and only the product-stability gap shifts noticeably (≈ 15 %).
* **Near-degenerate quantities** (treat as qualitative): the two open cations (2.02 kcal/mol electronic, reversed to −1.51 kcal/mol in Gibbs free energy); the two open triplets (1.20 kcal/mol); the earlier stage-2 closure branches (|Δ| ≤ 2.61 kcal/mol with a sign change along the coordinate); the aryl-face inversion barrier (4.72 kcal/mol, comparable to the cis advantage in the contracted region); the lowest real vibrational mode of the located stationary point (33.88 cm⁻¹, i.e. a very soft structure).
* **Reference to the located stationary point.** The 4.71 / 6.73 kcal/mol closure numbers are the most fragile values in this report because the point is a soft-mode saddle (§3.3). They are reported as conditional differences, never as barriers.

---

## 8. Validation summary

| Claim type | Validation performed |
|---|---|
| Minima (S, TXO, S⁺, I3 (both faces, both states), P_cis, P_trans) | ORCA `TightOpt + Freq`: optimisation converged, ORCA terminated normally, **0 imaginary perturbations** in every case, and the "stationary point" phrase printed. |
| Located closure stationary point | 92 optimisation cycles, converged, ORCA stationary-point phrase, exactly **one** imaginary mode (−133.73 cm⁻¹); IRC computed in both directions, converged (max|G| 0.0400 forward / 0.0379 backward Eh/Bohr, TS step 9 at max|G| = 0.000040). **Chemical assignment of the mode was checked and failed** — it is a ring-CH₂ mode, not the closure coordinate (§3.3). |
| Reaction path / connectivity | Bond lists from interatomic distances of the retained geometries in a common atom order, ring cycles enumerated from the adjacency graph, and set differences between structures (2 bonds formed / 1 broken for the overall change; 1/0 for the closure; 1/1 for the expansion). NEB image geometries read directly from the NEB runs. |
| Geometry provenance | Every staged input geometry was byte-compared with the producing job's output (`md5` of the coordinate columns): the four matched closure scans, the two I3 cations, the two I3 triplets, both products, the closure TS and the substrate radical cation all match their stated parents. The two "vertical" ionisation/attachment single points were verified to use the *S₀* geometry (identical to the S₀ optimisation input), so they are genuinely vertical. |
| Mode-matrix parsing | The ORCA `NORMAL MODES` block was parsed as 111 × 111 (3N for 37 atoms), checked against the 111 printed frequencies, and cross-checked against the log's last Cartesian geometry (max difference **0.0 Å**). |
| Scan profiles | Each relaxed scan was read from the ORCA "RELAXED SURFACE SCAN RESULTS" table *and* from the retained trajectory; the face label of every scanned point was recomputed from the geometry, not inherited. |
| Extraction | The stage-4 extraction program parsed all retained ORCA logs with **0 parse errors**; every value in `results.json` is recomputed inside the assembly program from those artefacts rather than transcribed. |

---

## 9. Unresolved findings and failed attempts (full list in `results.json`)

1. **The located closure stationary point is a soft-mode saddle, not a validated bond-forming TS** (§3.3) — the 4.71 / 6.73 kcal/mol values are conditional.
2. **No trans-face closure TS was located** (two failed runs recorded above) — the trans activation requirement is bounded, not computed.
3. **The three neutral-triplet closure OptTS runs are soft-mode stationary points** and cannot be used as barriers.
4. **The earlier stage-2 closure-scan family** is trans-labelled throughout and crossing; superseded by the face-matched profiles, retained as contrary evidence.
5. **Both NEB runs were cancelled** while the barrier was still falling — the quoted values are upper bounds.
6. **The designed constrained ring-expansion scan never ran** (ORCA 6.1 rejects `Constraints` inside `%geom`).
7. **Additional agent-cancelled runs** (runtime reasons, no results): the matched trans-face OptTS (job_fa11f58a), the trans-face triplet OptTS (job_1f342ab8) and the substrate-anion optimisation (job_11180b00).
8. **Gate-failed structures excluded**: the stage-2j matched geometries (job_7b334214) and the stage-3b reflected structures that failed the geometric acceptance gate (jobs 34db3abf, 9409900c, af450e2f, a3614319, c526bed2, 6f07bbf0, d4d35c31, 8c1b568b — the last one has an empty job directory) produced wrong energies or nothing and are used nowhere. Only the trans-face cation and trans-face triplet passed the reflection gate; the reflections of the cis-face cation (min distance 0.0421 Å, ΔNRE 596.37 Eh) and cis-face triplet (0.5071 Å, 210.75 Eh) failed it.
9. **Triplet reference energies** come from Opt+Freq runs that completed the optimisation and printed the final energy but then failed inside the numerical frequency solver (job_5bcff5a8, job_e6caabf7); the surviving Freq runs on byte-identical geometries confirm 0 imaginary modes for both triplet minima.
10. **No photophysical network, no ISC rate, no lifetime, no quenching rate** was computed (out of scope by instruction).
11. **No dr or yield is predicted**; the experimental relative configuration is not supplied, so the prediction cannot be compared with experiment.
12. **Stage-0 geometry defect**: the initial sensitiser file was quinonoid (C=O 1.2798 Å) rather than a true thioxanthone (1.2194 Å after optimisation; RMSD 0.0540 Å for TXO, 0.1180 Å for the substrate). All vertical excitation energies were therefore recomputed on optimised geometries; the stage-0 values (TXO S₁ 3.411 eV, TXO T₁ 2.727 eV, S S₁ 4.131 eV, S T₁ 3.588 eV) are retained in the dataset for comparison only and support no conclusion.
13. **Doublet and triplet surfaces are never compared with each other.**

---

## 10. Scope of the supported inference

Supported by the computations:

* The 395 nm photon accesses the **relaxed TXO triplet** and no vertical state of either species.
* The energetically open redox channel to the substrate is **reductive quenching**, placing the rearrangement on the **doublet radical-cation surface**.
* The supplied skeleton is made by exactly **two** skeletal bond changes, verified from computed bond lists, with the open 1,3-diradical cation as the common precursor of both candidate products.
* The **ring expansion** is the demanding step (≈ 21.8 kcal/mol locally, ≥ 125 kcal/mol as an NEB upper bound) and was **not** resolved into a converged barrier.
* On a **conditional, matched-coordinate comparison of the C1–C7 closure of the open diradical cation**, the **cis** relative configuration is favoured, by 7.3–17.1 kcal/mol on the cation surface; the same ordering holds in the contracted region of the triplet surface.
* **Product stability** also favours cis (+18.13 kcal/mol electronic, +19.61 kcal/mol Gibbs), but this is a separate question, and the cis-forming precursor branch is 31.88 kcal/mol above the trans-face open cation at matched geometry.

Not supported (and explicitly not claimed):

* Any quantitative diastereomeric ratio, yield or product distribution.
* A complete photophysical network, ISC rate, lifetime or quenching rate.
* A converged barrier for the ring expansion, or a validated bond-forming transition state for the closure.
* Any comparison with the experimental relative configuration, which was not supplied.
* The absolute configuration of the product.

---

## 11. Files

* Submission payload: `report/results.json` (100 metrics, 9 claims, 43 evidence entries, 18 states, 6 models, 13 unresolved findings).
* Stage-4 dataset (all ORCA energies, scans, thermochemistry): `outputs/execution_jobs/job_b34de18e329c4381bbeb576a08cf9edf/outputs/stage4_v4_json`.
* Stage-5 final evidence audit (reaction mode, spin audit, connectivity, bond changes, IRC path): `outputs/execution_jobs/job_44bdb482489c4a288f8b9b5f02a09481/outputs/final_audit_json`.
* Assembly program: `code/build_submission.py` (job `job_70b0b9d6789542839043a45c5b000e64`).
* Every native ORCA input deck is retained in `code/orca/`, and every native log, geometry and trajectory is retained under `outputs/execution_jobs/<job_id>/`; the exact paths are listed per evidence entry in `results.json`.
