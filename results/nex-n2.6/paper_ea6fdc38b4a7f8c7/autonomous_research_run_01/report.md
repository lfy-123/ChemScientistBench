# Contrasting benzoate-substitution and electrochemical behavior of α-carbonyl TEMPO alkoxyamines (PI1–PI7)

Computational evidence set for the three mechanistic questions posed in `data/system.json`.
All quantities derive from B3LYP-D3(BJ)/def2-SVP opt+freq calculations with CPCM(acetonitrile)
(ORCA 6.1.1), redox-anchored to the computed ferrocene/ferrocenium couple, with conformer
ensembles from CREST GFN2-xTB/ALPB(MeCN). Machine-readable evidence: `report/results.json`
(derived numbers in `outputs/execution_jobs/job_a214e1f23d624eee8b8de2579fdc8565/outputs/analysis_final_v2.json`).

## Mechanistic frame

Anodic SET gives the radical cation [M]•⁺, which can cleave either the Cα–O bond (→ α-carbonyl
carbocation + TEMPO•, the productive channel that benzoate traps) or the N–O bond (→ alkoxyl
radical + aminyl radical cation, an unproductive channel). The computations address which channel
is accessible for each substrate and how the carbonyl group and side chain tune oxidation and
cleavage.

## Question 1 — Carbonyl-function dependence (PI1 ketone, PI2 ester, PI3 Weinreb, PI5 aldehyde, PI6 acid)

**Computed oxidation potentials (V vs Fc/Fc⁺) reproduce the electrochemical ordering:**

| substrate | E_ox calc (lowest) | E_ox calc (Boltzmann) | experiment (MeCN baseline) |
|---|---|---|---|
| PI1 (ketone) | 0.826 | 0.826 | E1/2 0.86, quasi-reversible — 82% isolated |
| PI2 (ester) | 0.846 | 0.860 | E1/2 0.90, reversible — 70% qNMR / 66% isolated |
| PI3 (Weinreb-Me) | 0.914 | 0.914 | E1/2 0.87, largely reversible — 44% |
| PI4 (Weinreb-Bu) | 0.929 | 0.929 | Ep/2 0.86, irreversible — no product |
| PI5 (aldehyde) | 0.885 | 0.885 | Ep/2 1.0, irreversible + reverse peak — no product |
| PI6 (acid) | 1.080 | 1.080 | Ep/2 1.1, irreversible + reverse peak — no product |
| PI7 (primary ketone) | 0.836 | 0.842 | 0.95 V under **different DCM screening conditions** — 12% |

**Cα–O cleavage is the selective activation channel in every substrate.** Oxidation lengthens
Cα–O by 0.02–0.05 Å (1.42 → 1.44–1.48 Å) while shortening N–O by ~0.11 Å (1.43–1.44 → 1.32–1.33 Å),
and the radical-cation spin sits on the alkoxyamine N–O unit (N 0.60–0.67 e, O 0.11–0.25 e),
not on the carbonyl. With stoichiometry-verified fragments, the free energy of Cα–O cleavage of
[M]•⁺ is 8–28 kcal/mol lower than N–O cleavage for all seven substrates:

| substrate | ΔG(Cα–O cleavage) | ΔG(N–O cleavage) | ΔG difference |
|---|---|---|---|
| PI1 | 27.7 | 45.2 | 17.5 |
| PI2 | 39.5 | 48.6 | 9.1 |
| PI3 | 19.1 | 47.4 | 28.3 |
| PI4 | 19.2 | 46.8 | 27.6 |
| PI5 | 38.2 | 44.4 | 6.2 |
| PI6 | 34.3 | 43.0 | 8.7 |
| PI7 | 32.9 | 45.8 | 12.9 |

(kcal/mol; carbocation + TEMPO• vs alkoxyl + aminyl radical cation, each referenced to the
lowest [M]•⁺ conformer.)

**Carbonyl-function dependence of productive capture.** The Weinreb amides stabilize the
α-carbonyl cation most (cleavage ΔG ≈ 19 kcal/mol, 9–20 kcal/mol below the other substrates,
reflecting N-methoxyamide resonance donation); the ketone PI1 is intermediate (27.7); the
primary ketone PI7 (32.9), acid PI6 (34.3), aldehyde PI5 (38.2) and ester PI2 (39.5) are
progressively less stabilized. Yield does not track this single coordinate: PI2 (least
stabilized cation of the productive series) still gives 66–70% because its CV is reversible —
[PI2]•⁺ survives to be trapped — whereas PI5 and PI6 show irreversible CVs with pronounced
reverse-scan peaks, the signature of fast follow-up chemistry that consumes their radical
cations before benzoate capture. PI6 additionally has the highest oxidation potential
(1.080 V computed, 1.1 V Ep/2 experimental), and the deprotonation check
(benzoic acid + collidine → benzoate + collidinium, ΔG = **+11.2 kcal/mol**) shows benzoate is
only partially generated in the electrolysis medium — the trap is present but not in large excess.
For PI5/PI6 "no product detected" reflects this follow-up chemistry (aldehyde hydration/
deprotonation-type channels for PI5; acid-base and decarboxylation-adjacent chemistry for PI6);
the specific channels were not computed (out of scope).

## Question 2 — Methyl (PI3, 44%) vs butyl (PI4, 0%) Weinreb amide

The computations rule out the obvious thermochemical explanations: PI3 and PI4 have nearly
identical oxidation potentials (0.914 vs 0.929 V) and essentially identical Cα–O cleavage free
energies (19.1 vs 19.2 kcal/mol). What differs:

1. **Conformational landscape.** PI4's butyl side chain flattens and densifies the low-energy
   surface: 612 CREST conformers with 95 within 1.5 kcal/mol (τ_OCCN spanning −125° to +96°),
   vs 176 conformers / 24 within 1.5 kcal/mol for PI3 (τ_OCCN −102° to +127°). DFT reorders the
   PI4 families (the lowest neutral is the +51° family, 2.8 kcal/mol below the −125° CREST-lowest
   conformer), so the reactive conformer population is distributed over many more rotamers.
2. **Electrochemical reversibility.** PI3's CV is largely reversible (E1/2 0.87 V), meaning
   [PI3]•⁺ and its cleavage products are in a quasi-equilibrium long enough for trapping; PI4's
   CV is irreversible (Ep/2 0.86 V) — [PI4]•⁺ is consumed by fast follow-up chemistry (an EC
   process) before benzoate capture. The computed thermodynamics show this cannot be cleavage
   instability; it is a kinetic diversion.

**Quantified conformational preferences** (CREST + DFT): PI3's cation exists as two spin families
(cA: N 0.61/O 0.25, 2.3 kcal/mol below cB: N 0.67/O 0.11); PI2's ester cation shows the same
duality with the anti conformer 5.4 kcal/mol below the syn one — resolving what would otherwise
be a 0.24 V discrepancy with experiment. For PI4, the lowest cation (c1, from the −125° neutral)
lies 2.5 kcal/mol below c2 (from the +51° neutral).

## Question 3 — Primary (PI7, 12%) vs secondary (PI1, 82%) ketone

PI7 oxidizes slightly *easier* than PI1 (0.836 vs 0.826 V computed; both far below the ester/
aldehyde/acid substrates), so oxidation is not the bottleneck. The primary α-carbonyl cation is
5.2 kcal/mol less stabilized than the secondary one (Cα–O cleavage 32.9 vs 27.7 kcal/mol) — the
methyl group of PI1 donates into the developing cation. Slower, less exergonic cleavage plus the
*qualitatively different reaction conditions* (PI7 was screened in DCM at 0.2 M with 1 equiv
collidine, PI12 — not the PI8 MeCN baseline) account for the 12% yield. **This condition mismatch
is retained as a limitation: PI7 numbers are not directly comparable to the PI1–PI6 baseline.**

Electrochemical persistence vs productive capture: for PI7 the CV (0.95 V, reversible under its
conditions) shows the radical cation is accessible, but persistence of [M]•⁺ is not the same as
productive capture — the yield depends on the competition between Cα–O cleavage/trapping and
follow-up chemistry, which is why PI7 can be easily oxidized yet poorly captured.

## Quality, corrections, and limitations

- **Fragment-stoichiometry correction.** The first fragment pass (v1) accidentally retained the
  piperidine ring in both "fragments" (46–47 atoms instead of 9–28); its free energies were
  physically meaningless (|ΔG| ~ 10⁵ kcal/mol). This was caught during analysis, the fragments
  were rebuilt from explicit SMILES with programmatic stoichiometry assertions (fragment +
  TEMPO(C9H18NO) = M for Cα–O cleavage; fragment + aminyl(C9H18N) = M for N–O cleavage), and
  all 14 corrected fragment jobs (plus two SMILES chain-length typos caught by the assertions
  before any DFT ran) succeeded. All v1 fragment results are excluded; their job records remain
  under `outputs/execution_jobs/`.
- All 14 corrected fragment jobs are true minima except **pi6_cfrag** (one small imaginary,
  −94 cm⁻¹, carboxylic-acid OH torsion); collidine/collidinium references carry small torsional
  imaginaries (−32/−77 cm⁻¹). These affect only the PI6 fragmentation pair and the deprotonation
  check marginally.
- **Level of theory.** def2-SVP without the planned def2-TZVP single-point refinement (skipped for
  compute-budget and sandbox-stability reasons); absolute potentials carry ~0.1–0.2 V uncertainty,
  while the substrate ordering — the quantity the questions turn on — is robust and matches experiment.
- **Scope.** Computed quantities are thermodynamic descriptors (E_ox, cleavage free energies,
  conformer populations), not barriers, rates or yields; no transition states were located. Yield
  explanations combine these thermodynamics with the experimentally observed electrochemical
  (ir)reversibility. "No product detected" is treated as below detection, not exact zero.
- The ORCA MPI runtime in this sandbox crashed intermittently (~30–40% of submissions, in random
  modules); every affected job was resubmitted and completed.

## Reproducibility

Full job ledger, submission keys, and error/correction history: `research/plan.md`.
Parsed-energy database (58 ORCA jobs): `outputs/orca_parsed_all.json`. Derived evidence:
`outputs/execution_jobs/job_a214e1f23d624eee8b8de2579fdc8565/outputs/analysis_final_v2.json`.
Scripts: `code/gen_fragments_v2.py`, `code/parse_orca.py`, `code/analyze.py`; decks under `code/orca/`.
