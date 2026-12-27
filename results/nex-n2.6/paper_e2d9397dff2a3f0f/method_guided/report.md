# Local mechanism of N-N bond formation between the Ru-bda nitride and NH3

## Direct answer

Within the tested local model (intact RuC22H16N5O4+ Ru-bda nitride + NH3, MeCN, 298 K, 1 M standard state), N-N bond formation is best accounted for by ligand-assisted N-O opening of the closed nitride, not by direct NH3 attack. The closed form caps its nitride with a bda carboxylate oxygen (N-O 1.408 A, Mayer BO 0.79), which blocks approach of NH3: direct attack must climb +19.52 kcal/mol (dG‡_direct, bimolecular 1 M reference) and lands on an endergonic (+6.37 kcal/mol) dead-end adduct. Cleaving that N-O bond instead costs only +4.70 kcal/mol (dG‡_open) and exposes a terminal Ru-nitride (Ru-N 1.570 A, BO ~2.7); from there NH3 capture is electronically downhill along the whole relaxed N...N scan, gives a weak adduct (-1.21 kcal/mol) and a diazenido/hydrazido product at -27.89 kcal/mol relative to separated open nitride + NH3, with the NH3 proton transferred to the same carboxylate O13 (O-H 0.971 A, BO ~0.82) so the net +1 charge is conserved. The ligand therefore plays two roles: the carboxylate O gates access to the nitride (its N-O bond is the bond being opened), and after N-N formation the carboxylate accepts the proton that completes the diazenido product. The preference is decisive (~15 kcal/mol of Gibbs activation) and robust to the ~1-3 kcal/mol method error.

## What was computed

- Chemistry: the intact RuC22H16N5O4+ Ru-bda nitride model (bda(2-), two pyridines, fifth N = nitride) plus neutral NH3 in MeCN at 298.15 K; net charge +1 throughout; 1 mol/L solution standard state.
- Levels: PBE0-D3BJ/def2-SVP (def2/J, RIJCOSX, CPCM(MeCN), TightSCF) optimizations + analytic frequencies; PBE0-D3BJ/def2-TZVP single points on the SVP geometries; triplet single points as spin checks; relaxed coordinate scans; OptTS saddles.
- Gibbs convention: G(1 M) = E(TZVP) + [G(1 atm, SVP freq) - E(SVP)] + RT ln(24.446) = E(TZVP) + thermal + 1.894 kcal/mol per species. Electronic refinement, thermal correction and concentration correction are kept as separate auditable terms in `outputs/execution_jobs/job_f0728e77b58c48c7a5fe01e047938172/outputs/analysis/final_analysis.json`.
- Barriers per the route definition: dG‡_open = G(TS_open) - G(A_closed); dG‡_direct = G(TS_direct) - G(A_closed) - G(NH3) (bimolecular reference).

## Gibbs energy diagram (1 M, TZVP//SVP)

| species | G (Eh) | Gibbs energy vs its own reactant reference (kcal/mol) | imag. modes |
|---|---|---|---|
| A_closed (closed nitride) | -1516.144322 | 0.00 (closed-route reference) | 0 |
| A_open (terminal nitride) | -1516.148081 | -2.36 vs A_closed (open-route reference) | 0 |
| NH3 | -56.503398 | (separated co-reactant) | 0 |
| TS_open (N-O opening) | -1516.136834 | +4.70 vs A_closed (unimolecular) | 1 |
| TS_direct (direct attack) | -1572.616619 | +19.52 vs A_closed + NH3 (bimolecular) | 1 |
| adduct (N-N, pre-PT) | -1572.653409 | -1.21 vs A_open + NH3 | 0 |
| P_onward (diazenido product) | -1572.695926 | -27.89 vs A_open + NH3 (-30.25 vs A_closed + NH3) | 0 |
| P_direct (direct product) | -1572.637573 | +6.37 vs A_closed + NH3 | 0 |

## Arithmetic (explicit)

- dG‡_open = G(TS_open) - G(A_closed) = (-1516.136834) - (-1516.144322) Eh = 4.70 kcal/mol.
- dG‡_direct = G(TS_direct) - G(A_closed) - G(NH3) = (-1572.616619) - (-1516.144322) - (-56.503398) Eh = 19.52 kcal/mol.
- Decomposition of dG‡_direct: TZVP electronic refinement +9.2 kcal; thermal/entropic term from SVP frequencies +12.2 kcal; net 1 M standard-state term -1.894 kcal (two corrections in the reference, one in the TS).
- G(A_closed) - G(A_open) = +2.36 kcal/mol (open terminal nitride lower); electronic-only (TZVP) difference +1.38 kcal/mol.
- Onward product: G(P_onward) - G(A_open) - G(NH3) = -27.89 kcal/mol; direct product: G(P_direct) - G(A_closed) - G(NH3) = +6.37 kcal/mol.
- Triplet gaps: closed +17.6 kcal/mol, open +49.7 kcal/mol (singlets are ground states).
- 1 M correction per species: RT ln(24.446) = 1.894 kcal/mol.

## Mechanistic evidence

1. **Closed vs open starting structure.** The closed form is a genuine minimum with a real N-O bond to the carboxylate (N-O 1.408 A, Mayer BO 0.79); the open form is a terminal nitride (Ru-N 1.570 A, BO 2.67, no N-O contact). The open form is 2.36 kcal/mol lower at 1 M, so both are chemically accessible.
2. **N-O opening (route A).** TS_open (one imaginary mode at the converged geometry) lies +4.70 kcal/mol above the closed form and connects to the open nitride (N-O: 1.408 A closed -> 2.171 A saddle -> 2.421 A open).
3. **Onward capture (route A).** The relaxed N...N scan from A_open + NH3 is downhill at every point (electronic profile, kcal/mol: -2.4, -2.2, -2.0, -9.0, -9.4, -10.2, -11.6, -13.6, -16.2, -19.2, -21.8, -23.1); the N-N bonded adduct is a minimum at -1.21 kcal/mol and the proton-transferred diazenido product at -27.89 kcal/mol (N-N 1.246 A, BO 1.59; O13-H 0.971 A, BO 0.82).
4. **Direct attack (route B).** The relaxed scan on the closed form rises to ~+4.4 kcal (electronic, SVP) near N...N 2.17 A; refinement gives TS_direct (N-N 2.052 A, BO 0.30; N-O weakened 0.79 -> 0.78) at dG‡_direct = +19.52 kcal/mol. Its product P_direct is endergonic (+6.37 kcal/mol) and keeps the N-O bond - a dead end.
5. **Ligand role (atom-resolved).** Carboxylate O13: caps the nitride in A_closed (N-O bond 0.79), is the bond broken in TS_open, and accepts the NH3 proton in P_onward (O13-H 0.971 A, BO 0.82); Mulliken charge of O13 goes from -0.105 (closed) to -0.333 (product). Carboxylate O25 keeps the Ru-O anchor throughout (Ru-O BO 0.60 -> 0.56). Nitride N1 Mulliken charge -0.305 (closed) vs -0.124 (open).

## Validation

- All six minima: zero imaginary frequencies (see `outputs/execution_jobs/job_f0728e77b58c48c7a5fe01e047938172/outputs/analysis/final_analysis.json`, `thermo.*.n_imag`).
- Both saddles: exactly one imaginary frequency; TS_direct re-verified by a standalone frequency job at the converged geometry after the original OptTS job was killed during its final Hessian.
- Spin: triplet SP checks put triplets +17.6 / +49.7 kcal/mol above the singlets.
- Composition/charge: every species matches the route-required inventory (RuC22H16N5O4+ for closed/open/TS_open; RuC22H19N6O4+ for TS_direct/adduct/products), all charge +1, singlet.
- Standard state: identical 1 M convention for all species and both routes; electronic, thermal and concentration terms kept separate.

## Failed / unresolved work (kept honest)

- `job_e1a7f9d4` (direct OptTS+IRC): IRC segment crashed (segfault) - IRC confirmation is **not** available; saddle connectivity rests on relaxed scans + frequencies.
- `job_d6f601e2` (direct OptTS v2): wandered to a dissociated state, cancelled.
- `job_537f1c1c` (direct OptTS+freq refinement): optimization converged and frequencies printed at the starting geometry, but the job was killed during the final Hessian; the converged geometry was retained and the frequency analysis redone as `job_975c6a97`.
- `job_d97e39af` (ScanTS on N-O): crashed in its internal TS phase; replaced by manual scan + OptTS.
- `job_fc25cd79` (analysis v1): crashed on a float-parsing bug; fixed and rerun.
- No Gibbs saddle was located for the adduct -> product proton-transfer step; the downhill scan supports but does not prove a barrierless Gibbs path.

## Artifacts

- Optimized geometries (xyz): `outputs/execution_jobs/job_42dcca64bcec48f1b300351a58d2f0a2/optfreq_A_closed2.xyz`, `outputs/execution_jobs/job_a8d073d008fc41499947f6dda702901c/optfreq_A_open.xyz`, `outputs/execution_jobs/job_f6f0a0e79485454a99771cada53cb0df/opts_ts_open.xyz`, `outputs/execution_jobs/job_537f1c1c52ac40ad8ce786730169c4a3/opts_ts_direct.xyz`, `outputs/execution_jobs/job_56d83a88057d41b3857b17c07c2c0c69/optfreq_adduct.xyz`, `outputs/execution_jobs/job_62131a9fc3744131bf3e324f0966893c/optfreq_product2.xyz`, `outputs/execution_jobs/job_af9ca3251dfc4266a7834555913f30da/optfreq_P_direct.xyz`
- Key logs: `outputs/execution_jobs/job_*/stdout.log` (opt+freq, TZVP SP, scans, triplets; job ids in `report/results.json` records)
- ORCA input decks: `code/orca/*.inp`
- Analysis: `outputs/execution_jobs/job_f0728e77b58c48c7a5fe01e047938172/outputs/analysis/final_analysis.json`, `outputs/execution_jobs/job_f0728e77b58c48c7a5fe01e047938172/outputs/analysis/energy_table.md` (job job_f0728e77b58c48c7a5fe01e047938172)
- Full hash-keyed manifest: `report/results.json` -> `artifact_manifest`

## Limitations

- Local model only: no electrochemical interface, no electrode potential, no full catalytic cycle, turnover frequency or N2 yield.
- Implicit CPCM(MeCN) solvation; explicit hydrogen bonding of NH3 to solvent or carboxylate not modeled.
- Harmonic quasi-rigid-rotor thermochemistry at 298.15 K; the low-frequency modes of the loose adduct make its Gibbs correction the least secure number.
- 1 M standard state applied as the ideal RT ln(24.446) correction per species; activities are not modeled.
- Only singlet states characterized in detail; triplet checks confirm singlet ground states but no open-shell reaction path was traced.
- Conformer space restricted to the chemically distinct closed/open isomers and their lowest found conformers.
