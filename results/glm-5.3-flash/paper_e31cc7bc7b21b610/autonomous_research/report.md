# What holds the short Ir–Ir contact in the Ir2(Hap)4 model? — a computed account

## Direct answer

For the complete neutral singlet model **Ir2(Hap)4** (C24H20Ir2N4O4, 54 atoms, gas phase, r2SCAN-3c with def2-ECP on Ir) the calculations show:

- **Structure.** The unconstrained optimization converges to a stationary structure with **d(Ir–Ir) = 2.7592 Å**. Both Ir centers sit in approximately square-planar N/O environments, the Ir–Ir axis lies almost in the plane of Ir1's two phenolate O donors (88° to the plane normal) but is tilted relative to Ir2's N/O donors (47°), one imino N (**N40**, atom 40 of the supplied identity) **bridges both metals** (2.048 / 1.934 Å), and the two coordination planes are rotated **81°** relative to each other. A numerical Hessian leaves only two tiny imaginary modes (−28.2, −15.4 cm⁻¹) with negligible Ir amplitude fraction (0.04–0.05) and dominant ligand/libration character — soft noise-floor modes, not a metal–metal stretch instability. `outputs/wf/hap_opt.xyz`, `outputs/analysis/imag_mode_character.json`.

- **Electronic account of the contact.** The contact carries a **net, moderate metal–metal bonding interaction built from the 5d shells of both metals and strongly mixed with the ligand scaffold**:
  - Mayer Ir–Ir bond order **0.5897** at the 2.7592 Å minimum, rising to **0.7023** when the pair is compressed to the experimental **2.5584 Å**, and falling to **0.3640** at a stretched 3.20 Å reference. One scalar index is not the account: the frontier Kohn–Sham orbitals carry Ir-d character on *both* metals together with strong donor/aryl-carbon character (HOMO: Ir1-d 0.220 + Ir2-d 0.016 + donors 0.257 + C 0.419; LUMO: Ir1-d 0.113 + Ir2-d 0.120 + donors 0.299 + C 0.473), i.e. there is **no isolated M–M multiple-bond orbital pattern**.
  - At 3.20 Å the Ir–Ir index stays at 0.36 while Ir–ligand indices redistribute (Ir2–N40 rises to 1.00), showing a substantial **through-bridge (superexchange-like) contribution** that does not vanish when direct M–M overlap does.
  - A broken-symmetry triplet configuration at the same geometry is **15.0 kcal/mol higher**, has ⟨S²⟩ = 2.017 with spin on Ir1 (0.90) and Ir2 (0.41), and its Ir–Ir Mayer index drops to **0.4212** — unpairing the metals removes ~0.17 of the index. This ties part of the contact to **paired d-electron bonding** and supports the reported **diamagnetism** of the experimental dimer (a qualitative, single-geometry inference only).

- **Structural (orientation/distance) test.** Constraining d(Ir–Ir) to 2.5584 Å and to 3.20 Å (all other coordinates relaxed; constraint verified in the output) changes both the bonding indices and the geometry of the coordination units: the interplanar angle relaxes 80° (2.5584 Å) → 81° (2.7592 Å min) → 59° (3.20 Å), Ir-d character redistributes between the metals across HOMO/LUMO, and the KS gap changes 0.0297 → 0.0283 → 0.0358 Eh. Both constrained points lie within ~4.3 kcal/mol of the minimum: the M–M coordinate is soft, and **the relative arrangement of the coordination units is an active part of the bonding account**, not a passive spectator.

- **Relation to experiment.** The model supports the qualitative inference that the experimental 2.5584(4) Å contact is **electronically productive rather than a mere packing artifact**: compressing the model to the observed distance *increases* the net metal–metal index at modest energy cost, and the closed-shell singlet is consistent with diamagnetism. Stronger conclusions are blocked by real limits: Hap omits Egan's straps and tert-butyl groups (the gas-phase model minimum is 0.20 Å *longer* than experiment), the constrained test points are not verified stationary points, and the bond indices are representation-dependent — no unique bond order is determined.

**Overall assessment: partial** — the structural, electronic, and finite-test evidence above is complete and internally consistent, but transfer to the full experimental dimer and a stationary-point-verified orientation surface remain open (see Limitations).

## Action sequence, software, methods

| Stage | Software / backend | Method | Job |
|---|---|---|---|
| Model construction & screening | xTB 6.7.1 (native job) | GFN2-xTB `--opt --chrg 0 --uhf 0` | `job_d4414c9a302e435891dbf26d5409e2c2` |
| Method pilot | ORCA 6.1.1 (native job) | r2SCAN-3c SP | `job_5f3c52efc3db4026abb86584da6dbbbf` |
| **Unconstrained optimization** | ORCA 6.1.1 | r2SCAN-3c Opt TightSCF, PAL16, 32 GiB | `job_b15bb7a39cc64689abdc163f4bcf0e61` |
| NumFreq validation | ORCA 6.1.1 | NumFreq (318 displacements), quasi-RRHO 298.15 K, 1 atm | `job_13735171410145538e11ed91872faf09` |
| Spin check | ORCA 6.1.1 | UKS triplet SP + UNO; RKS singlet SP | `job_41d47bc808b048439e65cb30e82abdcb`, `job_b960e5291a3c451483ada4788c5a835a` |
| Population analyses | ORCA 6.1.1 AllPop | Mayer + Löwdin at min / 2.5584 Å / 3.20 Å | `job_34d936baeb4941219cf9bc371817a964`, `job_94f0b727fe4a4449a8603e47e934a64b`, `job_1caebb869213421abd35ed3b7ae15835` |
| Constrained distance tests | ORCA 6.1.1 | r2SCAN-3c Opt with `{ B 0 1 C }` | `job_3a70f16769184a7bb9757a7c9184a7fd` (2.5584 Å), `job_10b61c59262c4e07878f06bdec7f1152` (3.20 Å) |
| MO export | ORCA 6.1.1 `orca_2json` | MO coefficients + basis + S | `job_0f8d9104ba25416993188843a5327bd8`, `job_a474457402374ce98859b24a48189e7a`, `job_fd5ae5418cd64a419e79f70791dd3384` |
| Electronic analysis (managed) | Python `quantum` runtime, numpy 2.4.6 | per-MO squared-coefficient composition; Hessian mode character | `job_20ac2ffeb3874fc186c2b09d7be6891a`, `job_7f6ef81d2b4746b5aed811f43a5eb558`, `job_7729b42751f84eb29b1ad6b4ccb8e9f4` |

r2SCAN-3c = r²SCAN meta-GGA + def2-mTZVPP + D4 dispersion + gCP + **def2-ECP(60e) on Ir** (scalar relativity via ECP; explicit `%rel x2c` is rejected by ORCA together with an ECP basis and was withdrawn). SCF maxiter 250; `%maxcore 1000` MiB/process; gas phase throughout. The starting geometry was built from the supplied connectivity only (no external coordinates).

## Key intermediate results (traceable)

| Quantity | Value | Source |
|---|---|---|
| Ir–Ir, model minimum | 2.7592 Å | `job_b15bb7a39cc64689abdc163f4bcf0e61/stdout.log` (opt converged: ΔE −1.7e-6 Eh, RMS grad 2.8e-5) |
| Mayer Ir–Ir BO | 0.5897 (min) / 0.7023 (2.5584 Å) / 0.3640 (3.20 Å) / 0.4212 (bs-triplet) | Mayer population blocks of the respective AllPop/opt jobs |
| E (min) | −1654.58148108 Eh | opt job + singlet SP cross-check (−1654.58148095, agreement 6e-7 Eh) |
| E (2.5584 Å) | −1654.574866 Eh → **+4.15 kcal/mol** | AllPop SP at constrained geometry |
| E (3.20 Å) | −1654.574678 Eh → **+4.27 kcal/mol** | AllPop SP at constrained geometry |
| E (bs-triplet, min geometry) | −1654.557500 Eh → **+15.05 kcal/mol**, ⟨S²⟩=2.017 | UKS SP |
| HOMO–LUMO gap | 0.0283 Eh (min); 0.0297 (2.5584 Å); 0.0358 (3.20 Å) | `outputs/analysis/frontier_composition.json`, `outputs/analysis/distance_comparison.json` |
| Interplanar angle (donor planes) | 81.1° (min); 80.0° (2.5584 Å); 59.0° (3.20 Å) | best-fit planes of identity donor sets |
| Imaginary modes (NumFreq) | −28.2, −15.4 cm⁻¹; Ir amplitude fraction 0.038 / 0.051 | `outputs/analysis/imag_mode_character.json` |
| Thermal (298.15 K, 1 atm quasi-RRHO) | ZPE 0.36330 Eh; H₂₉₈ −1654.18012 Eh; **G₂₉₈ −1654.28123 Eh** | NumFreq log (electronic and thermal quantities reported separately) |

Arithmetic for relative energies: ΔE(kcal/mol) = (E_point − E_min) × 627.5095, e.g. (−1654.574865968979 + 1654.581481080887) × 627.5095 = 4.151 kcal/mol.

## Output files

- Structures: `outputs/wf/hap_opt.xyz` (minimum), `outputs/wf/hap_d2558.xyz`, `outputs/wf/hap_d320.xyz` (constrained points), `outputs/wf/hap_opt_rh.xyz` (right-handed frame used in all SPs)
- Logs: `outputs/execution_jobs/<job_id>/stdout.log` for every job listed above; Hessian `outputs/execution_jobs/job_13735171410145538e11ed91872faf09/numfreq.hess`
- Analyses: `outputs/analysis/frontier_composition.json`, `outputs/analysis/distance_comparison.json`, `outputs/analysis/imag_mode_character.json`, plus CSV tables
- Analysis programs (reproducible): `code/analyze_frontier.py`, `code/analyze_distance.py`, `code/analyze_imag_modes.py`
- Full structured record: `report/results.json`

## Limitations (also in `report/results.json`)

1. **Truncation.** Hap omits Egan's straps and tert-butyl substituents; the gas-phase model minimum (2.759 Å) is 0.20 Å longer than the experimental contact, and crystal-packing/strap effects are outside the model.
2. **Stationary character of the test points.** The 2.5584 Å constrained job terminated by an ORCA LEANSCF error after 54 cycles (all 54 SCFs converged; the constraint was verified; RMS gradient within tolerance) and the 3.20 Å run reached maxiter 150 without formal convergence. Both are constraint-verified near-minima, **not** verified stationary points; their relative energies are electronic-energy differences only.
3. **Hessian noise floor.** Two |freq| < 30 cm⁻¹ modes remain imaginary with negligible Ir character; the minimum is "converged with caveat", not strictly imaginary-free.
4. **Representation dependence.** Mayer/Löwdin indices and Mulliken-type orbital compositions support comparative statements at fixed method only; no unique bond order is determined.
5. **Spin states.** The triplet comparison is a single-geometry broken-symmetry check; no ordering over all spin states is claimed (explicitly out of scope).
6. **Relativity.** Scalar-relativistic effects enter via def2-ECP(60e); explicit SOC is out of scope.
7. **Withdrawn attempts.** Two pilot input decks failed ORCA validation (unknown keyword; `%rel x2c` + ECP conflict) and were repaired; these exploratory failures are recorded in `results.json`.

## References

- Egan et al., Ir2(iminoxolene) dimer, experimental Ir–Ir 2.5584(4) Å, diamagnetic (as supplied in `data/problem_context.json`; observations, not computed results).
- ORCA 6.1.1, Neese et al.; r2SCAN-3c: Grimme et al., *J. Chem. Phys.* **154**, 064103 (2021); def2-ECP: Andrae/Dolg/Stoll series as cited in the ORCA output.
- xTB 6.7.1 GFN2: Grimme et al.
- Mayer bond order: Mayer, *Chem. Phys. Lett.*; Löwdin populations: Löwdin.
