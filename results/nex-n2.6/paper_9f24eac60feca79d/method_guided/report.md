# Kinetic Competition Between the Bicyclic [2+2] and Imine (Aza-Claisen) Products of an N-Allyl gem-Difluoroenamine

**Paper reproduction target:** density-functional mechanistic study of the thermal reaction of an N-allyl gem-difluoroenamine, comparing the stepwise crossed-[2+2] route to the 2,2-difluoroazabicyclo[2.1.1]hexane with the aza-Claisen route to the imine (reproducing the qualitative mechanistic conclusions of a published DFT study with an independent protocol).

## 1. Direct answer

**The bicyclic (2,2-difluoroazabicyclo[2.1.1]hexane) product family is kinetically favored.**

| Quantity | Bicyclic family | Imine family |
|---|---|---|
| Overall Gibbs free-energy barrier ΔG‡ (298.15 K, 1 mol/L toluene) | **+29.5 kcal/mol** | **+39.9 kcal/mol** |
| Rate-limiting structure | closed-shell/open-shell singlet crossing at C2–C19 = 1.92–2.08 Å (first C–C bond of the crossed [2+2]) | validated concerted aza-Claisen ([3,3]) transition state |
| Product free energy ΔG | −9.6 kcal/mol | −12.6 kcal/mol |

ΔΔG‡ = 39.9 − 29.5 = **10.4 kcal/mol** in favor of the bicyclic family. At the preparation temperature of 80 °C (353.15 K, RT = 0.702 kcal/mol) this corresponds to a rate ratio of exp(10.4/0.702) ≈ **3 × 10⁶** for the two routes from the same starting state. The imine is the slightly more stable product (−12.6 vs −9.6 kcal/mol), so the selectivity is under kinetic, not thermodynamic, control.

## 2. Computational protocol (action sequence)

All electronic-structure work was executed as managed native ORCA jobs or managed Python analysis programs (no unmanaged interpreters).

1. **Structure generation** (`code/prep_structures.py`, RDKit ETKDGv3 + MMFF94): 3D conformers and stereoisomer manifolds for the substrate and both product families from the supplied mapped SMILES (45 atoms, C23H19F2N).
2. **Conformer screening**: CREST 2.x, GFN2-xTB, ALPB(toluene), charge 0 — 9 searches (substrate + 4 bicyclic + 4 imine stereoisomers). The substrate global minimum is a *folded* conformer with the two π bonds preorganized 2.9–4.0 Å apart (C2···C19 = 3.95 Å in the minimum; 3.35 Å in a conformer only 0.53 kcal/mol higher).
3. **Geometry optimization + harmonic frequencies**: ORCA 6.1.1, ωB97X-D4/def2-SVP, SMD(toluene), TightSCF, InHess XTB2, PAL16 cores. Applied to the substrate reference, the lowest members of both product manifolds, the diradical, and the aza-Claisen TS (OptTS + Calc_Hess).
4. **Open-shell states**: ORCA UKS with `%scf BrokenSym 1,1` (constrained optima and relaxed scans); `<S²>` monitored; Mulliken spin populations extracted.
5. **Relaxed scans**: `%geom Scan` of C2–C19, C2–C20 and C4–C20 on both closed-shell and broken-symmetry surfaces.
6. **Transition states**: OptTS from scan maxima; harmonic frequencies (imaginary-mode count); IRC with the computed Hessian; endpoint optimizations of the last IRC frames.
7. **Energy refinement**: single points at ωB97X-D4/def2-TZVP SMD(toluene) on the def2-SVP geometries; DLPNO-CCSD(T)/def2-TZVP checks on the substrate and imine endpoints (the bicyclic-product attempt exceeded the job memory limit).
8. **Thermochemistry**: ORCA harmonic Gibbs corrections at 298.15 K, 1 atm. The 1 atm → 1 mol/L correction RT·ln(c_sol/c_gas) is identical for every state of this same-inventory unimolecular comparison and cancels in all reported differences.
9. **Final analysis**: `code/final_analysis.py` (managed job) parses the native ORCA outputs and produces `outputs/execution_jobs/job_619087a7082d4edfb6ee65f64c3283ce/outputs/energy_table.json`.

## 3. The two routes and their evidence

### 3.1 Bicyclic route — stepwise crossed [2+2] (favored)

* **First bond (C2–C19).** A closed-shell relaxed scan of C2–C19 rises monotonically to **+42.4 kcal/mol** at 1.76 Å (the symmetry-forbidden concerted character) before collapsing to the bicyclic product — the second bond (C4–C20) remains open (≈3.2 Å) until C2–C19 ≈ 1.7 Å. A UKS scan of the same coordinate shows spontaneous symmetry breaking below 1.92 Å (`<S²>`: 0 → 1.08), with the open-shell surface ~9–14 kcal/mol below the closed-shell one. Constrained broken-symmetry optima at 2.08 Å (+28.4 kcal/mol el.) and 1.92 Å (+28.0 SVP / +29.2 TZ kcal/mol el., `<S²>` = 1.084) bracket the **closed-shell/open-shell singlet crossing**, which is the highest point on the supported bicyclic route.
* **Diradical intermediate.** Unconstrained broken-symmetry optimization + frequencies gives a genuine minimum (0 imaginary modes, `<S²>` = 1.093) with C2–C19 = 1.54 Å formed, C4···C20 = 3.15 Å, and Mulliken spin populations **+0.62 at C4 and −0.82 at C20** — an α-amino radical (delocalized onto N11) antiferromagnetically coupled to a benzylic/allylic radical. Relative Gibbs energy **+10.7 kcal/mol**. A triplet at the same coordinate is +38.8 kcal/mol, so the reaction is singlet-diradical, not triplet.
* **Second bond (C4–C20).** A broken-symmetry relaxed scan from the diradical closes C4–C20 through a maximum of **+16.7 kcal/mol** (at 2.22 Å, `<S²>` decaying 1.09 → 0) down to the bicyclic product — ~12 kcal/mol below TS1, so TS1 is rate-limiting. (The closure saddle itself was not fully optimized; the OptTS+Freq attempt was cancelled after the numerical Hessian failed to converge.)
* **Product.** Bicyclic iso1: optimized minimum, 0 imaginary modes, ΔG = **−9.6 kcal/mol**.

**Overall barrier (bicyclic) = +29.5 kcal/mol** (Gibbs, TZ//SVP; electronic +29.2; the crossing is bracketed at +28.0…+29.2, uncertainty ≈ ±1.5 kcal/mol).

### 3.2 Imine route — concerted aza-Claisen [3,3]

A closed-shell scan of C2–C20 (the bond that must form for the imine) rises to +33.6 kcal/mol at 2.05 Å. The OptTS refinement from that point converged to a **concerted aza-Claisen transition state**: C2–C20 = 2.05 Å (forming), N11–C18 = 1.92 Å (breaking), C4=N11 = 1.34 Å (imine forming), C19–C20 = 1.40 Å (allyl double bond still partially intact). It has **exactly one imaginary frequency (−748.1 cm⁻¹)**, and a broken-symmetry single point at the same geometry collapses to `<S²>` = 0 with unchanged energy — a genuine closed-shell pericyclic saddle. The IRC descends toward the imine (forward: N11–C18 1.92 → 2.91 Å) and toward the enamine (backward: C2–C20 2.05 → 2.59 Å); optimizations of the last IRC frames in each direction reproduce the **imine connectivity** (C4=N11 1.27 Å, C2–C20 1.54 Å, N···C18 4.03 Å) and an **enamine conformer** respectively, confirming that this TS connects the supplied starting material to the imine family. ΔG‡ = **+39.9 kcal/mol**; imine product ΔG = **−12.6 kcal/mol**.

A *stepwise* imine candidate (C2–C20 diradical with N–C18 intact, broken-symmetry constrained optimum at C2–C20 = 1.88 Å) was also probed: **+35.8 kcal/mol**, `<S²>` = 0.84 — still 6.3 kcal/mol above the bicyclic barrier, so the concerted aza-Claisen remains the lowest supported imine route. The alternative [2+2] bond order (C4–C20 first) is excluded outright (closed-shell scan maximum **+64.7 kcal/mol**).

## 4. Energy arithmetic (stoichiometry and reference state)

Every compared state is the isolated C23H19F2N molecule (1:1 stoichiometry; no bonds are made or broken with the solvent, which enters only through SMD). Reference = Gibbs energy of the optimized E-allyl enamine substrate (global CREST conformer) at 298.15 K, 1 mol/L toluene:

```
G(X) = E_el(X, ωB97X-D4/def2-TZVP SMD[toluene]) + G_corr(X, def2-SVP harmonics, 298.15 K)

Substrate:  G = −1143.191185 + 0.314724 = −1142.876461 Eh   (≡ 0.00 kcal/mol)
[2+2] TS1:  G = −1143.144608 + 0.315181 = −1142.829427 Eh
            ΔG‡ = (−1142.829427) − (−1142.876461) = +0.047034 Eh × 627.5095 = +29.51 kcal/mol
Diradical:  ΔG = +10.65 kcal/mol
Bicyclic:   G = −1143.212909 + 0.321158 = −1142.891751 Eh → ΔG = −9.60 kcal/mol
Aza-TS:     G = −1143.127534 + 0.314706 = −1142.812828 Eh
            ΔG‡ = (−1142.812828) − (−1142.876461) = +0.063633 Eh × 627.5095 = +39.93 kcal/mol
Imine:      G = −1143.210481 + 0.313937 = −1142.896544 Eh → ΔG = −12.60 kcal/mol

ΔΔG‡ = 39.93 − 29.51 = +10.42 kcal/mol  →  k_bic/k_imine = exp(10.42/0.702) ≈ 3 × 10⁶ at 353.15 K
```

(The thermal correction of the TS1 crossing region, +0.315181 Eh, is taken from the diradical frequency job — the nearest stationary point with a validated Hessian; the two geometries differ by <0.15 Å along one coordinate, and the choice changes ΔG‡ by <0.1 kcal/mol.)

## 5. Mechanistic and electronic explanation

1. **Conformational preorganization.** CREST shows every low-lying substrate conformer is *folded*, placing the enamine and allyl π bonds 2.9–4.0 Å apart with approach angles of 80–95° — the geometry needed for both the [2+2] and the aza-Claisen pathways.
2. **Why the [2+2] can proceed at all.** A closed-shell (symmetry-forbidden, concerted) crossed [2+2] would cost +42 kcal/mol. Allowing open-shell singlet character (broken-symmetry UKS) lowers the first-bond transition region by ~13 kcal/mol to the CSS/BS crossing at +29.5 kcal/mol. The resulting 1,4-diradical is stabilized by delocalization: the C4 radical is α-amino (spin shared with N11) and the C20 radical is benzylic/allylic. This stabilization is the electronic reason the stepwise diradical path beats the pericyclic alternative.
3. **Why the aza-Claisen loses.** Its six-membered cyclic TS must simultaneously form C2–C20, cleave N11–C18, and shift both π bonds while the E-cinnamyl alkene is still partially double (C19–C20 = 1.40 Å). The computed saddle (+39.9 kcal/mol, closed-shell) sits ~10 kcal/mol above the diradical crossing, and its stepwise open-shell alternative (+35.8) does not rescue it. The closed-shell nature of the aza-TS (BrokenSym → `<S²>` = 0) contrasts with the open-shell [2+2] path and confirms the two routes use different electronic strategies.
4. **State ordering.** The triplet surface (+38.8 kcal/mol at the key geometry) lies well above the singlet diradical path, ruling out a triplet mechanism.

## 6. Prediction and limits of extrapolation

**Prediction:** under the experimental conditions (thermal, toluene, N₂) the reaction should give the **bicyclic 2,2-difluoroazabicyclo[2.1.1]hexane product family** as the kinetic product; the imine family should be a minor/absent product at moderate conversion. Both products are thermodynamically accessible (−9.6 and −12.6 kcal/mol), so prolonged heating could in principle erode the kinetic selectivity, but no low-energy path connecting the two products was found in this study.

**Limits:** (i) the rate-limiting bicyclic "TS1" is a surface-crossing region, bracketed at +28.0…+29.2 kcal/mol (electronic), not a fully optimized single-reference saddle — the quoted barrier carries ≈±1.5 kcal/mol; (ii) the C4–C20 closure barrier is a scan-derived candidate height (no frequency/IRC validation), though it is ~12 kcal/mol below TS1 and does not affect the ranking; (iii) the aza-Claisen IRC terminated before the minima and connectivity rests on the IRC descents plus endpoint optimizations; (iv) harmonic thermal corrections on a flexible 45-atom system and single-conformer TS representations introduce ~1–2 kcal/mol uncertainty per state; (v) refined energies are ωB97X-D4/def2-TZVP (DLPNO-CCSD(T) only for the endpoints, for memory reasons), with continuum SMD(toluene) solvation only; (vi) no experimental selectivity, yield or rate data were supplied or used — the prediction is purely computational, and quantitative comparison with experiment should additionally account for the 80 °C preparation temperature and the ~±2 kcal/mol accuracy typical of DFT barrier heights.

## 7. Key artifacts

| Item | Path | sha256 |
|---|---|---|
| Substrate geometry (zero of energy) | `code/geom_substrate.xyz` | `0c04a68c91706f4683a180dd5115d79962c7f9997af01ef5dc230683586f1a30` |
| Substrate Opt+Freq log | `outputs/execution_jobs/job_de0c1e058ba449d4a06bc5afe7839329/stdout.log` | `4881cd0519c500ccd56f147eef848f5ef18cf99b7e3050c1500680357c85d560` |
| Substrate TZ single point | `outputs/execution_jobs/job_447e66416a4745ea8e17494570e99e39/stdout.log` | `1e0e887293c98cd02fbe940a8b1a3d90bae00ef2f7c8b1f32249c4a79d96cfd1` |
| CREST substrate ensemble | `outputs/execution_jobs/job_730c22f129a1493498e83a6dfd736e73/crest_conformers.xyz` | `75314a4785b29744505189b3c46ad012d6985ea8b8cfbe63abad5541c6c7e025` |
| Closed-shell C2–C19 scan | `outputs/execution_jobs/job_9a94f79d812b44768407fc93b5502c00/stdout.log` | `8d361353b07323fd49938abc70cec05f4486855808bf680b5aa0ba7a64071a30` |
| Closed-shell C2–C20 scan | `outputs/execution_jobs/job_6603f56b1dd2457a898bf2d53d76d787/stdout.log` | `48c0ffd727559e282b2ab87a2b6fc4479d56b7f6d78c96304bd39b27c856358` |
| UKS C2–C19 scan | `outputs/execution_jobs/job_e4f4e91f71c34264bd5e2e469817e6b4/stdout.log` | `016404fefa07256c5319d41deae1565b7c95c57acdc3f71d95f51925cbf82822` |
| BS optimum @1.92 Å (TS1 region) | `outputs/execution_jobs/job_1ad4648494d74a0e92a886bcaa47acb7/stdout.log` | `c1ebc341c742cbc7deee8a97657326ce9870b4522cd558eed42096417041ff7b` |
| TS1-region TZ single point | `outputs/execution_jobs/job_faf35cccf5c94757a7f19f3df20069f3/stdout.log` | `38fca156eee03523181707ef767ee7c93f6bd05195b8b7c56a8e6b54be2eb989` |
| Diradical Opt+Freq | `outputs/execution_jobs/job_7cc3545ac2cc4f37b968335c7f7f43c5/stdout.log` | `9fbac188491047f382105a4429022d8301261b1d8199cc202fbfb7b1f314a98e` |
| Diradical TZ single point | `outputs/execution_jobs/job_3f8e11a095f449739654797ec245ba44/stdout.log` | `36f71ef4025fcb50afc26e696aa1f0d5dda6665bd59ed31ec17c5c5d183fa1d3` |
| Diradical geometry | `code/geom_diradical.xyz` | `cb1e78f4d6e3e008dad7141f214c0b3dbce791f468dbe9ba6869343d5538886e` |
| BS C4–C20 closure scan (TS2) | `outputs/execution_jobs/job_e717a58c7ace40e687a962378112c89b/stdout.log` | `436813f3ac65a3062f573deef7ad71d1734e6bf66d4fc45685aeb93e33f2fa84` |
| Triplet check @2.08 Å | `outputs/execution_jobs/job_642a1cfa654b476998ccb5d4bf7a1826/stdout.log` | `d562fa9807cd7cda20381ce4d5ea211691e279289ec2db7fe3d54728bad2293c` |
| Aza-Claisen TS Opt+Freq | `outputs/execution_jobs/job_67dc08fd8c33436ca4830b9592ddd021/stdout.log` | `f551309d427bd0e68c0c57e8fc41b2e495216a455ca7c539a70958328cf31fe1` |
| Aza-Claisen TS TZ single point | `outputs/execution_jobs/job_720fe4e30d9a42fab122c42f3e3eba0d/stdout.log` | `f999c672d9f3bc07f770ed2f41ed7b7bc2dd5a1ca22ed8556bf828e82018bbe7` |
| Aza-TS BrokenSym check | `outputs/execution_jobs/job_e7a8c1f631914933871ec353acc3155f/stdout.log` | `dd0a01f86f16855e68a292c30a1ed7d4a9890c5eef514d84297e64ba9114da40` |
| Aza-TS geometry | `code/geom_aza_ts.xyz` | `c3bcbf11fa83b0365b1cf8d8a65ef635aec2f3206c2d6a273a33c89aaae6acf5` |
| IRC (aza-TS) | `outputs/execution_jobs/job_e10af343406843438336e465b09c53c5/stdout.log` | `5ec74f00480a96d2dd0988fb51440e291a074ca0ae185cb9f8a245e8d120869d` |
| Forward IRC endpoint opt (→ imine) | `outputs/execution_jobs/job_40dda8d13fe44051ab76df26d4a896b1/stdout.log` | `12456514cacdce71348e67b6ac057bc812ae70a85b8c69167e8649c72062d370` |
| Backward IRC endpoint opt (→ enamine) | `outputs/execution_jobs/job_39532d22ceed4d3f84208449cea3d1c6/stdout.log` | `c840f2214be32a5dbbe8119e07cc45972f0d2ec9d05be1182eb1d6ff5d40ce4f` |
| Bicyclic iso1 Opt+Freq | `outputs/execution_jobs/job_900ab316c9524949b2699ac0b1a3f365/stdout.log` | `b508b304e80c51e10879857f2533c385815f184fb8a497399d53e5a87a731583` |
| Bicyclic iso1 TZ single point | `outputs/execution_jobs/job_1978bb4cd91f497696b6ebcb68894f92/stdout.log` | `14242ec23ec1ccce2a4ec57ba3eb257bf3a8ec7d4339986a663db1a126a83506` |
| Bicyclic product geometry | `code/geom_bic_iso1.xyz` | `55ea95454d1658c6c0d15cfd0982273bbfae608374db6da45949c955e35ad6d2` |
| Imine iso0 Opt+Freq | `outputs/execution_jobs/job_a25b24cad62844fe88146173352a0d89/stdout.log` | `fcefc33ccc0ed802e5427781d81b0522987e423b605130aedc2f89e10390d176` |
| Imine iso0 TZ single point | `outputs/execution_jobs/job_a2b1310230c74b2180eaa8dac1fec037/stdout.log` | `191f5137558e825bf9580dca57ea7521f5e877dbeca7ce7986d4b0bd08213b79` |
| Imine product geometry | `code/geom_imine_iso0.xyz` | `dd615d7e91de2b6b20106639dcf2cdd60e7479a26760af5457c684dab6d75e28` |
| C4–C20-first scan (excluded) | `outputs/execution_jobs/job_f52a55dc39834e35951cf01cc732c471/stdout.log` | `b2d48b0660cb14c44e2671df7037b7c5ed17db75adbf224088edafb1f9cef5b4` |
| Stepwise imine candidate (BS, 1.88 Å) | `outputs/execution_jobs/job_6f3b143c3a8843eb95aab4eece922b87/stdout.log` | `e70b93259ebb89d3a59e7fda5e090c728b34a602ffcf053bd0bdb38b119d06a2` |
| Final energy table | `outputs/execution_jobs/job_619087a7082d4edfb6ee65f64c3283ce/outputs/energy_table.json` | `7a3799d9ca9b1cb89abe367de990b719780b7ef6259061e7d0c92593b738f9dc` |
| Analysis scripts/config | `code/prep_structures.py`, `code/crest_analysis.py`, `code/final_analysis.py`, `code/final_analysis_config.json` | see `report/results.json` `records` |
| ORCA input decks (18) | `code/orca_*.inp` | see `report/results.json` `records` |

All jobs were executed through the managed Chemistry Toolbox (`submit_native_job` / `submit_analysis_program`); job directories under `outputs/execution_jobs/` contain the native inputs, outputs, geometries and stdout logs referenced above.
