# Local N- vs O-Coupling Selectivity in the Quinoxalinone + Diazo Ester Blue-Light System (case_13)

## 1. Direct answer

**The N-connected product P_N (C–N bond between the quinoxalinone lactam nitrogen and the diazo-derived carbon) is the locally favored product.** On the common triplet radical-pair precursor model prescribed in `computational_route.md`, the free-energy barriers are

| quantity | value |
|---|---|
| ΔG‡_N = G(TS_N) − G(precursor) | **+20.99 kcal/mol** |
| ΔG‡_O = G(TS_O) − G(precursor) | **+29.10 kcal/mol** |
| **ΔΔG‡ = ΔG‡_O − ΔG‡_N** | **+8.11 kcal/mol** |

The subtraction order is defined as **ΔG‡_O − ΔG‡_N** (O-channel barrier minus N-channel barrier). The positive value (+8.11 kcal/mol, corresponding to a ~10⁶ : 1 rate ratio at 298 K if all else is equal) means the O channel is the higher barrier: **N-coupling wins the local competition and P_N is the predicted local product.** The result is robust to the reference choice (electronic-only barriers: 21.23 vs 30.04 kcal/mol, ΔΔE‡ = +8.81 kcal/mol; separated-fragment reference: 31.55 vs 39.66 kcal/mol — the *difference* is reference-independent because both channels share the same precursor).

## 2. Model, active species and proton placement

Following `computational_route.md`, the local model is the **triplet radical pair** produced by loss of N₂ from methyl 2-diazo-2-phenylacetate (B) followed by transfer of the quinoxalinone N–H hydrogen to the diazo carbon (the transferred H stays on the carbon fragment in both channels — the two channels therefore differ *only* in which atom of the quinoxalinone radical couples to the carbon radical):

- **QA·** — quinoxalin-2(1H)-one aminyl radical, C₈H₅N₂O·. Built by deleting the N11–H hydrogen from optimized A. The spin is delocalized (Mulliken spin populations at PBE0-D3BJ/def2-SVP/SMD: O1 0.37, C7 0.33, N11 0.32, C9 0.25, C5 0.24, C3 0.19), so "N-centered" is only a nominal label — both N11 and O1 carry substantial spin, which is what makes the N/O competition meaningful.
- **CB·** — methyl 2-phenyl-2-(methoxycarbonyl)methyl radical, C₉H₉O₂·, built by deleting one α-H from methyl 2-phenylacetate.
- **Precursor** — the two radicals as a bound contact complex, N11···C5 = 3.151 Å, charge 0, **multiplicity 3**, 0 imaginary modes. This single structure is the common reference for both channels.

Stoichiometry of the local event (identical for both channels):

```
A (C8H6N2O) + B (C9H8N2O2) → [N2 loss + N–H→C H transfer] →
triplet radical pair QA·(C8H5N2O) + CB·(C9H9O2)  →  P_N or P_O (C17H14N2O3)
```

Mass balance holds: C8H6N2O + C9H8N2O2 = C17H14N4O3; minus N2 = C17H14N2O3 = P_N/P_O. The optimized contact complex contains all atoms of the radical pair (C17H14N2O3, charge 0, mult 3, ⟨S²⟩ = 2.095).

All structures were taken from `data/molecules.json` (A = `O=c1cnc2ccccc2[nH]1`, B = `COC(=O)C(=[N+]=[N-])c1ccccc1`, P_N = `COC(=O)C(c1ccccc1)n1c(=O)cnc2ccccc21`, P_O = `COC(=O)C(c1ccccc1)Oc1cnc2ccccc2n1`); the embedded product geometries reproduce the supplied canonical SMILES exactly.

## 3. Action sequence, software and parameters

| # | Step | Software | Settings |
|---|---|---|---|
| 1 | Structure generation: 69 radical-pair orientations (fibonacci directions × rotations × 3 CB conformers, hard-overlap filter) + product conformers | Python/RDKit 2025.09.5 (ETKDG + MMFF) via managed analysis job | — |
| 2 | xTB screening of all pairs + products | xtb 6.7.1, GFN2-xTB, ALPB(CH₂Cl₂), UHF=2 | locates bonded adducts (N–C 1.452 Å, O–C 1.420 Å) and TS regions |
| 3 | Relaxed scans of the forming bonds | ORCA 6.1.1, PBE0-D3BJ/def2-SVP, SMD(CH₂Cl₂), mult 3 | N–C: 1.40→4.00 Å, 24 pts; O–C: 1.35→4.00 Å, 24 pts |
| 4 | Stationary-point opt + freq (precursor, TS_N, TS_O, both triplet adducts, both singlet products, both radical fragments) | ORCA 6.1.1, PBE0-D3BJ/def2-SVP, SMD(CH₂Cl₂) | OptTS for the saddles; `!Freq` everywhere; `%pal nprocs 8`, `%maxcore 2000` |
| 5 | Refined single points | ORCA 6.1.1, PBE0-D3BJ/def2-TZVPP, RIJCOSX, TightSCF, SMD(CH₂Cl₂) | at the def2-SVP geometries |
| 6 | Thermochemistry assembly (managed analysis job) | Python (regex parse of 18 ORCA logs) | G = E_TZVPP + Gcorr_SVP |

**Temperature: 298.15 K; standard state: 1 atm; solvent: SMD(CH₂Cl₂) (dichloromethane, the experimental solvent).**

Composite Gibbs free energy (route §6):

```
G(X) = E_PBE0-D3BJ/def2-TZVPP,SMD(X) + [ G_PBE0-D3BJ/def2-SVP,SMD(X) − E_PBE0-D3BJ/def2-SVP,SMD(X) ]
```

i.e. the TZVPP electronic energy plus the def2-SVP thermal correction evaluated at the same geometry.

## 4. Intermediate results

All Gibbs energies below use the convention above (Eh). Full table: `outputs/thermo_table.csv`, `outputs/thermo_summary.json`.

| species (state) | E_SVP (Eh) | Gcorr (Eh) | E_TZVPP (Eh) | **G (Eh)** | n_imag | key geometry |
|---|---|---|---|---|---|---|
| precursor (mult 3) | −989.56940 | +0.23154 | −990.64539 | **−990.41385** | 0 | N11···C5 = 3.151 Å |
| TS_N (mult 3) | −989.53927 | +0.23116 | −990.61156 | **−990.38040** | 1 (−689.79i cm⁻¹) | N11–C5 = 1.927 Å |
| TS_O (mult 3) | −989.52234 | +0.23004 | −990.59751 | **−990.36748** | 1 (−963.45i cm⁻¹) | O1–C5 = 1.797 Å |
| adduct_N (mult 3) | −989.57800 | +0.23366 | −990.64766 | −990.41400 | 0 | N11–C5 = 1.443 Å; B(C2=O1) = 1.83 |
| adduct_O (mult 3) | −989.55352 | +0.23106 | −990.62608 | −990.39502 | 0 | O1–C5 = 1.426 Å; B(C2–O1) = 1.12 |
| prod_P_N (mult 1) | −989.67176 | +0.23915 | −990.74011 | −990.50096 | 0 | C5–N12 = 1.452 Å |
| prod_P_O (mult 1) | −989.65616 | +0.23767 | −990.72798 | −990.49031 | 0 | C5–O12 = 1.414 Å |
| frag_QA + frag_CB (mult 2+2) | — | — | — | −990.43068 | — | separated reference |

**Transition-state validation.** TS_N has exactly one imaginary frequency (−689.79i cm⁻¹) whose displacement vectors are dominated by opposite motion of N11 (−0.507 z) and C5 (+0.650 z) — the forming N–C stretch. TS_O has exactly one imaginary frequency (−963.45i cm⁻¹) dominated by opposite motion of O1 and C5 — the forming O–C stretch. Both saddles lie on the relaxed-scan paths: the N-scan profile runs adduct minimum (1.40–1.45 Å, −989.5766 Eh) → maximum at 1.965 Å (−989.5397 Eh) → radical-pair plateau (3.1–3.5 Å); the O-scan runs adduct (1.46 Å, −989.5522 Eh) → maximum at 1.811 Å (−989.5229 Eh) → plateau (3.2–3.5 Å). The scan maxima bracket the optimized TS distances.

## 5. Barrier arithmetic (the required reaction values)

With 1 Eh = 627.5094740631 kcal/mol:

```
ΔG‡_N = G(TS_N) − G(precursor) = (−990.3803991) − (−990.4138478) = +0.0334487 Eh
      = 0.0334487 × 627.509 = +20.99 kcal/mol

ΔG‡_O = G(TS_O) − G(precursor) = (−990.3674754) − (−990.4138478) = +0.0463724 Eh
      = 0.0463724 × 627.509 = +29.10 kcal/mol

ΔΔG‡  = ΔG‡_O − ΔG‡_N = 29.10 − 20.99 = +8.11 kcal/mol
      (= (0.0463724 − 0.0334487) Eh × 627.509 = +8.11 kcal/mol)
```

Cross-checks (all in `outputs/thermo_summary.json`):

- electronic-only: ΔE‡_N = 21.23, ΔE‡_O = 30.04, ΔΔE‡ = +8.81 kcal/mol (same ordering);
- separated-fragment reference G = −990.43068 Eh: ΔG‡_N = 31.55, ΔG‡_O = 39.66 kcal/mol — ΔΔG‡ unchanged at +8.11 kcal/mol (common reference cancels);
- product stability: G(P_N) − G(P_O) = −6.69 kcal/mol (P_N the more stable connectivity);
- triplet adducts: N-adduct isoenergetic with the precursor (−0.10 kcal/mol), O-adduct +11.82 kcal/mol — the O channel is also thermodynamically disfavored on the triplet surface;
- GFN2-xTB screening gives the same ordering (O-adduct 3.24 kcal/mol above N-adduct).

## 6. Why N wins: mechanistic explanation

The two channels differ in what happens to the lactam carbonyl:

- **N-channel:** the carbon radical couples to N11 while the C2=O1 π bond stays intact (Mayer bond order B(C2–O1) = 1.83 in the N-adduct, B(N11–C5) = 0.96). The lactam is preserved and the new C–N bond is essentially fully formed at the adduct.
- **O-channel:** coupling at O1 requires converting the lactam C=O into an enol ether — B(C2–O1) drops to 1.12 and C2–N11 becomes imine-like (1.23). Destroying the strong amide carbonyl costs ~12 kcal/mol in the adduct energy and raises the O-coupling saddle by 8.11 kcal/mol in free energy.

In short: **N-coupling forms a bond without breaking one; O-coupling must first break the amide π bond.** This is consistent with the experimental observation (stated in the task narrative) that the C–N product is the major product, and with the known tendency of 2-alkoxyquinoxalines (the O-products) to be merely hydrolysis-prone intermediates.

Singlet-state checks: broken-symmetry/closed-shell singlet calculations at the adduct geometries show both triplet adducts lie far above their singlet product states (N: 48.9 kcal/mol, O: 53.6 kcal/mol), i.e. after bond formation ISC + relaxation to the singlet products is strongly exergonic — the triplet-surface barrier comparison is the rate-relevant selection step in this model. At the precursor geometry the UKS singlet collapses to a closed-shell charge-transfer solution 10.1 kcal/mol above the triplet; the covalent open-shell singlet could not be isolated, which is recorded as an unresolved point.

## 7. Scope of the conclusion

What the local comparison establishes: given the triplet radical pair [QA· … CB·] as the common precursor, capture of the carbon radical happens preferentially at the lactam nitrogen — ΔΔG‡ = ΔG‡_O − ΔG‡_N = +8.11 kcal/mol favors P_N both kinetically (this work) and thermodynamically (P_N 6.69 kcal/mol more stable).

What it does **not** establish (kept distinct by design): the efficiency of upstream radical-pair generation (diazo photochemistry, N₂ loss, H transfer), the intersystem-crossing network and its rates, product populations/yield of the full reaction, and concentration/cage effects. Those require excited-state and spin-dynamics calculations outside the declared local scope; the precursor model itself is an explicit assumption of the route.

## 8. Output files

- **Submission:** `report/results.json`, `report/report.md` (this file)
- Thermochemistry: `outputs/thermo_summary.json`, `outputs/thermo_table.csv`
- Final geometries: `outputs/dft/{precursor,ts_N,ts_O,adduct_N,adduct_O,prod_P_N,prod_P_O,frag_QA,frag_CB}_dft.xyz`
- ORCA inputs: `code/orca/*.inp` (scans `scan_N.inp`/`scan_O.inp`, saddles `ts_N_opt.inp`/`ts_O_opt.inp`, opt+freq and TZVPP single points for all species)
- Job records: `outputs/execution_jobs/job_*/` (stdout logs, extracted geometries, hashes); structure manifest with the full QA/CB atom mapping in `outputs/execution_jobs/job_d98dc390e18f49018d57c0305b964f57/outputs/structure_manifest.json`
- Generators: `code/gen_structures.py` (RDKit), `code/assemble_results.py` (thermochemistry assembly)

## 9. Unresolved points

1. ISC rates and the full spin network were not computed; the model assumes the triplet pair is the common precursor and ISC follows C–bond formation.
2. Upstream photochemistry (excited-state surfaces, N₂-loss and H-transfer barriers) was assumed, not calculated.
3. The covalent open-shell singlet radical pair could not be isolated at UKS level (collapses to a closed-shell CT state +10.1 kcal/mol above the triplet).
4. Absolute barriers rest on one DFT protocol (PBE0-D3BJ/SMD, def2-SVP → def2-TZVPP); no higher-level or multi-functional error bar.
5. Harmonic thermochemistry is used for the two very low real TS modes (19 and 30 cm⁻¹); this affects absolute barriers more than their difference.
6. Stereochemistry at the new stereocenter of P_N/P_O was unspecified in the input and not investigated.
