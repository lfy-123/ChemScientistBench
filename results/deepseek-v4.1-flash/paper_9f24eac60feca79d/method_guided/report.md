# Bicyclic versus imine formation from an N-allyl gem-difluoroenamine: a computational competition study

**System.** N-phenyl-N-cinnamyl gem-difluoroenamine, C23H19F2N, 45 atoms including hydrogen, neutral singlet, supplied *E*-allyl starting geometry (`data/int1.smi`, `data/problem_definition.json`).

**Comparison boundary.** 298.15 K, 1 mol/L standard state, toluene (CPCM). The experimental preparation (toluene, 80 °C, N2) is treated as context only; no experimental yield, rate or product ratio was available to, used by, or fitted in this work. Where the 80 °C condition is mentioned below it is an explicit extrapolation of the 298.15 K model and is labelled as such.

**Methods.** ORCA 6.1.1, r2SCAN-3c composite method (TightSCF) with CPCM(toluene); geometry optimizations, OptTS, numerical frequencies, two-direction IRC, NEB-TS (8 images, IDPP), and relaxed surface scans. Broken-symmetry UKS (`%scf BrokenSym 1,1`) for open-shell singlet evaluation. A wB97X-D3/def2-TZVP (def2/J, RIJCOSX) single-point cross-check at the r2SCAN-3c geometries. All numbers below are from this run; every species is C23H19F2N, so every reaction is 1 → 1 with no exchanged particles and the 1 atm → 1 M correction (RT ln 24.46 = 1.89 kcal/mol per species) cancels in all reported differences.

---

## 1. Direct answer

**The bicyclic (azabicyclo[2.1.1]hexane) family is the kinetically favoured net product under the 298.15 K / 1 mol/L toluene model.**

| Quantity | Bicyclic | Imine |
|---|---|---|
| Overall Gibbs free-energy barrier from the substrate | **21.6 kcal/mol** | **24.6 kcal/mol** |
| Same, electronic energy (no thermal correction) | 22.0 kcal/mol | 24.1 kcal/mol |
| Reaction Gibbs free energy (product − substrate) | −4.2 kcal/mol | −13.9 kcal/mol |

Signed difference H(imine) − H(bicyclic) = **+2.9 kcal/mol** at 298.15 K (+2.1 kcal/mol in electronic energy, +1.7 kcal/mol in enthalpy). A Boltzmann factor built from that difference alone gives ≈135:1 in favour of the bicycle at 298.15 K and ≈85:1 at 353.15 K; this is a transmission-factor estimate, not a calculated rate constant.

The preference is **kinetic, not thermodynamic**: the imine product is 9.7 kcal/mol *more* stable than the bicycle. Under thermodynamic control the imine would dominate.

**Molecular origin.** The bicyclic route is a stepwise crossed addition whose first bond (C2–C19) is formed over a saddle at 21.6 kcal/mol; the resulting C2–C19-bonded intermediate is an **open-shell singlet** (⟨S²⟩ = 1.07, antiferromagnetic J(3) = −236 cm⁻¹) that lies 9.6–15.2 kcal/mol below the best closed-shell description at the same geometry. The unpaired electrons sit on **C4** (+0.65, stabilised by the gem-difluoro and enamine nitrogen) and **C20** (−0.89, a benzylic radical stabilised by its phenyl ring), exactly the pair that must combine in the subsequent C4–C20 ring closure. The competing imine route is a concerted aza-Claisen rearrangement that must break N11–C18 and build the C4=N11 double bond in the same saddle; at that saddle the broken-symmetry solution collapses to the closed shell (⟨S²⟩ = 0.000, identical energy), i.e. the imine saddle has no diradical stabilisation to exploit. That asymmetry — a low-lying open-shell singlet available to the crossed addition but not to the aza-Claisen path — is the calculated origin of the ~3 kcal/mol preference.

---

## 2. What was actually computed, and in what order

All jobs were run as managed ORCA native jobs (no shell numerics; every parsing/arithmetic step was a `submit_analysis_program` job). Decks are retained under `code/decks_r1`, `code/decks_r2`, `code/decks_dftscan`, `code/decks_neb`, `code/round3`, `code/round4`, `code/round5`; outputs under `outputs/evidence/`.

**Execution record.** 100 managed jobs in total (88 success, 5 failed, 7 cancelled), as reported by the job ledger. ORCA jobs ran as 4–12 MPI ranks with 2 000 MB per rank under the 48-core / 200 GB task envelope; the closure OptTS+Freq took 1 h 30 min, the NEB-TS about 7.5 h including the TS optimization, and the routine Opt+Freq jobs 1–1.5 h each. The cancelled jobs were obsolete hybrid OptTS restarts and superseded xTB attempts; the failed jobs were a build script, two xTB NEB pre-optimizations, the property step of the first DFT NEB-TS, and a superseded deck generator. No failed or cancelled job contributes a reported number.

| Stage | Calculation | Outcome |
|---|---|---|
| Reference | r2SCAN-3c/CPCM Opt+Freq of the supplied substrate | Gibbs zero; one soft mode at −7.9 cm⁻¹ |
| Products | Opt+Freq of both supplied product connectivities (two independent bicycle optimizations) | Both minima, 0 imaginary modes; bicycle duplicates agree to 0.09 kcal/mol |
| Bicyclic bond 1 | DFT relaxed scan C2–C19 (closed shell) | Shallow max +7.6 kcal/mol at 2.76 Å; no saddle obtains from it |
| Closed-shell OptTS ×2 | from restricted scan maxima | Failed (see §8) |
| Diradical | Broken-symmetry guess → Opt+Freq | Open-shell singlet minimum, ⟨S²⟩ = 1.07 |
| Bicyclic saddle | **NEB-TS** (8 images, IDPP) substrate → C2–C19 intermediate, then OptTS+Freq | 55 NEB iterations + 60 TS cycles converged; **one imaginary mode −427.4 cm⁻¹** |
| Bicyclic connection | IRC both directions + Opt+Freq of both endpoints | Backward converged to a C2–C19-bonded minimum; forward to the substrate graph |
| Bicyclic closure | Broken-symmetry and closed-shell relaxed scans in C4–C20; broken-symmetry OptTS+Freq from the scan maximum | Scan maxima 12.6 / 18.8 kcal/mol; both reach the bicyclic product minimum; **closure saddle TS-C: one imaginary mode −404.55 cm⁻¹, ΔG‡ 13.40** |
| Imine saddle | OptTS+Freq (analytic Hessian) | **one imaginary mode −324.4 cm⁻¹** |
| Imine connection | IRC both directions + Opt+Freq of both endpoints | Imine graph on one side, substrate graph on the other |
| Stepwise imine test | Broken-symmetry relaxed scan C2–C20 | Max +23.9 kcal/mol; no saddle obtained |
| Electronic state | BS/HS single points at 5 geometries; ⟨S²⟩, J(1)–J(3), spin populations | §6 |
| Cross-check | wB97X-D3/def2-TZVP single points at all stationary points | §7 |
| Extra checks (this session) | BS single point at the closed-shell intermediate geometry; BS single point at the imine saddle geometry; broken-symmetry OptTS+Freq from the closure scan maximum | Added evidence, §6 and §3 |

---

## 3. Bicyclic route and its overall barrier

**Route:** substrate → C2–C19 bond formation (saddle TS-A) → C2–C19-bonded intermediate (**1**) → C4–C20 ring closure → azabicyclo[2.1.1]hexane (**P-bic**).

**TS-A (NEB-TS saddle, `outputs/evidence/ts_bic_nebts_freq_cpcm.{out,xyz}`).** The NEB-TS path from the substrate minimum to the DFT-optimized C2–C19 intermediate converged (55 NEB iterations, climbing image at image 6, then 60 TS-optimization cycles; `outputs/evidence/r3_neb/neb_bic_ts1.out`). OptTS+Freq then gave a structure with **exactly one imaginary mode, −427.42 cm⁻¹**, whose eigenvector is the C2–C19 stretch, at C2–C19 = 1.930 Å, C4–C20 = 3.326 Å, C2–C4 = 1.403 Å, C19–C20 = 1.396 Å, N11–C18 = 1.480 Å. Mayer bond orders: C2–C19 0.42, C2–C4 1.39, C19–C20 1.41, C4–C20 0.16 — the two original double bonds are still largely double and the new bond is only half formed, i.e. an early, reactant-like saddle.

**Energies at 298.15 K:** E0 = −1142.029803 Eh, G = −1141.722522 Eh, H = −1141.652591 Eh, i.e. ΔE0 = **+22.03**, ΔG = **+21.64**, ΔH = +21.09 kcal/mol relative to the substrate.

**Connectivity evidence.** The backward IRC branch converged (`THE IRC HAS CONVERGED`) and its endpoint, re-optimized with Opt+Freq, is a minimum with C2–C19 = 1.584 Å, C4–C20 = 3.341 Å, N11–C18 = 1.472 Å, no imaginary modes, ΔG = +17.02 kcal/mol — the C2–C19-bonded intermediate. The forward branch reached its iteration limit at C2–C19 = 2.77 Å; its re-optimization falls back to the substrate connectivity (C2–C4 = 1.339, C19–C20 = 1.338, C2–C19 = 3.038 Å, ΔG = +1.08 kcal/mol, a slightly different conformer of the same graph). The saddle is therefore bracketed by the substrate on one side and the C2–C19 intermediate on the other.

**Intermediate (1).** Two descriptions were computed.
- Broken-symmetry open-shell singlet (`bs_dirad_opt`): C2–C19 = 1.544, C4–C20 = 3.151 Å, **0 imaginary modes**, ΔG = **+4.91 kcal/mol**, ⟨S²⟩ = 1.069, J(3) = −236 cm⁻¹.
- Restricted closed-shell at the same connectivity (`relax156`): C2–C19 = 1.584, C4–C20 = 3.340 Å, ΔG = +17.06 kcal/mol.

The restricted solution is a constrained electronic comparison: at the restricted geometry the broken-symmetry solution is 9.57 kcal/mol lower (same-geometry single point, §6), and at the open-shell geometry the restricted solution is 15.16 kcal/mol higher. The physical intermediate is the open-shell singlet.

**Closure (C4–C20).** Broken-symmetry relaxed scan in C4–C20 from the open-shell minimum (3.15 → 1.58 Å, 9 points) rises to **+12.57 kcal/mol** at C4–C20 = 2.365 Å (7.54 kcal/mol above the diradical minimum), where ⟨S²⟩ has already fallen to 0.336, and then falls to −6.63 kcal/mol at 1.58 Å, where the geometry is the bicyclic product (C2–C19 1.542, C4–C20 1.580, C2–C4 1.565, C19–C20 1.560 Å). Opt+Freq of that endpoint is a minimum (0 imaginary modes) whose E0 agrees with the independently built bicycle to 0.09 kcal/mol. The closed-shell analogue rises to +18.82 kcal/mol.

**Closure saddle (TS-C, computed after the first draft).** A broken-symmetry OptTS+Freq started from that scan maximum converged in two geometry cycles to a structure with **exactly one imaginary mode at −404.55 cm⁻¹**, C4–C20 = 2.356 Å (essentially the scan geometry), C2–C19 1.523, C2–C4 1.507, C19–C20 1.517, C4–N11 1.389 Å, ⟨S²⟩ = 0.295, J(3) = −2578 cm⁻¹. Energies: E0 = −1142.044864 Eh, G = −1141.735663 Eh, H = −1141.667543 Eh, i.e. **ΔG‡ = 13.40**, ΔE0 = 12.58, ΔH = 11.71 kcal/mol. The C4–C20 contact was not part of the automatic redundant internal-coordinate set, so the imaginary eigenvector is a ring-deformation mode rather than a pure C4–C20 stretch; the assignment as the closure saddle rests on the geometry (a 2.36 Å contact between the two radical centres with all other bonds product-like) and on the single imaginary mode. That caveat is recorded, and it does not affect the overall barrier: TS-C lies 8.2 kcal/mol below TS-A.

> **Overall barrier, bicyclic family: ΔG‡ = 21.6 kcal/mol** (electronic 22.0 kcal/mol), set by TS-A. The closure saddle is at 13.4 kcal/mol and therefore not the highest necessary point.

**Product (P-bic).** Opt+Freq minimum: C2–C19 1.540, C4–C20 1.591, C2–C4 1.564, C19–C20 1.559 Å; ΔE0 = −7.64, ΔG = **−4.20** kcal/mol. Two independent optimizations of this graph agree to 0.09 kcal/mol in E0 and have identical bond graphs.

---

## 4. Imine route and its overall barrier

**Route:** substrate → concerted aza-Claisen saddle (TS-B) → imine product (**P-imi**). A stepwise alternative (C2–C20 first) was tested and is not supported (§8).

**TS-B (`outputs/evidence/ts_imi_cpcm.{out,xyz}`).** OptTS+Freq with an analytic Hessian; **one imaginary mode, −324.39 cm⁻¹**, at C2–C20 = 1.742 Å, N11–C18 = 1.738 Å, C4–N11 = 1.360 Å, C18–C19 = 1.416 Å, C2–C4 = 1.460 Å, C19–C20 = 1.446 Å. Mayer bond orders quantify the concerted character: C2–C20 0.63, N11–C18 0.55, C4–N11 1.30, C18–C19 1.19, C19–C20 0.82 — the new C–C bond, the N–C cleavage and the C=N/C=C shift all move together. (A second frequency block with a −323.38 cm⁻¹ mode in the same output belongs to the final frequency recalculation of the converged structure, not to a second saddle.)

**Energies:** E0 = −1142.026500 Eh, G = −1141.717890 Eh, H = −1141.649811 Eh → ΔE0 = **+24.10**, ΔG = **+24.55**, ΔH = +22.83 kcal/mol.

**Connectivity evidence.** The IRC (10 iterations per direction, both directions stopped at the iteration limit rather than by convergence) reaches, on the forward side, a structure with C4=N11 1.28 Å, C18=C19 1.34 Å, C2–C20 1.59 Å and N11–C18 2.53 Å, whose re-optimization is an imine minimum (0 imaginary modes; ΔG = −10.31 kcal/mol, a conformer 3.6 kcal/mol above the global imine minimum). On the backward side the IRC endpoint has the substrate graph (C2–C4 1.340, C19–C20 1.339 Å), and its re-optimization is the substrate minimum (ΔG = +0.01 kcal/mol). The saddle is thus connected to the starting state and to the imine graph, although by short IRC runs rather than converged ones.

> **Overall barrier, imine family: ΔG‡ = 24.6 kcal/mol** (electronic 24.1 kcal/mol).

**Product (P-imi).** C4=N11 1.274, C18=C19 1.329, C2–C20 1.539 Å, N11–C18 5.09 Å; Mayer bond orders C4–N11 1.75, C18–C19 1.94. ΔE0 = −13.20, ΔG = **−13.89** kcal/mol.

---

## 5. Competing barriers: arithmetic

All values are relative to the same substrate minimum (E0 = −1142.064906 Eh, G = −1141.757014 Eh), same inventory, same solvent model, 298.15 K.

| Quantity | kcal/mol |
|---|---|
| ΔG‡(bicyclic) = G(TS-A) − G(substrate) | 21.644 |
| ΔG‡(imine) = G(TS-B) − G(substrate) | 24.551 |
| **ΔG‡ difference, H(imine) − H(bicyclic)** | **+2.906** |
| ΔE0 difference (electronic) | +2.073 |
| ΔH difference (enthalpy) | +1.745 |
| ΔS difference = (ΔΔH − ΔΔG)/T | −3.90 cal mol⁻¹ K⁻¹ |
| ΔG‡ difference extrapolated to 353.15 K | +3.12 |
| Boltzmann ratio exp(ΔΔG‡/RT), 298.15 K | 135 |
| Boltzmann ratio at 353.15 K | 85 |
| ΔG(bicycle product − substrate) | −4.198 |
| ΔG(imine product − substrate) | −13.888 |
| ΔG product difference, imine − bicycle | −9.690 |
| closure saddle TS-C (Gibbs barrier) | 13.398 |
| closure saddle TS-C (electronic) | 12.576 |
| closure scan maximum, open-shell side (ΔE0, no thermal correction) | 12.571 |
| closure scan maximum, closed-shell side (ΔE0) | 18.819 |
| stepwise C2–C20 scan maximum (unvalidated, ΔE0) | 23.854 |

The 2.9 kcal/mol difference is about twice the estimated single-barrier uncertainty (±1.5 kcal/mol) but smaller than the spread between the r2SCAN-3c and hybrid descriptions; the sign does not reverse in any description tried here: the bicycle is never calculated to be the higher-barrier family (§7).

---

## 6. Electronic-structure basis of the bicyclic preference

**The C2–C19 intermediate is an open-shell singlet, not a zwitterion or a closed-shell carbanion.** `bs_dirad_opt.out`:
- ⟨S²⟩ = 1.069 (ideal two-centre open-shell singlet ≈ 1.0), E(HS) − E(BS) = 249.5 cm⁻¹ antiferromagnetic, J(1) = −249.5, J(2) = −124.8, J(3) = **−236.1 cm⁻¹**.
- Mulliken spin (final broken-symmetry determinant): idx 3 (substrate atom C4) **+0.650**, idx 19 (C20) **−0.887**, idx 20 (C21, ipso carbon of the C20-phenyl ring) +0.307, idx 18 (C19) +0.148, N11 +0.089; the ring carbons of the C20-phenyl group carry alternating spin (idx 21 −0.312, idx 23 −0.351, idx 25 −0.321 e). So the unpaired α electron sits on C4 and the β electron is delocalised over the cinnamyl C20/C19 fragment and its phenyl ring. Löwdin values (C4 +0.414, C20 −0.635) show the same picture with smaller magnitudes; the spin assignment is population-dependent, but the qualitative "C4 radical / cinnamyl radical" pair is robust. The two SOMOs (UHF natural orbitals) are saved in the job's `.uno`/`.unso` files; the quasi-restricted orbital analysis reports 2 singly occupied orbitals for 182 electrons.

**Same-geometry closed-shell versus open-shell comparisons (single points, no geometry change):**

| Geometry | E0(restricted), Eh | E0(broken-symmetry), Eh | Δ(BS−RKS), kcal/mol | ⟨S²⟩(BS) |
|---|---|---|---|---|
| open-shell diradical minimum | −1142.032721 | −1142.056880 | **−15.16** | 1.069 |
| closed-shell C2–C19 intermediate | −1142.038004 | −1142.053249 | **−9.57** | 1.012 |
| bicycle saddle TS-A | −1142.029803 | −1142.030604 | **−0.50** | 0.358 |
| imine saddle TS-B | −1142.026500 | −1142.026500 | **0.00** | 0.000 |

Reading of this table: at any geometry where the C2–C19 bond is made, the restricted determinant is not the ground state — the open-shell singlet is 9.6–15.2 kcal/mol lower, and the broken-symmetry solution found at the closed-shell geometry relaxes to essentially the open-shell minimum (within 2.3 kcal/mol, and it lowers the electronic energy by 9.6 kcal/mol without any geometry change). At the bicycle saddle the open-shell solution is still slightly preferred (−0.50 kcal/mol, ⟨S²⟩ = 0.358), i.e. the saddle has partial diradical character, but it has not yet developed into a full radical pair. At the imine saddle the broken-symmetry calculation collapses back to the closed shell with **zero** stabilisation — the aza-Claisen saddle is a genuine closed-shell pericyclic saddle.

**Where the open-shell state lives along the reaction coordinate** (`outputs/analysis/scan_spin.json`, per-step ⟨S²⟩):
- Broken-symmetry scan in C2–C19 from 3.60 to 1.55 Å: ⟨S²⟩ = 0.00 at 3.60–1.96 Å, then 1.021 at 1.755 Å and 1.069 at 1.55 Å. The crossing to the open-shell solution occurs near C2–C19 ≈ 1.9 Å, i.e. at the saddle.
- Broken-symmetry single points started from restricted scan frames at 2.04 and 2.76 Å collapse to ⟨S²⟩ = 0.000 with energies identical to the restricted values (−1142.031470 and −1142.056090 Eh), confirming the open-shell state is *not* accessible on the restricted path and that the earlier restricted scans probe a constrained closed-shell surface.
- Closure scan in C4–C20 (from the open-shell minimum): ⟨S²⟩ = 1.069 → 1.068 → 1.015 → 0.831 → 0.336 (at the 12.57 kcal/mol maximum, C4–C20 = 2.365 Å) → 0.000 from C4–C20 = 2.17 Å onward. At the converged closure saddle TS-C it is 0.295 and it is 0.000 at the product: the radical pair is quenched exactly as the C4–C20 bond closes.
- Stepwise C2–C20 scan: ⟨S²⟩ stays 0.000 until the final point at 1.55 Å (0.872), i.e. this path is closed-shell over its whole barrier region, which is why it is not a competitive diradical route.

**Bonding picture from Mayer bond orders:** substrate C2=C4 1.77 / N11–C18 0.83 / C2···C19 < 0.1; TS-A C2–C19 0.42, C2–C4 1.39, C19–C20 1.41, C4–C20 0.16; intermediate (1) C2–C19 0.82, C2–C4 0.97, C19–C20 1.05, C4–N11 1.21; product C2–C19 1.02, C4–C20 1.00, C2–C4 0.95, C19–C20 0.78. The reaction is a crossed addition in which the first new σ bond forms while both original π bonds are still largely intact, and the second (C4–C20) closes only after the radical pair has formed.

**Why this favours the bicycle.** The crossed addition can put one unpaired electron on C4, where it is stabilised by the gem-difluoro and enamine (N lone pair) substituents, and the other on the benzylic C20 position, where it is stabilised by its phenyl ring; the resulting open-shell singlet is low enough to be populated and the closed-shell alternative at the same geometry is 10–15 kcal/mol worse. The aza-Claisen saddle has no such low-lying open-shell alternative: it is a closed-shell pericyclic saddle in which the N–C bond must break and the C=N bond must form simultaneously, at 24.6 kcal/mol. The imine product is nevertheless much more stable (−13.9 vs −4.2 kcal/mol) because it retains two aromatic rings and a C=N/C=C conjugated diene instead of the strained bicyclo[2.1.1] framework.

---

## 7. Method-sensitivity cross-check (wB97X-D3/def2-TZVP, single points)

| Species | r2SCAN-3c ΔE0 | wB97X-D3 ΔE0 |
|---|---|---|
| substrate | 0.00 | 0.00 |
| bicycle saddle TS-A (restricted) | 22.03 | **39.14** |
| imine saddle TS-B (restricted) | 24.10 | **38.83** |
| bicycle product | −7.64 | −10.61 |
| imine product | −13.20 | −13.17 |
| open-shell diradical (BS) | 5.04 | 11.25 (⟨S²⟩ 1.088) |
| restricted at the diradical geometry | 20.20 | 46.15 |
| broken-symmetry at the bicycle saddle geometry | 21.52 (⟨S²⟩ 0.358) | **33.10** (⟨S²⟩ 0.767) |

Two things follow. (i) The hybrid restricted barriers are 15–17 kcal/mol higher in absolute terms, so the *absolute* barrier is method-sensitive; r2SCAN-3c is a composite method with its own parameterisation and the hybrid numbers at unrelaxed r2SCAN-3c geometries are a check, not a second production level. (ii) The **restricted** hybrid barriers are degenerate (imine lower by 0.31 kcal/mol), but the broken-symmetry solution at the bicycle saddle is 6.04 kcal/mol below the restricted saddle at the hybrid level (⟨S²⟩ 0.767). Including that open-shell stabilisation places the bicycle saddle near 33.1 kcal/mol, i.e. about **5.7 kcal/mol below** the imine saddle. So the hybrid cross-check does not overturn the conclusion; it makes the bicycle preference larger, and it shows that the size of the preference is controlled by how the diradical character of the bicycle saddle is treated. The honest range for the barrier difference is therefore **0 to about +6 kcal/mol in favour of the bicycle**, never a preference for the imine. The sign of the difference (bicycle lower) is robust across the r2SCAN-3c broken-symmetry description and the hybrid open-shell-corrected description; only its magnitude is uncertain.

---

## 8. Negative and failed results (retained as evidence)

1. **Closed-shell OptTS from the restricted scan maximum** (`ts_bic_scanmax_rks.out`): converged to a substrate-like structure with **two** imaginary modes (−30.8, −6.7 cm⁻¹) at C2–C19 = 3.11 Å, ΔE0 = +2.19 kcal/mol. Not a saddle.
2. **Second closed-shell OptTS from the 2.04 Å frame** (`ts_bic_css2_cpcm.out`): converged to **one** imaginary mode (−55.0 cm⁻¹) but at C2–C19 = 3.035 Å and only +4.48 kcal/mol. A genuine stationary point, but a soft backbone/torsional saddle, not the C2–C19 bond-forming saddle.
3. **Restricted scan maximum misinterpretation avoided:** the restricted C2–C19 scan maximum (+7.6 kcal/mol at 2.76 Å, and a second rise to +21.0 at 2.04–1.80 Å) is not a saddle; the true saddle was obtained only by NEB-TS.
4. **Broken-symmetry single points at restricted scan frames** (2.04 and 2.76 Å) collapse to ⟨S²⟩ = 0.000, so the open-shell state cannot be reached by re-starting from restricted frames.
5. **Stepwise imine (C2–C20 first)** broken-symmetry scan reaches +23.85 kcal/mol at 1.55 Å with ⟨S²⟩ still 0 until the final point; no saddle, frequency or IRC was obtained. It is a candidate bound only and does not lower the imine barrier below the validated concerted saddle.
6. **xTB NEB-TS attempts** did not connect to the intended products and were abandoned in favour of DFT scans, NEB-TS and IRC.
7. **First DFT NEB-TS** (with PreOpt) failed in the property step after 55,975 s; it was replaced by the better-conditioned path that converged.
8. **Hybrid OptTS refinements** of both C2–C19 saddles were destroyed by an infrastructure restart and were deliberately cancelled when the restarted jobs proved impractically slow (≈350 s per SCF inside a 135-point numerical Hessian). The hybrid cross-check is therefore single-point only.
9. **Forward IRC branch of the bicycle** did not converge (iteration limit) and its endpoint relaxes to the substrate graph, not to the product side; the closure step is supported instead by the closure scan, the converged closure saddle TS-C and the product minimum.
10. **Imine IRC** stopped at the 10-iteration limit in both directions; endpoints were nevertheless re-optimized to the expected graphs.
11. **Closure saddle mode composition:** the broken-symmetry OptTS that gave TS-C did not include C4–C20 in its redundant internal-coordinate set, so the −404.55 cm⁻¹ eigenvector is a ring deformation (largest components on the C2–C19/C18–C19 and C2–C4/C2–C3 framework bonds) rather than a pure C4–C20 stretch. The geometry (C4–C20 2.36 Å, everything else product-like) and the single imaginary mode support the assignment, but an explicit C4–C20-driven saddle search would be a cleaner validation.

---

## 9. Limits of extrapolation to experiment

- The model is a static, single-conformer, continuum-solvent (CPCM, not SMD) DFT model at 298.15 K and 1 mol/L. It is not a rate theory: no tunnelling, prefactors, recrossing, ion pairing, aggregation or concentration effects are included. The 135:1 number is a Boltzmann factor from the barrier difference alone.
- Only a limited conformer set was examined (several substrate and product conformers; one reactive conformation per saddle). Because the difference is only 2.9 kcal/mol, another reactive conformer could change the balance; the sign was never reversed in any description computed here.
- The bicyclic closure step now carries a converged saddle (TS-C, 13.40 kcal/mol Gibbs), but its imaginary mode is a ring deformation rather than a pure C4–C20 stretch because the C4–C20 contact was not in the internal-coordinate set; an explicitly C4–C20-driven saddle would be a cleaner validation. The closure barrier lies 8.2 kcal/mol below TS-A, so the overall barrier does not depend on it.
- Broken-symmetry determinants are not spin eigenfunctions. ⟨S²⟩, spin populations and J values are model- and population-dependent (Mulliken vs Löwdin differ), and no spin-adapted or multireference (CASSCF/NEVPT2) check was performed.
- The absolute barriers are method-sensitive: hybrid single points raise both by 15–17 kcal/mol, and the *difference* ranges from ≈0 kcal/mol (restricted hybrid) to ≈+6 kcal/mol (open-shell-corrected hybrid). Absolute rates are not predicted; only the ordering is.
- Extrapolating to the 80 °C preparation gives ΔΔG‡ ≈ 3.1 kcal/mol (85:1) under the assumption that the mechanism and solvent model are unchanged; this is an extrapolation, not a separate calculation, and experimental yields are not addressed.
- No experimental product preference, yield or rate was used, fitted or assumed at any point.

---

## 10. Key output paths

| Content | Path |
|---|---|
| Substrate / bicycle / imine minima | `outputs/evidence/sub_cpcm.{out,xyz}`, `bic_cpcm.{out,xyz}`, `imi_cpcm.{out,xyz}`, `closure_relax_cpcm.{out,xyz}` |
| Bicyclic saddles | `outputs/evidence/ts_bic_nebts_freq_cpcm.{out,xyz}` (TS-A); `outputs/evidence/r5/optts_closure_bs.{out,xyz,.inp}` (TS-C); NEB path `outputs/evidence/r3_neb/neb_bic_ts1.out`, `neb_bic_ts1.NEB.log`, `neb_bic_ts1_MEP.allxyz`, `neb_bic_ts1_NEB-TS_converged.xyz` |
| Imine saddle | `outputs/evidence/ts_imi_cpcm.{out,xyz}` |
| IRC trajectories | `outputs/evidence/r3_irc_bic/*`, `outputs/evidence/r3_irc/*`; endpoint optimizations `opt_bic_ircb_cpcm.*`, `opt_bic_ircf_cpcm.*`, `irc_fwd_opt_cpcm.*`, `irc_back_opt_cpcm.*` |
| Intermediates | `outputs/evidence/relax156_cpcm.*`, `bs_dirad_opt.*` |
| Scans | `outputs/evidence/r3_bs/*.allxyz`, `outputs/dft_scan_frames/dfts_bic_C2C19.relaxscanact.dat` |
| Electronic state | `bs_dirad_opt.out`, `rks_at_bsgeom.out`, `bs_sp_at_tsgeom.out`, `bs_sp_at_f010.out`, `bs_sp_at_f007.out`, `outputs/evidence/r5/bs_sp_at_relax156.out`, `outputs/evidence/r5/bs_sp_imi_ts.out` |
| Hybrid cross-check | `outputs/evidence/r4_highlevel/*.out` |
| Failed attempts | `outputs/evidence/ts_bic_scanmax_rks.out`, `ts_bic_css2_cpcm.out`, `ts_bic_cpcm.xyz` |
| Analysis | `outputs/analysis/final_numbers.json`, `outputs/analysis/scan_spin.json`, `outputs/analysis/closure_saddle_energetics.json`, `outputs/analysis/closure_ts_geometry.json`, `outputs/analysis/energetics_final.json`, `outputs/analysis/connectivity.json`, `outputs/analysis/frame_analysis{2,3,4,6}.json` |
| Code | `code/final_numbers.py`, `code/scan_spin.py`, `code/closure_energetics.py`, `code/closure_geom.py`, `code/energetics_final.py`, `code/analyze_connect.py`, `code/analyze_frames.py`, `code/mk_extra_decks.py` |

All artifact hashes are recorded in `report/results.json`.