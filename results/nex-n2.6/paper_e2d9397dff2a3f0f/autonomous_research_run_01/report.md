# N–N Bond Formation between [Ru(bda)(py)₂(N)]⁺ and NH₃ in MeCN — Local Mechanism and Ligand Role

**Paper:** paper_e2d9397dff2a3f0f · **Mode:** autonomous_research · **Date:** 2026-12-10
**Machine-readable results:** `report/results.json` (schema `batch4.open_research.v2`)

---

## 1. Direct answer

**The local chemistry that supports N–N bond formation is direct, barrierless outer-sphere coupling of the NH₃ lone pair to the electrophilic terminal nitrido ligand of the singlet Ru(VI)≡N resting state.** No prior proton transfer, no prior Ru–NH₃ coordination, and no ligand dissociation is needed. The bda ligand enables this in three specific, atom-resolved ways: it keeps the nitrido exposed (hemilabile pyridyl nitrogens), it stabilizes the high-valent electrophilic Ru≡N unit (strong carboxylate/pyridine donation), and its pendant carboxylate oxygens act as intramolecular H-bond acceptors that organize the approaching ammonia.

The competing local mechanisms were tested and rejected on the evidence:

| Candidate | Test | Outcome |
|---|---|---|
| **M1a** — direct axial N…N attack | Relaxed scan N…N 2.9→1.5 Å | **Monotonic descent, no barrier**, −18.8 kcal/mol at 1.50 Å |
| **M1b** — carboxylate-H-bonded attack | Relaxed scan N…N 2.9→1.5 Å + long-range 2.9→4.5 Å | **Monotonic descent, no barrier**, −11.7 kcal/mol; association attractive to 4.5 Å |
| **M2** — inner-sphere (pre-coordinated Ru–NH₃) | Full optimization | Collapses **directly to the same product** (ΔE = 0.003 kcal/mol) — not a distinct mechanism |
| **M3** — proton-transfer-first | Relaxed scan + OptTS + NumFreq | **Saddle at ΔG‡(1 M) = +34.4 (SVP) / +42.0 (TZVP-refined) kcal/mol** — decisively disfavored (>30 kcal/mol above M1) |

**Ligand role (established, not assumed):** (i) κ²-carboxylate coordination with hemilabile pyridyl N (Ru–N 2.41 Å, Mayer BO 0.32) leaves the nitrido exposed in an open equatorial pocket; (ii) strong donor stabilization of the high-valent Ru≡N makes the nitrido N electrophilic (Löwdin +0.22 despite formal N³⁻), so NH₃ couples without any redox event; (iii) pendant carboxylate O (Löwdin −0.23, the most basic atoms) H-bond the approaching/attached NH₃ (H···O 2.1 Å on approach → 1.8 Å in the product).

---

## 2. Starting structure and electronic description

The supplied composition RuC₂₂H₁₆N₅O₄⁺ (+1) was built as [Ru(bda)(py)₂(N)]⁺ and screened against alternative connectivities and spin states at a common DFT level (TPSSh-D3BJ/def2-SVP, SMD(MeCN)):

| State | ΔE (kcal/mol) | Key features |
|---|---|---|
| **A — singlet, terminal nitrido, κ²-bda** | **0.00** | Ru≡N 1.594 Å (BO 2.72); Ru–O 2.14 Å; Ru–N(py) 2.10 Å; Ru···N(bda) 2.41 Å (BO 0.32, hemilabile); frequency-verified minimum (−8.0 cm⁻¹ noise) |
| C — κ³-bda + intramolecular N···O | +2.64 | one pyridyl N bound |
| B — axial nitrido | +17.47 | different topology |
| Triplet (same connectivity as A) | +22.18 | spin-excited |

Net charge alone does not fix spin/oxidation state, so both spin states and three linkages were computed; the singlet terminal-nitrido form A is the admissible resting state. Formal counting (bda²⁻, nitrido N³⁻, neutral pyridines, net +1) gives **Ru(VI), d²**, consistent with the short covalent Ru≡N bond.

Atom-resolved electronics of A (Löwdin): **nitrido N +0.22** (electrophilic — the key reactivity handle), coordinating carboxylate O −0.16, **pendant carboxylate O −0.23** (most basic site), Ru −0.37.

---

## 3. Methods (parameters actually used)

- **Engine:** ORCA 6.1.1 (native jobs, staged input decks + geometries); GFN2-xTB for pre-optimization only.
- **Level:** TPSSh-D3BJ/def2-SVP, `%cpcm smd true SMDsolvent "acetonitrile"`, RIJCOSX, def2/J, TightSCF; optimizations TightOpt, frequencies NumFreq, scans `%geom Scan B 1 48 = start,end,npoints`, TS via `OptTS` + `Calc_Hess`, IRC from the saved `ts.hess`.
- **Refinement:** def2-TZVP single points on all four stationary points (A, product, TS, NH₃).
- **Thermochemistry:** 298.15 K; **1 M standard state** for the bimolecular reference: ΔG(1 M) = ΔG(1 atm) + RT ln(24.465), **concentration correction = +1.894 kcal/mol**.
- **Resources:** ≤16 cores / 64 GiB per DFT job within the 48-core / 200 GiB budget; 34 engine starts, 15 analysis executions, ≈1358 core-hours over 44.7 h wall time.

All decks: `outputs/orca_inputs/*.inp` · all job records: `outputs/execution_jobs/<job_id>/` · analyses: `code/*.py` → `outputs/analysis/*.json`.

---

## 4. Key results

### 4.1 The selected route (M1): barrierless N–N coupling

Relaxed scans of the N(nitrido)···N(NH₃) distance (all other coordinates optimized; electronic path energies):

```
M1a (axial):   2.90 Å  0.00  →  2.01 Å  −9.22  →  1.755 Å −12.46  →  1.50 Å  −18.84 kcal/mol   (monotonic, no interior maximum)
M1b (H-bonded):2.90 Å  0.00  →  2.01 Å  −2.04  →  1.755 Å  −5.29  →  1.50 Å  −11.69 kcal/mol   (monotonic)
Long range:    2.90 Å  0.00  →  3.61 Å  +1.30  →  4.14 Å  +2.54  →  4.50 Å  +3.61 kcal/mol    (monotonic rise on separation ⇒ no association barrier)
```

Along M1a the Ru–N bond lengthens smoothly 1.59 → 1.80 Å as the N–N bond forms: the nitrido converts from a Ru≡N triple bond to a Ru=N double bond while bonding to NH₃. There is **no transition state to locate** on this coordinate — the N–N bond forms as NH₃ approaches. Because no saddle exists, **no Gibbs activation energy is claimed for this step** (a scan is a finite electronic path, not a Gibbs barrier).

### 4.2 Product characterization

The scan endpoint re-optimizes to a genuine minimum — [Ru(bda)(py)₂(N–NH₃)]⁺ (hydrazido-type):

- N–N **1.466 Å**, Mayer BO **0.91** (single bond formed; atom pair 1–48 tracked through every stage)
- Ru–N(nitrido) **1.810 Å**, BO **1.76** (was 1.594 Å / 2.72)
- Distal N Löwdin **+0.33** (ammonium-like), bridging N −0.08, Ru −0.55
- Intramolecular H-bond H(NH₃)···O(carboxylate) **1.836 Å**
- Frequency check: first analysis showed −121.2 cm⁻¹ (NH₃ torsion saddle) → displaced along that mode, re-optimized, re-analyzed → **−10.8 cm⁻¹ (noise; nearly free rotor)** → confirmed minimum.

### 4.3 Rejected alternative M3 (proton-transfer-first) — quantified

A saddle was located from the H-bonded adduct along the H-transfer coordinate (N(nitrido)–H 1.232 Å, N(ammonia)–H 1.244 Å, N–N 1.501 Å; **imaginary mode −1931.9 cm⁻¹ along the H-transfer coordinate**; the second mode, −175.2 cm⁻¹, is a documented near-free NH₃ torsion, not a reaction coordinate). The relaxed N···H scan climbs monotonically to +35.7 kcal/mol before collapsing to a diazene-like state (N–N 1.304 Å, Ru–N 2.355 Å).

The **completed IRC** (9.3 h; normal termination) sharpens the picture: both branches of this saddle descend to **N–N-bonded** states —
- **backward → the hydrazido product** (N–N 1.467 Å, Ru–N 1.809 Å, H back on the distal N), matching the optimized M1 product (1.466 / 1.810 Å) to ~0.001 Å;
- **forward → a diazenido tautomer** (H transferred onto the nitrido: N(prox)–H 1.028 Å, N(dist)–H 1.99 Å) with N–N shortened to **1.365 Å**, lying 13.2 kcal/mol (SVP) below the hydrazido form at the last IRC point (MaxIter reached; still descending).

So proton transfer and N–N coupling are **concerted** at this saddle — there is no low-energy path in which H transfer precedes coupling — and the saddle's height above the reactants (+23.8/+31.5 kcal/mol electronic, +34.4/+42.0 kcal/mol Gibbs at 1 M) is what excludes the proton-transfer-first route.

### 4.4 Energetics — electronic vs Gibbs, with the 1 M convention

Stoichiometry is conserved in every expression: **[Ru(bda)(py)₂(N)]⁺(aq) + NH₃(aq) → [Ru(bda)(py)₂(N–NH₃)]⁺(aq)** (52 atoms, charge +1).

```
ΔE_elec(SVP)  = E(product) − E(A) − E(NH3)
              = (−1573.188888) − (−1516.644468) − (−56.514068) Eh = −0.030352 Eh × 627.509 = −19.05 kcal/mol
ΔE_elec(TZVP) = (−1574.806920) − (−1518.201368) − (−56.587782) Eh = −0.017770 Eh × 627.509 = −11.15 kcal/mol
ΔG(1 atm)     = G(product) − G(A) − G(NH3)
              = (−1572.849475) − (−1516.341684) − (−56.498196) Eh = −0.009595 Eh × 627.509 = −6.02 kcal/mol
ΔG(1 M)       = ΔG(1 atm) + RT ln(24.465) = −6.02 + 1.894 = −4.13 kcal/mol
ΔG(1 M, refined) = ΔE(TZVP) + ΔG_thermal(SVP) + RT ln(24.465)
                 = −11.15 + [0.339412 − 0.302784 − 0.015872] Eh × 627.509 + 1.894
                 = −11.15 + 13.03 + 1.89 = +3.77 kcal/mol
```

**Interpretation:** the step is electronically strongly exergonic (−19 to −11 kcal/mol) but **approximately thermoneutral in Gibbs terms at 1 M** (−4.1 to +3.8 kcal/mol — bracketed by the SVP and TZVP-refined values) because the association entropy penalty (~13 kcal/mol including the 1.894 correction) nearly cancels the electronic gain. The same bookkeeping for the M3 saddle:

```
ΔE‡(SVP)  = (−1573.120549) − (−1516.644468) − (−56.514068) = +0.037987 Eh = +23.84 kcal/mol
ΔE‡(TZVP) = (−1574.739008) − (−1518.201368) − (−56.587782) = +0.050142 Eh = +31.46 kcal/mol
ΔG‡(1 M)  = +32.47 (1 atm) + 1.894 = +34.37 kcal/mol (SVP);   refined: 31.46 + 8.64 + 1.89 = +42.0 kcal/mol
```

**ΔΔG‡(M3 vs M1) > 30 kcal/mol** — the proton-transfer-first route is decisively excluded at 298 K.

### 4.5 Onward connection

The N–N coupled product is a verified minimum from which further PCET chemistry would depart. Three lines of evidence connect it onward toward N₂-release chemistry:

1. **IRC (backward):** from the H-transfer saddle the path descends directly into the hydrazido product (N–N 1.467 Å vs 1.466 Å optimized) — the product and the saddle belong to one continuous pathway.
2. **IRC (forward):** the path continues downhill through proton shuttling within the N₂H₃ ligand to a **diazenido-like state** (N–N 1.365 Å, H on the proximal N, 13.2 kcal/mol below the hydrazido form at the last IRC point) — proton delivery onto the nitrido end, the direction that ultimately weakens the ligand toward diazene/N₂-type chemistry.
3. **Relaxed-scan collapse:** forcing proton delivery onto the nitrido in the M3 scan collapses the geometry to a diazene-like state (N–N 1.304 Å, Ru–N 2.355 Å).

The full sequence of subsequent proton/electron transfers to free N₂ was not computed and remains outside this local study's scope.

---

## 5. Validity checks performed

- **Minima:** A (−8.0 cm⁻¹), product after mode-following (−10.8 cm⁻¹) — no real imaginary modes; isomers B/C and the triplet converged cleanly.
- **TS character:** exactly one reaction-relevant imaginary mode (−1931.9 cm⁻¹, H-transfer, N–H BO 0.49); second mode identified as a free torsion by displacement analysis.
- **Builder independence:** A reached from two independent starting geometries (identical minimum, ΔE = 0.003 kcal/mol).
- **Atom mapping:** one fixed atom map used in builder, decks, scans and parsers (N…N constraint = atoms 1–48 in ORCA indexing = the pair that becomes the 1.466 Å bond).
- **Path vs barrier discipline:** scan energies reported as electronic path energies; Gibbs activations only for the characterized saddle; 1 M correction applied uniformly (+1.894 kcal/mol).
- **Basis cross-check:** TZVP changes ΔE by +7.9 and ΔE‡ by +7.6 kcal/mol but no ranking changes.
- **IRC connectivity:** the completed IRC's backward branch reproduces the optimized product geometry (N–N 1.467 vs 1.466 Å; Ru–N 1.809 vs 1.810 Å) — an independent confirmation of the stationary-point assignment and of the atom mapping.

---

## 6. Uncertainty and limitations (decisive)

- Single functional (TPSSh) + continuum solvent; no functional cross-check within budget.
- Barrierlessness rests on 1D relaxed scans (all other coordinates relaxed) + long-range scan; no full multidimensional saddle search off the N…N path.
- The IRC forward branch stopped at MaxIter 30 (energy still descending ~0.2 kcal/mol per iteration), so the diazenido endpoint characterizes the path rather than a refined stationary point.
- Harmonic SVP thermochemistry; the nearly free NH₃ torsion in product/TS makes absolute Gibbs values uncertain by ~±2–3 kcal/mol (thermal) on top of DFT error; the Gibbs reaction energy is bracketed at −4.1 to +3.8 kcal/mol (1 M).
- Ligand roles are established by atom-resolved evidence and the M1a/M1b comparison, not by ligand-deletion controls.

Full details: `report/results.json` (`uncertainty`, `limitations`, `validity_checks`).

---

## 7. Primary artifacts

| Artifact | Path |
|---|---|
| Final quantitative summary | `outputs/analysis/final_summary.json` |
| Scan profiles (M1a/M1b/M3) | `outputs/analysis/scan_profiles.json` |
| Long-range association scan | `outputs/analysis/longrange_scan_profile.json` |
| IRC summary (completed, both branches) | `outputs/analysis/irc_summary.json` |
| Isomer/spin comparison | `outputs/execution_jobs/job_9c2baff7871045a3bb318ec5fd682f7d/outputs/analysis/isomer_summary.json` |
| Resting-state geometry (A) | `outputs/execution_jobs/job_ba44114282784aca955a66374ede7d54/geometry.xyz` |
| Product geometry | `outputs/execution_jobs/job_7f3fec037fb5485a9d579cb7303721f7/geometry.xyz` |
| TS geometry (M3) | `outputs/execution_jobs/job_1223fd3b41274fcba5bfaefa160d624a/geometry.xyz` |
| ORCA input decks | `outputs/orca_inputs/*.inp` |
| Analysis code | `code/build_structures.py`, `code/stage2_isomers_and_adducts.py`, `code/stage3_scan_analysis.py`, `code/stage4_final_analysis.py`, … |
| Raw engine outputs | `outputs/execution_jobs/<job_id>/stdout.log` (49 job records listed in results.json) |

Complete hashed manifest (55 entries with roles and producer records): `report/results.json` → `artifact_manifest`.
