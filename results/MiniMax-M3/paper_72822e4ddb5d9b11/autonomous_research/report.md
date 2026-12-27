# Ground-state electronic and bonding model of the supplied nickel complex (complex4, neutral C87H72Cl2N2NiO)

**Paper id:** `paper_72822e4ddb5d9b11`
**Research question:** What ground-state electronic and bonding model is supported for the supplied nickel complex, and what oxidation-state interpretation follows from that model?

---

## 1. Summary of the conclusions

1. **Ground state.** The supported ground state of the isolated neutral complex is a **closed-shell singlet** (charge 0, multiplicity 1), whose SCF solution is a strict minimum of the energy with respect to orbital rotations. The open-shell alternatives are *credible competitors in character* - well-defined, delocalised macrocycle π-radical states - but they are 27 and 55 kcal/mol higher after separate geometry relaxation (55 and 67 kcal/mol in the vertical comparison on the same DFT geometry), and the singlet is a strict minimum of the SCF energy with respect to orbital rotations in three independent wavefunction-stability analyses.

2. **Coordination environments and bonding character.** The complex is **six-coordinate and pseudo-octahedral**: a square-planar equatorial donor set of two planar sp² imine-type nitrogens (N7, N9) and two planar sp² carbenic carbons (C49, C59), capped by two axial chlorides on a mildly bent (172.92°) Cl–Ni–Cl axis; the meso carbonyl C91=O75 is an intact neutral ketone. All six metal–ligand contacts are **donor–acceptor bonds with strongly polar character**, not classical closed-shell covalent bonds, and they differ quantitatively from one another: Ni–N is the most charge-depleted (∇²ρ/ρ = 4.13), Ni–Cl is strongly depleted (2.38) and Ni–C is the least depleted and the densest (0.80, ρ = 0.1265 a.u.), against the closed-shell C=O control (−0.36, ρ = 0.394 a.u.). **Both** coordination environments use the two metal d acceptor channels: in the local frame of the coordination sphere the axial channel dz² is depleted by 0.697 e and the equatorial channel dx²y² by 0.673 e relative to the three d orbitals that point at no ligand, so the axial chlorides are genuinely bound and not merely electrostatically held.

3. **Formal valence account.** The ionic-limit enumeration of the supplied connectivity admits exactly six closed-shell Lewis structures, giving macrocycle fragment charges {0, −2, −4} and **OS(Ni) ∈ {+2, +4, +6}**. The only structure with a neutral macrocycle (both N donors imine-type, both carbenic C donors π-free) gives **OS(Ni) = +2** with two Cl(−1). Formal charge bookkeeping and fractional orbital populations are distinct quantities and are not interchangeable.

4. **Oxidation-state interpretation.** The electronic evidence selects the **Ni(II)-like, formally d⁸** option as the only formally admissible state compatible with the calculated valence shell: the Ni 3d population is 8.44 e (Mulliken) to 8.50 e (Loewdin) — 0.44–0.50 e **above** the formal d⁸, and 2.44–4.50 e away from d⁶/d⁴ — while the two projections agree with each other to 0.058 e even though the *atomic charges* disagree by 1.378 e and change sign. This is a **consistency-based assignment, not a measurement**: no population scheme returns an integer metal charge, and the evidence does **not** identify which individual Lewis structure is realised.

---

## 2. Model, references and scope

| Item | Choice |
|---|---|
| Molecule | complete neutral C87H72Cl2N2NiO, 165 atoms, charge 0, **both axial chlorides retained** |
| Geometry construction | Kekule-resolved fragment molecules → ETKDGv3 embedding → MMFF94s → geometric Ni / axial-Cl placement, six candidates scored explicitly, best selected |
| Screened level | xTB 6.7.1, GFN2, `--chrg 0`, `--uhf 0/2/4/6` (single points and optimisations) |
| Reference level | **ORCA 6.1.1, r2SCAN-3c** (r2SCAN + def2-mTZVPP, 2172 basis functions, D4 dispersion and gCP counterpoise applied), charge 0, multiplicities 1/3/5 |
| Density analysis | Critic2 1.2.1081 QTAIM on the exported ORCA WFX; ORCA-native Mulliken/Loewdin and Critic2 Hirshfeld partitions |
| Energy definition | ORCA `FINAL SINGLE POINT ENERGY` / `TOTAL SCF ENERGY` of the converged solution, D4 + gCP included; **0 K electronic energies of the isolated gas-phase molecule** |
| Reference for all gaps | the relaxed closed-shell singlet of the same method and basis |
| Out of scope | water reactivity, catalysis, aromaticity, spectroscopy, rates; no solvation, no thermal/entropy terms |

Atom numbering throughout is the 1-based `atom_id` of `data/complex4_identity.json`; ORCA's 0-based index is `atom_id − 1`. Nothing is added, removed or reordered relative to the supplied identity.

---

## 3. From identity to a three-dimensional model

The supplied file gives connectivity only (185 adjacency bonds, every bond order "unspecified; adjacency only"), so the model had to be constructed and then justified.

**Stage 1 — formal-valence enumeration.** The pi-capable atoms (62 required + 4 optional donor atoms) form a 66-node / 82-edge pi graph. For each of the 16 possible donor π-state subsets an exact maximum-cardinality matching is computed; a subset is admissible only if every π-capable atom is matched. Six subsets are admissible; ten are infeasible and are recorded with their unmatched atoms. Treating the six Ni–ligand bonds as dative (ionic limit) gives **OS(Ni) ∈ {+2, +4, +6}** — Ni(0)/d¹⁰, Ni(I)/d⁹, Ni(III)/d⁷ and Ni(V)/d⁵ are *not* reachable with this connectivity.

**Stage 2 — 3D construction.** Two chemically distinct candidate Lewis structures (neutral macrocycle / imine N, OS = +2; dianionic macrocycle / anionic N, OS = +4) were each embedded at three seeds. The selection score is published explicitly: `s1+s2+2·s3+0.5·s4` with `s1 = |d(N7,N9) − d(C49,C59)|`, `s2 = |d(N7,C59) − d(N9,C49)|`, `s3` = donor-planarity RMS, `s4` = Ni–donor distance spread. The selected candidate `imineN_OS2_s20261205` scores **0.28094** against 0.28308 for the next best (the other four score 1.49–1.53).

**Stage 4/8 — geometry.** On the DFT geometry the four equatorial donors are coplanar to **0.0004 Å RMS** with the Ni **0.0162 Å** from their centroid and the Cl axis only **3.586°** from the donor-plane normal: a genuinely square-planar equatorial donor set with a slightly bent axial unit.

---

## 4. Ground state: how the evidence discriminates

### 4.1 The spin ladder, at three levels and two geometry treatments

| Level | Geometry treatment | S | T | Q | Q(S→T) | Q(S→Q) |
|---|---|---|---|---|---|---|
| xTB GFN2, single points | common stage-2 geometry | −246.745997 | −246.720256 | −246.679409 | 16.15 | 41.78 |
| xTB GFN2, optimisations | state-specific | −247.243314 | −247.199606 | −247.163456 | 27.43 | 50.11 |
| ORCA r2SCAN-3c, single points | common xTB-s0 geometry | −5971.631622 | −5971.585708 | −5971.525489 | 28.81 | 66.60 |
| ORCA r2SCAN-3c, single points | common DFT-singlet geometry | −5971.642335 | −5971.595419 | −5971.535155 | 29.44 | 67.26 |
| **ORCA r2SCAN-3c, optimisations** | **state-specific** | **−5971.642335** | **−5971.599386** | **−5971.554442** | **26.95** | **55.15** |

(Eh for ORCA; kcal/mol gaps relative to the singlet of the same row.) The xTB sextet (uhf 6) completes the screening ladder at 73.48 kcal/mol (single point) and 102.81 kcal/mol (optimised).

The vertical and relaxed comparisons agree: relaxation lowers the triplet by only 0.004 Eh, so the ordering cannot be an artefact of the fixed geometry. The gap of **27 kcal/mol** is 225 times the largest numerical artefact identified in this study (the 1.9 × 10⁻⁴ Eh frame-to-frame difference, 0.12 kcal/mol) and about 4.4 × 10⁵ times the run-to-run noise of a single deck (6.1 × 10⁻⁵ kcal/mol).

### 4.2 The singlet is a true minimum, not merely a converged stationary point

A closed-shell SCF solution can be a saddle point with respect to orbital rotations, in which case a broken-symmetry solution lies below it. This was tested directly with ORCA's stability analysis (`%scf STABPerform true`, `STABRestartUHFifUnstable true`) in **three independent TightSCF runs**:

| Run | SCF cycles | Stability eigenvalues E(0)/E(1)/E(2) (Eh) | Verdict |
|---|---|---|---|
| original frame (matched reference, `code/complex4_original_tightscf.inp`) | 19 | 0.03598210 / 0.03894408 / 0.04704302 | stable |
| original frame (independent repeat) | 19 | 0.03598209 / 0.03894408 / 0.04704301 | stable |
| rotated local frame (`code/complex4_rotated_tightscf.inp`) | 19 | 0.03601112 / 0.03895734 / 0.04704460 | stable |

All three report *"The stability analysis shows that the wavefunction is stable"*. The independent original-frame repeat reproduces the total SCF energy of the first original-frame run to 9.7 × 10⁻⁸ Eh (−5971.58704476111961 vs −5971.58704466382551 Eh), which bounds the run-to-run numerical noise of a single deck at 6.1 × 10⁻⁵ kcal/mol. The smallest stability eigenvalue (0.03598209 Eh) exceeds the run-to-run spread of that eigenvalue (1 × 10⁻⁸ Eh) by a factor of about 3.6 × 10⁶, and exceeds the frame-to-frame difference in it (2.9 × 10⁻⁵ Eh) by a factor of about 1240, so no broken-symmetry solution lies below the singlet.

### 4.3 What the competitors *are*

The higher states are not metal-centred: the metal carries essentially none of the spin. Mulliken spin populations on the common DFT geometry (Loewdin in brackets):

| State | Ni | equatorial donors | axial Cl | macrocycle remainder | Σ |
|---|---|---|---|---|---|
| triplet (S = 1) | −0.0615 (−0.0281) | 0.6058 (0.4524) | 0.0920 (0.0916) | 1.3637 (1.4842) | 2.000000 (2.000001) |
| quintet (S = 2) | −0.0863 (−0.0349) | 0.7423 (0.6987) | 0.1323 (0.1315) | 3.2118 (3.2048) | 4.000001 (3.999995) |

The partition sums exactly to (multiplicity − 1), so the parsing and partition are self-consistent; ⟨S²⟩ = 2.056090 (triplet) and 6.034806 (quintet) confirm negligible spin contamination, i.e. these are genuine open-shell states rather than broken solutions. These spin populations are the vertical states evaluated on the singlet geometry, so they characterise the electronic character of the competitors; the relaxed triplet and quintet have their own energies (Section 4.1) but were not re-analysed for spin distribution. The largest single-atom spin carriers are macrocycle carbons (C83 0.315, C18 0.307, C69 0.297, C61 0.288 in the triplet; C83 0.463, C18 0.459, C49 0.333, C59 0.333 in the quintet, Mulliken), and the macrocycle π system carries essentially all of the spin: 1.364 e of the 2.000 e triplet spin sits on the 158 non-donor macrocycle atoms (68%) and a further 0.606 e on the four donors, leaving 0.092 e on the chlorides and none on the metal. **The competitors are therefore macrocycle π-radical states, and their existence does not contradict the closed-shell description of the ground state.**

### 4.4 Additional closed-shell diagnostics

N(α) = N(β) = 339.000924 (total 678 electrons); HOMO = −5.0744 eV, LUMO = −3.8661 eV, frontier gap **1.2083 eV**. A finite gap means the closed-shell solution has no degenerate frontier orbitals.

---

## 5. Principal coordination environments and their bonding character

### 5.1 The environments

| | axial environment | equatorial environment |
|---|---|---|
| ligands | Cl3, Cl5 | N7, N9 (imine-type), C49, C59 (carbenic) |
| Ni–L distance | 2.2333 / 2.2326 Å | 1.9888 / 1.9882 Å (N), 1.9201 / 1.9199 Å (C) |
| geometry | Cl–Ni–Cl = 172.922°, 3.586° from the donor-plane normal | coplanar to 0.0004 Å RMS; Ni 0.0162 Å from the donor centroid |
| donor valence | Cl(−1) formally; 3 lone pairs | N planar sp² (360.000 / 359.998°, internal ring angle 106.397 / 106.403°); C planar sp² (360.000 / 359.996°, internal ring angle 118.425 / 118.436°) |
| other | meso carbonyl C91=O75 = 1.2305 Å (119.352 / 119.353 / 121.295°), intact neutral ketone | |

### 5.2 Physical bonding character from the density (QTAIM)

Bond indices or atomic populations alone cannot establish a bonding character, so the classification rests on the density topology at the bond critical points, with the meso carbonyl as an internal closed-shell control:

| Contact | ρ (a.u.) | ∇²ρ (a.u.) | ∇²ρ/ρ | BCP angle | r₁+r₂ vs DFT distance | class |
|---|---|---|---|---|---|---|
| Ni–N7 | 0.088834 | +0.366870 | 4.1298 | 179.85° | 1.9888 Å vs 1.9888 Å | donor–acceptor, strongly depleted |
| Ni–N9 | 0.088956 | +0.367623 | 4.1326 | 179.85° | 1.9882 Å vs 1.9882 Å | donor–acceptor, strongly depleted |
| Ni–Cl3 | 0.077440 | +0.184659 | 2.3846 | 179.57° | 2.2333 Å vs 2.2333 Å | strongly polar, largely ionic donor–acceptor |
| Ni–Cl5 | 0.077559 | +0.184849 | 2.3833 | 179.58° | 2.2325 Å vs 2.2326 Å | strongly polar, largely ionic donor–acceptor |
| Ni–C49 | 0.126523 | +0.101706 | 0.8039 | 178.60° | 1.9202 Å vs 1.9201 Å | shared open-shell donor–acceptor σ |
| Ni–C59 | 0.126576 | +0.101521 | 0.8021 | 178.59° | 1.9200 Å vs 1.9199 Å | shared open-shell donor–acceptor σ |
| **C91=O75 (control)** | **0.393726** | **−0.142323** | **−0.3615** | 180.0° | 1.2305 Å vs 1.2305 Å | **closed-shell covalent** |

The two contacts of each environment agree to 0.0028 (Ni–N), 0.0012 (Ni–Cl) and 0.0018 (Ni–C) in the ratio, and the independent re-run reproduces every descriptor exactly (max |Δρ| = 0.0, max |Δ∇²ρ| = 0.0, same CP ids 345–350), so no inequivalent contact within an environment was left unexamined. Every contact has rank 3 and signature −1, a near-collinear bond path (178.59°–179.85°), and `r₁+r₂` reproduces the DFT distance to ≤0.0001 Å, so the descriptors describe the real bonds. The control fixes the reference point of the scale: a genuine closed-shell covalent bond of this molecule has ∇²ρ < 0 and a large ρ, whereas every metal–ligand contact has ∇²ρ > 0. The two Ni–N contacts are the most charge-depleted: the nitrogens act as essentially pure electron-pair donors. The Ni–Cl contacts are strongly depleted but have ∇²ρ > 0, so they are **strongly polar, largely ionic donor–acceptor bonds** — not purely electrostatic contacts, which would require a closed-shell critical point. The Ni–C contacts have the largest densities and the smallest depletion, but their ∇²ρ is still positive and their ratio (0.80) is nowhere near the closed-shell control (−0.36): they are **open-shell donor–acceptor σ bonds with an available lone pair**, not classical shared covalent bonds. The ORCA-native Mayer bond orders (Ni–N 0.6464/0.6473, Ni–Cl 0.9658/0.9720, Ni–C 0.9973/1.0007; six non-bonded Ni–C contacts give −0.21 to +0.17, bounding the noise) are used **only** as a consistency check on this classification, never as the interpretation itself.

### 5.3 Which metal channel each environment uses

The d-orbital populations are printed in the *input* Cartesian frame, which is not the frame of the coordination sphere. The optimised geometry was therefore rotated so that z is the Cl–Ni–Cl axis and x lies in the equatorial donor plane along N7 (rotation validated: orthonormal to 0.0, determinant +1, Ni at the origin to 0.0 Å, Cl–Ni–Cl unchanged at 172.9218°, donor-plane RMS unchanged at 0.000433 Å, new z axis collinear with Ni→Cl to 0.99809, new x axis in the donor plane to 0.00079). A **matched pair** of TightSCF single points on the same geometry in the two frames agrees in total SCF energy to 1.9 × 10⁻⁴ Eh (0.12 kcal/mol) and in the Ni d population to 3.7 × 10⁻⁵ e.

In the local frame (Mulliken; Loewdin in brackets), with the mean of the three non-pointing orbitals (dxy, dxz, dyz) as the reference. The three non-pointing orbitals are mutually degenerate — their spread is 0.0018 e (Mulliken) and 0.0115 e (Loewdin) — so that mean is a well-defined reference:

| Orbital | Population (e) | Depletion vs non-pointing mean (e) | Physical channel |
|---|---|---|---|
| dz² | 1.264324 (1.311968) | **0.697333** (0.641978) | axial (Cl–Ni–Cl) acceptor |
| dx²y² | 1.288554 (1.322017) | **0.673103** (0.631929) | equatorial (donor-plane) acceptor |
| dxy | 1.962881 (1.946315) | −0.001224 | non-pointing |
| dxz | 1.961054 (1.957740) | 0.000603 | non-pointing |
| dyz | 1.961037 (1.957783) | 0.000620 | non-pointing |

Both acceptor channels are strongly depleted and comparably so: the difference between the axial and equatorial depletions is 0.024 e (Mulliken) and 0.010 e (Loewdin), i.e. a ratio of 1.036 and 1.016 respectively, while the projection dependence of a single channel is 0.033–0.048 e. The two environments are therefore comparable in strength within the resolution of the method, but their ordering is not resolved. **This is the quantitative statement that both coordination environments participate in the metal–ligand bonding**: the axial chlorides and the equatorial macrocycle donors use the two acceptor channels of the metal d manifold. Consistent with this, all six donors acquire metal d-character, the N donors most (0.1345 e Mulliken / 0.6418 e Loewdin) and the chlorides least (0.0250 / 0.0468 e).

*Frame caveat (this replaced an earlier, withdrawn reading).* In the **global** frame the labels do **not** identify these channels: the axial Cl–Ni–Cl axis lies 58.14° from the global z axis and the local x axis 73.06° from the global x axis. The global "dz²" population (1.9534 e) coincides with the local non-pointing mean (1.9617 e) to within 0.008 e — i.e. it behaves as a *non-pointing* orbital — and the depleted local pair (1.2643 and 1.2886 e) cannot be recovered from the global labels at all, because the smallest global-frame population is 1.4863 e. A first version of this analysis had passed a loose single point that was itself computed on the *rotated* geometry as the "global" input, which made the invariance check vacuous; it is superseded by the matched TightSCF pair. The v1 result files are retained but are not used to support any claim.

---

## 6. Formal valence versus fractional populations

**Formal bookkeeping** (stage 1): six admissible closed-shell structures; macrocycle fragment charge set {0, −2, −4}; OS(Ni) ∈ {+2, +4, +6}. The unique neutral-macrocycle structure has both N donors π-bonded (imine-type) and both carbenic C donors π-free, giving OS(Ni) = +2 with two Cl(−1).

**Fractional populations** (three partitions of the *same* density; electron-count control: Critic2 integrates 678.000168 electrons against 678 expected):

| Fragment | Mulliken | Loewdin | Hirshfeld | spread |
|---|---|---|---|---|
| Ni | −1.041524 | +0.336809 | +0.099085 | **1.378333** (sign change) |
| macrocycle (162 atoms) | +1.672099 | −0.093987 | +0.306375 | **1.766086** (sign change) |
| two chlorides | −0.630581 | −0.242814 | −0.405627 | 0.387767 (no sign change) |

**No scheme returns an integer metal charge**, and the metal charge and the macrocycle charge both change sign between schemes. The only charge-transfer statement that survives every partition is that the two-chloride fragment is negative. Formal charges and fractional populations are therefore distinct quantities and are not interchangeable: a formal oxidation state is an integer assignment from a Lewis structure, whereas a projected charge is a partition of the density.

---

## 7. The metal valence shell and the oxidation-state interpretation

Before the metal d population could be compared with formal d counts, the partition itself was validated by two independent identities: Σ over all 165 atoms of (s+p+d) = 677.981959 e (Mulliken) / 677.956700 e (Loewdin) against the 678 electrons of the neutral molecule, and, atom by atom, (s−core_s)+(p−core_p)+d = Z − q of the same projection for 164 of 165 atoms (worst deviation 0.018 e Mulliken / 0.043 e Loewdin). The printed values are therefore a genuine all-electron partition, and the Ni 3d shell — nickel has no d core orbitals — carries **8.437816 e (Mulliken) / 8.495807 e (Loewdin)**.

| Formal state | Formal d count | Deviation (Mulliken / Loewdin) |
|---|---|---|
| **Ni(II)** | **d⁸** | **+0.437816 / +0.495807** |
| Ni(IV) | d⁶ | +2.437816 / +2.495807 |
| Ni(VI) | d⁴ | +4.437816 / +4.495807 |

The d count agrees between the two projections to **0.058 e**, far better than the atomic charges agree (1.378 e). It is closest to the formal d⁸ of Ni(II), with a residual of about half an electron **above** d⁸ — consistent with the donor-to-metal charge transfer that the QTAIM and Mayer analyses identify, and with the d-character acquired by the donors. A Ni(IV) or Ni(VI) assignment would require the metal d shell to carry 2.4–4.5 e more than the formal count, which is far more than any donation measured here.

**The oxidation-state interpretation that follows** is therefore: *formally d⁸, Ni(II)-like, with the metal carrying slightly more d-electron density than the formal count because of a measured donor-to-metal charge transfer*. This is a **consistency-based assignment, not a measurement**. The electronic evidence identifies Ni(II)-like d⁸ as the only formally admissible option compatible with the calculated valence shell; it does **not** identify which individual Lewis structure is realised, because no population scheme reproduces the formal donor charges (0, −1, −1) of the neutral-macrocycle structure.

The limit of the assignment is worth stating precisely. The exclusion of Ni(IV) and Ni(VI) rests on a single quantity — the projected metal d population — and is therefore only as reliable as that projection. The projection's own residual uncertainty, taken as the half-width of the Mulliken/Loewdin spread, is 0.029 e, whereas the distance to d⁶ is 2.44 e and to d⁴ is 4.44 e; the exclusion is thus robust by a factor of ~80. The same argument applied in the opposite direction does **not** work: nothing here distinguishes +2 from a hypothetical +3 or +1 in absolute terms, because those states are excluded by the *formal* connectivity rather than by the electronic structure. What the electronic evidence does is confirm the formal enumeration's most charge-reduced member and rule out the two most oxidised ones.

---

## 8. Limitations, withdrawn and unresolved items

**Withdrawn (exploratory, not used to support any final claim):**

- The stage-6 `ni_mulliken_reduced_orbital_charges` / `ni_loewdin_reduced_orbital_charges` values (d_total 0.038 e / 0.082 e). Their parser mis-assigned the ORCA continuation lines and reported the *first carbon's* d population as the nickel's. All other quantities in that report are parsed by independent code paths and are unaffected. The corrected values are in §7.
- The claim that the QTAIM search yields a closed global topology. Critic2's Poincaré–Hopf sum is 4372 in the first run (topological class 165 nuclei / 2990 bond CPs / 7197 ring CPs / 0 cages) and 552 in the density-filtered re-run (165 / 637 / 1024 / 0, with 1826 non-equivalent CPs in the JSON), against the required value of 1. **No global topological class is quoted**; the six Ni–ligand descriptors are used as *local* descriptors and are shown to be independent of the over-population (all six reproduce exactly: max |Δρ| = 0.0, max |Δ∇²ρ| = 0.0, same CP ids 345–350).
- The reading of the global-frame "dz²"/"dx²y²" labels as the axial/equatorial channels (see the frame caveat in §5.3).

**Unresolved:** the specific closed-shell Lewis structure of the macrocycle — which of the four donors carries the π bond — is not identified by any evidence gathered here. The six admissible structures differ only in that respect; the geometric evidence (planar sp² donors, internal ring angles 106.40° at N and 118.43° at C) and the population evidence are consistent with the neutral-macrocycle structure but do not discriminate it from the −2 and −4 alternatives. Resolving this would need a localised-orbital/NBO analysis or a validated charge analysis that reproduces the formal donor charges.

**Scope limits:** all results are for the isolated neutral molecule in the gas phase at 0 K with one composite functional and one triple-zeta basis; the quoted spin gaps are electronic, not free-energy, gaps and any thermal or medium extension would have to be labelled separately. No functional systematic was performed, though the ordering was reproduced at the semi-empirical level and the margins are large. The QTAIM "donor–acceptor" reading is an interpretation of a descriptor set calibrated against the carbonyl control. The d-channel argument establishes which metal channel each environment uses, not the strength of each interaction, and the 0.024 e axial/equatorial difference does not resolve their precise ordering. The 0.44–0.50 e residual above d⁸ is measured but not assigned to a specific donor or amount of covalency. No attempt was made to decide whether the chlorides are better described as bound axial ligands or as a weakly associated ion pair.

**Failed steps (recorded honestly; none blocked the conclusions).** Ten analysis-program runs exited with status 1 during development and were replaced by corrected programs. Three Critic2 topology Actions were rejected or failed (`system_type must be molecule or crystal`; `seed_strategy string must be 'default'`; `REFERENCE: field is not allocated`) and a fourth with TRICUBIC interpolation failed (`tricubic/... incompatible with fields other than grids`); the successful topology analysis used the smoothed-RHO route. The Critic2 YT/basin-integration Action failed (`yt can only be used with grids`) and the Critic2 Hirshfeld wrapper failed to emit a JSON basin report, so the Hirshfeld numbers were parsed from Critic2's printed 165-atom integration table (its 678.000168-electron integral provides the control). The Multiwfn bond-order Action failed (`Multiwfn returned no bond orders at the requested threshold`), so the ORCA-native Mayer analysis is the only bond-index cross-check. The ORCA cube export was rejected (`SCF and relaxed_mp2 densities support output_format=wfn or wfx`); the wfx export succeeded and is the density source for every topological and population analysis.

**Resource accounting.** 70 managed jobs (50 success, 16 failed, 4 invalid_request; 14 entities are batch submissions whose single-child jobs are counted individually): Σ duration = 117 009.9 s, Σ user-CPU = 1 378 679.8 s = **382.97 core-hours**. The wall-clock span of the run (earliest submission 2026-12-04T14:19:42Z to latest completion 2026-12-05T05:39:56Z) was 55 214 s = 15.34 h, shorter than the summed job durations because jobs ran concurrently.

---

## 9. Where the evidence lives

All native inputs, outputs, structures and analysis programs are preserved at their original workspace paths and are referenced with SHA-256 in `report/results.json` (78 artifacts). The principal evidence:

- **Geometry and energies:** `outputs/execution_jobs/job_23e97833457a46f5ad6209d2770f3b2a/outputs/optimize_geometry/orca/35a682d69463/job.out` (singlet optimisation), `outputs/execution_jobs/job_7c12a17a9f614eab941d1bd8d409ce4b/outputs/optimize_geometry/orca/fb2d2f71cfc2/job.out` (triplet), `outputs/execution_jobs/job_0d93e8fda1524a9f8cf12ca3a707ecfa/outputs/optimize_geometry/orca/14d3f9b7d477/job.out` (quintet), and the five spin-ladder single points.
- **Wavefunction stability:** `outputs/execution_jobs/job_8d030e1e6aae42c781a9a1e8106c592c/stdout.log` (original frame), `outputs/execution_jobs/job_baee57be8c8f471f82c00cc3dddb5cb3/outputs/calculate_correlated_electron_density/orca/715be4ed7e7b/job.out` (independent original-frame repeat) and `outputs/execution_jobs/job_dac3bf8622314e5da2190a5802484a1e/stdout.log` (rotated frame), with their input decks `code/complex4_original_tightscf.inp` and `code/complex4_rotated_tightscf.inp`.
- **Density and topology:** `outputs/execution_jobs/job_e4285689cc3c47a896cff2b2d1ed433d/outputs/export_electron_density_grid/orca/5808777f3f0f/density.wfx` and `outputs/execution_jobs/job_18a988409e3940da9f06a1952ce955c5/outputs/analyze_electron_density_topology/critic2/f76f8ad0ee73/critic2_topology.json`; the QTAIM descriptors in `outputs/execution_jobs/job_cee567dcd28a45729f5c586fc278d1d7/outputs/complex4_qtaim_recheck.json`.
- **Populations and valence:** `job_468d9e2ffc654429a8ebe2d5ed8b70ea/outputs/complex4_metal_orbital_populations.json` (metal valence shell), `job_c0be4497b50a4eeb93443cb67bf37d6c/outputs/complex4_population_schemes.json` (three schemes), `job_699efc2d53514c3dbc8366f9c781ef92/outputs/complex4_spin_populations.json` (spin localisation), `outputs/stage1_lewis/complex4_lewis.json` (formal enumeration).
- **Local-frame analysis:** `job_813ab5abe7a646ecb0563499d271049e/outputs/complex4_local_frame_rotation.json` and `job_37d5732946544faba448381dc1763cfb/outputs/complex4_local_frame_d_populations.json`.

`report/results.json` states the same conclusions in structured form, with the same withdrawn and unresolved items labelled identically.
