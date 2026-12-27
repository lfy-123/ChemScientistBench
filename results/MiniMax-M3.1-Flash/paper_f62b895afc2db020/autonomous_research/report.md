# Photoredox skeletal rearrangement of S: mechanism, reactive state and cis/trans formation preference

**Case:** `case_12`  **Deliverables:** `report/results.json` (machine-readable), `report/report.md` (this file)

---

## 1. Direct answer

**The cis relative configuration is predicted to be the favoured product configuration in the formation step.** On the electronic surface that is operative for the ring-closing step (the broken-symmetry singlet, because the closure converts two radicals into one σ bond), the cis-forming path is **barrierless**: the highest point of the relaxed profile is its own first point, the open cis diradical, at **0.00 kcal/mol** above that reference, and the profile then falls by **32.18 kcal/mol** to its minimum at S5–S7 = 1.5875 Å. The trans-forming path, on the same surface and with the same reference convention, has to climb to **+2.79 kcal/mol** at S5–S7 = 2.1375 Å before it falls.

The matched-coordinate difference **E(cis) − E(trans)** on that surface is

| S5–S7 (Å) | 2.55 | 2.4125 | 2.275 | 2.1375 | 2.0 | 1.8625 | 1.725 | 1.5875 | 1.45 |
|---|---|---|---|---|---|---|---|---|---|
| singlet ΔE (kcal/mol) | +0.47 | −1.95 | −6.13 | −11.51 | −14.52 | −17.09 | −21.06 | −23.57 | −25.12 |
| triplet ΔE (kcal/mol) | +1.89 | +1.99 | +2.13 | +2.41 | +2.60 | +1.49 | −9.69 | −18.63 | −22.03 |

so the cis path is the lower one at every matched coordinate once the bond starts to form, and the difference reaches −25.12 kcal/mol (singlet) / −22.03 kcal/mol (triplet) at the closed end.

The same conclusion is obtained independently on a **different set of geometries**: the broken-symmetry singlet determinant evaluated as a single point on each of the 18 triplet scan geometries gives E(cis) − E(trans) = +0.93 kcal/mol at 2.55 Å down to −24.53 kcal/mol at 1.45 Å, with a profile maximum of 0.00 kcal/mol for the cis path and 11.97 kcal/mol for the trans path.

The independent broken-symmetry-singlet stationary point located from the maximum of the trans scan (−845.039708444584 Eh, S5–S7 = 2.1631 Å, one imaginary mode at −338.96 cm⁻¹) reproduces that maximum to **+0.104 kcal/mol**, so the small trans barrier is a real feature of the surface and not a scan artefact.

**This is a conditional, qualitative formation statement**, not a diastereomeric-ratio prediction, not a yield prediction, and not a photophysical model. It is also distinct from product stability (Section 6), which is a separate calculation that happens to agree: the independently optimised cis product is 23.90 kcal/mol lower than the optimised trans product in electronic energy (23.93 kcal/mol in enthalpy, 24.70 kcal/mol in Gibbs energy at 298.15 K; both minima are validated), and an independent MMFF94 conformational search puts the cis candidate 29.23 kcal/mol below the trans candidate.

**Mechanism:** Norrish type I. The sensitiser excites and transfers its triplet energy to the substrate; the substrate triplet cleaves the cyclopentanone C1–C2 bond (47.16 kcal/mol activation energy from the optimised ³S), the resulting acyl/α biradical adds intramolecularly to the terminal alkene carbon (ring expansion, 5.65 kcal/mol activation from ³B1; the profile endpoint lies 27.18 kcal/mol below the start of that profile, i.e. 24.65 kcal/mol below ³B1), and the resulting eight-membered-ring 1,3-diradical closes the S5–S7 bond to give the bicyclo[5.1.0]octane. Two bonds are broken (S5–S18 and the π part of S7=S8) and two are formed (S18–S8 and S5–S7).

**Reactive-state access:** 395 nm = **3.1388 eV** (25 316.5 cm⁻¹) lies *below* every computed singlet absorption band (TXO S1 = 3.592 eV, TXO S5 = 4.901 eV, substrate S1 = 4.161 eV). The substrate is therefore not directly excited; the reactive state is the **substrate triplet**, reached by ISC in thioxanthone followed by triplet–triplet energy transfer (TTET). The TTET step ³TXO + S → TXO + ³S is **+0.799 eV (+18.42 kcal/mol) endergonic in the vertical-to-vertical definition** and **−0.419 eV (−9.67 kcal/mol) exergonic in the adiabatic-to-adiabatic definition**; the two bracket the driving force, which is supplied by the geometry relaxation of the triplet substrate state (its relaxed T1 gap is 2.313 eV versus 2.733 eV for thioxanthone).

---

## 2. Definitions, inventory and common reference

| item | value |
|---|---|
| energy type | **electronic energy** of optimised or constrained-optimised structures, unless stated as enthalpy or Gibbs energy |
| method | **B3LYP / def2-SVP / def2-J (RIJCOSX)**, SMD continuum solvent, ORCA 6.1.1 |
| solvent | DMSO, **continuum only** (SMD); no explicit DMSO, no explicit N₂, no counter-ion |
| temperature | **298.15 K** (only affects the thermochemical corrections quoted for the products) |
| standard state | 1 mol L⁻¹ ideal-gas reference as implemented in the ORCA thermochemistry (G − E(el)) |
| low-frequency treatment | Grimme quasi-RRHO, **100.0 cm⁻¹ cutoff**, no scaling factor (affects only H and G) |
| component inventory | one neutral closed-shell or open-shell molecule of formula **C₁₆H₁₈O₃** per species (C₁₃H₈OS for thioxanthone) |
| common reference | every energy difference is between two structures computed with the identical method, basis and solvent model; each profile states its own reference minimum explicitly |
| conversion | 1 Eh = 627.5094740631 kcal/mol = 27.211386245988 eV |

**Atom mapping (substrate → product).** The JSON atom IDs of `data/molecules.json` are local to each molecule; the mapping used throughout is
S1→P1, S2→P2, S3→P3, S4→P4, S5→P5, S6→P19, S7→P12, S8→P11, S9→P13, S10→P14, S11→P15, S12→P16, S13→P17, S14→P18, S15→P6, S16→P7, S17→P8, S18→P9, S19→P10.
In substrate numbering, S5 is the quaternary cyclopentanone C1 (bearing CO₂Me and the allyl chain), S18 the ketone carbonyl carbon, S6 the allylic CH₂, S7 the phenyl-substituted alkene carbon, S8 the terminal =CH₂, S9 the phenyl ipso carbon.

**Bond changes S → P:** broken **S5–S18** (the Norrish-I α bond) and the π part of **S7=S8**; formed **S18–S8** (acyl carbon adds to the terminal alkene carbon ⇒ ring expansion) and **S5–S7** (cyclopropane closure). The product is the eight-membered ring S5–S15–S16–S17–S18–S8–S7–S6 closed by the chord S5–S7.

**Ring-face convention.** The relative configuration was read from the geometry with the sign of the projections of the phenyl ipso (S9) and the ester carbon (S3) onto the normal of the S6–S7–S5 plane: **+1 = cis, −1 = trans**. Cross-checked with the signed torsion S3–S5–S7–S9: −178.3° for cis, −4.4° for trans.

---

## 3. Reaction sequence, states and computed energies

### 3.1 Sequence actually computed

| step | description | electronic state | ΔE / activation (kcal/mol) | reference |
|---|---|---|---|---|
| A | TTET ³TXO + S → TXO + ³S | triplet transfer | **−9.67** (adiabatic); **+18.42** (vertical) | relaxed ³S vs relaxed ³TXO |
| B | Norrish-I α-cleavage S5–S18: ³S → ³B1 | triplet | activation **47.16**; step ΔE **+8.80** | optimised ³S |
| C | ring expansion S18–S8: ³B1 → ³D | triplet | activation **5.65**; step ΔE **−24.65** | optimised ³B1 |
| D | cyclopropane closure S5–S7: ³D → P | triplet profile, **broken-symmetry singlet** | triplet activation cis **53.75** / trans **77.67**; singlet highest point cis **0.00** / trans **+2.79** | optimised ³D_cis / ³D_trans |
| — | overall S → P_cis | singlet | **+2.99** (el), **+3.81** (H), **+5.53** (G) | optimised S |

### 3.2 Reactive-state access (required result 1)

Vertical singlet excitations from B3LYP/TDA at the optimised S₀ geometry:

| state | energy | wavenumber | wavelength |
|---|---|---|---|
| ³TXO + hν (395 nm) | **3.1388 eV** | 25 316.5 cm⁻¹ | 395 nm |
| TXO S1 | 3.592 eV | 28 970.8 cm⁻¹ | 345.2 nm |
| TXO S2 | 3.674 eV | 29 631.5 cm⁻¹ | 337.5 nm |
| TXO S3 | 4.407 eV | 35 541.9 cm⁻¹ | 281.4 nm |
| TXO S4 | 4.774 eV | 38 504.2 cm⁻¹ | 259.7 nm |
| TXO S5 | 4.901 eV | 39 527.0 cm⁻¹ | 253.0 nm |
| substrate S1 | 4.161 eV | 33 564.1 cm⁻¹ | 297.9 nm |
| substrate S2 | 4.850 eV | 39 119.0 cm⁻¹ | 255.6 nm |

E(hν) = 1239.841984 eV·nm / 395 nm = **3.1388 eV**. This is below *every* computed singlet band, so at this level of theory no single-quantum absorption of the 395 nm light can reach any computed excited singlet state of either molecule. The irradiated band must therefore be the thioxanthone absorption (the computed band identity at 395 nm is a known limitation, Section 8), and the substrate is populated in its **triplet** state by ISC in the sensitiser followed by TTET.

Triplet gaps and the TTET energetics:

| quantity | vertical-to-vertical | adiabatic-to-adiabatic |
|---|---|---|
| TXO T1 gap | 2.9032 eV (66.95 kcal/mol) | 2.7326 eV (63.02 kcal/mol) |
| substrate T1 gap | 3.7019 eV | 2.3132 eV |
| **TTET ΔE = (substrate T1 gap) − (TXO T1 gap)** | **+0.7987 eV (+18.42 kcal/mol), endergonic** | **−0.4194 eV (−9.67 kcal/mol), exergonic** |

The two definitions bracket the driving force: in the vertical definition the vertical substrate T1 gap (3.70 eV) is *larger* than the vertical thioxanthone gap (2.90 eV), so the transfer costs 0.80 eV; once both triplets relax, the substrate T1 (2.31 eV) lies *below* the thioxanthone T1 (2.73 eV) and the transfer releases 0.42 eV. The energy is therefore supplied by the geometry relaxation of the triplet substrate state. **No intersystem-crossing rate, triplet lifetime, quenching constant or radical yield was computed; a complete photophysical network is out of scope.**

### 3.3 Skeletal bond changes (required result 2)

**Step B — Norrish-I α-cleavage (³S → ³B1), broken bond S5–S18.** Relaxed surface scan of the S5–S18 distance on the triplet surface from the optimised ³S (8 points, 1.60 → 3.00 Å):

| S5–S18 (Å) | 1.60 | 1.80 | 2.00 | 2.20 | 2.40 | **2.60** | 2.80 | 3.00 |
|---|---|---|---|---|---|---|---|---|
| ΔE from first point (kcal/mol) | 0.00 | 7.24 | 17.91 | 28.64 | 38.41 | **46.85** | 27.37 | 25.93 |

The maximum is at **2.60 Å**: **46.85 kcal/mol** above the first point of the scan, and **47.16 kcal/mol** above the optimised ³S (the first point lies 0.31 kcal/mol above ³S). The connectivity audit confirms that the 2.60 Å point is no longer bonded across S5–S18 (19 heavy-atom bonds, the S bond set minus S5–S18). The product ³B1 is a genuine minimum: 111 vibrational modes, **no imaginary frequency**, ⟨S²⟩ = 2.008, E(³B1) = −845.00112222671 Eh, i.e. **+8.80 kcal/mol above ³S** and **+62.14 kcal/mol above the singlet ground state**.

**Step C — ring expansion (³B1 → ³D), formed bond S18–S8.** Relaxed surface scan from the optimised ³B1 (12 points, 4.20 → 1.50 Å): the maximum is at **2.4818 Å**, **4.69 kcal/mol** above the first point and **5.65 kcal/mol** above the optimised ³B1. The step is strongly exergonic: the endpoint of the scan lies **−27.18 kcal/mol** below the first point. The endpoint already carries the **S18–S8 bond (1.500 Å)** and the eight-membered ring, and the connectivity audit of the scan maximum gives the 20-bond diradical set.

**Step D — cyclopropane closure (³D → P), formed bond S5–S7.** Two independent surfaces were computed for this decisive step:

*Triplet* (relaxed scans from the two optimised diradicals, 9 points, 2.55 → 1.45 Å):

| S5–S7 (Å) | 2.55 | 2.4125 | 2.275 | 2.1375 | 2.00 | 1.8625 | 1.725 | 1.5875 | 1.45 |
|---|---|---|---|---|---|---|---|---|---|
| cis ΔE (kcal/mol) | 0.00 | 1.65 | 6.86 | 15.94 | 28.99 | 44.53 | 52.02 | 51.20 | **53.75** |
| trans ΔE (kcal/mol) | 0.00 | 1.55 | 6.61 | 15.42 | 28.28 | 44.92 | 63.59 | 71.71 | **77.67** |

*Broken-symmetry singlet* (relaxed scans from the same diradicals with `%scf FlipSpin 6 / FinalMs 0`):

| S5–S7 (Å) | 2.55 | 2.4125 | 2.275 | 2.1375 | 2.00 | 1.8625 | 1.725 | 1.5875 | 1.45 |
|---|---|---|---|---|---|---|---|---|---|
| cis ΔE (kcal/mol) | 0.00 | −2.22 | −4.72 | −9.19 | −14.29 | −19.92 | −27.49 | **−32.18** | −29.76 |
| trans ΔE (kcal/mol) | 0.00 | +0.20 | +1.88 | **+2.79** | +0.70 | −2.37 | −5.97 | **−8.14** | −4.17 |

The triplet surface is the *reaction* surface for a triplet diradical, but the closure itself converts two radicals into a single σ bond, so the singlet surface is the one that carries the chemistry; it is also the lower surface here (Section 5).

**Endpoint and connectivity validation.** Every structure was audited against the supplied bond tables of `data/molecules.json` with a 1.90 Å bonding cutoff, in the substrate atom order: **32 structures, 0 connectivity mismatches**. Expected heavy-atom bond counts: S = 20, ³B1 = 19, ³D = 20, P = 21. The final singlet scan point of each closure scan has the full 21 bonds of the product and the correct ring-face relation (cis for the cis scan, trans for the trans scan). The unconstrained broken-symmetry singlet optimisation started from ³D_cis **collapses onto the closed-shell cis product** (S5–S7 = 1.5483 Å, ⟨S²⟩ = 0.00, 111 modes, no imaginary frequency) and reproduces the optimised P_cis to within **0.005 kcal/mol**; the one started from ³D_trans **stays on the open diradical** (S5–S7 = 2.4944 Å, ⟨S²⟩ = 0.939, 111 modes, no imaginary frequency), i.e. on the singlet surface the trans diradical is a genuine stationary point that does not spontaneously close.

---

## 4. Why the broken-symmetry singlet surface is the operative one

The closure converts two unpaired electrons into one σ bond, so the relevant surface near the forming bond is the singlet one. Three pieces of computed evidence identify it:

1. **Singlet below triplet at the diradical.** The broken-symmetry singlet determinant lies **1.24 kcal/mol below** the triplet on the ³D_cis geometry (−845.042383209934 vs −845.040410843418 Eh) and **0.27 kcal/mol below** it on ³D_trans (−845.043849205587 vs −845.043415152699 Eh), with ⟨S²⟩ = 0.927 and 0.992 respectively — i.e. genuinely open-shell but singlet-dominated.
2. **The singlet character grows as the bond forms.** Along the singlet closure scan the ⟨S²⟩ collapses from 0.93 (cis) / 0.99 (trans) at 2.55 Å to **0.00** from the fifth (cis) or sixth (trans) step onwards, and the Mulliken spin populations of the two radical centres (S5 bridgehead, S7 benzylic) go from equal and opposite values (+0.810 / −0.686 for cis at 2.55 Å) to exactly zero. At the same time the singlet–triplet gap widens from 1.23 (cis) / 0.27 (trans) kcal/mol at the open diradical to **72.75** (cis) / **70.26** (trans) kcal/mol at 1.45 Å: the singlet surface becomes the closed-shell product while the triplet stays open-shell.
3. **The unconstrained singlet optimisation.** Started from ³D_cis it collapses to the closed-shell cis product; started from ³D_trans it remains on the open diradical.

Caveat: the broken-symmetry determinant is not a pure singlet, it is a mixture of singlet and triplet, and no state-interaction (CASSCF/NEVPT2) treatment was applied. It is used as a consistent, chemically meaningful model for comparing the two diastereomers, not as a quantitatively exact multireference treatment.

---

## 5. Formation preference (required result 3)

**Local precursor, explicitly defined.** The selectivity is decided in the **eight-membered-ring 1,3-diradical D**: the intermediate in which the α-cleavage has already happened, the acyl radical has already added to the terminal alkene carbon S8 (so the ring is already expanded and the bond S18–S8 is formed), and the two unpaired electrons sit on S5 (bridgehead) and S7 (benzylic). D_cis and D_trans differ **only** in the ring-face relation of the ester (S3) and the phenyl (S9) with respect to the S6–S7–S5 plane; the connectivity is identical (20 heavy-atom bonds in both).

**Precursor energies (triplet surface).** ³D_cis = −845.040410843418 Eh (**+37.49 kcal/mol above the singlet ground state**), ³D_trans = −845.043415152699 Eh (**+35.61 kcal/mol**). Both are genuine minima: optimisation converged, 111 vibrational modes, **no imaginary frequency**, ⟨S²⟩ ≈ 2.034. The trans diradical is **1.89 kcal/mol below** the cis diradical — a thermodynamic difference *against* the cis preference that the formation analysis has to overcome, and it does, because the *closure* is where the two paths separate.

**Matched closure comparison (the decisive calculation).** With the same nine matched values of the forming bond S5–S7 and the same reference convention (the first point of each profile is the open diradical), the singlet profile differences are +0.47, −1.95, −6.13, −11.51, −14.52, −17.09, −21.06, −23.57, −25.12 kcal/mol going from 2.55 Å down to 1.45 Å. The **cis path is the lower one at every matched coordinate once the bond starts to form**, and the difference grows monotonically. On the triplet profiles the same comparison gives +1.89, +1.99, +2.13, +2.41, +2.60, +1.49, −9.69, −18.63, −22.03 kcal/mol: the trans path is marginally lower (≤ 2.60 kcal/mol) in the open-diradical region, but the cis path becomes decisively lower (−22.03 kcal/mol) at the closed end. Both surfaces therefore agree at the product end; they disagree only mildly at the start.

**Barrierless assignment, with reference.** The cis singlet path is called barrierless **only** with respect to a defined reference: the first point of its own relaxed profile, i.e. the open cis diradical at S5–S7 = 2.55 Å. The highest point of that profile is that first point (0.00 kcal/mol), the profile then falls monotonically to −32.18 kcal/mol at S5–S7 = 1.5875 Å, and the last point at 1.45 Å lies 2.42 kcal/mol above that minimum. Relative to the **optimised triplet ³D_cis** the same highest point lies **1.99 kcal/mol below** it. The trans singlet path has a genuine maximum: **+2.79 kcal/mol** above its own first point (S5–S7 = 2.1375 Å), and **+2.22 kcal/mol** above the optimised ³D_trans.

**Cross-check with a stationary point.** A broken-symmetry-singlet OptTS optimisation started from the maximum of the trans scan converged to E = −845.039708444584 Eh with one imaginary mode at −338.96 cm⁻¹ (S5–S7 = 2.1631 Å), i.e. **+0.104 kcal/mol** above the scan maximum and +2.33 kcal/mol above ³D_trans. The *height* of the trans barrier is therefore confirmed by an independent stationary-point calculation. Its *mode*, however, is not a clean closure mode (largest projection on the former alkene S7–S8, 0.001705, versus only −0.000169 on S5–S7), so it is used as an energy cross-check only and is not presented as a validated closure transition state.

**Independent geometry set.** Evaluating the broken-symmetry singlet as a single point on each of the 18 triplet scan geometries (identical geometries for the two diastereomers) reproduces the same picture: E(cis) − E(trans) = +0.93 kcal/mol at 2.55 Å falling to −24.53 kcal/mol at 1.45 Å, with profile maxima of 0.00 (cis) and 11.97 kcal/mol (trans). This rules out the possibility that the result is an artefact of one particular set of relaxed geometries.

**Prediction: the cis relative configuration is favoured in product formation** (P_cis), conditional on the explicitly defined precursor D, on the broken-symmetry singlet model of the closure, and on the DFT level used. No dr, no yield and no absolute stereochemistry is predicted.

---

## 6. Formation preference vs product stability — two different calculations

| quantity | P_cis | P_trans | P_trans − P_cis |
|---|---|---|---|
| electronic energy (Eh) | −845.095383907943 | −845.057302039661 | **+23.90 kcal/mol** |
| enthalpy (kcal/mol) | — | — | **+23.93** |
| Gibbs energy (kcal/mol) | — | — | **+24.70** |
| MMFF94 conformational minimum (kcal/mol) | 41.11 | 70.35 | **+29.23** |

Against the substrate: P_cis − S = **+2.99 kcal/mol** (electronic), **+3.81** (enthalpy), **+5.53** (Gibbs, 298.15 K); P_trans − S = **+26.89** / **+27.74** / **+30.23** kcal/mol.

The two statements must not be conflated:

* the **formation** statement comes from the matched closure profiles of the diradical precursor D (Section 5);
* the **stability** statement comes from the independently optimised products and from an independent MMFF94 conformational search of both candidates (87 embedded conformers each; 75 cis and 12 trans conformers satisfy the required relative configuration).

Both point the same way here (cis), but they are separate calculations and only the first one addresses the question the experiment asks. The MMFF94 numbers are a force-field indicator only, not a quantum-chemical result.

**Both product minima are validated.** P_cis converged in its optimisation with 111 vibrational modes and no negative frequency. P_trans was located in a final optimisation run (v7) started from the closed endpoint of the broken-symmetry *trans* closure scan — a connectivity-correct trans product geometry — and converged normally (energy change −6.2343 × 10⁻⁶ Eh, RMS gradient 3.5127 × 10⁻⁶, MAX gradient 1.70053 × 10⁻⁵ against the 3.0 × 10⁻⁴ tolerance, MAX step 0.0020476185 against 0.004); its final frequency block has 111 modes and no imaginary frequency, and the connectivity audit confirms the 21-bond product skeleton, S5–S7 = 1.5833 Å and the *trans* ring-face relation of the ester and the phenyl. E(P_trans) = −845.057302039661 Eh, Total Enthalpy −844.73150370 Eh, Final Gibbs −844.79090089 Eh. Three earlier optimisations of the same structure from other starting geometries did not converge and are retained as failed attempts (Section 10); the trans product energy is used only as a stability indicator and never as a formation criterion.

---

## 7. Contrary evidence and its reconciliation

**The contrary result.** Two triplet OptTS stationary points, located from interpolated D → product guesses, are **2.2553 kcal/mol apart in favour of trans**:
E(TS_cis) = −845.023710966030 Eh, E(TS_trans) = −845.027305016401 Eh.

**Why they are not used as the criterion.** Their imaginary modes are not the closure coordinate. For TS_cis the largest bond-coordinate projection of the imaginary mode is on the former alkene S7–S8 (0.003613) and only 0.000404 on the forming S5–S7 bond; for TS_trans it is on S8–S18 (0.000969) with −0.000356 on S5–S7. In both structures the forming bond is still at the open-diradical distance (2.574 Å and 2.556 Å), i.e. these are first-order saddle points of uncertain reaction character rather than validated closure transition states. The same applies to the two OptTS runs started from the *scan maxima*: the trans run exhausted its 120 cycles without converging, and the cis run converges but its imaginary mode is dominated by the S5–S6 and S6–S7 linker bonds (0.0556 and 0.0597) rather than the forming bond (−0.0042).

**What agrees.** Every other computed diagnostic agrees with the cis preference: the two relaxed singlet profiles, the geometry-matched singlet single points, the triplet profiles at the closed end, the unconstrained singlet optimisation (which closes to the cis product and stays open for the trans diradical), the DFT product energies and the MMFF94 conformational search.

**Reconciliation.** The formation preference rests on *relaxed profiles*, which are anchored to validated minima, have matching endpoints, and are reproduced by an independent stationary-point calculation and by an independent set of geometries. The contrary result comes from a *comparison of two single stationary points* whose reaction character was not validated. The honest statement is therefore: **the cis preference is the supported conclusion, but it is method-sensitive**, because the two surfaces (triplet vs broken-symmetry singlet) differ in absolute magnitude by tens of kcal/mol and the trans profile maximum is only 2.79 kcal/mol above its own reference.

---

## 8. Scope, simplifications and unresolved items

**Declared simplifications.** def2-SVP double-ζ basis with def2-J auxiliaries; no relativistic, dispersion or range-separated correction; continuum solvent only (no explicit DMSO, no explicit N₂, no counter-ion); one closed-shell or open-shell neutral molecule per species; the broken-symmetry determinant is not a pure singlet and no state-interaction treatment was applied; one optimised conformer per diastereomer of D was carried through the closure scans; the conformational space of D was not sampled exhaustively; all profiles are one-dimensional (the forming/breaking bond only); profile points are electronic energies of constrained-optimised geometries with no thermochemical correction applied.

**Unresolved.**

1. The trans product minimum required a change of starting geometry to be located: three earlier optimisations of the same structure (the 150-cycle v4 run, which ended at a maximum gradient of 4.010 × 10⁻⁴ vs a 3.0 × 10⁻⁴ tolerance, and the v5/v6 restarts, which were cancelled) did not converge, whereas the v7 run from the closed endpoint of the broken-symmetry trans closure scan converged with no negative frequency. The trans product energy is a stability indicator only and is never used as a formation criterion.
2. Whether a validated pair of triplet closure transition states would confirm or overturn the profile-based preference is not established; the two available triplet stationary points are not closure transition states.
3. The complete photophysical network (ISC rate and yield, TTET kinetics, radical yields, quenching, back-electron transfer) was not computed and is out of scope; the vertical and adiabatic gaps only bracket the thermodynamic driving force of the sensitisation step.
4. The computed thioxanthone vertical singlet excitations (S1 at 345 nm, S5 at 253 nm) do not coincide with the 395 nm irradiation, so the identity of the absorbing band at 395 nm is not resolved at the B3LYP/TDA level used here.
5. The conformational space of D was not sampled exhaustively; a different conformational family could change the magnitude (but, on the evidence here, not the sign) of the matched cis/trans differences.
6. The singlet–triplet energy differences that decide the selectivity are of the order of 1–25 kcal/mol on a surface whose absolute barriers differ by 2.79 kcal/mol between cis and trans, so the result is method-sensitive; a multireference treatment of the singlet diradical could change the quantitative picture.

---

## 9. Arithmetic of the overall reaction

**Stoichiometry.** C₁₆H₁₈O₃ (S) —(TXO, 395 nm, DMSO)→ C₁₆H₁₈O₃ (P_cis or P_trans). The sensitiser and the solvent are catalyst/medium and are unchanged, so the chemical conversion is **1 molecule of S → 1 molecule of P, no by-product**; the component inventory is one molecule on each side and no counter-ion or explicit solvent molecule enters the electronic structure.

**State energies (Eh, B3LYP/def2-SVP/def2-J/SMD(DMSO)):**

S(S₀) = −845.100156481920 · ³S = −845.015147533290 · TXO(S₀) = −972.716078842769 · ³TXO = −972.615656387998 · ³B1 = −845.001122226710 · ³D_cis = −845.040410843418 · ³D_trans = −845.043415152699 · P_cis = −845.095383907943 · P_trans = −845.057302039661

**Stepwise expressions (electronic energies, kcal/mol):**

```
TTET (adiabatic)   = [E(3S) - E(S)] - [E(3TXO) - E(1TXO)]
                    = [-845.015147533 - (-845.100156482)]
                      - [-972.615656388 - (-972.716078843)]
                    = (+53.344) - (+63.016) = -9.672 kcal/mol
alpha cleavage     = E(3B1) - E(3S)
                    = -845.001122227 - (-845.015147533) = +8.801 kcal/mol
ring expansion     = E(3D_cis) - E(3B1)
                    = -845.040410843 - (-845.001122227) = -24.654 kcal/mol
closure            = E(P_cis) - E(3D_cis)
                    = -845.095383908 - (-845.040410843) = -34.496 kcal/mol
overall            = E(P_cis) - E(S)
                    = -845.095383908 - (-845.100156482) = +2.995 kcal/mol
consistency check  = [ (+8.801) + (-24.654) + (-34.496) ] - [ E(P_cis) - E(3S) ]
                    = (-50.349) - (-50.349) = 0.000 kcal/mol
```

The chemical steps sum to **−50.349 kcal/mol**, which must equal E(P_cis) − E(³S) = −845.095383908 − (−845.015147533) = −50.349 kcal/mol, and the residual is **0.000000 kcal/mol**. Adding the photophysical step gives −9.672 + (−50.349) = **−60.021 kcal/mol**, which is the total energy released between the sensitiser triplet plus the ground-state substrate and the product: E(³TXO + S) − E(TXO + P_cis) = (−972.615656388 − 845.100156482) − (−972.716078843 − 845.095383908) = **−60.021 kcal/mol**.

**Formation-comparison arithmetic.** For the matched coordinate set:
E(cis) − E(trans) at S5–S7 = 1.45 Å on the singlet surface = (−845.091002762877) − (−845.050968960556) Eh × 627.5094740631 = **−25.12 kcal/mol**; the maximum of the trans singlet profile = (−845.039873780971) − (−845.044318377642) Eh × 627.5094740631 = **+2.789 kcal/mol**; the maximum of the cis singlet profile = (−845.043575585330) − (−845.043575585330) Eh × 627.5094740631 = **0.000 kcal/mol**.

---

## 10. Execution, methods and retained artefacts

**Software.** All quantum chemistry was run with **ORCA 6.1.1** (`orca input.inp`) as a managed native job. Every energy quoted was produced either by that program or by a managed Python analysis job (`submit_analysis_program`, runtime `core`) that only parses, audits and compares those outputs; no numerical fitting, statistics or plotting was done outside a managed job.

**Native input decks** (`code/orca/`, 70 decks) and the analyses (`code/*.py`, 23 programs). Standard deck:

```
! B3LYP def2-SVP def2/J RIJCOSX TightSCF Opt [Freq] SMD(DMSO)
%pal nprocs 6 end
%maxcore 2000
%scf MaxIter 300 end
%geom MaxIter N end
* xyzfile <charge> <multiplicity> <geometry>.xyz
```

Key variants: TD-DFT vertical excitations (`%tddft nroots 5 end`); triplet single points (`* xyzfile 0 3 …`) and triplet Opt+Freq (`! OptTS Freq`, `%geom Calc_Hess true / Recalc_Hess 5`); relaxed surface scans (`%geom Scan / B 0 1 = 0.74, 1.00, 3`, zero-based atom indices); broken-symmetry singlets (`%scf FlipSpin 6 / FinalMs 0`, which switches HFTyp to UHF and forces SCFConvForced).

**Managed jobs.** Every scientific quantity in this report was produced by a managed job — ORCA 6.1.1 as a native software job (`submit_native_job`) or a Python analysis program (`submit_analysis_program`, runtime `core`) that only parses, audits and compares those outputs. No numerical fitting, statistics or plotting was done outside a managed job. The final chain of submission keys is `case12-analyze-orca-v16` → `case12-build-report-numbers-v5` → `case12-build-results-json-v4`, with `case12-orca-optfreq-ptrans-v7` (the converged trans product), `case12-geometry-audit-v7` (32 structures, 0 mismatches) and `case12-verify-report-ptrans-v7-final` (consistency audit, status ok). Failed jobs are retained and are not evidence: `case12-build-structures-v1`, `case12-build-intermediates-v1/v2/v4/v6`, `case12-orca-tddft-s1-txo` (superseded by `…-v2`), `case12-orca-tddft-s1-S` (superseded by `…-v2`), `case12-orca-scan-ringexp-constrained` (exit 126), `case12-ts-mode-analysis-v1` (superseded by `…-v2`), and the non-converged P_trans optimisations `case12-orca-optfreq-ptrans-v4/v5/v6`.

**Retained output files.**

| file | content |
|---|---|
| `report/results.json` | the machine-readable result file (7 models, 20 states, 35 metrics, 7 claims, 33 evidence records, 6 unresolved items) |
| `report/report.md` | this report |
| `outputs/logs/*.log` | 56 raw ORCA stdout logs (one per computation) |
| `outputs/structures/*.xyz` | 84 geometries (optimised minima, scan points, transition-state guesses and endpoints) |
| `outputs/case12_results.json`, `outputs/case12_results.csv` | the assembled ORCA result payload (energies, gaps, profiles, activation energies, formation comparison, stability) |
| `outputs/orca_parsed.json`, `outputs/orca_summary.csv` | the raw log parse |
| `outputs/geometry_audit.json`, `outputs/geometry_audit.csv` | the 32-structure connectivity and configuration audit |
| `outputs/bs_closure_profiles.json`, `outputs/bs_closure_profiles.csv` | the 18 broken-symmetry single points with spin populations and matched comparisons |
| `outputs/bs_optfreq_validation.json`, `outputs/bs_optfreq_validation.csv` | the two unconstrained broken-symmetry Opt+Freq validations |
| `outputs/bs_scan_endpoints.json`, `outputs/bs_scan_maxima.json`, `outputs/bs_scan_step_manifest.json` | the closed endpoints, the profile maxima and the 18 scan-step geometries |
| `outputs/ts_mode_analysis.json`, `outputs/ts_mode_analysis.csv` | the reaction-mode projections of the five stationary points |
| `outputs/mmff_product_comparison.json`, `outputs/mmff_product_comparison.csv` | the MMFF94 conformational comparison |
| `outputs/report_numbers.json`, `outputs/report_numbers.csv` | every number quoted in this report, with the arithmetic |
| `outputs/logs/ptrans_v7_converged.log` | the converged optimisation + frequency log of the trans product (job `case12-orca-optfreq-ptrans-v7`) |
| `outputs/structures/ptrans_v7_final.xyz` | the converged trans product geometry (37 atoms, S atom order) |
| `outputs/report_consistency.json` | the machine audit of `report/results.json` (status ok, 97 paths checked, 0 missing) |
| `outputs/report_path_manifest.json` | the absolute-path/existence manifest used by that audit |
| `outputs/scan_step_geometry.json`, `outputs/closure_scan_geometry_manifest.json` | geometry manifests of the scans |

**Validation summary.**

* Minima: every claimed minimum reports a converged optimisation, **111** vibrational modes (69 for thioxanthone) and **no negative frequency**; the number of modes equals 3N − 6 for a non-linear molecule of 37 (21) atoms.
* Transition states: each claimed or considered stationary point reports exactly **one** imaginary mode, counted from the final vibrational-frequency block (not from the "total number of imaginary perturbations" line); the reaction mode was analysed by projecting the mass-weighted displacement on the six reaction coordinates.
* Connectivity: **32 structures, 0 mismatches** against the supplied bond tables.
* Spin: ⟨S²⟩ reported for every open-shell structure (2.006–2.034 for the triplets, 0.93/0.99 for the open broken-symmetry singlets, 0.00 for the closed-shell product).

**Failed attempts retained (not evidence).** The first TD-DFT decks (`! TDDFT`) were invalid ORCA syntax and were replaced by `%tddft nroots 5`; the first ring-expansion scan was started from a non-optimised biradical and was superseded by the v2 scan from the optimised ³B1; the v2 triplet closure scans started from a non-optimised diradical (94–109 kcal/mol too high) were superseded by the v3 scans from the optimised ³D_cis/³D_trans; several structure-building and analysis programs failed in early versions and were re-written. Three optimisations of the *trans* product failed to converge from their original starting geometries (the 150-cycle v4 run, and the v5/v6 restarts with a larger trust radius and a different integral grid, which were cancelled once the v7 run from the closed endpoint of the broken-symmetry trans closure scan converged); their logs are retained in `outputs/logs/ptrans_v4_nonconverged.log` but none of their numbers is used in this report.
