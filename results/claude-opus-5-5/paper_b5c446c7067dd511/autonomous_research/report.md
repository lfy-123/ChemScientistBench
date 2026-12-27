# Triplet-to-S1 electronic account for Ph-mP, Na-mP, An-mP and Py-mP

## 1. Direct answer

All four molecules were treated as isolated molecules. Vertical states were computed at each molecule's own S0 minimum.

- **T1 does not connect directly to S1 in any molecule.**
  - The vertical S1–T1 gaps are 0.88–1.31 eV with B3LYP and 1.46–1.99 eV with CAM-B3LYP.
  - For Na-, An- and Py-mP, T1 sits on the appended aromatic group, while S1 is centred on the phenanthroimidazole (PI) core or is a PI→Ar mixed state.
- **The electronically supported possibility is a higher triplet Tn lying close to S1** (a high-lying, "hot-exciton"-type Tn→S1 route). We report this as an electronic possibility only, not as a rate or a dominant pathway.
  - **Ph-mP and Na-mP:** Tn is a PI-centred ³LE (ππ*) triplet 0.08–0.21 eV below S1. S1 is PI-centred with partial PI→Phe/Ar charge transfer (CT fraction q_CT = 0.34–0.69). The identity of this triplet is the same with both functionals (B3LYP T4 ↔ CAM-B3LYP T7, matched by spatial character).
  - **Py-mP:** a near-S1 triplet exists with both functionals (0.11 eV and 0.03 eV below S1), but its character changes between them. With B3LYP it is PI-local; with CAM-B3LYP it is pyrene-centred with PI admixture (similarity to S1 = 0.89).
  - **An-mP:** no assignment is stable across functionals, so this case is **unresolved**. With B3LYP the nearest triplet is a PI-mixed T3 0.02 eV below S1, but with low similarity to S1 (0.44). With CAM-B3LYP, S1 becomes anthracene-local, and the character-matched triplet is the anthracene-local T4 0.29 eV below S1. The B3LYP counterpart of that triplet lies 0.22 eV *above* S1.
- **Effect of aromatic substitution (general relationship).** Going from phenyl to naphthyl to anthryl/pyrenyl:
  - T1 moves onto the appended group and drops in energy. B3LYP T1: 2.62, 2.56, 1.76, 2.04 eV (Ph, Na, An, Py). CAM-B3LYP T1: 2.55, 2.42, 1.51, 1.80 eV.
  - The electron density of S1 shifts onto the appended group. The normalized S1 electron population on Ar is 0.17, 0.41, 0.90, 0.73 (B3LYP) and 0.07, 0.13, 0.94, 0.70 (CAM-B3LYP).
  - The S1–T1 gap widens, and more Ar-local triplets appear below S1.
  - These trends are supported. A *fine ordering* of the S1–Tn gaps across the four substituents is **not** supported: the gaps (0.02–0.21 eV) are smaller than the spread between functionals, and the triplet identities for An and Py change with the functional.

## 2. Workflow, software and parameters

| Step | Software | Method / settings |
|---|---|---|
| Start structures | RDKit (managed job `job_7bc46ba2…`) | Atom-mapped SMILES; ETKDGv3, 20 conformers, seed 20261213; MMFF94; lowest-energy conformer used. Fragments made by cutting the 3 inter-ring single bonds. |
| S0 optimization + frequencies | Gaussian 16 C.01 | B3LYP-D3(BJ)/6-31G(d), gas phase, Opt Freq Int=UltraFine SCF=Tight, 12 cores. All four reached a stationary point with 0 imaginary frequencies (lowest modes 18.3, 12.6, 8.9, 10.1 cm⁻¹ for Ph, Na, An, Py). |
| Vertical states | Gaussian 16 C.01 | TD(NStates=12,50-50), full TDDFT, 12 singlets + 12 triplets each, run with **B3LYP** and **CAM-B3LYP**/6-31G(d) at the S0 minimum (Geom=AllCheck). CI coefficients printed down to 10⁻⁴ (IOp(9/40=4)). |
| Fragment transition-density analysis | TheoDORE via `theodore_compat` (cclib reader) | Four fragments: PI core, Phe (C2-phenylene), Tol (N-tolyl), Ar (appended group). Om_formula=2, eh_pop=1. |
| Combined analysis | Managed Python job `code/analyze_states.py` (`job_37243a5f…`) | See definitions below. |

No temperature enters the results (vertical electronic energies only). Charge 0 and singlet S0 throughout.

**Definitions used in the combined analysis**
- Normalized hole population on fragment k: h_k = H_k / ΣH. Normalized electron population: e_k = E_k / ΣE.
- CT fraction: q_CT = CT / Ω.
- Spatial similarity between two states: S(A,B) = 1 − ¼(Σ|Δh| + Σ|Δe|), which runs from 0 to 1.
- Labels: LE if q_CT < 0.30 and one fragment holds ≥ 0.60; CT if q_CT ≥ 0.50; otherwise MIX. These are naming conventions only. The fragment numbers are the evidence.
- States are matched between functionals by maximum S, not by root number.

## 3. Key intermediate results

In the tables below, h and e are normalized populations listed as PI/Phe/Tol/Ar. State names count within each multiplicity.

### S1 and T1

| Molecule | Functional | S1 (eV) | f | q_CT(S1) | S1 h | S1 e | T1 (eV), character | S1−T1 (eV) |
|---|---|---|---|---|---|---|---|---|
| Ph-mP | B3LYP | 3.497 | 0.797 | 0.59 | .81/.14/.01/.04 | .40/.38/.05/.17 | 2.619, PI+Phe | 0.878 |
| Ph-mP | CAM | 4.002 | 0.876 | 0.34 | .78/.17/.01/.04 | .65/.27/.01/.07 | 2.546, LE(PI) | 1.456 |
| Na-mP | B3LYP | 3.436 | 0.691 | 0.69 | .75/.16/.01/.09 | .26/.30/.03/.41 | 2.560, LE(Ar) | 0.876 |
| Na-mP | CAM | 4.005 | 0.926 | 0.34 | .72/.17/.01/.11 | .60/.26/.01/.13 | 2.418, LE(Ar) | 1.587 |
| An-mP | B3LYP | 3.066 | 0.275 | 0.52 | .38/.13/.00/.49 | .03/.07/.00/.90 | 1.756, LE(Ar) | 1.310 |
| An-mP | CAM | 3.494 | 0.346 | 0.09 | .03/.05/.00/.92 | .02/.05/.00/.94 | 1.508, LE(Ar) | 1.986 |
| Py-mP | B3LYP | 3.112 | 0.675 | 0.74 | .62/.17/.01/.21 | .09/.17/.01/.73 | 2.037, LE(Ar) | 1.075 |
| Py-mP | CAM | 3.699 | 1.123 | 0.28 | .17/.14/.00/.68 | .12/.17/.01/.70 | 1.804, LE(Ar) | 1.895 |

### Triplets near S1

ΔE = E(T) − E(S1); S = similarity to S1.

| Molecule / functional | Nearest triplet below S1 | Other relevant triplets |
|---|---|---|
| Ph B3LYP | T4, −0.080 eV, PI+Ar (h .62/.11/.01/.26), S=0.77 | T3 LE(PI) −0.169 eV; T5 LE(PI) +0.107 eV; T6 LE(Tol) +0.141 eV (S=0.26, not relevant) |
| Ph CAM | T7, −0.201 eV, LE(PI) (h .92), S=0.79 | T6 PI/Phe/Ar −0.273 eV; T8 LE(PI) +0.173 eV |
| Na B3LYP | T4, −0.100 eV, LE(PI) (h .93/e .97), S=0.56 | T5 LE(PI) +0.079 eV; T8 CT(PI→Ar) +0.346 eV, S=0.87 |
| Na CAM | T7, −0.206 eV, LE(PI), S=0.69 | T6 LE(PI) −0.349 eV, S=0.88; T8 LE(Ar) +0.034 eV, S=0.25 |
| An B3LYP | T3, −0.018 eV, PI-mixed, S=0.44 | T4 CT(PI→Ar) +0.182 eV; T5 LE(Ar) +0.218 eV, S=0.71 |
| An CAM | T5, −0.069 eV, LE(Tol), S=0.03 (not relevant) | T4 LE(Ar) −0.293 eV, S=0.94; T7 LE(Ar) +0.155 eV |
| Py B3LYP | T3, −0.106 eV, LE(PI), S=0.65 | T5/T6 Ar/PI+Ar +0.25–0.27 eV, S≈0.75–0.85 |
| Py CAM | T8, −0.028 eV, Ar (h .26/.09/.00/.65), S=0.89 | T9 LE(Ar) +0.023 eV; T7 PI+Ar −0.087 eV |

### Checks on how states correspond between functionals

- With CAM-B3LYP, every S1 rises by 0.43–0.59 eV and loses CT fraction, while T1 falls by 0.07–0.25 eV. This is what is expected when S1 carries partial CT character and T1 is localized.
- An-mP shows that root energies alone can mislead: T3 is 3.0483 eV with both functionals, yet the two states have different character (PI→Ar with B3LYP, PI/Phe with CAM-B3LYP).
- The tolyl-local triplets (Ph B3LYP T6, An CAM T5, Py CAM T4) lie close to S1 in energy but have S ≤ 0.26, so they are excluded from the account despite the proximity.

## 4. Claims and their status

- **Supported**
  - No direct T1→S1 route in any molecule.
  - A PI-centred ³LE Tn below S1, stable across functionals, for Ph-mP and Na-mP.
  - A near-S1 triplet for Py-mP whose identity depends on the functional.
  - The general substituent relationship (T1 moves onto the appended group and drops; S1 electron density shifts onto the appended group; the S1–T1 gap widens).
  - The finding that no fine ordering is supported.
- **Unresolved**
  - The near-S1 triplet assignment for An-mP.
  - Whether two T1 excitations can reach S1 (2E(T1) − E(S1) for An-mP: +0.45 eV B3LYP / −0.48 eV CAM-B3LYP; for Py-mP: +0.96 / −0.09 eV). The sign depends on the functional, and relaxed T1 energies were not computed.
- **Withdrawn (exploratory)**: "S1 is a strongly CT-dominated HLCT state in all four." CAM-B3LYP reduces q_CT to 0.09–0.34, so only partial CT is supported.
- **Rejected**: a fine monotonic ordering of S1–Tn gaps with substituent size.

## 5. Output files

**Analysis outputs**
- Combined state table (all 192 states, normalized populations, labels, ΔE, S): `outputs/execution_jobs/job_37243a5f24304758b54e61eb0f7521ed/outputs/analysis/state_character_table.csv`
- Summary (S1, T1, near-S1 triplets, cross-functional matches, trend): `outputs/execution_jobs/job_37243a5f24304758b54e61eb0f7521ed/outputs/analysis/state_character_summary.json`

**Native Gaussian logs**

| Molecule | S0 opt+freq | TD B3LYP | TD CAM-B3LYP |
|---|---|---|---|
| Ph-mP | `job_b24ff47f…` | `job_db9f7457…` | `job_3abfc1ad…` |
| Na-mP | `job_98d9c303…` | `job_dd03d16c…` | `job_610336bb…` |
| An-mP | `job_425be058…` | `job_60e04fae…` | `job_d10cb000…` |
| Py-mP | `job_cd9b73ac…` | `job_e88503b4…` | `job_739e157e…` |

Each log is the `stdout.log` in `outputs/execution_jobs/<job>/`.

**TheoDORE tables**: `tden_summ.txt` and `ehFrag.txt` in `outputs/execution_jobs/<job>/`.

| Molecule | B3LYP | CAM-B3LYP |
|---|---|---|
| Ph-mP | `job_b4714ce1…` | `job_7d75d73e…` |
| Na-mP | `job_24d07362…` | `job_a7b100cf…` |
| An-mP | `job_ccf98603…` | `job_1e91bf41…` |
| Py-mP | `job_dc44bcb9…` | `job_b815df00…` |

**Inputs and code**
- Gaussian TD inputs: `code/gaussian_td/*.com`
- TheoDORE inputs: `code/theodore/*_dens_ana.in`
- Structure builder: `code/build_structures.py`
- Start structures and fragment definitions: `outputs/execution_jobs/job_7bc46ba2a65545628b8dfa4238ac0a24/outputs/structures/`

No reaction energies were computed, so no stoichiometric expression applies.

## 6. Failed attempts

- The first TheoDORE run (`job_3da17ae6…`) called the `theodore` entry point with a subcommand and printed "Error: Too many arguments". A follow-up help query (`job_06f9726b…`) confirmed that this entry point accepts no subcommand. All analyses were rerun through `theodore_compat` with identical inputs, and no result from the failed run was used.
- One analysis-program request was rejected before execution because the input/output names were not valid identifiers. The names were corrected and the program resubmitted.

## 7. Limitations

- **Vertical only.** These are vertical TDDFT energies: no relaxed or adiabatic gaps, no spin-orbit coupling, no rates. The Tn→S1 account is an electronic possibility only.
- **CT fraction is method-dependent.** The quantitative CT fraction of S1 changes with the functional (B3LYP 0.52–0.74, CAM-B3LYP 0.09–0.34). The two functionals bracket it rather than fix it.
- **Basis and TDDFT variant.** 6-31G(d) has no diffuse functions. Full TDDFT was used for the triplets, not TDA, which can underestimate low triplets. The TD step omits D3(BJ), which shifts only the total S0 energy and not the excitation energies.
- **Single conformer.** One S0 conformer was used per molecule. The torsional surfaces are very soft (Ph-mP's frequency-step displacement criterion was not met because of a flat torsion, although the forces converged and no imaginary mode was found).
- **Gas phase.** The THF measurement context (10⁻⁵ M) was not modelled.

## 8. Remaining questions

- Spin-orbit couplings between S1 and the identified Tn.
- Relaxed S1, Tn and T1 energies.
- Higher-level checks (TDA, ADC(2), STEOM) of the An-mP and Py-mP near-S1 triplets.
- Sensitivity to conformer and torsion.
- Solvent effects on the CT-admixed S1.
