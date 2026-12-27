# Molecular account of the luminescence and light-induced ROS-related behaviour of YBL-OH, YBL and YOL

## 1. Direct answer

**All three dyes are the same chromophore with a different terminal ring and a different N-alkyl tail: a 4-(diphenylamino)phenyl donor joined to a thiophene, an (E)-CH=CH bridge and a cationic N-heteroaromatic acceptor. Their long-wavelength emission is a single intramolecular donor-to-acceptor charge-transfer (ICT) transition that is present in all three molecules and does not need a dye-class label to explain; the three differ in how far that transition is shifted, and in how the donor is twisted. Their energetic propensity to reach a triplet is the same order of magnitude in all three (S0→T1 gaps of 1.27–1.41 eV in the gas phase and 1.52–1.72 eV in SMD ethanol at the tuned range-separation parameter), so the calculations do NOT support a distinct, molecule-specific photochemical rate or ROS yield. The only structural difference that the calculations resolve cleanly is the extent of donor twisting, and that difference acts on the *magnitude* of the charge transfer, not on its existence.**

Key numbers (all at the ORCA-optimized cation geometry, wB97X-D3/def2-SVP, range-separation parameter tuned per molecule, T = 298.15 K is *not* a calculated quantity here — no thermal or temperature-dependent property was computed; see Limitations):

| Quantity | YOL | YBL | YBL-OH | Unit |
|---|---|---|---|---|
| Tuned μ (frontier self-consistency `argmin |ε_HOMO + IE|`) | 0.10 | 0.10 | 0.10 | a.u. |
| Residual of that criterion | +0.130 | +0.102 | +0.126 | eV |
| E(S1), restricted TDA-TDDFT, gas, μ=0.10 | 2.076 | 2.008 | 1.996 | eV |
| λ(S1) corresponding | 597 | 617 | 621 | nm |
| E(S1), restricted TDA-TDDFT, SMD ethanol, μ=0.25 | 3.008 | 2.759 | 2.921 | eV |
| λ(S1) corresponding | 412 | 449 | 425 | nm |
| dSCF fundamental gap, gas, μ=0.10 | 3.812 | 3.636 | 3.670 | eV |
| dSCF fundamental gap, SMD ethanol, μ=0.10 | 2.053 | 1.806 | 1.886 | eV |
| S0→T1 gap ΔE_ST, gas, μ=0.10 | 1.369 | 1.275 | 1.410 | eV |
| S0→T1 gap ΔE_ST, SMD ethanol, μ=0.10 | 1.720 | 1.519 | 1.650 | eV |
| Donor (triphenylamine + central phenyl) charge gain on S1 | +0.399 | +0.355 | +0.354 | e |
| Acceptor (thiophene + bridge + cationic ring) charge gain on S1 | −0.390 | −0.348 | −0.341 | e |
| Triphenylamine share of the cation HOMO, μ=0.10 | 41.7 | 38.7 | 42.6 | % |
| Cationic-ring share of the cation LUMO, μ=0.10 | 46.2 | 54.9 | 59.9 | % |
| Dominant NTO of S1 (hole → electron) | TPA → cationic ring | TPA → cationic ring | TPA → cationic ring | — |
| NTO occupation of that pair | 0.979 | 0.974 | 0.979 | — |

The direct answers to the three comparisons asked for are therefore:

1. **Long-wavelength behaviour.** In all three cations the lowest bright excitation is a donor→acceptor charge transfer (HOMO on the triphenylamino/central-phenyl unit, LUMO on the cationic ring system), with the bridge and thiophene carrying 15–23 % of the LUMO and the donor fragment carrying 39–43 % of the HOMO. The vertical transition is at 1.996–2.076 eV in the gas phase (597–621 nm) and blue-shifts to 2.76–3.01 eV (412–449 nm) in SMD ethanol at μ=0.25. The reason all three fluoresce in the long-wavelength region is the same molecular reason: an extended donor–acceptor ICT chromophore. The *ordering* in the gas phase (YBL-OH ≈ YBL < YOL) differs from the SMD-ethanol ordering (YBL < YBL-OH < YOL) and both differ from the μ=0.25 gas-phase ordering, so the ordering of the three is not a robust molecular ranking.
2. **Aggregation-sensitive emission.** The calculations support a *structural* premise for it: the three cations differ strongly in the twist of the triphenylamino donor relative to the conjugated bridge (θ_amine_central = 58.8° for YOL, 63.6° for YBL, 83.9° for YBL-OH; θ_bridge_cationring = 1.8°, −40.3°, −57.1°). A donor that is twisted out of the conjugated plane has its lone pair less efficiently coupled to the acceptor, so the ICT transition is weaker and the state is less delocalised. This gives a physically coherent reason why the emission of all three is sensitive to the environment and to aggregation (dye–dye coupling changes the twist and the CT character), but the calculations describe *isolated monomers*; they do not contain an aggregate, a packing arrangement, or a concentration, so they do not compute an aggregation-induced shift or a quantum yield.
3. **Energetic propensity vs. established photochemical rate.** The calculations establish an *energetic propensity*: in all three molecules the S0→T1 gap is small (1.27–1.41 eV gas; 1.52–1.72 eV SMD ethanol) compared with the S0→S1 excitation (2.00–2.08 eV gas), and the lowest triplet is a delocalised state spread over the whole π-system (thiophene 0.50–0.53 e, cationic ring 0.56–0.67 e, ethene bridge 0.32–0.35 e, central phenyl 0.24–0.27 e, triphenylamine 0.26–0.28 e; Mulliken spin sum ≈ 2 e, ⟨S²⟩ ≈ 2.013). A small singlet–triplet gap plus a delocalised triplet is exactly the energetic condition for efficient intersystem crossing — but it is only a condition. **No intersystem-crossing rate, no ROS yield, and no triplet-quenching or oxygen-reaction rate constant is computed here.** The observation that all three dyes raise a total-reactive-oxygen-species indicator under 470 nm illumination is consistent with this shared energetic propensity but does not follow from it, and the different ROS-indicator readings between the dyes do not establish different molecular rate constants.

## 2. Action sequence, software backend, chemistry method/model, temperature, key parameters

### 2.1 Action sequence actually executed (all as managed jobs)

| Stage | Action | Managed job id(s) |
|---|---|---|
| 0 | RDKit ETKDGv3 embedding + MMFF of the three cations from the supplied SMILES; xTB (GFN2) pre-optimization | `job_12615a16d5ad4cf68ae2fe56b2345b6c`, `job_816a570d946f49a49e86b803f175bb85` |
| A1 | ORCA 6.1.1 geometry optimization of each cation, `! wB97X-D3 def2-SVP TightSCF Opt`, `%pal nprocs 12`, `%maxcore 1500`, `%scf MaxIter 300`, `%geom MaxIter 200`, charge +1 / multiplicity 1, gas phase | `job_fb5670ecea084d73aa2338cb01c11e57` (YOL), `job_07061ef52824403eb16391c515da9751` (YBL), `job_637c150b83f746cda73df1c688ecef7b` (YBL-OH) — all three printed `*** THE OPTIMIZATION HAS CONVERGED ***` |
| A2 | Torsional/RIM analysis of the optimized cations (RDKit connectivity rebuilt from the stage-0 SMILES, SSSR rings, signed torsions) | `job_285628bb437941989893d834edd6c800` (and the superseded earlier run `job_ca1ed65e4b624ac09d8f0d40692eac80`) |
| B1 | ORCA deck A: μ scan of cation singlet / neutral doublet / dication doublet / cation triplet single points on the optimized geometries, `Print[ P_AtPopMO_M ]` | `job_8f80f5410dc44fc49e8bdbb4c31bf2b6` (YOL), `job_64cd01858d044014b25976724561e7e1` (YBL), `job_48e64b85397a47d08a3bb99246fb59f4` (YBL-OH) |
| B2 | ORCA deck B: restricted TDA-TDDFT singlets at each μ plus one SMD-ethanol job, `nroots 6`, `DoNTO true`, `NTOStates 1,2,3` | `job_c8a0ad64193147408885f7e5c9096daa` (YOL), `job_2b8e89f6b19a42a3a391d3349308790b` (YBL), `job_41fa9ed4c22a4edaad920afb8b487386` (YBL-OH) |
| B3 | ORCA deck C: TDA-TDDFT with `UPOP true` → ground-state and unrelaxed IROOT-1 Hirshfeld densities | `job_443445b8c5424df38b2931881383f243` (YOL), `job_8e07e68bb2b649f6809e41be4637b045` (YBL), `job_081c62954dbb47da900bfae05471765e` (YBL-OH) |
| B4 | ORCA deck E: extended μ scan (μ = 0.05, 0.10, 0.40 for cation/neutral/dication/triplet and the missing TDDFT singlets) | `job_172b27024ae74695846c206fc7fd4ae8` (YOL), `job_647fb9dd63964a9dba9800212321b97f` (YBL), `job_8ec65b9beb324227ba859e78e8063e1c` (YBL-OH) |
| B5 | ORCA deck F: dication doublet and cation triplet single points at μ = 0.35 (to complete the grid) | `job_3f2cdf77ecca4f83bb2e6f73bfd7d593` (YOL), `job_da34e3b2c49d4b45a685dfc2b6217357` (YBL), `job_9bfbc9124839498bb51d44121b6a45c6` (YBL-OH) |
| B6 | ORCA deck G: **restricted** TDA-TDDFT singlets at μ = 0.05, 0.10, 0.40 (replacing the contaminated deck-E jobs — see §5) and the cation triplet at μ = 0.05 | `job_cfc7f63664354965ad4f1c1cce1af49b` (YOL), `job_5680d3ac8af94677941a1d39e5bd0bfb` (YBL), `job_18867326d5c8413d883c7a364a1921c4` (YBL-OH) |
| B7 | ORCA deck H: SMD-ethanol dSCF set (cation singlet / neutral doublet / dication doublet / cation triplet) at the tuned μ = 0.10 | `job_6298a6a35069495da438726befa103a2` (YOL), `job_9cb26df5b651479c828b82620ee60dc8` (YBL), `job_b118439583f04953b4ff8295e2de0ac8` (YBL-OH) |
| C | Consolidation of all raw ORCA stdout into one table of vertical quantities | `job_8544e353ee024ea2b9ed563cd403d9a7` (supersedes `job_27237793fa044114ad4480083ac71b05`, `job_9b06144e1a454572b74ba56e6641353b`, `job_5eb725e8e4f34931a0df7219d3fdd851`, `job_3f89b49302a74ef8beb111ff6d7079f7`, `job_4b0b6e7eddc847f68d2941d3f312dc9f`, `job_5346fbb114974676b38bd680f2668cfb`, `job_fddcff7a02ba49f4b29ac432abf16a4f`) |

### 2.2 Software backend

* **ORCA 6.1.1** with the matching **OpenMPI 4.1.8** runtime, invoked through the toolbox native-software layer (`software_id="orca"`, `executable="orca"`, argv `["input.inp"]`), `calculation_intent="single_point"` (geometry optimizations used the same native layer with `Opt` in the deck). Every ORCA job reported `normal_termination` and `scf_converged=true` in the managed-job observations; the three geometry optimizations additionally printed `THE OPTIMIZATION HAS CONVERGED`.
* **RDKit 2025.09.5** inside the `core` Python runtime for connectivity, SSSR ring perception and conformer embedding (`submit_analysis_program`).
* **xTB (GFN2)** for the pre-optimization stage.

### 2.3 Chemistry method / model

* **Functional / basis:** `wB97X-D3` (range-separated hybrid) with `def2-SVP`, i.e. the long-range-corrected method required by the route document. `TightSCF`, `%scf MaxIter 300`.
* **Range-separation parameter:** `RangeSepEXX true`, `RangeSepMu μ`, with **μ tuned separately for each molecule** over the grid μ = 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40.
* **Electronic states (explicit charge and multiplicity in every job):** cation singlet (q = +1, mult 1, N_el = 298/302/302), neutral doublet (q = 0, mult 2), dication doublet (q = +2, mult 2), cation triplet (q = +1, mult 3, unrestricted / UHF).
* **Environment:** gas phase for the μ scan; **SMD continuum ethanol** (`%cpcm smd true, SMDsolvent "ethanol"`) for one TDDFT singlet set (deck B, μ = 0.25) and for the full dSCF + S0→T1 set at the tuned μ = 0.10 (deck H). The **bromide counterion is not included** — it is not treated explicitly anywhere; it is a spectator in these isolated-cation calculations and is declared as such.
* **Excited states:** restricted **TDA-TDDFT**, `nroots 6`, `DoNTO true`, `NTOStates 1,2,3`; `UPOP true` for the ground-state vs. unrelaxed IROOT-1 Hirshfeld densities.
* **Population analyses:** Mulliken atom populations per MO (`Print[ P_AtPopMO_M ]`), Mulliken atomic charges and spin populations, UHF natural-orbital occupations (`Print[ P_UNO_OccNum ]`, `Print[ P_UNO_AtPopMO_M ]`), Hirshfeld charges (`Print[ P_Hirshfeld ]`).
* **Parallelism / memory:** `%pal nprocs 16` (12 for the optimizations), `%maxcore 1100` (1500 for the optimizations); managed-job limits 16 CPU cores / 30 000 MB per ORCA job, three ORCA jobs run concurrently within the 48-core / 204 800 MB task budget.
* **Temperature:** **no temperature-dependent quantity was computed.** All energies are 0 K electronic energies / vertical energies at the optimized geometry; no entropy, free energy, thermal population, or temperature effect enters any number in this report. The only "conditions" attached to the reported quantities are: gas phase vs. SMD ethanol, the range-separation parameter μ, the geometry being the relaxed cation geometry, and vertical (non-relaxed) excitation.

### 2.4 Energy definitions used (comparable across the three molecules)

All derived quantities are **vertical** quantities at the same relaxed cation geometry, using the same method and the same μ, so they are directly comparable between the three dyes:

* `IE(μ) = E(dication, q=+2, mult 2) − E(cation, q=+1, mult 1)`
* `EA(μ) = E(cation, q=+1, mult 1) − E(neutral, q=0, mult 2)`
* `gap_dSCF(μ) = IE − EA`
* `ΔE_ST(μ) = E(cation triplet, q=+1, mult 3) − E(cation singlet, q=+1, mult 1)` — an **unrestricted Kohn–Sham** triplet, ⟨S²⟩ ≈ 2.013
* `E_S1(μ)` = restricted TDA-TDDFT S0→S1 vertical excitation energy (and f(S1) from the electric-dipole table, fosc(D2))
* `orbital gap = ε_LUMO − ε_HOMO` — an **orbital** gap, explicitly *not* an excitation energy

**Range-separation-parameter tuning (primary criterion, fixed before any spectrum was inspected and applied identically to all three molecules):**

`μ* = argmin_μ |ε_HOMO(μ) + IE(μ)|` — i.e. the functional's frontier-orbital energy made self-consistent with the ionisation potential computed with the same functional at the same geometry. This uses **no spectral information at all**, so it cannot be contaminated by the desired ranking. Residuals at every grid point are reported so that the reader can see the minimum is interior:

| μ (a.u.) | YOL | YBL | YBL-OH |
|---|---|---|---|
| 0.05 | +0.520 | +0.485 | +0.515 |
| 0.10 | **+0.130** | **+0.102** | **+0.126** |
| 0.15 | −0.154 | −0.177 | −0.155 |
| 0.20 | −0.367 | −0.388 | −0.368 |
| 0.25 | −0.530 | −0.550 | −0.530 |
| 0.30 | −0.658 | −0.679 | −0.658 |
| 0.35 | −0.764 | −0.785 | −0.763 |
| 0.40 | −0.854 | −0.878 | −0.851 |

The residual crosses zero between μ = 0.10 and μ = 0.15 for all three, so μ* = 0.10 a.u. is an interior minimum (grid-refined) for every molecule, with a residual of +0.10 to +0.13 eV. The three molecules select the *same* μ; the tuning is therefore per-molecule in procedure but coincides in value.

**Independent cross-check:** `μ* = argmin_μ |gap_dSCF(μ) − E_S1(μ)|` gives μ = 0.40 for all three, with residuals 0.88 eV (YOL), 0.84 eV (YBL), 0.79 eV (YBL-OH). The two criteria **disagree** (0.10 vs 0.40) and the gap-matching residual is large. This is reported honestly rather than reconciled: the dSCF gap at μ = 0.10 (3.6–3.8 eV gas) is much larger than the TDDFT S1 (2.0–2.1 eV), i.e. the *orbital/DFT* gap and the *excitation* gap do not agree at any μ on the grid, which is the well-known self-interaction / derivative-discontinuity deficiency of semilocal and global-hybrid DFT gap estimates. **The two criteria therefore bracket the answer rather than confirm it.** Because the primary criterion uses no spectral data, the primary μ = 0.10 is the one used for all conclusions below.

### 2.5 Fragment definition (used for every spatial descriptor)

Six fragments partition all atoms of each cation; every hydrogen inherits the fragment of its heavy-atom parent:

| Fragment | YOL (atoms) | YBL | YBL-OH | Content |
|---|---|---|---|---|
| triphenylamine | 23 | 23 | 23 | amine N + the two complete outer phenyl rings (the donor) |
| central_phenyl | 10 | 10 | 10 | the 4-(diphenylamino)phenyl ring linking donor and thiophene |
| thiophene | 7 | 7 | 7 | complete thiophene ring incl. S |
| ethene_bridge | 4 | 4 | 4 | the (E)-CH=CH linker |
| cationic_system | 10 | 16 | 16 | the cationic N-heteroaromatic ring (fused quinolinium for YBL / YBL-OH) |
| alkyl_chain | 28 | 28 | 26 | N-alkyl chain (+ terminal OH for YBL-OH) |

## 3. Important intermediate tool results

### 3.1 Identity and state validation (route §5)

Every ORCA job's printed electron count was checked against `Z_nuclear − formal charge` computed independently from the SMILES by RDKit. **All 37 single-point jobs per molecule pass** (`state_identity_all_ok = true` for YOL, YBL and YBL-OH). The cation graph was rebuilt from the supplied SMILES and matched atom-for-atom to the ORCA geometry files (element-by-element check, 82/88/86 atoms). Charge and multiplicity were declared in every deck and verified from the log text, not assumed.

### 3.2 Relaxed ground-state structures and the triphenylamine / bridge torsions

`theta_amine_central` = C_ortho–N–C_ipso(N)–C_ipso(thiophene) (tilt of the triphenylamine N out of the central phenyl plane); `theta_thiophene_central` = rotation of the thiophene about the central-phenyl/thiophene bond; `theta_thiophene_bridge` = rotation of the ethene bridge about the thiophene–C2 bond; `theta_bridge_cationring` = twist of the cationic ring about the vinyl2–C4 bond; `delta_N_thiophene` = composite donor-to-bridge dihedral. All values in degrees, folded to [−90, +90]:

| Torsion | YOL | YBL | YBL-OH |
|---|---|---|---|
| theta_amine_central | 58.82 | −63.59 | 83.87 |
| delta_N_thiophene | −57.38 | 21.04 | 86.01 |
| theta_thiophene_central | −21.11 | 28.34 | 35.40 |
| theta_thiophene_bridge | 2.92 | 1.09 | 9.32 |
| theta_bridge_cationring | 1.78 | −40.33 | −57.06 |
| theta_amine_outerphenyl_1 / _2 | −24.04 / −24.06 | 18.55 / 16.74 | 16.37 / 11.98 |
| C(thiophene)–C(vinyl1) [Å] | 1.4261 | 1.4249 | 1.4320 |
| C(vinyl1)=C(vinyl2) [Å] | 1.3656 | 1.3676 | 1.3644 |
| N⁺(cation)···N(amine) [Å] | 14.560 | 14.535 | 14.438 |

Reading: **YOL** keeps the ethene bridge and the central phenyl almost coplanar (2.9° and 1.8°) but tilts the donor by 58.8°. **YBL** breaks the conjugation on the acceptor side (bridge twisted 40.3° from the quinolinium ring) while its donor tilt is 63.6°. **YBL-OH** is the most twisted on both ends (donor 83.9°, bridge 57.1°, composite donor-to-bridge dihedral 86.0°). The N⁺···N separation is essentially the same in all three, so the donor and acceptor are not brought closer in any of them.

### 3.3 Frontier spatial character (Mulliken per-MO populations, μ = 0.10, gas)

Fraction of the printed MO population per fragment:

| Molecule | HOMO: TPA / central phenyl / thiophene / bridge / cationic / alkyl | LUMO: TPA / central phenyl / thiophene / bridge / cationic / alkyl |
|---|---|---|
| YOL | 41.7 / 30.5 / 17.2 / 5.6 / 4.1 / 0.1 | 1.2 / 5.6 / 23.0 / 22.2 / 46.2 / 1.3 |
| YBL | 38.7 / 31.2 / 17.7 / 6.0 / 5.6 / 0.3 | 1.2 / 4.7 / 19.1 / 18.7 / 54.9 / 1.1 |
| YBL-OH | 42.6 / 30.9 / 16.4 / 5.0 / 4.3 / 0.1 | 1.0 / 3.5 / 16.8 / 17.2 / 59.9 / 1.1 |

The alkyl chain contributes essentially nothing to either frontier orbital in all three (≤ 0.3 %), so the terminal-chain difference is **not** an electronic difference at the frontier; it is a solubility/aggregation modifier, not a chromophore modifier. The electron-accepting part of the LUMO grows in the order YOL < YBL < YBL-OH (46.2 → 54.9 → 59.9 %) exactly in the order in which the cationic ring grows (pyridinium → quinolinium → quinolinium) — the fused benzene of YBL/YBL-OH adds acceptor capacity.

### 3.4 The bright excitation is the same donor→acceptor CT in all three

TDA-TDDFT S1, NTO (dominant pair), occupation, and the fragment character of the hole and electron orbitals, all mapped through the identical SCF:

| Molecule | NTO hole → electron | Occupation | Hole fragment | Electron fragment | Hole % | Electron % |
|---|---|---|---|---|---|---|
| YOL | 148a → 149a | 0.979 | triphenylamine | cationic_system | 41.7 | 46.2 |
| YBL | 161a → 162a | 0.974 | triphenylamine | cationic_system | 38.7 | 54.9 |
| YBL-OH | 161a → 162a | 0.979 | triphenylamine | cationic_system | 42.6 | 59.9 |

Hirshfeld charge change between the ground-state density and the unrelaxed IROOT-1 density of S1 (deck C, μ = 0.25), summed per fragment, in units of e:

| Molecule | triphenylamine | central phenyl | thiophene | ethene bridge | cationic system | alkyl chain |
|---|---|---|---|---|---|---|
| YOL | +0.195 | +0.204 | −0.020 | −0.106 | −0.264 | −0.009 |
| YBL | +0.161 | +0.194 | +0.013 | −0.076 | −0.285 | −0.007 |
| YBL-OH | +0.161 | +0.193 | +0.054 | −0.061 | −0.334 | −0.013 |

So the excitation moves **+0.354 to +0.399 e onto the donor (triphenylamine + central phenyl)** and **−0.341 to −0.390 e onto the acceptor (thiophene + bridge + cationic ring)** in all three. The charge-transfer direction is identical; the magnitude differs by ~12 % (YOL largest, YBL ≈ YBL-OH).

### 3.5 The lowest triplet is delocalised over the whole π-system

Mulliken atomic spin populations summed per fragment, cation triplet, μ = 0.10, gas (electrons; total ≈ 2):

| Molecule | triphenylamine | central phenyl | thiophene | ethene bridge | cationic system | alkyl chain | ⟨S²⟩ |
|---|---|---|---|---|---|---|---|
| YOL | 0.282 | 0.271 | 0.532 | 0.353 | 0.555 | 0.007 | 2.013 |
| YBL | 0.269 | 0.271 | 0.501 | 0.323 | 0.631 | 0.005 | 2.013 |
| YBL-OH | 0.264 | 0.244 | 0.505 | 0.315 | 0.667 | 0.005 | 2.014 |

In SMD ethanol at μ = 0.10 the same picture holds with slightly more spin on the donor (YOL 0.224, YBL 0.275, YBL-OH 0.344) and less on the cationic ring (0.499 / 0.632 / 0.677). The UHF natural-orbital minimum occupation is 1 × 10⁻⁵ for all three (a strongly localized single spin orbital), consistent with a genuine open-shell triplet rather than a closed-shell artefact.

### 3.6 Gas vs. SMD ethanol at the tuned μ = 0.10

| Quantity | YOL | YBL | YBL-OH | Unit |
|---|---|---|---|---|
| IE (gas) | 8.060 | 8.051 | 8.008 | eV |
| IE (SMD EtOH) | 4.990 | 5.005 | 5.008 | eV |
| EA (gas) | 4.248 | 4.416 | 4.337 | eV |
| EA (SMD EtOH) | 2.937 | 3.199 | 3.122 | eV |
| gap_dSCF (gas) | 3.812 | 3.636 | 3.670 | eV |
| gap_dSCF (SMD EtOH) | 2.053 | 1.806 | 1.886 | eV |
| ΔE_ST (gas) | 1.369 | 1.275 | 1.410 | eV |
| ΔE_ST (SMD EtOH) | 1.720 | 1.519 | 1.650 | eV |
| ε_HOMO (SMD EtOH) | −6.132 | −6.142 | −6.155 | eV |

The polar protic medium closes the dSCF gap by 1.2–1.8 eV and **opens** the S0→T1 gap by 0.25–0.35 eV relative to the gas phase, for all three molecules. This is the classic picture for an ICT dye in a polar solvent: the CT singlet is stabilised (gap down) while the local ππ* triplet is barely stabilised or slightly destabilised (ΔE_ST up). The *ordering* of the three changes between the two media for the dSCF gap (gas: YBL < YBL-OH < YOL; SMD: YBL < YBL-OH < YOL — same order) but ΔE_ST orders differently (gas: YBL < YOL < YBL-OH; SMD: YBL < YBL-OH < YOL), i.e. the energetic differences between the three dyes are of the order 0.1 eV and are smaller than the medium effect.

## 4. Output file paths

All paths are relative to the workspace root.

**Primary results**

* `outputs/execution_jobs/job_8544e353ee024ea2b9ed563cd403d9a7/outputs/electronic_analysis.json` — full consolidated Stage B record (per-molecule, per-μ derived quantities, tuning residuals, fragment compositions, NTO maps, triplet spin sums, SMD-ethanol block, state-identity checks, list of excluded contaminated jobs)
* `outputs/execution_jobs/job_8544e353ee024ea2b9ed563cd403d9a7/outputs/electronic_summary.csv` — flat CSV of every reported quantity (880 rows)

**Structure (Stage A)**

* `outputs/execution_jobs/job_285628bb437941989893d834edd6c800/outputs/structure.csv` — torsions and bond lengths
* `outputs/execution_jobs/job_285628bb437941989893d834edd6c800/outputs/structural_analysis.json` — same with atom-index assignments

**Geometries (relaxed cations used for every Stage B calculation)**

* `code/geom/geom_orca_YOL.xyz`
* `code/geom/geom_orca_YBL.xyz`
* `code/geom/geom_orca_YBL_OH.xyz`

**Input decks (all ORCA decks actually run)**

* `code/decks/deckA_YOL.inp`, `code/decks/deckA_YBL.inp`, `code/decks/deckA_YBL_OH.inp` (μ scan, decks A)
* `code/decks/deckB_YOL.inp`, `code/decks/deckB_YBL.inp`, `code/decks/deckB_YBL_OH.inp` (TDDFT + SMD ethanol)
* `code/decks/deckC_YOL.inp`, `code/decks/deckC_YBL.inp`, `code/decks/deckC_YBL_OH.inp` (UPOP Hirshfeld)
* `code/decks/deckE_YOL.inp`, `code/decks/deckE_YBL.inp`, `code/decks/deckE_YBL_OH.inp` (extended μ scan)
* `code/decks/deckF_YOL.inp`, `code/decks/deckF_YBL.inp`, `code/decks/deckF_YBL_OH.inp` (μ = 0.35 dication/triplet)
* `code/decks/deckG_YOL.inp`, `code/decks/deckG_YBL.inp`, `code/decks/deckG_YBL_OH.inp` (restricted TDDFT at μ = 0.05/0.10/0.40 + triplet at μ = 0.05)
* `code/decks/deckH_YOL.inp`, `code/decks/deckH_YBL.inp`, `code/decks/deckH_YBL_OH.inp` (SMD ethanol dSCF set at μ = 0.10)
* `code/orca_inputs/opt_YOL.inp`, `code/orca_inputs/opt_YBL.inp`, `code/orca_inputs/opt_YBL_OH.inp` (geometry optimizations)

**Analysis programs (run as managed programmable jobs)**

* `code/analyze_structure.py` — Stage A torsional analysis
* `code/analyze_electronics_final2.py` — Stage B consolidated electronic analysis (the program that produced the primary results)
* `code/make_decks_ext.py`, `code/make_decks_G.py`, `code/make_decks_H.py` — deck generators
* `code/build_structures.py`, `code/dye_smiles.txt`, `code/make_decks.py` — Stage 0

**Raw ORCA stdout archives (provenance)**

* `code/logs_A.tar.gz` (decks A), `code/logs_BC.tar.gz` (decks B and C), `code/logs_E.tar.gz` (deck E), `code/logs_F.tar.gz` (deck F), `code/logs_G.tar.gz` (deck G), `code/logs_H.tar.gz` (deck H)

## 5. Methodological deviations, diagnoses and their effect

The route document asks for diagnosis of convergence/identity problems and an explicit statement of methodological deviations. Five were found by auditing the raw ORCA stdout against the intended decks, and each was fixed by re-running rather than by patching numbers.

1. **Four-dot vs three-dot log fields.** The first analysis program searched for `Total Charge … .... <n>` with exactly three dots, but ORCA 6.1.1 prints **four** dots (`Charge          ....    1`). No job matched, so the first consolidated table was empty. Fixed by matching `\.{3,}`; all jobs then parsed and every electron-count identity check passed.
2. **Multi-line regexes compiled without `re.MULTILINE`.** The TDDFT `STATE`, absorption and NTO patterns were anchored with `^`/`$` but scanned with `finditer`/`findall` over a whole multi-line job segment, so only a match at the very start of a segment was possible and the entire excitation-energy table was silently dropped. Fixed with `re.M`; the deck B and deck G excitation energies were then recovered.
3. **Per-MO Mulliken regex kept only the last column.** The pattern used a repeated capture group `(-?[0-9.]+\s+){5}`, so `group(3)` held only the last repetition and the six population columns could never be recovered; every frontier-orbital fragment composition came out empty. Fixed to a non-capturing group; the fragment compositions in §3.3 come from the corrected parser.
4. **Fragment assignment errors (two rounds).** (a) Only the amine nitrogen and the two outer-phenyl ipso carbons were labelled "triphenylamine", so the outer phenyl rings and every hydrogen fell into "alkyl_chain" — which inflated the apparent alkyl-chain character of the HOMO to ~25 % and shifted the fragment-resolved charge-transfer deltas. (b) The ethene bridge was located by walking outwards from the thiophene C2, which is *aromatic*, so the walk aborted and the bridge fragment was empty (0 atoms). Both were fixed by an explicit, chemically motivated rule (complete outer phenyl rings belong to the donor; the bridge is the pair of sp² carbons whose single aromatic neighbour is a *carbon* of the thiophene or cationic ring) plus the rule that every hydrogen inherits its heavy-atom parent's fragment. The six fragments now partition all atoms exactly (see §2.5).
5. **Method contamination in deck E — the most consequential defect.** The deck E triplet jobs contained the block `%scf UHFNO true`, and ORCA retains that setting for **every later job in the same input file**. The three TDA-TDDFT jobs that followed the triplet jobs in deck E therefore ran on an **unrestricted (UKS) reference** despite requesting multiplicity 1. The raw logs show this unambiguously: the excited-state list begins with a triplet root (`STATE 1: E= 0.047822 au 1.301 eV <S**2> = 2.000000 Mult 3`), the orbital-energy table is split into SPIN UP / SPIN DOWN instead of a closed-shell table, and the printed SCF energy differs from the restricted single point of the same geometry and μ. **Effect:** those three jobs per molecule (9 in total) were *excluded* from the excitation-energy table and from the single-point energy table, and the equivalent **restricted** TDDFT singlets at μ = 0.05, 0.10, 0.40 were re-run (deck G) with the UHFNO triplet job placed last so it cannot leak into any excited-state job. The excluded jobs are listed explicitly in the JSON (`unrestricted_tddft_excluded`) and the restricted replacements are labelled (`deck: deckG`) in the S1 table. In addition, every job that runs TDA-TDDFT prints a `FINAL SINGLE POINT ENERGY` that includes the post-SCF excitation correction, so **all** TDDFT jobs are excluded from the dSCF energy table and only pure SCF jobs enter it. Without these two exclusions the IE/EA/ΔE_ST values would have been wrong by up to ~0.05 eV and the excitation energies at μ = 0.05–0.40 would have been wrong by ~1.3 eV.

Two further methodological points are recorded rather than "fixed":

6. **The two tuning criteria disagree** (frontier self-consistency → μ = 0.10; gap matching → μ = 0.40) and the gap-matching residual is 0.79–0.88 eV. This is a genuine limitation of semilocal-DFT gap estimates (self-interaction error / missing derivative discontinuity), not a parsing artefact. The primary, spectrum-free criterion is used for all conclusions and the disagreement is reported.
7. **The spin-adapted TDDFT triplet is not available.** Two earlier pilot jobs (`job_122d910623d84ea6b942ed2a94ee1de5`, `job_199ddeb07474428998cf7d9a53edd262`) failed with ORCA errors: spin-adapted TDDFT with a doubles correction is only defined for CIS and for perturbatively corrected double-hybrid functionals, and the doubles correction additionally requires a /C basis. The ΔE_ST used here is therefore the **unrestricted Kohn–Sham** triplet gap at the S0 geometry (⟨S²⟩ ≈ 2.013, UHF natural-orbital minimum occupation 1 × 10⁻⁵), not a spin-adapted TDDFT T₁. This is stated wherever ΔE_ST is quoted.

**No reaction-energy / stoichiometry task was part of this assignment**, so no stoichiometric expression or reaction arithmetic is given; the route's stage 3 concerns excitation energetics, and the quantities reported here are excitation and dSCF energies in eV at stated conditions.

## 6. What the evidence supports, and what it does not

**Supported by the calculations**

* All three dyes share one chromophore and one bright excitation: a donor→acceptor ICT state with the hole on the triphenylamino/central-phenyl unit (39–43 % of the HOMO) and the electron on the cationic ring system (46–60 % of the LUMO); the NTO occupation of that pair is 0.974–0.979 and the Hirshfeld charge flow is +0.354…+0.399 e on the donor against −0.341…−0.390 e on the acceptor in **all three** molecules. Long-wavelength emission is therefore a property of the common scaffold, not of a "dye class".
* The three molecules differ in the *magnitude* of the CT, in the *acceptor* capacity of the cationic ring (quinolinium > pyridinium: 59.9 / 54.9 % vs. 46.2 % of the LUMO), and in the *twist* of the donor (58.8° / 63.6° / 83.9°). The terminal alkyl/OH tail contributes ≤ 0.3 % to either frontier orbital and is therefore **not** the origin of any electronic difference.
* All three have a small singlet–triplet gap (1.27–1.41 eV gas; 1.52–1.72 eV in SMD ethanol) and a spatially delocalised lowest triplet spread over the whole π-system. This is a shared **energetic propensity** for triplet population.

**Not supported by the calculations**

* **No intersystem-crossing rate or ROS yield.** Nothing here computes k(ISC), a triplet quantum yield, a ROS yield, a rate constant for oxygen reaction, or a photobleaching rate. A small ΔE_ST is a necessary-looking energetic condition, not a rate.
* **No distinct ranking of the three dyes for ROS production.** The differences between the three in ΔE_ST (≤ 0.14 eV gas, ≤ 0.20 eV SMD) and in the CT magnitude (≤ 12 %) are smaller than the medium effect (0.25–0.35 eV on ΔE_ST, 1.2–1.8 eV on the gap) and comparable to the residual of the tuning criterion itself (0.10–0.13 eV). The calculations therefore **cannot** rank the three dyes' ROS propensity, and the route's warning against an exclusive ranking applies.
* **No aggregate dynamics.** Every calculation is on an isolated monomer in vacuum or in a continuum solvent. The aggregation-sensitive emission observation is explained only to the level of a *structural premise* (the molecules differ in donor twist, which is what an aggregating environment perturbs); no aggregation-induced shift, excimer, or quantum yield is computed.
* **No spin–orbit coupling, no explicit triplet state beyond the UKS T₁**, no excited-state potential-energy surfaces, no nonradiative decay channels, no explicit oxygen or bromide interaction.
* **No temperature effect.** All energies are 0 K electronic energies; the reported conditions are gas vs. SMD ethanol, the value of μ, the relaxed cation geometry, and vertical (non-relaxed) excitation.

## 7. Limitations

1. Single point calculations only for the electronic energetics; the relaxed structures are gas-phase minima of the isolated cation at wB97X-D3/def2-SVP, and no vibrational frequencies were computed, so no thermal corrections, entropies or zero-point energies are included and no temperature enters any result.
2. The bromide counterion is absent from every calculation; ion pairing, which is known to affect the ICT state of such dyes, is not modelled.
3. def2-SVP / wB97X-D3 is a modest basis; absolute excitation energies are expected to carry several tenths of an eV of basis-set error. Only differences computed with the identical method, basis, geometry and μ are compared.
4. Semilocal-DFT gap estimates (IE, EA, gap_dSCF) carry self-interaction error; the two independent tuning criteria disagree by 0.30 a.u. in μ, and the gap-matching residual is 0.79–0.88 eV.
5. ΔE_ST is the unrestricted Kohn–Sham triplet gap; a spin-adapted TDDFT T₁ could not be computed with this functional/basis combination, and no spin–orbit coupling or ISC rate was evaluated.
6. All quantities are vertical at the S0 geometry; relaxed excited-state geometries and non-radiative decay paths are outside the scope of the route.
7. The cation HOMO/LUMO are orbital energies, not excitation energies; they are reported only as fragment-composition carriers, and the orbital gap is explicitly not compared with E(S1).
8. Aggregate/aggregation effects, dye–dye coupling, concentration, and the actual DMSO/ethanol mixtures are not represented; the environment is a continuum.
9. The 470 nm illumination, the 50 mW cm⁻² irradiance, the 5 μM dye and 10 μM DCFH concentrations of the ROS assay, and the nature of the total-reactive-oxygen-species indicator were used only as the framing of the question; none of them enters any calculation.
10. The structural analysis is a static torsion analysis of the relaxed monomer; restricted intramolecular motion is inferred from the torsional freedom and twist, not simulated.
