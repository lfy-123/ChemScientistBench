# Kinetic competition between the bicyclic and imine product families from an N-allyl gem-difluoroenamine

## Direct answer

**The bicyclic (azabicyclo[2.1.1]hexane) product family is kinetically favored.** From the supplied
E-allyl gem-difluoroenamine substrate, the overall Gibbs activation free energy is

| family | overall ΔG‡ (298.15 K, 1 mol/L toluene model) | rate-determining step |
|---|---|---|
| **bicyclic** (azabicyclo[2.1.1]hexane) | **24.07 kcal/mol** | first C–C bond formation (allyl attack on the CF₂ carbon) |
| **imine** (aza-Claisen product) | **27.82 kcal/mol** | concerted [3,3]-sigmatropic rearrangement |

ΔΔG‡ = **3.75 kcal/mol** in favor of the bicyclic family, i.e. an estimated **~560 : 1 kinetic preference**
at 298.15 K (~210 : 1 at the 80 °C preparation temperature). An ωB97X-D3/def2-TZVPP method check
reproduces the ordering (39.48 vs 41.98 kcal/mol; ΔΔE‡ = 2.51 kcal/mol). Thermodynamically the imine is
the deeper sink (ΔG°rxn = −11.94 vs −4.46 kcal/mol), so the bicyclic product is the **kinetic** product.

## Molecules and reaction

All species are neutral closed-shell singlets, C₂₃H₁₉F₂N, 45 atoms (including H):

- **Substrate** `substrate`: N-phenyl-N-cinnamyl gem-difluoroenamine, E-allyl —
  `FC(F)=C(c1ccccc1)N(c2ccccc2)C/C=C/c3ccccc3`
- **Bicyclic family** `bicyclic`: `FC1(F)C2CN(c3ccccc3)C1(c1ccccc1)C2c1ccccc1` (net azabicyclo[2.1.1]hexane; two accessible diastereomers)
- **Imine family** `imine`: `C=CC(c1ccccc1)C(F)(F)C(=Nc1ccccc1)c1ccccc1`

Stoichiometry of both competing reactions (unimolecular isomerizations, 1:1, no particles exchanged):

```
C23H19F2N (substrate)  →  C23H19F2N (bicyclic product)
C23H19F2N (substrate)  →  C23H19F2N (imine product)
```

Arithmetic (Gibbs energies in Eₕ from r²SCAN-3c/CPCM(toluene) at 298.15 K; 1 Eₕ = 627.5095 kcal/mol):

```
G(substrate)        = -1142.0650460 + 0.3063292 = -1141.7587168   (reference zero)
G(ts_first_bond)    = -1142.0298055 + 0.3094533 = -1141.7203523
G(int_zwitterion)   = -1142.0379576 + 0.3080623 = -1141.7298953
G(bicyclic d1)      = -1142.0788105 + 0.3129835 = -1141.7658270
G(bicyclic d2)      = -1142.0755606 + 0.3130900 = -1141.7624706
G(ts_azaclaisen)    = -1142.0203925 + 0.3060172 = -1141.7143752
G(imine)            = -1142.0853387 + 0.3076017 = -1141.7777369

ΔG‡(bicyclic) = (-1141.7203523) - (-1141.7587168) = +0.0383646 Eₕ = +24.07 kcal/mol
ΔG‡(imine)    = (-1141.7143752) - (-1141.7587168) = +0.0443416 Eₕ = +27.82 kcal/mol
ΔG°rxn(bicyclic) = (-1141.7658270) - (-1141.7587168) = -0.0071102 Eₕ = -4.46 kcal/mol
ΔG°rxn(imine)    = (-1141.7777369) - (-1141.7587168) = -0.0190201 Eₕ = -11.94 kcal/mol
ΔΔG‡ = 27.82 - 24.07 = 3.75 kcal/mol  →  exp(3.75/RT) = 560 (298 K), 210 (353 K)
```

All species are unimolecular, so the 1 atm → 1 mol/L standard-state correction (+1.89 kcal/mol at
298 K) is identical for every member of each expression and **cancels exactly** in the barriers and
reaction free energies.

## Computational workflow

1. **Structure generation** — RDKit 2025.9.5 (ETKDGv3 + MMFF94s/UFF) in a managed analysis program:
   1 substrate isomer (E-allyl fixed), 4 embeddable bicyclic stereoisomers (2 diastereomers), 4 imine
   stereoisomers (stereocenter × imine E/Z) → 13 structures (`outputs/structures/`, `outputs/structure_manifest.json`).
2. **Conformer search** — CREST/GFN2-xTB, one search per stereoisomer (7 jobs). The substrate ensemble
   has 70 conformers; the folded *reactive* conformers (C2···C19 ≈ 2.88 Å) lie ~3.6 kcal/mol above the
   global minimum. Product ensembles confirmed the correct connectivities (`outputs/crest_analysis.json`).
3. **TS guesses** — constrained GFN2-xTB optimizations (distance constraints on the forming/breaking bonds)
   from the folded substrate conformer.
4. **DFT** — ORCA 6.1.1, **r²SCAN-3c** (def2-mTZVP + D4 + geometrical counterpoise), **CPCM(toluene)**,
   TightSCF, 8 cores per job: Opt+Freq for all minima, OptTS for the candidate transition states.
5. **Validation** — analytic frequencies (imaginary-mode analysis) and **IRC calculations in both
   directions** for both competing transition states; a 12-point relaxed scan of the closing C4–C20 distance.
6. **Electronic analysis** — r²SCAN-3c AllPop/FMOPop single points: Mayer bond orders, Löwdin charges,
   frontier-orbital populations.
7. **Method check** — ωB97X-D3/def2-TZVPP CPCM(toluene) single points on the r²SCAN-3c geometries.

Thermochemistry: quasi-RRHO at **298.15 K** (the defined comparison boundary, distinct from the 80 °C
preparation temperature). All quantities above are at that boundary.

## Mechanistic findings

**Bicyclic path (stepwise, polar; overall ΔG‡ = 24.07 kcal/mol).**
The gem-difluoroenamine double bond is strongly polarized: Löwdin charge **+0.454 on the CF₂ carbon C2**
and −0.844 on N11; the HOMO is the enamine π system (0.302 at N) and the allyl π* carries the LUMO
density (0.220 at C19). In `ts_first_bond` the allyl internal carbon C19 attacks the electrophilic CF₂
carbon: the forming C2–C19 bond has Mayer order 0.43 (1.93 Å) while the enamine π bond drops from 1.77 to
1.38. The reaction-coordinate imaginary mode is large and clean (**−427 cm⁻¹**), and the IRC connects the
folded substrate (backward) to a 1,4-intermediate (forward). That intermediate is a true minimum
(+18.1 kcal/mol; C2–C19 Mayer 0.75, C4···C20 = 3.34 Å) whose frontier orbitals are localized on C4/C20 —
a preorganized, charge-separated/diradicaloid closure pair. **Ring closure is barrierless**: a relaxed
scan of d(C4–C20) from 1.55 to 2.65 Å rises monotonically toward the intermediate with no maximum, and
the geometry at 1.55 Å matches **bicyclic diastereomer 1** (the lower diastereomer, ΔG = −4.46 kcal/mol).
A shallow saddle found inside the flat intermediate basin (−30.9 cm⁻¹) was shown by IRC + scan **not** to
be the productive closure transition state.

**Imine path (concerted aza-Claisen; overall ΔG‡ = 27.82 kcal/mol).**
`ts_azaclaisen` is a six-membered cyclic [3,3] transition state: N11–C18 breaking (2.05 Å, Mayer 0.40)
while C2–C20 forms (2.23 Å, Mayer 0.35) and the two π bonds shift. Its reaction-coordinate imaginary
mode is −472 cm⁻¹ and the IRC leads to the imine (forward) and the folded substrate (backward).

**Why the bicyclic wins.** The rate-determining step of the bicyclic path is a polar, charge-assisted
addition that exploits (i) the hard electrophilicity of the CF₂-substituted enamine carbon and (ii) full
stabilization of the developing charge separation (benzylic/anion-delocalized) in the stepwise
intermediate. The aza-Claisen must pay for N–C bond homolysis-type reorganization inside a concerted
cyclic saddle and cannot access that stabilization, so it sits 3.75 kcal/mol higher. Strain in the
bicyclic product does not control the rate because the product is reached barrierlessly after the
rate-determining bond formation. Because the imine is the deeper thermodynamic well, extended heating
could erode the kinetic selectivity — the prediction here is strictly for the kinetic competition.

## Key evidence files

| content | path |
|---|---|
| Full parsed analysis (energies, bond orders, charges, scan, IRC) | `outputs/master_analysis.json` |
| Stationary-point energy/Gibbs table | `outputs/energy_table.csv` |
| Final geometries (minima, both TSs, intermediate, IRC endpoints) | `outputs/final_geometries/` |
| Structure/stereoisomer manifest and seeds | `outputs/structure_manifest.json`, `outputs/structures/` |
| CREST conformer analysis | `outputs/crest_analysis.json` |
| Stereochemical assignment of the product reached | `outputs/stereo_check.json` |
| Raw ORCA outputs (stdout, Hessians, geometries) per job | `outputs/execution_jobs/<job_id>/` |
| Structured results (machine-readable) | `report/results.json` |

Example job directories: substrate minimum `outputs/execution_jobs/job_2a82ac6cb98545d28357c9b837910917/`,
`ts_first_bond` optimization `outputs/execution_jobs/job_005f270ef3fe49628cc96c47554080ee/`,
`ts_first_bond` frequencies+IRC `outputs/execution_jobs/job_d00b4fa21e1d4af4b930c93e660bc1a6/`,
`ts_azaclaisen` frequencies+IRC `outputs/execution_jobs/job_57e0b74dc7d449a7b9ca4b2aed2ecf0f/`,
relaxed scan `outputs/execution_jobs/job_783d0e7094d54c45acaab5ff24a61393/`.

## Limitations

1. Barriers rest on r²SCAN-3c/CPCM(toluene); ωB97X-D3/def2-TZVPP single points raise absolute heights by
   ~15 kcal/mol but preserve the ordering (gap 2.51 vs 3.75 kcal/mol). No identity-matched experimental
   rate/yield was supplied for calibration.
2. The intermediate has diradicaloid/charge-separated character (frontier orbitals at C4 and C20) treated
   here by closed-shell DFT only; broken-symmetry or multireference treatment could shift its energy by a
   few kcal/mol without changing the rate-determining step or IRC connectivity.
3. Both transition states carry additional very low-lying soft/negative modes (−28 to −71 cm⁻¹) from flat
   torsions; imaginary modes are excluded from the harmonic free energies, but the exact saddle curvature
   of such flat directions is level-dependent.
4. The imine minimum has a nearly flat H-libration (−3 to −6 cm⁻¹) that flips sign between sibling
   optimizations; energy effect < 0.01 kcal/mol.
5. Continuum solvation only (CPCM, toluene); no explicit solvent molecules.
6. Rate ratios assume equal transmission coefficients and use ΔG‡ values computed at 298.15 K (per the
   comparison boundary) also for the 353 K estimate.
7. Conformers within ~1 kcal/mol of the selected ones were not exhaustively re-refined at DFT level.

## Missing work (possible extensions)

- Broken-symmetry UKS or CASSCF characterization of the intermediate.
- DLPNO-CCSD(T)/def2-TZVPP single points as a third energetic anchor.
- SMD(toluene) or explicit-solvent refinement of the polar intermediate and transition states.
- DFT refinement of every remaining bicyclic stereoisomer and imine E/Z conformer.
- Thermochemistry recomputed at 353.15 K for a direct preparation-temperature comparison.
