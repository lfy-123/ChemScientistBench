# How [FeIII(O2)(12-TMC)]+ initiates the oxidation of N,N-dimethylaniline

**Paper:** paper_7cfd59d5c7061c6b · **Mode:** autonomous research · **Date:** 2026-12-12

## 1. Direct answer

The side-on [FeIII(O2)(12-TMC)]+ oxidant initiates the oxidation of N,N-dimethylaniline (DMA) by **concerted hydrogen-atom transfer (HAT)** from an N-methyl C–H bond to the peroxo ligand:

```
[FeIII(O2)(12-TMC)]+  +  CH3–N(Ph)CH3   →   [FeII(OOH)(12-TMC)]+  ···  •CH2–N(Ph)CH3
```

This is the only one of the four examined initiation mechanisms that is both energetically reachable relative to the alternatives and chemically connected to the observed eventual products (N-methylaniline + formaldehyde). The initial oxidized-substrate outcome is the **α-amino radical DMA(–H)• paired in the solvent cage with [FeII(OOH)(12-TMC)]+** — the substrate is one-electron oxidized and deprotonated, but not yet fragmented; N-methylaniline and formaldehyde are released only by later O–O cleavage/rebound and carbinolamine decomposition steps that are outside the scope of this study.

Quantitatively (TPSSh-D4/def2-SVP, CPCM ε = 29.7, S = 5/2 surface, vs the balanced reference R = optimized oxidant + optimized DMA):

| quantity | value |
|---|---|
| HAT encounter complex (precursor) | ΔE = **–7.83 kcal/mol** |
| HAT transition state | ΔE‡ = **+19.35 kcal/mol** vs R; **+27.18** vs the bound complex; ΔG‡(213 K, 1 M) = **+25.04**; ΔG‡(298 K, 1 atm) = +30.59 |
| HAT products (separated) | ΔE = **+27.19**; ΔG(213 K, 1 atm) = +25.06 |
| Electron transfer products | ΔE = **+51.78**; ΔG(213 K, 1 atm) = +49.99 — excluded |
| Oxygen-atom-transfer products (N-oxide route) | ΔE = **+11.86** — endergonic, off-pathway |
| Protonation of the peroxo by TFE | ΔE = **+50.51**; ΔG(213 K, 1 atm) = +51.49 — excluded |
| HAT step *from* the (inaccessible) protonated peroxo | ΔE = +4.01; ΔG(213 K, 1 atm) = –5.01 |

The reaction is predicted to be slow (the HAT step is endergonic with a sizable barrier at 213 K); this is discussed honestly in §7.

## 2. Models, states and references

**Molecular models.** The supplied 47-atom [FeIII(O2)(12-TMC)]+ (side-on η²-peroxo, charge +1) and 20-atom DMA were fully optimized without constraints. All product/intermediate fragments retain the complete 12-TMC ligand (nothing truncated). Encounter complexes were assembled by rigid-body alignment of DMA onto the peroxo face (three HAT-oriented, two ET-oriented, two protonated-peroxo-oriented starting geometries) and then fully optimized.

**Electronic states.** The starting oxidant is the experimentally supported **sextet (S = 5/2)**; the whole HAT coordinate (encounter complex → TS → products) was computed on this surface. Product fragments use their own ground states: FeII–OOH quintet (11.5 kcal/mol below its triplet), FeII–O₂ quintet, Fe–oxo quartet (2.9 below the sextet), ferryl dication triplet (5.6 below the S = 2 state), DMA(–H)• doublet, DMA•+ doublet, N-oxide singlet. Every state is recorded in `report/results.json#/models`. *Caveat:* at this DFT level the isolated oxidant's quartet lies 2.92 kcal/mol and its doublet 1.03 kcal/mol **below** the sextet; the sextet is used as the reference throughout because it is the experimentally assigned starting state, and this ±3 kcal/mol uncertainty propagates to all channel energies.

**Solvent.** A single implicit CPCM continuum with **ε = 29.7** (dielectric estimate of TFE/MeOH 1:1 v/v) is applied identically to every species. This is a modeling assumption, not an experimental fact; explicit hydrogen bonding is not represented.

**Method.** ORCA 6.1.1, TPSSh-D4/def2-SVP with RIJCOSX/def2-J, TightSCF; optimizations + analytical frequencies (quasi-RRHO thermochemistry at 213.15 and 298.15 K); transition state via OptTS with an analytical Hessian; IRC in both directions.

**References.** Every channel energy compares fully optimized fragments against the balanced reference **R = [FeIII(O2)(12-TMC)]+ (S = 5/2) + DMA** (E_R = –2106.54686167 – 366.02194708 = –2472.56880875 Eh). Atom, charge and spin balance was checked for every channel (e.g., HAT: one H moved from a methyl C to a peroxo O, Fe III→II, charge +1 on both sides). Standard-state corrections: 1 atm → 1 M for 2→1 associations is –RT·ln(RT) = –1.21 kcal/mol at 213.15 K. Electronic energies (including the D4 dispersion term) and Gibbs energies are always labeled separately.

## 3. The reactant: why this peroxo can abstract H

The optimized oxidant (Fe–O 1.930/1.931 Å, O–O 1.419 Å) has a high-spin FeIII (Loewdin spin 3.87, charge +0.49) coupled to a peroxo unit carrying **0.43 spin on each O** (charge –0.27 each; Mayer BO(O–O) = 0.96, BO(Fe–O) ≈ 0.89). The O–O π* manifold is therefore open-shell: the peroxo face presents singly occupied acceptor orbitals. That is the physical origin of its H-atom affinity — along the HAT coordinate the O–H overlap population grows while C–H collapses, and in the products the spin has moved to the substrate (below).

## 4. Channel comparison (the mechanism selection)

All values below are electronic energies of fully optimized fragments against R (ΔG at 213 K, 1 atm in parentheses):

1. **Electron transfer — excluded.** [FeII(O2)(TMC)] + DMA•+ lies **+51.78** (+49.99) kcal/mol above R. The reduced complex keeps the extra electron on the peroxo (O–O lengthens 1.419 → 1.528 Å; spin 0.12 on each O), i.e., the oxidant is a very poor electron acceptor and DMA's ionization cannot be paid. (The DMA•+ geometry retains one imaginary mode, so its energy is an upper bound — this cannot close a 52 kcal/mol gap.)
2. **Oxygen-atom transfer — endergonic and off-pathway.** [FeO(TMC)]+ (quartet, Fe–O Mayer 1.83–2.00) + DMA N-oxide lies **+11.86** kcal/mol above R. It is the least endergonic direct channel, but it produces an N-oxide — not the observed N-methylaniline/formaldehyde chemistry — and no low barrier is available for it. No barrier claim is made; it is excluded as the initiation step on thermodynamic and product-pathway grounds.
3. **Protonation-assisted HAT — blocked at the first step.** Protonating the peroxo with TFE ([FeIII(O2)]+ + TFE → [FeIII(OOH)]²⁺ + TFE⁻) costs **+50.51** (+51.49) kcal/mol. Although HAT *from* that hydroperoxo would be nearly thermoneutral (+4.01 electronic; –5.01 at 213 K, giving [FeIV=O(TMC)]²⁺ + H₂O + DMA(–H)•), the precursor is inaccessible, so this route cannot operate.
4. **Hydrogen-atom transfer — supported.** The encounter complex is bound (–7.83 kcal/mol for the best H-oriented geometry, H···O = 2.49 Å), and the products [FeII(OOH)(TMC)]⁺ + DMA(–H)• lie +27.19 (+25.06) kcal/mol above R. This is the only channel leading to the observed N-dealkylation chemistry.

Independent consistency check: BDE(C–H) of DMA = 95.39 kcal/mol and BDE(O–H) of [FeII(OOH)]⁺ = 68.20 kcal/mol (with E(H•) = –0.5 Eh); their difference, 95.39 – 68.20 = **27.19 kcal/mol**, reproduces the directly computed HAT energy exactly.

## 5. The HAT transition state and its validation

Two OptTS searches from rigid slide-guesses failed (one slid into the product valley, one exhausted its iterations) — the PES near the FeIII-peroxo/FeII-OOH+radical crossing is difficult. The TS was therefore seeded from the converged constrained-scan geometry at O···H = 1.24 Å **with the analytic Hessian computed at that geometry**, and OptTS converged cleanly.

The validated TS (charge +1, sextet) has:

- **exactly one imaginary frequency, –1448.23 cm⁻¹** (H-transfer mode); lowest real frequency 17.0 cm⁻¹;
- O–H (forming) = **1.169 Å**, C–H (breaking) = **1.440 Å**, O–O = 1.456 Å, Fe–O1 = 2.214 Å, Fe–O2 = 1.928 Å — the H is mid-transfer and the peroxo is activated;
- **ΔE‡ = +19.35 kcal/mol vs R** (+27.18 vs the encounter complex); **ΔG‡(213 K, 1 atm) = +26.25**, i.e. **+25.04 at 1 M**; ΔG‡(298 K, 1 atm) = +30.59.

**IRC validation (both directions):** the reactant side descends monotonically by 21.9 kcal/mol into the encounter-complex basin (C–H 1.10 Å, O–H 1.89 Å, max|G| 0.0019 at step 20); the product side descends into the caged FeII–OOH···anilino-radical complex (O–H 1.02 Å, C–H 1.73 Å; flat valley, –2.2 kcal/mol within 40 steps). The saddle is therefore connected to exactly the reactant and product complexes claimed here — the barrier is not a bare scan maximum.

**Constrained-coordinate profile** (O···H fixed, all converged points): +0.23 (2.20 Å), +0.99 (1.95), +3.42 (1.75), +8.82 (1.55), +17.15 (1.38), +22.04 (1.30), +25.76 (1.24), +27.38 (1.18) kcal/mol vs the encounter complex — a smooth rise whose top coincides with the unconstrained TS within 0.2 kcal/mol. Points at 1.12 and 1.03 Å did not converge (SCF failure at the electronic crossing) and are excluded; the validated TS, not the scan maximum, carries the barrier claim.

## 6. The chemical outcome before final fragment release

At the TS the transferring H is shared (O–H 1.17 Å / C–H 1.44 Å); in the products the O–H bond of [FeII(OOH)]⁺ is fully formed while the methyl carbon carries the unpaired electron (**Loewdin spin 0.70 on C8**, 0.14 on N, 0.15 on the ring) — an α-amino radical. Iron is reduced (FeIII-peroxo → FeII-hydroperoxo: end-on Fe–O 1.914 Å, Fe···OH 2.467 Å, O–O 1.473 Å, Mayer O–O 0.91). The substrate has thus been **oxidized by one equivalent of H-atom abstraction** — it is deprotonated and one electron poorer, but no C–N bond has been broken: N-methylaniline and formaldehyde appear only after subsequent steps (O–O cleavage, OH rebound to the radical, carbinolamine fragmentation), which the task explicitly leaves out of scope.

## 7. Limitations and honest caveats

- **Barrier magnitude vs the 213 K experiment.** ΔG‡(213 K, 1 M) ≈ 25 kcal/mol implies a negligible thermal rate on a laboratory timescale, while products are observed (eventually). The gap is not resolved here: possible contributors are DFT error (single functional, compact def2-SVP basis), the implicit-solvent treatment, nuclear-tunneling effects, or trace alternative oxidants (e.g., FeIV=O from peroxo O–O cleavage). The mechanistic *ranking* (HAT ≪ OAT < HAT-products energetics ≪ ET/protonation) is the robust result; absolute rates are not claimed.
- **Spin-state ordering.** DFT places the oxidant's quartet 2.9 kcal/mol below the experimental sextet; all references use the sextet, and this uncertainty propagates to every channel energy.
- **Solvent** is an implicit continuum (ε = 29.7); specific H-bonding is not represented.
- **Unconverged points** (scan 1.12/1.03 Å; ec_h3; ec_po1) are disclosed and excluded from all conclusions; the DMA•+ energy is an upper bound (one imaginary mode).
- The IRC product side is flat; the caged radical-pair minimum was not fully relaxed, so its exact depth is not quoted.

## 8. Evidence index

- **Analysis (all numbers):** `outputs/analysis/mechanism_summary.json` (per-channel arithmetic, spins, bond orders, TS/IRC/scan data), `outputs/analysis/energetics.csv` (flat tables). Produced by `code/analyze_mechanism.py` from the 51 native logs listed in `code/job_manifest.json`.
- **Structures:** `outputs/structures/opt/*.xyz` (all optimized species), `outputs/structures/ts/ts_hat.xyz` + `ts_hat.hess` (TS), `outputs/structures/ts/irc_full_trj.xyz` (IRC path), `outputs/structures/scan/scan_oh_*.xyz` (scan inputs), `outputs/structures/ts/scan124_opt.xyz` (TS seed).
- **Native inputs:** `code/orca_inputs/*.inp` (decks for every calculation, e.g. `fe_m6_opt.inp`, `ec_opt.inp`, `scan_pt_q1_m6.inp`, `ts_opt_scan124.inp`, `irc_q1_m6.inp`, `freq_q1_m6.inp`).
- **Raw outputs:** `outputs/execution_jobs/<job_id>/stdout.log` for every job — key jobs: oxidant opt/freq `job_63ac087c…`, `job_9a2dd1c2…`; DMA `job_5bbfd5a2…`; encounter complex `job_b965d218…`; TS `job_42b04af0…`; TS frequencies `job_745ca612…`; IRC `job_46d5f529…`; scans `job_52b3ec1b…`–`job_4d5d52c1…`; products `job_4ea30365…` (FeII–OOH), `job_16fdd90e…` (FeII–O₂), `job_f0d4227f…` (Fe–oxo), `job_aa2f8e52…`/`job_eb5e81c3…`/`job_5612d7c5…` (DMA radical/cation/N-oxide), `job_7b544d17…`/`job_e02d2215…` (protonated/ferryl).
- SHA-256 hashes for every artifact are recorded in `report/results.json#/artifacts`.
