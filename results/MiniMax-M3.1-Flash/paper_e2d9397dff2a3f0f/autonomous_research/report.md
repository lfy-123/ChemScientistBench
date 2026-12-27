# N–N bond formation between the Ru–bda nitrido complex and NH3 in MeCN

**Study scope.** The intact RuC₂₂H₁₆N₅O₄ composition of charge +1 (the
[bda](2,2′-bipyridine-6,6′-dicarboxylate) framework, two pyridines and one
additional nitrogen) with neutral NH₃ in MeCN at 298.15 K. Both pyridines and
the complete bda framework are preserved in every structure. Net charge +1
fixes the electron inventory only; spin state, coordination and bonding were
established by calculation.

**Reference level.** r2SCAN-3c with SMD implicit solvation (acetonitrile),
ORCA 6.1.1, TightSCF, 298.15 K, charge +1, singlet. The GFN2-xTB/ALPB level
(xTB 6.7.1) was used for the exploration of the whole network, for the
location and Hessian verification of transition states, and for the
level-consistent activation free energies; every GFN2 number quoted below is
accompanied by its DFT counterpart where one exists.

---

## 1. Direct answer

**The local mechanism that the computed chemistry supports is a ligand-gated
nitrido-face N–N coupling.** The ammonia nitrogen attacks the metal-bound
nitrido nitrogen, and the proton it leaves behind is delivered either to the
nitrido nitrogen (route **A1**) or to the pendant carboxylate oxygen of the
bda ligand (route **A2**). Both products are genuine local minima of the
r2SCAN-3c/SMD(MeCN) surface with an N–N bond of **1.287 Å** (A1) and
**1.261 Å** (A2), and both reactions are exergonic relative to the
DFT-optimised resting state of the cation and separated NH₃ at a 1 M
standard state:

| route | proton destination | ΔG (RRHO, 298.15 K) | ΔG with 1 M correction | ΔE_el |
|---|---|---|---|---|
| A1 | nitrido nitrogen N47 | −87.09 kJ/mol | **−79.13 kJ/mol** | −162.28 kJ/mol |
| A2 | pendant carboxylate O16 | −70.32 kJ/mol | **−62.36 kJ/mol** | −141.23 kJ/mol |

A1 lies **16.77 kJ/mol** below A2 in G(RRHO, 298.15 K) (−21.05 kJ/mol in
electronic energy), so the proton prefers the nitrido nitrogen.

**The ligand environment is not a spectator.** In the resting state the
pendant bda carboxylate oxygen O15 forms a **covalent 1.228 Å** contact with
the nitrido nitrogen and closes a **five-membered Ru–N17–C13–C14–N47 ring**.
That arm is what shields the nitrido face: in the DFT-optimised A1 adduct the
closest NH₃ hydrogen to any pendant oxygen is **3.913 Å** away, far outside
the hydrogen-bond range (1.6–2.2 Å). The arm is released as the N–N bond
forms (N47–O15 goes 1.228 Å → 3.112 Å), and in route A2 it becomes the
intramolecular proton sink: the transferred hydrogen sits **0.976 Å** from
O16 and the pendant carboxylate is protonated to a carboxylic acid. The same
ligand arm therefore blocks the nitrido in the reactant and accepts the
proton in the product.

**What is *not* established.** The competing metal-mediated route **B**
(ammonia captured in the hemilabile κ² site and then deprotonated) is
**not disfavoured** by the computed numbers: its GFN2-xTB/ALPB Gibbs
activation energy from the separated reactants is **+78.04 kJ/mol** against
**+78.13 kJ/mol** for A1, its DFT approach profile is within 0.6 kJ/mol of
the A1 one, its DFT single-point saddle energy lies 1.67 kJ/mol below
the A1 one, and a **DFT-level relaxed surface scan of the N–N distance**
puts the two routes at the same height (maxima +53.90 kJ/mol for A1 and
+53.67 kJ/mol for B above their own adducts, at most 0.54 kJ/mol apart at
matched separations). **A connected route does not prove global kinetic
preference:** no DFT-level transition state was located (the GFN2-located
saddles carry seven negative modes in the DFT Hessian, and both follow-up
DFT OptTS searches ran out of optimisation cycles), so no DFT-level Gibbs
activation barrier exists in this study and the kinetic outcome between A1
and B is **unresolved**.

---

## 2. The local starting structure and its electronic description

### 2.1 Two DFT-level minima of the cation

Optimising the cation at r2SCAN-3c/SMD from two different starting
geometries converges to **two distinct minima**, both with **zero imaginary
vibrational modes** (minimum test by the analytic Hessian):

| | closed | open |
|---|---|---|
| Ru–N(nitrido) | 1.936 Å | 1.628 Å |
| N(nitrido)–O15 (pendant) | **1.228 Å** (covalent) | 3.113 Å (no contact) |
| C14–N(nitrido) | **1.566 Å** (covalent) | 2.639 Å |
| Ru–O15 (pendant) | 2.918 Å | 4.036 Å |
| chelate ring through Ru and N47 | **Ru–N17–C13–C14–N47 (5-membered)** | none |
| E_el | −1517.330662286 Eh | −1517.305395936 Eh |
| G(RRHO, 298.15 K) | −1517.03134184 Eh | −1517.00895101 Eh |

**closed − open = −66.34 kJ/mol electronic, −58.79 kJ/mol in G(RRHO).** The
closed structure is therefore the resting state of the cation and is the
reactant state of every reaction energy below.

### 2.2 The pendant-carboxylate/nitrido contact is a real feature, not a GFN2 artefact

GFN2-xTB spontaneously closes an O15···N47 contact during its optimisation.
This was tested at DFT level rather than assumed: the DFT single-point
energies of the closed and the open constructed structures differ by
−216.63 kJ/mol, and DFT optimisations from both starts converge to the two
minima of section 2.1 with the closed one 66.34 kJ/mol lower. **The contact
is genuine.** The GFN2 level is, however, unreliable about its *energetics*
and is therefore not used for the DFT-level energy statements.

### 2.3 Access to the nitrogen site

In all three DFT-optimised adducts the ammonia is **not** captured by the
metal in the resting-state geometry:

| adduct | N47···N48 | Ru···N48 | Ru–N47 | N47–O15 |
|---|---|---|---|---|
| A1 | 3.389 Å | 3.817 Å | 1.789 Å | 1.467 Å |
| A2 | 3.707 Å | 4.031 Å | 1.790 Å | 1.465 Å |
| B | 3.414 Å | 3.836 Å | 1.790 Å | 1.466 Å |

The ammonia sits on the lateral face of the nitrido nitrogen, 3.39–3.71 Å
away, with the closed ligand arm on the opposite side. The N–N coupling
therefore requires the ligand arm to be released, which is exactly what the
energy comparison in section 2.1 prices (the open minimum lies 66.34 kJ/mol
above the closed one).

### 2.4 Spin state and coordination

* **Singlet, not triplet.** E_el(triplet) − E_el(singlet) = **+227.07 kJ/mol**
  at DFT level (+344.13 kJ/mol at GFN2 level). The sign is level-independent.
* **κ³ (N,N,O), not κ² (N,N).** E_el(κ²) − E_el(κ³) = **+13.90 kJ/mol** at
  DFT level but **+228.17 kJ/mol** at GFN2 level. Only the *sign* of the
  hemilability penalty is robust; its magnitude is level-sensitive and is
  reported as such.
* **Charge distribution (Mulliken, a density partition, not an oxidation
  state).** Group charge Ru + nitrido + bda oxygens: closed −1.1211 e
  (Ru +0.6907, nitrido N −0.4346); open −1.2480 e (Ru +0.7409, nitrido N
  −0.0759); xTB N–N bonded product A1 −1.6284 e. The open structure
  distributes the nitrido charge much less onto the nitrogen, which is
  consistent with the weaker Ru–N multiple-bond picture of the κ² motif.

---

## 3. The hypotheses and what was found for each

Three chemically distinct local activation routes were developed and tested:

* **A1** — ammonia nitrogen on the nitrido face; proton to the **nitrido
  nitrogen**.
* **A2** — ammonia nitrogen on the nitrido face; proton to the **pendant
  carboxylate oxygen**.
* **B** — ammonia captured in the **hemilabile κ² site** cis to the nitrido
  and deprotonated there.

### 3.1 The N–N bond and where the proton ends up

The xTB-built products are *not* stationary points at DFT level (7 and 5
negative modes), so they were re-optimised at DFT level. The optimised
products **do** have zero negative modes and are genuine minima.

| | A1 product | A2 product |
|---|---|---|
| N47–N48 | **1.287 Å** | **1.261 Å** |
| proton destination | N47 (N–H 1.033 Å) | **O16 (O–H 0.976 Å)** |
| other two H | on N48 (1.016, 1.017 Å) | on N48 (1.020, 1.026 Å) |
| N47–O15 (pendant) | 3.112 Å | 3.127 Å |
| C14–O15 / C14–O16 | 1.250 / 1.256 Å | 1.206 / 1.345 Å |
| E_el | −1573.922233267 Eh | −1573.914215350 Eh |
| G(RRHO, 298.15 K) | −1573.58455374 Eh | −1573.57816786 Eh |

The GFN2-xTB Wiberg bond orders agree with the geometry: N47–N48 = 1.344
(A1) and 1.555 (A2); N47–H = 0.866 in A1; in A2 the pendant carboxylate is
protonated (C14–O16 Wiberg order 1.167 against C14–O15 1.751). The
nitrido–O15 Wiberg order of the resting state (1.396) collapses to 0.101 in
the A1 product — **the ligand–nitrido contact is broken when the N–N bond
forms.**

### 3.2 Stoichiometric expressions and arithmetic

The reactant state of the N–N bond-forming step is the **DFT-optimised closed
cation minimum + separated NH₃**. The 1 M solution standard-state
correction is applied **once**, to the separated NH₃ only:

```
dG(1 M) = RT ln(C_standard · R · T / p)
         = 8.314462618e-3 × 298.15 × ln(1.0 mol/L × 0.08314462618 L bar mol⁻¹ K⁻¹ × 298.15 K / 1 bar)
         = 7.9585 kJ/mol
```

**Route A1** — `[Ru(bda)(py)2(nitrido)]⁺ + NH₃ → [Ru(bda)(py)2(N–NH₂)]⁺`

```
ΔE_el = E_el(product A1) − [E_el(cation closed) + E_el(NH₃)]
      = (−1573.922233267) − [(−1517.330662286) + (−56.529760043)]
      = −0.220570980 Eh × 2625.499639 = −162.28 kJ/mol

ΔG(RRHO) = G(product A1) − [G(cation closed) + G(NH₃)]
         = (−1573.58455374) − [(−1517.03134184) + (−56.52004288)]
         = −0.03316903 Eh × 2625.499639 = −87.09 kJ/mol

ΔG(1 M) = −87.09 + 7.96 = −79.13 kJ/mol
```

**Route A2** — same stoichiometry, proton on the pendant carboxylate:

```
ΔE_el = (−1573.914215350) − [(−1517.330662286) + (−56.529760043)]
      = −0.200540143 Eh × 2625.499639 = −141.23 kJ/mol

ΔG(RRHO) = (−1573.57816786) − [(−1517.03134184) + (−56.52004288)]
         = −0.02679000 Eh × 2625.499639 = −70.32 kJ/mol

ΔG(1 M) = −70.32 + 7.96 = −62.36 kJ/mol
```

**A1 − A2** = (−1573.58455374) − (−1573.57816786) = −0.00638588 Eh ×
2625.499639 = **−16.77 kJ/mol** (Gibbs); **−21.05 kJ/mol** electronic.

The electronic, thermal and concentration terms are kept separate
throughout: the electronic term is the ORCA electronic energy, the thermal
term is the RRHO free energy at 298.15 K from the same frequency job, and
the concentration term is the +7.96 kJ/mol 1 M correction on the separated
reagent only. No electron or proton reservoir other than the internal
ligand carboxylate is invoked; in A2 the proton is transferred internally
and the bda arm is left protonated.

### 3.3 Activation: what is and is not a barrier

The two routes were compared with **relaxed N–N approach scans** at GFN2
level and the resulting transition states were located with pysisyphus and
verified with an analytic GFN2 Hessian (**exactly one imaginary mode** each:
−75.84 cm⁻¹ for A1, −77.84 cm⁻¹ for B). The level-consistent Gibbs
activation energies from the separated reactants are:

```
ΔG‡(A1) = G(TS_A1) − [G(cation k3) + G(NH₃)] + dG(1 M)
        = (−93.221916273) − [(−88.835098445) + (−4.413542914)] = +0.026725086 Eh
        × 2625.499639 = +70.17 kJ/mol; + 7.96 = +78.13 kJ/mol
   (relative to its own GFN2-optimised adduct: +5.03 kJ/mol)

ΔG‡(B)  = (−93.221948894) − [(−88.835098445) + (−4.413542914)] = +0.026791645 Eh
        × 2625.499639 = +70.08 kJ/mol; + 7.96 = +78.04 kJ/mol
   (relative to its own GFN2-optimised adduct: +5.75 kJ/mol)
```

The DFT single-point energies of the same two saddles are +75.62 kJ/mol (A1)
and +73.96 kJ/mol (B) above the separated DFT reactants — the two levels
agree that the two routes are of the same size.

**The DFT Hessians at these geometries have seven negative modes**
(−235.67 cm⁻¹ lowest for A1, −322.46 cm⁻¹ for B). These are therefore
**GFN2-level saddles evaluated at the DFT level, not DFT transition
states**, and no DFT-level Gibbs barrier can be quoted. The follow-up DFT
OptTS searches were launched from both of them; **both ran 156 optimisation
cycles and stopped with ORCA's explicit warning that "the optimization did
not converge but reached the maximum number of optimization cycles"**, the
B search ending with N47···N48 = 2.707 Å and the A1 search with
N47···N48 = 3.110 Å (outside the bond-forming region), each with a last
Hessian still carrying a single negative eigenvalue.

What *is* quoted at DFT level is the **electronic approach profile** over the
eleven relaxed geometries — explicitly *not* a Gibbs barrier and explicitly
not exhaustive over configurations:

| | max (step, N–N) | vs first point | final |
|---|---|---|---|
| A1, r2SCAN-3c/SMD | step 7 (1.94 Å) | +48.79 kJ/mol | +18.99 kJ/mol |
| B, r2SCAN-3c/SMD | step 7 (1.91 Å) | +48.20 kJ/mol | +16.43 kJ/mol |
| A1, GFN2-xTB/ALPB | step 3 | +2.33 kJ/mol | −88.50 kJ/mol |
| B, GFN2-xTB/ALPB | step 3 | +2.41 kJ/mol | −88.04 kJ/mol |

Note that the first point of each DFT profile is itself 61.2 kJ/mol (A1) and
61.9 kJ/mol (B) above the corresponding DFT-optimised adduct: the xTB
geometries are not DFT stationary points, which is the same reason the
products had to be re-optimised.

### 3.4 A DFT-level relaxed scan of the bond-forming coordinate

Because neither DFT transition-state search converged, the DFT surface was
sampled along the bond-forming coordinate itself: an ORCA **relaxed surface
scan** of the nitrido–ammonia distance (`%geom Scan`, `B 47 48`) with
**every other coordinate relaxed at each of eight points**, started from the
DFT-optimised adduct of the same route (r2SCAN-3c/SMD, charge +1, singlet;
jobs `job_7f1ad9d4e4c14091b569f795a38f332a` and
`job_4d75446f7c594ff6b95fb696631d452e`; assembled in
`outputs/dft_relaxed_scan_profiles.json`).

| N–N (Å) | 3.400 | 3.107 | 2.814 | 2.521 | 2.229 | 1.936 | 1.643 | 1.350 |
|---|---|---|---|---|---|---|---|---|
| A1 (kJ/mol vs its adduct) | 0.00 | +1.42 | +8.01 | +21.99 | +42.02 | **+53.90** | +40.90 | +42.46 |
| B (kJ/mol vs its adduct) | 0.00 | +1.51 | +7.95 | +21.81 | +41.85 | **+53.67** | +40.35 | +42.19 |
| A1 − B | 0.00 | −0.08 | +0.05 | +0.18 | +0.16 | +0.23 | +0.54 | +0.27 |

Both profiles rise monotonically from their own adduct minimum to a maximum
at N–N = 1.936 Å (+53.90 kJ/mol for A1, +53.67 kJ/mol for B) and fall back
by ≈12 kJ/mol at N–N = 1.643 Å, i.e. the surface has a maximum in the
bond-forming region and then relaxes downhill into the N–N bonded
geometries. **At matched N–N separations the two routes never differ by more
than 0.54 kJ/mol**, which is the strongest statement the DFT level can
make here.

This is still an **electronic profile over one constrained coordinate**: no
thermal, entropic or concentration term is attached to it, and it excludes
no other configuration (in particular none with a different proton position
or a different orientation of the pendant ligand arm). It is **not** a Gibbs
barrier, and it does not turn the tie into a preference.

---

## 4. The role of the ligand environment

Atom-resolved evidence for the ligand's participation:

1. **The ligand closes over the nitrido in the resting state.** N47–O15 =
   1.228 Å (covalent), C14–N47 = 1.566 Å (covalent), a five-membered
   Ru–N17–C13–C14–N47 ring, Ru–N47 = 1.936 Å (a long, single Ru–N bond
   rather than the short multiple bond of the κ² form). The pendant arm is
   therefore *not* a free carboxylate in the reactant.
2. **That closure blocks the nitrido face.** In the DFT-optimised A1 adduct
   the ammonia N is 4.485 Å from O15 and 6.685 Å from O16; the closest NH₃
   hydrogen to any pendant oxygen is 3.913 Å, and the closest NH₃ hydrogen
   to the *chelating* carboxylate oxygen O1 is 2.382 Å. No pendant oxygen
   is in proton-transfer position in the adduct.
3. **The closure is released by the reaction.** In the products N47–O15 is
   3.112 Å (A1) and 3.127 Å (A2), i.e. the nitrido–carboxylate contact is
   gone and the arm is free; the GFN2 Wiberg order of that contact falls
   from 1.396 to 0.101.
4. **The freed arm is the proton sink of route A2.** In the A2 product the
   transferred H is 0.976 Å from O16 (a covalent O–H) and the pendant
   carboxylate is a carboxylic acid; in the A1 product the same O16 is
   2.821 Å from N47 and carries no hydrogen, with the proton instead on
   the nitrido nitrogen (1.033 Å). **The ligand arm can accept the proton,
   but doing so costs 16.77 kJ/mol relative to the nitrido.**
5. **The GFN2-level DFT profile of the N–N coupling proceeds through the
   region where the nitrido–carboxylate contact opens** (N47–O15 = 1.318 Å
   at the A1 saddle), so the arm must open *before* the N–N bond can form —
   the ligand is part of the reaction coordinate, not a spectator.

**Scope of the ligand conclusion.** This is a statement about the bda
pendant carboxylate in the modelled cation. The kinetic cost of opening the
arm was not computed at DFT level (the open minimum lies 66.34 kJ/mol above
the closed one), the pendant arm was not rotated in a DFT-level scan, and
the bcs analogue of the task inventory was not computed, so the conclusion
does not transfer to that ligand without further work.

---

## 5. Validity checks

| check | outcome |
|---|---|
| Minimum test, resting states | **passed** — 0 negative modes for the closed and the open cation |
| Minimum test, products | **passed** — 0 negative modes for A1 and A2 (the xTB-built geometries had 7 and 5 and were therefore re-optimised) |
| 1 M standard state applied once, to the separated NH₃ only | **passed** |
| Atom correspondence across structures | **passed** — one inventory (Ru 0; carboxylate O 1,3,15,16; C 2,14; bpy N 17,18; pyridine N 25,36; nitrido N 47; NH₃ N 48; H 49–51); composition RuC₂₂H₁₆N₅O₄ for every cation, RuC₂₂H₁₉N₆O₄ for every adduct and product |
| Electronic profiles not presented as Gibbs barriers | **passed** — the only ΔG‡ values quoted rest on a verified single-imaginary-mode saddle at GFN2 level; the DFT single-point profile and the DFT relaxed surface scan are both labelled as electronic profiles |
| Cross-level agreement | **passed for the conclusions** (sign of the triplet and hemilability penalties; equality of the two routes); the magnitude of the hemilability penalty is level-sensitive and is flagged as such |

---

## 6. What failed, and what is therefore missing

* **No DFT-level transition state.** The DFT Hessian at the GFN2-located
  saddles has seven negative modes. **Both** follow-up DFT OptTS searches
  ran **156 optimisation cycles** and stopped with ORCA's explicit warning
  that *"the optimization did not converge but reached the maximum number of
  optimization cycles"* — the B route (`job_ca1ac78c575c4846ac14774ef94ab936`)
  with a last geometry at N47···N48 = 2.707 Å and the A1 route
  (`job_f6e2910bbbd44f329d2d65c45cec0419`) with a last geometry at
  N47···N48 = 3.110 Å, i.e. outside the bond-forming region; each last
  Hessian still carried a single negative eigenvalue, so neither had reached
  a stationary point. **Consequence: no DFT-level Gibbs activation
  barrier, and therefore no DFT-level statement about which route is
  kinetically preferred.** The substitute is the DFT-level relaxed surface
  scan of section 3.4, which is an electronic profile and not a barrier.
* **The first ligand-role probe failed.** `job_9bc32ea23450430e8980c06931dba252`
  raised `RuntimeError: pendant ring carbon not found` — the ring-carbon
  index it looked for is not the one in the label file of the constructed
  adduct. The probe was rewritten to measure the DFT-optimised structures
  with the atom indices of the study inventory and succeeded
  (`job_6d9684d791984775adbeed0298b94945`), so the intended evidence was
  obtained by a different route.
* **Memory-limited frequency jobs.** The analytic Hessian of the 52-atom
  transition-state candidates exceeded the 20480 MB job limit at `%pal
  nprocs 8` (`job_faf2245bd8544d489a28162fe3e56d9b`); the calculations were
  redone at `%pal nprocs 4` with `%maxcore 1500` and 12288 MB, which
  succeeded. Two earlier frequency jobs
  (`job_dd14d4a727cc48368c364db602ec4b08`, `job_c3afd0960db549b1807d4540f82abaff`)
  were killed by the memory limit.
* **External data access did not work.** CCDC returned
  `unsupported_request` (the generic adapter returns the full deposited
  periodic crystal only, and unique-molecule extraction needs an explicitly
  audited component-selection workflow) and `unavailable`; PubChem returned
  `remote_service_unavailable` (HTTP 503). All structural evidence is
  therefore computed, not taken from the literature.
* **Superseded structure generations.** Many early structure-building and
  pysisyphus runs failed (`nonzero_exit`) and were replaced by later
  versions; superseded descriptor files (`structure_descriptors.json`,
  `structure_descriptors_v4.json`) are kept but are not cited.
* **19 predefined-action submissions were rejected** as `invalid_request`
  (10 × `missing_electronic_state`, 9 × `backend_input_error`) and 2 as
  `unsupported`; those calls produced no scientific content.

**Job accounting.** 319 managed job records: 132 native scientific jobs
(ORCA 6.1.1, xtb 6.7.1, pysisyphus 1.0.0) and 127 agent-authored analysis
programs, plus 60 predefined-action submissions. Totals: **127.9 wall
hours** and **776.3 core-hours** of recorded user CPU time (a parallelised
figure, not a serial equivalent). Terminal outcomes: 113 native successes,
14 native failures (11 × `nonzero_exit`, 3 × `memory_limit_exceeded`), 5
native cancellations, 92 analysis successes, 35 analysis failures, 36
predefined-action successes, 19 `invalid_request`, 2 `unsupported`, 1
`unavailable`, 1 failure and 1 cancellation. The counts are aggregated from
the status record of every job of this run
(`outputs/job_accounting.json`); no managed job of the study was left
running.

---

## 7. Files

Structured results, with the provenance of every number, are in
`report/results.json`; the manifest of all cited artefacts with SHA-256
digests is in `outputs/artifact_manifest.json`.

Key artefacts:

| file | content |
|---|---|
| `outputs/final_dft_energies.json` | DFT energies, G(RRHO), minimum tests and the derived relative energies with the stoichiometric expressions |
| `outputs/final_summary_numbers.json` | every number quoted here, re-derived from the assembled result files |
| `outputs/dft_opt_results.json` | atom-resolved geometry of the five DFT-optimised adducts/products, including proton assignment |
| `outputs/dft_structure_analysis.json` | coordination sphere, chelate rings and decisive distances of the two resting states |
| `outputs/ligand_reach_probe.json` | N–H···O distances to the bda carboxylate oxygens |
| `outputs/bond_order_analysis_dftopt.json` | Wiberg bond orders (xTB) and decisive distances (DFT geometries) |
| `outputs/mulliken_charges.json` | atom-resolved charge partition |
| `outputs/dft_scan_profiles.json` | the eleven-point DFT approach profiles and the transition-state candidate energies |
| `outputs/dft_relaxed_scan_profiles.json` | the eight-point DFT relaxed-surface-scan profiles of both routes along the N–N coordinate |
| `outputs/job_accounting.json` | the accounting of every managed job record of the run |
| `outputs/thermochemistry.json` | GFN2-xTB/ALPB thermochemistry and the 1 M correction |
| `outputs/structures/dftopt_*.xyz` | the seven DFT-optimised structures |
| `code/*.py` | the agent-authored analysis programs, each of which is a managed job in its own right |

Managed job identifiers for every calculation are given in
`report/results.json` (`records[].job_or_execution_id`) and in the
provenance fields of the JSON result files.
