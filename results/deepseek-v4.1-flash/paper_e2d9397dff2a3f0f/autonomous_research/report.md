# Local mechanism of N–N bond formation between a Ru–bda nitrido complex and NH₃ in acetonitrile

**Paper id** `paper_e2d9397dff2a3f0f` · schema `batch4.open_research.v2`

---

## Research question

What local mechanism best accounts for N–N bond formation between the supplied nitrogen-containing
Ru–bda complex and NH₃ under the specified conditions (MeCN, 298.15 K), and what role, if any, does
the ligand environment play?

Everything below is scoped to **one local reactive event** involving the intact composition
RuC₂₂H₁₆N₅O₄ of net charge +1 plus one neutral NH₃. No electrocatalytic cycle, no N₂ yield, no
turnover frequency, no global rate-determining step and no cross-ligand ranking is claimed.

---

## 1. The starting structure and its electronic description

The composition was read as a five-coordinate nitrido complex: a terminal nitride on the fifth
nitrogen (atom 47), ruthenium coordinated by four pyridyl nitrogens (atoms 17, 18, 30, 41) in a
κ²-N,N arrangement of the two bda-type chelates, and two carboxylate groups that are **not** bound
to the metal (Ru–O ≥ 3.09 Å). Optimisation and numerical frequencies give a C₁ minimum with
**138 real modes and no imaginary mode** (job `job_7ef972ab…`).

| quantity | value | source |
|---|---|---|
| Ru–N(nitride) | **1.567 Å** | `outputs/structs/R_singlet_opt.xyz` |
| Mayer bond order Ru–N47 | **2.81** | population single point |
| Loewdin charge N47 / Ru | **+0.315 / −0.217** | population single point |
| Ru–N donors | 2.096–2.134 Å, N(donor)–Ru–N(nitride) 102.5–107.7° | geometry |
| Ru–O(carboxylate) | 3.091 / 3.108 Å (Mayer 0.19) | geometry |
| O15···N47 / O3···N47 | **2.601 / 2.732 Å** | geometry |
| O15–Ru–N47 / O3–Ru–N47 | 56.7° / 62.0° | geometry |
| vertical singlet–triplet gap | **48.0 kcal/mol** (`<S²>` = 2.013) | triplet single point |
| HOMO–LUMO gap | 2.68 eV; LUMO = Ru d_z²/nitride p (MO 115) | population single point |

The nitride is strongly covalent and electrophilic (short bond, high bond order, positive N), and
the LUMO is metal–nitride in character — there is **no low-lying ligand π* acceptor** available at
this geometry.

### Access to the nitrogen site

A Fibonacci-sphere map (600 directions, hard-sphere clearance 2.8 Å heavy / 2.2 Å any atom) shows
that the nitride sits in a **narrow but open** channel between two pendant carboxylates:

- **21.2 %** of all directions are clear at a 3.0 Å probe (26.7 % at 3.5 Å);
- **every one** of the 38 directions inside a 30° cone around the Ru–N outward axis is clear at both
  radii (fraction 1.00, no blocking atom) — but that cone subtends only **6.3 %** of direction space;
- the clearance along the axis rises from 2.60 Å (O15) at the nitride to 2.93 Å at +1.5 Å and
  3.19 Å at +2.0 Å, so a ligand atom can approach along the axis but only through a narrow corridor.

There is no donor *trans* to the nitride. The two carboxylate oxygens sit **laterally** at 2.601 and
2.732 Å from the nitride N (87° and 93° from the outward axis) while remaining unbound to Ru
(3.09–3.11 Å): they flank the channel rather than capping it. Access to the N site is therefore open
but geometrically confined, and the carboxylates are positioned to act as hydrogen-bond acceptors
right beside the nitride — which is exactly the motif the selected mechanism exploits.

> *Correction.* An earlier version of this map divided the 38 clear cone directions by all 600
> directions and reported "6.3 % of the axial cone is clear", which read as a blocked axial channel.
> That was a normalisation error; the independent recomputation (job `job_553b00bc…`) shows the cone
> is fully open and that 6.3 % is its solid-angle share. The blocked-channel interpretation is
> withdrawn. The mechanism choice does not depend on it: it rests on the encounter-energy comparison
> in §2.1.

---

## 2. Candidate local mechanisms and the selected route

Five chemically distinct hypotheses were built and compared against the **same reference state**,
E(R) + E(NH₃), at B3LYP-D3BJ/def2-SVP with CPCM(acetonitrile):

| # | hypothesis | outcome | ΔE (kcal/mol) |
|---|---|---|---|
| H1 | direct attack along the Ru–N axis | rigid on-axis adduct, N–N 3.30 Å, no contacts | **−1.86** |
| H2 | H-bond docking on carboxylate, then proton-coupled coupling | relaxed with N–N held 4.27 Å | **−7.04** |
| H3 | proton to ligand first, then coupling | H on O15, N–N 4.27 Å, no bond | **+66.89** |
| H4 | proton to nitride first, then coupling | static guess +44.58; relaxation **collapses to H2-type product** | −55.28 |
| H5 | NH₃ bound *trans* to the nitride as the reactive adduct | Ru–NH₃ 2.395 Å, N–N still 3.995 Å | −22.75 |

**Selected route: H2 — outer-sphere, proton-coupled N–N coupling assisted by a pendant carboxylate.**

### 2.1 The encounter complex is ligand-docked, not metal-bound

The hydrogen-bonded adduct (N···O15 3.08–3.10 Å, H···O 2.06–2.08 Å, N–N 4.27 Å) is lower than
the on-axis adduct by **5.2 kcal/mol** if the hydrogen-bonded structure is relaxed against a rigid
on-axis adduct, and by **2.0 kcal/mol** when both are compared as rigid structures
(−3.88 vs −1.86 kcal/mol). The on-axis adduct was never relaxed, so 2.0 kcal/mol is the
relaxation-matched number and 5.2 kcal/mol is an upper bound; an independent GFN2-xTB/ALPB
calculation at the two rigid geometries gives **4.0 kcal/mol** in the same direction. Fragment analysis at the rigid geometry gives an
interaction energy of **−4.26 kcal/mol**, with framework and ammonia deformation costing only
0.14 and 0.24 kcal/mol (no counterpoise correction, so the attraction is a lower bound in
magnitude).

NH₃ *does* bind at the open site trans to the nitride (−22.75 kcal/mol, Ru–N 2.395 Å, Mayer 0.41),
but that adduct keeps the two nitrogens on opposite sides of the metal (N–N 3.995 Å). It is a
**non-productive thermodynamic sink**, not the coupling precursor; no path from it to the product
was found.

### 2.2 The approach profile: bond order grows before any proton moves

Three constrained optimisations with the ammonia held intact show a monotonic electronic decrease
while the N–N bond order develops and one carboxylate opens:

| N–N (Å) | ΔE (kcal/mol) | B(N47–N48) | Ru–O3 (Å) | N–H (Å) |
|---|---|---|---|---|
| 2.55 | −8.55 | 0.11 | 2.156 (chelate opened) | 1.02–1.03 |
| 2.10 | −8.15 | 0.39 | 2.12 | 1.02–1.03 |
| 1.80 | −15.06 | 0.75 | 2.10 | 1.02–1.03 |

At 1.80 Å the ammonia is still intact (closest H···N47 2.06 Å). Bond formation and deprotonation
are therefore **not obligatorily concerted at the electronic level**, but the ligand must give up
its bidentate carboxylate (Ru–O3 3.09 → 2.16 Å) to let the nitride move.

### 2.3 The product: Ru–N=NH₂ with the proton on the carboxylate

Fully relaxed N–N coupled product (job `job_55f98e7b…`, `job_1650e596…`):

- **N–N 1.259 Å**, Mayer bond order **1.57**;
- Ru–N47 1.874 Å (Mayer 1.275, down from 2.81), Ru–N48 2.773 Å (Mayer 0.204);
- N47–N48–Ru angle 123.2°;
- **N47 carries no proton**; N48 is an NH₂ group;
- one ammonia proton is on **O15**: O–H 0.978 Å, N47···H 2.125 Å (N–H···O 141.5°), and the
  C14–O15 / C14–O16 distances 1.327 / 1.209 Å show a **carboxylic acid** has formed;
- the second NH₂ proton is hydrogen bonded to O3 (H···O 1.471 Å);
- Loewdin: Ru −0.500, N47 +0.061, N48 +0.186.

The total charge (+1) and electron count (240) are unchanged from the reactants, so this is a
**proton-coupled internal redistribution**, not an oxidation.

### 2.4 Competing proton demands are less favourable

- Proton transfer to the ligand **without** N–N formation costs **+66.9 kcal/mol** — a zwitterion
  in a continuum solvent is heavily penalised. Proton transfer to the carboxylate is only
  favourable when it is **paid for by N–N bond formation**.
- A **proton-on-nitride** tautomer is not a minimum. Its static guess is +44.6 kcal/mol, but
  unconstrained relaxation (job `job_469ee413…`) migrates the proton onto carboxylate O3 and
  converges to the *same kind of* N–N coupled product (N–N 1.252 Å, Mayer 1.60, −55.3 kcal/mol,
  within 0.5 kcal/mol of P1). H4 therefore does not survive as a distinct intermediate, and the
  model cannot say which carboxylate ends up protonated.

### 2.5 Energetics: what is and is not a barrier

| quantity | value | status |
|---|---|---|
| ΔE (SVP), R + NH₃ → product | −54.78 kcal/mol | electronic, SVP |
| ΔE (TZVP single points at SVP geometries) | **−39.10 kcal/mol** | basis check (−15.7 kcal/mol shift) |
| **ΔG (1 mol/L, 298.15 K)** | **−41.52 kcal/mol** | all three species through one quasi-harmonic engine |
| ΔG, purely harmonic variant | −40.98 kcal/mol | same three outputs, RRHO |
| ΔG, superseded mixed-engine value | −45.30 kcal/mol | ORCA RRHO product + qh reactants; not used |
| xTB relaxed N–N barrier | 6.37 kcal/mol at 2.25 Å | semi-empirical, **not transferred** |
| triplet at product geometry | +37.7 kcal/mol above singlet (`<S²>` 2.015) | single point |

**No Gibbs activation energy is reported.** The xTB saddle search reported force convergence but
returned a structure with N–N 4.49 Å and the ammonia 6.10 Å from Ru — it left the coupling region
and is not the coupling saddle. The DFT ScanTS along the same coordinate was cancelled after its
first point. The monotonic three-point electronic profile is **not** a barrier and is not converted
into one; the finite electronic path energy, the reaction Gibbs energy and the xTB coordinate
barrier are kept as three explicitly distinct quantities.

The product geometry is not a fully converged minimum: numerical frequencies give 149 real modes
plus **one imaginary mode at −38.58 cm⁻¹** out of 150 vibrational modes (next mode 21.9 cm⁻¹), and the geometry stops 30× above
the TightOpt gradient threshold. An independent GFN2-xTB Hessian at the same geometry has zero
imaginary modes, which favours "incomplete relaxation along a soft mode" over "nearby saddle", but
this is not proven. The −41.5 kcal/mol Gibbs value therefore carries a realistic error of
5–10 kcal/mol. All three species are now put through the **same** GoodVibes 4.3.0 quasi-harmonic
analysis at 1 mol/L (job `job_89fb4b7d…`), which reproduces the ORCA product SCF energy exactly; an
earlier −45.3 kcal/mol estimate mixed an ORCA harmonic product term with quasi-harmonic reactant
terms and is superseded. The 3.8 kcal/mol difference is almost entirely the product's
quasi-harmonic entropy (3.1 kcal/mol), the rest being the 1 M conversion now applied inside the
tool.

---

## 3. The role of the ligand environment

Atom-resolved evidence supports three distinct, non-spectator roles for the bda/pyridine framework:

1. **Docking site.** Carboxylate O15 hydrogen bonds NH₃ at 3.08–3.10 Å and organises the encounter,
   making the ligand-docked adduct more stable than the on-top adduct by 2.0 kcal/mol at matched
   (rigid) relaxation or up to 5.2 kcal/mol with the hydrogen-bonded structure relaxed — and by
   4.0 kcal/mol in GFN2-xTB/ALPB. Because the axial channel is open but narrow (§1), the hydrogen bond is what
   positions the ammonia next to the nitride with a defined geometry rather than leaving it to a
   low-probability axial approach.
2. **Proton acceptor.** The proton that leaves ammonia ends on a carboxylate oxygen
   (O–H 0.978 Å in P1; C–O 1.327 vs 1.209 Å). Uncoupled proton transfer to that same oxygen costs
   +66.9 kcal/mol; coupled to N–N formation the whole step is exergonic by 41.5 kcal/mol (Gibbs, 1 M).
   A proton-on-nitride alternative is not a minimum. The ligand therefore **replaces nitrogen as
   the proton sink**. In P1 the accepting oxygen is O15 — the very atom that docks NH₃ in the
   encounter complex, so docking and proton relay use the same site. This does not discriminate
   between the two carboxylates: relaxing the proton-on-nitride guess gives the same kind of product
   with the proton on O3 at −55.3 kcal/mol (vs −54.8 for P1). The model establishes the
   carboxylate-assisted, proton-coupled product **family**, not which carboxylate is protonated.
3. **Coordination-sphere buffer.** One carboxylate opens from bidentate to monodentate during the
   approach (Ru–O3 3.09 → 2.16 Å, Mayer 0.19 → 0.56) and is released again in the product
   (Ru–O3 ≈ 3.4 Å), letting the nitride move toward the incoming ammonia without disrupting the
   pyridine donors (which stay at 2.10–2.13 Å throughout).

**What is not established:** no evidence for ligand redox non-innocence was found — the electron
count and charge are unchanged and the spin density stays on the Ru–N unit — but this role is
neither supported nor excluded by the present data. No global kinetic claim is made: the finite
model establishes a mechanism and a thermodynamic driving force, not a rate.

---

## 4. Uncertainty, failures and scope

**Decisive limitations**

- No validated N–N coupling saddle, therefore **no activation Gibbs energy**.
- Product is a near-minimum with one −38.6 cm⁻¹ mode; ΔG error ~5–10 kcal/mol.
- Basis effect on ΔE is 15.7 kcal/mol (SVP vs TZVP single points); no TZVP re-optimisation.
- Continuum solvent only: no explicit MeCN, counter-ion, acid, base or electrode. Zwitterionic
  states (H3) are penalised by this treatment.
- The 2.55 and 2.10 Å constrained points did not reach TightOpt (32 and 27 cycles).

**Recorded failures** (see `failure_report` and the `failed`/`interrupted` records)

- xTB saddle search left the coupling region (N–N 4.49 Å) — unusable.
- DFT ScanTS cancelled for resources before the second scan point.
- Two product frequency attempts killed by job memory limits at 12 and 16 MPI ranks; the same
  request succeeded with 8 ranks.
- Several exploratory structures built in early segments had a malformed ammonia geometry
  (H–N–H 73.5/147°); all such energies are **withdrawn** and none appear in this report. Every
  structure used here was rebuilt and verified (H–N–H 106.5° or fully relaxed).
- The first steric map mis-normalised the axial-cone figure (reporting the cone's solid-angle share
  as if it were the blocked fraction). It was recomputed independently; the corrected statement is
  in §1 and the earlier interpretation is withdrawn.
- The first Gibbs reaction energy mixed an ORCA harmonic product term with quasi-harmonic reactant
  terms; all three species were re-run through GoodVibes and the mixed value is reported only as
  superseded.

**Scope statement.** This work establishes a local, proton-coupled, ligand-assisted mechanism for
N–N bond formation and the ligand's docking / proton-accepting / chelate-buffering roles. It does
not establish the electrocatalytic cycle, N₂ yield, turnover frequency, a global rate-determining
step, or a ranking of other ligand systems.

---

## 5. Key artifacts

| file | content |
|---|---|
| `outputs/execution_jobs/job_5a821e19…/outputs/analysis/final_numbers.json` | every relative electronic energy and structural/bonding descriptor |
| `outputs/execution_jobs/job_89fb4b7d…/outputs/analysis/dG_consistent.json` | the 1 M Gibbs reaction energy with all species from one engine |
| `outputs/execution_jobs/job_553b00bc…/outputs/analysis/sterics_recheck.json` | corrected nitride accessibility map and axial clearance profile |
| `code/final_numbers.py` | the managed analysis program that produces it from the immutable logs |
| `outputs/structs/R_singlet_opt.xyz` | reactant minimum |
| `code/sp/G6.xyz`, `G6_relaxed.xyz` | hydrogen-bonded encounter complex, rigid and relaxed |
| `code/sp/P1sing_opt.xyz`, `P2d_final.xyz` | the two independently relaxed routes to the coupled product |
| `outputs/execution_jobs/job_1650e596…/stdout.log` | product frequencies and thermochemistry |
| `outputs/execution_jobs/job_0089397f…/…/ts_final_geometry.xyz` | the failed xTB saddle (N–N 4.49 Å) |

The complete manifest with SHA-256 digests is in `report/results.json`.