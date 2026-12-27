# WG-1: what separates the absorption and emission bands, and why the optics respond to environment

## Direct answer

WG-1 absorbs and emits through **one and the same strongly allowed π→π\* transition of the
indolium–polymethine–styryl backbone**. The absorption band and the fluorescence band are not
two different electronic states and not two different chromophores. In the 1,2-ethanediol model
the calculations give:

| Quantity (wB97X-D3/def2-SVP, SMD 1,2-ethanediol) | Value |
|---|---|
| Vertical absorption (S0 minimum) | **2.8648 eV / 432.8 nm**, f = 2.07 |
| Vertical emission, equilibrium solvation (S1 minimum) | **2.1712 eV / 571.0 nm**, f = 2.10 |
| Vertical emission, non-equilibrium (Franck–Condon) solvation | 2.3702 eV / 523.1 nm |
| Stokes separation from the vertical bands | **0.6936 eV / 5595 cm⁻¹ / 138 nm** |
| Electronic 0–0 gap (S0 and S1 minima) | 2.4083 eV / 514.8 nm |
| Solvent reorganisation of the emission | 0.1991 eV |

The separation has two distinct sources and they must not be conflated:

1. **Intramolecular structural relaxation dominates.** About 0.69 eV separates the vertical
   bands, of which 0.46 eV is the absorption-side and 0.24 eV the emission-side reorganisation
   around a 2.41 eV electronic 0–0 gap. Relaxation inverts the bond-order alternation of the
   polymethine path and rotates one diarylamino group, while the conjugated backbone stays
   planar. Vertical emission at the S1 minimum is **not** the adiabatic gap and **not** a
   ground-state orbital gap.
2. **Solvent reorganisation adds a further ~0.20 eV** between the Franck–Condon and
   equilibrium descriptions of the same emission, because the relaxed excited state is much
   more dipolar than the ground state.

The **environment sensitivity** follows from the charge-transfer character of the low states.
The two lowest singlet configurations respond very differently to dielectric solvation: in
PBE0-D3 the 202a→203a configuration shifts by **0.88 eV** between the two model environments,
whereas the 201a→203a configuration shifts by only **0.21 eV**. Consequently, in the isolated
molecule the weakly absorbing 202a→203a state drops below the bright state (PBE0-D3: 1.27 eV
dark vs 2.22 eV bright; B3LYP-D3: 1.08 vs 2.11 eV). The identity of the *lowest* state therefore
changes with environment, while the bright state keeps its character and stays strongly allowed.

Absolute transition energies are functional-dependent: in solution the bright state is 2.865,
2.153 and 1.987 eV for wB97X-D3, PBE0-D3 and B3LYP-D3 (0.88 eV spread). Only differences within
one method and character assignments across methods are used below. The calculations reproduce
the *qualitative* experimental pattern but are **not** a quantitative prediction of the glycerol
or mixed-solvent data (see §7).

---

## 1. Model, methods and what was actually run

**Molecule.** The supplied WG-1 monocation, E configuration, C56H50N3⁺, 109 atoms, 406 electrons,
charge +1, singlet (SMILES `CC[N+]1=C(/C=C/c2ccc(N(c3ccc(C)cc3)c3ccc(C)cc3)cc2)C(C)(C)c2c1ccc1cc(-c3ccc(N(c4ccccc4)c4ccccc4)cc3)ccc21`).
The graph, charge and E configuration were retained unchanged; the iodide counterion is omitted
and only the chromophore is treated. Atom order is identical in every geometry file, verified by
element-sequence comparison.

**Environments.** Two models only, kept strictly separate from the experiments:

* *solution model* — SMD continuum with `SMDsolvent "1,2-ethanediol"` in `%cpcm`;
* *isolated model* — identical electronic-structure settings with no `%cpcm` block.

The experimental observations concern glycerol (582 nm absorption, 710 nm emission, 10 µM) and
ethanol/petroleum ether 1:9 (bands at 650 and 710 nm). Neither is equated with the calculation.

**Software and settings.** ORCA 6.1.1 for all electronic structure; RDKit (ETKDG) + xTB GFN2 only
to build and pre-optimise the starting structure. Primary method wB97X-D3/def2-SVP with def2/J and
RIJCOSX, `TightSCF`. Full RPA TD-DFT (`TDA false`) with `DoNTO`. S1 relaxation with `IRoot 1`,
`FOLLOWIROOT true`. Emission measured as a separate single-point TD-DFT at the converged S1
geometry, computed under both solvent conventions (`CPCMEQ true` inside `%tddft` for equilibrium).
All native runs went through the managed executor with `%pal nprocs` matched to the requested
cores.

**Action sequence** (chronological; every id is a job directory under `outputs/execution_jobs/`):

| # | Action | Job |
|---|---|---|
| 1 | RDKit 3D structure, 35-conformer ETKDG ensemble, xTB GFN2 pre-optimisation | `job_130804163e804d8a86028659ccf8c7f4`, `job_f256cfe346724e8d9f35fd0dc68ee2be`, `job_14d7d613e8ec47dca738d23f71356004` |
| 2 | S0 optimisation, glycol and isolated (wB97X-D3) | `job_aabc8ec1237e4da6a0200e19e8abd0f0`, `job_2a0128db94a042bb83a273ef99a58379` |
| 3 | Vertical absorption, glycol and isolated (12 roots) | `job_36421e22c5e0430983b17ecdbda4a439`, `job_039503c248f2437f9b700f31b2457237` |
| 4 | S1 relaxation in glycol (IROOT 1, FOLLOWIROOT) | `job_bd08246dbb5744079588acbbcc5f1fc8` |
| 5 | Emission at relaxed S1: non-equilibrium and equilibrium solvation | `job_8ac418b34afd468089bd5320e8446d1b`, `job_956f9399682c43f7b8deafc6c80d8f9f` |
| 6 | Loewdin per-MO populations, Mayer bond orders, Mulliken charges | `job_719db28c872946b79d77dcbc6cbe3791` |
| 7 | Unrelaxed S1 densities (UPOP) in glycol and isolated | `job_787119149dd54c3b9ce80fcea2b002c7`, `job_86dda23c3b904f23bde5b5bcbc672277` |
| 8 | S0 energy at the S1 geometry (reorganisation) | `job_e14bf7a3b3eb44eaa907b46393511db1` |
| 9 | def2-TZVP/TDA sensitivity check, both environments | `job_fb7a62c900cc470e8fbfd809e5589b84`, `job_cf9fab5072ec4a329799626b38c0b4f0` |
| 10 | PBE0-D3 and B3LYP-D3: S0 optimisation, absorption, emission, S1 relaxation (PBE0) | `job_f5e7e9c221ff468d856b5d94996cafea`, `job_543e04fb664e43e4acc4095487df7b4b`, `job_61e8d4ab95f0493395bdb1ef9ee1f024`, `job_4418835927aa40b0a472295d11117d87`, `job_f835d8d76e7b4d7d8ec5b1931893f8de`, `job_38b890350ac740d3beeea3cb924fb58f`, `job_ed6e702ac29748a48e2cf8db26c0f1e1`, `job_0547497af6da478aa045113ceb41110c`, `job_a885f073c3f6422692d6247487b3dee7` |
| 11 | Isolated-molecule TD-DFT at the *solution* geometry, each functional (dielectric-only term) | `job_f731e891e9f94c47b281928aab76e67b`, `job_324f6a9aab72425d83a3398dd05f1800`, `job_a1ca4ab3158142868ffb9da193c3d086` |
| 12 | Functional-matched isolated S0 minima and their absorption | `job_8efad8e6f00a4ae8877adcd9c9bd7797`, `job_e81e61848a63488baba639b6d5a5c210`, `job_910b72ee7a804f85b7b74bf0ba5e1edb`, `job_109f5816e47743158f2491ab63466893` |
| 13 | Managed analysis programs (parsing, tabulation only) | `job_5213773305204c1e82296ed4c8e5b440`, `job_94d7d5221ec241e2bcf90536cd1094b6`, `job_960d045b7ab64d4c910f54b5129ed08e`, `job_ef63469ecf8d4463886e3fab09410753`, `job_24310fa4d9ab49e18f1f9f249bf7a333` |

**Deviations from `computational_route.md`.** The route was followed as written (separate S0 and
S1 relaxation in the glycol model, absorption and emission at their own geometries, isolated
ground state with matched character comparison). Additions beyond it: (i) two solvent conventions
for emission, because the route requires the energy definitions to stay distinct and only the
equilibrium convention reproduces the 0-0 gap; (ii) a second and third functional, because the
isolated-molecule ordering proved functional-sensitive and a single functional could not separate a
real effect from a functional artefact; (iii) isolated-molecule TD-DFT at the *solution* geometry,
which is the only way to isolate the dielectric term from the geometric one; (iv) PBE0/B3LYP
functional-matched isolated minima, because using the wB97X geometry with other functionals
inflated the isolated-molecule energies by up to 0.19 eV (PBE0: 2.349 eV at the wB97X geometry
versus 2.219 eV at its own minimum).

---

## 2. Which excitations carry the absorption

All three functionals agree: **one transition dominates the visible region**, and it is the lowest
singlet in the glycol model.

| Model | Method | Brightest state | Energy | λ | f | Fraction of window f | Gap to next state |
|---|---|---|---|---|---|---|---|
| 1,2-ethanediol | wB97X-D3, 12 roots | root 1 | **2.8648 eV** | 432.8 nm | 2.067 | 0.50 | 1.007 eV |
| isolated | wB97X-D3, 12 roots | root 1 | 2.6966 eV | 459.8 nm | 2.165 | 0.60 | 0.762 eV |
| 1,2-ethanediol | PBE0-D3, 8 roots | root 1 | 2.1525 eV | 576.0 nm | 1.611 | 0.52 | 0.273 eV |
| isolated | PBE0-D3, 8 roots | root **2** | 2.2194 eV | 558.6 nm | 1.587 | 0.79 | 0.950 eV above root 1 |
| 1,2-ethanediol | B3LYP-D3, 8 roots | root 1 | 1.9875 eV | 623.8 nm | 1.120 | 0.38 | 0.277 eV |
| isolated | B3LYP-D3, 8 roots | root **2** | 2.1141 eV | 586.4 nm | 1.476 | 0.78 | 1.031 eV above root 1 |

The second state in the glycol model is distinctly weaker than the first for wB97X-D3
(3.872 eV, f = 0.237) and PBE0-D3 (2.426 eV, f = 0.372), but for B3LYP-D3 it retains appreciable
intensity (2.264 eV, f = 0.791 against 1.120 for the first) because the two configurations are more
strongly mixed by that functional; the third B3LYP state at 2.857 eV is very weak (f = 0.020). The
total oscillator strength in the window is 2.0–4.1. In every case the visible region is dominated
by one transition rather than by two separate chromophoric bands. The
**isolated-molecule root number is not portable**: it is 1 for wB97X-D3 but 2 for PBE0 and B3LYP,
so nothing below is keyed on root index.

**Basis/TDA check.** With def2-TZVP and the Tamm–Dancoff approximation the bright state moves from
2.8648 to 2.9403 eV in solution (+0.076 eV) and from 2.6966 to 2.8072 eV isolated (+0.111 eV); the
solvent shift becomes 0.133 eV instead of 0.168 eV and the dominant character is unchanged
(NTO weight 0.910–0.920 versus 0.937). Basis and TDA are ~0.1 eV effects.

---

## 3. Spatial and electronic character of the bright state

**Orbital parentage.** The bright state has a single dominant natural-transition-orbital pair
(n = 0.937 in glycol; 0.937 isolated). *ORCA prints NTO indices, not canonical MO indices*: the
label `202a→203a` in the NTO block identifies the leading hole and electron natural orbitals.
The canonical (RPA) expansion of the glycol bright state is genuinely mixed —
`202a→203a 0.425` plus `201a→203a 0.366` — whereas in the isolated molecule at the wB97X geometry
it is `201a→203a 0.732`. This mixing is why wB97X-D3 resists the state reordering that PBE0 and
B3LYP show (§6).

**Fragment composition of the two orbitals** (Loewdin per-MO populations, S0 geometry, glycol):

| Fragment | 202a (hole) | 203a (electron) |
|---|---|---|
| indolium core (N2, C3, gem-dimethyl benzo) | 14.6 % | **41.0 %** |
| polymethine bridge (C4, C5) | 3.3 % | **27.6 %** |
| styryl phenyl | 10.2 % | **18.8 %** |
| amine A (N10 + bis-p-tolyl) | 14.1 % | 3.6 % |
| amine B (N39 + diphenyl) | **34.6 %** | — |
| benzo-fused phenyl | 17.9 % | 0.7 % |

The hole is delocalised over both diarylamino donors and the fused benzo arm (48.7 % of the hole
sits on the two amines, 17.9 % on the benzo-fused phenyl); the electron is concentrated on the
indolium plus bridge (68.6 % of the two together) and adds a further 18.8 % on the styryl ring.
The excitation therefore transfers charge **from the amine donors, along the conjugated path, onto
the indolium/bridge acceptor**.

**Independent confirmation from population analysis.** Fragment Mulliken charges of the unrelaxed
excited density minus S0 in glycol:

| Fragment | Δq (unrelaxed S1 − S0) |
|---|---|
| indolium core | **−0.153 e** |
| polymethine bridge | **−0.110 e** |
| styryl phenyl | **+0.114 e** |
| amine A | **+0.160 e** |
| amine B | +0.003 e |
| benzo phenyl | +0.004 e |

The isolated molecule shows the same pattern with smaller amplitude (indolium −0.114, bridge
−0.129, styryl +0.085, amine A +0.134), so the charge-transfer direction is not a solvent artefact.
The ground-state dipole rises from 14.80 D at the S0 geometry to 19.43 D at the relaxed S1
geometry, i.e. the excited-state geometry is markedly more polar than the ground state.

---

## 4. Emission and the absorption–emission separation

**The emitter is the absorber.** At the converged S1 minimum the emitting transition has the same
dominant character (NTO n = 0.947 in the non-equilibrium run, 0.959 in the equilibrium run) and a
large oscillator strength (f = 2.13 / 2.10). No change of orbital parentage, no tautomerisation,
no proton transfer.

**Two energy definitions, deliberately kept apart.** All values below are wB97X-D3 in 1,2-ethanediol:

| Definition | Value |
|---|---|
| vertical absorption at S0 minimum | 2.8648 eV (432.8 nm) |
| vertical emission at S1 minimum, **equilibrium** solvation (`CPCMEQ true`) | 2.1712 eV (571.0 nm) |
| vertical emission at S1 minimum, **non-equilibrium** solvation (ORCA default) | 2.3702 eV (523.1 nm) |
| electronic 0–0 gap from the S0 and S1 minima | 2.4083 eV (514.8 nm) |

**Internal consistency checks.** (i) The equilibrium emission energy equals the `DE(CIS)`
excitation energy at the S1 minimum to 2 × 10⁻⁵ eV — two independent routes to the same number.
(ii) The 0–0 gap is reproduced as equilibrium emission plus the ground-state destabilisation at the
S1 geometry: 2.1712 + 0.2371 = 2.4083 eV, again to 2 × 10⁻⁵ eV. (iii) The non-equilibrium emission
is *not* the 0–0 gap; it lies 0.199 eV above it because the solvent has not relaxed.

**Decomposition of the separation** (electronic 0–0 gap 2.4083 eV):

* absorption-side reorganisation: 2.8648 − 2.4083 = **0.4566 eV**
* emission-side reorganisation (S0 destabilisation at S1 geometry): **0.2371 eV**
* sum = 0.6936 eV = the vertical-band Stokes separation (5595 cm⁻¹, 138 nm)
* asymmetry 0.2195 eV — the two sides are not equal, so a single symmetric-mode or "half-Stokes"
  picture is inadequate.

For PBE0-D3 the same analysis gives a 0–0 gap of 1.8565 eV, vertical bands at 2.1525 and
1.6810 eV, and a Stokes separation of 0.4715 eV (3803 cm⁻¹, 162 nm). B3LYP-D3 has no S1 minimum
(§8), so its Stokes separation is undetermined.

---

## 5. Structural and electronic change between absorption and emission

The geometry change is a **bond-order inversion along the polymethine path**, not a twist and not
a large-scale distortion of the chromophore. S0 → S1 values in glycol (wB97X-D3):

| Bond | S0 length | S1 length | Δ | Mayer order S0 | Mayer order S1 |
|---|---|---|---|---|---|
| N2–C3 (indolium C2) | 1.3222 Å | 1.3758 Å | **+0.054** | 1.472 | **1.183** |
| C3–C4 (vinyl Ca) | 1.4283 Å | 1.3894 Å | −0.039 | 1.212 | **1.436** |
| C4–C5 (vinyl Cb) | 1.3615 Å | 1.4144 Å | **+0.053** | 1.569 | **1.217** |
| C5–C6 (styryl ipso) | 1.4474 Å | 1.4075 Å | −0.040 | 1.146 | 1.344 |
| C6–C7 | 1.4105 Å | 1.4395 Å | +0.029 | 1.282 | 1.140 |
| C8–C9 (ipso to amine A) | 1.4149 Å | 1.4286 Å | +0.014 | 1.289 | 1.202 |
| C9–N10 (amine A) | 1.3854 Å | 1.3676 Å | −0.018 | 1.090 | 1.163 |

The double bond shifts from C4=C5 towards C3–C4, and the N2–C3 bond loses its double-bond
character: the classical quinoid ↔ benzenoid (bond-alternation) reversal of a cyanine-type bridge.
The same pattern, with the same bond directions, is obtained with PBE0 (N2–C3 1.334 → 1.376 Å,
C4–C5 1.372 → 1.396 Å), so it is not a wB97X artefact.

**What does *not* change.** The conjugated backbone stays trans-planar: the three backbone
torsions are 178.3/179.6/−179.9° at S0 and −179.2/−179.8/−179.3° at S1. The fused indolium system
and the styryl ring stay planar (maximum deviation ≤ 0.036 Å), and all six peripheral phenyl rings
stay planar (≤ 0.007 Å). One diarylamino group rotates about its C–N bond (torsions 35.3°/−141.5° →
−138.2°/39.5°), but that is a peripheral libration, not a backbone twist.

**Global versus local geometry change.** Aligned heavy-atom RMSD from S0 to S1 is 0.344 Å overall
but only **0.106 Å** for the 22 conjugated-path atoms; the largest single-atom displacements are
hydrogens on the rotating amine (~0.7 Å) and the amine carbon C15 (0.64 Å). The relaxation is
therefore a large-amplitude libration of the peripheral amines plus a small, chemically specific
bond-order change in the bridge.

**Charge redistribution at the relaxed geometry.** In glycol the S1-relaxed fragment charges move
−0.069 from the indolium core, −0.107 from the bridge, +0.086 to the styryl phenyl and +0.115 to
amine A relative to S0 — the same donor→acceptor direction as the vertical excitation, partly
compensated by the geometric relaxation. The excited state is more polar than the ground state
(dipole at that geometry 19.43 D versus 14.80 D).

---

## 6. Comparing the two model environments

### 6.1 Dielectric versus geometric contributions

Isolated-molecule TD-DFT at the *solution* geometry isolates the pure dielectric term; the
functional-matched isolated minimum adds the geometric term.

| Functional | Bright in glycol | Isolated at glycol geometry | Isolated at own minimum | Dielectric | Geometric | Total |
|---|---|---|---|---|---|---|
| wB97X-D3 | 2.8648 eV | 2.6643 eV | 2.6966 eV | **−0.2005** | +0.0323 | **−0.1682** |
| PBE0-D3 | 2.1525 eV | 2.1607 eV | 2.2194 eV | +0.0082 | +0.0587 | +0.0668 |
| B3LYP-D3 | 1.9875 eV | 2.0627 eV | 2.1141 eV | +0.0753 | +0.0514 | +0.1267 |

(All numbers in eV; "isolated minus glycol" sign, so a positive value means the solution is red-shifted.)

The three functionals disagree even on the *sign* of the total shift, and the split between
dielectric and geometric terms is strongly method-dependent. wB97X-D3 gives a large dielectric
term and a small geometric one; PBE0 and B3LYP give the opposite balance. This disagreement is
itself the important result: **a single functional's solvatochromic shift is not a robust
quantity**, whereas the *differential* response of different configurations is.

### 6.2 States tracked by physical character, not root number

Because root ordering changes, the two lowest configurations were followed across all six systems
by their dominant canonical configuration.

| Configuration | System (PBE0-D3) | Root | Energy | f |
|---|---|---|---|---|
| 202a→203a | glycol | 1 | 2.1525 eV | 1.611 |
| 201a→203a | glycol | 2 | 2.4258 eV | 0.372 |
| 202a→203a | isolated at glycol geometry | 1 | 1.2257 eV | 0.291 |
| 201a→203a | isolated at glycol geometry | 2 | 2.1607 eV | 1.548 |
| 202a→203a | isolated at own minimum | 1 | 1.2696 eV | 0.321 |
| 201a→203a | isolated at own minimum | 2 | 2.2194 eV | 1.587 |

Character-matched environment shifts:

| Functional | Shift of 202a→203a | Shift of 201a→203a | Separation in glycol | Separation isolated |
|---|---|---|---|---|
| PBE0-D3 | **−0.883 eV** | −0.206 eV | 0.273 eV | 0.950 eV |
| B3LYP-D3 | **−0.904 eV** | −0.150 eV | 0.277 eV | 1.031 eV |

In glycol the 202a→203a configuration is the bright state and lies 0.27 eV below the
201a→203a configuration; in the isolated molecule it falls 0.95–1.03 eV **below** the bright
201a→203a state, becoming the lowest excited state while carrying only f = 0.31–0.32. Its much
larger solvatochromic shift identifies it as the more charge-transfer-like of the two, consistent
with its orbital parentage (a hole on the amine/benzo donors and an electron on the indolium).

**The reordering is functional-dependent in one direction only.** PBE0-D3 and B3LYP-D3 both show
it. wB97X-D3 does **not**, because its bright state is a near-equal mixture of both configurations
(0.425 and 0.366) that never separates into two distinguishable states: in the isolated molecule
wB97X-D3 gives one bright state at 2.697 eV with 201a→203a weight 0.732 and the 202a→203a
configuration at 3.459 eV. This is a genuine functional difference in the description of a
strongly mixed state; it does not overturn the mechanism, but it means the *magnitude* of the dark
state in the isolated molecule (1.1–1.3 eV) is a prediction of the two global hybrids and is not
independently verified.

### 6.3 Bright/weak-state relationship, stated without a familiar label

* In **solution**: bright state lowest, one strong band, weak higher states.
* In the **isolated molecule**: for PBE0/B3LYP a weak, strongly solvatochromic state becomes the
  lowest excited state while the bright state remains 0.95–1.03 eV above it and keeps f ≈ 1.5.

This is a change of the *lowest* state's character with environment, not a change of the bright
state's character and not a "dark-state formation" mechanism. The calculations do not establish an
emission pathway from the isolated-molecule dark state, and none is claimed: no S1/S0 crossing, no
twisted-state trajectory and no non-adiabatic dynamics were computed.

---

## 7. Relation to the experimental observations (and its limits)

Converting the supplied observations: glycerol absorption 582 nm = **2.1303 eV**, emission
710 nm = **1.7463 eV**, Stokes 0.3841 eV (3098 cm⁻¹); the ethanol/petroleum-ether bands at 650 and
710 nm correspond to 1.9074 and 1.7463 eV.

| Quantity | Experiment (glycerol) | wB97X-D3 (glycol model) | PBE0-D3 (glycol model) | B3LYP-D3 (glycol model) |
|---|---|---|---|---|
| absorption | 2.1303 eV | 2.8648 (+0.735) | 2.1525 (**+0.022**) | 1.9875 (−0.143) |
| emission | 1.7463 eV | 2.3702 / 2.1712 | 1.7973 (non-eq) | 1.8601 (at wB97X S1 geom.) |
| Stokes | 0.3841 eV | 0.6936 | 0.4715 | undetermined |

The **physical pattern is reproduced**: a single strong visible absorption, a red-shifted emission
that remains strongly allowed, a large Stokes separation driven by bridge bond-order inversion, and
a strongly solvatochromic charge-transfer-like low state whose relative energy depends on
environment — exactly the behaviour suggested by the glycerol/PBS and ethanol/petroleum-ether
trends (emission shifting to 650/710 nm in the less polar mixture).

It is **not** a quantitative prediction. PBE0-D3 happens to match the glycerol absorption to
0.02 eV and the emission to 0.05 eV, but the spread between two standard functionals is 0.7 eV —
larger than that "agreement" — so the match must not be presented as accuracy. An implicit
1,2-ethanediol continuum is not glycerol: specific hydrogen bonding (glycerol is a triol), dynamic
viscosity, and any aggregation or concentration effect at 10 µM are all outside the model. The 650
and 710 nm mixed-solvent bands cannot be assigned within this model; they plausibly reflect a
less polar, less stabilising environment plus specific solvation, but that is an interpretation,
not a result of these calculations.

---

## 8. What is unresolved, and what failed

**Unresolved / not attempted (out of scope by the route):**

* no vacuum emission was computed, and none is inferred from the isolated-molecule absorption;
* no twisted intramolecular charge-transfer pathway, no conical intersection, no excited-state
  dynamics — the calculations give one relaxed S1 minimum per method and say nothing about
  pathways between states;
* no quantitative viscosity or concentration dependence, no aggregation model, no biological
  performance;
* no vibrational frequencies, so no zero-point or entropy corrections and no verification that
  the S1 stationary point is a true minimum rather than a saddle;
* the isolated-molecule dark-state energy (1.1–1.3 eV) and the extent of the reordering are
  functional-dependent and unverified experimentally;
* the PBE0/B3LYP dark-state fragment charges and the wB97X bright-state charges are not strictly
  comparable (different states, different functionals) and are reported separately for that reason.

**Failed attempts (preserved, not silently dropped):**

| Attempt | Failure | Consequence |
|---|---|---|
| B3LYP-D3 S1 geometry optimisation (`job_adff3b2125134dde89f11f51f98fe14a`) | exit 55: ORCA has no analytic third functional derivative for B88-containing exchange | no B3LYP S1 minimum exists in this software; B3LYP emission was evaluated at the wB97X S1 geometry and its Stokes separation is reported as undetermined |
| equilibrium-solvation input, first version (`job_a937f472a5f44f0b964338e5cd306dc4`) | exit 11: `CPCMEQ` placed in `%cpcm` is an unknown identifier | `CPCMEQ` belongs in `%tddft`; the corrected input ran normally (`job_956f9399682c43f7b8deafc6c80d8f9f`) |
| one analysis-script version (`job_5e87e8c47a8043e3b4ce7821ddd649fd`) | `NameError` from a block used before definition | rerun successfully; no scientific content lost |

---

## 9. Evidence map

| Claim | Primary artifacts |
|---|---|
| bright absorption, glycol / isolated | `outputs/execution_jobs/job_36421e22c5e0430983b17ecdbda4a439/stdout.log`, `outputs/execution_jobs/job_039503c248f2437f9b700f31b2457237/stdout.log` |
| orbital/transition character | `outputs/execution_jobs/job_719db28c872946b79d77dcbc6cbe3791/stdout.log`, `outputs/execution_jobs/job_94d7d5221ec241e2bcf90536cd1094b6/outputs/analysis/wg1_final_analysis.json` |
| emission, both solvent conventions | `outputs/execution_jobs/job_8ac418b34afd468089bd5320e8446d1b/stdout.log`, `outputs/execution_jobs/job_956f9399682c43f7b8deafc6c80d8f9f/stdout.log` |
| S1 geometry and separation | `outputs/wg1_s1_glycol_relaxed.xyz`, `outputs/execution_jobs/job_bd08246dbb5744079588acbbcc5f1fc8/stdout.log`, `outputs/execution_jobs/job_e14bf7a3b3eb44eaa907b46393511db1/stdout.log` |
| bond orders, fragment charges | `outputs/execution_jobs/job_94d7d5221ec241e2bcf90536cd1094b6/outputs/analysis/wg1_final_bond_orders.csv`, `.../wg1_final_fragment_charges.csv` |
| environment decomposition | `outputs/execution_jobs/job_f731e891e9f94c47b281928aab76e67b/stdout.log`, `outputs/execution_jobs/job_324f6a9aab72425d83a3398dd05f1800/stdout.log`, `outputs/execution_jobs/job_a1ca4ab3158142868ffb9da193c3d086/stdout.log` |
| functional cross-checks | `outputs/execution_jobs/job_543e04fb664e43e4acc4095487df7b4b/stdout.log`, `outputs/execution_jobs/job_0547497af6da478aa045113ceb41110c/stdout.log`, `outputs/execution_jobs/job_e81e61848a63488baba639b6d5a5c210/stdout.log`, `outputs/execution_jobs/job_109f5816e47743158f2491ab63466893/stdout.log` |
| consolidated tables | `outputs/execution_jobs/job_24310fa4d9ab49e18f1f9f249bf7a333/outputs/analysis/wg1_report_analysis.json`, `.../wg1_report_states.csv`, `.../wg1_report_characters.csv`, `.../wg1_report_bonds.csv` |

The machine-readable submission with explicit quantities, units and conditions is
`report/results.json`; all artifact paths there are workspace-relative and were verified to exist.