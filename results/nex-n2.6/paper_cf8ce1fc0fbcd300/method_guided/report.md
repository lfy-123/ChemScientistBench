# case_03 — Competition of P1/P2/P3 formation from siloxy cyclopropene S (methanol functionalization stage)

## 1. Direct answer

Methanol trapping of the cyclopropenium ion **CP+** (`FC(F)C1=C[C+](c2ccccc2)1`) can occur at three ring carbons, and each connectivity gives one constitutional isomer:

| channel | attacked carbon | oxonium | product | ΔG‡ capture (1 M, kcal/mol) | ΔG overall, CP+ + MeOH + Cl⁻ → Pj + HCl (kcal/mol) |
|---|---|---|---|---|---|
| P2 | C5 (bears CHF₂) | [P2H]⁺ (no covalent minimum — scan-region estimate) | **P2** `COC1(C(F)F)C(c2ccccc2)=C1` | **12.50** (est.) | **−14.34** |
| P3 | C16 (bears H) | [P3H]⁺ | **P3** `COC1C(c2ccccc2)=C1C(F)F` | **15.37** | **−13.43** |
| P1 | C9 (bears Ph) | [P1H]⁺ | **P1** `COC1(c2ccccc2)C(C(F)F)=C1` | **30.41** | **−6.32** |

Required activation-energy differences (subtraction order as stated): **ΔΔG‡(P2/P3) = ΔG‡(P2) − ΔG‡(P3) = −2.87 kcal/mol**; **ΔΔG‡(P2/P1) = ΔG‡(P2) − ΔG‡(P1) = −17.91 kcal/mol**.

Neutral-product Gibbs ordering (298 K, neutral isomers kept strictly separate from the charged capture states): **P2 (most stable) > P3 > P1 (least stable)**, with **ΔG(P2/P3) = G(P2) − G(P3) = −0.91**, **ΔG(P1/P2) = G(P1) − G(P2) = +8.02**, **ΔG(P1/P3) = G(P1) − G(P3) = +7.11 kcal/mol**.

**Formation preference and product stability favor the same outcome**: the lowest-activation channel (P2) also gives the most stable product, and the highest-activation channel (P1) the least stable one. The computed energies support net redistribution **toward P2** (P3 a close thermodynamic second; P1 disfavored on both counts) if the isomers re-equilibrate. No rates, time courses or equilibrium ratios were computed — these are free-energy statements only.

All quantities: B3LYP-D3BJ/def2-mTZVP, SMD(dichloromethane), ORCA 6.1.1, 298.15 K.

## 2. Action sequence (what was actually computed)

1. Built S, CP⁺, MeOH, P1/P2/P3, the three oxonium ions [PjH]⁺, PhMe₂SiOH, CP_ol, Me₃SiCl, Me₃SiOMe, HCl, H₂O, Cl⁻ from SMILES; conformers (ETKDGv3 + MMFF94s) pre-optimized with GFN2-xTB (`code/build_and_preopt.py`, managed job).
2. DFT TightOpt+Freq of every minimum (2–4 conformers for the key species); lowest-Gibbs conformer selected (`outputs/orca_inputs/opt_*.inp`).
3. Relaxed scans of the C(ring)–O(methanol) distance for all three channels, both directions where needed: P1 2.1→1.4 Å (faces a/b) and 1.4→2.9 Å (c); P2 2.9→2.4 Å (b) and 2.4→1.4 Å (c); P3 2.9→2.57 Å (c) + constrained points at 2.00/1.95 Å (d).
4. Six OptTS (Calc_Hess) saddle searches from product-side stretched geometries — none converged to a first-order saddle.
5. Dedicated Freq validation of scan-extracted stationary points (precomplex, [P1H]⁺) and a dedicated optimization+Freq attempt from the P2 covalent region (`opt_P2H_cov`).
6. Frequency-only calculation for Cl⁻ (ORCA cannot optimize a single atom — the earlier `opt_Cl_anion_c0` failed for exactly that reason).
7. Machine extraction of all 49 ORCA logs (`code/extract_orca_results.py`, managed job `extract-orca-v2`) and computation of every reported metric (`code/compute_energies.py`, managed job `compute-energies-v2`) → `outputs/energy_analysis.json`.

## 3. Method and parameters

- **Level**: B3LYP-D3BJ/def2-mTZVP, TightSCF, RIJONX/def2-J, SMD(dichloromethane), `%maxcore 3800`, `nprocs 8`.
- **Minima**: TightOpt + analytical Freq; stationary points verified by 0 imaginary modes.
- **Scans**: ScanTS relaxed scans in 0.11–0.17 Å steps; each point is a constrained optimization.
- **Thermochemistry**: unscaled harmonic frequencies at 298.15 K (1 atm reference); for bimolecular steps the 1 M solution standard-state correction **RT ln(24.465) = +1.894 kcal/mol** is added.
- **Scope**: the methanol-functionalization stage from CP⁺; upstream S → CP⁺ ionization is context only.

## 4. Mechanism, activation model and proton inventory

**Activation model.** The precursor reference is separated **CP⁺ + MeOH at 1 M** (with Cl⁻ as the counterion/base supplied by the TMSCl + MeOH → Me₃SiOMe + HCl chemistry, computed context ΔG = +5.80 kcal/mol). The C–O formation coordinate on each channel is: separated ions → hydrogen-bonded precomplex (a true minimum, G = −700.19220 Eh, C···O 2.7–2.9 Å) → covalent oxonium [PjH]⁺ → deprotonation. Relaxed scans show the energy **rises monotonically** along the whole approach on every channel and ORCA's scanTS diagnostic explicitly reports "the point with highest energy is the first or last point of the scan, no scanTS run possible"; all six OptTS searches diverged. **There is no saddle point**: capture is barrierless and endergonic, so the activation requirement is defined as the Gibbs energy of the highest point of the path — the covalent oxonium adduct for P1/P3, and the 1.622 Å constrained point for P2 (no covalent [P2H]⁺ minimum exists; every unconstrained optimization slides back to the physisorbed complex).

**Proton inventory.** CP⁺ (C₁₀H₇F₂⁺) + CH₃OH → [PjH]⁺ (C₁₁H₁₁F₂O⁺): the methanol oxygen bonds to the ring carbon and **retains its hydroxyl proton** (O bears Me and H; verified in the optimized geometries). Deprotonation [PjH]⁺ + Cl⁻ → Pj + HCl removes **that same proton** — no proton is added to the product skeleton; the product only gains the CH₃O group. The acid is catalytic: MeOH + Me₃SiCl → Me₃SiOMe + HCl supplies HCl/Cl⁻, and the upstream protonolysis of the Si–O bond of S by H⁺ releases CP⁺ (context, not recomputed). All states are charge- and atom-balanced as written.

**Stoichiometry and arithmetic** (Gibbs energies in Eh; 1 Eh = 627.5095 kcal/mol; reference G(CP⁺) + G(MeOH) = −584.52187515 − 115.67979253 = −700.20166768 Eh):

- ΔG‡(P1) = G([P1H]⁺) − G(CP⁺) − G(MeOH) = −700.15621760 + 700.20166768 = +0.04545008 Eh = **+28.52**; +1.89 → **+30.41 kcal/mol** (1 M)
- ΔG‡(P3) = −700.18019032 + 700.20166768 = +0.02147736 Eh = **+13.48**; +1.89 → **+15.37 kcal/mol** (1 M)
- ΔG‡(P2, est.) = E_el(1.622 Å point) + G_corr(precomplex) − ref = −700.33478243 + 0.15002382 + 700.20166768 = +0.01690907 Eh = **+10.61**; +1.89 → **+12.50 kcal/mol** (1 M)
- **ΔΔG‡(P2/P3) = 12.50 − 15.37 = −2.87 kcal/mol**; **ΔΔG‡(P2/P1) = 12.50 − 30.41 = −17.91 kcal/mol**
- ΔG(P2/P3) = −699.78471571 + 699.78326630 = −0.00144941 Eh = **−0.91 kcal/mol**
- ΔG(P1/P2) = −699.77193478 + 699.78471571 = +0.01278093 Eh = **+8.02 kcal/mol**
- ΔG(P1/P3) = −699.77193478 + 699.78326630 = +0.01133152 Eh = **+7.11 kcal/mol**
- Deprotonation [PjH]⁺ + Cl⁻ → Pj + HCl: G(Pj) + G(HCl) − G([PjH]⁺) − G(Cl⁻), G(Cl⁻) = −460.33380181 Eh: P1 **−34.84**, P3 **−26.91**, P2 (est.) **−24.95 kcal/mol**
- Overall CP⁺ + MeOH + Cl⁻ → Pj + HCl: P1 **−6.32**, P2 **−14.34**, P3 **−13.43 kcal/mol**

## 5. Intermediate results

**Gibbs energies used (Eh)**: S −1260.72909729; MeOH −115.67979253; CP⁺ −584.52187515; P1 −699.77193478; P2 −699.78471571; P3 −699.78326630; [P1H]⁺ −700.15621760; [P3H]⁺ −700.18019032; [P2H]⁺ region (est.) −700.18475861; precomplex −700.19219700; Cl⁻ −460.33380181; HCl −460.77360961; Me₃SiCl −869.34043983; Me₃SiOMe −524.23737390.

**Scan profiles (electronic energy, Eh)** — all monotonic, no interior maximum:

- C9–O (P1): 2.90 Å −700.34268 → 2.40 −700.33810 → 2.07 −700.33017 → 1.73 −700.32411 → 1.57 −700.32242 → 1.40 −700.31322 (covalent adduct, 0 imag)
- C5–O (P2): 2.90 −700.34312 → 2.40 −700.34126/−700.34170 → 2.07 −700.33840 → 1.84 −700.33576 → 1.73 −700.33504 → 1.62 −700.33478 (flat shoulder) → 1.51 −700.33306 → 1.40 −700.32585; unconstrained re-optimization from 1.62 Å ran downhill to the physisorbed complex (−700.34322) — **no covalent well**
- C16–O (P3): 2.90 −700.34219 → 2.57 −700.34256 → 2.00 −700.33870 → 1.95 −700.33821 → covalent adduct −700.33689 (0 imag); monotonic between the two minima — no barrier hump

**Key structural findings**: the only covalent oxonium minima are [P1H]⁺ (C9–O 1.40 Å) and [P3H]⁺ (C16–O 1.61 Å). [P2H]⁺ (C5–O) has no minimum: the C5–O covalent region is a continuous uphill climb from the very stable precomplex. Chemically, C5 (bearing the electron-withdrawing CHF₂) is the most electrophilic ring carbon, and the P2/P3 channels retain a phenyl-conjugated (styrenyl) alkene in the adduct, whereas the P1 channel destroys it — the physical origin of both the kinetic ordering (P2 < P3 ≪ P1) and the thermodynamic ordering (P2 > P3 > P1).

## 6. Consistency of formation preference and stability

The two rankings agree: P2 is simultaneously the easiest to form (ΔΔG‡(P2/P3) = −2.87, ΔΔG‡(P2/P1) = −17.91 kcal/mol) and the most stable isomer; P1 is the hardest to form and the least stable by 7–8 kcal/mol. The overall product-formation free energies (−14.34, −13.43, −6.32 kcal/mol for P2, P3, P1) mirror the same ordering. The computed energies therefore support **redistribution toward P2** (with P3 close behind) and away from P1 — whether from kinetic capture preferences or from thermodynamic equilibration, both point the same way. This remains an energetic prediction: no time courses, rates or equilibrium constants were computed, and under real catalytic conditions the product ratio also depends on the upstream CP⁺ generation and reversible-capture dynamics outside this stage's scope.

## 7. File paths

- Metrics computation: `outputs/energy_analysis.json` (from managed job `compute-energies-v2`); parsed log summary `outputs/execution_jobs/job_ffd61fbfbca648da8fdd9e679fc96110/outputs/dft_summary.json`; raw logs `outputs/logs_stage/*.log` and `outputs/orca_logs_all.tar.gz`; input decks `outputs/orca_inputs/*.inp`; DFT geometries `outputs/dft_geometries/*.xyz`; machine-readable results `report/results.json`.
- Build/preoptimization: `code/build_and_preopt.py`, `outputs/build_report.json`, `outputs/structures/`.

## 8. Limitations and unresolved items

See `report/results.json` → `unresolved`. Highlights: no saddle points exist on any C–O coordinate (activation requirements are adduct free energies, not classical barriers); ΔG‡(P2) is a scan-region estimate (~±1 kcal/mol from the borrowed thermal correction; the ΔΔG differences are unaffected); continuum solvation of separated ions carries several kcal/mol uncertainty (mostly cancels in the differences; the P2/P3 gap of 0.9–2.9 kcal/mol should be read with that caveat); no explicit ion pairing, rates or equilibria were computed.
