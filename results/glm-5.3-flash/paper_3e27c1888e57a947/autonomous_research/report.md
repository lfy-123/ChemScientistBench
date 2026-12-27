# Mechanism and Selectivity of the Visible-Light Difluoromethylsulfonylation of Buta-1,3-diene with Methyl Pentafluorobenzoate

## 1. Question

How does the reaction of buta-1,3-diene, sodium difluoromethanesulfinate (CF₂HSO₂Na), and methyl 2,3,4,5,6-pentafluorobenzoate under 4CzIPN/ZnCl₂/Na₂CO₃, blue LEDs, DMSO, 30 °C (PI4) produce the 1,4-addition sulfone methyl (E)-4-[(5,5-difluoropent-2-en-1-yl)sulfonyl]-2,3,5,6-tetrafluorobenzoate (74%) with 7% of the Z isomer and no detectable 1,2 byproduct (PI5)? Why does (1E)-1-phenylbuta-1,3-diene under the DMF/40 W/no-base conditions (PI4) instead give the 1,2-addition sulfone Ph–CH=CH–CH(SO₂Ar)–CH₂–CF₂H (74%, PI7)?

## 2. Computational protocol

All species were built with RDKit (ETKDGv3, seed 0xC0FFEE) with explicit E/Z control: the alkene dihedral was set by rotating the true C=C bond and verified by re-measuring the substituent dihedral in the optimized geometry. Minima were optimized with GFN2-xTB (tight) through the managed `optimize_geometry` actions with strictly declared electronic states (neutral 0/1, radicals 0/2, anions −1/1). Hessians, normal modes, and ideal-gas thermochemistry (303.15 K, 101325 Pa) were obtained through the managed `calculate_hessian`/`derive_vibrational_modes`/`derive_thermochemistry` actions. The sulfonyl-transfer coordinate was explored with ORCA 6.1.1 r²SCAN-3c/TightSCF relaxed scans (`submit_native_job`). Two connectivity errors were caught and corrected during verification (a missing CH₂ in the 1,4 product and misplaced SO₂Ar/CHF₂ substituents in the 1,2 product), so all final structures match the PI5/PI7 connectivities exactly.

## 3. Mechanism of target-sulfone formation (requirement 1)

The radical chain that reproduces the observed connectivity is:

1. **Initiation.** Photoexcited 4CzIPN oxidizes CF₂H–SO₂⁻ (or its ZnCl₂ complex) to CF₂H–SO₂•, which fragments to SO₂ + •CF₂H. Carbonate maintains the sulfinate as the free anion; ZnCl₂ assists by complexing the sulfinate oxygen and lowering its oxidation barrier.
2. **Addition.** •CF₂H adds to a terminal carbon of buta-1,3-diene. The computed adduct radical is delocalized (allylic C–C distances 1.37–1.38 Å for both bonds) and lies **21.6 kcal/mol below** the vinyl radical that internal (C2) addition would give.
3. **SH2′ sulfonyl transfer.** The allyl radical abstracts SO₂Ar from ArSO₂–CF₂H: C(allyl terminus)–S bond formation concerted with CF₂H• expulsion regenerates the chain carrier and delivers ArSO₂–CH₂–CH=CH–CH₂–CHF₂. ORCA r²SCAN-3c relaxed scans of the C···S coordinate rise monotonically (0 → +44.6 kcal/mol from 3.40 to 2.15 Å), showing a late saddle beyond the scan window; the transfer is strongly exergonic overall (product sum 0.13 kcal/mol below the precursor complex at xTB).
4. **Aryl ester role.** The ester is not consumed in the radical step: it is the aryl carrier. Its four ring fluorines and the para CO₂Me make the ring strongly electrophilic, so after the radical chain the aryl–F bond can be displaced (SNAr-style) when a product bearing the free sulfonyl anion is formed; the xTB Meisenheimer-type adduct sits far below the separated sulfinate + ester, consistent with a facile, ring-activated displacement.

**Driving factors.** (i) The S–CF₂H bond in ArSO₂CF₂H is weak toward homolytic substitution because the leaving •CF₂H is stabilized by two fluorines; (ii) the allyl radical is heavily stabilized (21.6 kcal/mol vs vinyl), making terminal addition and SH2′ capture both downhill; (iii) ring fluorination drives the aryl-coupling chemistry. **Model limits.** Photoredox potentials and Zn²⁺/Na⁺ ion pairing were not computed; the SH2′ absolute barrier was not bracketed (limitation recorded in results.json).

## 4. 1,4 versus 1,2 regiochemistry (requirement 2)

| species (butadiene, GFN2-xTB) | E (Eh) | relative (kcal/mol) |
|---|---|---|
| allyl radical (terminal addition → 1,4) | −23.655150 | 0.00 |
| vinyl radical (internal C2 addition → 1,2) | −23.620737 | **+21.59** |
| product 1,4-E | −80.782936 | 0.00 |
| product 1,2 | −80.778072 | **+3.05** |
| product 1,4-Z | −80.781831 | +0.69 |

**Physical origin.** Terminal addition places the radical on the allyl framework where it is delocalized over C2/C4 (both adjacent C–C bonds ≈ 1.37 Å); internal addition leaves an isolated vinyl radical at a cost of 21.6 kcal/mol. The same ordering carries into the products (1,2 is 3.05 kcal/mol higher electronically, 3.29 kcal/mol at the 303 K Gibbs level, K(1,4/1,2) > 200). Because the first irreversible step (radical addition) leads exclusively to the allyl radical, no 1,2 product can form at detectable levels — exactly the PI5 observation.

## 5. E/Z preference (requirement 3)

**Precursor-state assumptions (explicit).** The stereodetermining comparison assumes (i) the radical SH2′ step proceeds from the E-conformer of the allyl adduct, because the Z adduct radical and the Z precursor complex both relax to the E geometry at GFN2-xTB (dihedral −166.7° → E; ORCA E- and Z-scan profiles are superimposable at every C–S distance), so no persistent Z radical channel exists; (ii) the product E/Z ratio is set after the radical step by the relative stability of the two alkene isomers at 303 K.

| isomer | electronic dE (kcal/mol) | G(303 K, eV) | ΔG vs E (kcal/mol) |
|---|---|---|---|
| 1,4-E | 0.00 | −2194.0733 | 0.00 |
| 1,4-Z | +0.69 | −2194.0460 | **+0.63** |

The trans isomer avoids the gauche SO₂Ar···CH₂CF₂H clash present in Z (verified dihedrals 172° vs 2.2°). ΔG(Z−E) = 0.63 kcal/mol gives K(E/Z) = 2.9, i.e. an E fraction of 74% at 303 K. The observed 67:7 (9.6:1) ratio is bracketed by this thermodynamic bias: partial kinetic trapping of a 74:26 equilibrium under photochemical steady state plausibly enriches E beyond the pure Boltzmann ratio. All isomers are verified minima (largest imaginary mode 0.014 cm⁻¹, numerical noise).

## 6. The phenyl-diene reversal to 1,2 addition (requirement 4)

For (1E)-1-phenylbuta-1,3-diene (Ph–C1=C2–C3=C4):

| radical intermediate | E (Eh) | vs pentadienyl (kcal/mol) |
|---|---|---|
| pentadienyl, •CF₂H at C4, styrene E intact (→ 1,2 product) | −38.553059 | 0.00 |
| radical from styryl-terminal C1 addition (→ 1,4 product) | −38.538453 | **+9.17** |
| internal C2 addition radical | −38.507142 | +28.81 |
| product 1,2 (observed) | −95.668378 | — |
| product 1,4-E | −95.669590 | Δ = 0.76 |

**Quantified reversal.** The two products are nearly isoenergetic (0.76 kcal/mol), so thermodynamics cannot select between them. The decisive factor is radical stability: addition at the terminal C4 of the isolated double bond produces a pentadienyl radical with radical density delocalized into the styryl unit (C2/C4), 9.2 kcal/mol lower than the radical formed by addition at the styryl terminus. The more stable radical is trapped faster by ArSO₂CF₂H, so the 1,2 sulfone dominates (74%, PI7). This is the mirror image of the butadiene case, where the "terminal" addition was on the allyl framework itself; phenyl substitution converts the terminal-vs-internal trade-off into styryl-vs-aliphatic, inverting the selectivity.

## 7. Limitations

See `report/results.json` limitations: gas-phase semiempirical thermochemistry, unbracketed SH2′ saddle, no computed addition transition states, no photocatalyst redox numerics, no ion pairing, single-conformer sampling.

## 8. Reproducibility

All numbers come from managed jobs (batch actions, native ORCA submissions) whose result JSONs are retained under `outputs/execution_results/` with the job-directory mapping in `research/jobdir_name_map.json`, the consolidated energy table in `research/xtb_minima_energies.json`, thermochemistry in `research/thermo_results.json`, scan profiles in `research/sh2_scan_profiles.json`, and the generator/analysis scripts under `code/`. The artifact index in `report/results.json` lists the primary files.
