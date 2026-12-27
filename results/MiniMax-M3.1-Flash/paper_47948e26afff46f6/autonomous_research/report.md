# case_13 — local N/O bond-formation competition between P_N and P_O

## 1. Direct answer

**On the keto (lactam) local model — the model built on the chemically most populated tautomer of the substrate — the O-connected candidate product P_O is the kinetically favoured product of the local bond-formation competition.**

The decision quantity is the N/O formation-barrier difference measured on one and the same common local precursor:

```
ΔΔG‡ ≡ ΔG‡(N) − ΔG‡(O)          (subtraction order: N minus O)

keto model (common precursor p0_keto, G = −990.9474495935251 Eh):
  ΔG‡(N) = G(ts_keto_N) − G(p0_keto)
          = (−990.9330587427899) − (−990.9474495935251)
          = +0.014390850735 Eh × 627.5094740631 = +9.0304 kcal/mol
  ΔG‡(O) = G(ts_keto_O) − G(p0_keto)
          = (−990.9422037475757) − (−990.9474495935251)
          = +0.005245845949 Eh × 627.5094740631 = +3.2918 kcal/mol
  ΔΔG‡    = 9.0304 − 3.2918 = +5.7386 kcal/mol
  (electronic: ΔE‡(N) = +6.3757, ΔE‡(O) = +1.7378, ΔΔE‡ = +4.6379 kcal/mol)

  positive ΔΔG‡ ⇒ the N barrier is higher ⇒ O attack is favoured
  implied rate ratio k(N)/k(O) = exp(−ΔΔG‡/RT)
                              = exp(−5.7385771 / (0.0019872041 × 298.15))
                              = exp(−5.7385771 / 0.5924849)
                              = exp(−9.6852) = 6.217 × 10⁻⁵
```

Both keto-model barriers now rest on **converged first-order saddle points** with a **converged IRC in both directions**; the earlier scan-proxy value (+9.2032 kcal/mol) has been replaced by the optimised saddle (+9.0304 kcal/mol), which moves ΔΔG‡ from +5.9114 to **+5.7386 kcal/mol**.

The independent lactim model **cannot** deliver a validated barrier difference (§6): its O channel is a properly converged saddle with a converged IRC, but its N channel has no located saddle at all (three independent searches failed), so its N term is only an upper bound. The lactim ΔΔG‡ = −7.7548 kcal/mol must **not** be read as a validated preference for the N channel; the disagreement of sign between the two models is itself a warning that the tautomer assumption matters.

A second, independent fact runs the other way: **P_N is the thermodynamically more stable candidate product**,

```
ΔG(P_N − P_O) = G(P_N) − G(P_O)
               = (−991.0362438714959) − (−991.0280153135946)
               = −0.008228557901 Eh × 627.5094740631 = −5.1635 kcal/mol
```

so the kinetic site preference (O) and the thermodynamic site preference (N) are opposite.

**What is established:** for a fixed, chemically justified common local precursor and a fixed level of theory, the local N/O competition is decided by the two Gibbs activation barriers measured from that same precursor, and in the keto model that difference is **+5.7386 kcal/mol in favour of O attack**, i.e. P_O is the kinetically favoured candidate.

**What is not established:** the upstream photochemical generation of the carbene, the singlet/triplet spin-conversion network, the populations of the precursor or of the two tautomers, the completeness of the downstream proton-transfer sequence, and therefore the whole-reaction selectivity, product ratio or yield.

---

## 2. Systems, models and assumptions

Reactant A = quinoxalin-2(1H)-one (C8H6N2O), reactant B = methyl 2-diazo-2-phenylacetate (C9H8N2O2), blue LED (467 nm), CH2Cl2, room temperature (supplied conditions, `data/facts_and_conditions.json`). Candidate products P_N (`COC(=O)C(c1ccccc1)n1c(=O)cnc2ccccc21`) and P_O (`COC(=O)C(c1ccccc1)Oc1cnc2ccccc2n1`), both C17H14N2O3.

The blue-light photolysis of the α-diazo ester produces the **singlet** carbene methyl 2-phenylacetate carbene; the carbene is captured ambidently by quinoxalin-2(1H)-one either at the **pyridine-type ring nitrogen N1** (→ N-alkylated P_N) or at the **carbonyl/lactim oxygen attached to C2** (→ O-alkylated P_O). This step is *assumed*, in line with the task scope: no upstream photochemical generation and no spin network is computed.

Two **independent** models are built. Each has exactly **one common local precursor** and an **identical proton inventory** (all 14 H of C17H14N2O3), so the two models differ only in where the transferable proton sits.

| | Model 1 "keto" | Model 2 "lactim" |
|---|---|---|
| precursor | carbene·quinoxalin-2(1H)-one adduct, **lactam** tautomer | carbene·2-hydroxyquinoxaline adduct, **lactim** tautomer |
| state | neutral singlet, charge 0, mult 1 | neutral singlet, charge 0, mult 1 |
| transferable H | H27 on **N1** (d(N1,H27) = 1.016 Å) | H22 on **O0** (d(O0,H22) = 0.974 Å) |
| N channel | C5 adds to **N1**; lactam ring retained, proton later shifts to C5 | C5 adds to **N1**; O–H proton moves to C5 |
| O channel | C5 adds to the amide **carbonyl O0**, C2=O retained | three-centre **O–H/C5 insertion** |
| precursor G | −990.9474495935251 Eh | −990.9372682811679 Eh |

Proton inventory and composition were verified for every structure by an automated nearest-heavy-atom audit (`outputs/execution_jobs/job_96f202839bde41eea478344fe5542fa2/outputs/reaction_mode_assignment.json`): all stationary-point structures are C17H14N2O3, and the proton positions are exactly as tabulated above.

**Canonical 0-based atom ordering used throughout** (authoritative, identical in every file): 0 = O (lactam carbonyl / lactim hydroxyl), 1 = C2, 2 = C3, 3 = N4, 4 = C4a, 5–8 = aromatic CH, 9 = C8a, 10 = N1, 11–12 = OMe C/O, 13–14 = ester C/O, **15 = carbenic C (becomes the ester α-carbon)**, 16 = phenyl ipso, 17–21 = phenyl CH, 22 = C3–H (keto) / O0–H (lactim), 23–26 = OMe H, 27 = N1–H (keto), 28–35 = remaining H. Forming bonds: N channel (15, 10); O channel (15, 0). The two candidate products are stored in the SMILES-based order of `data/molecules.json` and were re-identified from their own connectivity before use (see §5).

---

## 3. Computational protocol (action sequence)

All molecular quantum chemistry was run as **managed jobs** (never via the interactive shell). Native programs: **ORCA 6.1.1** (`software_id: orca`); thermochemistry by **GoodVibes 4.3.0** through the managed `derive_thermochemistry` action; numerical analysis by managed programmable jobs (`submit_analysis_program`, runtime `core`).

1. **Geometry optimisation** of every precursor, reactive state, transition state and product: managed action `optimize_geometry`, backend `orca`.
   `method_spec = {method: "r2SCAN-3c", solvation_model: "smd", solvent: "dichloromethane", charge: 0, multiplicity: 1}` (r2SCAN-3c = def2-mTZVPP). ORCA deck uses `%cpcm / smd true / SMDsolvent "dichloromethane"`.
2. **Analytic Hessian** (numerical frequencies) at each stationary point: managed action `calculate_hessian`, backend `orca`, same `method_spec`.
3. **Transition-state optimisation** (native ORCA jobs): `! r2SCAN-3c CPCM OptTS`, `%geom TS_Mode { B 15 0 }` (O channel) or `{ B 15 10 }` (N channel), with the **exact Hessian of the guessed structure** staged as `input.hess`.
   Decks: `code/orca_ts2/keto_O.inp`, `code/orca_ts2/lactim_O.inp`, `code/orca_ts4/keto_N_scanmax_opt.inp`; outputs `outputs/execution_jobs/job_9e3accb07d304dfe9ef34e4131115ef1/stdout.log`, `…/job_158bc065d88143b7851d334a477a66b3/stdout.log`, `…/job_fc750ee699f9481e8c0ace8080890c96/stdout.log`.
4. **Relaxed surface scans**: native ORCA jobs, decks `code/orca_scan/{keto_N,keto_O,lactim_N,lactim_O}.inp` (13 points each on the forming bond) and `code/orca_ts4/lactim_N_OH_scan.inp` (8 points on the O0–H22 distance of the lactim N channel, started from the coupled-insertion guess). Reference = the first point = the converged common precursor of that model (for the O–H scan, energies are additionally referred to the converged precursor).
5. **Thermochemistry**: managed action `derive_thermochemistry` (GoodVibes 4.3.0) on every Hessian output, `action_settings = {temperature_kelvin: "298.15", standard_state: "solution_1mol_l", enthalpy_model: "rrho", entropy_model: "rrho", frequency_scale_factor: "auto", zpe_scale_factor: "auto", imaginary_frequency_policy: "retain", symmetry_correction: false}`.
6. **Intrinsic reaction coordinates**: native ORCA jobs, `! r2SCAN-3c CPCM IRC` with `%irc { Direction both, InitHess read, Hess_Filename "input.hess", Monitor_Internals {B 15 0} / {B 15 10} }`, decks `code/orca_ts4/irc_keto_O.inp`, `code/orca_ts4/irc_lactim_O.inp`, `code/orca_ts4/irc_keto_N.inp`; each with the exact Hessian of the corresponding saddle staged as `input.hess`. All three IRCs converged in both directions.
7. **Independent connectivity cross-check**: managed action `search_reaction_path`, backend `pysisyphus`, `action_settings = {path_method: "neb", interpolation: "idpp", images: 8, optimizer: "fire", convergence: "gau_loose", climb: true, max_cycles: 300}`, `method_spec = {calculator_backend: "xtb", method: "GFN2-xTB", charge: 0, multiplicity: 1}`.
8. **Analysis programs** (managed, `submit_analysis_program`): `code/analyze_scan_profiles.py` → `outputs/execution_jobs/job_ffe50d31ba2e498785ef1f9852a5d75e/outputs/scan_profiles.json`; `code/analyze_scan_steps.py` → `…/job_0dd09b0680c842c98d98ff403e88518a/outputs/scan_step_details.json`; `code/analyze_ts_modes.py` → `…/job_96f202839bde41eea478344fe5542fa2/outputs/reaction_mode_assignment.json`; `code/analyze_irc.py` → `…/job_c9baaa7e26424183aeb53f8eb550083d/outputs/irc_connectivity.json`; `code/analyze_endpoints.py` → `…/job_3c21f459b2034ec3ae1b88461226ab80/outputs/endpoints.json`; `code/analyze_oh_scan.py` → `…/job_8429fb33c33e411e9a020a4a35dcb82f/outputs/oh_scan_details.json`; `code/compare_int_n_p_n.py` → `…/job_b03cda18942b4db59d50098bd85d449b/outputs/product_identity.json`; `code/case13_summary.py` → `…/job_4f4ca127b3e2412ab963a1386a870984/outputs/case13_summary.json`.

**Energy conventions used for every number below.** Electronic energies are ORCA SCF energies at r2SCAN-3c/SMD(DCM). Enthalpies and Gibbs energies are GoodVibes 4.3.0 values at **T = 298.15 K**, **1 mol/L solution standard state**, **RRHO** entropy and enthalpy with a **100 cm⁻¹ low-frequency cutoff**, **symmetry correction off**, **no quasi-harmonic correction** in the reported G (the qhG column is a sensitivity check). G = H − T·S was verified numerically for every species (residual 0). Component inventory is a single closed-shell species in every state (no fragments, no counter-ions). The common reference for a barrier is **always the converged precursor of the same model**; barriers across models are never subtracted from each other.

---

## 4. Results

### 4.1 Converged minima and their validation

| state | E (Eh) | G (Eh) | imag. modes | role |
|---|---|---|---|---|
| p0_keto | −991.172843212 | −990.947449594 | 0 | keto common precursor |
| p0_lactim | −991.162479877 | −990.937268281 | 0 | lactim common precursor |
| int_n_keto | −991.266333968 | −991.031594540 | 0 | keto N reactive state |
| int_o_keto | −991.214366269 | −990.982616796 | 0 | keto O reactive state |
| int_n_lactim | −991.271899317 | −991.037566501 | 0 | lactim N reactive state |
| int_o_lactim | −991.258419263 | −991.026752736 | 0 | lactim O reactive state |
| p_n (P_N) | −991.270587072 | −991.036243871 | 0 | candidate product N |
| p_o (P_O) | −991.260562235 | −991.028015314 | 0 | candidate product O |

Every minimum has 108 normal modes (3N − 6) and **zero** imaginary modes; all are C1 in SMD(DCM).

### 4.2 Barriers on each model's own common precursor

**Keto model** (precursor G = −990.9474495935251 Eh, E = −991.172843212354 Eh):

| channel | transition state | ΔG‡ (kcal/mol) | ΔE‡ (kcal/mol) | vibrational / path evidence |
|---|---|---|---|---|
| N | ts_keto_N (OptTS converged, 4 cycles) | **+9.0304** | +6.3757 | 1 imag. mode −277.63 cm⁻¹; reaction coordinate d(C5,N1) = +1.178, d(H27,C5) = +0.779; 81.1 % of the mass-weighted amplitude on C5+N1; IRC converged in both directions |
| O | ts_keto_O (OptTS converged, 11 cycles) | **+3.2918** | +1.7378 | 1 imag. mode −75.34 cm⁻¹; reaction coordinate d(C5,O0) = −0.684; 38.7 % on C5+O0; IRC converged in both directions |

```
ΔΔG‡(keto) = ΔG‡(N) − ΔG‡(O) = 9.0304 − 3.2918 = +5.7386 kcal/mol
ΔΔE‡(keto) = 6.3757 − 1.7378 = +4.6379 kcal/mol
k(N)/k(O)  = exp(−5.7386/0.5924849) = 6.217 × 10⁻⁵   (electronic: 3.985 × 10⁻⁴)
```

**Lactim model** (precursor G = −990.9372682811679 Eh, E = −991.162479877242 Eh):

| channel | transition state | ΔG‡ (kcal/mol) | ΔE‡ (kcal/mol) | vibrational evidence |
|---|---|---|---|---|
| N | lactim_N_scanmax | +1.2983 **(upper bound only)** | +0.9248 | **0** imaginary modes ⇒ local minimum, *not* a transition state; no saddle located by any of three searches |
| O | ts_lactim_O (OptTS converged, 5 cycles) | +9.0531 | +7.1978 | 1 imag. mode −170.82 cm⁻¹; reaction coordinate d(C5,O0) = +1.027, d(H22,C5) = +0.612; 77.0 % on C5+O0; IRC converged in both directions |

```
ΔΔG‡(lactim) = 1.2983 − 9.0531 = −7.7548 kcal/mol   ← NOT a validated barrier difference
```

### 4.3 Reactive-state energies relative to their precursor

```
keto:   ΔG(int_n_keto − p0_keto)  = −52.8018 kcal/mol
        ΔG(int_o_keto − p0_keto)  = −22.0678 kcal/mol
lactim: ΔG(int_n_lactim − p0_lactim) = −62.9381 kcal/mol
        ΔG(int_o_lactim − p0_lactim) = −56.1523 kcal/mol
```

### 4.4 Candidate-product stability

```
G(P_N) = −991.0362438714959 Eh      G(P_O) = −991.0280153135946 Eh
ΔG(P_N − P_O) = −0.0082285579 Eh × 627.5094740631 = −5.1635 kcal/mol
ΔG_qh(P_N − P_O)                                       = −5.6382 kcal/mol
ΔE(P_N − P_O)                                          = −6.2907 kcal/mol
```

P_N is lower in free energy; the sign is the same for the electronic energy and for the quasi-harmonic-corrected Gibbs energy, i.e. the ordering is not an artefact of the low-frequency treatment.

---

## 5. Chemical assignment of the transition states (reaction modes, IRC endpoints, product identity)

The orientation of the ORCA NORMAL MODES table was **verified** before use: for every Hessian, Σ q² over the 3N components equals 1.000001 for real modes and 0 for exactly the six rigid-body modes. The reaction coordinate of the imaginary mode was then obtained as the first-order change of every internal distance along the mode, dd(a,b) = (q_a − q_b)·û(a→b), which is free of rigid-body contamination.

* **ts_keto_N** (d(C5,N1) = 2.075 Å, N1–C2 1.428 Å, C2=O 1.216 Å, N1–H27 1.021 Å): the largest bond-length change is d(C5,N1) = +1.178 with d(H27,C5) = +0.779, and 81.1 % of the mass-weighted amplitude is on C5 + N1 — the C5–N1 bond formation.
* **ts_keto_O** (d(C5,O0) = 2.352 Å, C2=O 1.244 Å, N1–H27 1.020 Å): the largest bond-length change is d(C5,O0) = −0.684; 38.7 % of the amplitude is on C5 + O0 — a carbonyl-oxygen addition.
* **ts_lactim_O** (d(C5,O0) = 1.778 Å, d(O0,H22) = 0.999 Å, d(H22,C5) = 2.127 Å): the largest change is d(C5,O0) = +1.027 with d(H22,C5) = +0.612, 77.0 % of the amplitude on C5 + O0 — a coupled three-centre O–H/C5 insertion.

**IRC endpoints (ORCA, exact Hessian of the saddle, both directions converged):**

| saddle | branch | monitored internal | endpoint | other internals at the endpoint |
|---|---|---|---|---|
| ts_keto_N | backward (precursor side) | d(C5,N1) 2.289 → 2.564 Å | precursor-like | N1–C2 1.404 → 1.391 Å |
| ts_keto_N | forward (product side) | d(C5,N1) 1.861 → 1.540 Å | N-alkylated | N1–C2 1.455 → 1.501 Å; N1–H27 1.026 → 1.029 Å (proton still on N1) |
| ts_keto_O | backward (precursor side) | d(C5,O0) 2.875 → 2.860 Å | precursor-like | C2=O 1.230 → 1.234 Å |
| ts_keto_O | forward (product side) | d(C5,O0) 1.831 → 1.518 Å | O-alkylated | C2=O 1.269 → 1.314 Å (retained); N1–H27 1.023 → 1.026 Å (untouched) |
| ts_lactim_O | backward (precursor side) | d(C5,O0) 2.091 → 2.395 Å | precursor-like | d(O0,H22) 0.995 → 0.985 Å (proton on O0); C2–O 1.348 Å |
| ts_lactim_O | forward (product side) | d(C5,O0) 1.469 → 1.606 Å | insertion | d(O0,H22) 1.020 → 1.008 Å; d(H22,C5) 1.949 → 2.016 Å |

Each IRC converged in both directions (keto_N: 9 forward + 17 backward iterations; keto_O: 17 + 5; lactim_O: 7 + 18) and ORCA printed an IRC PATH SUMMARY table in each case.

**Relaxed-scan profiles (electronic energies, r2SCAN-3c/SMD(DCM), reference = first point = the converged precursor):**

* *keto_N*: 4.467 (0.000) → 3.981 (0.553) → 3.252 (−0.237) → 2.522 (2.205) → 2.279 (4.846) → **2.036 (6.298, max, step 11)** → 1.793 (−22.241) → 1.550 (−36.604). N1–H27 stays 1.016 → 1.013 Å along the scanned coordinate; the lactam N1–C2 bond elongates 1.377 → 1.434 Å at the maximum → 2.478 Å → 2.395 Å beyond it.
* *keto_O*: 4.634 (0.000) → … → 2.511 (**1.830**, max, step 9) → 2.246 (1.523) → 1.981 (−2.472) → 1.450 (−27.129); C2=O retained (1.231 → 1.309 Å), N1–H27 untouched (1.016 → 1.022 Å).
* *lactim_N*: 4.391 (0.000) → 4.150 (0.207) → **3.909 (0.925, step 3)** → 3.668 (−0.693) → … → 2.223 (−2.421) → 1.982 (−42.085) → 1.500 (−67.609). The proton transfer and the C–N bond formation are **coupled between two adjacent scan points** (at d(C5,N1) = 2.223 Å the hydroxyl proton is still on O0 at 0.987 Å; at d(C5,N1) = 1.982 Å it is already on C5 at 1.092 Å), so this one-dimensional scan cannot resolve the saddle and its highest point is a *minimum* on the surface.
* *lactim_O*: 4.479 (0.000) → … → 1.913 (**6.663**, max, step 11) → 1.657 (−4.819) → 1.400 (−17.156); d(O0,H22) 0.974 → 0.993 Å and d(H22,C5) 6.010 → 2.219 Å at the maximum, confirming the coupled O–H/C5 insertion.
* *lactim_N along O0–H22* (8 points, started from the coupled-insertion guess): every point lies **44 to 60 kcal/mol below** the converged lactim precursor (−60.21, −56.87, −52.96, −48.87, −45.78, −44.28, −44.86, −44.08 kcal/mol) and the C5–N1 bond is already formed (1.44–1.47 Å) throughout. This coordinate only samples the downhill product basin; no maximum was found.

**Which product each reactive state actually delivers.** The two candidate products are stored in the SMILES-based atom order of `data/molecules.json`, which differs from the canonical order of the reactive states; both orderings were therefore read off the files themselves by a nearest-neighbour audit and the structures compared through the same eight internals:

```
                                  state        product     |diff|
int_n_keto vs P_N   alpha-N1      1.477        1.465       0.012
                    N1-C2         1.390        1.393       0.003
                    C2=O          1.232        1.231       0.001
                    alpha-ester   1.543        1.538       0.005
                    (max over 8 compared internals)         0.019
int_o_lactim vs P_O alpha-O0      1.437        1.441       0.004
                    C2-O          1.349        1.349       0.000
                    (max over 8 compared internals)         0.022
```

So the keto N channel delivers the constitution of **P_N** (N-alkylated quinoxalin-2-one, lactam ring closed, transferable proton on the α-carbon), and the lactim O channel delivers the constitution of **P_O** (O-alkylated quinoxaline, proton on the α-carbon). The keto O reactive state matches P_O to within 0.104 Å (the largest deviations are in the α-C–ester and α-C–phenyl bond lengths, i.e. it is a slightly earlier geometry on the same path).

**Independent connectivity cross-check (pysisyphus NEB, GFN2-xTB, 8 images).** The lactim-O path converged (`outputs/execution_results/e4bf8ff6fe182e5eb7c79a4736be6bbb3fb4a74a14f283030a2b535a4daf9068.json`): image 6 has d(C5,O0) = 2.545 Å with the proton still on O0 (1.032 Å) and d(H22,C5) = 1.649 Å, and image 7 is the product with d(C5,O0) = 1.437 Å and the proton on C5 (d(H22,C5) = 1.096 Å) — the same coupled insertion found with the DFT scan and IRC. The other three NEB searches did not converge; this is a semi-empirical connectivity check only and is not used for any barrier height.

---

## 6. Failed attempts and honest limits

* **keto N channel — resolved.** The early attempts failed (ORCA OptTS v2 `job_a59d4acf59834fafa56efca1f2ea881a` did not converge; the pysisyphus/ORCA RSPRFO search `job_7b7cca12675643368eb1af2a5d4c2019` converged formally but drifted back to d(C5,N1) = 3.083 Å). They were superseded by an ORCA OptTS run started from the relaxed-scan maximum **with the exact analytic Hessian of that structure** (`code/orca_ts4/keto_N_scanmax_opt.inp`, job `job_fc750ee699f9481e8c0ace8080890c96`), which converged in 4 cycles to E = −991.162682090749 Eh; its own analytic Hessian has exactly one imaginary mode (−277.63 cm⁻¹, C5–N1 formation) and its IRC converged in both directions. The reported keto N barrier is therefore a fully validated saddle, and it is 0.174 kcal/mol lower in Gibbs energy than the scan maximum it was started from.
* **lactim N channel — barrier still not established.** The scan maximum has **zero** imaginary modes; the pysisyphus/ORCA RSPRFO search (`job_d152308c3abe4e7f8d546ce6dca3fa15`) collapsed into a product-like minimum (d(C5,N1) = 1.457 Å, d(O0,H22) = 1.129 Å); an ORCA OptTS started from a coupled-insertion guess (`code/orca_ts4/lactim_N_coupled_opt.inp`, job `job_445e54b8d68b4886ae809844469c5b26`) drifted **away** from the bond over 135 cycles (d(C5,N1) 2.083 → 3.301 Å, energy rising −991.1664 → −991.1532 Eh) and was cancelled; and the O–H scan described in §5 found no maximum. Hence the lactim ΔΔG‡ = −7.7548 kcal/mol is **not** a validated barrier difference and the lactim model cannot be used to bracket or to reverse the keto-model conclusion.
* **A two-dimensional C5–N1 / O0–H22 relaxed scan of the lactim N channel** (`code/orca_ts4/scan2d_lactim_N.inp`, job `job_91cd29a9d10a483aa79df8d465c0e5fc`) was started and three of its four map points were computed, but it was cancelled at the end of the run; this route to the lactim saddle remains unexplored.
* **The IRC branches were not extended to converged minima.** They were followed until the ORCA convergence criteria were met (5–18 iterations) and the endpoints are stationary points of the IRC path, not independently optimised structures. In particular the forward branch of ts_keto_N ends with the lactam ring still closed and the N1–H27 proton still on N1, so the subsequent proton transfer from N1 to the α-carbon (present in the independently optimised int_n_keto) was not followed by IRC; the final proton-transfer sub-step of the lactim O channel likewise lies beyond the computed IRC.
* **Single level of theory** (r2SCAN-3c/SMD(DCM)) for the whole barrier set; an independent functional check of the +5.74 kcal/mol keto difference was not affordable, so its method sensitivity is untested. The margin is not enormous: a functional that shifts the relative barrier by more than ~6 kcal/mol would reverse the sign.
* **Tautomer populations not computed**, so the weight of the two models is unknown; the keto model was preferred because the lactam is the standard tautomer of quinoxalin-2(1H)-one. This remains a stated model assumption, not a computed result — and the unvalidated sign disagreement of the lactim model shows the assumption is not neutral.
* **The downstream sequence** from the reactive states to the candidate products (proton transfers, tautomerisation) was not mapped as a continuous path; the reactive states were compared with the products by internal coordinates instead.
* **Stereochemistry** at the new stereocentre is unspecified in both candidates and was not resolved.
* No literature, no experiment, no external reference was consulted; every number comes from the managed jobs listed in `report/results.json`.

---

## 7. Scope of the inference

This is a **local** comparison. It establishes that, for a singlet carbene·quinoxalinone adduct built on the lactam tautomer, with a consistent level of theory, a consistent common reference and validated first-order saddle points with mass-weighted IRC paths, the O-attack transition state lies **5.7386 kcal/mol** below the N-attack transition state in Gibbs free energy, so the O-connected candidate P_O is the kinetically favoured product of the local bond-formation competition, while the N-connected candidate P_N is the thermodynamically more stable one.

It does **not** establish how much of either precursor is formed under 467 nm irradiation in DCM, whether the singlet or the triplet carbene reacts, what the population of the lactam versus the lactim precursor is, whether the lactim model would give the same site preference once its N-channel saddle is properly located, or the whole-reaction selectivity, product ratio or yield. Those questions lie upstream of, or downstream of, the local competition and are outside the scope computed here.

---

## 8. Output paths (all retained and non-empty)

**Structures** (`outputs/structures/final/`): `p0_keto.xyz`, `p0_lactim.xyz`, `int_n_keto.xyz`, `int_o_keto.xyz`, `int_n_lactim.xyz`, `int_o_lactim.xyz`, `ts_keto_N.xyz`, `ts_keto_O.xyz`, `ts_lactim_O.xyz`, `p_n.xyz`, `p_o.xyz`; scan maxima in `outputs/structures/ts_guesses/`: `keto_N_scanmax.xyz`, `lactim_N_scanmax.xyz`.

**Native inputs**: `code/orca_opt/*.inp`, `code/orca_scan/{keto_N,keto_O,lactim_N,lactim_O}.inp`, `code/orca_ts2/{keto_O,lactim_O}.inp`, `code/orca_ts4/{keto_N_scanmax_opt,irc_keto_O,irc_lactim_O,irc_keto_N,lactim_N_OH_scan,scan2d_lactim_N}.inp`.

**Native outputs (ORCA logs, Hessians, IRC trajectories)**: `outputs/execution_jobs/job_fc750ee699f9481e8c0ace8080890c96/stdout.log` (keto N OptTS), `…/job_55c277a35360475a88ddcf19116a2a39/outputs/calculate_hessian/orca/bf809377c29e/job.out` and `job.hess` (keto N Hessian), `…/job_5c8020e7e804426e94ee6879af26c443/stdout.log` + `input_IRC_{F,B}_trj.xyz` (keto N IRC), `…/job_0d065bc993f741bb953e2df573b175e0/stdout.log` + `input_IRC_{F,B}_trj.xyz` (keto O IRC), `…/job_9f548d1d954743f087d3d3206e092c4e/stdout.log` + `input_IRC_{F,B}_trj.xyz` (lactim O IRC), `…/job_bd31ab8146b8472ab41b55cad367b080/stdout.log` (lactim O–H scan), `…/job_18bb90b9a317483e861d7fe530a0c2eb/stdout.log` (keto N scan), `…/job_25ae0cdf23e04d1dba13ac6a3d9866e9/stdout.log`, `…/job_841d8bacfcb14124b5fd52221b5763b2/stdout.log`, `…/job_499664e1365a4fd088a0233b02aa6935/stdout.log` (remaining scans).

**Thermochemistry**: the thirteen GoodVibes `thermochemistry.json` files listed under `ev_gv_*` in `report/results.json`, e.g. `outputs/execution_jobs/job_368728b55d4d4fb9bbfd5dcff154e148/outputs/derive_thermochemistry/goodvibes/0fd1b828eaf6/thermochemistry.json` (ts_keto_N) and `outputs/execution_jobs/job_5cfec93fae904210b014a1630252aee6/outputs/derive_thermochemistry/goodvibes/2b6e5f35cd24/thermochemistry.json` (p0_keto).

**Analyses**: `outputs/execution_jobs/job_96f202839bde41eea478344fe5542fa2/outputs/reaction_mode_assignment.json` (reaction modes + proton audit), `…/job_c9baaa7e26424183aeb53f8eb550083d/outputs/irc_connectivity.json` (IRC trajectories and iteration tables), `…/job_3c21f459b2034ec3ae1b88461226ab80/outputs/endpoints.json` (internals of every stationary point), `…/job_0dd09b0680c842c98d98ff403e88518a/outputs/scan_step_details.json` (per-step scan energies and geometries), `…/job_8429fb33c33e411e9a020a4a35dcb82f/outputs/oh_scan_details.json` (O–H scan profile), `…/job_b03cda18942b4db59d50098bd85d449b/outputs/product_identity.json` (reactive-state vs product internals), `…/job_4f4ca127b3e2412ab963a1386a870984/outputs/case13_summary.json` (barrier arithmetic), `…/job_ffe50d31ba2e498785ef1f9852a5d75e/outputs/scan_profiles.json`.

**NEB cross-check**: `outputs/execution_results/e4bf8ff6fe182e5eb7c79a4736be6bbb3fb4a74a14f283030a2b535a4daf9068.json` (lactim_O, converged), `…/573419a4dc70f3a87ab905e6abce22a6eb34ec133b8129b693c0559d5c1e9eff.json` (lactim_N), `…/28097b00950bcb1418eafc1dda375fdeefccc8bd5d20786a267f8e1a90afc863.json` (keto_N), `…/b549f19773779dc0e56f6aa364a6e0afc6c716111a99bebb6c61a79ae525cbd7.json` (keto_O).

**Analysis code**: `code/analyze_scan_profiles.py`, `code/analyze_scan_steps.py`, `code/analyze_ts_modes.py`, `code/analyze_irc.py`, `code/analyze_endpoints.py`, `code/analyze_oh_scan.py`, `code/compare_int_n_p_n.py`, `code/case13_summary.py`, plus the deck builders `code/build_ts4_decks.py`, `code/build_lactim_oh_scan.py`, `code/build_irc_keto_N.py`, `code/build_2d_scan.py`.
