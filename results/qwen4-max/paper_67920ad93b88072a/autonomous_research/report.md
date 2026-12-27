# Mechanism of the BF3·OEt2-Catalyzed Reaction of N-Phenylbenzamidine with Benzil to a Tetraphenyl Imidazolone

## Direct answer

N-Phenylbenzamidine (C13H12N2) and benzil (C14H10O2) condense, under BF3·OEt2 Lewis-acid catalysis in toluene at 115 °C (388.15 K bath), to the observed **1,2,4,5-tetraphenyl-1H-imidazol-5(4H)-one** (SMILES `O=C1N(c2ccccc2)C(c2ccccc2)=NC1(c2ccccc2)c2ccccc2`, C27H20N2O) **plus one water** (H2O). The supported connected pathway is:

1. **BF3 activation** — BF3 binds the benzil carbonyl oxygen (ΔE = −21.69 kcal/mol) or, more strongly, the amidine **imine** nitrogen (ΔE = −38.58 kcal/mol).
2. **C–N addition (hemiaminal)** — the amidine **imine N** attacks benzil C2, giving the open hemiaminal `intA_im_Z_BF3O2` (Nim–C2 = 1.496 Å, BF3 on O2). Relaxed-scan barrier ≈ **20.97 kcal/mol (free)** / **26.42 kcal/mol (BF3)** above the separated reactant complex.
3. **Ring closure** — the aniline N attacks benzil C1 to form the five-membered ring (Nim–Cam–Nan–C1–C2). This ring is **not a stable minimum** at GFN2-xTB; it exists only under bond restraint (constrained ΔE = **+63.07 kcal/mol** vs amidine+benzil+BF3).
4. **1,2-Phenyl migration + dehydration** — a phenyl migrates from benzil C1 to C2 while C1–O1 leaves as water. This is **required by the product connectivity** (product C4 bears 2 Ph, carbonyl C5 bears 0 Ph; benzil C1/C2 each start with 1 Ph). The constrained ring+migration region reaches ΔE = **+80.27 kcal/mol** vs the reference — the **highest characterized region**.
5. **Aromatization / product release** — loss of water gives the conjugated imidazolone; the product endpoint is strongly stabilized.

**Balanced endpoint stabilization (common reference = separated amidine_Z + benzil, ALPB toluene):**
- ΔE = **−50.20 kcal/mol**
- ΔG°(298.15 K, xtb RRHO) = **−45.71 kcal/mol**
- ΔG°(388.15 K, GoodVibes quasi-harmonic, 1 M solution) = **−44.51 kcal/mol**

**Highest relative-energy region:** the ring-closure / phenyl-migration / dehydration region (constrained ΔE up to **+80.27 kcal/mol** vs separated amidine+benzil+BF3), **distinct** from the local C–N addition barrier (~21–26 kcal/mol). This identifies the highest-energy region on a stated common reference; it does **not** establish a rate-determining step or rate law.

**Nitrogen-site preference (with and without BF3):** the **imine N** is preferred. BF3 binds imine-N **54.25 kcal/mol** more strongly than aniline-N; imine-N→C2 addition gives a bonded hemiaminal, whereas aniline-N→C1 addition is monotonic uphill (~28 kcal/mol) and unbonded. The aniline-N lone pair is delocalized into its phenyl ring (less basic/nucleophilic).

**Connectivity preference:** the observed product is **1.0 kcal/mol (ΔE)** / **1.2 kcal/mol (ΔG298)** below the alternative-connectivity isomer `O=C1N=C(Ph)N(Ph)C1(Ph)Ph` (no phenyl migration). The preference is modest thermodynamically; the observed connectivity is enforced by the 1,2-phenyl-migration pathway (kinetic control inferred).

**Role of boron / catalyst controls (molecular evidence):**
- BF3 is a **Lewis-acid catalyst**. BF3–DMAP binding (ΔE = **−43.56 kcal/mol**) is stronger than BF3–substrate binding, so **DMAP sequesters BF3** → yield drops to 30% (vs 64% standard).
- **BHT** (radical trap, 2 eq) gives 62% ≈ standard 64% → **non-radical (polar/ionic) mechanism**.
- **4 Å sieves** give 70% > standard → removal of the **water coproduct** drives dehydration.
- **No BF3** → only starting material recovered (uncatalyzed addition/ring closure inaccessible).

---

## Action sequence, backend, method, temperature, parameters

All science was run as observable managed MCP jobs (native `submit_native_job`, predefined `execute_action`, and `submit_analysis_program` in the `core` runtime). No unmanaged shell science.

| Stage | Action / tool | Backend / software | Method & key parameters | Temperature |
|---|---|---|---|---|
| Structure generation | RDKit/MMFF94 (analysis) | core runtime | atom-mapped reactants/intermediates/products | — |
| Geometry optimization | `submit_native_job` xtb `--opt tight` | xtb 6.7.1 | GFN2-xTB, charge 0, uhf 0, `--etemp 300`, `--alpb toluene` | electronic 300 K |
| Frequencies / thermo | `submit_native_job` xtb `--hess` | xtb 6.7.1 | GFN2-xTB ALPB toluene; RRHO | 298.15 K (gas 1 atm + ALPB gsolv 1M) |
| TS search / IRC | `execute_action` locate_transition_state / trace_intrinsic_reaction_coordinate | pysisyphus | rsprfo; IRC dvv | gas + ALPB SP at fixed TS geom |
| Relaxed N–C scans | `submit_native_job` xtb `$constrain`+`$scan` | xtb 6.7.1 | harmonic distance constraint k=0.5 Eh/bohr², ALPB toluene | electronic 300 K |
| Constrained ring / Ph-shift | `submit_native_job` xtb `$constrain` `--opt tight` | xtb 6.7.1 | k=1.0 Eh/bohr²; N–C 1.50 Å, C1–Ph1 1.90 Å | electronic 300 K |
| 388 K thermochemistry | `execute_action` derive_thermochemistry | GoodVibes 4.3.0 | quasi-harmonic Grimme entropy / Head-Gordon enthalpy, cutoff 100 cm⁻¹, `solution_1mol_l`, vscal=zpe=1.0, symm off, imag retain | **388.15 K** |
| Consolidation / analysis | `submit_analysis_program` | core (numpy) | ledger, energy_profile, scans_thermo, ringclosed_analysis, mechanism_final | — |

**Standard-state conventions:** 298.15 K values use xtb native RRHO (gas-phase 1 atm thermal correction) plus the ALPB gsolv [1M gas/solution] free-energy shift (~1.386 kcal/mol, included in E and G). 388.15 K values use GoodVibes quasi-harmonic with a 1 mol/L solution standard state. The **bath temperature (388.15 K) is used as the thermal-correction temperature only for the 388 K refinement**; it is not automatically the thermal-correction temperature for the 298 K RRHO values. Unit conversion: **1 Eh = 627.5094740631 kcal/mol**.

**Note on failed routes (recorded for reproducibility):** the predefined pysisyphus `scan_reaction_coordinates` Action failed (ZeroStepLength / non-convergence at `thresh=never`), so native xtb `$constrain`+`$scan` was used. GoodVibes `scan_thermochemistry_temperature` rejected the xtb `g98.out` "molden fake" files (no `finished run on` marker); `derive_thermochemistry` with xtb `stdout.log` + matching `structure.xyz` succeeded.

---

## Intermediate tool results (key numbers)

### Common-reference profile (ALPB toluene electronic energies, Eh)
- ref_amidine_Z = −39.785635; ref_benzil = −43.170339; BF3 = −15.575618
- product = −77.962962; product_alt = −77.961374; H2O = −5.073008
- intA_im_Z_BF3O2 = −98.566609 (open hemiaminal, n_imag = 0)
- add_im_Z = −55.422732; add_an_Z = −55.336276; add_benzil_O1 = −58.780528
- BF3_DMAP = −41.579918; BF3_OEt2 = −33.340373

### IRC of tsA_im_Z_free (job_72a004d2…)
- gas imag = −2011.08 cm⁻¹; ALPB imag (fixed geom) = −2015.93 cm⁻¹
- 71 images; E_max = −82.778257, E_first = −82.917767, E_last = −82.922965 Eh
- **Both endpoints are separated reactant complexes**: Nim_C1 ≈ 4.87 Å, Nim_C2 ≈ 4.77 Å (no N–C bond at TS or endpoints) → tsA_im_Z_free is an **amidine isomerization/H-rotation mode**, NOT the C–N addition TS.

### Relaxed N–C scans (barrier = max unbiased E − start, kcal/mol)
| scan | barrier | final Nim/Nan–C | ring closed? |
|---|---|---|---|
| imine-N→C2 free | 20.97 | Nim_C2 = 1.563 Å | no (hemiaminal) |
| imine-N→C2 BF3 | 26.42 | Nim_C2 = 1.501 Å | no (hemiaminal) |
| aniline-N→C1 free | 28.25 | Nan_C1 = 1.522 Å | no |
| aniline-N→C1 BF3 | 27.79 | Nan_C1 = 1.526 Å | no |
| ring closure Nan–C1 BF3 | 67.1 (monotonic) | Nan_C1 = 1.573 Å, Nim_C2 broke to 3.04 Å | no |

### Constrained ring / phenyl-migration regions
- Ring-closed (both N–C restrained 1.50 Å): E = −98.431077 Eh; Nim_C2 = 1.500 Å, Nan_C1 = 1.514 Å → **ring_closed_imFirst = True**; ΔE = +63.07 kcal/mol vs am+bz+BF3, +85.05 vs intA.
- Ring + Ph-shift (C1–Ph1 restrained 1.90 Å): E = −98.403676 Eh; ΔE = +80.27 kcal/mol vs am+bz+BF3. C1–Ph1 stayed 1.536 Å (migration did not complete under restraint).
- These constrained total energies **include the harmonic bias** → upper bounds on the unbiased energy; **not verified first-order saddles**.

### 388.15 K GoodVibes quasi-harmonic Gibbs energies (Eh)
- amidine_Z = −39.624927; benzil = −43.031212; product = −77.654064; H2O = −5.073010; BF3 = −15.593753; intA_im_Z_BF3O2 = −98.230191
- Balanced ΔG388 = −44.51 kcal/mol; intA +12.36 kcal/mol vs am+bz+BF3; product+H2O+BF3 −44.51 kcal/mol.

---

## Stoichiometric expression and arithmetic for reaction energies

**Balanced equation (atom inventory C27H22N2O2 both sides):**

```
C13H12N2 (N-phenylbenzamidine) + C14H10O2 (benzil)
        -> C27H20N2O (tetraphenyl-imidazolone) + H2O
C: 13 + 14 = 27 = 27 + 0
H: 12 + 10 = 22 = 20 + 2
N: 2 = 2
O: 2 = 1 + 1
```

**Electronic reaction energy (ALPB toluene, Eh → kcal/mol):**
```
ΔE = [E(product) + E(H2O)] − [E(amidine_Z) + E(benzil)]
   = [(−77.962962) + (−5.073008)] − [(−39.785635) + (−43.170339)]
   = (−83.035970) − (−82.955974)
   = −0.079996 Eh × 627.5094740631 = −50.20 kcal/mol
```

**298.15 K RRHO free energy:**
```
ΔG298 = [G(product) + G(H2O)] − [G(amidine_Z) + G(benzil)]
      = [(−77.630326) + (−5.070642)] − [(−39.611449) + (−43.016669)]
      = −0.072850 Eh × 627.5094740631 = −45.71 kcal/mol
```

**388.15 K quasi-harmonic (1 M) free energy:**
```
ΔG388 = [(−77.654064) + (−5.073010)] − [(−39.624927) + (−43.031212)]
      = −0.070935 Eh × 627.5094740631 = −44.51 kcal/mol
```

**Observed vs alternative connectivity:**
```
ΔE(obs − alt) = E(product) − E(product_alt)
             = (−77.962962) − (−77.961374) = −0.001589 Eh = −1.0 kcal/mol
```

**BF3 binding / sequestration (ΔE, kcal/mol):**
```
BF3 + benzil -> add_benzil_O1:  −58.780528 − (−43.170339 − 15.575618) = −0.034571 Eh = −21.69
BF3 + amidine -> add_im_Z:      −55.422732 − (−39.785635 − 15.575618) = −0.061479 Eh = −38.58
BF3 + DMAP -> BF3_DMAP:         −41.579918 − (−15.575618 − 25.934880) = −0.069420 Eh = −43.56
BF3 + Et2O -> BF3_OEt2:         −33.340373 − (−15.575618 − 17.727372) = −0.037383 Eh = −23.46
imine vs aniline BF3 adduct:    −55.422732 − (−55.336276) = −0.086455 Eh = −54.25
```

---

## Output paths (workspace-relative)

- `report/results.json` — structured submission (this schema)
- `report/report.md` — this report
- `outputs/execution_jobs/job_a22a2cdcbaf94619b40830e64f84d3f7/outputs/energy_profile.json` — common-reference 298 K profile + balanced reaction
- `outputs/execution_jobs/job_dc1a6f4bd1b04712b4894b89c8f2325a/outputs/scans_thermo.json` — relaxed scans + 388 K thermo
- `outputs/execution_jobs/job_5253cafdc625436f999a46d4d3df56bc/outputs/mechanism_final.json` — mechanistic synthesis
- `outputs/execution_jobs/job_b7cbb976871f472ab37200cd1af82cab/outputs/ringclosed_analysis.json` — constrained ring geometry
- `outputs/execution_jobs/job_72a004d2c6924450bde567f275fef080/outputs/irc_analysis.json` — IRC of tsA_im_Z_free
- `outputs/execution_jobs/job_0c11ea80996d40c29f56951cf30e6666/outputs/connectivity.json` — atom-mapped connectivity
- `outputs/execution_jobs/job_f5d92d5fab3548e191f010509f83b84c/outputs/ledger.json` — ALPB hess ledger
- `outputs/execution_jobs/job_3cfaf6713f554c708482b4f3abedd2e9/outputs/ledger.json` — ALPB opt ledger
- GoodVibes 388 K results: `outputs/execution_results/41a37ac3….json` (amidine), `7ffbaf7e….json` (product), `c0b833ce….json` (BF3), etc.
- Analysis programs: `code/energy_profile.py`, `code/analyze_scans_thermo.py`, `code/mechanism_final.py`, `code/analyze_ringclosed.py`, `code/ledger.py`

## Scope and uncertainty

GFN2-xTB/ALPB(toluene) is semiempirical; absolute barriers and the high constrained ring-closure/migration energies are approximate. **No verified first-order saddle** (single imaginary frequency + IRC connecting the correct intermediates) was obtained for C–N addition, ring closure, or phenyl migration; the reported barriers are relaxed-scan estimates and the ring/migration regions are constrained-optimization upper bounds. The ring-closed intermediate is not a stable minimum at this level. The atom-mapping requirement for 1,2-phenyl migration (product C4(Ph)2 / C5(Ph)0) is robust. The highest-region identification does not establish a rate-determining step or rate law. The modest observed-vs-alt energy gap (~1 kcal/mol) suggests kinetic rather than thermodynamic control of connectivity.