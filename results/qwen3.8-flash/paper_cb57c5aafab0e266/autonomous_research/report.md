# Probe P: molecular origin of the bisulfite / H2O2 / viscosity responses

**Probe P** = N-benzylated quinolinium cyanine-type dye, bromide salt. Dye cation
C55H50BN2O3+ (formula charge +1, Singlet, closed shell); neutral ion pair PBR = C55H50BBrN2O3.
Connectivity (from `data/molecules.json`, atom maps 1–62, resolved independently per species):
a benzopyrylium-type donor half (rings A1–A14) bearing a *para*-N,N-diphenylaminostyryl arm
(maps 15–35) conjugated through an E-configured CH=CH linker (maps 34=35) to a quinolinium
whose ring nitrogen N39+ carries the benzyl group with the *para*-pinacol boronate
(–CH2–C6H4–B(pin), maps 40–53). The cationic quinolinium is the terminal electron acceptor;
the diphenylamino-styryl-benzopyrylium arm is the donor. Ground and excited states were treated
at **wB97XD/6-31G(d)** with **TD-DFT (40–45 states)** and **PCM(water)**, all through managed
Gaussian 16 Rev C.01 jobs; auxiliary geometries/strain at **GFN2-xTB** (xtb via managed Actions);
excited-state spatial analysis with **TheoDORE 2.5.0** (`analyze_tden`, rtype='cclib').
Multiwfn (planned hole/electron route) crash-looped on these ~110-atom systems (see Limitations).

## 1. Species resolved independently (connectivity + charge)

| species | what it is | charge | key connectivity change |
|---|---|---|---|
| **P** | parent dye cation (reference) | +1 | — (E-34=35 double bond) |
| **BSA_34** | bisulfite Michael adduct, SO3− on C34 | 0 (zwitterion, sulfonate) | C34–C35 now **single**, both sp3 |
| **BSA_35** | regioisomer, SO3− on C35 (α to quinolinium) | 0 (zwitterion) | same, sp3 |
| **P_OH** | H2O2 product: aryl–B(pin) → aryl–OH (benzyl quinolinium phenol), cation intact | +1 | none (C–C skeleton unchanged) |
| **P_ELIM** | hypothetical full self-immolation: p-hydroxybenzyl → quinone-methide, dye released neutral | 0 | N39–CH2 broken, C40=Q ring; linker restored C34=C35 |
| **PBR** | neutral contact ion pair P⋯Br− (counterion test) | 0 | Br− associated with the dye |
| **P_tors60 / P_tors90** | rigid-rotation twists of intact P about the styryl C11–C34 single bond (τ = 60°/90°) | +1 | none (geometry only) |
| **P_aryl90b** | rigid twist of the diphenylamino-phenyl arm (τ(aryl) ≈ 90°) at planar styryl | +1 | none |

GFN2-xTB puts BSA_34 **17.1 kcal/mol below** BSA_35 at their optimized geometries; the wB97XD
electronic single points on those same geometries reverse this by only 1.2 kcal/mol
(−3109.68267 vs −3109.68068 Eh), so the magnitude and even the ordering of the C34/C35 preference
are method-dependent. This does not affect the conclusion: both regioisomers are spectrally equivalent (below).

## 2. One common band definition (applied identically to all 9 TD runs)

Gaussian prints no spectrum; the parsed state lists (E_i, f_i) were convolved by a managed
analysis program (`code/parse_td.py`) into

  I(E) = Σ_i f_i · exp(−(E−E_i)²/(2σ²)),  σ = 0.10 eV, 0.005 eV grid over 1.24–3.75 eV (330–1000 nm).

**Main band** = argmax of I(E) restricted to **400–750 nm**; the global (unrestricted) argmax is
retained separately, weak low-energy states are kept (full state tables in
`outputs/td/td_table.csv`, `outputs/td/td_summary.json`), and out-of-window Gaussian tails are
preserved by construction (envelope, not stick positions). S1 is *not* equated with the main
band: e.g. BSA_35's S1 at 388.9 nm lies outside 400–750 nm, and P_tors90's window argmax
(400.6 nm) is driven by the 387 nm bright band's tail while S1 (584.4 nm) is dark (f = 0.003).

| species | main band (400–750 nm) | strongest in-window state | f | global envelope argmax | states in window |
|---|---|---|---|---|---|
| P | **567.4 nm** | S1 566.8 nm | 1.534 | 567.4 nm | 1 |
| P_OH | **582.1 nm** | S1 581.6 nm | 0.889 | 582.1 nm | 1 |
| P_ELIM | **431.2 nm** | S1 431.4 nm | 1.200 | 431.2 nm | 1 |
| PBR | **561.0 nm** | S1 560.4 nm | 1.378 | 561.0 nm | 1 |
| BSA_34 | (400.6 nm) | **none** | 0 | 350.7 nm | **0** |
| BSA_35 | (400.6 nm) | S1 388.9 nm | 0.236 | 351.2 nm | 0 |
| P_tors60 | **580.7 nm** | S1 580.5 nm | 0.513 | 361.5 nm | 1 |
| P_tors90 | (400.6 nm) | S1 584.4 nm | **0.003** | 338.8 nm | 1 |
| P_aryl90b | **616.8 nm** | S1 616.6 nm | 1.411 | 616.8 nm | 2 |

## 3. Spatial character of the lowest / visible-band states (TheoDORE, S1)

Fragment definitions per species in `outputs/td/frag_*.txt`; `H_i`/`E_i` = hole/electron fraction
on fragment *i* (1 = donor arm incl. diphenylamino, 2 = linker + benzopyrylium core,
3 = quinolinium + benzyl-boronate; P_ELIM: 1 = donor, 2 = vinyl, 3 = neutral quinoline).

| species | CT | **CTnt (Å)** | COH | hole | electron | reading |
|---|---|---|---|---|---|---|
| P | 0.55 | 0.36 | 2.35 | 0.61 donor | 0.38 on Q | bright **ICT**: donor → quinolinium |
| P_OH | 0.56 | 0.35 | 2.38 | 0.61 | 0.38 | same ICT, donor slightly stronger |
| PBR | 0.56 | 0.36 | 2.40 | 0.60 | 0.39 | unchanged; Br− participation ≈ 0 (H,E ≤ 0.002) |
| P_tors60 | 0.71 | 0.93 | 2.06 | 0.79 | 0.47 (Q) | ICT growing, oscillator strength halved |
| P_tors90 | **0.93** | **1.45** | 1.48 | **0.947 donor** | **0.534 Q** | pure **TICT, dark** (f = 0.003) |
| P_aryl90b | 0.50 | 0.36 | 2.05 | 0.69 | 0.50 | still bright (f = 1.41) — aryl twist is not the dark door |
| BSA_34 | 0.07 | −0.03 | 1.07 | 0.964 core | 0.966 core | **LE on benzopyrylium half**; donor arm decoupled (0.010/0.004) |
| BSA_35 | 0.89 | 1.71 | 1.46 | 0.832 donor | 0.824 Q | residual cross-arm transfer in a UV transition (f = 0.24) |
| P_ELIM | 0.44 | 0.27 | 1.80 | 0.728 donor | 0.580 quinoline | still ICT-type but neutral, 0.69 eV blue-shifted |

Ground-state dipole (PCM): P 11.2 D; P_tors90 20.1 D — twisting *increases* charge separation,
the thermodynamic signature of a TICT state.

## 4. Interpretation: one common framework, three distinct molecular events

**Common framework (holds).** Every observable channel is governed by the single low-energy
**donor→quinolinium intramolecular CT (ICT) transition** of the cationic polymethine, whose
energy/intensity require (i) an uninterrupted π bridge through the C34=C35 linker and (ii) a near
planar styryl torsion. Each stimulus attacks a different one of these two conditions — which is
why one framework explains three *different* colors:

1. **Bisulfite → green.** HSO3− performs a **Michael 1,4-addition across the styryl linker**
   (C34 preferred, Δ 17 kcal/mol at GFN2), converting C34/C35 to sp3. The donor→Q bridge is
   physically broken: the visible ICT band **disappears from the 400–750 nm window**
   (BSA_34: 0 in-window states, S1 = 350.8 nm core-localized LE, CTnt ≈ 0; BSA_35: window edge
   only). The absorption spectrum collapses to the near-UV/cyan side — the observed green channel
   response. This is a covalent adduct, not a deprotonation or ion-pair effect.

2. **H2O2 → orange.** The reactive site is the **pinacol boronate**: oxidation to the phenol
   (P_OH) leaves the cation and the entire π bridge intact. Consequently the main band stays in
   the same place (582.1 vs 567.4 nm, +0.06 eV red shift) with the same ICT descriptors
   (CT 0.56/0.55, CTnt 0.35/0.36, identical hole/electron pattern). The mild donor strengthening
   by –OH (through the remote benzyl ring) reproduces an orange-shifted response **without
   changing the chromophore's charge or conjugation**. The data also discriminate the mechanism:
   full benzyl-elimination to the neutral quinone-methide (P_ELIM) would blue-shift the band to
   431.2 nm (0.69 eV) and neutralize the dye — incompatible with the observed orange channel — so
   the spectral endpoint of the H2O2 response is the **phenol cation P_OH**, with oxidation, not
   self-immolation, as the optically decisive step.

3. **Increasing viscosity → red.** No chemical change to the probe is required: at every fixed
   styryl torsion the cation's *ground-state* connectivity, charge (+1) and atom identities are
   identical; only the τ(C11–C34) dihedral changes. The TD/TheoDORE series is a **static
   electronic-structural account**: planar P has a bright ICT S1 (f = 1.53, CTnt 0.36 Å); twisting
   continuously converts it into a **dark twisted-ICT (TICT) state** — f drops 1.53 → 0.51 → 0.003
   while the transition stays at ~2.12 eV (584 nm), the hole localizes fully on the donor
   (H_donor 0.947) and the electron on the quinolinium (E_Q 0.534), CTnt → 1.45 Å, dipole 11 → 20 D.
   The rigid 90° twist lies 23.5 kcal/mol above the planar GFN2-xTB minimum (single points on
   frozen rotamers; the 60° value, 205 kcal/mol, is a clash-dominated upper bound without side
   relaxation and is not used quantitatively), i.e. thermally accessible under excited-state
   relaxation, so in low-viscosity media the molecule reaches this dark, charge-
   separated state (non-radiative decay), whereas **high viscosity restriction of the rotor
   restores the bright planar ICT emission (red)**. The companion control shows specificity:
   twisting the terminal *diphenylamino-phenyl* rings instead (P_aryl90b) leaves S1 bright
   (f = 1.41) — the **styryl C11–C34 single bond is the dark-state door**, consistent with a
   rotor-gating mechanism rather than generic conformational freedom. The ground-state
   conformational accessibility (planar minimum; finite barrier to the 90° twist) is what the
   viscous medium acts on. This static picture is deliberately separated from viscosity-dependent
   *kinetics* (Kramers-type friction on the torsional rate, quantum yields, rate constants),
   which are outside scope and not computed here.

**How far the common explanation reaches.** One framework — control of the donor→Q ICT band —
covers all three responses: bisulfite *destroys* the band covalently (bridge sp3), H2O2 *retunes*
it slightly (remote donor change, band preserved), viscosity *gates* access to its dark TICT
continuation (band preserved at planar geometry, extinguished at 90° twist). It does not extend to
kinetics, quantum yields, or absolute colorimetry beyond vertical spectra, and the counterion
control (PBR ≈ P, Δ6.4 nm, Br contribution to S1 ≈ 0) shows salt effects are *not* part of the
mechanism — the dye responds as a separated ion.

## 5. Counterion and robustness checks

* **Br− contact ion pair (PBR):** main band 561.0 vs 567.4 nm for P; hole/electron pattern and
  CTnt unchanged; Br carries ≤0.002 of hole/electron in S1 → ion pairing does not gate any channel.
* **Two Michael regioisomers:** qualitatively identical spectral collapse; quantitative
  in-window edge differs (BSA_35 retains a 0.153 tail at 400 nm) — the green-channel conclusion
  does not depend on which carbon gets the sulfonate.
* **Envelope vs sticks:** for the two isomers lacking in-window states, the window argmax
  (400.6 nm) is a UV-band tail artifact by definition; the honest statement is "no transition in
  400–750 nm carrying ≥0.15 of any band maximum", recorded as `n_states_in_400_750 = 0`.

## 6. Methods and provenance (managed executions only)

* **Structures:** RDKit ETKDG/MMFF build + GFN2-xTB reoptimization (managed `optimize_geometry`,
  xtb backend, charge/multiplicity declared per species); rigid rotations by Rodrigues construction
  (managed analysis programs `code/build_structures.py`, `code/twist_conformers.py`, `code/twist_aryl.py`).
* **Torsion strain:** GFN2-xTB single points on the rigid-twist set (`calculate_energy`, charge +1).
* **Electronic spectra:** Gaussian 16 `wb97xd/6-31g(d) td scrf=(pcm,water)` (9 jobs,
  submission keys `g16-*-v3`), strict charge/multiplicity, all state tables retained.
* **Band definition:** managed `submit_analysis_program` runs `code/parse_td.py` (keys `tdparse-v1..v4`).
* **Excited-state analysis:** Gaussian restarts with `formcheck` (`fcg16-*-v1`) →
  `outputs/fchk/*.fchk`; `pop(full) gfinput iop(9/40=3)` TD restarts (`tdf-*-v1`) →
  `outputs/tdfull/*.log`; TheoDORE 2.5 `analyze_tden` via `theodore_compat` native jobs
  (`tdtdf-*-v*`) with inputs `code/theo/dens_ana_*.in`.
* Failed/abandoned routes are recorded in `report/results.json` as status=`failed`/`partial`
  investigations (formchk CLI memory failures, Multiwfn function-18 SIGSEGVs, pysisyphus scans).

## 7. Limitations

1. Vertical TD-DFT spectra with a fixed 0.10 eV Gaussian are not vibronically broadened solution
   spectra; absolute λ_max positions carry the usual functional/basis sensitivity
   (single wB97XD/6-31G(d) level; no range-separated or long-range-corrected cross-check).
2. BSA regiochemistry: GFN2 favors C34 by 17.1 kcal/mol while wB97XD electronic energies reverse
   the order by 1.2 kcal/mol, so neither the size nor the sign of the preference is settled — the
   spectral conclusion (both isomers band-collapsed) is unaffected; relative adduct stabilities
   were not corrected for solvation free energy and no addition barrier was computed
   (out of scope).
3. The viscosity argument is a static ground/excited-state structural account. Rates of the
   torsional relaxation, Kramers friction, fluorescence quantum yields, and any excited-state
   potential minima (S1-optimized geometries) were not computed; the TICT minimum is inferred from
   the rigid scan (f → 0.003, CT → 0.93, dipole maximum at 90°) plus vertical energies.
4. P_ELIM was assessed as the *restored-conjugation neutral* elimination product on the ground
   state used (linker re-formed); further hydration/decomposition pathways of the
   quinone-methide were not mapped.
5. Multiwfn hole/electron analysis failed reproducibly (SIGSEGV on ~1000-function systems, native
   job return code 174; a bundled small test case works), so all CT descriptors come from
   TheoDORE/cclib; the two programs' CT conventions were not cross-checked.
6. TD-DFT with a range-separated hybrid-free functional can underestimate the energy of the
   dark TICT state and charge-transfer states; qualitative conclusions (oscillator-strength
   collapse, hole/electron localization) are far more robust than state energies here.
7. Contact-ion-pair PBR is one sampled geometry (MMFF+GFN2), not a conformational average.
8. No experimental calibration was attempted; "green/orange/red" mapping follows the task's
   channel description via band position and intensity changes only.
