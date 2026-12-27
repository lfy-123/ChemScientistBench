# Molecular electronic evidence for the IR780 / Cy1 / Cy2 sensitization contrast and triplet-energy compatibility with rubrene

**Paper:** paper_e0791c047a731974 · **Date:** 2026-12-10 · **Mode:** autonomous_research

---

## 1. Direct answer

All energies below are **electronic energies in eV** (no zero-point or thermal terms) for the complete,
counterion-free molecules in a **CPCM chloroform continuum**, matching the chloroform solution context of
the experiments (10 µM sensitizer + 1.5 mM rubrene, argon-saturated).

**State-resolved vertical diagram at each sensitizer's S0 minimum** (TDA-TDDFT PBE0-D3BJ/def2-TZVP,
linear-response CPCM; energies relative to the electronic S0 energy at that same geometry):

| molecule | S1 (vert) | T1 (vert) | T2 (vert) |
|---|---|---|---|
| IR780 (C36H44ClN2+) | 2.102 | 1.007 | 2.255 |
| Cy1 (C34H38ClI2N2+) | 2.048 | 1.002 | 2.200 |
| Cy2 (C27H29N2O2Se2+) | 2.073 | 1.142 | 2.256 |
| rubrene (C42H28) | 2.349 | 1.235 | 2.512 |

**Electronic adiabatic T1 gaps** (E_el[T1 minimum, mult 3] − E_el[S0 minimum, mult 1], same solvent treatment):

| molecule | def2-SVP (optimization level) | def2-TZVP//SVP, PBE0-D3BJ | def2-TZVP//SVP, B3LYP-D3BJ |
|---|---|---|---|
| IR780 | 0.969 | 0.971 | 0.981 |
| Cy1 | 0.967 | 0.967 | 0.977 |
| Cy2 | 1.084 | **1.098** | 1.094 |
| rubrene | 0.972 | 0.976 | 1.016 |

**Explanation of the contrast.** The observed triplet-yield order (Cy2 23 % > Cy1 9 % > IR780 7 %) is **not**
explained by heavy-atom identity alone — Cy1 carries two iodine atoms (Z = 53) yet performs worse than Cy2,
whose heaviest atoms are selenium (Z = 34). The computed electronic structure shows why: in Cy2 the selenium
atoms are integral parts of the conjugated chromophore, carrying **13.1 % of the HOMO, 9.5 % of the LUMO and
11.4 % of the relaxed T1 spin density**, whereas the iodine atoms of Cy1 contribute only **3.0 % / 0.7 %** of
the HOMO/LUMO and 0.8 % of the T1 spin density, and the chlorine of IR780 contributes **0.1 % / 2.2 %** and
0.5 %. Cy2 additionally has the **smallest vertical S1–T1 gap (0.931 eV** vs 1.046 eV for Cy1 and 1.095 eV for
IR780) and a near-resonant T2 (2.256 eV ≈ S1 2.073 eV). Heavy-atom participation in exactly the orbitals that
form S1 and T1, together with the small singlet–triplet gap, provides the strongest effective spin–orbit
coupling pathway for Cy2 — consistent with its highest triplet yield. Because the iodine of Cy1 sits on the
periphery (its lone-pair orbitals are separate from the frontier π system), it enhances intersystem crossing
only weakly, leaving Cy1 only slightly above IR780.

**Triplet-energy compatibility with rubrene.** Signed donor-minus-rubrene adiabatic T1 differences
(positive = donor triplet above rubrene = exergonic triplet transfer), all under matched definitions:

| sensitizer | def2-SVP level | TZVP//SVP, PBE0-D3BJ | TZVP//SVP, B3LYP-D3BJ |
|---|---|---|---|
| IR780 | −0.003 | −0.005 | −0.035 |
| Cy1 | −0.005 | −0.009 | −0.039 |
| Cy2 | **+0.113** | **+0.122** | **+0.078** |

**Cy2 is the only sensitizer with a robustly positive margin** (+0.08 to +0.12 eV under every convention
tested): its triplet energy is high enough to transfer to rubrene exergonically. IR780 and Cy1 sit at or
marginally below rubrene's triplet (−0.003 to −0.039 eV): their transfer is **thermodynamically marginal —
conditionally compatible within the method spread, not clearly exergonic**. This energetic alignment, combined
with the intersystem-crossing efficiency above, rationalizes why Cy2 sensitizes rubrene most effectively.
These are isolated-molecule thermodynamic statements; they do not constitute ISC or transfer *rates*.

---

## 2. Workflow, software and parameters

1. **Structure build** (managed Python, RDKit, core runtime; `code/build_structures.py`): the four
   `data/*_identity.json` mapped SMILES were parsed with explicit H retained, E/Z double-bond stereochemistry
   preserved; formulas, atom counts and net charges verified against the identity files; 24 ETKDGv3 conformers
   embedded, MMFF94s-relaxed (UFF fallback for Cy2), lowest-energy conformer kept.
2. **xTB pre-optimization** (native, xtb 6.7.1): `xtb mol.xyz --gfn 2 --opt --alpb chloroform --chrg <q>`,
   converged for all four molecules.
3. **ORCA 6.1.1 optimizations** (native; 12 cores, %maxcore 3000 each):
   `! [UKS] PBE0 D3BJ def2-SVP CPCM(chloroform) RIJCOSX Opt TightSCF DefGrid2` with `* xyzfile <q> <1|3> geom.xyz`;
   S0 = closed-shell singlet, T1 = UKS triplet. Iodine uses def2-ECP automatically (verified in the Cy1 output:
   "Type I ECP Def2-ECP (replacing 28 core electrons)").
4. **Vertical excited states** (native): `! PBE0 D3BJ def2-TZVP CPCM(chloroform) RIJCOSX TightSCF DefGrid2` with
   `%tddft nroots 6 maxdim 3 tda true DoNTO true NTOStates 1,2,3` — first pass computed singlets only, so
   additional runs with `triplets true` produced the singlet–triplet roots (returned after the six singlet
   roots, ⟨S²⟩ = 2.000). NTOs were saved for states 1–3.
5. **Single points for adiabatic gaps** (native): `! [UKS] {PBE0|B3LYP} D3BJ def2-TZVP CPCM(chloroform)
   RIJCOSX TightSCF DefGrid2` on the SVP-optimized S0 and T1 geometries (two functionals = method sensitivity).
6. **Managed analysis** (`code/collect_orca.py`, `code/analyze_mo.py`, core runtime): ORCA log parsing
   (energies, states, Loewdin spin populations) and element-resolved Mulliken gross populations of the frontier
   MOs from `orca_2json` exports (`{"MOCoefficients": true, "Basisset": true, "1elIntegrals": ["S"]}`).
   MO indices follow ORCA's 0-based TDDFT convention (verified against orbital occupancies: 145 occupied MOs for
   IR780's 290 electrons; 161 for Cy1 with the def2-ECP valence space).

Temperature is not a variable (electronic energies only). Every result carries: molecular identity from the
supplied identity files, charge (+1 cations / neutral rubrene), multiplicity (1 for S0, 3 for T1), state,
CPCM chloroform solvent, and the electronic-energy reference stated above.

---

## 3. Key intermediate results and arithmetic

**Donor–acceptor margin arithmetic** (margin = adiabatic T1(donor) − adiabatic T1(rubrene)), PBE0-D3BJ
def2-TZVP//def2-SVP, energies in Hartree:

```
IR780:  E_T1 = -1966.538411, E_S0 = -1966.574105  -> gap = 0.035694 Eh = 0.9713 eV
Cy1:    E_T1 = -2482.223802, E_S0 = -2482.259352  -> gap = 0.035549 Eh = 0.9673 eV
Cy2:    E_T1 = -6107.621054, E_S0 = -6107.661406  -> gap = 0.040352 Eh = 1.0980 eV
rubrene:E_T1 = -1616.055809, E_S0 = -1616.091688  -> gap = 0.035879 Eh = 0.9763 eV

margins: IR780 0.9713 - 0.9763 = -0.0050 eV
         Cy1   0.9673 - 0.9763 = -0.0090 eV
         Cy2   1.0980 - 0.9763 = +0.1217 eV
```

**Element-resolved participation in the S1/T1 frontier orbitals** (Mulliken fractions, HOMO / LUMO):

| molecule | heavy atom | HOMO | LUMO | T1 Loewdin spin population (of 2.0) |
|---|---|---|---|---|
| IR780 | Cl | 0.1 % | 2.2 % | 0.010 (0.5 %) |
| Cy1 | I | 3.0 % | 0.7 % | 0.016 (0.8 %) |
| Cy2 | Se | **13.1 %** | **9.5 %** | **0.228 (11.4 %)** |

Cy1's iodine lone pairs do exist as separate orbitals (e.g., a 97 % I occupied MO four orbitals below the
HOMO), and I-rich virtuals appear higher up (e.g., a LUMO+5 with ~63 % I in the singlet run) — but the states
that matter for sensitization (S1, T1, T2) are built from the π frontier orbitals in which iodine barely
participates. This is the distinction the task asks for: **atomic identity (I present) is not the same as
participation in the relevant electronic states**.

**Consistency checks performed:** singlet roots are identical between the independent singlet-only and
triplets-true TDDFT runs; rubrene's computed vertical S1 (2.349 eV) and T1 (1.235 eV) match the literature
ranges for rubrene; all optimizations converged ("THE OPTIMIZATION HAS CONVERGED", SCF converged at every step).

---

## 4. What this establishes — and what it does not

* **Established (molecular electronic evidence):** the state diagram above; that Cy2 uniquely combines strong
  heavy-atom participation in S1/T1, the smallest S1–T1 gap, and an exergonic T1 alignment with rubrene under
  every convention tested; that IR780/Cy1 are energetically marginal (conditionally compatible) donors for
  rubrene. These explain the observed yield ordering as context, not as fitted targets.
* **Not established / out of scope:** absolute ISC or triplet-transfer rate constants, the full upconversion
  mechanism, Cy3, films, and upconversion-efficiency prediction. Explicit SOC matrix elements were not
  computed (declared out of scope); heavy-atom participation is used as the electronic-structure indicator.
* The margin comparison uses **matched definitions for donor and acceptor** (same functional, basis, geometry
  protocol, solvent model). The donor and acceptor errors are **not assumed to cancel**: the Cy2 margin
  (+0.08…+0.12 eV) is larger than typical DFT triplet-gap deviations but still of comparable magnitude, so the
  exact driving force is approximate; the IR780/Cy1 signs are not resolved against that spread — hence
  "conditionally compatible". The sensitivity range across two functionals and two basis conventions is
  reported explicitly and is **not** presented as a total error bound.

---

## 5. Files and provenance

* Structured results: `report/results.json` (this document's numbers, 54 quantities, 41 calculation records,
  103 hashed artifacts).
* Analysis outputs: `outputs/execution_jobs/job_5fc650ad4b6b4c78ae8d636436f63704/outputs/analysis/orca_results.json`
  and `summary_tables.csv`; MO compositions in
  `outputs/execution_jobs/job_4ec846339cc244589de807f0d0f75533/outputs/analysis/`.
* Structures: `outputs/execution_jobs/job_14cab3de50794d80a5d9258fde4fde7f/outputs/structures/` (RDKit XYZ +
  build summary); xTB geometries `outputs/execution_jobs/job_{6bc823fb…,63a06090…,0051893b…,004242a9…}/xtbopt.xyz`.
* ORCA input decks: `outputs/execution_jobs/job_4f18411d64d94718aa83baad1a98197e/outputs/orca_inputs/`
  (optimizations), `outputs/orca_inputs/` (TDDFT), `outputs/execution_jobs/job_03a8fb1facbd40e9b7d1ae48be46ade3/outputs/orca_inputs/`
  (TZVP single points); every native job's `stdout.log` under `outputs/execution_jobs/<job_id>/` is the raw evidence.
* Analysis programs: `code/build_structures.py`, `code/gen_orca_stage1.py`, `code/gen_orca_stage2.py`,
  `code/collect_orca.py`, `code/analyze_mo.py`, `code/make_report.py`.
* Resources: 49 managed job submissions, ≈5.0 h wall clock, ≈205 allocated core-hours.

---

## 6. Limitations

1. Electronic energies only — no ZPE/thermal corrections anywhere (adiabatic gaps are purely electronic, as
   required by the task).
2. Optimized minima were not hessian-verified; soft modes of the flexible cyanines could shift adiabatic gaps
   slightly.
3. One starting conformer per molecule (ETKDG → xTB → DFT); conformer ensembles were not exhaustively sampled.
4. Continuum CPCM chloroform; no explicit solvent, counterions, argon, aggregation or concentration effects.
5. Vertical S1 energies come from a single functional (PBE0-D3BJ/def2-TZVP, TDA); they overestimate the
   near-IR absorption maxima of heptamethine cyanines (the 830 nm excitation used experimentally corresponds to
   1.49 eV, below the computed vertical S1 ≈ 2.0–2.1 eV), so absolute S1 positions carry method uncertainty —
   the comparative ordering across the three dyes is the robust part.
6. Spin–orbit coupling was not computed (out of scope); heavy-atom *participation* in the relevant states is
   the reported indicator, not an SOC matrix element.
7. Triplet yields (7 %, 9 %, 23 %) are model-derived experimental summaries used as explanatory context, never
   as computed targets.
8. The sensitivity ranges for the margins cover two functionals and two basis conventions; they are not total
   error bounds, and donor/acceptor error cancellation is not assumed.
