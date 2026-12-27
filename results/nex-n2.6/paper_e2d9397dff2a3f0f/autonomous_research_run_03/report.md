# N–N bond formation between the Ru–bda nitrido complex and NH₃: local mechanism and ligand role

**Paper:** `paper_e2d9397dff2a3f0f` · **Schema:** `batch4.open_research.v2` · **Date:** 2026-12-12
**Model:** ORCA 6.1.1, PBE0-D4/RIJCOSX, def2-SVP(light) + def2-TZVP(Ru) + def2-ECP(28e), def2/J, CPCM(acetonitrile), grid 5; NumFreq thermochemistry at 298.15 K; 1 M standard-state corrections for association steps.

---

## 1. Research question

What local molecular chemistry can support N–N bond formation between the supplied nitrogen-containing
Ru–bda complex (RuC₂₂H₁₆N₅O₄⁺) and NH₃ in MeCN at 298.15 K, and what role can be established for the
ligand environment?

## 2. Executive answer

1. **Starting state.** The supplied composition is the seven-coordinate **κ⁴ Ru(VI) terminal nitrido**
   [Ru(N)(bda)(py)₂]⁺ closed-shell singlet. Bookkeeping fixes the identity: 16 H = bda (6H) + 2 pyridine
   (10H), so the fifth nitrogen is a bare nitrido; Ru is formally +6 (d²). Evidence: Ru≡N 1.571 Å with
   Mayer bond order 2.57; triplet state +27.6 kcal/mol; UKS checks give ⟨S²⟩ = 0 and reproduce the RKS
   energy. The bda carboxylate arm is **hemilabile**: the κ³ (arm-detached) isomer lies only **+1.2 kcal/mol**
   above κ⁴ in Gibbs energy.

2. **Mechanism (selected).** N–N bond formation with NH₃ proceeds by an **outer-sphere, proton-coupled**
   route: NH₃ hydrogen-bonds to a free bda carboxylate oxygen (reactant complex, N···N 3.918 Å, H···O
   2.174 Å, ΔG_bind +1.9 kcal/mol at 1 M), then its N couples to the electrophilic nitrido N **while one
   N–H proton transfers to that same carboxylate O**, giving the Ru–diazenido [Ru(NNH₂)(bda-H)(py)₂]⁺
   (N–N 1.248 Å, Ru–N(inner) 1.914 Å, O–H 0.975 Å, 0 imaginary modes) — **−42.8 kcal/mol** below the
   reactant complex electronically (−38.9 kcal/mol Gibbs vs separated reactants at 1 M; −40.8 kcal/mol
   at def2-TZVP(all)).

3. **Barrier.** The N–N coupling step is **essentially barrierless (association-controlled)**: the highest
   relaxed point on the N–N approach is only **+2.9 kcal/mol** above the reactant complex (upper bound —
   that scan point was not fully converged), and an independent UKS constrained-optimization branch gives
   ≤ +1.4 kcal/mol in the overlapping region. No frequency-verified saddle exists to report: the entrance
   channel is an ultra-flat plateau (an OptTS drifted back toward the reactant), and SCF root-flipping
   corrupted TS-region gradients. The barrier is therefore reported as a **bounded upper bound**, not a
   saddle-based ΔG‡.

4. **Excluded alternatives.** H-atom transfer (Ru–imido + NH₂•) is endergonic by **+52.5 kcal/mol** —
   excluded. The non-proton-transferred NNH₃ product lies **+28.0 kcal/mol** above the diazenido — the
   proton transfer is what makes N–N coupling exergonic. An inner-sphere route via prior carboxylate
   dissociation is unnecessary: the outer-sphere path is already barrierless, and the κ³ open-site isomer
   (+1.2 kcal/mol) only modulates the entrance channel (a κ³-like swung-out branch was located +6
   kcal/mol above the lowest path at N–N = 2.18 Å).

5. **Ligand role (atom-resolved).** (i) The **bda carboxylate oxygen is the intramolecular proton
   acceptor**: it hydrogen-bonds the incoming NH₃ (H···O 2.174 Å in the reactant complex) and receives
   its proton in the product (O–H 0.975 Å); deleting that transfer costs +28 kcal/mol. (ii) The
   **hemilabile carboxylate arm** flattens the entrance channel (κ³/κ⁴ near-degeneracy), allowing NH₃ to
   pre-associate without a barrier. (iii) The nitrido N itself is **electrophilic** (Mulliken charge ≈ 0,
   Ru +0.70): the Ru(VI)≡N unit accepts the nucleophilic attack, consistent with the late-metal nitrido
   polarity.

## 3. Starting structure and electronic description (Required result 1)

| Quantity | Value | Source |
|---|---|---|
| Ru≡N(nitrido) | 1.5709 Å | κ⁴ opt (`nitrido_k4_opt.xyz`) |
| Mayer BO Ru–N(nitrido) | 2.566 | Mayer population analysis |
| Mulliken charge N(nitrido) | −0.02 (Ru +0.70) | Mayer/Mulliken analysis |
| Ru–N(bda pyridyl) | 2.43 Å, BO 0.32 (weak) | κ⁴ opt |
| Ru–O(carboxylate) | 2.12 Å, BO 0.59 | κ⁴ opt |
| Singlet→triplet gap | +27.55 kcal/mol | separate triplet opt |
| κ³–κ⁴ Gibbs gap | +1.22 kcal/mol | NumFreq both isomers |
| ⟨S²⟩ (UKS, 3 geometries) | 0.000000 | root diagnostics |

The κ³ isomer has Ru–N(nitrido) 1.771 Å (nitrido lone-pair character grows when the arm detaches) —
chemically consistent with hemilability, but the resting state is κ⁴.

## 4. Mechanism tests (Required result 2)

**Candidate set** (fixed a priori): **H-A** outer-sphere NH₃ attack + concerted proton transfer to a
carboxylate; **H-B** H-atom transfer to the nitrido (imido + NH₂•); **H-C** inner-sphere after ligand
dissociation.

| Test | Result | Verdict |
|---|---|---|
| H-A: relaxed N–N scan (3.92 → 2.66 Å) | rises 0 → +2.9 kcal/mol (monotonic, gentle) | viable, tiny barrier |
| H-A: UKS constrained points (2.44/1.90/1.65/1.44 Å) | +0.07 / +1.35 / −2.08 / −26.64 kcal/mol | viable; collapse into product well |
| H-A: diazenido product (N–N 1.248 Å, PT to carboxylate) | −42.8 kcal/mol vs RC; 0 imaginary modes | thermodynamic sink |
| H-B: imido + NH₂• vs nitrido + NH₃ | +52.5 kcal/mol | **excluded** |
| H-B′: non-PT NNH₃ product vs diazenido | +28.0 kcal/mol | excluded as primary product |
| H-C: κ³ gap / open-site binding | +1.2 kcal/mol; outer-sphere already barrierless | unnecessary for N–N coupling |
| TS characterization | OptTS plateaued +0.8…+2.9 kcal/mol, drifted back to reactant; SCF root flip at cycle 14 | saddle not characterizable → bounded barrier |

**N–N formation path (relaxed, electronic energies vs reactant complex):**

| N–N (Å) | ΔE (kcal/mol) | Method |
|---|---|---|
| 3.918 | 0.00 | RC optimum (κ⁴, NH₃ H-bonded) |
| 3.708 | +0.08 | RKS relaxed scan |
| 3.498 | +0.22 | RKS relaxed scan |
| 3.289 | +0.51 | RKS relaxed scan |
| 3.079 | +1.07 | RKS relaxed scan |
| 2.869 | +1.69 | RKS relaxed scan |
| 2.659 | +2.92 (upper bound; unconverged) | RKS relaxed scan (cancelled) |
| 2.442 | +0.07 | UKS constrained opt (independent branch) |
| 2.177 | +6.1 (κ³-like side branch) | UKS constrained opt (cancelled) |
| 1.899 | +1.35 | UKS constrained opt |
| 1.648 | −2.08 (proton already on carboxylate) | UKS constrained opt |
| 1.438 | −26.64 | UKS constrained opt |
| 1.248 | −42.77 | product optimum (0 imaginary) |

At N–N = 1.648 Å the proton has already transferred (O–H 0.975 Å) and the energy is already below the
reactant complex: **N–N bond formation and proton transfer are concerted and downhill**.

**Thermochemistry (298.15 K):** ΔG_bind(RC) = +3.81 kcal/mol (1 atm) / **+1.92 kcal/mol (1 M)**;
ΔG(RC → product) = −40.76 kcal/mol (1 atm); overall vs separated reactants: −36.96 kcal/mol (1 atm) /
**−38.85 kcal/mol (1 M)**; TZVP(all) electronic reaction energy −40.82 kcal/mol (basis-check consistent).

**SCF root-flip note (diagnostic integrity).** The RKS scan jumped +54 kcal/mol at N–N = 2.44 Å. UKS
single points at the exact flipped geometry restored the ground root (−1571.3890 Eh, ⟨S²⟩ = 0), proving a
numerical SCF artifact; all TS-region work was therefore done with UKS + TightSCF. The OptTS nevertheless
drifted back toward the reactant plateau and the SCF flipped again at cycle 14, so the TS search was
abandoned in favor of the bounded barrier statement above.

## 5. Ligand environment role (Required result 3)

* **Proton acceptor.** The bda carboxylate that hydrogen-bonds the incoming NH₃ accepts the transferred
  proton (H···O 2.174 Å → O–H 0.975 Å). Without this transfer (NNH₃ isomer) the product is +28.0
  kcal/mol higher: the ligand is not a spectator — it chemically enables exergonic N–N coupling.
* **Hemilabile arm.** κ³/κ⁴ near-degeneracy (+1.2 kcal/mol) flattens the entrance channel and permits
  barrierless pre-association; a κ³-like swung-out branch exists +6 kcal/mol above the lowest path at
  N–N = 2.18 Å (locally trapped arrangement).
* **Electronic activation.** Ru(VI) pulls electron density through the nitrido (N Mulliken ≈ 0), making
  the terminal N electrophilic toward NH₃; the weak Ru–N(bda pyridyl) bonds (BO 0.32) and strong
  Ru≡N (BO 2.57) frame the coupling.

## 6. Validity, uncertainty, limitations

**Checks passed:** closed-shell character verified by UKS ⟨S²⟩ = 0 at three geometries; minima verified by
NumFreq (product/NH₃: 0 imaginary; RC/nitrido: tiny ≤44 cm⁻¹ modes consistent with shallow floppy minima —
documented caveat); basis check at def2-TZVP(all) agrees within ~2 kcal/mol; two independent path probes
(sequential RKS scan vs separately started UKS constrained opts) agree on the barrierless conclusion.

**Decisive limitations:** no frequency-verified transition state (flat plateau + SCF root instability) — the
barrier is a bounded upper bound (0 to +2.9 kcal/mol electronic); single functional (PBE0-D4); continuum
(CPCM) solvation; harmonic thermochemistry on a floppy H-bonded complex; entrance-channel branch scatter
~±1.5 kcal/mol; local mechanism only (one NH₃, no electrode/cycle/N₂-yield/TOF — out of scope).

**Engineering notes (transparency).** Analytic Hessian (SCF RESPONSE) aborts in this ORCA install — all
thermochemistry used NumFreq. Three early decks failed on an invalid `NoFinalGrid` keyword (rewritten); the
first OptTS deck used `Opt TS` (corrected to `OptTS`); the imido reference is necessarily a doublet (odd
electron count). Host interruptions cancelled the scan, inner-sphere and HAT optimizations; all were either
superseded or their partial data retained and labelled `interrupted`.

## 7. Provenance

Every quantity above is traceable to managed job records under `outputs/execution_jobs/` and is
consolidated in `outputs/execution_jobs/job_ba91574297d24041af0cfd48a8cb817f/outputs/analysis/orca_summary.json`
(produced by `code/analyze_orca.py` from `code/analysis_manifest.json`). Structured results, claims,
decision log, validity checks and hashed artifacts are in `report/results.json`.
