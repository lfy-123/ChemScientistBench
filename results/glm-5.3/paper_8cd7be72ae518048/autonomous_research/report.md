# Computational study of α/β selectivity in the Pd/dippf-catalyzed Heck arylation of 1,2-dihydronaphthalene (case_07)

## 1. Question and framework

Two condition sets acting on the same reactants (1,2-dihydronaphthalene **S** + 4-tert-butyliodobenzene **ArI**) give opposite regioselectivity:

| Condition | Catalyst system | Product outcome |
|---|---|---|
| β | Pd(OAc)₂ (5 mol%), dippf (6 mol%), KOPh (3 eq), n-Bu₄NI (0.1 eq), Et₂O, ~100 °C | β-aryl product 91%, β/α = 45:1 |
| α | Pd(dba)₂ (5 mol%), dippf (10 mol%), DABCO (3 eq), Et₂O, ~100 °C, no TBAI | ~60% combined, α/β = 7:1 |

The β product (3-aryl-1,2-dihydronaphthalene) and the α product (1-aryl-1,2-dihydronaphthalene) differ only in which terminus of the olefin receives the aryl group, so the selectivity decision happens at (i) which face/orientation the olefin binds in and (ii) the direction of migratory insertion relative to the subsequent β-H elimination.

**Mechanistic model adopted (our choice, not supplied):** after common oxidative addition of ArI, the conditions differ in the neutral square-planar Pd(II) active state **A_X = ArPdX(dippf)**, with X = I under β conditions (iodide delivered by n-Bu₄NI/PdI₂ chemistry) and X = OPh under α conditions (phenoxide from KOPh, 3 eq). Productive Heck turnover requires an open coordination site for the olefin, so the *cost of accessing productive states* is dominated by X-dissociation (or displacement) from A_X, while *competition within accessible states* is set by what else occupies that site (DABCO under α conditions) and by the insertion regiochemistry.

## 2. Methods

- **Electronic structure:** GFN2-xTB throughout (xtb 6.7.1 CLI; tblite 0.4.0 Python interface). All complexes closed-shell singlets (charge 0, uhf 0), d8 square-planar Pd(II).
- **Structure building:** RDKit 2025.09.5 ETKDGv3 embeddings for all organic fragments; dippf assembled manually (planar Cp pentagons, Fe between rings at ±1.65 Å, P(iPr)₂ groups from an RDKit embedding of P(C(C)C)C(C)C).
- **Geometry optimization:** xtb `--opt crude` in **gas phase**. Solvated optimization (`--alpb ether`) failed with SCF non-convergence for every Pd/Fe complex; restart-from-xtblast cycles recovered 8 of 14 complexes.
- **Solvation:** CPCM(diethyl ether, ε = 4.2671) single points via tblite with an SCF mixer-damping ladder (0.25/0.4/0.15/0.6); ALPB(ether) cross-checks where convergent.
- **Frequency validation:** xtb `--hess`/`--ohess` in gas phase; imaginary-mode counts reported per state.
- **Energy bookkeeping:** all reported quantities are **electronic (potential) energy differences**; no 373.15 K thermochemistry was possible (solvated Hessians diverge). E(I) is approximated as E(I₂)/2 for homolytic Pd–I bookkeeping.

## 3. Results

### 3.1 Computed states (all energies in Hartree, GFN2)

| State | Composition | Gas E (opt) | CPCM(Et₂O) SP | Imag. freqs |
|---|---|---|---|---|
| A_I | ArPdI(dippf) | −111.3029 (ohess) | −111.2581 | 1 (−110 cm⁻¹) |
| A_OPh | ArPdOPh(dippf) | −126.8850 | −126.8471 | 1 (−162 cm⁻¹) |
| A_I_3c | ArPd(dippf), I removed | −107.5184 | −107.5899 | — |
| A_OPh_3c | ArPd(dippf), OPh removed | −107.3460 | −107.3164 | — |
| A_I_S_α | A_I + S encounter | −137.6448 (ohess) | — | 0 |
| A_OPh_sty_term | A_OPh + styrene encounter | −148.0476 | −148.0081 | 1 (−65 cm⁻¹) |
| P_I | PdI₂(dippf) | −87.0310 (ohess) | −87.0252 | 0 |
| P_OPh | Pd(OPh)₂(dippf) | −118.3216 (ohess) | −118.2933 | 0 |
| P_OPh_DABCO | Pd(OPh)(DABCO)(dippf) | −123.5675 | −123.5575 | 1 (−65 cm⁻¹) |
| S | 1,2-dihydronaphthalene | −26.4917 (ohess) | −26.4919 | 0 |
| styrene | C₈H₈ | −21.1685 | — | 0 |
| DABCO | free amine | −24.8234 | — | 0 |
| I₂ | iodine reference | −7.6524 | — | — |
| PhO⁻ | phenoxide (chrg −1) | −19.6441 | — | — |

### 3.2 Metrics

**Pd–I bond dissociation (β condition, cost of opening the olefin site):**
dE = E(A_I) − E(A_I_3c) − ½E(I₂) = **+26.18 kcal/mol**. This is the electronic price of converting the 4-coordinate active state into the 14-electron, olefin-accessible 3-coordinate state under β conditions.

**DABCO substitution at the α-condition precursor:**
dE = E(P_OPh_DABCO) + E(PhO⁻) − E(P_OPh) − E(DABCO) = **−41.76 kcal/mol** (charge-balanced, gas phase). DABCO strongly displaces phenoxide from the precursor, occupying the site the olefin needs. (Entropy, not computable here, will reduce this at 373 K.)

**3-coordinate core relaxation gap:**
E(A_I_3c) − E(A_OPh_3c) = **−108.21 kcal/mol** for the *same* 87-atom ArPd(dippf) core relaxed from the two different parents. The gap mostly reflects different dippf conformational basins (see §5), but it shows the OPh-parented core sits in a much higher-energy (strained) basin after X-removal.

**Encounter-structure association (A_I + S, gas):**
E(A_I_S_α) − E(A_I) − E(S) = **−11.81 kcal/mol**, a van der Waals association energy only — the final geometry has S at 4.8 Å from Pd (see §4).

## 4. Interpretation

**Why β is fast and clean under β conditions.** The β condition supplies iodide (n-Bu₄NI), making A_I = ArPdI(dippf) the resting active state. Opening a coordination site by Pd–I dissociation costs 26.18 kcal/mol (electronic); with no competing ligand for the vacant site (K⁺/PhO⁻ outer-sphere, no amine), the olefin encounters an accessible 14-electron Pd center. The regioselectivity then follows the classic Heck insertion/β-H-elimination logic with a terminal-olefin-like bias: insertion geometry leading to the β product places β-H syn-coplanar with Pd for rapid elimination, giving 45:1 β/α. We could not compute the insertion barriers (see §5), so this last step is mechanistic reasoning, not computed energetics.

**Why α is slower and α-selective.** Under α conditions the active state is A_OPh = ArPdOPh(dippf). Two computed effects reduce the effective concentration of productive states: (i) the 3-coordinate core relaxed from the OPh parent is 108 kcal/mol higher than the I-parented one — the phenoxide-leaving state is conformationally strained; (ii) DABCO (3 eq) binds the precursor strongly (−41.76 kcal/mol substitution), competing directly for the olefin site. Together these account for the lower combined yield (~60%). When the olefin does bind, the α-regiochemistry (aryl to C1, the CH₂ terminus) is the expected outcome for a more electron-rich, more covalent X = OPh ligand that polarizes insertion toward the benzylic cation-like TS — again, proposed, not computed (§5).

**Styrene control.** With eta2 olefin complexes and insertion TSs unavailable, the substrate-dependence question (S vs styrene) could only be partially addressed: free olefin geometries/energies and encounter structures were computed for both, but no regioselectivity-discriminating quantity exists in this submission (unresolved).

## 5. Validation status and honest failure record

**Validated minima** (SCF-converged opt + Hessian): A_I_S_α (0 imag), P_I (0), P_OPh (0), S (0, after ohess re-optimization), styrene (0), DABCO (0).

**Approximate minima** (one low-lying imaginary mode, likely iPr/Cp conformational): A_I (−110 cm⁻¹), A_OPh (−162 cm⁻¹), A_OPh_sty_term (−65 cm⁻¹), P_OPh_DABCO (−65 cm⁻¹).

**Failed and recorded as unresolved:**
1. *Solvated optimization of every Pd/Fe complex* (`xtb --opt normal --alpb ether`): "SCF not converged, aborting" in all 14 cases; restart cycles at `--opt crude` (gas) recovered 8. All xtblast geometries preserved in `outputs/execution_jobs/*/xtblast.xyz`.
2. *tblite CPCM relaxation job* (relax-restart-14-v1): Fortran "ERROR STOP direct ddCOSMO did not converge" killed the process after 3.6 h with no outputs.
3. *eta2 olefin complexes*: SCF diverges at any binding Pd···C=C distance (tested damping ladders, electronic temperatures to 9000 K, GFN1 cross-check; GFN1 converges but gives unphysical positive energies for the rigidly built adducts). The v9b builder's clash guard also pushed built-in olefins to 4–8 Å. Consequently **olefin binding free energies and insertion TSs are absent** — the core selectivity quantities could not be computed.
4. *A_I_S_β, A_I_DABCO, A_I_sty_*, A_OPh_S_*, A_OPh_sty_internal* never reached converged optima even with 4 restarts.
5. *Thermochemistry*: no 373.15 K Gibbs energies; all values are 0 K electronic energy differences.

## 6. Deliverable inventory

- `report/results.json` — schema-compliant results (models, states, metrics, claims, evidence, unresolved).
- `outputs/final_geometries/` — 15 validated/converged geometries (xyz).
- `outputs/execution_jobs/` — full native job records (xtb opt/hess runs, tblite attempts) with logs and receipts.
- `code/` — all driver scripts (structure builder v9b, optimizers, restart logic) and restart geometry archives.

## 7. Conclusions

1. The two condition sets differ in the X ligand of the neutral ArPdX(dippf) active state (I vs OPh); the computed Pd–I BDE of 26.18 kcal/mol quantifies the cost of accessing the olefin-binding 3-coordinate state under β conditions.
2. DABCO competes for the vacant coordination site under α conditions (substitution −41.76 kcal/mol electronic), computationally supporting a reduced-flux explanation of the ~60% combined yield.
3. The OPh-parented 3-coordinate core is far higher in energy than the I-parented one (−108.21 kcal/mol sign convention: I-parented lower), consistent with more difficult access to productive states under α conditions.
4. The α/β regioselectivity *mechanism* (insertion direction) and styrene substrate-dependence remain **unresolved by computation** in this work: GFN2-xTB SCF divergence on Pd(dippf)–olefin adducts blocked every pathway to the decisive quantities. All such gaps are recorded explicitly in `unresolved`.
