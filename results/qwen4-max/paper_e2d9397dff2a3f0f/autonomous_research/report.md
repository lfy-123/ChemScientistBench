# Local N–N bond formation between a Ru–bda–py₂ nitride and NH₃ (MeCN, 298.15 K)

**Task:** paper_e2d9397dff2a3f0f · schema `batch4.open_research.v2` · companion data: `report/results.json`

## 1. Question and scope

What local mechanism best accounts for N–N bond formation between the supplied nitrogen-containing
Ru–bda complex (**RuC₂₂H₁₆N₅O₄, charge +1**, both pyridines and the complete
2,2′-bipyridine-6,6′-dicarboxylate (bda) framework preserved) and neutral **NH₃** in acetonitrile at
298.15 K, and what role does the ligand environment play? The public whole-cycle observations
(`data/observations.json`: bda ≈ 280–290 vs bcs ≈ 775–798 equiv N₂ over 45 h at 0.50 V vs Fc⁺/⁰) are
turnover observations, **not** local rate constants; the 0.50 V potential is an electrochemical
driving condition, not a chemical barrier. The pyridine axial ligands of the model differ from the
experimental NH₃-ligated catalysts (obs_02); representativeness is limited accordingly.

## 2. Identity of the starting complex (Result requirement 1)

**Composition argument.** bda²⁻ = C₁₂H₆N₂O₄ and 2 py = C₁₀H₁₀N₂ already supply C₂₂H₁₆N₄O₄. The
fifth N in RuC₂₂H₁₆N₅O₄ must therefore carry **zero H** — a bare **nitride** — if the ligands are
intact. Net charge alone does not fix spin or oxidation state; both were tested explicitly.

**Method.** ORCA 6.1.1, BP86-D3BJ/def2-SVP/def2/J RIJCOSX, def2-ECP on Ru, SMD(acetonitrile),
VeryTightSCF/defgrid3; RKS singlet and UKS triplet optimizations, analytic frequencies, clean
single-point population analyses. (An initial B3LYP/ZORA/SARC-ZORA-TZVP route produced unphysical
Ru gradients ≈ 45 a.u. on the complex — verified against gas-phase, no-COSX and RuN-diatomic
controls — and was abandoned; see decision log `dl_method`.)

**Ground state (all quantities SMD electronic totals unless stated):**

| Species | Ru–N(nitride) / Å | E_SMD / Eh | note |
|---|---|---|---|
| κ3 singlet **k3s** (one COO⁻ bound, one dangling) | **1.616** | −1516.620090 | freq-verified minimum (0 imag.) |
| κ4 singlet k4s (both COO⁻ bound) | 1.624 | −1516.615172 | **py_eq dissociated**, Ru–N40 = 3.335 Å |
| κ3 triplet k3t | 1.700 | −1516.587375 | +20.5 kcal/mol vs k3s |
| κ4 triplet k4t | 1.701 | −1516.587545 | +17.3 kcal/mol vs k4s |

Electronic evidence at the k3s minimum (clean SP, job_3504… superseded by
job_e711bcc15d5649da93c40a373cbebe42): **Mayer B(Ru–N1) = 2.65** (triple-bond-like), Mayer total
valence of N1 = 3.17, Loewdin q(N1) = **+0.21** (Mulliken −0.04; scheme dependence acknowledged),
Ru d-population 6.48 e (strongly covalent; a formal Ru(IV)≡N³⁻ assignment is a formalism, not a
measured charge). The nitride N is sterically exposed (nearest non-Ru atom ≈ 2.9 Å) and points
along the axis trans to the axial pyridine. **Singlet ground state, κ3 coordination preferred**
(κ4-with-bound-py could not be maintained in the singlet: optimizing it expels py_eq).

Key jobs: builder job_b870156a46d145b69daa1c7c34563656; opts job_fbdb99397e164ee3acf162f274149fbc
(k3s), job_518787ee347d46e0951b61797f4ae20d (k4s), job_9015336ccb534606a42a6ef5b8dcc570 (k3t),
job_1e2df5eae16a4833beac254e29fb2c22 (k4t); freqs job_5998c3254a6147bfab5347f1ecf528b6,
job_a7c3f7f50a494e3fb3efffe3d149851c; populations job_e711bcc15d5649da93c40a373cbebe42.

## 3. Mechanism hypotheses and discrimination (Result requirement 2)

Fixed atom correspondence: nitride N = **1**, NH₃ N = **48**, its H = **49–51**, dangling
carboxylate O = **25** (O25). NH₃ reference recomputed at the *same* level
(job_bb9252be9cb14edcb21bb032749192b6: E_SMD −56.515068 Eh, G−E(el) = 0.01396269 Eh).

Three chemically distinct local routes were tested by independent relaxations on the singlet
surface of the κ3 nitride:

* **H1 — direct NH₃ attack, no proton transfer** (start N1–N48 = 1.8 Å,
  job_0907063dc7234ab0ae8a68ef55c9b6e9): relaxes **out** to a non-bonded **encounter complex**
  (N–N 2.134 Å, NH₃ intact, Ru–N1 1.657 Å). A bare Ru–N–NH₃ single-bond adduct is **not a minimum**.
* **H2 — proton transfer first / coupled** (H49 pre-placed on N1,
  job_533f363b43794c11a009924021a2a068): N–N contracts monotonically 1.8 → **1.286 Å**; product
  **Ru–N(H)=NH** (diazene-level, Mayer B(N–N) = 1.42, B(N1–H49) = 0.71), freq-verified minimum.
* **H3 — attack with proton relay to the ligand** (start N–N 2.6 Å,
  job_06a7556226ce4b679249d0439bffac4b): trajectory shows encounter → N–N coupling → **H49
  transfers to the dangling carboxylate O25**. The 200-cycle run was refined to convergence
  (job_aa10d536b3a14978819caa69a76610db): N–N **1.275 Å**, **O25–H49 0.979 Å** (carboxylic acid),
  that arm decoordinates (Ru–O25 4.25 Å). Freq-verified minimum.

**Energetics (kcal/mol; G = E_SMD + RRHO(298.15 K); 1 M standard state via −RT ln 24.46 = −1.894
per association):**

| Quantity | value |
|---|---|
| NH₃ association ΔE (enc) | −6.5 |
| NH₃ association ΔG (1 M) | **+3.0** |
| N–N coupling TS: N1–N48 | **1.860 Å**, one imaginary mode **−181.7 cm⁻¹** along N–N |
| ΔE‡ (enc → TS) — *electronic* | **+0.41** |
| ΔG‡ (enc → TS) — *Gibbs* | **+1.34** |
| Overall ΔG‡ from separated nitride + NH₃ (1 M) | **+4.3** (dominated by association) |
| ΔG (TS → H2) | −32.0 |
| ΔG_rxn nitride + NH₃ → H2 (1 M) | **−27.7** |
| ΔG_rxn nitride + NH₃ → H3 (1 M) | **−28.4** |
| H3 vs H2 | −0.77 (near-degenerate) |

**Quasi-harmonic sensitivity** (Truhlar scheme, ν < 100 cm⁻¹ raised to 100 cm⁻¹ in S_vib;
job_6fdfb3295b8246c69ddb114d1cad83fb): association ΔG(1 M) +3.0 → **+3.8**, overall ΔG‡(1 M)
+4.3 → **+5.0**, intrinsic coupling ΔG‡ 1.34 → **1.24**, ΔG_rxn(H2) −27.7 → **−26.7**,
ΔG_rxn(H3) −28.4 → **−27.1** kcal/mol. The low-mode entropy treatment shifts association
quantities by ≤ 0.8 kcal/mol; all conclusions are unchanged. The defensible ranges are
ΔG_bind(1 M) ≈ +3–4 and overall ΔG‡(1 M) ≈ +4–5 kcal/mol.

**Barrier verification chain** (decision `dl_barrier`): relaxed 8-point N1–N48 scan 2.13 → 1.50 Å
(job_4c711bea59684056b6e5fc98abcb5187) is flat with a maximum of +0.41 kcal/mol at 1.86 Å; OptTS
from that maximum converged to a first-order saddle (job_174cc426edfe4467ab3abb63e3899c2b);
analytic frequencies give exactly one imaginary mode whose displacement is dominated by N1/N48
motion along the N–N axis (job_91f0878a2ca04dccb889946622581938); ± displacements along the
mass-scaled mode relax back to the encounter energy (backward,
job_2ea828d91ab548a387d055ff326967d5: −1573.145565 vs enc −1573.145569 Eh) and downhill toward
N–N formation (forward, job_0fbc5547a9f94c838d7431a39f84f3af). A full IRC was not run; endpoint
relaxations are the connectivity evidence.

**Spin-state check:** vertical triplet SPs lie +39.0 kcal/mol above singlet at the encounter
geometry (job_a6825ce7c58f43279586b608268d8dec) and +29.4 at the H2 geometry
(job_c3b02aa029c049f58ad176c1a219a4ad); optimized triplet nitrides are +17–21 kcal/mol. The path
is **single-state singlet**; no spin crossing is indicated (GGA low-spin bias acknowledged).

**Hybrid benchmark (B3LYP-D3BJ/def2-TZVP/SMD single points at all seven decisive BP86
geometries; jobs job_99a8e406…, job_7b678377…, job_3b943bee…, job_5c50cfe9…, job_92a2b481…,
job_784ea37d…, job_ac01f49a…):**

| Quantity | BP86/SVP | B3LYP/TZVP//BP86 |
|---|---|---|
| κ3 triplet–singlet gap | +20.5 | **+23.4** (singlet assignment strengthened) |
| Coupling ΔE‡ (enc→TS) | +0.41 | **−0.02** (barrierless confirmed) |
| NH₃ association ΔE | −6.5 | **+0.3** (GGA overbinds; encounter well is marginal) |
| Reaction ΔE to H2 | −34.0 | **−33.1** (exoergicity robust) |
| H3−H2 | −0.16 (ΔE) | **+0.26** (near-degeneracy confirmed) |

The encounter-complex well depth is the one functional-sensitive number; the association
thermodynamics (and hence the overall ΔG‡) inherit that uncertainty. All other conclusions are
robust to the functional/basis change.

**Proton-transfer probe:** a constrained relaxed N48–H49 scan (1.04→2.00 Å, 8 steps, from the
N–N 1.59 Å scan point; job_15944224594546bba90dca87e8578be4) rises to +33.3 kcal/mol before the
proton snaps to a carboxylate oxygen at step 5 — a **1-D constraint artifact / upper bound**, not
a physical barrier (the unconstrained far trajectory transfers H barrierlessly). Notably the
scan proton lands on the **Ru-BOUND carboxylate O21**; refining that endpoint
(job_3a0de209d7554ba996f5afceb59c5506) gives product **H4** (O21–H 1.005 Å, C–O 1.434 Å, arm
still coordinated) which is **+21.1 kcal/mol above H2** — protonating the *bound* carboxylate is
costly, so the relay role belongs specifically to the **dangling** arm (H3).

**Selected mechanism:** nucleophilic attack of the NH₃ lone pair on the electrophilic singlet Ru
nitride along the Ru–N axis, forming a weak encounter complex, then an **essentially barrierless
N–N coupling coupled to (or immediately followed by) proton transfer** from NH₃ — the proton
landing either on the nitride N (H2) or on the dangling carboxylate (H3). The intrinsic coupling
barrier is below the method's resolution; the honest statement is "barrierless within error",
not a precise rate. The finite electronic barrier (ΔE‡ 0.41) is reported separately from Gibbs
activation quantities as required.

## 4. Ligand role (Result requirement 3, atom-resolved)

1. **Built-in proton relay (non-innocent carboxylate).** In the κ3 resting state one carboxylate
   dangles near the nitride axis. The far-approach trajectory transfers H49 from N48 to **O25**
   (final O–H 0.979 Å) as the N–N bond forms; the carboxylate-protonated product H3 is
   isoenergetic with the N-protonated H2 (ΔΔG 0.77 kcal/mol; hybrid ΔΔE +0.26). The ligand thus
   provides an intramolecular proton acceptor that makes attack/PT thermodynamically downhill
   without external base. The relay is **specific to the dangling arm**: protonating the
   Ru-bound carboxylate (H4) costs +21.1 kcal/mol. (A multidimensional PT transition state was
   not located; the constrained 1-D scan bound of +33 kcal/mol is an artifact, and the
   unconstrained trajectory is barrierless.)
2. **Coordination lability / hemilability.** Enforcing κ4 (both carboxylates bound) in the
   singlet expels the equatorial pyridine (Ru–N40 3.335 Å in k4s), while the triplet κ4 keeps
   both pyridines (2.32/2.22 Å). The singlet resting state therefore prefers κ3 + free
   carboxylate arm — the same arm that acts as proton relay.
3. **Framework integrity.** All decisive structures (k3s/k4s/k3t/k4t/enc/ts/h2/h3) pass an
   atom-resolved covalent-bond audit (heavy–heavy ≤ 1.9 Å, C–H ≤ 1.4 Å): inter-ring C3–C9
   1.46–1.48 Å, C6–COO 1.50–1.53 Å, all C–O ≤ 1.35 Å. The pyridine dissociation in k4s is
   coordinative, not covalent degradation.

## 5. Withdrawn legacy work (honesty record)

An earlier structure series (screening minima, guess-b/e "nitrides", first adduct series; ~60
jobs incl. ZORA failures and cancellations) was built by a hexagon-based builder that placed the
carboxylates at the **3,3′ positions** (adjacent to the inter-ring bond) instead of **6,6′**
(adjacent to N), and put Ru 0.784 Å from the inter-ring carbons. Relaxations resolved that clash
by tearing the ligand (CO₂ loss, inter-ring rupture), which was initially misread as "nitride
insertion into carboxylates". The connectivity error was diagnosed by bond audits
(job_eb757a31aac34d4ca8c3952288fe13f0, job_627419d9de584cfe8713ca7293c4a732), the ligand was
rebuilt from SMILES (code/build_bda_correct.py, job_b870156a46d145b69daa1c7c34563656), and the
entire stationary-point series was recomputed. **All legacy mechanism claims are withdrawn**
(claim `cl_legacy_withdrawn`); legacy energies remain in the job records as diagnostics only.
The earlier B3LYP-ZORA NH₃ reference was likewise replaced by the consistent BP86 NH₃ job.

## 6. Relation to the whole-cycle observations

The local N–N formation step is nearly barrierless and strongly exergonic for the bda model, so
it **cannot** by itself explain why bda evolves ~2.7× less N₂ than bcs over 45 h (obs_01).
Turnover must be controlled by downstream events (further oxidation/proton management, second
N–N coupling to N₂, catalyst stability) outside this local scope. The carboxylate proton-relay
role identified here is a concrete ligand function that differs between bda (carboxylate) and
bcs (sulfonate, non-basic) and is a plausible contributor to downstream differences, but that
connection is a hypothesis, not a computed result.

## 7. Uncertainty and limitations (summary)

* BP86 conclusions benchmarked against B3LYP-D3BJ/def2-TZVP/SMD (vertical SPs): barrier, spin
  ordering, exoergicity and product near-degeneracy all confirmed; **encounter well depth is
  functional-sensitive** (−6.5 vs +0.3 kcal/mol) and is the least robust number.
* RRHO + 1 atm→1 M correction is approximate in solution; low-mode entropy sensitivity bounded
  by Truhlar quasi-harmonic recomputation (association ΔG 3.0–3.8, overall ΔG‡ 4.3–5.0
  kcal/mol); explicit-solvent entropy effects remain unquantified.
* TS connectivity from displacement relaxations, not full IRC; multidimensional PT TS not
  located (1-D scan gives only a constraint-artifact upper bound).
* Implicit solvent only; no explicit MeCN, counterion, base, or potential effects.
* Pyridine vs NH₃ axial-ligand representativeness (obs_02).
* Far-approach run hit 200-cycle limit; last frame refined separately; trajectory ≠ MEP.

## 8. Evidence and reproducibility

All computation ran as managed Chemistry MCP jobs (92 native ORCA starts, 23 analysis programs;
7 failed, 13 cancelled/interrupted — all accounted in `report/results.json` records and resource
usage: 279.3 job-wall-hours, 2024.9 core-hours). Native decks live in `code/orca_correct/`,
`code/orca_ref/`, `code/orca_hybrid/`; analysis programs in `code/*.py`; every decisive log,
structure and derived table is preserved under `outputs/execution_jobs/<job_id>/` and hashed in
the artifact manifest.
The consolidated quantity table is
`outputs/execution_jobs/job_b49d063fd5fb4fff8dcf306077a16ea7/outputs/analysis/final_summary_v3.json`.
`report/results.json` contains the full machine-readable records, results (with definitions,
conditions, references and uncertainty), claims, decision log and validity checks referenced
above.