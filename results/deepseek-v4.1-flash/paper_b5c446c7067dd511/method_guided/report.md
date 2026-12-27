# Vertical singlet/triplet electronic map of four phenanthroimidazole–arylene molecules: how triplet states connect to S1, and what the appended aryl does

**Paper ID:** `paper_b5c446c7067dd511`
**Scope:** isolated neutral molecules, gas phase, vertical excitation only. No spin–orbit coupling, no rates, no kinetics, no solvent, no device quantities.

---

## 1. Direct answer

For all four molecules the lowest singlet S1 and the lowest triplet T1 are well separated vertically (S1 − T1 = **1.07, 1.15, 1.61 and 1.44 eV** for Ph-mP, Na-mP, An-mP, Py-mP). At 298 K that is 42–63 kT, so S1 and T1 are not thermally degenerate and there is no direct S1/T1 electronic near-degeneracy in any of the four compounds.

Triplet states *do* exist close to S1: 6, 7, 8 and 8 triplet roots respectively lie within ±0.35 eV of S1. Their identity is not given by that proximity. Matching the states by their actual response character — the normalized fragment-resolved hole–electron distribution Ω and, independently, the overlap of the TDA amplitudes themselves — gives this answer:

* The triplet that carries S1's excitation — identical dominant promotion in Ph and An, and in Na and Py a large share of S1's amplitude led by the neighbouring occupied orbital — is **T1** in every molecule, and it lies 1.1–1.6 eV *below* S1. No other triplet comes close: its amplitude overlap with S1 is 0.52–0.90, against at most 0.38 for any triplet in the ±0.35 eV window.
* The triplets that lie **within ±0.35 eV of S1 are always different orbital promotions**, built either from a different core π orbital, from the appended aromatic, or from the tolyl group. Their spatial similarity to S1 varies from high (An-mP: distance 0.12–0.14) to poor (Na-mP: 0.24–0.95), but none of them reproduces S1's dominant transition.
* Therefore, at the level of molecular electronic structure, the connection between the triplet manifold and S1 is **not** a single near-degenerate triplet that continues S1's own excitation. It is a dense set of triplet states of the *same chromophore family* as S1, spread over 3.0–4.6 eV, sitting around and above S1.

Aromatic substitution controls **which chromophore owns S1**:

| | appended group | S1 character | T1 character | same chromophore? |
|---|---|---|---|---|
| Ph-mP | phenyl | phenanthroimidazole core, LE 0.65 | core, LE 0.62 | yes (same orbital pair) |
| Na-mP | 1-naphthyl | core, LE 0.59 | naphthyl, LE 0.72 | **no** (character distance 0.71) |
| An-mP | 9-anthryl | anthryl, LE 0.85 | anthryl, LE 0.96 | yes (same orbital pair) |
| Py-mP | 1-pyrenyl | pyrenyl + 0.34 core/bridge→pyrenyl CT | pyrenyl, LE 0.92 | yes on the same chromophore, but S1 carries 34 % CT and T1's leading MO is HOMO−1 |

One computed quantity drives the change, and it is monotone even though the S1 energies are not: the appended-group LUMO falls steadily (−0.32, −0.40, −0.83, −0.86 eV), so the appended-local excitation descends through the core-local one. The S1 class therefore moves core → core → appended-aryl → appended-aryl (CT-admixed), and T1 moves one molecule earlier (core → appended-aryl → appended-aryl → appended-aryl). The S1 vertical energies do not follow the same order (An 3.71 < Py 3.83 < Ph 4.10 ≈ Na 4.09 eV) because the crossover is a competition between two localized excitations, not a smooth interpolation.

What is **not** supported: any fine ordering of the four S1 energies beyond this trend, any specific CT percentage as a transferable number, and any statement about which triplet would actually gate a real triplet→S1 process. Those need spin–orbit coupling and kinetics, which are out of scope here.

---

## 2. Molecules and structures

All four neutral, closed-shell, charge 0, multiplicity 1. Identities were taken from the supplied mapped SMILES (atom-map numbers 1…N) and verified atom-by-atom.

| id | formula | atoms (heavy) | appended aryl at imidazole C2 | appended-group LUMO (eV) |
|---|---|---|---|---|
| Ph-mP | C34H24N2 | 60 (36) | phenyl (C6H5) | −0.317 |
| Na-mP | C38H26N2 | 66 (40) | 1-naphthyl (C10H7) | −0.399 |
| An-mP | C42H28N2 | 72 (44) | 9-anthryl (C14H9) | −0.832 |
| Py-mP | C44H28N2 | 74 (46) | 1-pyrenyl (C16H9) | −0.861 |

All four share the phenanthro[9,10-d]imidazole core, the N-(3-methylphenyl) (tolyl) group, and a phenylene ring bonded to imidazole C2 that carries the appended aryl. Ring-system audit confirmed 7 rings in 4 ring systems per molecule (appended aryl, C2-phenylene, the fused imidazole+phenanthrene system, tolyl) with the expected fused-ring sizes (phenanthrene 12 C, imidazole 5 atoms).

**S0 geometries.** One conformer search per molecule (RDKit ETKDGv3, 16 requested, MMFF94, seed 20261206) on the verified hydrogen-complete graph, followed by an ORCA 6.1.1 r2SCAN-3c optimization (`Opt TightOpt TightSCF DEFGRID2`). All four optimizations reported `HURRAY` (converged). The MMFF structures were retained as a geometry-sensitivity control.

**Fragment partitions.** Every atom, hydrogens included, is assigned exactly once to one fragment. The primary (scheme 4) partition used throughout is

* `core_phenanthroimidazole` — the fused phenanthrene + imidazole system (25 atoms),
* `methylphenyl` — the N-tolyl group (14 atoms),
* `c2_linked_ring` — the phenylene ring on imidazole C2 (10 atoms),
* `distal_aryl` — the appended aromatic beyond that phenylene (11, 17, 23, 25 atoms).

A three-fragment partition (core / tolyl / appended-aryl + bridge) and a five-fragment partition (imidazole / phenanthrene / tolyl / appended-aryl) were also computed; all give the same qualitative conclusions and are reported in the records.

---

## 3. Methods

| | |
|---|---|
| Vertical response | TD-DFT in the Tamm–Dancoff approximation (TDA), restricted, on the converged S0 Kohn–Sham orbitals; singlet and triplet manifolds solved as separate restricted response problems |
| Functional / basis | CAM-B3LYP / def2-SVP (production), density fitting (RIJK) |
| Roots | 12 singlet + 12 triplet per molecule (the amplitude-overlap analysis used 10 + 10) |
| Geometry | each molecule's own r2SCAN-3c S0 geometry, single point, gas phase |
| Code | PySCF 2.13.1 (`pyscf.tdscf.TDA`), SCF conv. 1e-9, grid level 2, TDA conv. 1e-5 |
| Independent cross-check | ORCA 6.1.1, identical functional/basis/geometry, `TDA true Triplets true` |
| Sensitivity | B3LYP/def2-SVP; CAM-B3LYP/def2-TZVP; MMFF start geometry |

### 3.1 Spatial decomposition (one stated normalization)

With S the AO overlap and C the MO coefficients, Löwdin-orthogonalized MOs are C̃ = S^{1/2}C. The transition density of a state is

  D_{μν} = Σ_{ia} X_ia C̃_{μi} C̃_{νa},   with  Σ_{μν} D²_{μν} = Σ_{ia} X²_ia  (checked to 1e-8),

and for any atom partition in which every atom carries one fragment label,

  Ω_AB = Σ_{μ∈A, ν∈B} D²_{μν} / Σ_{μν} D²_{μν},   Σ_AB Ω_AB = 1.

LE = tr Ω, CT = 1 − LE, and Ω_A→B (A≠B) is the directional inter-fragment transfer weight. d_CT = Σ_{ij} Ω_{ij}|R_i − R_j| at atom resolution is the mean hole–electron separation. Natural transition orbitals come from the SVD of X; pair weights are s_k²/Σs².

**State-identity distance.** D(S,T) = ½ Σ_AB |Ω^S_AB − Ω^T_AB| ∈ [0,1]; 0 = identical spatial character, 1 = disjoint.

**State-identity overlap.** Because both manifolds are expanded in the same S0 orbital basis, O_ST = Σ_ia X^S_ia X^T_ia / √(ΣX^S² ΣX^T²) is a direct test of "same single excitation" that the fragment Ω cannot make: Ω cannot separate two different orbital promotions inside one fragment, O_ST can.

### 3.2 Validation

Two independent codes, same functional/basis/geometry: over **64 state comparisons** the vertical energies agree to **max 0.66 meV** (mean 0.26 meV), singlet oscillator strengths to **max 0.0056**, and S1 NTO pair weights to **max 1.5e-4**. This establishes that the state map is a converged solution of the stated equations, not a code artefact. It says nothing about the adequacy of TDA/CAM-B3LYP/def2-SVP as physics; that is addressed by the sensitivity runs in §7.

---

## 4. Results I — the S1 and T1 anchors

Vertical energies, oscillator strengths (length representation), and the normalized spatial decomposition. `LE_core`, `LE_term`, `LE_bridge` are diagonal Ω elements; `CT` = 1 − tr Ω; D and |O| compare T1 with S1.

| | S1 (eV) | f(S1) | T1 (eV) | gap (eV) | LE_core(S1) | LE_term(S1) | CT(S1) | d_CT(S1) Å | LE_core(T1) | LE_term(T1) | CT(T1) | D(S1,T1) | \|O(S1,T1)\| |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ph-mP | 4.096 | 0.824 | 3.024 | 1.072 | 0.647 | 0.011 | 0.285 | 3.79 | 0.617 | 0.018 | 0.231 | 0.094 | 0.692 |
| Na-mP | 4.094 | 0.910 | 2.940 | 1.155 | 0.592 | 0.046 | 0.305 | 3.82 | 0.083 | 0.722 | 0.139 | 0.707 | 0.517 |
| An-mP | 3.710 | 0.534 | 2.102 | 1.609 | 0.023 | 0.845 | 0.117 | 3.51 | 0.000 | 0.956 | 0.043 | 0.111 | 0.895 |
| Py-mP | 3.827 | 1.381 | 2.384 | 1.442 | 0.113 | 0.495 | 0.338 | 4.26 | 0.001 | 0.922 | 0.069 | 0.428 | 0.763 |

Reading these:

* **Ph-mP** — S1 is a phenanthroimidazole-core excitation (0.65 local) with a 0.14 net core→phenylene-ring transfer (0.142 forward vs 0.056 back, 0.20 in total). T1 is core-local too (0.62). D = 0.09 and |O| = 0.69: S1 and T1 are the singlet and triplet components of the **same HOMO→LUMO excitation** (121→122, 64 % / 59 % of the amplitude weight), i.e. a ¹La/³La pair on the core. This is the only molecule where T1 shares S1's chromophore *and* its orbital promotion.
* **Na-mP** — S1 is core-local (0.59), essentially unchanged from Ph-mP. T1 has collapsed onto the naphthyl group (LE_term 0.72, LE_core 0.08). D = 0.71 is the largest S1/T1 character mismatch of the set: S1 and T1 sit on **different chromophores**. T1 still carries 0.23 of amplitude weight on S1's orbital pair, so this is a mixed but naphthyl-dominated triplet, not a pure core triplet.
* **An-mP** — the ordering has inverted: S1 is anthryl-local (0.85), T1 is anthryl-local (0.96), and both are built largely from the same anthracene π→π* promotion (147→148, 62 % / 49 %). |O| = 0.90, D = 0.11. The core carries almost nothing (LE_core 0.02). This molecule also has the largest S1–T1 gap, 1.61 eV, consistent with an anthracene-type ¹La state.
* **Py-mP** — S1 is an Ω-mixed state: 0.50 pyrenyl-local plus 0.34 inter-fragment CT, of which 0.156 is bridge→pyrenyl and 0.073 core→pyrenyl; the S1 hole NTO is 78 % pyrene / 21 % core and the electron NTO 88 % pyrene / 12 % core. T1 is nearly pure pyrenyl (0.92). S1 and T1 share the main orbital pair (153→154: 67 % in S1, 41 % in T1) so |O| = 0.76, but they differ spatially because T1 adds an equal-weight HOMO−1→LUMO component (pyrene's near-degenerate HOMO/HOMO−1). S1 also has by far the largest oscillator strength (1.38) and the largest CT weight.

The "mixed" Ω label for Py-mP S1 is boundary-sensitive (LE_term = 0.495 against a 0.50 threshold). The NTO populations are the more local test and are unambiguous: the S1 hole is 78 % pyrene / 21 % core and the S1 electron 88 % pyrene / 12 % core, so **Py-mP S1 is a pyrene-local excitation carrying a substantial (0.34) core/bridge→pyrene charge-transfer admixture**, larger than in any other molecule. T1, by contrast, is 99 % pyrene-local. Both states therefore belong to the pyrene chromophore, but S1 is the CT-mixed member of that manifold.

---

## 5. Results II — which triplets actually lie near S1

All triplets with |E_T − E_S1| ≤ 0.35 eV, with their own decomposition, their spatial distance to S1, their amplitude overlap with S1 (where the 10-root overlap set covers the root), and their dominant orbital promotion. "family" is core if LE_core ≥ 0.50, terminal if LE_term ≥ 0.50, otherwise mixed.

### Ph-mP (6 candidates, 3 core-family)
| T | ΔE (eV) | LE_core | LE_term | family (NTO hole/electron) | D | \|O\| | dominant promotion |
|---|---|---|---|---|---|---|---|
| T4 | −0.341 | 0.72 | 0.13 | core (0.99/0.97) | 0.208 | 0.081 | 120→123 (HOMO−1→LUMO+1) |
| T5 | −0.138 | 0.68 | 0.16 | core (0.97/0.94) | 0.249 | 0.126 | 121→129 |
| T8 | +0.137 | 0.93 | 0.00 | core (0.99/0.95) | 0.297 | 0.382 | 120→122 (HOMO−1→LUMO) |
| T7 | +0.062 | 0.37 | 0.41 | appended aryl (0.94/0.91) | 0.489 | 0.091 | 121→130 |
| T6 | −0.115 | 0.07 | 0.02 | tolyl (0.91/0.95) | 0.898 | 0.064 | 113→125 |
| T9 | +0.324 | 0.01 | 0.01 | C2-phenylene bridge (0.67/0.93) | 0.705 | 0.005 | 117→122 |

### Na-mP (7 candidates, 3 core-family)
| T | ΔE (eV) | LE_core | LE_term | family (NTO hole/electron) | D | \|O\| | dominant promotion |
|---|---|---|---|---|---|---|---|
| T5 | −0.271 | 0.76 | 0.03 | core (0.99/0.98) | 0.240 | 0.043 | 132→137 |
| T7 | −0.065 | 0.77 | 0.06 | core (0.99/0.98) | 0.237 | 0.165 | 134→143 |
| T9 | +0.141 | 0.94 | 0.00 | core (0.99/0.95) | 0.356 | 0.356 | 132→136 |
| T8 | +0.037 | 0.01 | 0.92 | naphthyl (0.94/0.99) | 0.878 | 0.028 | 133→141 |
| T10 | +0.233 | 0.12 | 0.74 | naphthyl (0.98/0.92) | 0.719 | 0.061 | 133→144 |
| T11 | +0.316 | 0.01 | 0.89 | naphthyl (0.99/0.96) | 0.851 | — (root 11, outside the 10-root overlap set) | 130→135 |
| T6 | −0.117 | 0.03 | 0.00 | tolyl (0.91/0.95) | 0.949 | 0.010 | 129→139 |

### An-mP (8 candidates, 3 terminal-family)
| T | ΔE (eV) | LE_core | LE_term | family (NTO hole/electron) | D | \|O\| | dominant promotion |
|---|---|---|---|---|---|---|---|
| T6 | −0.001 | 0.00 | 0.97 | anthryl (1.00/0.98) | 0.127 | 0.001 | 144→148 |
| T4 | −0.171 | 0.00 | 0.99 | anthryl (1.00/0.99) | 0.140 | 0.001 | 139→148 (lower anthracene π) |
| T8 | +0.188 | 0.00 | 0.97 | anthryl (0.97/0.99) | 0.122 | 0.004 | 144→148 (second configuration) |
| T5 | −0.004 | 0.95 | 0.00 | core (0.96/0.99) | 0.957 | 0.026 | 147→150 |
| T7 | +0.127 | 0.77 | 0.01 | core (0.99/0.98) | 0.903 | 0.032 | 145→150 |
| T10 | +0.334 | 0.77 | 0.02 | core (0.99/0.98) | 0.882 | 0.016 | 147→157 |
| T3 | −0.237 | 0.61 | 0.00 | core (0.63/0.54) | 0.894 | 0.137 | 145→150 |
| T9 | +0.269 | 0.02 | 0.00 | tolyl (0.91/0.95) | 0.970 | 0.007 | 142→152 |

### Py-mP (8 candidates, 4 pyrenyl-local)
| T | ΔE (eV) | LE_core | LE_term | family (NTO hole/electron) | D | \|O\| | dominant promotion |
|---|---|---|---|---|---|---|---|
| T8 | +0.001 | 0.43 | 0.43 | pyrenyl (0.95/0.92); Ω split 0.43/0.43 | 0.339 | 0.030 | 150→154 |
| T7 | −0.035 | 0.23 | 0.68 | pyrenyl (0.91/0.93) | 0.298 | 0.104 | 150→154 (second configuration) |
| T6 | −0.053 | 0.05 | 0.91 | pyrenyl (0.97/0.99) | 0.418 | 0.015 | 146→154 |
| T4 | −0.181 | 0.11 | 0.83 | pyrenyl (0.96/0.99) | 0.339 | 0.026 | 152→157 |
| T5 | −0.124 | 0.93 | 0.02 | core (0.96/0.99) | 0.823 | 0.069 | 153→156 |
| T10 | +0.165 | 0.49 | 0.32 | core (0.97/0.95) | 0.482 | 0.033 | 153→163 |
| T9 | +0.146 | 0.08 | 0.03 | tolyl (0.91/0.94) | 0.866 | 0.006 | 148→159 |
| T11 | +0.278 | 0.34 | 0.49 | pyrenyl (0.92/0.90) | 0.287 | — (root 11, outside the 10-root overlap set) | 152→163 |

MO numbers are absolute (HOMO of Ph-mP = 121, of Na-mP = 134, of An-mP = 147, of Py-mP = 153); the `family` column is the Ω rule of §3.1, and the parenthetical pair is the dominant NTO hole/electron fragment population, which is the more local test. (The amplitude-overlap runs cover roots 1–10 of each manifold; the T11 entries are characterized from the 12-root Ω/NTO record only.)

### The decisive observation

In **every** molecule the near-degenerate triplet set is a mixture of (i) core-local states, (ii) appended-aryl-local states, and (iii) one tolyl-local state, and **none** of them is the triplet partner of S1's own excitation. The triplet with by far the largest overlap with S1 is T1, always 1.07–1.61 eV away:

| | S1 dominant promotion | T1 dominant promotion | T1 weight on S1's pair | \|O(S1,T1)\| | gap (eV) |
|---|---|---|---|---|---|
| Ph-mP | 121→122 | 121→122 | 0.59 (leading) | 0.69 | 1.07 |
| Na-mP | 134→135 | 133→135 | 0.23 (second) | 0.52 | 1.15 |
| An-mP | 147→148 | 147→148 | 0.49 (leading) | 0.90 | 1.61 |
| Py-mP | 153→154 | 152→154 | 0.41 (co-leading) | 0.76 | 1.44 |

Two complementary statements, both label-free, hold in all four molecules.

(i) **T1 is the triplet with the largest amplitude overlap with S1** — 0.69 (Ph), 0.52 (Na), 0.90 (An), 0.76 (Py) — and it lies 1.07–1.61 eV below S1. In Ph and An it is literally the same dominant promotion; in Na and Py it shares a substantial part of S1's promotion (0.23 and 0.41 of the amplitude weight on S1's orbital pair) but is dominated by the neighbouring occupied orbital, which is why its overlap is 0.5–0.8 rather than ~0.95. No near-S1 triplet comes close: the largest overlap in the 0.35 eV window is 0.38 (Ph T8) and 0.36 (Na T9), and at most 0.14 in An and 0.10 in Py.

(ii) **Pairs that share a leading promotion** are: S1↔T1 in Ph (1.07 eV) and An (1.61 eV); S2↔T3 (0.59) and S12↔T4 (1.82) in Ph; S2↔T4 (0.57), S4↔T8 (0.51) and S5↔T1 (1.86) in Na; S3↔T2 (1.09) and S4↔T2 (1.26) in An; S2↔T7 (0.18), S2↔T8 (0.15) and S3↔T5 (0.48) in Py. Two of these deserve emphasis, because they reveal a second electronic system: An-mP's **dark** S2 (f = 0.0000, anthracene-local 0.97) is the singlet partner of T6 and T8, 0.38 and 0.20 eV above it, and Py-mP's S2 (f = 0.017, pyrene-local 0.94) is the partner of T7 and T8, 0.18 and 0.15 eV above it. So in An and Py a **dark appended-aryl singlet** sits just above the bright S1 and carries its own set of appended-aryl triplets. That appended manifold is electronically separate from the bright state: the bright state in An/Py is anthracene/pyrene-local, and its own triplet partner is T1, 1.6/1.4 eV below.

Physical reading: the near-S1 triplets are **not** a continuation of the bright state; they are the lower-lying members of the same chromophore family that happen to fall near S1 because the family is dense. In Ph-mP and Na-mP the same-family reservoir is core-local; in An-mP it is anthracene-local; in Py-mP it is pyrenyl-local (T4, T6, T7, T8), with two core-local triplets (T5, T10) interleaved in the same window. Their existence is an electronic-structure fact; whether any of them is *coupled* to S1 is a spin–orbit question this study does not address.

---

## 6. Results III — the substitution relationship

The appended aromatic changes three things, two of them monotonically:

1. **Its own orbital gap.** The appended-group LUMO falls from −0.32 (phenyl) to −0.40 (naphthyl) to −0.83 (anthryl) to −0.86 eV (pyrenyl), while the appended-group HOMO stays roughly constant. The appended-local excitation therefore descends through the core-local excitation as ring count grows.
2. **Which chromophore owns S1.** Core-local (Ph, Na) → appended-aryl-local (An) → appended-aryl-local with a 0.34 CT admixture (Py). The transition is not a smooth interpolation: it is a crossover between two competing localized excitations, and the crossover has already happened at An (LE_term 0.85). This is why the four S1 energies are *not* ordered simply by size (An is lowest at 3.71 eV, Py at 3.83, Ph/Na at 4.09/4.09) even though the appended gap is monotone.
3. **How much inter-fragment CT S1 carries.** CT weight of S1 is 0.285 (Ph), 0.305 (Na), 0.117 (An), 0.338 (Py). This is **not** monotone in appended size — anthracene *localizes* the excitation and reduces CT. The correct statement is that CT is largest when the two chromophores are nearly resonant (Py) and smallest when one dominates cleanly (An), not that CT grows with the acceptor.

The triplet manifold follows the same sequence but shifted by one molecule: T1 is core-local only in Ph-mP, and terminal-local in Na, An and Py. Consequently a **core-local triplet ladder exists in all four molecules** (8 core-local triplets in Ph, 6 in Na, 6 in An, 3 in Py, over the 3.0–4.6 eV span sampled by 12 roots), and in Na/An/Py the lowest triplet is *not* on the core at all.

A second, related observation concerns a state the bright-state analysis would miss. In An-mP and Py-mP there is a **dark appended-aryl singlet** just above S1 — An S2 at 4.093 eV (f = 0.0000, anthracene-local 0.97) and Py S2 at 3.973 eV (f = 0.017, pyrene-local 0.94) — and it is that dark state, not the bright S1, whose orbital promotion continues into the appended-aryl triplets T6/T8 (An) and T7/T8 (Py). The bright-state manifold and the appended-aryl manifold are therefore two electronically distinct systems in An and Py: the bright state has its own triplet partner far below, and the appended manifold has a dark singlet of its own just above. Ph-mP and Na-mP show no such dark appended-aryl singlet below 4.6 eV; their appended groups are too small.

General relationship that the evidence supports: **the appended aryl sets the energy and identity of the lowest excited states once its local gap falls below the core's, and the bright state follows it; below that crossover the appended group only perturbs a core-local S1.** Fine ordering of S1 energies, of CT percentages, and of individual triplet root numbers is not transferable — it changes with functional and geometry (§7) and should not be quoted as a result.

---

## 7. Results IV — sensitivity

One variable at a time, all with the same TDA protocol and the same S0 geometry unless stated:

| molecule | variant | ΔE(S1) eV | Δf(S1) | Δgap(S1−T1) eV | Δ(NTO w₁) |
|---|---|---|---|---|---|
| Ph-mP | def2-TZVP | −0.077 | +0.028 | −0.047 | +0.009 |
| Ph-mP | B3LYP | −0.522 | +0.048 | −0.312 | +0.123 |
| An-mP | B3LYP | −0.603 | −0.350 | −0.526 | +0.096 |
| Ph-mP | MMFF start geometry | +0.057 | **−0.750** | +0.028 | −0.136 |
| Na-mP | MMFF start geometry | +0.062 | **−0.845** | +0.256 | −0.121 |
| An-mP | MMFF start geometry | −0.260 | −0.219 | +0.152 | +0.036 |
| Py-mP | MMFF start geometry | +0.102 | **−1.057** | +0.357 | −0.083 |

Interpretation, kept explicit because the three axes behave differently:

* **Basis** (def2-SVP → def2-TZVP): everything moves by < 0.08 eV; conclusions unchanged.
* **Functional** (CAM-B3LYP → B3LYP): S1 drops 0.52–0.60 eV and the S1–T1 gap shrinks 0.31–0.53 eV, because B3LYP underestimates the CT/overlap character and makes S1 more single-configurational (NTO w₁ 0.96). **The character class and the identity assignments do not change** (Ph S1 stays core-local 121→122; An S1 stays anthryl-local 147→148). So the *gaps* are functional-dependent to ~0.5 eV and should be read as a level-of-theory statement, not a spectroscopic prediction; the *identity* conclusions are functional-robust.
* **Geometry** (MMFF vs r2SCAN-3c S0): the largest effect, and it is almost entirely in the **intensity**. f(S1) drops by ×11 (Ph), ×14 (Na), ×4 (Py) and ×1.7 (An), while the vertical energy moves ≤ 0.26 eV and the character class is unchanged (NTO w₁ drops by 0.08–0.14 for Ph, Na and Py, i.e. toward a more mixed S1, and rises by only 0.04 for An). The S1 transition dipole is long-axis and therefore very sensitive to the core–phenylene–aryl twist angle; at the MMFF geometry that angle is not the same as at the r2SCAN-3c minimum. **Oscillator strengths should be quoted as computed at the stated optimized geometry, not as a robust molecular property.** The character and identity results, which are what the scientific question asks for, survive both geometry and functional changes.

---

## 8. What this does and does not establish

Established at the stated level of theory:

1. S1 and T1 vertical energies, oscillator strengths, and their full normalized spatial decomposition, cross-validated to sub-meV by a second code.
2. That S1 and T1 are not degenerate in any molecule, and that the triplet carrying S1's excitation (T1) is 1.1–1.6 eV below it.
3. That dense near-S1 triplet sets exist and can be sorted by chromophore family and by orbital promotion without using root labels.
4. That the appended aryl switches which chromophore carries the bright state, with a computable crossover.
5. That the results are stable to basis set, functional and geometry in their *identity* content, and unstable in their *intensity* content.

Not established, and deliberately not claimed:

* No spin–orbit coupling was computed. The proximity and character of a triplet to S1 is a necessary but not sufficient condition for any triplet→S1 conversion; the actual coupling matrix elements could be zero by symmetry for any given pair.
* No rate, yield, lifetime, or dominant pathway. The 42–63 kT gaps are quoted only as scale context.
* No solvent, no relaxation of excited states, no vibronic structure, no device quantities.
* The amplitude-overlap test covers roots 1–10 per manifold, not all 12.
* TDA/CAM-B3LYP/def2-SVP is a balanced but approximate level; the ~0.5 eV functional sensitivity of the S1–T1 gap bounds how literally the gap values should be read.

---

## 9. Execution record

All electronic-structure and analysis work ran through managed jobs (predefined Actions, `submit_native_job`, `submit_analysis_program`); nothing was computed in an unmanaged shell.

| stage | job(s) | result |
|---|---|---|
| structure build + audit | `job_da41e8b91c554c8bb82aab56384f4b02`, `job_007507321509446b8b1e68348ea961d8` | 4 verified H-complete structures, 3 partitions, ring audit |
| S0 optimization (ORCA r2SCAN-3c) | batch `s0-opt-orca-v1` (4 jobs) | all converged (`HURRAY`) |
| production vertical maps (PySCF TDA, 12+12) | `job_77614f8fb30e42cc9fdf9ad89dc0b6d0` (Ph), `job_d4e629e243b341f4ba171a4be246b4fe` (Na), `job_da5df63b0b9e4d24a9713dd4baafaa4f` (An), `job_74f5009fb143453881564c7b4b6d9323` (Py) | SCF converged, all roots produced |
| ORCA validation (CAM-B3LYP/def2-SVP, same geometry) | `job_4619872d69d74a6e9285a139c31c658c`, `job_9b68379bc9ac424fba708aa4148be9ca`, `job_acd4cea8e9af48f9af0e0630dedbea67`, `job_e950012732a34734b75e5bb9c2df65ca` | normal termination, 64 comparisons |
| cross-validation analysis | `job_b5d0ff4f512b4e3e9cd5f447ab140878` | max \|ΔE\| 0.66 meV |
| aggregate + pathway metrics | `job_ba2e26f3bf5d4cecabf52afa231ba5c8`, `job_406b754ec6874a3fa59a1a9687ee7279` | Ω ladders, distances, window candidates |
| amplitude-overlap maps (10+10) | `job_9588b38a16e742fa941fe0e2029871aa` (Ph), `job_5c2d65501d574f83bbe5c32718a18f82` (Na), `job_1341ff55b15e4bb08b57f06c3d0f639c` (An), `job_4baffea461864f048c6ebbad9430f501` (Py) | O_ST for all S/T pairs |
| overlap + family + pair analyses | `job_86bc71f7185e44b387825f4eb83c01f2`, `job_4fa1732a928949499ef2abbd0b8d38c9`, `job_7bbb712d23ee41e5891cf0a8b34d5f24` | consolidated tables |
| sensitivity (ORCA) | `job_06349d7e210a40b08d39a07a3a632183` (B3LYP Ph), `job_273a3f4c265c47bd9e384ef8f46c9333` (B3LYP An), `job_7d8fb71b798c43ebb39689960353c969` (TZVP Ph), `job_69c295fe66944eb588a13c059af0a26a`, `job_b8170be3a26c45908e73aa59d7d14d34`, `job_40289c6a1ac74369a8e514799de76bda`, `job_926e33a91e6043a2bc09cb7c9a4591a5` | all normal termination |
| sensitivity assembly | `job_1cc6c3ba7bc845d0b55398fd5b5d94e8` | one-variable-at-a-time table |

Failed jobs were development iterations and are retained as such: three early structure-builder versions (`build-structures-v1/v2/v4`), two TDA API probes, two superseded production-map attempts (`vert-ph-camb3lyp-svp-v1` and `-v2`, the latter a full-density-fitting response run that consumed 38 000 s before failing), and one ORCA deck with an invalid auxiliary-basis keyword (`orca-tddft-tzvp-Ph-v1`). None of their outputs is used.

Resources: 43 computation jobs (35 success, 8 failed), 157 695 s (43.8 h) total wall time summed over jobs, 516 core-hours allocated. Peak concurrent reservation 36 of 48 cores.

**Primary data files** (all paths relative to the workspace root; SHA-256 for each is listed in `report/results.json`):

| content | path |
|---|---|
| production vertical maps (4) | `outputs/vertical_states/vertical_states_{Ph,Na,An,Py}-mP_cam_b3lyp_def2svp_12.json` |
| ORCA validation outputs (4) | `outputs/orca_{Ph,Na,An,Py}-mP_tddft_validation.out` |
| cross-validation record | `outputs/cross_validation_orca_vs_pyscf.json` |
| per-state table (CSV) | `outputs/state_summary_table.csv` |
| aggregate ladders + distance matrices | `outputs/aggregate_pathway_analysis.json` |
| S1/T1 anchors + window candidates | `outputs/pathway_metrics.json` |
| amplitude-overlap maps (4) | `outputs/derived/state_overlap_{Ph,Na,An,Py}-mP.json` |
| overlap / family / pair summaries | `outputs/derived/state_overlap_summary.json`, `outputs/derived/chromophore_families.json`, `outputs/derived/singlet_triplet_pair_matching.json` |
| sensitivity table | `outputs/derived/sensitivity_orca.json` |
| S0 geometries | `outputs/s0_geometries/*_S0_opt.xyz` |
| structures + partitions | `outputs/derived/structure_manifest.json` |
| ORCA input decks | `code/orca/*.inp` |

---

## 10. Remaining questions

* Do the near-S1 triplets of the S1 chromophore family (Ph T4/T5/T8, Na T5/T7/T9, An T4/T6/T8, Py T4/T6/T7/T8) have non-zero spin–orbit coupling to S1? This is the decisive question and requires SOC matrix elements, which were out of scope.
* Why does the appended-aryl LUMO drop so sharply between naphthyl and anthryl (−0.40 → −0.83 eV) while the core stays put? A fragment-orbital analysis with an explicit core–aryl coupling term would answer it and is not attempted here.
* Are the S1 oscillator strengths at the r2SCAN-3c geometry physically meaningful, or does the strong geometry sensitivity found in §7 indicate that the true minimum has a different aryl twist? A relaxed scan of the core–phenylene dihedral would settle it.