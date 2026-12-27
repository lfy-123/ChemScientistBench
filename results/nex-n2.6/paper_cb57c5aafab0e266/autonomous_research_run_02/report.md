# Probe P: one chromophore, three stimuli — a computational account

**Question.** What molecular chemical and electronic changes account for probe P's distinct
fluorescence responses to (i) bisulfite (green enhancement), (ii) hydrogen peroxide (orange
enhancement) and (iii) increasing viscosity (red enhancement) in PBS/glycerol media — and how far
does a common molecular explanation extend across the three responses?

**Scope.** This stage delivers the *static molecular and electronic* account: which species exist
under each stimulus, their principal absorption bands in 400–750 nm under one consistent
broadened-envelope definition, and the spatial (hole/electron) character of the lowest and visible
excited states. Kinetic quantities (association/elimination rate constants, quantum yields,
Förster–Hoffmann viscosity laws) are explicitly **out of scope** and are not inferred from the
static results.

Probe P is the bromide salt of an N-benzylated 4-substituted quinolinium dye: a xanthene-like core
bearing a diphenylamino donor, an *E*-vinyl linker (C34=C35) to the quinolinium acceptor (N39,
C4=C36), and an N-benzyl-4-(B(pin))phenyl pendant (atoms 40–55). Atom numbering follows the
benchmark mapping (maps 1–61; Br⁻ = 62).

---

## 1. Computational strategy

| Stage | Method | Purpose |
|---|---|---|
| Species building | RDKit graph editing of the mapped SMILES; ETKDG/UFF embedding | all candidate species with verified atom ordering |
| Adduct screening | GFN2-xTB/ALPB-water optimization | regioisomer/protonation ranking of bisulfite adducts |
| Ground-state geometries | ORCA 6.1.1: CAM-B3LYP-D3BJ/def2-SVP, RIJCOSX, CPCM (ε=78.39), TightSCF, Opt | water-phase structures |
| Energetics | ORCA CAM-B3LYP-D3BJ/def2-TZVP, SMD water, single points | reaction thermochemistry |
| Absorption | ORCA TDDFT, 50 roots (30 roots + NTO for P_O_zwit), def2-SVP/CPCM | vertical spectra, 400–750 nm |
| Band definition | Gaussian-broadened envelope, FWHM 0.40 eV, over **all** computed transitions; maximum within 400–750 nm | one consistent "main band" definition (not S1 alone; weak low-energy states retained) |
| State character | orca_2json exports → Mulliken fragment populations of the leading printed excitations | hole/electron spatial character |
| Emission | ORCA TDDFT S1 geometry optimization (nroots 5) | relaxed S1 energies |
| Conformations | xTB relaxed dihedral scans; CREST (568 conformers) | static viscosity evidence |

All species were rebuilt from the original mapped SMILES inside the analysis programs and the
element sequence was asserted atom-by-atom against the ORCA exports, so every fragment assignment
is tied to the benchmark numbering. Two early analysis defects (a wrong heavy-atom ordering
assumption; hydrogens defaulting to the sulfonato fragment) were caught by these assertions and
corrected before the numbers below were produced.

---

## 2. Which molecular species does each stimulus create?

### 2.1 Bisulfite → zwitterionic β-adduct (BS_zwit)

Bisulfite adds across the electron-poor vinyl linker. Three regio/protonation candidates were
optimized at the xTB level:

* **BS_zwit** — β-adduct (S on C34), sulfonate deprotonated, quinolinium intact: **lowest**.
* **BS_alpha** — α-adduct (S on C35): **+0.8 kcal/mol**.
* **BS_leuco** — protonated/leuco form: **+17 to +21 kcal/mol** (population ~10⁻¹³–10⁻¹⁵).

A DFT single-point trend on the late-stage geometries confirms BS_leuco ≥ 11 kcal/mol above
BS_zwit even without full convergence, so the leuco form was dropped from spectroscopy. The
**responsive species for bisulfite is therefore the zwitterionic adduct BS_zwit**, with BS_alpha
(isoenergetic within ~1 kcal/mol, same broken-bridge topology) as a robustness variant.

Thermochemistry: P_cat + HSO₃⁻ → BS_zwit is **−29.2 kcal/mol** (SMD-water/def2-TZVP) — addition is
thermodynamically committed.

### 2.2 Hydrogen peroxide → phenol P_OH, phenolate P_O_zwit, and self-immolated P_SI

Oxidation of the aryl-B(pin) pendant by H₂O₂ is strongly exergonic:
P_cat + H₂O₂ → P_OH + pinBOH, **−87.6 kcal/mol**. The phenol can deprotonate to the phenolate
P_O_zwit (the reactive form for 1,6-elimination), which fragments to the neutral 4-styrylquinoline
dye **P_SI** plus p-quinone methide:

P_O_zwit → P_SI + QM, **+18.5 kcal/mol** for the isolated fragments.

The elimination is endergonic *as an isolated balance* because the quinone methide is strained;
in water it is driven forward by trapping/hydrolysis of QM, which was not modeled (see
Limitations). The **responsive species for the peroxide channel are P_OH (immediate product),
P_O_zwit (deprotonated limit) and P_SI (self-immolation product)**.

### 2.3 Viscosity → the intact probe's conformational ensemble

No covalent change is available for viscosity. The relevant "species" is the **conformational
distribution of intact P_cat**. Two coordinates matter:

* **Vinyl torsion C8–C11–C34–C35** (donor–acceptor planarity): planar s-trans minimum;
  +3.4 kcal/mol at 145°, **+13.0 kcal/mol at 109°** — a stiff, conjugation-breaking coordinate.
* **Phenyl twists** (C_core–N_amino–Ph_ipso–Ph_para): nearly free, ≤ 1.8 kcal/mol over 0–180°.

A 568-conformer CREST ensemble spans phenyl twists 4.7–178.6° (median 141°) and vinyl torsions
0–180° (median 172°): soft aryl rotors around one stiff planarizing coordinate. A viscous matrix
freezes this distribution — the static, thermodynamic basis of the viscosity response.

---

## 3. Principal absorption bands, 400–750 nm

Main band = maximum of a Gaussian-broadened envelope (FWHM 0.40 eV) built from **all** computed
vertical transitions (50 or 30 roots), evaluated in the 400–750 nm window. Conditions:
CAM-B3LYP-D3BJ/def2-SVP, CPCM water, vertical TDDFT on ground-state DFT geometries
(BS_alpha: xTB geometry, robustness only).

| Species | Main band (nm) | envelope height | S1 (nm) | S1 *f* | bright state in window |
|---|---|---|---|---|---|
| **P_cat** (intact) | **509** | 1.61 | 509 | 1.614 | S1 |
| **P_OH** (phenol) | **501** | 1.19 | 501 | 1.188 | S1 |
| **P_O_zwit** (phenolate) | **495** | 1.48 | 540 | 0.161 | S2 493 nm, *f* = 1.41 |
| **P_SI** (self-immolated) | **413** | 1.40 | 413 | 1.399 | S1 |
| **BS_alpha** (adduct) | 443 (residual) | 0.030 | 443 | 0.030 | none visible; bright band 344 nm (UV, *f* = 1.12) |
| **BS_zwit** (adduct) | none (edge 400, height 0.024) | 0.024 | 469 | 0.008 | none visible; bright band 348 nm (UV, *f* = 0.98) |

Basis robustness: P_cat at def2-TZVP gives 519 nm (*f* = 1.56) vs 509 nm (*f* = 1.61) at def2-SVP —
the assignment is basis-robust.

**Reading.** The intact probe, the phenol and the phenolate all keep a strong (~1.2–1.6)
visible band at 495–509 nm. The self-immolated dye is strongly blue-shifted (413 nm). The
bisulfite adducts are **spectroscopically bleached in the visible**: the bright 509 nm band is
extinguished (f drops ~200-fold), the S1 becomes dark (f = 0.008–0.03), and the only strong
transitions move into the UV (344–348 nm).

---

## 4. Spatial electronic character of the lowest and visible states

Hole = fragment population of the leading occupied orbital(s); electron = leading virtual
orbital(s); weighted by printed excitation coefficients (D = xanthene/TPA donor, V = vinyl,
Q = quinolinium, P = benzyl-boronate/phenol pendant, S = sulfonato; %).

| Species / state | hole (D/V/Q/P/S) | electron (D/V/Q/P/S) | character |
|---|---|---|---|
| P_cat S1 509 nm, f=1.61 | 53/1/18/29/0 | 51/0.5/18/31/0 | bright ππ* over donor+pendant with quinolinium CT component |
| P_OH S1 501 nm, f=1.19 | 73/0/18/8/0 | 61/0/31/8/0 | donor→quinolinium ICT (stronger than intact) |
| P_O_zwit S2 493 nm, f=1.41 | 79/0/11/10/0 | 84/0/7/9/0 | donor-localized bright band (S1 540 nm dark-ish, f=0.16) |
| P_SI S1 413 nm, f=1.40 | 71/2/27/0/0 | 96/1/3/0/0 | donor-localized bright ππ* |
| BS_zwit S1 469 nm, f=0.008 | 52/0/13/26/9 | 45/0/30/28/(−2) | **dark** through-space donor→quinolinium/pendant CT |
| BS_zwit S2 348 nm, f=0.98 | 50/0/14/26/9 | 43/0/15/35/8 | UV local ππ* on donor+pendant |
| BS_alpha S1 443 nm, f=0.03 | 55/0/10/29/6 | 56/0/14/30/0 | dark, donor/pendant-localized |

**Reading.** Every visible band in this system lives on the **same xanthene/TPA donor
chromophore** (with the pendant aryl contributing ~10–35%). What changes between species is
(i) how much quinolinium acceptor character mixes into the transition and (ii) whether the
transition dipole survives:

* Intact P_cat: delocalized bright ππ*/ICT hybrid → 509 nm, f = 1.6.
* Phenol P_OH: stronger donor→quinolinium ICT (electron on Q rises to 31%) → 501 nm.
* Phenolate P_O_zwit: donor-localized bright S2 (493 nm) plus a dark 540 nm S1 — the red-most
  absorption of the series.
* Self-immolated P_SI: purely donor-localized bright ππ* → 413 nm.
* Bisulfite adducts: the sp³ bridge kills the through-bond pathway; the visible transition
  collapses into a **dark** state (f = 0.008–0.03) with the electron pushed toward the
  quinolinium/pendant through space, while the allowed ππ* retreats to the UV.

---

## 5. Relaxed S1 (emission) energies — supporting evidence

| Species | S1 emission | status |
|---|---|---|
| P_SI | 2.062 eV (601 nm) | geometry **converged** |
| P_OH | 1.851 eV (669 nm) | S1 energy stationary over ≥10 cycles; geometry limited by a soft torsion |
| P_cat | 1.864 eV (665 nm) | stationary over ≥4 cycles; soft torsion |
| BS_zwit | 1.902 eV (652 nm) | still relaxing at last check (from 2.64 eV vertical); soft torsion |

All four relaxed S1 energies cluster at 1.85–2.06 eV (orange-red): the *emission energies* alone do
not produce the three distinct colors. The experimentally distinct responses are instead governed by
**which absorbing species is present and how bright its visible band is** (Section 3) — i.e. by the
absorption/intensity changes computed here — with quantum yields explicitly outside this stage's
scope.

---

## 6. How far does the common molecular explanation extend?

**It extends to the chromophore and its band — not to a single molecular species.**

* **Common part.** All three responses act on one and the same xanthene/TPA donor-centered visible
  transition (donor + pendant holes/electrons, 10–35% pendant, 3–31% quinolinium). Each stimulus
  changes that band's energy, oscillator strength and CT character.
* **Where it differs.** The structural triggers are chemically distinct and produce distinct
  responsive species:
  * bisulfite: **covalent decoupling** — sp³ adduct formation (BS_zwit/BS_alpha), visible band
    extinguished (bleaching), bright band pushed to the UV;
  * H₂O₂: **redox conversion of the pendant** B(pin) → phenol/phenolate with enhanced
    donor→quinolinium ICT (P_OH, 501 nm) and a follow-on self-immolation releasing P_SI
    (413 nm absorption, 601 nm converged emission);
  * viscosity: **conformational selection** within P_cat's ensemble (stiff vinyl planarization,
    free phenyl rotors) — no new species.
* The three responses therefore share a *molecular electronic origin* (the donor band's
  conjugation/CT state) but are carried by *different molecular species* in each case. A single
  "one species explains all three colors" account is **not** supported; a single *chromophore-level*
  explanation is.

---

## 7. Static vs kinetic

All conclusions above are static (equilibrium structures, vertical/relaxed excitations,
thermodynamic driving forces, conformational ensembles). The following kinetic questions are **not
addressed** and are flagged as out of scope: bisulfite association/on–off rates, the rate of
self-immolation, torsional relaxation times, quantum yields, and the Förster–Hoffmann viscosity
dependence. The viscosity conclusion in particular is a *thermodynamic/conformational* argument;
it does not by itself establish the kinetic mechanism of the red enhancement.

---

## 8. Limitations and uncertainties

1. Vertical excitations at CAM-B3LYP-D3BJ/def2-SVP/CPCM; absolute positions carry the usual
   functional uncertainty (the def2-TZVP check on P_cat moved the main band by 10 nm). Cross-species
   comparisons use one consistent treatment.
2. The "main band" envelope (FWHM 0.40 eV, 400–750 nm) is a definition; for BS_zwit its maximum
   sits at the 400 nm window edge because the visible oscillator strength is extinguished — reported
   as "no genuine visible band" with the S1 listed separately.
3. BS_zwit's DFT optimization was stopped at cycle 75: energy, RMS/MAX gradient and RMS step were
   converged; only the max-step criterion (0.0175 vs 0.004 bohr) remained open on a soft torsion.
   BS_leuco's optimization did not converge by cycle 90 and that species was rejected
   energetically instead.
4. BS_alpha spectra use an xTB-level geometry (robustness check only).
5. The self-immolation balance excludes hydrolysis/trapping of the quinone methide, so the
   in-water driving force is underestimated (+18.5 kcal/mol is an upper bound for the isolated
   fragments).
6. Emission geometries are limited by soft torsional modes (max-step criterion); the reported S1
   energies are stationary to <0.01 eV over the final cycles but are not tightly converged
   geometries.
7. Mulliken-type fragment populations are basis-dependent and are used qualitatively only.
8. P_O_zwit is the deprotonated limit; at pH 7.4 the neutral phenol P_OH dominates, with the
   phenolate as the reactive intermediate toward self-immolation.
9. Kinetics, quantum yields and viscosity-law analysis are out of scope (see Section 7).

---

## 9. Resource use and reproducibility

* Software: ORCA 6.1.1, xTB 6.7.1 (+CREST), RDKit, Python 3/numpy.
* ~85 managed jobs on a 48-core / 200 GB budget: 12 DFT geometry optimizations (the largest,
  BS_zwit/BS_leuco, ran ~14 h on 8 cores each), 9 SMD/def2-TZVP single points, 7 TDDFT spectra
  (including a def2-TZVP robustness check), 4 S1 optimizations (5.6 h for the converged P_SI),
  2 torsion scans, 1 CREST search (568 conformers), 5 orca_2json exports and the analysis programs.
* Total compute ≈ 730 CPU-core-hours (summed per-job CPU time over all 85+ terminal jobs).
* Every input deck, log, geometry and analysis output remains at its original workspace path under
  `outputs/execution_jobs/<job_id>/`; the complete index is in `report/results.json`
  (`reproducibility.artifact_index`). Failed/partial attempts (SMD keyword error, the P_OH 50-root
  memory overrun, the BS_leuco non-convergence, two fragment-analysis revisions) are preserved in
  the job records and are summarized in `report/results.json` (`investigations`).
